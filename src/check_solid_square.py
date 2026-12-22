#!/usr/bin/env python3
"""check_solid_square.py - repeat, with the normalised correlation of tests_surface.py, of the second analyst's experiment: does a solid bright patch at rest get bright borders?
Input as in that experiment: unit speckle plus a 13 x 13 pixel patch of independent speckle with RMS 8, no motion. 16 images. Usage: check_solid_square.py out.json maps.npz"""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_surface as ts, test_n4_slices as n4
N, C = 192, 96; out, M = [], {}
for kind in ("empty", "square"):
    for w in ((32, 12), (32, 24), (32, 36), (32, 48)):
        r = []; A = 0
        for i in range(16):
            rng = np.random.default_rng([61, i]); z = n4.noise((N, N), rng); q = n4.noise((N, N), rng); m = np.zeros((N, N)); m[C - 6:C + 7, C - 6:C + 7] = 8 if kind == "square" else 0; img = (z + q * m).astype(np.complex64)
            D = np.abs(ts.flat(ts.track(img, .1, w), "complex")); A = A + D / 16; p = D[C - 3:C + 4].mean(0); L, R = C - 1 - np.arange(40), C + 1 + np.arange(40); a, b = p[L], p[R]; r.append([1 + a.argmax() + 1 + b.argmax(), a.max() / p[C - 2:C + 3].mean(), b.max() / p[C - 2:C + 3].mean(), p[C - 2:C + 3].mean() / np.median(D)])
        r = np.median(r, 0); o = dict(input=kind, window_range_azimuth=w, separation=float(r[0]), left_over_centre=float(r[1]), right_over_centre=float(r[2]), centre_over_background=float(r[3])); out.append(o); M[f"{kind}_{w[1]}"] = A.astype(np.float32); print(o, flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1); np.savez_compressed(sys.argv[2], **M)
