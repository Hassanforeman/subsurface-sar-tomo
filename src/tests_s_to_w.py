#!/usr/bin/env python3
"""
tests_s_to_w.py — pre-registered follow-up tests S, T, U, V, W
(docs/PREREGISTRATION_FOLLOWUP_S_TO_W_2026-12-22.md).

  python3 src/tests_s_to_w.py --selftest
  python3 src/tests_s_to_w.py {S,T,U,V,W} [--scene KEY]     # needs the SICDs, folder in $SAR_DATA
Outputs: runs/test_<letter>_<scene>.json (one file per scene, so scenes can run independently).
"""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp

DATA = os.environ.get("SAR_DATA", "data"); OUT = os.environ.get("SAR_OUT", "runs")
SCENES = {
    "giza_0207": "giza_2023-02-07_UMBRA-05_SICD.nitf", "giza_0208": "giza_2023-02-08_UMBRA-04_SICD.nitf",
    "giza_0308": "giza_2023-03-08_UMBRA-04_SICD.nitf", "bingham": "2024-01-12-04-09-18_UMBRA-05_SICD.nitf",
    "komati": "2023-08-13-07-03-04_UMBRA-05_SICD.nitf", "butte": "2024-03-07-04-48-26_UMBRA-04_SICD.nitf",
    "cairo": "CAPELLA_C13_SP_SICD_HH_20241123062737_20241123062813.ntf"}
NS = (11, 16, 32, 64, 128); OV = 0.8; GUARD = 2.0


def crop(key, n):
    from sarpy.io.complex.converter import open_complex
    rd = open_complex(os.path.join(DATA, SCENES[key])); s = rd.sicd_meta
    R, C = s.ImageData.NumRows, s.ImageData.NumCols
    a, b = R // 2 - n // 2, C // 2 - n // 2
    return np.asarray(rd[a:a + n, b:b + n]).astype(np.complex64)


def save(name, d):
    os.makedirs(OUT, exist_ok=True); json.dump(d, open(f"{OUT}/{name}.json", "w"), indent=1, default=float)


def pval(real, null):
    return float((1 + np.sum(np.asarray(null) >= real)) / (1 + len(null)))


# ------------------------------------------------------------------ S: decision rule calibrated on motion-free noise
COLS = np.linspace(0, 512 - 64, 24).astype(int); ROW = 512 // 2 - 32


def s_stats(img, lo, hi, rng, nperm=200, est="phasecorr"):
    """For each N: legacy ratio (0-5.5 cells), full-axis ratio, unpinned contrast (z >= 2), peak position."""
    sp = lp.spectrum(img[ROW:ROW + 64]); r = {}
    for n in NS:
        inc = lp.adjacent_increments(lp.looks(sp, lp.adjacent_bank(lo, hi, n, OV)), np.zeros(24, int), COLS, est)
        Y = lp.analytic(lp.poly_resid(np.cumsum(inc, 1), 2))
        zf = np.linspace(0, 5.5, 300); z = lp.zaxis(n)
        Tf, T = lp.focus(Y, zf), lp.focus(Y, z)
        p = T.sum(0); k = z >= GUARD
        r[n] = [lp.align_ratio(Tf, nperm, rng), lp.align_ratio(T, nperm, rng), float(p[k].max() / np.median(p)), float(z[p.argmax()])]
    return r


def vec(r): return np.array([r[n][j] for n in NS for j in range(3)])


def max_stat_p(real, null):
    """One p-value over all 15 statistics: each standardised by the null; null maxima leave-one-in symmetric."""
    A = np.vstack([real, null]); A = (A - A.mean(0)) / A.std(0); m = A.max(1)
    return float(np.mean(m >= m[0])), float(m[0])


