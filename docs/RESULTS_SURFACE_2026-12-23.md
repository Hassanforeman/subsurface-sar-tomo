# Results: do the hot spots of a depth map sit on the surface?

Plan: `PREREGISTRATION_SURFACE_2026-12-23.md`, locked with the code and an outside timestamp before any of the drawn scenes was downloaded. Run once. No change after locking. All values: `runs/surface_locked/`.

## Answer
**Confirmed in 12 of 12 scenes.** The method was run on twelve Capella spotlight images drawn by lot from an open catalogue, none of them Giza. In every one the hottest 2% of the depth map lies on the most sharply peaked parts of the surface image far more often than chance. If the two were unrelated the share would be 10%. The median share is **76%** (43% to 99%; p = 0.007 in each scene, the smallest value that this test can give).

![Twelve scenes](figures/twelve_scenes.png)

Left of each pair: the radar image of the surface, hottest 2% of the depth map outlined. Right: the depth map (tracking window 64 pixels, one separation). Percentages: median over the 18 settings.

| Scene | Date | Share | p | Range over 18 settings | 16-pixel window: share (p) | Surface turned by 90 degrees | Nine motion-free models: share (window 64) | Map predicted from the surface, r |
|---|---|---|---|---|---|---|---|---|
| Florida, Gulf coast | 20240514 | 0.60 | 0.007 | 0.09 to 0.78 | 0.24 (0.007) | 0.06 | 0.81 to 1.00 | 0.38 |
| Miami, Florida | 20260418 | 0.67 | 0.007 | 0.58 to 0.87 | 0.24 (0.007) | 0.09 | 0.83 to 0.98 | 0.49 |
| Kilauea, Hawaii | 20250205 | 0.97 | 0.007 | 0.93 to 1.00 | 0.23 (0.028) | 0.48 | 0.32 to 0.79 | 0.16 |
| Guatemala City | 20241126 | 0.83 | 0.007 | 0.76 to 0.90 | 0.27 (0.007) | 0.03 | 0.72 to 0.91 | 0.56 |
| Shanghai | 20220223 | 0.77 | 0.007 | 0.52 to 0.87 | 0.23 (0.007) | 0.06 | 0.63 to 0.94 | 0.62 |
| Western Russia | 20241024 | 0.99 | 0.007 | 0.87 to 1.00 | 0.41 (0.007) | 0.00 | 0.84 to 1.00 | 0.33 |
| American Samoa | 20241127 | 0.64 | 0.007 | 0.56 to 0.86 | 0.24 (0.007) | 0.28 | 0.45 to 0.86 | 0.38 |
| Botswana | 20210429 | 0.43 | 0.007 | 0.37 to 0.53 | 0.17 (0.014) | 0.08 | 0.26 to 0.57 | 0.25 |
| Eastern Turkey | 20240214 | 0.55 | 0.007 | 0.25 to 0.76 | 0.24 (0.007) | 0.10 | 0.31 to 0.87 | 0.39 |
| Gujarat, India | 20221010 | 0.79 | 0.007 | 0.38 to 0.94 | 0.15 (0.207) | 0.15 | 0.49 to 0.81 | 0.42 |
| Nevada | 20260816 | 0.76 | 0.007 | 0.53 to 0.89 | 0.27 (0.007) | 0.05 | 0.72 to 0.96 | 0.62 |
| Connecticut | 20240515 | 0.81 | 0.007 | 0.47 to 0.96 | 0.34 (0.007) | 0.01 | 0.52 to 0.96 | 0.29 |

Fourteen scenes were drawn. Two were passed over by the rule on peakedness fixed beforehand: CAPELLA_C09_SP_SICD_HH_20241002182556_20241002182627 (1.57) and CAPELLA_C13_SP_SICD_HH_20260226105522_20260226105534 (1.67). All scene names, pixel spacings and incidence angles are in `runs/surface_locked/fetch_log.json`; one scene (Shanghai) needed a shift of its Doppler spectrum.

## Checks
- Fresh noise: 0 of 20 images gave a false alarm (at most 3 allowed).
- Structure planted away from the surface was recognised as such in 10 of 10 noise images (at least 8 needed). The test could therefore have said no.

## Secondary
- *Prediction.* Images with the brightness and spectrum of each scene, but with fresh speckle and no motion, predict where the real depth map is hot in 12 of 12 scenes (p = 0.007 each; at least 8 needed). The correlations are moderate, 0.16 to 0.62.
- *More than the surface explains?* Compared at window 64, the six settings used for the models, the real share lies above all nine models in 2 scenes (Kilauea; Gujarat, 0.89 there), below all nine in 2 (both in Florida), and among them in 8. The main column is the median over all 18 settings, for which Gujarat is 0.79. With nine models one expects about 2.4 of 12 outside by chance alone. No sign of an excess.

