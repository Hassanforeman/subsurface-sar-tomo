#!/usr/bin/env python3
"""test_n_recreate.py - test N: heat maps from inputs without structure, searched for the best match to a target. Rules: docs/PREREGISTRATION_RECREATION_2026-12-22.md.
Library: make_lines (shift series along lines), render (series -> 64 x 96 map).
Usage: test_n_recreate.py holdout targets.npz all_targets.npz  |  <speckle|desert|slices> <block> all_targets.npz out.npz <sources>"""
import os, sys, numpy as np, scipy.fft as sf
from scipy.ndimage import uniform_filter, zoom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
NK = 13; OUT = (64, 96)


def make_lines(img, rng, lines=4, length=256, dr=None):
    """Complex shift series along `lines` rows. One draw of the processing choices that are fixed before the transform."""
    n = int(rng.choice([32, 64, 128])); sep = float(rng.choice([.05, .1, .2])); est = str(rng.choice(["ncc", "phasecorr", "hann_pc"])); stride = int(rng.choice([1, 2, 4])); lo, hi = lp.support(img); sp = lp.spectrum(img)
    m, s = lp.pair_bank(lo, hi, n, .5, sep); W = img.shape[1]; P = min(length // stride, (W - 64) // stride); out = []
    r0, k0 = int(rng.integers(0, img.shape[0] - 64 - (dr or 0) * (lines - 1))), int(rng.integers(0, W - 64 - (P - 1) * stride + 1))
    for j in range(lines):
        r, c0 = (r0 + dr * j, k0) if dr else (int(rng.integers(0, img.shape[0] - 64)), int(rng.integers(0, W - 64 - (P - 1) * stride + 1))); c = c0 + stride * np.arange(P); q = sp[r:r + 64]
        dy, dx = lp.pair_shifts(lp.looks(q, m), lp.looks(q, s), np.zeros(P, int), c, est); out.append((dx + 1j * dy).astype(np.complex64))
    return out, dict(n=n, sep=sep, est=est, stride=stride)


def knobs(rng, n):
    """Choices made after the transform."""
    top = float(rng.uniform(0, .25 * n)); return dict(deg=int(rng.integers(0, 3)), z0=float(rng.choice([0., top])), dz=float(np.exp(rng.uniform(np.log(3), np.log(.4 * n)))), law=int(rng.integers(3)), level=float(rng.choice([0., .5, 1.])), sm=int(rng.choice([1, 3, 5, 9])),
                                                     hi=float(rng.uniform(.95, .999)), lr=bool(rng.integers(2)), ud=bool(rng.integers(2)), a=float(rng.uniform(0, 1)), w=float(np.exp(rng.uniform(np.log(.12), 0.))))


def render(Y, k, size=OUT):
    """Depth (rows) by position (columns), scaled to 0-1."""
    P, n = Y.shape; w = max(16, int(k["w"] * P)); a = int(k["a"] * (P - w) * .999) if P > w else 0; Y = Y[a:a + w].astype(np.complex128); V = np.vander(np.linspace(-1, 1, n), k["deg"] + 1); Y = Y - Y @ (V @ np.linalg.pinv(V)).T
    z = np.linspace(k["z0"], k["z0"] + k["dz"], size[0]); T = np.abs(Y @ np.exp(-2j * np.pi * np.outer(np.arange(n), z) / n)).T
    T = T if k["law"] == 0 else T ** 2 if k["law"] == 1 else np.log(T + .05 * np.median(T))
    if k["law"] == 2: T = T - T.min()
    if k["level"]: T = T / (T.mean(1, keepdims=True) + 1e-12) ** k["level"]
    T = zoom(T, (1, size[1] / T.shape[1]), order=1)[:, :size[1]]
    if k["sm"] > 1: T = uniform_filter(uniform_filter(T, (1, k["sm"])), (max(1, k["sm"] // 2), 1))
    lo, hi = np.quantile(T, [.05, k["hi"]]); T = np.clip((T - lo) / (hi - lo + 1e-12), 0, 1)
    return (T[:, ::-1] if k["lr"] else T)[::-1 if k["ud"] else 1]


def source(kind, rng, desert=None):
    if kind == "speckle":
        z = lp.cgauss((128, 512), rng); S = lp.spectrum(z); S[:, :46] = 0; S[:, 468:] = 0; return sf.ifft(sf.ifftshift(S, axes=1), axis=1).astype(np.complex64)
    r, c = rng.integers(desert.shape[0] - 128), rng.integers(desert.shape[1] - 512); return desert[r:r + 128, c:c + 512]


def fused(Y, k, size=OUT):
    """Four parallel slices joined by their mean or maximum (choice tied to the flip draw), rescaled to 0-1."""
    M = np.array([render(y, k, size) for y in Y]); M = M.max(0) if k["ud"] ^ k["lr"] else M.mean(0); return (M - M.min()) / (np.ptp(M) + 1e-12)


def corr_len(m):
    """Lags (rows, columns) at which the autocorrelation of a map falls to one half."""
    m = np.asarray(m, float) - np.mean(m); A = np.fft.ifft2(np.abs(np.fft.fft2(m, (128, 192))) ** 2).real; A /= A[0, 0]; f = lambda v: float(np.argmax(v < .5)); return f(A[:64, 0]), f(A[0, :96])


def shapes():
    """Three drawn shapes, blurred: question mark, key, teapot."""
    from PIL import Image, ImageDraw
    from scipy.ndimage import gaussian_filter
    o = {}
    for k in ("question", "key", "teapot"):
        im = Image.new("L", (960, 640)); d = ImageDraw.Draw(im)
        if k == "question": d.arc((340, 60, 620, 340), 170, 450, 255, 80); d.line((480, 300, 480, 430), 255, 80); d.ellipse((430, 480, 530, 580), 255)
        if k == "key": d.ellipse((120, 180, 400, 460), None, 255, 75); d.line((390, 320, 850, 320), 255, 70); d.line((720, 320, 720, 450), 255, 60); d.line((820, 320, 820, 470), 255, 60)
        if k == "teapot": d.ellipse((300, 220, 680, 520), 255); d.polygon([(640, 420), (840, 220), (880, 250), (680, 490)], 255); d.arc((170, 260, 380, 470), 70, 300, 255, 45); d.rectangle((400, 190, 580, 230), 255); d.ellipse((460, 130, 520, 190), 255)
        o[k] = gaussian_filter(np.asarray(im.resize((96, 64), Image.BILINEAR), float) / 255, 1.5)
    return o


def unit(M): M = np.asarray(M, np.float32).reshape(len(M), -1); M = M - M.mean(1, keepdims=True); return M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-9)


def search(kind, block, targets, out, sources, per_line=45, desert=None):
    z = np.load(targets); names = list(z.files); T = unit([z[k] for k in names]); best = {}; R = []; first = {}
    for i in range(sources):
        rng = np.random.default_rng([92, dict(speckle=0, desert=1, slices=2)[kind], block, i]); img = source("speckle" if kind == "slices" else kind, rng, desert); L, f = make_lines(img, rng, dr=8 if kind == "slices" else None)
        if kind == "slices": L = [np.stack(L)]
        for l, Y in enumerate(L):
            K = [knobs(rng, f["n"]) for _ in range(per_line)]; M = np.nan_to_num(np.array([fused(Y, k) if Y.ndim == 3 else render(Y, k) for k in K])); r = unit(M) @ T.T; R.append(r.astype(np.float16)); j = r.argmax(0)
            for t in range(len(T)):
                if r[j[t], t] > best.get(t, (-1,))[0]: best[t] = (float(r[j[t], t]), M[j[t]], Y, dict(block=block, source=i, line=l, **f, **K[j[t]]))
        if i % 40 == 39: save(out, names, R, best)
    save(out, names, R, best)


def save(out, names, R, best):
    np.savez_compressed(out, names=names, r=np.concatenate(R), best_r=[best[t][0] for t in range(len(names))], best_map=np.array([best[t][1] for t in range(len(names))], np.float32), meta=[repr(best[t][3]) for t in range(len(names))], **{f"Y{t}": best[t][2] for t in range(8)})


def holdout(targets, out, n=100):
    """First n fresh noise maps whose correlation lengths fall in the (widened) range of the published maps; then the shapes. Order: published, shapes, held-out."""
    z = np.load(targets); C = np.array([corr_len(z[k]) for k in z.files]); lo, hi = C.min(0) / 1.25, C.max(0) * 1.25; H = []; i = tried = 0
    while len(H) < n:
        rng = np.random.default_rng([93, i]); i += 1; L, f = make_lines(source("speckle", rng), rng)
        for Y in L:                                                                                     # at most one map per line, up to 12 draws of the later choices
            for _ in range(12):
                m = render(Y, knobs(rng, f["n"])); tried += 1; c = corr_len(m)
                if np.isfinite(m).all() and lo[0] <= c[0] <= hi[0] and lo[1] <= c[1] <= hi[1] and len(H) < n: H.append(m); break
    np.savez(out, **{k: z[k] for k in z.files}, **{f"shape_{k}": v for k, v in shapes().items()}, **{f"held_{j:03d}": h for j, h in enumerate(H)}); print("published correlation lengths", C.tolist(), "range", lo, hi, "tried", tried)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "holdout": holdout(a[1], a[2])
    else: search(a[0], int(a[1]), a[2], a[3], int(a[4]), desert=np.load(os.environ["SAR_DESERT"]) if a[0] == "desert" else None); print(*a[:2], "done", flush=True)
