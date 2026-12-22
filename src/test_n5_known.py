#!/usr/bin/env python3
"""test_n5_known.py - test N5: known against unknown places. Does calibrating the many-slice processing on one known shaft help at another?
Rules: third addendum of docs/PREREGISTRATION_RECREATION_2026-12-22.md.
Usage: extract <sicd> <crop.npz> [row_corr col_corr] | run <crop.npz|speckle:SEED:crop.npz> <out.npz> [planted_px]"""
import json, os, sys, numpy as np
from scipy.ndimage import uniform_filter, maximum_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n_recreate as tn
import test_n4_slices as n4
lp = n4.lp
N, K = 768, 295
CAMPBELL, OSIRIS = (29 + 58 / 60 + 31 / 3600, 31 + 8 / 60 + 11 / 3600), (29.975406, 31.135597)
LEVELS = {"campbell": (16.3,), "osiris": (10., 22., 33.)}
ZS = np.arange(.5, 16.51, .5); SCALES = np.geomspace(.06, .5, 25)                    # cycles; cycles per metre
SETS = [(w, sep, deg, part) for w in (48, 64, 96) for sep in (.0226, .05, .1, .2) for deg in (1, 2) for part in ("complex", "az", "rg")]
RADIUS, CLEAR = {"campbell": 20., "osiris": 10.}, 40.                                                             # metres


def extract(path, out, corr=(0, 0)):
    from sarpy.io.complex.converter import open_complex
    from sarpy.geometry.point_projection import ground_to_image_geo
    rd = open_complex(path); s = rd.sicd_meta; h = s.GeoData.SCP.LLH.HAE; e = 10 / 110860.
    px = lambda p: np.asarray(ground_to_image_geo(np.array([[p[0], p[1], h]]), s)[0]).reshape(2)
    P = {k: px(v) + np.array(corr) for k, v in (("campbell", CAMPBELL), ("osiris", OSIRIS))}; c = (P["campbell"] + P["osiris"]) / 2
    o = px(OSIRIS); J = np.stack([(px((OSIRIS[0] + e, OSIRIS[1])) - o) / 10, (px((OSIRIS[0], OSIRIS[1] + 10 / (111320 * np.cos(np.deg2rad(OSIRIS[0]))))) - o) / 10], 1)
    r0, c0 = (int(round(x)) - N // 2 for x in c); R, C = s.ImageData.NumRows, s.ImageData.NumCols; assert 0 <= r0 <= R - N and 0 <= c0 <= C - N, (r0, c0, R, C)
    np.savez(out, img=np.asarray(rd[r0:r0 + N, c0:c0 + N], np.complex64), campbell=P["campbell"] - [r0, c0], osiris=P["osiris"] - [r0, c0], px_per_m=np.sqrt((J ** 2).sum(1)))


def fmax(q, r):
    """Largest value within a box of half-width r (pixels), separable."""
    return maximum_filter(q, size=tuple(2 * int(np.ceil(v)) + 1 for v in r))


def rank_maps(img, w, seps, feet, plant=None):
    """For one window size: rank (0-1 over positions, largest within the radius) of the depth modulus. Yields (sep, deg, part, {place: array depth x H x W})."""
    lo, hi = lp.support(img); sp = lp.spectrum(img); bf = lambda x: uniform_filter(x, (w, w), mode="wrap"); pk = lambda l, c, r: np.clip(.5 * (l - r) / np.where(np.abs(l - 2 * c + r) < 1e-9, 1e-9, l - 2 * c + r), -1, 1)
    t = np.linspace(-1, 1, K); E0 = np.exp(-2j * np.pi * np.outer(ZS, np.arange(K)) / K); Es = {}
    for deg in (1, 2): Q = np.linalg.qr(np.stack([t ** j for j in range(deg + 1)], 1))[0]; Es[deg] = (E0 - (E0 @ Q) @ Q.T).astype(np.complex64)
    for sep in seps:
        m, s = lp.pair_bank(lo, hi, K, .5, sep); X = {p: np.empty((K, img.size), np.float32) for p in ("az", "rg")}
        for k in range(K):
            a = lp.looks(sp, [m[k]])[0]; b = lp.looks(sp, [s[k]])[0]; a = a - bf(a); b = b - bf(b); c = {q: bf(a * np.roll(b, (-q[0], -q[1]), (0, 1))) for q in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))}
            d = {"az": pk(c[0, -1], c[0, 0], c[0, 1]).astype(np.float32), "rg": pk(c[-1, 0], c[0, 0], c[1, 0]).astype(np.float32)}
            if plant is not None: d["az"] = d["az"] + bf(plant(k)).astype(np.float32)
            for p in X: X[p][k] = d[p].ravel()
        F = {(deg, p): (Es[deg].real.astype(np.float32) @ X[p] + 1j * (Es[deg].imag.astype(np.float32) @ X[p])).reshape(len(ZS), *img.shape) for deg in (1, 2) for p in X}; del X
        for deg in (1, 2):
            for part in ("complex", "az", "rg"):
                M = np.abs(F[deg, "az"] + 1j * F[deg, "rg"] if part == "complex" else F[deg, part]); o = {n: np.empty_like(M) for n in feet}
                for i in range(len(ZS)): q = np.empty(M[i].size, np.float32); q[np.argsort(M[i], axis=None)] = np.linspace(0, 1, M[i].size); q = q.reshape(M[i].shape); [o[n].__setitem__(i, fmax(q, f)) for n, f in feet.items()]
                yield sep, deg, part, o


