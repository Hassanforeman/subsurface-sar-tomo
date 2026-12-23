# Results: the deep layers repeat one number per place

Plan: `PREREGISTRATION_LEAK_2026-12-23.md`, locked with the code and an outside time-stamp before the scenes were downloaded. Run once, no change afterwards. Values: `runs/leak_locked/`.

## Answer
**Confirmed in 12 of 12 scenes** (at least 8 needed). In every new scene the layer at 16 cycles is nearly the same map as |last reading - first reading| of the measured shifts: rank correlation 0.981 to 0.988. In every scene 1.8% to 2.0% of the pixels stay among the brightest 2% through at least 8 of the 15 layers. These are the upright "shafts". Independent layers would give almost none.

| Scene | Date | Layer 16 against the ends | Shafts | Left with a taper | Layer 6 against 16 |
|---|---|---|---|---|---|
| Gibraltar | 20210807 | 0.988 | 1.83% | 0.00% | 0.88 |
| Montserrat | 20241124 | 0.985 | 1.96% | 1.10% | 0.86 |
| Kunming, China | 20211123 | 0.988 | 1.88% | 0.54% | 0.90 |
| Central Mongolia | 20260415 | 0.988 | 1.85% | 0.00% | 0.85 |
| Etna, Sicily | 20240801 | 0.987 | 1.87% | 0.00% | 0.85 |
| Buenos Aires | 20241121 | 0.987 | 1.91% | 0.65% | 0.92 |
| Coast of Myanmar | 20240731 | 0.985 | 1.85% | 0.00% | 0.85 |
| North-west Alaska | 20221009 | 0.987 | 1.91% | 0.14% | 0.87 |
| Wallis Island | 20241126 | 0.985 | 1.97% | 1.13% | 0.87 |
| Oslo | 20241126 | 0.982 | 1.86% | 1.52% | 0.90 |
| Atlas, Morocco | 20240805 | 0.987 | 1.87% | 0.10% | 0.85 |
| Managua | 20241128 | 0.981 | 1.93% | 1.11% | 0.89 |

Five new noise images: 0.985 to 0.989, shafts 1.8% to 1.9%, none left with a taper.

## Checks
10 of 10 passed (9 needed). An oscillation planted at one depth was seen at that depth and not above or below it, so a real layer can be told from a shaft. Series that are independent from pair to pair gave neither the correlation nor the shafts, so the answer could have been no.

## How a shaft arises
Half-band looks overlap strongly, so the measured shift is one slow curve. The Fourier transform treats it as if it repeated without end, and at the seam the curve jumps from its last value back to its first. A jump holds every frequency. The mismatch of one place is therefore copied into every layer, and stacking the layers draws a column. Levelling every layer to the same mean, a common display step, makes the column equally bright at all depths.

## What this does and does not show
- A second cause exists. With a Hann taper the shafts vanish in noise and in four scenes, but in others up to 82% of their area remains (Oslo). There, strong points of the surface keep a place bright at all depths (`RESULTS_SURFACE_2026-12-23.md`).
- Given a slow series the relation follows from arithmetic. The test shows that series from real scenes are that slow.
- It concerns this reconstruction: half-band Hann looks, separations of 0.025 to 0.1 of the band, a plain Fourier transform without a taper. At a separation of 0.2, where readings run into the one-pixel limit, the effect was much weaker in development. Whether the published processing used a taper is not stated in the sources known to the author.
- **It needs looks with soft edges.** See the last section: with hard-edged (rectangular) looks the effect all but disappears. The taper of the published looks is not disclosed.
- It does not explain spirals.
- It says nothing about what lies beneath any of these places or beneath Giza.

**A check for anyone with the original software:** multiply each pixel's series by a taper that falls to zero at both ends and repeat the transform; and compare the deepest layer with |last reading - first reading|.

## Where the effect ends (exploratory, after the test)
`src/explore_leak_robust.py`; one noise image, Gibraltar, Oslo and a Giza crop (Khufu, October 2024); window 64. Range over the four images, straight line removed: correlation of layer 16 with the ends; shafts.

| Look width (part of the band) | separation 0.025 | 0.05 | 0.1 | 0.2 |
|---|---|---|---|---|
| 0.7 | 0.98 to 0.99; 1.9 to 2.0% | 0.99 to 1.00; 2.0% | 0.99 to 1.00; 2.0% | 0.92 to 0.97; 1.7 to 1.9% |
| 0.5 (the locked test) | 0.97 to 0.99; 1.6 to 1.8% | 0.98 to 0.99; 1.8 to 1.9% | 0.98 to 0.99; 1.8 to 2.0% | 0.75 to 0.82; 0.1 to 0.2% |
| 0.33 | 0.84 to 0.93; 0.2 to 1.8% | 0.91 to 0.95; 0.8 to 1.5% | 0.81 to 0.91; 0.4 to 0.8% | 0.06 to 0.36; 0.0% |
| 0.2 | 0.22 to 0.50; 0.0 to 0.2% | 0.29 to 0.39; 0.0% | 0.01 to 0.46; 0.0% | 0.03 to 0.29; 0.0% |