def run_S(key, nsur=499):
    img = crop(key, 512); o = dict(test="S", scene=key, nsur=nsur, geometry={})
    big = lp.support(crop(key, 2048)); sup = (round(big[0] / 4), round(big[1] / 4))
    for gi, (g, (lo, hi), est) in enumerate((("occupied", sup, "phasecorr"), ("legacy_full_grid", (0, 512), "phasecorr"), ("occupied_ncc", sup, "ncc"))):
        rng = np.random.default_rng([22, list(SCENES).index(key), gi])
        real = s_stats(img, lo, hi, rng, est=est); nul = [s_stats(lp.surrogate(img, rng), lo, hi, rng, est=est) for _ in range(nsur)]
        N = np.array([vec(x) for x in nul]); p, m = max_stat_p(vec(real), N)
        o["geometry"][g] = dict(band=[lo, hi], est=est, real=real, p_max=p, max_z=m,
                                p_each={f"{n}:{s}": pval(vec(real)[3 * i + j], N[:, 3 * i + j]) for i, n in enumerate(NS) for j, s in enumerate(("legacy", "full", "unpinned"))},
                                null_q={n: {s: np.quantile(N[:, 3 * i + j], [.5, .95, .99, 1]).tolist() for j, s in enumerate(("legacy", "full", "unpinned"))} for i, n in enumerate(NS)},
                                null_pinned={n: float(np.mean([x[n][3] <= GUARD for x in nul])) for n in NS},
                                null_ge5={n: float(np.mean(N[:, 3 * i] >= 5)) for i, n in enumerate(NS)})
    save(f"test_S_{key}", o); return o


# ------------------------------------------------------------------ T: what motion does each tracker transmit?
AMPS = (0.0, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0); CYC = (1, 2, 3, 4, 6)
SCHEMES = {"adj11": ("a", 11, OV), "adj32": ("a", 32, OV), "pair32_s05": ("p", 32, .05), "pair32_s20": ("p", 32, .20)}


def sweep_span(scheme):
    """Cycles per record -> cells: a bank samples slow time over n x (step), less than the whole record."""
    k, n, q = SCHEMES[scheme]
    return n * (1 - q) / (n - (n - 1) * q) if k == "a" else (1 - .5 - q) * n / (n - 1)


def points_scene(n, rng, per_patch=2.0, clutter_db=-20):
    """Bright point scatterers in weak speckle, band-limited to 80% like the products."""
    a = lp.cgauss((n, n), rng) * 10 ** (clutter_db / 20)
    k = rng.poisson(per_patch * (n / 64) ** 2)
    a[rng.integers(n, size=k), rng.integers(n, size=k)] += 20 * np.exp(2j * np.pi * rng.random(k)).astype(np.complex64)
    return bandlimit(a)


def bandlimit(a, bw=0.8):
    n = a.shape[1]; w = np.zeros(n, np.float32); m = int(n * bw); w[n // 2 - m // 2:n // 2 + m // 2] = 1
    F = np.fft.fftshift(np.fft.fft2(a)) * w[None] * w[:, None]
    return np.fft.ifft2(np.fft.ifftshift(F)).astype(np.complex64)


def series(img, scheme, est, lo, hi, x=None):
    """Measured per-patch series ready for focusing, and the ideal series for motion x (same processing)."""
    k, n, q = SCHEMES[scheme]; sp = lp.spectrum(img); r, c = lp.grid(*img.shape)
    if k == "a":
        b = lp.adjacent_bank(lo, hi, n, q)
        Y = np.cumsum(lp.adjacent_increments(lp.looks(sp, b), r, c, est), 1); ideal = None if x is None else lp.look_mean(x, b, lo, hi)
        d = 2
    else:
        m, s = lp.pair_bank(lo, hi, n, .5, q)
        _, Y = lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, s), r, c, est); ideal = None if x is None else lp.look_mean(x, s, lo, hi) - lp.look_mean(x, m, lo, hi)
        d = 0
    return lp.poly_resid(Y, d), (None if x is None else lp.poly_resid(ideal[None], d)[0])


def run_T(key, size=1024, groups=10):
    rng = np.random.default_rng([23, sum(map(ord, key))])
    img = bandlimit(lp.cgauss((size, size), rng)) if key == "speckle" else points_scene(size, rng) if key == "points" else crop(key, size)
    lo, hi = lp.support(img); o = dict(test="T", scene=key, band=[lo, hi], rows=[])
    P = len(lp.grid(size, size)[0]); perm = rng.permutation(P)[:24 * groups].reshape(groups, 24)
    for cy in CYC:
        for A in AMPS:
            x = lambda u: A * np.sin(2 * np.pi * cy * u)
            im = lp.inject_motion(img, x, lo, hi) if A else img
            for sc in SCHEMES:
                for est in ("phasecorr", "ncc"):
                    Y, idl = series(im, sc, est, lo, hi, lambda u: max(A, 1.0) * np.sin(2 * np.pi * cy * u))
                    g = float(np.median(Y @ idl / (idl @ idl))) * max(A, 1.0) / A if A else 0.0
                    z = lp.zaxis(Y.shape[1]); T = lp.focus(lp.analytic(Y), z)
                    pk = np.array([z[T[q].sum(0).argmax()] for q in perm])
                    o["rows"].append(dict(cycles=cy, amp=A, scheme=sc, est=est, gain=g, ideal_rms_per_px=float(np.sqrt((idl ** 2).mean()) / max(A, 1.0)),
                                          noise_iqr=float(np.subtract(*np.percentile(Y, [75, 25]))), target=cy * sweep_span(sc), hit=float(np.mean(np.abs(pk - cy * sweep_span(sc)) <= .5))))
    save(f"test_T_{key}", o); return o


