#!/usr/bin/env python3
"""tests_shafts.py - does a surface at rest give upright "shafts" in a depth block, and does their size follow the tracking window?
Block: normalised tracker of tests_surface.py, 64 pairs, separation 0.05, complex shift; 15 layers at 2, 3 ... 16 cycles, each divided by its mean.
Shaft: at least 100 connected pixels, each of which is among the brightest 2% in at least 8 of the 15 layers.
Usage: tests_shafts.py <kind> <seed or file> <window> out.json     kind: noise | smooth | mild | stones | surrogate (of stones) | real"""
import json, os, sys, numpy as np
from scipy.ndimage import label, find_objects
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_surface as ts, pyramid_surface as ps
n4 = ts.n4; lp = n4.lp
LAY = [int(np.argmin(abs(n4.ZS - z))) for z in range(2, 17)]
MILD = dict(sigma=.7, stone=1.5)


def image(kind, s):
    if kind == "real": return np.load(s).astype(np.complex64)
    s = int(s)
    if kind == "noise": return n4.noise((ts.N, ts.N), np.random.default_rng([90, s]))
    if kind == "surrogate": return lp.surrogate(ps.make(s, "stones", **MILD), np.random.default_rng([91, s]))
    return ps.make(s, "smooth") if kind == "smooth" else ps.make(s, "stones", **(MILD if kind == "mild" else {}))


def vol(img, w, sep=.05, part="complex"): B = n4.block(ts.track(img, sep, w), 1, part)[LAY][(slice(None), *ts.IN)]; return B / B.mean((1, 2), keepdims=True)


def shafts(B, q=.98, need=8):
    c = (B >= np.quantile(B, q, axis=(1, 2), keepdims=True)).sum(0); L, _ = label(c >= need); o = []
    for i, s in enumerate(find_objects(L)):
        a = int((L[s] == i + 1).sum())
        if a >= 100: o.append(dict(area=a, range=s[0].stop - s[0].start, azimuth=s[1].stop - s[1].start, y=s[0].start, x=s[1].start, layers=int(c[s].max())))
    return sorted(o, key=lambda d: -d["area"]), c


def run(kind, s, w):
    z = image(kind, s); S, c = shafts(vol(z, w)); pk = ts.peaked(z, w)[ts.IN]; hi = pk >= np.quantile(pk, .9); m = c >= 8
    return dict(kind=kind, seed=str(os.path.basename(str(s))), window=w, n=len(S), area=float(m.mean()), on_peaked=float(hi[m].mean()) if m.any() else None, shafts=S[:12])


if __name__ == "__main__": o = run(sys.argv[1], sys.argv[2], int(sys.argv[3])); json.dump(o, open(sys.argv[4], "w"), indent=1); print({k: v for k, v in o.items() if k != "shafts"}, [(d["azimuth"], d["range"], d["layers"]) for d in o["shafts"][:4]])
