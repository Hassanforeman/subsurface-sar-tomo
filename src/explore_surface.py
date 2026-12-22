#!/usr/bin/env python3
"""explore_surface.py - exploratory: do bright patches in the depth maps sit on bright surface?
For real crops: tracking as test N4 (box windows 48, 64, 96; separations 0.05, 0.1, 0.2; 64 pairs), depth 2 to 16 cycles, every depth divided by its mean, averaged over depth.
x: brightness of the surface in the same window: log mean power, and log peak/mean power. Spearman r over a grid one window apart. Reference: the same maps against the surface shifted by at least 150 pixels (all shifts on a 64-pixel grid).
Top: share of the brightest 2% of the depth map that lies on the most peaked 10% of the surface (10% expected).
Usage: explore_surface.py crop.npy out.json"""
import json, os, sys, numpy as np
from scipy.ndimage import uniform_filter
from scipy.stats import rankdata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4

img = np.load(sys.argv[1]).astype(np.complex64); p = np.abs(img) ** 2; out = []
rk = lambda x: (lambda r: (r - r.mean()) / r.std())(rankdata(x))
for w in (48, 64, 96):
    m = uniform_filter(p, w, mode="wrap"); pk = np.log(np.sqrt(uniform_filter(p * p, w, mode="wrap")) / m); S = dict(power=np.log(m), peaked=pk)
    for sep in (.05, .1, .2):
        V = n4.dense_shifts(img, sep, (w, w), K=64)
        for part in ("az", "complex"):
            B = n4.block(V, 1, part)[(n4.ZS >= 2)]; D = (B / B.mean((1, 2), keepdims=True)).mean(0); o = dict(window=w, sep=sep, part=part)
            y, x = np.mgrid[w // 2:img.shape[0] - w // 2:w, w // 2:img.shape[1] - w // 2:w]; d = rk(D[y, x].ravel())
            for k, s in S.items():
                r = float((d * rk(s[y, x].ravel())).mean()); null = [float((d * rk(np.roll(s, (a, b), (0, 1))[y, x].ravel())).mean()) for a in range(0, img.shape[0], 64) for b in range(0, img.shape[1], 64) if min(a, img.shape[0] - a) >= 150 or min(b, img.shape[1] - b) >= 150]
                o[k] = dict(r=r, rank=float((1 + sum(abs(q) >= abs(r) for q in null)) / (len(null) + 1)))
            hot = D >= np.quantile(D, .98); o["top_on_peaked"] = float((pk[hot] >= np.quantile(pk, .9)).mean()); o["top_on_least_peaked"] = float((pk[hot] <= np.quantile(pk, .1)).mean()); out.append(o); print(o, flush=True)
json.dump(out, open(sys.argv[2], "w"), indent=1)
