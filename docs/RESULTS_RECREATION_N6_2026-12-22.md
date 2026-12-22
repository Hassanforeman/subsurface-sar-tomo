# Test N6: open river water (22 December 2026)

**Erratum (23 December 2026):** `dense_shifts` in `src/test_n4_slices.py` computes an unnormalised local covariance, not the normalised correlation stated here and in its docstring. All comparisons within this test used the same tracker. The code is left as it was, because later plans quote its checksum.

Rules: fourth addendum of `PREREGISTRATION_RECREATION_2026-12-22.md`. 30,000 cuts per input.

| Input | Side | Face | Body | Front | Beside the Great Sphinx | Share of cuts within the grain limit |
|---|---|---|---|---|---|---|
| Speckle | 0.52 | 0.60 | 0.51 | 0.48 | 0.70 | 1.1 to 5.2% |
| Bare desert | 0.53 | 0.61 | 0.53 | 0.53 | 0.69 | 1.1 to 5.1% |
| River water | 0.55 | 0.52 | 0.56 | 0.55 | 0.71 | 1.0 to 4.7% |

**Result.** Water does as well as speckle and desert, within 0.10 on all five maps and with the same share of cuts of the right grain. By the rule fixed beforehand the kind of picture is reproduced over open water. It does not depend on anything fixed below the surface.

**Limits.** The matches are moderate and no map is reproduced in detail. The water is 8 dB darker than the median of the city, so part of this input is probably receiver noise. A river is not the open sea. Nothing here says how the *Titanic* picture was made.
