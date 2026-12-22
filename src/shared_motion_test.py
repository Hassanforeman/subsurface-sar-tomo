#!/usr/bin/env python3
"""shared_motion_test.py - images with hidden ground motion, for two detectors that do not see the key.
Rules: docs/PREREGISTRATION_SHARED_MOTION_2026-12-22.md.  Usage: make <folder of background windows> <image folder> <key.json> | score <answers.csv> <key.json>"""
import csv, hashlib, json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4
lp = n4.lp
N = 256
# name: (kind, direction, amplitude in pixels, cycles per collect)
CELLS = {"empty": (None, "", 0, 0), "still_point": ("point", "", 0, 0), "point_az_0.4px_3.2": ("point", "az", .4, 3.2), "point_az_2px_2.5": ("point", "az", 2, 2.5), "point_az_2px_3.2": ("point", "az", 2, 3.2), "point_az_2px_6": ("point", "az", 2, 6.), "point_rg_0.4px_3.2": ("point", "rg", .4, 3.2), "ground_az_2px_2.5": ("ground", "az", 2, 2.5), "ground_az_2px_3.2": ("ground", "az", 2, 3.2)}


def background(kind, rng, real=None):
    if kind == "speckle": z = n4.noise((N, N), rng)
    else: k = real[int(rng.integers(len(real)))]; y, x = (int(rng.integers(0, s - N + 1)) for s in k.shape); z = k[y:y + N, x:x + N]
    return (z / np.sqrt((np.abs(z) ** 2).mean())).astype(np.complex64)


def push_range(q, mv, lo, hi):
    """Range displacement mv(u) while azimuth frequency u is collected."""
    u = np.clip((np.arange(N) - lo) / (hi - lo), 0, 1); F = np.fft.fft2(q) * np.exp(-2j * np.pi * np.fft.fftfreq(N)[:, None] * np.fft.ifftshift(mv(u))[None]); return np.fft.ifft2(F).astype(np.complex64)


def one(cell, kind, rng, real=None):
    """One image. Motion A sin(2 pi c u + phase), u in 0-1 over the occupied band, put in before any look is formed. az: azimuth, as line-of-sight motion appears; rg: range."""
    what, way, A, c = CELLS[cell]; z = background(kind, rng, real); lo, hi = lp.support(z); y, x = (int(rng.integers(48, N - 48)) for _ in range(2)); ph = float(rng.uniform(0, 2 * np.pi)); mv = lambda u: A * np.sin(2 * np.pi * c * u + ph)
    info = dict(cell=cell, background=kind, moving=bool(A), row=y, col=x, cycles=c, amplitude=A, direction=way, phase=ph, occupied=(hi - lo) / N); push = lambda q: lp.inject_motion(q, mv, lo, hi) if way == "az" else push_range(q, mv, lo, hi)
    if what is None: return z, dict(info, row=None, col=None)
    if what == "point":
        S = np.zeros(N, np.complex64); S[lo:hi] = 1; p = np.fft.ifft(np.fft.ifftshift(S)); p = np.roll(p, x) / np.abs(p).max(); b = float(rng.choice([15, 30])); r = np.exp(-.5 * ((np.arange(N) - y) / 1.) ** 2)
        s = (b * np.exp(1j * rng.uniform(0, 2 * np.pi)) * r[:, None] * p[None]).astype(np.complex64); info["brightness"] = b
        return (z + (push(s) if A else s)).astype(np.complex64), info
    Y, X = np.mgrid[:N, :N]; m = np.clip((28 - np.hypot(Y - y, X - x)) / 4 + .5, 0, 1).astype(np.float32); return (z * (1 - m) + push(z * m)).astype(np.complex64), info


def make(folder, out, key, per=8):
    e = os.urandom(16); rng = np.random.default_rng(int.from_bytes(e, "big")); real = []
    for i in range(50):
        f = f"{folder}/capella_c{i:02d}.npy"
        if os.path.exists(f): a = np.load(f).astype(np.float32); real.append((a[..., 0] + 1j * a[..., 1])[:, 512:1536])
    J = [(c, b) for c in CELLS for b in ("speckle", "capella") for _ in range(per)]; J = [J[i] for i in rng.permutation(len(J))]; Z = [one(c, b, rng, real) for c, b in J]
    os.makedirs(out); [np.save(f"{out}/img_{i:03d}.npy", z.T.astype(np.complex64)) for i, (z, _) in enumerate(Z)]        # files are azimuth first
    s = json.dumps(dict(seed=e.hex(), items=[i for _, i in Z])); open(key, "w").write(s); print(len(Z), "images; key sha256", hashlib.sha256(s.encode()).hexdigest())


def score(ans, key):
    """answers.csv: image,row,col,cycles,moving; row is azimuth, col is range, cycles per 256 bins (converted here to the occupied band). Said = moving; found = also within 12 pixels; right = also within 0.5 cycle."""
    K = json.load(open(key))["items"]; T = {}
    for r in csv.DictReader(open(ans)):
        k = K[int(r["image"])]; m = r["moving"].strip() in ("1", "yes", "Yes", "YES", "True", "true"); f = lambda n: float(r.get(n) or "nan"); near = m and k["row"] is not None and np.hypot(f("row") - k["col"], f("col") - k["row"]) <= 12; T.setdefault((k["background"], k["cell"]), []).append((m, near, near and abs(f("cycles") * k["occupied"] - k["cycles"]) <= .5))
    for b in ("speckle", "capella"):
        for c in CELLS:
            v = np.array(T.get((b, c), [(0, 0, 0)])); print(f"{b:8s} {c:16s} n {len(v)} said moving {v[:, 0].sum()} found {v[:, 1].sum()} right frequency {v[:, 2].sum()}")


if __name__ == "__main__": (make if sys.argv[1] == "make" else score)(*sys.argv[2:])
