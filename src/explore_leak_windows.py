#!/usr/bin/env python3
"""explore_leak_windows.py - which shapes of look give the shafts? As explore_leak_taper.py (half-band looks, separation 0.05, 64 pairs, window 64, straight line removed), normalised correlation only, for ten common shapes. Exploratory, after the test.
Prints for each shape: its value at the edge; rank correlation of the layer at 16 cycles with |last - first|; area hot in at least 8 of 15 layers. Usage: explore_leak_windows.py <kind> <seed or file>"""
import os, sys, numpy as np
from scipy.signal import windows as sw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_leak as tl, tests_surface as ts, tests_shafts as th
from explore_glitch import detrend
from explore_leak import layers
lp = ts.lp
SHAPES = dict(Hann=np.hanning, Blackman=np.blackman, Kaiser6=lambda n: np.kaiser(n, 6), Tukey50=lambda n: sw.tukey(n, .5), Tukey20=lambda n: sw.tukey(n, .2), Hamming=np.hamming,
              Kaiser25=lambda n: np.kaiser(n, 2.5), Taylor35=lambda n: sw.taylor(n, 5, 35, True), Taylor30=lambda n: sw.taylor(n, 4, 30, True), rectangular=np.ones)
if __name__ == "__main__":
    kind, s = sys.argv[1:3]; z = th.image(kind, s); base = lp.looks; o = []
    for name, tap in SHAPES.items():
        lp.looks = lambda sp, b, tap=tap: base(sp, b, tap); U = detrend(ts.track(z, .05, 64)[(slice(None), *ts.IN)]); A = layers(U); w = tap(400)
        o.append(f"{name} {w[0] / w.max():.3f}: {tl.rho(A[14], np.abs(U[-1] - U[0])):.2f}; {100 * tl.area(A):.2f}%")
    print(kind, os.path.basename(s), "|", " | ".join(o))
