#!/usr/bin/env python3
"""explore_leak_robust.py - does the leak result (docs/RESULTS_LEAK) hold for other look widths, separations, numbers of pairs and ways of removing the trend? Exploratory; window 64, complex shift.
Prints per case: rank correlation of the layer at 16 cycles with |last - first| (of the series as transformed), shaft area, and the part of all readings at the one-pixel limit. Usage: explore_leak_robust.py <kind> <seed or file> <look width>"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_leak as tl, tests_surface as ts, tests_shafts as th
from explore_glitch import detrend
from explore_leak import layers
if __name__ == "__main__":
    kind, s, half = sys.argv[1], sys.argv[2], float(sys.argv[3]); z = th.image(kind, s)
    for sep in (.025, .05, .1, .2):
        V = ts.track(z, sep, 64, half)[(slice(None), *ts.IN)]; o = []
        for name, U in (("line removed", detrend(V)), ("mean removed", V - V.mean(0)), ("nothing removed", V)): A = layers(U); o.append(f"{name}: {tl.rho(A[14], np.abs(U[-1] - U[0])):.2f}, {100 * tl.area(A):.1f}%")
        print(kind, os.path.basename(s)[:12], "look width", half, "separation", sep, "|", " | ".join(o), "| at limit", round(float((np.abs(V.real) >= .999).mean()), 3), flush=True)
