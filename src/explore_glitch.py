#!/usr/bin/env python3
"""explore_glitch.py - are upright "shafts" short jumps in the measured shifts? A spike in a series has the same strength at every frequency, that is, at every "depth".
Prints, for one image: area hot in at least 8 of 15 layers (2% of pixels are hot in each); part of the energy of a pixel's series that lies in its strongest 5 consecutive pairs of 64, in shafts and elsewhere; the same area after jumps are removed; and for Gaussian series with the same smoothing window and no jumps.
Usage: explore_glitch.py <kind> <seed or file> <window> <separation>"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_shafts as th, tests_surface as ts
n4 = ts.n4


def lay(V, part="complex"): B = n4.block(V.astype(np.complex64), 1, part)[th.LAY]; B = B[(slice(None), *ts.IN)] if B.shape[1] == ts.N else B; return B / B.mean((1, 2), keepdims=True)
def per(B): return (B >= np.quantile(B, .98, axis=(1, 2), keepdims=True)).sum(0)
def detrend(V): t = np.linspace(-1, 1, len(V)); Q = np.linalg.qr(np.stack([t * 0 + 1, t], 1))[0]; f = V.reshape(len(V), -1); return (f - Q @ (Q.T @ f)).reshape(V.shape).astype(np.complex64)
def top(V, n=5): e = np.abs(detrend(V)) ** 2; c = np.cumsum(np.concatenate([np.zeros((1, *e.shape[1:]), e.dtype), e]), 0); return (c[n:] - c[:-n]).max(0) / c[-1]


def repair(V, k=4.):
    """Readings more than k robust deviations from the pixel's own median are replaced by that median."""
    out = []
    for x in (V.real, V.imag): m = np.median(x, 0); s = 1.4826 * np.median(np.abs(x - m), 0); out.append(np.where(np.abs(x - m) > k * s, m, x))
    return (out[0] + 1j * out[1]).astype(np.complex64)


if __name__ == "__main__":
    kind, s, w, sep = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]); V = ts.track(th.image(kind, s), sep, w)[(slice(None), *ts.IN)]; c = per(lay(V)); m = c >= 8; T = top(V); R = repair(V); cr = per(lay(R))
    rng = np.random.default_rng(1); G = np.stack([ts.bf(rng.standard_normal(V.shape[1:]), w) + 1j * ts.bf(rng.standard_normal(V.shape[1:]), w) for _ in range(len(V))]); g = per(lay(G)); a = np.abs(detrend(V)); q = np.quantile(a, .5)
    print(kind, os.path.basename(s), "window", w, "sep", sep, "| area", round(m.mean(), 4), "| energy in top 5 of 64: shafts", round(float(np.median(T[m])), 2), "all", round(float(np.median(T)), 2), "Gaussian", round(float(np.median(top(G))), 2), "| after repair area", round((cr >= 8).mean(), 4), "readings replaced", round(float((R != V).mean()), 4), "| Gaussian area", round((g >= 8).mean(), 5), "| rms shift shafts/all", round(float(np.median(a.std(0)[m]) / np.median(a.std(0))), 1), "clipped readings", round(float((np.abs(V.real) >= 1).mean()), 5))