# ------------------------------------------------------------------ U: literal fixed-separation master/slave pair, no accumulation
UCONF = {"primary": (32, .5, .05, "ncc"), "pc": (32, .5, .05, "phasecorr"), "hann_pc": (32, .5, .05, "hann_pc"),
         "s20_ncc": (32, .5, .20, "ncc"), "s20_pc": (32, .5, .20, "phasecorr"), "w33_ncc": (32, 1 / 3, .05, "ncc")}


def u_stats(img, lo, hi):
    sp = lp.spectrum(img); r, c = lp.grid(*img.shape); cache = {}; o = {}
    for k, (n, w, s, est) in UCONF.items():
        if (n, w, s) not in cache:
            m, sl = lp.pair_bank(lo, hi, n, w, s); cache[(n, w, s)] = lp.looks(sp, m), lp.looks(sp, sl)
        dy, dx = lp.pair_shifts(*cache[(n, w, s)], r, c, est)
        Y = dx + 1j * dy; Y = Y - Y.mean(1, keepdims=True)
        z = lp.zaxis(n); T = lp.focus(Y, z); g = z >= GUARD; p = T.sum(0)
        o[k] = [float(p[g].max() / np.median(p[g])), float(np.mean(T[:, g].max(1) / np.median(T[:, g], 1))), float(z[p.argmax()]), float(z[g][p[g].argmax()])]
    return o


def run_U(key, nsur=199):
    img = crop(key, 512); big = lp.support(crop(key, 2048)); lo, hi = round(big[0] / 4), round(big[1] / 4)
    rng = np.random.default_rng([24, list(SCENES).index(key)])
    real = u_stats(img, lo, hi); nul = [u_stats(lp.surrogate(img, rng), lo, hi) for _ in range(nsur)]
    o = dict(test="U", scene=key, nsur=nsur, band=[lo, hi], config=UCONF, real=real, p={}, null_q={}, null_peak_median={})
    for k in UCONF:
        o["p"][k] = [pval(real[k][j], [x[k][j] for x in nul]) for j in (0, 1)]
        o["null_q"][k] = [np.quantile([x[k][j] for x in nul], [.05, .5, .95]).tolist() for j in (0, 1)]
        o["null_peak_median"][k] = float(np.median([x[k][2] for x in nul]))
    save(f"test_U_{key}", o); return o


def run_U999(key):
    """DEVIATIONS (22 Dec 2026, decided after the registered run had been read).
    (1) With 199 surrogates the smallest Holm-adjusted p over seven scenes is 0.07, so the registered rule could never fire:
        999 fresh surrogates, primary configuration.
    (2) The shift series is complex, so its spectrum is not symmetric; the registered statistic scanned z >= 2 only.
        Both the registered one-sided and a two-sided (|z| >= 2) version are computed. The latter decides."""
    img = crop(key, 512); big = lp.support(crop(key, 2048)); lo, hi = round(big[0] / 4), round(big[1] / 4)
    n, w, sf, est = UCONF["primary"]; m, sl = lp.pair_bank(lo, hi, n, w, sf); z1, z2 = lp.zaxis(n), np.linspace(-n / 2, n / 2, 599)

    def st(im):
        sp = lp.spectrum(im); r, c = lp.grid(*im.shape); dy, dx = lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, sl), r, c, est)
        Y = dx + 1j * dy; Y = Y - Y.mean(1, keepdims=True); o = []
        for z in (z1, z2):
            T = lp.focus(Y, z); g = np.abs(z) >= GUARD; p = T.sum(0)
            o += [p[g].max() / np.median(p[g]), np.mean(T[:, g].max(1) / np.median(T[:, g], 1)), abs(z[p.argmax()])]
        return o
    rng = np.random.default_rng([27, list(SCENES).index(key)]); real = st(img); N = np.array([st(lp.surrogate(img, rng)) for _ in range(999)])
    save(f"test_U999_{key}", dict(test="U999", scene=key, nsur=999, columns=["stack_one", "patch_one", "peak_one", "stack_two", "patch_two", "abs_peak_two"],
                                  real=real, p=[pval(real[j], N[:, j]) for j in range(6)], null_q=[np.quantile(N[:, j], [.05, .5, .95]).tolist() for j in range(6)],
                                  null_mean=N.mean(0).tolist(), null_sd=N.std(0).tolist()))


