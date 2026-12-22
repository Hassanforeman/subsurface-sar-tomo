#!/usr/bin/env python3
"""fetch_surface.py - draw Capella spotlight SICD scenes by lot and download the central 768 x 768 pixels of each by byte range.
Usage: fetch_surface.py list | get <folder> [seconds]     Rules: section 3 of docs/PREREGISTRATION_SURFACE_2026-12-23.md"""
import json, os, re, sys, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_september as fs
HERE = os.path.dirname(os.path.abspath(__file__)); N, SEED, TRY, NEED = 768, 20261223, 40, 12
SKIP = ("20240916215711", "20241004001939", "20241123062737", "20241123085831")


def drawn():
    """Up to 40 scenes in random order, one per one-degree cell, none within one degree of Giza or Cairo."""
    L = json.load(open(HERE + "/../docs/capella_spotlight_sicd_list_2026-12-23.json")); o, cells = [], set()
    for i in np.random.default_rng(SEED).permutation(len(L)):
        n, lon, lat = L[i]; c = (round(lon), round(lat))
        if c in cells or any(s in n for s in SKIP) or (abs(lon - 31.2) < 1 and abs(lat - 30) < 1): continue
        cells.add(c); o.append((n, lon, lat))
        if len(o) == TRY: return o
    return o


def recentre(z):
    """Only where the occupied azimuth band runs over the edge of the spectrum (some products keep a Doppler offset): shift it so that the widest empty gap lies at the edge."""
    import tests_surface as ts
    lo, hi = ts.lp.support(z.astype(np.complex64)); n = z.shape[1]
    if hi - lo < .98 * n: return z.astype(np.complex64), 0
    p = (np.abs(ts.lp.spectrum(z.astype(np.complex64))) ** 2).mean(0); k = 25; p = np.convolve(np.r_[p[-k:], p, p[:k]], np.ones(k) / k, "same")[k:-k]; low = p < .25 * np.median(np.sort(p)[n // 2:]); best = (0, 0); run = 0
    for i, v in enumerate(np.r_[low, low]):
        run = run + 1 if v else 0
        if run > best[0]: best = (min(run, n), i)
    if best[0] < .02 * n: return z.astype(np.complex64), 0
    c = int(round(best[1] - best[0] / 2)) % n; return (z * np.exp(-2j * np.pi * c * np.arange(n) / n)[None]).astype(np.complex64), c


def eligible(z):
    """From the surface alone: enough signal, and somewhere a few points dominate (90th percentile of peakedness, 64-pixel window, at least 2; plain speckle gives about 1.45)."""
    import tests_surface as ts
    if not np.isfinite(z).all() or (np.abs(z) == 0).mean() > .01: return False, 0.
    q = float(np.quantile(ts.peaked(z.astype(np.complex64), 64), .9)); return q >= 2, q


if __name__ == "__main__":
    if sys.argv[1] == "list": [print(i, *x) for i, x in enumerate(drawn())]; sys.exit()
    d, lim = sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 150; os.makedirs(d, exist_ok=True); f = d + "/log.json"; log = json.load(open(f)) if os.path.exists(f) else []; t = time.time()
    for n, lon, lat in drawn()[len(log):]:
        if sum(x["used"] for x in log) >= NEED or time.time() - t > lim: break
        s = n.split("_")[5]; u = fs.URL.format(y=s[:4], m=int(s[4:6]), d=int(s[6:8]), n=n); x = dict(scene=n, lon=lon, lat=lat, used=False)
        try:
            S = fs.header(u, f"{d}/{n}"); R, C = sum(q[1] for q in S), S[0][2]; a = fs.rows(u, S, R // 2 - N // 2, C // 2 - N // 2, N, N).astype(np.float32); z, c = recentre(a[..., 0] + 1j * a[..., 1]); ok, q = eligible(z); t_ = open(f"{d}/{n}/sicd.xml").read(); g = lambda k: [float(v) for v in re.findall(rf"<{k}>([-+.0-9eE]+)</{k}>", t_)[:2]]; x.update(rows=R, cols=C, peakedness=q, used=bool(ok), spectrum_shift=c, spacing=g("SS"), incidence=g("IncidenceAng"), pixel=re.findall(r"<PixelType>(.*?)</PixelType>", t_)[:1])
            if ok: np.save(f"{d}/{sum(v['used'] for v in log):02d}.npy", z.astype(np.complex64))
        except Exception as e: x["error"] = repr(e)[:200]
        log.append(x); json.dump(log, open(f, "w"), indent=1); print(x, flush=True)
