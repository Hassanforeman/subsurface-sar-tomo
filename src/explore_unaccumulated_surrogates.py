#!/usr/bin/env python3
"""explore_unaccumulated_surrogates.py - EXPLORATORY (22 Dec 2026, not pre-registered).
Published settings of section 4.3 of v6.3 (N = 11, full grid, 24 centre-row patches, phase correlation, un-accumulated,
degree-2 detrend, first increment 0): peak of the real scene and of 1,000 motion-free surrogates; and the same without the dummy zero."""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
from tests_s_to_w import crop, COLS, ROW, OUT

def peaks(img, lo, hi):
    X = lp.adjacent_increments(lp.looks(lp.spectrum(img[ROW:ROW + 64]), lp.adjacent_bank(lo, hi, 11, .8)), np.zeros(24, int), COLS, "phasecorr")
    o = []
    for Y in (X, X[:, 1:]):
        z = lp.zaxis(Y.shape[1]); p = lp.focus(lp.analytic(lp.poly_resid(Y, 2)), z).sum(0); o += [float(z[p.argmax()]), float(p.max() / np.median(p))]
    d = X[:, 1:] - X[:, 1:].mean(); return o + [float((d[:, 1:] * d[:, :-1]).mean() / (d ** 2).mean())]

if __name__ == "__main__":
    out = {}
    for i, k in enumerate(("giza_0207", "giza_0208", "giza_0308", "bingham", "komati", "butte", "cairo")):
        img = crop(k, 512); rng = np.random.default_rng([28, i]); r = peaks(img, 0, 512); N = np.array([peaks(lp.surrogate(img, rng), 0, 512) for _ in range(1000)])
        out[k] = dict(columns=["peak_with_zero", "contrast_with_zero", "peak_no_zero", "contrast_no_zero", "lag1"], real=r, null_pinned_with_zero=float((N[:, 0] <= 2).mean()),
                      null_pinned_no_zero=float((N[:, 2] <= 2).mean()), null_median=np.median(N, 0).tolist(), null_q05=np.quantile(N, .05, 0).tolist(), null_q95=np.quantile(N, .95, 0).tolist())
        print(k, {a: (np.round(b, 2).tolist() if isinstance(b, list) else round(b, 3)) for a, b in out[k].items() if a != "columns"}, flush=True)
    json.dump(out, open(f"{OUT}/explore_unaccumulated_surrogates.json", "w"), indent=1)
