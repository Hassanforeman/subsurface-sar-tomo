#!/usr/bin/env python3
"""test_x_phase_history.py - test X: raw azimuth phase history of vibrating ground, exact focusing, unchanged looks and trackers.

s(t) = sum_j a_j exp{-i 4 pi/lambda [ sqrt(R^2 + (V t - x_j)^2) - u(t) ]};  image I(x) = sum_t s(t) exp{+i 4 pi/lambda sqrt(R^2+(V t-x)^2)}.
u(t) = displacement towards the radar. Each range line is independent (ground motion is far below a range cell)."""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
LAM = 0.0312
DESKEW = os.environ.get("SAR_DESKEW") == "1"      # DEVIATION: remove the image's quadratic phase, so that slow time maps onto the same spectral position for every scatterer
#                                                   (as in a polar-format product). The registered run keeps the phase; across a 423 m crop it displaces the spectrum by 2% of the band.
GEO = {"giza_0207": dict(R=635756., V=7688., T=1.2704, dx=0.827), "giza_0308": dict(R=634971., V=7676., T=5.0405, dx=0.209)}


class Sar:
    """Azimuth-only spotlight simulator. Nt pulses over T; image grid n pixels at spacing dx; scatterers on a finer grid."""
    def __init__(s, geo, n=512, over=2):
        s.__dict__.update(geo); s.n = n
        s.x = (np.arange(n) - n / 2) * s.dx
        s.xs = (np.arange(n * over) - n * over / 2) * s.dx / over
        need = 2 * s.V * s.T / (LAM * s.R) * (n * s.dx)                       # cycles across the swath -> pulses for no wrap
        s.Nt = int(np.ceil(1.3 * need / 2) * 2); s.t = (np.arange(s.Nt) + .5) / s.Nt * s.T - s.T / 2
        ph = lambda x: np.exp(-4j * np.pi / LAM * (np.sqrt(s.R ** 2 + (s.V * s.t[:, None] - x[None]) ** 2) - np.sqrt(s.R ** 2 + (s.V * s.t[:, None]) ** 2)))
        s.F = ph(s.xs).astype(np.complex64); s.B = ph(s.x).conj().astype(np.complex64)
        if DESKEW: s.B = s.B * np.exp(-2j * np.pi * s.x ** 2 / (LAM * s.R)).astype(np.complex64)[None]
        s.occ = 2 * s.V * s.T / (LAM * s.R) * s.dx                            # occupied share of the image's azimuth spectrum

    def image(s, a, u=None):
        """a: (range lines, scatterers) complex; u: callable displacement (m) at time t."""
        raw = a.astype(np.complex64) @ s.F.T
        if u is not None: raw = raw * np.exp(4j * np.pi / LAM * u(s.t)).astype(np.complex64)[None]
        return (raw @ s.B / s.Nt).astype(np.complex64)


# ------------------------------------------------------------------ experiment
from scipy.ndimage import gaussian_filter
from scipy.stats import binom
SCH = {"adj11": ("a", 11, .8), "pair32_s05": ("p", 32, .05), "pair32_s20": ("p", 32, .20)}; EST = ("phasecorr", "ncc")
KINDS = ("point", "points", "points_clutter", "texture", "speckle")
VEL = (4e-6, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1); FAST = (10., 30., 100.)


def ground(kind, shape, rng, over=2):
    """Reflectivity on the scatterer grid. Points have unit amplitude and random phase."""
    n, m = shape; pp = 64; pa = 64 * over
    if kind == "speckle": return lp.cgauss(shape, rng)
    if kind == "texture":
        g = gaussian_filter(rng.standard_normal(shape), (4, 4 * over), mode="wrap"); return (lp.cgauss(shape, rng) * np.exp(g / g.std() / 2)).astype(np.complex64)   # log-intensity s.d. 1
    ph = lambda k: np.exp(2j * np.pi * rng.random(k)).astype(np.complex64); a = np.zeros(shape, np.complex64)
    if kind == "point":                                                     # exactly one per patch, clear of its border
        for i in range(0, n, pp):
            for j in range(0, m, pa): a[i + rng.integers(16, 48), j + rng.integers(16 * over, 48 * over)] = ph(1)[0]
        return a
    k = rng.poisson(2 * n * m / (pp * pa)); a[rng.integers(n, size=k), rng.integers(m, size=k)] += ph(k)
    var = .01 * 2 / (pp * pa) if kind == "points" else .01 / over          # -20 dB: whole patch against its two points | each pixel against a point's peak
    c = lp.cgauss(shape, rng); return (a + c * np.sqrt(var / (np.abs(c) ** 2).mean())).astype(np.complex64)


def series(sp, sch, est, lo, hi, rc):
    k, n, q = SCH[sch]; r, c = rc
    if k == "a": return lp.poly_resid(np.cumsum(lp.adjacent_increments(lp.looks(sp, lp.adjacent_bank(lo, hi, n, q)), r, c, est), 1), 2)
    m, s = lp.pair_bank(lo, hi, n, .5, q); return lp.poly_resid(lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, s), r, c, est)[1], 0)


def ideal(x, sch, lo, hi):
    k, n, q = SCH[sch]
    if k == "a": return lp.poly_resid(lp.look_mean(x, lp.adjacent_bank(lo, hi, n, q), lo, hi)[None], 2)[0]
    m, s = lp.pair_bank(lo, hi, n, .5, q); return lp.poly_resid((lp.look_mean(x, s, lo, hi) - lp.look_mean(x, m, lo, hi))[None], 0)[0]


