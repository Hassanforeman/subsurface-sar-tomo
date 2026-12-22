#!/usr/bin/env python3
"""followup_lit_khafre.py - follow-up of the test S excess on Khafre, 2023-02-08. Rules: addendum of docs/PREREGISTRATION_LIT_WINDOWS_2026-12-22.md.
Usage: followup_lit_khafre.py fresh | Y1 | Y2 | row0 ... row7   (output: runs/followup_lit_khafre_<part>.json)"""
import sys, numpy as np
import tests_lit_windows as tl, tests_y_z as ty
tw = tl.tw; lp = tw.lp; KEY = "giza_0208_khafre"; PARTS = ["fresh", "Y1", "Y2"] + [f"row{i}" for i in range(8)]


def main(part):
    img = tl.crop(KEY, 512); b = lp.support(tl.crop(KEY, 2048)); lo, hi = round(b[0] / 4), round(b[1] / 4); rng = np.random.default_rng([71, PARTS.index(part)]); info = {}
    shift = tw.ROW - 64 * int(part[3:]) if part.startswith("row") else 0
    st = lambda im: tw.s_stats(np.roll(im, shift, 0), lo, hi, rng)
    if part in ("Y1", "Y2"): draw, info = ty.family(img, part == "Y2")
    else: draw = lambda r: lp.surrogate(img, r)
    n = {"fresh": 1999, "Y1": 999, "Y2": 999}.get(part, 499); real = st(img); N = np.array([tw.vec(st(draw(rng))) for _ in range(n)]); p, m = tw.max_stat_p(tw.vec(real), N)
    lab = [f"{k}:{s}" for k in tw.NS for s in ("legacy", "full", "unpinned")]
    tw.save(f"followup_lit_khafre_{part}", dict(info, part=part, draws=n, band=[lo, hi], real=real, p_max=p, max_z=m, p_each={l: tw.pval(tw.vec(real)[j], N[:, j]) for j, l in enumerate(lab)}, q95={l: float(np.quantile(N[:, j], .95)) for j, l in enumerate(lab)}))


if __name__ == "__main__": main(sys.argv[1]); print(sys.argv[1], "done", flush=True)
