#!/usr/bin/env python3
"""test_n3_texture.py - test N3: noise maps matched to the published maps in shape and texture. Rules: addendum of docs/PREREGISTRATION_RECREATION_2026-12-22.md.
Usage: holdout targets_hr.npz sd.npy out.npz | <speckle|desert> <block> targets_n3.npz out.npz <sources>"""
import os, sys, numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter1d, zoom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n_recreate as tn
HR, LIM = (128, 192), .75


def feats(m):
    m = np.asarray(m, float); x = m - m.mean(); A = np.fft.ifft2(abs(np.fft.fft2(x, (256, 384))) ** 2).real; A /= A[0, 0] + 1e-12; f = lambda v, t: np.log(1 + np.argmax(v < t)); g = lambda ax, s: np.log(1e-4 + np.std(np.diff(gaussian_filter(m, s), axis=ax)))
    return np.array([f(A[:128, 0], .5), f(A[0, :192], .5), f(A[:128, 0], .2), f(A[0, :192], .2), *(3 * np.quantile(m, [.25, .5, .75, .9])), g(0, 1), g(1, 1), g(0, 3), g(1, 3)])


def choices(rng, n):
    k = tn.knobs(rng, n); k.update(sm=1, lr=False, ud=False); return dict(k, tr=bool(rng.integers(2)), sx=int(rng.choice([1, 5, 9, 15, 25])), sy=int(rng.choice([1, 3, 5, 9])), cross=bool(rng.integers(2)), fx=bool(rng.integers(2)), fy=bool(rng.integers(2)))


def draw(Y, k, size=HR):
    s = size[0] / HR[0]; m = tn.render(Y, dict(k, hi=1.), size if not k["tr"] else size[::-1]); m = m.T if k["tr"] else m; sx, sy = max(1, round(k["sx"] * s)), max(1, round(k["sy"] * s))
    a, b = uniform_filter1d(m, sx, axis=1), uniform_filter1d(m, sy, axis=0); m = (a + b) / 2 if k["cross"] else uniform_filter1d(a, sy, axis=0); lo, hi = np.quantile(m, [.05, k["hi"]]); m = np.clip((m - lo) / (hi - lo + 1e-9), 0, 1)
    m = m[:, ::-1] if k["fx"] else m; return m[::-1] if k["fy"] else m


small = lambda m: np.asarray(m).reshape(64, 2, 96, 2).mean((1, 3))
dist = lambda F, T, sd: np.nan_to_num(np.sqrt((((F[:, None] - T[None]) / sd) ** 2).mean(2)), nan=99.)


def holdout(targets, sdf, out, n=100):
    z = np.load(targets); sd = np.load(sdf); T = np.array([feats(z[k]) for k in z.files]); H = []; i = 0
    while len(H) < n:
        rng = np.random.default_rng([95, i]); i += 1; L, f = tn.make_lines(tn.source("speckle", rng), rng)
        for Y in L:
            for _ in range(12):
                m = draw(Y, choices(rng, f["n"]))
                if np.isfinite(m).all() and dist(feats(m)[None], T, sd).min() <= LIM: H.append(m); break
    H = H[:n]; np.savez_compressed(out, names=[*z.files, *[f"held_{j:03d}" for j in range(n)]], maps=np.array([*[z[k] for k in z.files], *H], np.float32), sd=sd); print("sources", i)


def search(kind, block, targets, out, sources, per_line=45, desert=None):
    z = np.load(targets); sd = z["sd"]; T = np.array([feats(m) for m in z["maps"]]); U = tn.unit([small(m) for m in z["maps"]]); K_ = len(T); best = {}; R, Dd = [], []
    def save(): np.savez_compressed(out, names=z["names"], r=np.concatenate(R), d=np.concatenate(Dd), best_r=[best.get(t, (-1,))[0] for t in range(K_)], best_map=np.array([best[t][1] if t in best else np.zeros(HR) for t in range(K_)], np.float32), meta=[repr(best[t][3]) if t in best else "" for t in range(K_)], **{f"Y{t}": best[t][2] for t in range(5) if t in best})
    for i in range(sources):
        rng = np.random.default_rng([94, kind == "desert", block, i]); L, f = tn.make_lines(tn.source(kind, rng, desert), rng)
        for l, Y in enumerate(L):
            K = [choices(rng, f["n"]) for _ in range(per_line)]; M = np.nan_to_num(np.array([draw(Y, k) for k in K])); r = tn.unit([small(m) for m in M]) @ U.T; d = dist(np.array([feats(m) for m in M]), T, sd); R.append(r.astype(np.float16)); Dd.append(d.astype(np.float16)); q = np.where(d <= LIM, r, -1.); j = q.argmax(0)
            for t in range(K_):
                if q[j[t], t] > best.get(t, (-1,))[0]: best[t] = (float(q[j[t], t]), M[j[t]], Y, dict(block=block, source=i, line=l, d=float(d[j[t], t]), **f, **K[j[t]]))
        if i % 25 == 24: save()
    save()


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "holdout": holdout(*a[1:4])
    else: search(a[0], int(a[1]), a[2], a[3], int(a[4]), desert=np.load(os.environ["SAR_DESERT"]) if a[0] == "desert" else None); print(*a[:2], "done", flush=True)
