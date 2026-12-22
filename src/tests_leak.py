#!/usr/bin/env python3
"""tests_leak.py - do the deep layers of a depth block repeat one number per place? Rules: docs/PREREGISTRATION_LEAK_2026-12-23.md.
Series: 64 look pairs, normalised tracker of tests_surface.py, complex shift, straight line removed. Settings: windows 48, 64, 96; separations 0.025, 0.05, 0.1; medians over the nine.
ends: rank correlation, on an 8-pixel grid, of the layer at 16 cycles with |last reading - first reading|.
shafts: part of the pixels that are among the brightest 2% in at least 8 of the 15 layers at 2 to 16 cycles; without and with a Hann taper on the series.
Usage: fetch <folder> [seconds] | real <crop.npy> <out.json> | noise <seed> <out.json> | plant <seed> <out.json> | verdict <folder>"""
import glob, json, os, sys, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_surface as ts
from explore_glitch import detrend, per
from explore_leak import layers
from scipy.stats import spearmanr
n4 = ts.n4; FIRST, NEED = 14, 12          # list positions 0 to 13 were used by the surface test
g = (slice(None, None, 8),) * 2; rho = lambda a, b: float(spearmanr(a[g].ravel(), b[g].ravel())[0]); area = lambda B: float((per(B) >= 8).mean())


def one(V): V = detrend(V); A = layers(V); return rho(A[14], np.abs(V[-1] - V[0])), area(A), area(layers(V, True)), rho(A[4], A[14])


def analyse(img):
    r = [one(ts.track(img, s, w)[(slice(None), *ts.IN)]) for w in ts.WIN for s in ts.SEPS]; m = np.median(r, 0); return dict(ends=m[0], shafts=m[1], shafts_taper=m[2], layer6_v_16=m[3], by_setting=np.round(r, 4).tolist())


def plant(seed):
    """A square of 64 pixels that oscillates by 0.1 pixel at 8 cycles, added to the measured shifts of noise: with the taper it must show at its own depth and not at 3 or 14 cycles; and series independent from pair to pair must give no shafts."""
    rng = np.random.default_rng([95, seed]); V = ts.track(n4.noise((ts.N, ts.N), rng), .05, 64)[(slice(None), *ts.IN)]; y, x = rng.integers(0, ts.NI - 64, 2); V[:, y:y + 64, x:x + 64] += (.1 * np.cos(2 * np.pi * 8 * np.arange(64) / 64))[:, None, None].astype(np.float32); H = layers(detrend(V), True); s = (slice(y, y + 64), slice(x, x + 64)); hot = lambda k: float((H[k][s] >= np.quantile(H[k], .98)).mean())
    G = detrend(np.stack([ts.bf(rng.standard_normal((ts.NI, ts.NI)), 64) + 1j * ts.bf(rng.standard_normal((ts.NI, ts.NI)), 64) for _ in range(64)])); A = layers(G); return dict(own=hot(6), shallow=hot(1), deep=hot(12), independent_ends=rho(A[14], np.abs(G[-1] - G[0])), independent_shafts=area(A))


def fetch(d, lim):
    import fetch_surface as f, fetch_september as fs
    os.makedirs(d, exist_ok=True); p = d + "/log.json"; log = json.load(open(p)) if os.path.exists(p) else []; t = time.time(); N = ts.N
    for n, lon, lat in f.drawn()[FIRST + len(log):]:
        if sum(x["used"] for x in log) >= NEED or time.time() - t > lim: break
        s = n.split("_")[5]; u = fs.URL.format(y=s[:4], m=int(s[4:6]), d=int(s[6:8]), n=n); x = dict(scene=n, lon=lon, lat=lat, used=False)
        try:
            S = fs.header(u, f"{d}/{n}"); R, C = sum(q[1] for q in S), S[0][2]; a = fs.rows(u, S, R // 2 - N // 2, C // 2 - N // 2, N, N).astype(np.float32); z, c = f.recentre(a[..., 0] + 1j * a[..., 1]); x["used"] = bool(np.isfinite(z).all() and (np.abs(z) == 0).mean() <= .01)
            if x["used"]: np.save(f"{d}/{sum(v['used'] for v in log):02d}.npy", z.astype(np.complex64))
        except Exception as e: x["error"] = repr(e)[:200]
        log.append(x); json.dump(log, open(p, "w"), indent=1); print(x, flush=True)


def verdict(d):
    J = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(d + "/*.json"))}; R = {k: v for k, v in J.items() if k.startswith("real")}; P = [v for k, v in J.items() if k.startswith("plant")]; Z = {k: v for k, v in J.items() if k.startswith("noise")}
    ok = sum(v["own"] >= .8 and v["shallow"] <= .5 and v["deep"] <= .5 and v["independent_ends"] <= .5 and v["independent_shafts"] <= .002 for v in P); hit = 0
    for k, v in {**R, **Z}.items(): h = v["ends"] >= .9 and v["shafts"] >= .01; hit += h * k.startswith("real"); print(k, "layer 16 v ends", round(v["ends"], 3), "| shafts", round(v["shafts"], 4), "with taper", round(v["shafts_taper"], 4), "| layer 6 v 16", round(v["layer6_v_16"], 2), "| met" if h else "| NOT met")
    print("checks passed", ok, "of", len(P), "(needed 9 of 10)"); need = int(np.ceil(2 / 3 * len(R)))
    print("VOID" if len(P) != 10 or ok < 9 else "NO CONCLUSION" if len(R) < 9 else f"{'CONFIRMED' if hit >= need else 'NOT CONFIRMED'}: {hit} of {len(R)} scenes (needed {need})")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "fetch": fetch(a[1], float(a[2]) if len(a) > 2 else 150)
    elif a[0] == "verdict": verdict(a[1])
    else: o = analyse(np.load(a[1]).astype(np.complex64)) if a[0] == "real" else analyse(n4.noise((ts.N, ts.N), np.random.default_rng([94, int(a[1])]))) if a[0] == "noise" else plant(int(a[1])); json.dump(o, open(a[2], "w"), indent=1); print(a[:2], {k: v for k, v in o.items() if k != "by_setting"})
