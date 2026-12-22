#!/usr/bin/env python3
"""tests_september.py - do separate bright spots on one pyramid move in step? Rules: docs/PREREGISTRATION_SEPTEMBER_2026-12-23.md.
A stored area is int16 (rows, columns, I/Q), azimuth along columns.
Usage: step|focus|power|false <folder> <area> <out.json> | cross <folder> <area> <control,control,...> <out.json> | verdict <results folder>"""
import glob, json, os, sys, numpy as np
from scipy.ndimage import maximum_filter, uniform_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
K, SEP, HALF, HY, HX, L, NSPOT, QMIN, FAR, DRAWS = 31, .15, .35, 4, 16, 20, 120, .6, (20, 80), 9999
T = np.linalg.qr(np.c_[np.ones(K), np.arange(K)])[0]


def area(folder, key):
    a = np.load(f"{folder}/{key}.npy").astype(np.float32); z = (a[..., 0] + 1j * a[..., 1]).astype(np.complex64); return z / np.sqrt((np.abs(z) ** 2).mean())


def find(z, n=NSPOT):
    """The n brightest local maxima (17 x 25 pixels) of mean power in 5 x 7 pixels, 12 rows and 50 columns or more from the edge."""
    e = uniform_filter(np.abs(z) ** 2, (5, 7), mode="nearest"); pk = maximum_filter(e, (17, 25), mode="nearest") == e; pk[:12] = pk[-12:] = 0; pk[:, :50] = pk[:, -50:] = 0
    yx = np.argwhere(pk); return yx[np.argsort(e[pk])[::-1][:n]]


def paths(z, yx, band=None):
    """Azimuth shift of every spot between the two looks of each pair, and its mean peak correlation. Tracking window 9 x 33 pixels, lags to 20 pixels."""
    lo, hi = band or lp.support(z); sp = lp.spectrum(z); m, s = lp.pair_bank(lo, hi, K, HALF, SEP); X = np.zeros((len(yx), K)); Q = np.zeros((len(yx), K)); I = np.arange(-L, L + 1)[:, None] + np.arange(2 * HX + 1)[None] + L
    for k in range(K):
        A = lp.looks(sp, [m[k]])[0]; B = lp.looks(sp, [s[k]])[0]
        for i, (y, x) in enumerate(yx):
            a = A[y - HY:y + HY + 1, x - HX:x + HX + 1]; a = a - a.mean(); b = B[y - HY:y + HY + 1, x - HX - L:x + HX + L + 1][:, I]; b = b - b.mean((0, 2), keepdims=True); C = (a[:, None] * b).sum((0, 2)) / np.sqrt((a * a).sum() * (b * b).sum((0, 2)) + 1e-12)
            j = int(C.argmax()); Q[i, k] = C[j]; X[i, k] = j - L
            if 0 < j < 2 * L: d = C[j - 1] - 2 * C[j] + C[j + 1]; X[i, k] += np.clip(.5 * (C[j - 1] - C[j + 1]) / d, -1, 1) if abs(d) > 1e-9 else 0
    return Q.mean(1), X


def resid(X): return X - (X @ T) @ T.T
def unit(X): R = resid(X); return R / np.sqrt((R ** 2).sum(1, keepdims=True) + 1e-9)


