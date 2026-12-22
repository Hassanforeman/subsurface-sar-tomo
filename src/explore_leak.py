#!/usr/bin/env python3
"""explore_leak.py - are the deep layers copies of one slow curve? Overlapping half-band looks give a slow shift series. The Fourier transform of a short piece of a slow curve leaks into all higher frequencies in proportion to the mismatch of its two ends, so every "depth" shows the same map.
Prints: rank correlation of the maps at 6 and 16 cycles; of the map at 16 cycles with the end mismatch alone, |last reading - first reading| after the straight line is removed; area hot in at least 8 of 15 layers without and with a Hann taper on the series; median strength at 16 cycles relative to 2 cycles, without and with taper; and the first two for series that are independent from pair to pair.
Usage: explore_leak.py <kind> <seed or file> <window> <separation>"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_shafts as th, tests_surface as ts
from explore_glitch import detrend, per
from scipy.stats import spearmanr


def layers(f, taper=False, Z=range(2, 17)):
    n = len(f); f = f * (np.hanning(n + 2)[1:-1][:, None, None] if taper else 1); return np.abs(np.tensordot(np.exp(-2j * np.pi * np.outer(list(Z), np.arange(n)) / n), f, 1))


if __name__ == "__main__":
    kind, s, w, sep = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]); V = detrend(ts.track(th.image(kind, s), sep, w)[(slice(None), *ts.IN)])
    g = (slice(None, None, 8),) * 2; rho = lambda a, b: round(float(spearmanr(a[g].ravel(), b[g].ravel())[0]), 2); A, H = layers(V), layers(V, True); end = np.abs(V[-1] - V[0]); ar = lambda B: round(float((per(B) >= 8).mean()), 4)
    rng = np.random.default_rng(1); G = detrend(np.stack([ts.bf(rng.standard_normal(V.shape[1:]), w) + 1j * ts.bf(rng.standard_normal(V.shape[1:]), w) for _ in range(len(V))])); I = layers(G)
    print(kind, os.path.basename(s), "window", w, "sep", sep, "| layer 6 v 16:", rho(A[4], A[14]), "| layer 16 v ends:", rho(A[14], end), "layer 6 v ends:", rho(A[4], end), "| shaft area plain", ar(A), "taper", ar(H), "| layer 6 v 16 with taper:", rho(H[4], H[14]), "| strength 16/2 plain", round(float(np.median(A[14]) / np.median(A[0])), 4), "taper", round(float(np.median(H[14]) / np.median(H[0])), 6), "| independent series: 6 v 16", rho(I[4], I[14]), "area", ar(I))
