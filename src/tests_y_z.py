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


def run_Y(key, draws=999, confs=("primary", "s20_pc")):
    img = crop(key, 512); big = lp.support(crop(key, 2048)); lo, hi = round(big[0] / 4), round(big[1] / 4); real = u_stat(img, lo, hi, confs)
    P, res, ea, er = clean(img); o = dict(test="Y", scene=key, draws=draws, confs=confs, real=real.tolist(), n_points=len(P), point_energy=float(1 - (np.abs(res) ** 2).sum() / (np.abs(img) ** 2).sum()))
    for nm, asp in (("Y0", None), ("Y1", False), ("Y2", True)):
        rng = np.random.default_rng([32, list(SCENES).index(key), ("Y0", "Y1", "Y2").index(nm)])
        if asp is None: D = lambda: lp.surrogate(img, rng)
        else: pt = points_image(img, P, ea, er, asp); rs = res.astype(np.complex64); D = lambda: pt + lp.surrogate(rs, rng) * np.float32(np.sqrt((np.abs(rs) ** 2).mean()) / SC)
        SC = 1.0
        if asp is not None: SC = float(np.sqrt((np.abs(lp.surrogate(rs, np.random.default_rng(0))) ** 2).mean()))
        N = np.array([u_stat(D(), lo, hi, confs) for _ in range(draws)]); o[nm] = dict(p=[pval(real[j], N[:, j]) for j in range(len(real))], q=np.quantile(N, [.05, .5, .95], 0).tolist(), mean=N.mean(0).tolist(), sd=N.std(0).tolist())
    save(f"test_Y_{key}", o)


def run_Z(key):
    img = crop(key, 2048); lo, hi = lp.support(img); r, c = lp.grid(*img.shape); chk = ((r // 64 // 8) + (c // 64 // 8)) % 2 == 0; sur = lp.surrogate(img, np.random.default_rng([33, list(SCENES).index(key)])); o = dict(test="Z", scene=key)
    for n in (11, 32):
        z = lp.zaxis(n, 1101)
        for est in ("phasecorr", "ncc"):
            def inc(im):
                X = lp.adjacent_increments(lp.looks(lp.spectrum(im), lp.adjacent_bank(lo, hi, n, .8)), r, c, est); k = ~(np.abs(X) > 8).any(1); return X, k
            X, k = inc(img); XS, kS = inc(sur); A, B = X[chk & k], X[~chk & k]; A = A - A.mean(0); B = B - B.mean(0); C = XS[kS] - XS[kS].mean(0)
            obs = lp.focus(lp.analytic(lp.poly_resid(np.cumsum(B, 1), 2)), z).mean(0); obs /= obs.sum(); d = {}
            for nm, S in dict(measured=A.T @ A / len(A), surrogate=C.T @ C / len(C), independent=cov_models(n, 1., 0)).items():
                p = predicted_profile(S, z); p /= p.sum(); d[nm] = dict(peak=float(z[p.argmax()]), nrmse=float(np.sqrt(((p - obs) ** 2).mean()) / np.sqrt((obs ** 2).mean())))
            o[f"{n}_{est}"] = dict(obs_peak=float(z[obs.argmax()]), n=[len(A), len(B)], models=d)
    save(f"test_Z_{key}", o)


if __name__ == "__main__":
    globals()["run_" + sys.argv[1]](sys.argv[2]); print(*sys.argv[1:], flush=True)