# ------------------------------------------------------------------ V: error covariance of the increments, and what it predicts
def predicted_profile(S, z, deg=2):
    """E|a^H y|^2 for y = analytic(detrend(cumsum(x))), Cov(x) = S."""
    n = len(S); L = np.tril(np.ones((n, n))); V = np.vander(np.linspace(-1, 1, n), deg + 1); M = np.eye(n) - V @ np.linalg.pinv(V)
    B = lp.analytic((M @ L).T).T
    F = np.exp(-2j * np.pi * np.outer(z, np.arange(n)) / n) @ B
    return np.einsum("ij,jk,ik->i", F, S, F.conj()).real


def cov_models(n, s_pair, s_look):
    """Pair-specific errors + errors shared by consecutive pairs (e_k - e_{k-1}); first increment is 0 by construction."""
    S = np.zeros((n, n)); k = np.arange(1, n); S[k, k] = s_pair + 2 * s_look
    S[k[1:], k[:-1]] = S[k[:-1], k[1:]] = -s_look
    return S


def v_stats(img, lo, hi, rng, n=11, est="phasecorr", clip=8.0):
    r, c = lp.grid(*img.shape); X = lp.adjacent_increments(lp.looks(lp.spectrum(img), lp.adjacent_bank(lo, hi, n, OV)), r, c, est)
    bad = (np.abs(X) > clip).any(1); X = X[~bad]; X = X - X.mean(0)
    q = rng.permutation(len(X)); a, b = X[q[::2]], X[q[1::2]]; z = lp.zaxis(n, 1101)
    S = a.T @ a / len(a); lag = [float(np.mean(np.diag(S, k)[1:]) / np.mean(np.diag(S)[1:])) for k in (1, 2, 3)]
    obs = lp.focus(lp.analytic(lp.poly_resid(np.cumsum(b, 1), 2)), z).mean(0)
    v0 = np.mean(np.diag(S)[1:]); c1 = np.mean(np.diag(S, 1)[1:]); out = {}
    for nm, Q in dict(measured=S, independent=cov_models(n, v0, 0), shared=cov_models(n, 0, v0 / 2), lag1_matched=cov_models(n, v0 + 2 * c1, -c1)).items():
        p = predicted_profile(Q, z); out[nm] = dict(peak=float(z[p.argmax()]), r=float(np.corrcoef(p, obs)[0, 1]), power_ratio=float(p.max() / obs.max()))
    T0 = lp.focus(lp.analytic(lp.poly_resid(X, 2)), z); g = np.random.default_rng(1); m = [z[T0[g.integers(len(X), size=len(X))].sum(0).argmax()] for _ in range(200)]
    X1 = X[:, 1:]; z1 = lp.zaxis(n - 1, 1101); T1 = lp.focus(lp.analytic(lp.poly_resid(X1, 2)), z1)                 # DEVIATION: dummy zero dropped
    m1 = [z1[T1[g.integers(len(X1), size=len(X1))].sum(0).argmax()] for _ in range(200)]; T2 = lp.focus(lp.analytic(lp.poly_resid(X1, 0)), z1)
    pn = lambda T, zz: float(np.mean([zz[T[g.choice(len(T), 24, replace=False)].sum(0).argmax()] <= GUARD for _ in range(400)]))
    return dict(unaccumulated_nozero_peak=float(z1[T1.sum(0).argmax()]), unaccumulated_nozero_ci95=np.percentile(m1, [2.5, 97.5]).tolist(), nozero_deg0_peak=float(z1[T2.sum(0).argmax()]),
                pinned24_with_zero=pn(T0, z), pinned24_nozero=pn(T1, z1), min_eig_lag1=float(np.linalg.eigvalsh(cov_models(n, v0 + 2 * c1, -c1)[1:, 1:]).min()),
                profile_with_zero=(T0.sum(0) / T0.sum(0).max())[::20].tolist(), profile_nozero=(T1.sum(0) / T1.sum(0).max())[::20].tolist(),
                unaccumulated_peak=float(z[T0.sum(0).argmax()]), unaccumulated_peak_ci95=np.percentile(m, [2.5, 97.5]).tolist(), n_patches=int(len(X)), dropped=int(bad.sum()), rms_px=float(np.sqrt(v0)), lag=lag, obs_peak=float(z[obs.argmax()]), models=out)


