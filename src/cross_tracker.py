#!/usr/bin/env python3
"""cross_tracker.py - do the surface result and the shaft result survive another tracker? The second analyst's processing: rectangular half-band looks, separation 1/32 of the band, 61 pairs, two-step least-squares optical flow (window 128, then w) limited to half a pixel, Hann taper on the series, 1 to 3.75 cycles in steps of 1/8, smoothing with sigma 2.
Written for whole scenes: the azimuth spectrum is cut to its occupied band and the looks are scaled to its length; otherwise as in that analyst's code. Exploratory.
Prints and saves: share of the hottest 2% (mean of the levelled layers) on the most peaked tenth of the surface, with p by shifts as in tests_surface.py, for the surface measured in the same window and in 16 pixels; and, for the untapered series, the rank correlation of the layer at 16 cycles with |last - first| and the shaft area, without and with the taper.
Usage: cross_tracker.py real <crop.npy> <range window> <azimuth window> out.json | noise <seed> <range window> <azimuth window> out.json"""
import json, os, sys, numpy as np
from scipy.fft import fft, ifft, fftshift, ifftshift
from scipy.ndimage import gaussian_filter, uniform_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_surface as ts
from explore_glitch import per
from explore_leak import layers
from scipy.stats import spearmanr
n4 = ts.n4; lp = n4.lp; RIM = 50


def flow(a, b, w):
    y, x = np.gradient((a + b) * .5)
    def solve(d, w):
        box = lambda u: uniform_filter(u, w, mode="reflect"); xx, xy, yy = box(x * x), box(x * y), box(y * y); reg = .01 * (xx + yy) + 1e-9; xx += reg; yy += reg; dx, dy = box(x * d), box(y * d); return (yy * dx - xy * dy + 1j * (xx * dy - xy * dx)) / (xx * yy - xy * xy)
    u = solve(a - b, 128); u += solve(a - b - x * u.real - y * u.imag, w); return u / np.maximum(1, 2 * abs(u))


def series(z, w):
    """z: range x azimuth, full band. Returns 61 x range x azimuth, azimuth + i range."""
    n = z.shape[1]; s = fftshift(fft(z, axis=1), axes=1); a = []
    for k in range(65): i = int(round(k * n / 128)); q = np.zeros_like(s); q[:, i:i + n // 2] = s[:, i:i + n // 2]; a.append(abs(ifft(ifftshift(q, axes=1), axis=1)).astype(np.float64))
    return np.stack([flow(m, v, w).astype(np.complex64) for m, v in zip(a, a[4:])])


def shares(D, pk):
    H, W = D.shape; hot = D >= np.quantile(D, .98); hi = pk >= np.quantile(pk, .9); y, x = np.nonzero(hot); S = [(i, j) for i in range(0, H, 32) for j in range(0, W, 32) if min(i, H - i) >= 150 and min(j, W - j) >= 150]; r = np.array([hi[y, x].mean()] + [hi[(y - i) % H, (x - j) % W].mean() for i, j in S]); return float(r[0]), float((1 + (r[1:] >= r[0]).sum()) / len(r))


if __name__ == "__main__":
    kind, s, wr, wa, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; z = np.load(s) if kind == "real" else n4.noise((768, 768), np.random.default_rng([97, int(s)])); lo, hi = lp.support(z.astype(np.complex64)); z = ifft(ifftshift(lp.spectrum(z)[:, lo:hi], axes=1), axis=1); z = z / np.sqrt(np.mean(abs(z) ** 2))
    V = series(z.astype(np.complex64), (wr, wa)); IN = (slice(RIM, -RIM),) * 2; F = np.exp(-2j * np.pi * np.outer(np.arange(8, 31) / 8, np.arange(61)) / 60) * np.hanning(61) / 30; h = V.reshape(61, -1); M = np.hypot(abs(F @ h), abs(F.conj() @ h)).reshape(23, *z.shape); M = gaussian_filter(M, (0, 2, 2))[(slice(None), *IN)]; D = (M / M.mean((1, 2), keepdims=True)).mean(0)
    p = abs(z).astype(np.float64) ** 2; pk = lambda w: np.sqrt(np.maximum(uniform_filter(p * p, w, mode="reflect"), 0))[IN] / uniform_filter(p, w, mode="reflect")[IN]; o = dict(window=[wr, wa]); o["share"], o["p"] = shares(D, pk((wr, wa))); o["share16"], o["p16"] = shares(D, pk(16))
    U = V[(slice(None), *IN)]; U = U - U.mean(0); A, T = layers(U), layers(U, True); g = (slice(None, None, 8),) * 2; o["ends"] = float(spearmanr(A[14][g].ravel(), abs(U[-1] - U[0])[g].ravel())[0]); o["shafts"] = float((per(A) >= 8).mean()); o["shafts_taper"] = float((per(T) >= 8).mean()); o["at_limit"] = float((abs(U + V[(slice(None), *IN)].mean(0)) >= .499).mean()); json.dump(o, open(out, "w"), indent=1); print(kind, os.path.basename(s), {k: (round(v, 3) if isinstance(v, float) else v) for k, v in o.items()})
