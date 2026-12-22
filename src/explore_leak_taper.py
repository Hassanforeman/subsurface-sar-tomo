#!/usr/bin/env python3
"""explore_leak_taper.py - which ingredient makes the shafts: the tracker or the edge of the looks? Two trackers (normalised correlation of tests_surface.py; optical flow of cross_tracker.py) times three look shapes (Hann, Hamming, rectangular), half-band looks, separation 0.05, 64 pairs, window 64. Exploratory.
Prints: rank correlation of the layer at 16 cycles with |last - first|; area hot in at least 8 of 15 layers; strength of layer 16 relative to layer 2. Usage: explore_leak_taper.py <kind> <seed or file>"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_leak as tl, tests_surface as ts, tests_shafts as th, cross_tracker as ct
from explore_glitch import detrend
from explore_leak import layers
lp = ts.lp
if __name__ == "__main__":
    kind, s = sys.argv[1:3]; z = th.image(kind, s); hann = lp.looks; o = []
    for name, tap in (("Hann", np.hanning), ("Hamming", np.hamming), ("rectangular", np.ones)):
        lp.looks = lambda sp, b, tap=tap: hann(sp, b, tap); V = ts.track(z, .05, 64)
        lo, hi = lp.support(z); sp = lp.spectrum(z); m, q = lp.pair_bank(lo, hi, 64, .5, .05); W = np.stack([ct.flow(lp.looks(sp, [a])[0].astype(np.float64), lp.looks(sp, [b])[0].astype(np.float64), 64).astype(np.complex64) for a, b in zip(m, q)])
        for t, X in (("correlation", V), ("optical flow", W)): U = detrend(X[(slice(None), *ts.IN)]); A = layers(U); o.append(f"{name}, {t}: {tl.rho(A[14], np.abs(U[-1] - U[0])):.2f}, {100 * tl.area(A):.2f}%, {np.median(A[14]) / np.median(A[0]):.3f}")
    print(kind, os.path.basename(s), " | ".join(o))
