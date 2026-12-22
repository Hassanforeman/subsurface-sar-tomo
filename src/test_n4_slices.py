#!/usr/bin/env python3
"""test_n4_slices.py - test N4: a block of data built from hundreds of overlapping slices, cut and stacked at several positions and angles, with no smoothing step.
Rules: second addendum of docs/PREREGISTRATION_RECREATION_2026-12-22.md.
Usage: holdout targets.npz sd.npy out.npz | <speckle|desert> <block> targets_n4.npz out.npz <volumes>"""
import os, sys, numpy as np
from scipy.ndimage import uniform_filter, map_coordinates
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n_recreate as tn
import tests_new_scenes as ns
from test_n3_texture import feats, small, dist, HR
lp = ns.lp
SHAPE, K, LIM = (448, 512), 295, .6
ZS = np.arange(.5, 16.51, .25)


def noise(shape, rng, guard=.09):
    z = lp.cgauss(shape, rng); S = lp.spectrum(z); a = int(guard * shape[1]); S[:, :a] = 0; S[:, -a:] = 0
    return np.fft.ifft(np.fft.ifftshift(S, axes=1), axis=1).astype(np.complex64)


def dense_shifts(img, sep, w, K=K, half=.5):
    """Shift between the two looks of a pair at every pixel (normalised box-window correlation, parabolic peak): azimuth + i range."""
    lo, hi = lp.support(img); sp = lp.spectrum(img); m, s = lp.pair_bank(lo, hi, K, half, sep); out = np.empty((K, *img.shape), np.complex64)
    bf = lambda x: uniform_filter(x, w, mode="wrap")
    pk = lambda l, c, r: np.clip(.5 * (l - r) / np.where(np.abs(l - 2 * c + r) < 1e-9, 1e-9, l - 2 * c + r), -1, 1)
    for k in range(K):
        a = lp.looks(sp, [m[k]])[0]; b = lp.looks(sp, [s[k]])[0]; a = a - bf(a); b = b - bf(b)
        c = {q: bf(a * np.roll(b, (-q[0], -q[1]), (0, 1))) for q in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))}
        out[k] = pk(c[0, -1], c[0, 0], c[0, 1]) + 1j * pk(c[-1, 0], c[0, 0], c[1, 0])
    return out


def block(V, deg, part):
    """Depth transform of every pixel: |F| on the grid ZS (cycles over the aperture)."""
    n = len(V); f = V.reshape(n, -1); f = f if part == "complex" else (f.real if part == "az" else f.imag).astype(np.complex64)
    t = np.linspace(-1, 1, n); Q = np.linalg.qr(np.stack([t ** j for j in range(deg + 1)], 1))[0]; E = np.exp(-2j * np.pi * np.outer(ZS, np.arange(n)) / n); E = (E - (E @ Q) @ Q.T).astype(np.complex64)
    return np.abs(E @ f).reshape(len(ZS), *V.shape[1:]).astype(np.float32)


def settings(rng):
    return dict(w=(int(rng.choice([48, 64, 96])), int(rng.choice([48, 64, 96]))), sep=float(rng.choice([.0226, .05, .1, .2])), deg=int(rng.integers(3)), part=str(rng.choice(["complex", "az", "rg"])))


