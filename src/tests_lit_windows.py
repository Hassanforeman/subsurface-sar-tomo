#!/usr/bin/env python3
"""tests_lit_windows.py - tests S, U and T repeated on the radar-facing side of each pyramid. Rules: docs/PREREGISTRATION_LIT_WINDOWS_2026-12-22.md.
Usage: tests_lit_windows.py S|U999|T <scene>_<pyramid>   (output: runs/test_<test>_<scene>_<pyramid>.json)"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_s_to_w as tw
CENTRE = {"giza_0207": dict(khufu=(2686, 2649), khafre=(2366, 2154), menkaure=(2251, 1631)),
          "giza_0208": dict(khufu=(3252, 2335), khafre=(2859, 1823), menkaure=(2718, 1282)),
          "giza_0308": dict(khufu=(5504, 12020), khafre=(4851, 10075), menkaure=(4607, 8010))}
AT = {f"{s}_{p}": c for s, d in CENTRE.items() for p, c in d.items()}
for k in AT: tw.SCENES[k] = tw.SCENES[k.rsplit("_", 1)[0]]            # appended, so the seeds of the original scenes are untouched


def crop(key, n):
    from sarpy.io.complex.converter import open_complex
    rd = open_complex(os.path.join(tw.DATA, tw.SCENES[key])); r, c = AT[key]
    return np.asarray(rd[r - n // 2:r + n // 2, c - n // 2:c + n // 2]).astype(np.complex64)


tw.crop = crop
if __name__ == "__main__": getattr(tw, "run_" + sys.argv[1])(sys.argv[2]); print(*sys.argv[1:], "done", flush=True)
