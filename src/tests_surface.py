#!/usr/bin/env python3
"""tests_surface.py - do the hot spots of a depth map lie where a few bright points dominate the surface? Rules: docs/PREREGISTRATION_SURFACE_2026-12-23.md.
Processing: shift at every pixel from the normalised cross-correlation at lags -1, 0, 1 (parabola), box windows 48, 64, 96; separations 0.025, 0.05, 0.1; 64 pairs; azimuth or complex shift. Layers 2 to 16 cycles, each divided by its mean, then averaged.
Share: part of the brightest 2% of the depth map that lies on the most peaked 10% of the surface (root mean square over mean of the power in the same window). Median over settings. p: the same after moving the surface by at least 150 pixels in both directions. A rim of 50 pixels is left out.
Usage: tests_surface.py real <crop.npy> <out.json> | noise <seed> <out.json> | plant <crop.npy|noise> <seed> <out.json> | model <crop.npy> <out.json> [realisations] | verdict <folder>"""
import glob, json, os, sys, numpy as np
from scipy.ndimage import uniform_filter
from scipy.stats import rankdata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4
lp = n4.lp
N, WIN, SEPS, PARTS, K = 768, (48, 64, 96), (.025, .05, .1), ("az", "complex"), 64
RIM = 50; NI = N - 2 * RIM; IN = (slice(RIM, N - RIM),) * 2
SHIFTS = [(a, b) for a in range(0, NI, 32) for b in range(0, NI, 32) if min(a, NI - a) >= 150 and min(b, NI - b) >= 150]
bf = lambda x, w: uniform_filter(x, w, mode="reflect")


def track(img, sep, w, half=.5):
    """Azimuth + i range shift between the two looks of every pair at every pixel. Normalised cross-correlation at lags -1, 0, 1; double precision."""
    lo, hi = lp.support(img); sp = lp.spectrum(img); m, s = lp.pair_bank(lo, hi, K, half, sep); out = np.empty((K, *img.shape), np.complex64); pk = lambda l, c, r: np.clip(.5 * (l - r) / np.where(np.abs(l - 2 * c + r) < 1e-12, 1e-12, l - 2 * c + r), -1, 1)
    for k in range(K):
        a, b = (lp.looks(sp, [q])[0].astype(np.float64) for q in (m[k], s[k])); ma, mb = bf(a, w), bf(b, w); va, vb = bf(a * a, w) - ma * ma, bf(b * b, w) - mb * mb; c = {}
        for q in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)): t = lambda x: np.roll(x, (-q[0], -q[1]), (0, 1)); c[q] = (bf(a * t(b), w) - ma * t(mb)) / np.sqrt(np.maximum(va * t(vb), 1e-30))
        out[k] = pk(c[0, -1], c[0, 0], c[0, 1]) + 1j * pk(c[-1, 0], c[0, 0], c[1, 0])
    return out


def peaked(img, w): p = np.abs(img).astype(np.float64) ** 2; m = bf(p, w); return np.sqrt(np.maximum(bf(p * p, w), 0)) / (m + 1e-30)
def flat(V, part): B = n4.block(V, 1, part)[n4.ZS >= 2]; return (B / B.mean((1, 2), keepdims=True)).mean(0)


def maps(img, win=WIN, plant=None):
    """Yields (setting, depth map)."""
    for w in win:
        for s in SEPS:
            V = track(img, s, w)
            if plant is not None: V = V + bf(plant[0], w)[None] * np.cos(2 * np.pi * plant[1] * np.arange(K) / K)[:, None, None].astype(np.float32)
            for q in PARTS: yield (w, s, q), flat(V, q)


def shares(D, pk):
    """Share of hot spots on the most peaked tenth: in place, and for every shift of the surface."""
    D, pk = D[IN], pk[IN]; hot = D >= np.quantile(D, .98); hi = pk >= np.quantile(pk, .9); y, x = np.nonzero(hot); return np.array([hi[y, x].mean()] + [hi[(y - a) % NI, (x - b) % NI].mean() for a, b in SHIFTS])


def analyse(img, plant=None, win=WIN):
    S, S16, SR, at = [], [], [], []; p16 = peaked(img, 16)
    for (w, s, q), D in maps(img, win, plant):
        pw = peaked(img, w); S.append(shares(D, pw)); S16.append(shares(D, p16)); SR.append(shares(D, np.rot90(pw))[0])
        if plant is not None: D = D[IN]; hot = D >= np.quantile(D, .98); at.append(float((plant[0][IN][hot] > 0).mean()))
    S = np.array(S); m = np.median(S, 0); m16 = np.median(S16, 0); o = dict(share_window16=float(m16[0]), p_window16=float((1 + (m16[1:] >= m16[0]).sum()) / len(m16)), share_rotated=float(np.median(SR)), share=float(m[0]), p=float((1 + (m[1:] >= m[0]).sum()) / len(m)), shifted=np.quantile(m[1:], [.05, .5, .95]).tolist(), by_setting=np.round(S[:, 0], 3).tolist())
    if at: o["on_planted"] = float(np.median(at))
    return o