def run(src, out, planted=0.):
    seed = None
    if src.startswith("speckle:"): _, seed, src = src.split(":", 2)
    z = np.load(src); img = z["img"] if seed is None else n4.noise((N, N), np.random.default_rng([98, int(seed)])); ppm = z["px_per_m"]; P = {k: np.round(z[k]).astype(int) for k in LEVELS}
    feet = {k: (RADIUS[k] * ppm[0], RADIUS[k] * ppm[1]) for k in RADIUS}
    D = P["osiris"] - P["campbell"]; g = 16; pts = [(y, x) for y in range(100, N - 100, g) for x in range(100, N - 100, g) if all(100 <= v < N - 100 for v in (y + D[0], x + D[1]))]
    far = lambda p: all(np.hypot(*((np.array(p) + o - P[k]) / ppm)) > CLEAR for k in P for o in ((0, 0), D)); pts = [p for p in pts if far(p)]
    A = np.array([tuple(P["campbell"]), *pts]); B = A + D; plant = None
    if planted:
        Y, X = np.mgrid[:N, :N]; disc = {k: (((Y - P[k][0]) / (8 * ppm[0])) ** 2 + ((X - P[k][1]) / (8 * ppm[1])) ** 2 <= 1).astype(np.float32) for k in P}; s0 = .2
        plant = lambda k: planted * sum(disc[n] * sum(np.cos(2 * np.pi * s0 * d * k / K) for d in LEVELS[n]) for n in P)
    CA, CB = [], []; near = lambda d: [np.abs(ZS - s * d).argmin() for s in SCALES]
    for w in (48, 64, 96):
        for sep, deg, part, o in rank_maps(img, w, (.0226, .05, .1, .2), feet, plant):
            CA.append([np.mean([o["campbell"][iz[j], A[:, 0], A[:, 1]] for iz in map(near, LEVELS["campbell"])], 0) for j in range(len(SCALES))]); CB.append([np.mean([o["osiris"][iz[j], B[:, 0], B[:, 1]] for iz in map(near, LEVELS["osiris"])], 0) for j in range(len(SCALES))])
        print(src, seed, planted, w, flush=True)
    CA, CB = (np.array(c).reshape(-1, len(A)) for c in (CA, CB)); np.savez_compressed(out, CA=CA.astype(np.float32), CB=CB.astype(np.float32), A=A, B=B, ppm=ppm); print(json.dumps(stats(CA, CB)))


def stats(CA, CB):
    """First column = the true pair (Campbell, Osiris); other columns = pairs of unknown places, same distance apart. p = share of places at least as good (known one included)."""
    p = lambda v: float((v >= v[0] - 1e-12).mean()); best = CA.argmax(0); moved = CB[best, np.arange(CA.shape[1])]; same = CB[best[0]]; a, b = CA - CA.mean(0), CB - CB.mean(0); r = (a * b).sum(0) / np.sqrt((a ** 2).sum(0) * (b ** 2).sum(0))
    return dict(places=CA.shape[1] - 1, calib_known=float(CA.max(0)[0]), calib_unknown_median=float(np.median(CA.max(0)[1:])), p_calib=p(CA.max(0)), osiris_after_calib=float(moved[0]), p_transfer_place=p(same), p_transfer_pair=p(moved), agree_known=float(r[0]), agree_unknown_median=float(np.median(r[1:])), p_agree=p(r), osiris_tuned=float(CB.max(0)[0]), osiris_tuned_unknown_median=float(np.median(CB.max(0)[1:])), p_osiris_tuned=p(CB.max(0)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "extract": extract(a[1], a[2], tuple(map(float, a[3:5])) if len(a) > 3 else (0, 0))
    else: run(a[1], a[2], float(a[3]) if len(a) > 3 else 0.)