def run_V(key):
    img = crop(key, 2048); lo, hi = lp.support(img); rng = np.random.default_rng([25, list(SCENES).index(key)])
    o = dict(test="V", scene=key, band=[lo, hi])
    for n in (11, 32):
        for est in ("phasecorr", "ncc"):
            o[f"real_{n}_{est}"] = v_stats(img, lo, hi, rng, n, est)
            o[f"surrogate_{n}_{est}"] = v_stats(lp.surrogate(img, rng), lo, hi, rng, n, est)
    save(f"test_V_{key}", o); return o


# ------------------------------------------------------------------ W: Test G with dependent-tile intervals and a pre-look motion control
STR, CAN, BLK = 24, 768, 6


def w_tiles(img, est="phasecorr", occ=False):
    lo, hi = lp.support(img) if occ else (0, img.shape[1])              # default: Test G's own look geometry (full grid)
    st = lp.looks(lp.spectrum(img), lp.adjacent_bank(lo, hi, 11, OV)); r, c = lp.grid(CAN, CAN, stride=STR)
    inc = np.concatenate([lp.adjacent_increments(st, r[i:i + 300], c[i:i + 300], est) for i in range(0, len(r), 300)])
    z = lp.zaxis(11); T = lp.focus(lp.analytic(lp.poly_resid(np.cumsum(inc, 1), 2)), z)
    a = np.abs(img); M = np.array([a[i:i + 64, j:j + 64].mean() for i, j in zip(r, c)])
    return dict(c=(T * z).sum(1) / T.sum(1) * 5.0, M=M)


def matched_d(ca, ma, cb, mb, nb=10):
    """Brightness-matched standardised difference with weights (expectation of Test G's random matching)."""
    la, lb = np.log(ma), np.log(mb); e = np.quantile(np.r_[la, lb], np.linspace(0, 1, nb + 1)); e[-1] += 1e-9
    ia, ib = np.digitize(la, e) - 1, np.digitize(lb, e) - 1; na, nbn = np.bincount(ia, minlength=nb), np.bincount(ib, minlength=nb)
    k = np.minimum(na, nbn); wa, wb = (k / np.maximum(na, 1))[ia], (k / np.maximum(nbn, 1))[ib]
    if k.sum() < 4: return np.nan, 0
    def mv(x, w): m = (w * x).sum() / w.sum(); return m, (w * (x - m) ** 2).sum() / w.sum()
    (m1, v1), (m2, v2) = mv(ca, wa), mv(cb, wb)
    return float((m1 - m2) / np.sqrt((v1 + v2) / 2)), int(k.sum())


def run_W(key):
    save(f"test_W_{key}", {e: w_one(key, e) for e in ("phasecorr", "ncc")})


def run_Wocc(key):
    """DEVIATION: test W on the occupied azimuth band."""
    save(f"test_Wocc_{key}", {e: w_one(key, e, occ=True) for e in ("phasecorr", "ncc")})