- Removing only the mean, or nothing, instead of a straight line changes little at look widths of 0.33 and more.
- **The effect needs wide looks.** It is strong at half the band, which is what the publications describe, weaker at a third, and gone at a fifth. Where many readings reach the one-pixel limit (separation 0.2) it also fades.
- So a map made with narrow looks would need another explanation for its shafts.

## The edge of the looks decides, not the tracker (exploratory, after the test)
The second analyst's processing gives almost no shafts. It differs from this one in the tracker (least-squares optical flow) and in the looks (rectangular, not Hann). `src/explore_leak_taper.py` crosses the two; half-band looks, separation 0.05, window 64. Correlation of layer 16 with the ends; shaft area.

| Image | Hann, correlation | Hann, optical flow | Hamming, correlation | Hamming, optical flow | Rectangular, correlation | Rectangular, optical flow |
|---|---|---|---|---|---|---|
| Noise | 0.99; 1.9% | 0.98; 1.7% | 0.79; 1.3% | 0.81; 0.8% | 0.15; 0.0% | 0.16; 0.0% |
| Gibraltar | 0.99; 1.8% | 0.99; 1.7% | 0.76; 1.1% | 0.77; 0.9% | -0.01; 0.0% | -0.01; 0.0% |
| Etna | 0.99; 1.9% | 0.98; 1.8% | 0.82; 1.4% | 0.83; 1.1% | 0.07; 0.0% | 0.07; 0.0% |
| Oslo | 0.98; 1.9% | 0.99; 1.9% | 0.90; 1.7% | 0.93; 1.8% | 0.46; 1.3% | 0.39; 0.8% |
| Miami | 0.99; 2.0% | 0.99; 2.0% | 0.88; 1.9% | 0.91; 1.9% | 0.28; 0.7% | 0.28; 0.4% |
| Giza (Khufu, October 2024) | 0.99; 1.9% | 0.99; 1.8% | 0.79; 1.5% | 0.80; 1.3% | 0.13; 0.0% | 0.13; 0.0% |

Both trackers give the same answer for each look shape. Soft edges make the shift series smooth, so only the end gap reaches the deep layers. Hard edges add real scatter from pair to pair, which fills the deep layers with something else. Where the surface has strong points (Oslo, Miami) some shafts remain even then.

**The question that decides whether this explanation can apply to the published maps: was a taper put on the looks, and which one?**

## Ten shapes of look, twelve scenes (exploratory, after an outside check)
The section above speaks of soft and hard edges. An outside check found this too coarse: a Taylor window of -30 dB, common in SAR, removes the relation in noise. `src/explore_leak_windows.py`, `runs/leak_windows.json`; normalised correlation, half-band looks, separation 0.05, window 64; three noise images and the twelve scenes of the test.

| Shape of the looks | Value at the edge | Noise: correlation; shaft area | Twelve scenes: correlation | Twelve scenes: shaft area |
|---|---|---|---|---|
| Hann | 0 | 0.98 to 0.99; 1.87 to 1.89% | 0.98 to 0.99 | 1.83 to 1.98% |
| Blackman | 0 | 0.98 to 0.98; 1.82 to 1.86% | 0.98 to 0.99 | 1.79 to 1.99% |
| Kaiser 6 | 0.015 | 0.98 to 0.98; 1.86 to 1.88% | 0.98 to 0.99 | 1.81 to 2.00% |
| Tukey 0.5 | 0 | 0.96 to 0.97; 1.47 to 1.55% | 0.96 to 0.98 | 1.47 to 1.91% |
| Tukey 0.2 | 0 | 0.82 to 0.82; 0.08 to 0.16% | 0.82 to 0.91 | 0.14 to 1.79% |
| Hamming | 0.08 | 0.76 to 0.79; 1.28 to 1.41% | 0.76 to 0.90 | 1.10 to 1.93% |
| Kaiser 2.5 | 0.304 | 0.13 to 0.27; 0.00 to 0.00% | 0.10 to 0.52 | 0.00 to 1.53% |
| Taylor 35 dB | 0.163 | 0.40 to 0.46; 0.18 to 0.37% | 0.36 to 0.73 | 0.22 to 1.75% |
| Taylor 30 dB | 0.243 | 0.21 to 0.30; 0.00 to 0.01% | 0.19 to 0.60 | 0.00 to 1.57% |
| rectangular | 1 | 0.02 to 0.15; 0.00 to 0.00% | -0.01 to 0.48 | 0.00 to 1.69% |

- **The relation needs looks that fade gently to almost nothing at the edge** (Hann, Blackman, Kaiser 6, Tukey 0.5). A pedestal at the edge (Taylor, Kaiser 2.5, rectangular) or a steep fall (Tukey 0.2) weakens or removes it.
- **Real scenes differ from noise.** With rectangular looks noise gives no shafts, but six of the twelve scenes keep them on 0.41% to 1.69% of the pixels (Montserrat, Kunming, Buenos Aires, Wallis, Oslo, Managua). There the correlation with the end gap is at most 0.48, so the end gap does not make them. Strong points of the surface are the likely cause; this was not tested by rule.

**Erratum to the plan.** Section 3 of the plan says that at least nine scenes are needed for "confirmed"; two thirds of twelve is eight, which the code uses. Nine is the smallest number of usable scenes for any conclusion. The result, twelve of twelve, passes either way.
