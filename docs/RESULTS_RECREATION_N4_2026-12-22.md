# Test N4: published maps matched by cuts through noise and bare desert (22 December 2026)

**Erratum (23 December 2026):** `dense_shifts` in `src/test_n4_slices.py` computes an unnormalised local covariance, not the normalised correlation stated here and in its docstring. All comparisons within this test used the same tracker. The code is left as it was, because later plans quote its checksum.

Rules: second addendum of `PREREGISTRATION_RECREATION_2026-12-22.md`. Code: `src/test_n4_slices.py`. 120,000 cuts from synthetic speckle, 60,000 from bare desert, no smoothing step.

| Published map | Best r, speckle | Share of 100 held-out noise maps matched no better | Best r, desert | Same share |
|---|---|---|---|---|
| Side | 0.52 | 0.43 | 0.53 | 0.49 |
| Face | 0.61 | 0.63 | 0.64 | 0.68 |
| Body | 0.58 | 0.55 | 0.56 | 0.56 |
| Front | 0.67 | 0.70 | 0.65 | 0.68 |
| Section beside the Great Sphinx | 0.70 | 0.72 | 0.70 | 0.72 |

Held-out noise maps are themselves matched with a best r of 0.38, 0.54 and 0.88 (5%, median, 95%) in speckle. All five published maps lie well inside that range: noise matches them as well as it matches other noise. By the rule fixed beforehand none contains something this noise lacks, as far as this comparison can see.

**What it does not show.** The matches are moderate. No cut reproduces a published map in detail, and none looks like the published face. The section beside the Great Sphinx carries drawn ellipses and a colour bar, which lower its match. Correlation on 64 x 96 cells sees broad shapes only. Tests N and N3 were stopped early and are not reported as complete.
