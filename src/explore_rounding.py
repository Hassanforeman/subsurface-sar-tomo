#!/usr/bin/env python3
"""explore_rounding.py - exploratory: which processing step gives noise maps rounded outlines? Development only; no correlation with a published map is computed.
Measures: texture distance to the four "second Sphinx" maps (as test N3) and axis index = share of gradient energy within 10 degrees of either axis, on maps smoothed by 1 and by 3 cells.
Usage: explore_rounding.py targets_n4.npz out.json <variant> <blocks>"""
import json, os, sys, numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, convolve1d, uniform_filter, zoom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4
from test_n3_texture import feats, dist
box = uniform_filter


def axis(m, s):
    g = gaussian_filter(np.asarray(m, float), s); y, x = np.gradient(g); e = x * x + y * y; a = np.abs(np.rad2deg(np.arctan2(y, x))) % 90; return float(e[(a < 10) | (a > 80)].sum() / (e.sum() + 1e-12))


def hann(x, w, mode="wrap"):
    for ax, n in enumerate(w): k = np.hanning(2 * n + 1)[1:-1]; x = convolve1d(x, (k / k.sum()).astype(np.float32), axis=ax, mode="wrap")
    return x


def gauss(x, w, mode="wrap"):
    for ax, n in enumerate(w): x = gaussian_filter1d(x, n / 12 ** .5, axis=ax, mode="wrap")
    return x


def coarse(V, w, f):
    sy, sx = max(1, w[0] // f), max(1, w[1] // f); H, W = V.shape[1:]; c = V[:, :H // sy * sy:sy, :W // sx * sx:sx]; out = np.empty((len(V), H, W), np.complex64)
    for i, a in enumerate(c): z = (zoom(a.real, (H / a.shape[0], W / a.shape[1]), order=3, mode="grid-wrap", grid_mode=True) + 1j * zoom(a.imag, (H / a.shape[0], W / a.shape[1]), order=3, mode="grid-wrap", grid_mode=True)); out[i] = z[:H, :W]
    return out


def run(variant, blocks, T, sd, per=60):
    D, A1, A3 = [], [], []
    for b in range(blocks):
        rng = np.random.default_rng([71, b]); s = n4.settings(rng); img = n4.noise(n4.SHAPE, rng); n4.uniform_filter = dict(hann=hann, gauss=gauss).get(variant, box)
        V = n4.dense_shifts(img, s["sep"], s["w"]); V = coarse(V, s["w"], int(variant[6:])) if variant.startswith("coarse") else V; B = n4.block(V, s["deg"], s["part"])
        if variant == "after": B = np.stack([gaussian_filter(x, 6, mode="wrap") for x in B])
        if variant == "power": B = B ** 2
        for _ in range(per):
            m, k = n4.cut(B, rng)
            if np.isfinite(m).all(): D.append(dist(feats(m)[None], T, sd)[0]); A1.append(axis(m, 1)); A3.append(axis(m, 3))
        print(variant, b, flush=True)
    D = np.array(D); near = D.min(1) <= .6
    return dict(variant=variant, cuts=len(D), share_near=float(near.mean()), median_distance=np.median(D, 0).tolist(), axis1=np.quantile(A1, [.1, .5, .9]).tolist(), axis3=np.quantile(A3, [.1, .5, .9]).tolist(), axis1_near=np.quantile(np.array(A1)[near], [.1, .5, .9]).tolist() if near.any() else None, axis3_near=np.quantile(np.array(A3)[near], [.1, .5, .9]).tolist() if near.any() else None)


if __name__ == "__main__":
    z = np.load(sys.argv[1]); M = z["maps"]; T = np.array([feats(m) for m in M[:4]])
    if sys.argv[3] == "published": o = dict(names=z["names"][:4].tolist(), axis1=[axis(m, 1) for m in M[:4]], axis3=[axis(m, 3) for m in M[:4]], held_axis1=np.quantile([axis(m, 1) for m in M[5:]], [.1, .5, .9]).tolist(), held_axis3=np.quantile([axis(m, 3) for m in M[5:]], [.1, .5, .9]).tolist())
    else: o = run(sys.argv[3], int(sys.argv[4]), T, z["sd"])
    json.dump(o, open(sys.argv[2], "w"), indent=1); print(o)