def w_one(key, est, nboot=2000, occ=False):
    import known_voids_umbra as kv
    name = SCENES[key].split("_SICD")[0]; rd, sicd = kv.open_scene(os.path.join(DATA, SCENES[key])); cr = kv.PIX_CORRECTION.get(name, (0, 0))
    ng = len(range(0, CAN - 63, STR)); G = {}; inj = {}
    AI = (1.0, 2.0, 4.0, 8.0)
    for ri, reg in enumerate(kv.TARGETS + kv.CONTROLS):
        img, r0, c0 = kv.region_crop(rd, sicd, kv.REGIONS[reg], cr); img = img.astype(np.complex64)
        la, ln = kv.tile_latlon(sicd, r0, c0, ng, ng, cr); t = w_tiles(img, est, occ)
        m = kv.inside(la, ln, kv.REGIONS[reg]).ravel() & (t["M"] > kv.NODATA_FRAC * np.median(t["M"]))
        ii, jj = np.meshgrid(np.arange(ng), np.arange(ng), indexing="ij")
        G[reg] = dict(c=t["c"][m], M=t["M"][m], b=((ii // BLK) * 100 + jj // BLK).ravel()[m] + 10000 * ri)
        if reg in kv.TARGETS:
            lo, hi = lp.support(img)
            for A in AI:
                inj.setdefault(A, []).append(w_tiles(lp.inject_motion(img, lambda u: A * np.sin(2 * np.pi * 4 * u), lo, hi), est, occ)["c"][m])
    cem = {k: np.concatenate([G[t][k] for t in kv.TARGETS]) for k in "cMb"}; pla = G["P2_plateau"]
    d, n = matched_d(cem["c"], cem["M"], pla["c"], pla["M"]); rng = np.random.default_rng([26, list(SCENES).index(key)])
    def resample(g):
        u = np.unique(g["b"]); return np.concatenate([np.flatnonzero(g["b"] == x) for x in rng.choice(u, len(u))])
    B = []; 
    for _ in range(nboot):
        a, b = resample(cem), resample(pla); B.append(matched_d(cem["c"][a], cem["M"][a], pla["c"][b], pla["M"][b])[0])
    B = np.array(B); se = float(np.nanstd(B))
    o = dict(test="W", scene=key, est=est, d=d, n_matched=n, n_tiles={k: len(v["c"]) for k, v in G.items()}, n_blocks={k: len(np.unique(v["b"])) for k, v in G.items()},
             se_block=se, ci95=np.nanquantile(B, [.025, .975]).tolist(), ci90=np.nanquantile(B, [.05, .95]).tolist(), mde80=2.8 * se,
             injected={str(A): dict(d_vs_plateau=matched_d(np.concatenate(v), cem["M"], pla["c"], pla["M"])[0], d_vs_itself=float((np.concatenate(v) - cem["c"]).mean() / cem["c"].std())) for A, v in inj.items()})
    return o


# ------------------------------------------------------------------ synthetic selftest
def selftest():
    rng = np.random.default_rng(0); ok = True
    # injected motion: a single point must sit at look_mean in every look
    a = np.zeros((64, 512), np.complex64); a[32, 256] = 1; lo, hi = 0, 512; x = lambda u: 3 * np.sin(2 * np.pi * u) + u
    b = lp.adjacent_bank(lo, hi, 11, OV); L = lp.looks(lp.spectrum(lp.inject_motion(a, x, lo, hi)), b)[:, 32]
    q = np.arange(512); pos = (L ** 2 * q).sum(1) / (L ** 2).sum(1) - 256; e = np.abs(pos - lp.look_mean(x, b, lo, hi)).max()
    print(f"[inject] max |look centroid - expected| = {e:.4f} px"); ok &= e < 0.05
    z = lp.zaxis(11, 1101); p = z[predicted_profile(cov_models(11, 1, 0), z).argmax()]
    print(f"[cov] independent-increment peak {p:.3f} cells (reference 1.70)"); ok &= abs(p - 1.70) < .03
    X = rng.standard_normal((4000, 11)); X[:, 0] = 0; T = lp.focus(lp.analytic(lp.poly_resid(np.cumsum(X, 1), 2)), z).mean(0)
    r = np.corrcoef(T, predicted_profile(cov_models(11, 1, 0), z))[0, 1]; print(f"[cov] Monte Carlo vs closed form r = {r:.4f}"); ok &= r > .995
    ps = [];
    for i in range(20):
        im = bandlimit(lp.cgauss((512, 512), rng)); f = s_stats(im, 51, 461, rng, 50); N = np.array([vec(s_stats(lp.surrogate(im, rng), 51, 461, rng, 50)) for _ in range(19)]); ps.append(max_stat_p(vec(f), N)[0])
    print(f"[S] p-values on pure noise: mean {np.mean(ps):.2f}, share <= 0.05: {np.mean(np.array(ps) <= .05):.2f}"); ok &= .3 < np.mean(ps) < .75
    print("SELFTEST", "PASS" if ok else "FAIL"); return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("test", nargs="?"); ap.add_argument("--scene"); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
    if a.selftest: sys.exit(0 if selftest() else 1)
    keys = [a.scene] if a.scene else ["speckle", "points", "giza_0207", "giza_0308"] if a.test == "T" else ["giza_0207", "giza_0208", "giza_0308"] if a.test == "W" else list(SCENES)
    for k in keys:
        t = time.time(); globals()["run_" + a.test](k); print(a.test, k, f"{time.time() - t:.0f}s", flush=True)
