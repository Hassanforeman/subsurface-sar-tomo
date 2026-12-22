#!/usr/bin/env python3
"""explore_fixed_pair_butte.py - EXPLORATORY (22 Dec 2026, not pre-registered). Test U, primary configuration: where in the profile the
excess of a scene over its motion-free surrogates lies, how many patches carry it, and whether neighbouring 512 x 512 crops show it."""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
from tests_s_to_w import crop, UCONF, OUT, GUARD
n, w, sf, est = UCONF["primary"]; z = np.linspace(-n / 2, n / 2, 599); g = np.abs(z) >= GUARD

def prof(im, lo, hi):
    m, sl = lp.pair_bank(lo, hi, n, w, sf); sp = lp.spectrum(im); r, c = lp.grid(*im.shape)
    dy, dx = lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, sl), r, c, est); Y = dx + 1j * dy
    return lp.focus(Y - Y.mean(1, keepdims=True), z), float(np.sqrt((np.abs(Y - Y.mean(1, keepdims=True)) ** 2).mean()))

st = lambda T: float(T.sum(0)[g].max() / np.median(T.sum(0)[g]))
if __name__ == "__main__":
    key = sys.argv[1]; big = crop(key, 2048); lo, hi = [round(v / 4) for v in lp.support(big)]; rng = np.random.default_rng([29, len(key)]); out = {}
    T, rms = prof(big[768:1280, 768:1280], lo, hi); S = [prof(lp.surrogate(big[768:1280, 768:1280], rng), lo, hi) for _ in range(60)]
    p = T.sum(0); e = T[:, g].sum(1); o = np.argsort(e)[::-1]
    out["centre"] = dict(stat=st(T), rms_px=rms, sur_rms=float(np.median([s[1] for s in S])), peak_beyond_guard=float(z[g][p[g].argmax()]), share_top1=float(e[o[0]] / e.sum()), share_top5=float(e[o[:5]].sum() / e.sum()),
                         stat_without_top=[st(np.delete(T, o[:k], 0)) for k in (1, 2, 5, 10)], sur_q=np.quantile([st(s[0]) for s in S], [.5, .95, 1]).tolist(), stat_beyond={str(c): [float(p[np.abs(z) >= c].max() / np.median(p[g])), float(np.quantile([s[0].sum(0)[np.abs(z) >= c].max() / np.median(s[0].sum(0)[g]) for s in S], .95))] for c in (2, 2.5, 3, 4, 6)})
    out["neighbours"] = []
    for i, (a, b) in enumerate([(0, 0), (0, 768), (0, 1536), (768, 0), (768, 1536), (1536, 0), (1536, 768), (1536, 1536)]):
        im = big[a:a + 512, b:b + 512]; r = st(prof(im, lo, hi)[0]); q = np.array([st(prof(lp.surrogate(im, rng), lo, hi)[0]) for _ in range(99)])
        out["neighbours"].append(dict(crop=[a, b], stat=r, p=float((1 + (q >= r).sum()) / 100), sd=float((r - q.mean()) / q.std())))
    json.dump(out, open(f"{OUT}/explore_fixed_pair_{key}.json", "w"), indent=1); print(key, json.dumps(out), flush=True)