def in_step(R, yx, rng, n=DRAWS, either=False):
    """Mean correlation of the paths of all distant pairs (20 rows AND 80 columns apart; either=True: one of the two); p one-sided from random signs of whole paths."""
    if len(R) < 3: return None, None, 0
    a, b = np.abs(yx[:, 0][:, None] - yx[:, 0]) >= FAR[0], np.abs(yx[:, 1][:, None] - yx[:, 1]) >= FAR[1]; far = (a | b) if either else (a & b); c = far.sum()
    if c == 0: return None, None, 0
    M = (R @ R.T) * far; r = M.sum() / c; S = rng.choice([-1., 1.], (n, len(R))); return float(r), float((1 + (((S @ M) * S).sum(1) / c >= r - 1e-12).sum()) / (n + 1)), int(c // 2)


def keep(Q, X):
    """Steady spots: mean correlation 0.6 or more, and at most 1 of the 31 shifts at the search limit (a path cut off there would bend, and bend alike for spots at one height)."""
    return (Q >= QMIN) & ((np.abs(X) >= L - 1).sum(1) <= 1)


def steady(z, band=None): yx = find(z); Q, X = paths(z, yx, band); g = keep(Q, X); return yx[g], X[g]


def step(folder, key, seed=91):
    yx, X = steady(area(folder, key)); R = unit(X) if len(yx) else X; r, p, n = in_step(R, yx, np.random.default_rng(seed)); r2, p2, n2 = in_step(R, yx, np.random.default_rng(seed + 1), either=True); o = dict(area=key, spots=len(yx), pairs=n, r=r, p=p, either=dict(r=r2, p=p2, pairs=n2))
    if len(yx):
        o.update(at_wall=float((np.abs(X) >= L - 1).mean()), wobble_sd=[float(v) for v in np.quantile(resid(X).std(1), [.1, .5, .9])]); h = np.median(yx[:, 0]); o["halves"] = {n_: in_step(R[g], yx[g], np.random.default_rng(seed + 2))[:2] for n_, g in (("near", yx[:, 0] <= h), ("far", yx[:, 0] > h))}
        o.update(where=yx.tolist(), paths=np.round(X, 3).tolist())
    return o


def focus(folder, key):
    """Shift between the first and the second half of the band of the five brightest steady spots."""
    z = area(folder, key); lo, hi = lp.support(z); yx, _ = steady(z); sp = lp.spectrum(z); c = (lo + hi) // 2; A, B = lp.looks(sp, [(lo, c)])[0], lp.looks(sp, [(c, hi)])[0]; o = []
    for y, x in yx[:5]:
        s = slice(max(0, x - 100), x + 101); a, b = A[y - HY:y + HY + 1, s].sum(0), B[y - HY:y + HY + 1, s].sum(0); C = np.correlate(a - a.mean(), b - b.mean(), "full"); o.append(float(len(b) - 1 - C.argmax()))
    return dict(area=key, half_band_shift=o)


def power(folder, key, D=(0., .25, .5, 1., 2.), C=(2.5, 3.2), phases=20, seed=92):
    """The same azimuth motion D cos(2 pi c u + phase) given to the whole area before the looks; spots are chosen again on every image. 999 draws."""
    z = area(folder, key); lo, hi = lp.support(z); rng = np.random.default_rng(seed); out = []
    for c in C:
        for d in D:
            if d == 0 and c != C[0]: continue
            v = []
            for ph in (rng.uniform(0, 2 * np.pi, phases) if d else [0.]): yx, X = steady(lp.inject_motion(z, lambda u: d * np.cos(2 * np.pi * c * u + ph), lo, hi) if d else z, (lo, hi)); v.append((in_step(unit(X), yx, rng, 999), len(yx)))
            out.append(dict(cycles=c, D=d, found=sum(q[0][1] is not None and q[0][1] <= .05 for q in v), of=len(v), r=float(np.median([q[0][0] or 0 for q in v])), spots=int(np.median([q[1] for q in v])))); print(key, out[-1], flush=True)
    return dict(area=key, rows=out)


def false(folder, key, sets=400, pool=1200, seed=93):
    """False alarms on spots that do not move: each is 1 to 8 still points within 12 pixels of its centre, amplitude 30 U(0.3, 1) over weak speckle, with the band of the scene. 999 draws."""
    z = area(folder, key); lo, hi = lp.support(z); N = z.shape[1]; n = max(20, len(steady(z)[0])); rng = np.random.default_rng(seed); f = np.fft.fftfreq(N); R = []; P = np.zeros(N); P[lo:hi] = 1; P = np.fft.ifftshift(P); pk = np.abs(np.fft.ifft(P)).max(); sat = []
    while len(R) < pool:
        g = lp.cgauss((25 * 12, N), rng); S = lp.spectrum(g); S[:, :lo] = 0; S[:, hi:] = 0; g = np.fft.ifft(np.fft.ifftshift(S, axes=1), axis=1); g /= np.sqrt((np.abs(g) ** 2).mean()); spots = []
        for j in range(12):
            for x0 in range(400, N - 400, 400):
                k = int(rng.integers(1, 9)); xs = x0 + rng.uniform(-12, 12, k); a = 30 * rng.uniform(.3, 1, k) * np.exp(2j * np.pi * rng.uniform(size=k)); col = np.fft.ifft(P * (a[:, None] * np.exp(-2j * np.pi * f[None] * xs[:, None])).sum(0)) / pk
                w = slice(x0 - 200, x0 + 200); y = 25 * j + 12; g[y - 4:y + 5, w] += np.exp(-.5 * np.arange(-4, 5) ** 2)[:, None] * col[None, w]; seg = np.abs(g[y, x0 - 25:x0 + 26]); spots.append((y, x0 - 25 + int(seg.argmax())))
        q, X = paths(g.astype(np.complex64), np.array(spots), (lo, hi)); ok = keep(q, X); R += list(unit(X[ok])); sat.append((np.abs(X[ok]) >= L - 1).mean())
    R = np.array(R); far = np.c_[np.arange(n) * 100, np.arange(n) * 100]; p = [in_step(R[rng.choice(len(R), n, False)], far, rng, 999)[1] for _ in range(sets)]
    return dict(area=key, set_size=n, pool=len(R), at_wall=float(np.mean(sat)), share_below_05=float(np.mean(np.array(p) <= .05)))


def cross(folder, key, others, seed=94):
    """Do the spots of the pyramid move in step with bright spots elsewhere? One-sided; needs 30 spots elsewhere."""
    a = steady(area(folder, key))[1]; B = [steady(area(folder, k))[1] for k in others]; B = np.concatenate([b for b in B if len(b)] or [np.zeros((0, K))]); o = dict(area=key, others=others, spots=[len(a), len(B)], r=None, p=None)
    if len(a) and len(B) >= 30: rng = np.random.default_rng(seed); M = unit(a) @ unit(B).T; o["r"] = float(M.mean()); n = np.array([(rng.choice([-1., 1.], len(a)) @ M @ rng.choice([-1., 1.], len(B))) / M.size for _ in range(DRAWS)]); o["p"] = float((1 + (n >= o["r"] - 1e-12).sum()) / (DRAWS + 1)); o["p_two_sided"] = float((1 + (np.abs(n) >= abs(o["r"]) - 1e-12).sum()) / (DRAWS + 1))
    return o


def verdict(d):
    """The rules of sections 5 to 7, applied in order."""
    J = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(d + "/*.json")}; k, f, w, c = J["step_khufu"], J["false_khufu"], J["power_khufu"]["rows"], J["cross_khufu"]; drift = [abs(v) for n, o in J.items() if n.startswith("focus_c") for v in o["half_band_shift"][:1]]
    size = next((D for D in (.25, .5, 1., 2.) if all(q["found"] >= 15 for q in w if q["D"] == D)), None); why = []
    if k["spots"] < 20 or k["pairs"] < 100: why.append("too few spots or distant pairs at Khufu: uninformative")
    if f["share_below_05"] > .09: why.append("false alarms above 9%: void")
    if why: print("NO CONCLUSION:", "; ".join(why))
    elif k["p"] <= .05: print("KHUFU IN STEP.", "Not cleared: too few spots on open ground" if c["p"] is None else "Shared with open ground: satellite or processing" if c["p"] <= .05 else "Not cleared: r is not positive in both halves of the face" if min(k["halves"][h][0] or 0 for h in ("near", "far")) <= 0 else "Not shared with open ground, positive in both halves")
    else: print("KHUFU NOT IN STEP.", f"No shared azimuth motion of {size} pixels or more, 2.5 to 3.2 cycles" if size else "Not sensitive at 2 pixels: supports no null")
    s = sorted((J[f"step_{q}"]["p"], q) for q in ("khafre", "menkaure") if f"step_{q}" in J and J[f"step_{q}"]["spots"] >= 15 and J[f"step_{q}"]["pairs"] >= 80); m = 0
    for i, (p, q) in enumerate(s): m = max(m, (len(s) - i) * p); print("secondary", q, "p", p, "Holm", min(1, m))
    print("Khufu", {a: k[a] for a in ("spots", "pairs", "r", "p", "either", "halves", "at_wall", "wobble_sd")}, "\ncross", c, "\nfalse", f, "\nhalf-band shift of the brightest open-ground spots, median |px|", float(np.median(drift)) if drift else None); [print(q) for q in w]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "verdict": verdict(a[1])
    else: o = {"step": step, "focus": focus, "power": power, "false": false}[a[0]](*a[1:3]) if a[0] != "cross" else cross(a[1], a[2], a[3].split(",")); json.dump(o, open(a[-1], "w"), indent=1); print({k: v for k, v in o.items() if k not in ("where", "paths", "rows")})
