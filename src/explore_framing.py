#!/usr/bin/env python3
"""explore_framing.py - exploratory: are the published maps bright in the middle because someone framed what stood out?
Same processing and display choices as test N4 on noise. A cut is centred at random, or on the brightest spot (map smoothed by 12 pixels), as a person would do. 'stones': 12 bright points scattered over 60 x 60 pixels in noise, at rest. 'glint': the same, each stone being 6 still points within 10 pixels.
'moving': stones that share a motion of 1.5 pixels at 2 to 4 cycles, put in before the looks.
Measures: edge/centre brightness; texture distance to the four maps. No correlation with a published map is computed.
Usage: explore_framing.py targets_n4.npz out.json <noise|stones|glint|moving> <random|framed> <blocks> [box|gauss|hann]    (shape of the tracking window)"""
import copy, json, os, sys, numpy as np
from scipy.ndimage import gaussian_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4
from test_n3_texture import feats, dist
lp = n4.lp


def edge(m): return float(np.median(np.r_[m[:6].ravel(), m[-6:].ravel(), m[:, :6].ravel(), m[:, -6:].ravel()]) / (np.median(m[32:96, 48:144]) + 1e-6))


class Framed:
    """Random generator that returns a chosen centre where cut() draws one."""
    def __init__(s, rng, c): s.r, s.c = rng, c
    def uniform(s, a, b): return s.c[0] if (a, b) == (0, n4.SHAPE[0]) else s.c[1] if (a, b) == (0, n4.SHAPE[1]) else s.r.uniform(a, b)
    def __getattr__(s, k): return getattr(s.r, k)


def stones(rng, kind="stones"):
    g = n4.noise(n4.SHAPE, rng); lo, hi = lp.support(g); H, W = n4.SHAPE; p = np.zeros((H, W), np.complex64); c = rng.integers(100, H - 100), rng.integers(100, W - 100)
    for _ in range(12):
        y, x, a = c[0] + rng.integers(-30, 31), c[1] + rng.integers(-30, 31), rng.uniform(5, 30)
        for _ in range(6 if kind == "glint" else 1): dy, dx = (rng.integers(-1, 2), rng.integers(-10, 11)) if kind == "glint" else (0, 0); p[y + dy, x + dx] += a * rng.uniform(.3, 1) * np.exp(2j * np.pi * rng.uniform())
    S = lp.spectrum(p); S[:, :lo] = 0; S[:, hi:] = 0; p = np.fft.ifft(np.fft.ifftshift(S, axes=1), axis=1) * W / (hi - lo); p = (2.5 * (gaussian_filter(p.real, (1, 0)) + 1j * gaussian_filter(p.imag, (1, 0)))).astype(np.complex64)
    if kind == "moving": cy, ph = rng.uniform(2, 4), rng.uniform(0, 2 * np.pi); p = lp.inject_motion(p, lambda u: 1.5 * np.cos(2 * np.pi * cy * u + ph), lo, hi)
    return (g + p).astype(np.complex64)


if __name__ == "__main__":
    import explore_rounding as er
    win = sys.argv[6] if len(sys.argv) > 6 else "box"; n4.uniform_filter = dict(gauss=er.gauss, hann=er.hann).get(win, n4.uniform_filter)
    z = np.load(sys.argv[1]); M = z["maps"]; T = np.array([feats(m) for m in M[:4]]); src, how, nb = sys.argv[3], sys.argv[4], int(sys.argv[5]); E, D, keep = [], [], []; best = []
    for b in range(nb):
        rng = np.random.default_rng([72, b]); s = n4.settings(rng); B = n4.block(n4.dense_shifts(n4.noise(n4.SHAPE, rng) if src == "noise" else stones(rng, src), s["sep"], s["w"]), s["deg"], s["part"])
        L = B / B.mean((1, 2), keepdims=True)
        for i in range(60):
            q = rng
            if how == "framed": k0 = n4.cut(B, copy.deepcopy(rng))[1]; r = slice(min(k0["z"], len(L) - k0["n"]), None if k0["z"] + k0["n"] >= len(L) else k0["z"] + k0["n"]) if k0["kind"] == "level" else slice(0, k0["z1"] + 1); g = gaussian_filter(L[r].mean(0), 12, mode="wrap"); q = Framed(rng, np.unravel_index(g.argmax(), g.shape))
            m, k = n4.cut(B, q)
            if np.isfinite(m).all(): E.append(edge(m)); D.append(dist(feats(m)[None], T, z["sd"])[0])
            best.append(m) if edge(m) <= .28 and D[-1].min() <= .6 and np.isfinite(m).all() else None
            if len(keep) < 60 and i % 10 == 0: keep.append(m)
        print(src, how, b, flush=True)
    E, D = np.array(E), np.array(D); o = dict(window=win, source=src, centre=how, cuts=len(E), edge_quantiles=np.quantile(E, [.05, .1, .25, .5, .9]).tolist(), share_below_028=float((E <= .28).mean()), share_near=float((D.min(1) <= .6).mean()), share_both=float(((D.min(1) <= .6) & (E <= .28)).mean()), published_edge=[edge(m) for m in M[:4]])
    json.dump(o, open(sys.argv[2], "w"), indent=1); np.savez_compressed(sys.argv[2][:-5] + ".npz", maps=np.array(keep, np.float32), alike=np.array(best[:80], np.float32), edge=E, d=D); print(o)
