# Why do the published maps look as they do? Exploratory work of 23 December 2026

**Erratum (23 December 2026):** `dense_shifts` in `src/test_n4_slices.py` computes an unnormalised local covariance. All comparisons within sections 2 and 3 used the same tracker. The code is left as it was, because later plans quote its checksum.

Nothing here was fixed beforehand. It gives hypotheses to test on scenes not used so far.

## 1. What sets the published maps apart from noise maps
Roughness of the outline did not separate them. The *framing* does: in the four "second Sphinx" maps the rim is 0.13 to 0.28 times as bright as the middle; in 95% of the noise maps of test N4 it is above 0.38. The published maps show one bright patch on a dark ground.

## 2. What gives a bright middle (`src/explore_framing.py`, 720 cuts each, `runs/framing/`)
| Input | Cut placed | Window | Rim at or below 0.28 | and grain like the published maps |
|---|---|---|---|---|
| Noise | at random | box | 2% | 0.6% |
| Noise | on the brightest spot | box | 7% | 2.2% |
| 12 rough stones at rest (six points each) | on the brightest spot | box | 21% | 5.3% |
| Same | on the brightest spot | Gaussian | 19% | 2.8% |
| Same | on the brightest spot | Hann | 33% | 4.9% |
| 12 stones that move together | on the brightest spot | box | 28% | 7.6% |

Centring on what stands out explains a part. Bright stones that do not move explain more, about as much as stones that do. Soft windows remove the fine threads that the published maps have, so a hard-edged window is the more likely kind. The grain limit is loose, and no published map was matched in detail.

## 3. Real data: the hot spots lie on bright surface (`src/explore_surface.py`, `runs/surface/`)
For real crops, the brightest 2% of the depth map (layers 2 to 16 cycles, each divided by its mean, then averaged) was compared with the surface in the same window. "Peaked" means that a few points dominate the brightness. If the two were unrelated, 10% of the hot spots would lie on the most peaked 10% of the surface. Medians over 18 settings.

| Input | Hot spots on the most peaked 10% | on the least peaked 10% |
|---|---|---|
| Near the Sphinx, 2023-02-07 | 53% | 1% |
| Near the Sphinx, 2023-03-08 | 52% | 5% |
| Khufu, 2024-10-04 | 67% | 1% |
| Khufu, 2024-09-16 | 47% | 0% |
| Menkaure, 2024-10-04 | 78% | 0% |
| Motion-free model of the first scene | 52% | 2% |
| Motion-free model of the third scene | 63% | 2% |
| Plain noise (four) | 6 to 9% | |

The motion-free models are speckle that carries the brightness of the scene and nothing else: no motion, no depth. They show the same effect. **In this reconstruction the bright patches of a depth map are largely a picture of where bright stones lie at the surface.**

**Limits.** Exploratory; crops and measure were chosen tonight. Rank correlations over the whole map are modest (medians 0.17 to 0.55) and change sign in some settings. An earlier test (F) found no link between streaks and brightness with another tracker. It is not known whether the published maps, made with undisclosed settings, behave in this way.

## 4. Tests that follow
1. The rule of section 3, fixed and time-stamped, on scenes not used before.
2. For anyone with the original software: lay the radar brightness image under the tomogram. If the "structure" sits on bright stones, and stays at the same place at all depths, it is the surface.
3. The *Titanic* site: no Capella (9,999 catalogue items) or ICEYE (746) open scene covers the wreck; 44 Sentinel-1 IW complex images do (2017-01-23 to 2026-03-19). Only the listing was read. Sentinel-1 pixels are metres in size, so the bow would span only a few of them along track.