def cut(B, rng):
    """One picture: a level cut (stack of depths) or an upright cut (stack of parallel lines at any angle)."""
    H, W = B.shape[1:]; k = dict(kind=str(rng.choice(["level", "upright"])), n=int(rng.choice([1, 3, 9, 17])), comb=str(rng.choice(["mean", "max"])), gamma=float(rng.choice([.5, 1, 2])), hi=float(rng.choice([.9, .95, .98, .995])), turn=bool(rng.integers(2)), fx=bool(rng.integers(2)), fy=bool(rng.integers(2)), wide=float(rng.uniform(120, 400)), tall=float(rng.uniform(80, 400)), ang=float(rng.uniform(0, 180)), z=int(rng.integers(len(ZS))), lev=bool(rng.integers(2)), z1=int(rng.integers(12, len(ZS))))
    h, w = HR if not k["turn"] else HR[::-1]; join = (lambda s: s.mean(0)) if k["comb"] == "mean" else (lambda s: s.max(0)); cy, cx = rng.uniform(0, H), rng.uniform(0, W)
    if k["kind"] == "level":
        a = max(0, min(k["z"], len(ZS) - k["n"])); s = B[a:a + k["n"]]; s = s / s.mean((1, 2), keepdims=True); y = cy + np.linspace(-.5, .5, h) * k["tall"]; x = cx + np.linspace(-.5, .5, w) * k["wide"]
        m = map_coordinates(join(s), np.meshgrid(y, x, indexing="ij"), order=1, mode="grid-wrap")
    else:
        t = np.deg2rad(k["ang"]); u = np.linspace(-.5, .5, w) * k["wide"]; q = (np.arange(k["n"]) - (k["n"] - 1) / 2) * 4; yy = cy + u * np.sin(t) + q[:, None] * np.cos(t); xx = cx + u * np.cos(t) - q[:, None] * np.sin(t); zi = np.linspace(0, k["z1"], h); iy, ix = np.round(yy).astype(int) % H, np.round(xx).astype(int) % W
        P = join(B[:k["z1"] + 1][:, iy, ix].transpose(1, 0, 2)); P = P / P.mean(1, keepdims=True) if k["lev"] else P; i0 = np.minimum(zi.astype(int), k["z1"] - 1); fr = (zi - i0)[:, None]; m = P[i0] * (1 - fr) + P[i0 + 1] * fr
    m = m ** k["gamma"]; lo, hi = np.quantile(m, [.05, k["hi"]]); m = np.clip((m - lo) / (hi - lo + 1e-9), 0, 1); m = m.T if k["turn"] else m
    m = m[:, ::-1] if k["fx"] else m; return (m[::-1] if k["fy"] else m), k


def volume(kind, rng, desert=None):
    s = settings(rng)
    if kind == "speckle": img = noise(SHAPE, rng)
    else: y, x = (int(rng.integers(0, desert.shape[i] - SHAPE[i] + 1)) for i in (0, 1)); img = desert[y:y + SHAPE[0], x:x + SHAPE[1]]
    return block(dense_shifts(img, s["sep"], s["w"]), s["deg"], s["part"]), s


def holdout(targets, sdf, out, n=100, per=2):
    z = np.load(targets); sd = np.load(sdf); T = np.array([feats(z[k]) for k in z.files]); H = []; i = 0; tried = 0
    while len(H) < n:
        rng = np.random.default_rng([97, i]); i += 1; B, _ = volume("speckle", rng); got = 0
        for _ in range(60):
            m, _k = cut(B, rng); tried += 1
            if np.isfinite(m).all() and dist(feats(m)[None], T, sd).min() <= LIM: H.append(m); got += 1
            if got == per: break
        print(i, tried, len(H), flush=True)
    np.savez_compressed(out, names=[*z.files, *[f"held_{j:03d}" for j in range(n)]], maps=np.array([*[z[k] for k in z.files], *H[:n]], np.float32), sd=sd)


def search(kind, blk, targets, out, volumes, per=300, desert=None):
    z = np.load(targets); sd = z["sd"]; T = np.array([feats(m) for m in z["maps"]]); U = tn.unit([small(m) for m in z["maps"]]); n = len(T); best = {}; R, D = [], []
    for i in range(volumes):
        rng = np.random.default_rng([96, kind == "desert", blk, i]); B, s = volume(kind, rng, desert); C = [cut(B, rng) for _ in range(per)]; M = np.nan_to_num(np.array([c[0] for c in C])); r = tn.unit([small(m) for m in M]) @ U.T; d = dist(np.array([feats(m) for m in M]), T, sd); R.append(r.astype(np.float16)); D.append(d.astype(np.float16)); q = np.where(d <= LIM, r, -1.); j = q.argmax(0)
        for t in range(n):
            if q[j[t], t] > best.get(t, (-1,))[0]: best[t] = (float(q[j[t], t]), M[j[t]], dict(block=blk, volume=i, d=float(d[j[t], t]), **s, **C[j[t]][1]))
        if i % 5 == 4 or i == volumes - 1:
            np.savez_compressed(out, names=z["names"], r=np.concatenate(R), d=np.concatenate(D), best_r=[best.get(t, (-1,))[0] for t in range(n)], best_map=np.array([best[t][1] if t in best else np.zeros(HR) for t in range(n)], np.float32), meta=[repr(best[t][2]) if t in best else "" for t in range(n)]); print(kind, blk, i + 1, flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "holdout": holdout(*a[1:4])
    else: search(a[0], int(a[1]), a[2], a[3], int(a[4]), desert=np.load(os.environ["SAR_DESERT"]) if a[0] == "desert" else None)
