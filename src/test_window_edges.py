#!/usr/bin/env python3
"""test_window_edges.py - exploratory: what does one bright point look like in a map made with a sliding box window?
One point (amplitude 30) in unit speckle, still or moving 2 pixels in azimuth at 3.2 cycles before the looks are formed. Dense tracking and depth transform of test N4, 32 pairs, separation 0.1.
Usage: test_window_edges.py out.json maps.npz [ncc]     ncc: properly normalised cross-correlation (tests_surface.track) in place of the unnormalised local covariance of test N4"""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4
lp = n4.lp
H, W, C, TOL = 224, 256, (112, 128), 4


def scene(kind, rng):
    g = n4.noise((H, W), rng); lo, hi = lp.support(g)
    if kind == "none": return g
    p = np.zeros((H, W), np.complex64); p[C] = 1; S = lp.spectrum(p); S[:, :lo] = 0; S[:, hi:] = 0; p = np.fft.ifft(np.fft.ifftshift(S, axes=1), axis=1); p = (30 * p / np.abs(p).max()).astype(np.complex64)
    k = np.exp(-.5 * np.arange(-4, 5) ** 2); q = np.zeros_like(p); q[C[0] - 4:C[0] + 5] = k[:, None] * p[C[0]]
    if kind == "moving": ph = rng.uniform(0, 2 * np.pi); q = lp.inject_motion(q, lambda u: 2 * np.cos(2 * np.pi * 3.2 * u + ph), lo, hi)
    return (g + q).astype(np.complex64)


def level(img, w, ncc=False):
    if ncc: import tests_surface as ts; ts.K = 32
    B = n4.block(ts.track(img, .1, w) if ncc else n4.dense_shifts(img, .1, w, K=32), 1, "az"); i = int(np.argmin(np.abs(n4.ZS - 3.25))); return B[i]


if __name__ == "__main__":
    out, maps = [], {}
    for w in ((48, 24), (48, 48), (48, 72), (24, 48), (72, 48)):
        for kind in ("none", "still", "moving"):
            r = []; A = 0
            for s in range(16):
                m = level(scene(kind, np.random.default_rng([31, s])), w, len(sys.argv) > 3); A = A + m / 16; hy, hx = w[0] // 2, w[1] // 2
                y, x = np.mgrid[:H, :W]; dy, dx = np.abs(y - C[0]), np.abs(x - C[1]); near = (dy <= hy + 14) & (dx <= hx + 14); i = np.argmax(np.where(near, m, -1)); py, px = np.unravel_index(i, m.shape); a, b = abs(py - C[0]), abs(px - C[1])
                core = (dy <= hy // 2) & (dx <= hx // 2); rim = near & (dy <= hy + TOL) & (dx <= hx + TOL) & ((dy >= hy - TOL) | (dx >= hx - TOL)); far = (dy > hy + 20) | (dx > hx + 20)
                r.append([a, b, int((abs(a - hy) <= TOL and b <= hx + TOL) or (abs(b - hx) <= TOL and a <= hy + TOL)), m[core].mean(), m[rim].mean(), m[far].mean()])
                if s == 0: maps[f"{kind}_{w[0]}_{w[1]}"] = m
            r = np.array(r, float); maps[f"mean_{kind}_{w[0]}_{w[1]}"] = A
            o = dict(window_range_azimuth=w, kind=kind, median_offset_range=float(np.median(r[:, 0])), median_offset_azimuth=float(np.median(r[:, 1])), peak_on_rim=int(r[:, 2].sum()), of=16, core=float(np.median(r[:, 3])), rim=float(np.median(r[:, 4])), background=float(np.median(r[:, 5]))); out.append(o); print(o, flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1); np.savez_compressed(sys.argv[2], **maps)
