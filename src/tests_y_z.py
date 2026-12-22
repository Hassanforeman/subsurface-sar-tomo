#!/usr/bin/env python3
"""tests_y_z.py - test Y (stationary persistent-scatterer surrogates for S and U) and test Z (blocked validation of test V)."""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
from tests_s_to_w import crop, SCENES, OUT, UCONF, GUARD, pval, cov_models, predicted_profile, save
from scipy.ndimage import uniform_filter


def envelope(img, axis):
    """Smoothed mean amplitude spectrum along `axis` (fftshifted), zero outside the occupied band."""
    F = np.fft.fftshift(np.fft.fft(img, axis=axis), axes=axis); p = np.sqrt((np.abs(F) ** 2).mean(1 - axis)); n = len(p); k = 9
    q = np.convolve(np.r_[p[-(k // 2):], p, p[:k // 2]], np.ones(k) / k, "valid"); return np.where(q > .5 * np.median(np.sort(q)[-n // 2:]), q, 0)


def resp(env, pos, amp=None):
    """Unit-peak response(s) along one axis of points at (fractional) positions `pos`; amp: optional (len(pos), n) spectral weights."""
    n = len(env); f = (np.arange(n) - n // 2) / n; W = env[None] * (1 if amp is None else amp)
    S = W * np.exp(-2j * np.pi * f[None] * np.asarray(pos)[:, None]); return np.fft.ifft(np.fft.ifftshift(S, axes=1), axis=1) * n / env.sum()


def clean(img, thr=4.0, kmax=3000, half=24):
    """Point scatterers (row, col, complex amplitude) and residual."""
    ea, er = envelope(img, 1), envelope(img, 0); n = img.shape[0]; r = img.astype(np.complex128).copy(); loc = np.sqrt(uniform_filter(np.abs(img) ** 2, 65, mode="wrap")); P = []
    sub = np.arange(-8, 9) / 16; T = {}
    for nm, e in (("a", ea), ("r", er)): T[nm] = np.array([np.roll(resp(e, [n // 2 + d])[0], 0)[n // 2 - half:n // 2 + half + 1] for d in sub])
    m = np.abs(r) / loc
    for _ in range(kmax):
        i, j = np.unravel_index(m.argmax(), m.shape)
        if m[i, j] < thr: break
        ab = lambda v: np.abs(v); par = lambda l, c, h: float(np.clip(.5 * (l - h) / (l - 2 * c + h + 1e-30), -.5, .5))
        di = par(ab(r[(i - 1) % n, j]), ab(r[i, j]), ab(r[(i + 1) % n, j])); dj = par(ab(r[i, (j - 1) % n]), ab(r[i, j]), ab(r[i, (j + 1) % n]))
        a, b = T["r"][int(round(di * 16)) + 8], T["a"][int(round(dj * 16)) + 8]; ii, jj = (np.arange(-half, half + 1) + i) % n, (np.arange(-half, half + 1) + j) % n
        w = np.s_[half - 1:half + 2]; k = np.outer(a, b); amp = (r[np.ix_(ii[w], jj[w])] * k[w, w].conj()).sum() / (np.abs(k[w, w]) ** 2).sum()
        r[np.ix_(ii, jj)] -= amp * k; m[np.ix_(ii, jj)] = np.abs(r[np.ix_(ii, jj)]) / loc[np.ix_(ii, jj)]; P.append((i + round(di * 16) / 16, j + round(dj * 16) / 16, amp))
    return np.array(P), r, ea, er


def points_image(img, P, ea, er, aspect):
    """Stationary re-synthesis. aspect=True: each point keeps its own measured amplitude over 8 azimuth segments, linear phase only."""
    n = img.shape[0]; pr, pa, A = P[:, 0].real, P[:, 1].real, P[:, 2]; amp = None
    if aspect:
        b = np.flatnonzero(ea); seg = np.array_split(b, 8); cen = np.array([q.mean() for q in seg]); amp = np.empty((len(P), n)); tap = np.hanning(33); f = (np.arange(n) - n // 2) / n
        for k in range(len(P)):
            i, j = int(round(pr[k])) % n, int(round(pa[k])); cols = (np.arange(-16, 17) + j) % n; y = np.zeros(n, complex); y[cols] = img[i, cols] * tap
            F = np.fft.fftshift(np.fft.fft(y)) * np.exp(2j * np.pi * f * pa[k]) / np.where(ea > 0, ea, 1); g = np.array([abs(F[q].mean()) for q in seg]); amp[k] = np.interp(np.arange(n), cen, g / g.mean())
    Ra, Rr = resp(ea, pa, amp), resp(er, pr); return ((Rr * A[:, None]).T @ Ra).astype(np.complex64)


def u_stat(im, lo, hi, confs):
    r, c = lp.grid(*im.shape); sp = lp.spectrum(im); cache = {}; o = []
    for k in confs:
        n, w, sf, est = UCONF[k]; z = np.linspace(-n / 2, n / 2, 599); g = np.abs(z) >= GUARD
        if (w, sf) not in cache: m, s = lp.pair_bank(lo, hi, n, w, sf); cache[w, sf] = lp.looks(sp, m), lp.looks(sp, s)
        dy, dx = lp.pair_shifts(*cache[w, sf], r, c, est); Y = dx + 1j * dy; T = lp.focus(Y - Y.mean(1, keepdims=True), z); p = T.sum(0)
        o += [p[g].max() / np.median(p[g]), np.mean(T[:, g].max(1) / np.median(T[:, g], 1))]
    return np.array(o)


def family(img, asp):
    """Fitted stationary generator: returns draw(rng). asp False = Y1, True = Y2. Conditional on the points found in `img`."""
    P, res, ea, er = clean(img); pt = points_image(img, P, ea, er, asp); rs = res.astype(np.complex64); sc = np.sqrt((np.abs(rs) ** 2).mean())

    def draw(rng):
        q = lp.surrogate(rs, rng); return (pt + q * np.float32(sc / np.sqrt((np.abs(q) ** 2).mean()))).astype(np.complex64)
    return draw, dict(n_points=len(P), point_energy=float(1 - (np.abs(res) ** 2).sum() / (np.abs(img) ** 2).sum()))


CONFS = ("primary", "s20_pc")


def ranks(real, N):
    """Upper and lower conditional predictive ranks, ties and the observation included."""
    B = len(N) + 1; return [[float((1 + (N[:, j] >= real[j]).sum()) / B), float((1 + (N[:, j] <= real[j]).sum()) / B)] for j in range(len(real))]


def band512(key): b = lp.support(crop(key, 2048)); return round(b[0] / 4), round(b[1] / 4)


def run_Y(key, draws=499):
    img = crop(key, 512); lo, hi = band512(key); real = u_stat(img, lo, hi, CONFS); o = dict(test="Y", scene=key, draws=draws, confs=CONFS, stats=["stacked", "patch"], real=real.tolist())
    for f, nm in enumerate(("Y0", "Y1", "Y2")):
        rng = np.random.default_rng([51, list(SCENES).index(key), f]); info = {}
        if f: draw, info = family(img, f == 2)
        else: draw = lambda r: lp.surrogate(img, r)
        N = np.array([u_stat(draw(rng), lo, hi, CONFS) for _ in range(draws if f else 199)]); o[nm] = dict(info, ranks=ranks(real, N), q=np.quantile(N, [.025, .5, .975], 0).tolist(), draws=len(N))
    save(f"test_Y_{key}", o)


def run_Ycal(key, outer=60, inner=59):
    """Does refitting keep the ranks honest? Pseudo-scenes drawn from the fitted Y1 family, refitted from scratch. Then a moving pseudo-scene: is motion absorbed?"""
    img = crop(key, 512); lo, hi = band512(key); draw, _ = family(img, False); rng = np.random.default_rng([52, list(SCENES).index(key)]); R = []
    for _ in range(outer):
        ps = draw(rng); d, _i = family(ps, False); R.append(ranks(u_stat(ps, lo, hi, CONFS), np.array([u_stat(d(rng), lo, hi, CONFS) for _ in range(inner)])))
    o = dict(test="Ycal", scene=key, outer=outer, inner=inner, upper_ranks=[[q[0] for q in r] for r in R], motion={})
    for px in (1., 4.):
        for c in (2, 3):
            ps = lp.inject_motion(draw(rng), lambda w: px * np.sin(2 * np.pi * c * w), lo, hi)
            o["motion"][f"{px:g}px_{c}cyc"] = {nm: ranks(u_stat(ps, lo, hi, CONFS), np.array([u_stat(d(rng), lo, hi, CONFS) for _ in range(199)])) for nm, d in (("Y1", family(ps, False)[0]), ("Y2", family(ps, True)[0]))}
    save(f"test_Ycal_{key}", o)


def run_Z(key, n_sur=4):
    img = crop(key, 2048); lo, hi = lp.support(img); r, c = lp.grid(*img.shape); i, j = r // 64, c // 64; o = dict(test="Z", scene=key, surrogates=n_sur); rng = np.random.default_rng([53, list(SCENES).index(key)]); sur = [lp.surrogate(img, rng) for _ in range(n_sur)]
    for n in (11, 32):
        z = lp.zaxis(n, 1101); bank = lp.adjacent_bank(lo, hi, n, .8)
        for est in ("phasecorr", "ncc"):
            inc = lambda im: lp.adjacent_increments(lp.looks(lp.spectrum(im), bank), r, c, est); X = inc(img); XS = [inc(s) for s in sur]; res = {}
            for halo in (4, 8):
                for excl in (False, True):
                    folds = []
                    for a in (0, 16):
                        for b in (0, 16):
                            va = (i >= a) & (i < a + 16) & (j >= b) & (j < b + 16); tr = ~((i >= a - halo) & (i < a + 16 + halo) & (j >= b - halo) & (j < b + 16 + halo)); ok = lambda M: ~(np.abs(M) > 8).any(1) if excl else np.ones(len(M), bool)
                            A, B = X[tr & ok(X)], X[va & ok(X)]; S = np.concatenate([M[tr & ok(M)] for M in XS]); cov = lambda M: (M - M.mean(0)).T @ (M - M.mean(0)) / len(M); f = {}
                            for cen in (True, False):
                                Q = B - B.mean(0) if cen else B; obs = lp.focus(lp.analytic(lp.poly_resid(np.cumsum(Q, 1), 2)), z).mean(0); d = {}
                                v0 = float(np.trace(cov(A)) / (n - 1)); mods = dict(measured=cov(A) if cen else A.T @ A / len(A), surrogate=cov(S) if cen else S.T @ S / len(S), independent=v0 * cov_models(n, 1., 0), shared_look=None)
                                for nm, M in mods.items():
                                    if nm == "shared_look":
                                        M = np.zeros((n, n)); k = np.arange(1, n); M[k, k] = v0; M[k[1:], k[1:] - 1] = M[k[1:] - 1, k[1:]] = -v0 / 2
                                    p = predicted_profile(M, z); d[nm] = dict(peak=float(z[p.argmax()]), power_ratio=float(p.sum() / obs.sum()), E=float(np.linalg.norm(p / p.sum() - obs / obs.sum()) / np.linalg.norm(obs / obs.sum())))
                                f["centred" if cen else "uncentred"] = dict(obs_peak=float(z[obs.argmax()]), models=d)
                            folds.append(dict(n_train=int(len(A)), n_valid=int(len(B)), **f))
                    res[f"halo{halo}_{'excl8' if excl else 'all'}"] = folds
            o[f"{n}_{est}"] = res
    save(f"test_Z_{key}", o)


if __name__ == "__main__":
    globals()["run_" + sys.argv[1]](sys.argv[2]); print(*sys.argv[1:], flush=True)