def planted(rng, n=8, size=64, amp=.1):
    """Eight squares that oscillate in the measured shifts, at random places: a stand-in for structure that has nothing to do with the surface."""
    A = np.zeros((N, N), np.float32)
    for y, x in rng.integers(0, N - size, (n, 2)): A[y:y + size, x:x + size] = amp
    return A, float(rng.uniform(3, 10))


def model(img, n):
    """Motion-free speckle carrying the brightness (9 x 9 pixels) and the spectrum of the scene. Window 64 only. Also: how well does the mean of the models predict the real map?"""
    R = {k: D for k, D in maps(img, (64,))}; pk = peaked(img, 64); real = np.median([shares(D, pk) for D in R.values()], 0); M = {k: 0 for k in R}; sh = []
    for i in range(n):
        q = lp.surrogate(img, np.random.default_rng([8, i])); p9 = peaked(q, 64); t = []
        for k, D in maps(q, (64,)): M[k] = M[k] + D / n; t.append(shares(D, p9)[0])
        sh.append(float(np.median(t)))
    g = np.arange(0, NI, 32); rk = lambda x: (lambda r: (r - r.mean()) / r.std())(rankdata(x)); r = []
    for k in R: a = rk(R[k][IN][np.ix_(g, g)].ravel()); r.append([float((a * rk(np.roll(M[k][IN], s, (0, 1))[np.ix_(g, g)].ravel())).mean()) for s in [(0, 0), *SHIFTS]])
    r = np.median(r, 0); return dict(share_real=float(real[0]), share_model=sh, predict_r=float(r[0]), predict_p=float((1 + (r[1:] >= r[0]).sum()) / len(r)))


def verdict(d):
    J = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(d + "/*.json"))}; R = {k[5:]: v for k, v in J.items() if k.startswith("real_")}; no = [v for k, v in J.items() if k.startswith("noise_")]; pl = [v for k, v in J.items() if k.startswith("plant_noise")]; pr = {k: v for k, v in J.items() if k.startswith("plant_real")}; mo = {k[6:]: v for k, v in J.items() if k.startswith("model_")}
    fa = sum(v["p"] <= .05 for v in no); seen = sum(v["share"] <= .3 and v["on_planted"] >= .5 for v in pl); hit = sum(v["p"] <= .05 for v in R.values()); med = float(np.median([v["share"] for v in R.values()])) if R else 0.; need = int(np.ceil(2 / 3 * len(R)))
    print(f"checks: noise false alarms {fa} of {len(no)} (at most 3 of 20); planted structure recognised as not surface {seen} of {len(pl)} (at least 8 of 10)")
    for k, v in R.items(): print(k, "share", round(v["share"], 2), "p", round(v["p"], 3), "shifted 95%", round(v["shifted"][2], 2), "window 16:", round(v["share_window16"], 2), round(v["p_window16"], 3), "rotated", round(v["share_rotated"], 2), "| model", (round(float(np.median(mo[k]["share_model"])), 2), "real", round(mo[k]["share_real"], 2), "map predicted r", round(mo[k]["predict_r"], 2), "p", round(mo[k]["predict_p"], 3)) if k in mo else "")
    if pr: print("planted on real scenes (reported only):", {k: (round(v["share"], 2), round(v["on_planted"], 2)) for k, v in pr.items()})
    if len(no) != 20 or len(pl) != 10 or fa > 3 or seen < 8: print("VOID: a check failed")
    elif len(R) < 9: print("NO CONCLUSION: fewer than nine scenes")
    elif hit >= need and med >= .3: print(f"CONFIRMED: {hit} of {len(R)} scenes, median share {med:.2f}")
    else: print(f"NOT CONFIRMED: {hit} of {len(R)} scenes (needed {need}), median share {med:.2f} (needed 0.30)")
    if mo: print("map predicted from the surface alone (p <= 0.05):", sum(v["predict_p"] <= .05 for v in mo.values()), "of", len(mo), "(needed", int(np.ceil(2 / 3 * len(mo))), "); real share above every model:", sum(v["share_real"] > max(v["share_model"]) for v in mo.values()), "; below every model:", sum(v["share_real"] < min(v["share_model"]) for v in mo.values()))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "verdict": verdict(a[1])
    else:
        load = lambda f: np.load(f).astype(np.complex64)
        if a[0] == "real": o = analyse(load(a[1]))
        elif a[0] == "noise": o = analyse(n4.noise((N, N), np.random.default_rng([56, int(a[1])])))
        elif a[0] == "plant": rng = np.random.default_rng([57, int(a[2])]); o = analyse(n4.noise((N, N), rng) if a[1] == "noise" else load(a[1]), planted(rng))
        else: o = model(load(a[1]), int(a[3]) if len(a) > 3 else 9)
        json.dump(o, open(a[3] if a[0] == "plant" else a[2], "w"), indent=1); print(a[:3], {k: v for k, v in o.items() if k != "by_setting"})