## What this does and does not show
- It shows that, with this reconstruction, bright and sharply peaked surface features decide where a depth map is hot. This happens in towns, ports, lava, fields and desert, with no underground structure assumed anywhere.
- It does not show that nothing lies beneath any of these places, or beneath Giza.
- It does not make a real deep signal visible, and it warns that one could be hidden. When squares were planted in five real scenes (reported without a rule), they held 86%, 19%, 52%, 57% and 1% of the hot spots: the surface can outshine them.
- The published processing is not disclosed in full. The result applies to this reconstruction, and to others as far as they track a moving window between looks.
- Part of the share comes from the tracking window itself, which spreads one strong point over a rectangle. With a 16-pixel window the shares fall to 15% to 41%, still p <= 0.05 in 11 of 12 scenes.
- The rule on peakedness leaves out the smoothest scenes, so the result is about scenes with contrasts.
- Botswana shows long bands along field borders rather than single points: contrasts do it too.

## A solid patch at rest gets bright borders
A second, independently written reconstruction (iterative optical flow) gave bright borders around solid, motionless bright patches, with a separation that follows the window. This was repeated with the normalised correlation of this project (`src/check_solid_square.py`; 13 x 13 pixel patch, 16 images, range window 32; exploratory).

| Azimuth window (pixels) | Distance between the two brightest borders | Borders over centre |
|---|---|---|
| 12 | 23.0 | 1.4 and 1.6 |
| 24 | 28.0 | 2.2 and 2.5 |
| 36 | 38.5 | 2.1 and 2.4 |
| 48 | 50.0 | 2.0 and 2.3 |

From window 12 to 36 the distance grows by 15.5 pixels; the second reconstruction gave 15.5 to 20.5 pixels, depending on the shape. Without a patch the distance does not follow the window (46.5, 38.5, 45.5, 46.0). The peak search alone gives ratios of 1.3 to 1.8 there, so only the excess over that, and the trend, count. At window 48 the distance is close to that of empty noise and carries little weight.

A practical check follows for any map of this kind: **repeat it with another window. An outline that changes size with the window belongs to the window.**

## With another tracker (exploratory, after the test)
The second analyst's processing (rectangular looks, least-squares optical flow, taper on the series, 1 to 3.75 cycles; `src/cross_tracker.py`) was run on the same twelve scenes. Share of the hot spots on the most peaked tenth of the surface (p by shifts; smallest possible value 0.010 to 0.012).

| Scene | Window 32 x 24 | surface in 16 pixels | Window 64 x 64 | surface in 16 pixels |
|---|---|---|---|---|
| Florida, Gulf coast | 0.49 (0.010) | 0.30 (0.010) | 0.45 (0.010) | 0.23 (0.021) |
| Miami, Florida | 0.48 (0.012) | 0.35 (0.012) | 0.41 (0.012) | 0.18 (0.035) |
| Kilauea, Hawaii | 0.87 (0.010) | 0.48 (0.010) | 0.98 (0.010) | 0.31 (0.010) |
| Guatemala City | 0.82 (0.010) | 0.51 (0.010) | 0.75 (0.010) | 0.21 (0.103) |
| Shanghai | 0.64 (0.010) | 0.49 (0.010) | 0.62 (0.010) | 0.23 (0.021) |
| Western Russia | 0.72 (0.012) | 0.53 (0.012) | 1.00 (0.012) | 0.36 (0.047) |
| American Samoa | 0.44 (0.010) | 0.29 (0.010) | 0.45 (0.010) | 0.20 (0.010) |
| Botswana | 0.71 (0.010) | 0.35 (0.010) | 0.53 (0.010) | 0.15 (0.103) |
| Eastern Turkey | 0.89 (0.010) | 0.53 (0.010) | 0.91 (0.010) | 0.31 (0.010) |
| Gujarat, India | 0.71 (0.010) | 0.41 (0.010) | 0.54 (0.010) | 0.29 (0.021) |
| Nevada | 0.64 (0.010) | 0.50 (0.010) | 0.87 (0.010) | 0.25 (0.062) |
| Connecticut | 0.79 (0.010) | 0.51 (0.010) | 0.53 (0.010) | 0.24 (0.010) |

Median 0.71 and 0.58 (0.48 and 0.23 with 16 pixels for the surface); p at or below 0.05 in 12 of 12 scenes at both windows. Four noise images: 0.05 to 0.12, none significant.

On the twelve scenes of the leak test, which were drawn without the rule on contrast, the same measure is significant in 8 of 12 (32 x 24) and 7 of 12 (64 x 64). It fails on the smoothest ones (Gibraltar, central Mongolia, the coast of Myanmar). The finding is about scenes with contrast.

In that analyst's own simulated scenes the overlap was small (median 13.7%), and the real result was not reproduced there. The cause is not known; those surfaces may be less peaked than real ones.

**Corrections, 23 December 2026, after an outside check:** the turned surface was labelled 180 degrees and is 90; the fourth planted value was given as 52% and is 57%; the settings of the model comparison and the names of the two scenes passed over were missing.