def peak(Y):
    z = lp.zaxis(Y.shape[1]); T = lp.focus(lp.analytic(Y), z).sum(0); return float(z[T.argmax()]) if T.max() > 1.0001 * T.min() else float("nan")


def med_ci(v):
    """Median and distribution-free 90% interval (order statistics X_(k), X_(n+1-k), largest k with P(Bin(n, 1/2) <= k-1) <= 0.05)."""
    v = np.sort(np.asarray(v)); n = len(v); k = int(binom.ppf(.05, n, .5)); k += binom.cdf(k, n, .5) <= .05; k = max(k, 1); return [float(np.median(v)), float(v[k - 1]), float(v[n - k])]


def cells(kind):
    """(cycles or None, frequency or None, displacement px or None, velocity or None, phase, with test-T twin)"""
    main = [(c, None, D, None, 0., True) for c in (1, 2, 3, 4, 6) for D in (1., 4.)]
    if kind != "points": return main
    return main + [(c, None, 4., None, p, False) for c in (1, 2, 3, 4) for p in (np.pi / 2, np.pi, 3 * np.pi / 2)] + [(None, f, None, v, 0., False) for f in FAST for v in (1e-2, 1e-1)]


def run(scene, kind, reps, out, mode="main"):
    S = Sar(GEO[scene]); g = S.R / S.V / S.dx; C = cells(kind) if mode == "main" else [(c, None, None, v, 0., False) for c in (2, 4) for v in VEL]
    seed = [41 if mode == "main" else 42, list(GEO).index(scene), KINDS.index(kind)]; lo, hi = lp.support(S.image(ground("speckle", (512, len(S.xs)), np.random.default_rng(40)))); rc = lp.grid(512, 512)
    acc = {}; still = {}
    for r in range(reps):
        a = ground(kind, (512, len(S.xs)), np.random.default_rng(seed + [r])); im0 = S.image(a); order = np.random.default_rng([43, r]).permutation(64); st = (order[:24], order[24:48])
        run1 = lambda im: {(h, e): series(sp, h, e, lo, hi, rc) for sp in [lp.spectrum(im)] for h in SCH for e in EST}; Y0 = run1(im0)
        for k, y in Y0.items(): still.setdefault(k, []).append([peak(y[o]) for o in st])
        for ci, (c, f, D, v, phi, twin) in enumerate(C):
            f = c / S.T if c else f; v = D / g if D else v
            u = lambda t: v / (2 * np.pi * f) * np.sin(2 * np.pi * f * t + phi); x = lambda w: g * v * np.cos(2 * np.pi * f * (.5 - w) * S.T + phi)    # azimuth frequency runs against slow time
            im = S.image(a, u); YX = run1(im); YT = None
            if twin: jm = lp.inject_motion(im0, x, lo, hi); YT = run1(jm); l2 = float(np.linalg.norm(im - jm * np.exp(1j * np.angle(np.vdot(jm, im)))) / np.linalg.norm(im))
            for (h, e), y in YX.items():
                d = ideal(x, h, lo, hi); q = d @ d; dead = np.sqrt((d ** 2).mean()) / (g * v) < 1e-3; o = acc.setdefault((ci, h, e), dict(gX=[], gXs=[], gT=[], res=[], rms=[], pk=[], l2=[]))
                o["rms"] += list(np.sqrt((y ** 2).mean(1))); o["pk"].append([peak(y[s]) for s in st]); o["ideal_rms"] = float(np.sqrt((d ** 2).mean())); o["dead"] = bool(dead); o["target"] = peak(d[None]) if not dead else None
                if not dead:
                    o["gX"] += list(y @ d / q); o["gXs"] += list((y - Y0[h, e]) @ d / q)
                    if twin: o["gT"] += list(YT[h, e] @ d / q); o["res"] += list(np.sqrt(((y - YT[h, e]) ** 2).mean(1) / (d ** 2).mean()))
                if twin: o["l2"].append(l2)
        print(scene, kind, mode, "rep", r, flush=True)
    rows = []
    for (ci, h, e), o in acc.items():
        c, f, D, v, phi, twin = C[ci]; f = c / S.T if c else f; v = D / g if D else v; t = o["target"]; hit = lambda P: None if t is None else [int((np.abs(np.array(P).ravel() - t) <= .5).sum()), int(np.array(P).size)]
        w = dict(cycles=f * S.T, fast=c is None, D=D, v=v, px=g * v, phase=phi, scheme=h, est=e, n_patches=len(o["rms"]), dead=o["dead"], ideal_rms=o["ideal_rms"], measured_rms=float(np.median(o["rms"])), target=t, hits=hit(o["pk"]), still_hits=hit(still[h, e]), peaks=o["pk"])
        if o["gX"]:
            w.update(gain=med_ci(o["gX"]), gain_minus_still=med_ci(o["gXs"]), abs_gain=[float(q) for q in np.quantile(np.abs(o["gX"]), [.5, .9])])
            if twin: dd = np.array(o["gX"]) - np.array(o["gT"]); w.update(gain_T=med_ci(o["gT"]), diff=med_ci(dd), resid=med_ci(o["res"]), image_l2=float(np.mean(o["l2"])))
        rows.append(w)
    json.dump(dict(scene=scene, ground=kind, mode=mode, reps=reps, band=[lo, hi], occupied=S.occ, R=S.R, V=S.V, T=S.T, dx=S.dx, pulses=S.Nt, rows=rows), open(out, "w"))


if __name__ == "__main__":
    sc, kd, rp, md = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]; run(sc, kd, rp, f"{os.environ.get('SAR_OUT', 'runs')}/test_X_{sc}_{kd}_{md}{'_deskew' if DESKEW else ''}.json", md); print("X", *sys.argv[1:], flush=True)
