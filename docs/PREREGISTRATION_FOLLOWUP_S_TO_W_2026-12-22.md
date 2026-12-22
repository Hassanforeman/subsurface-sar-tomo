# Pre-registration — follow-up tests S, T, U, V, W — 22 Dec 2026

*Committed before `src/tests_s_to_w.py` was run on any satellite scene. What had been run by then: the synthetic
selftest, and a read of each scene's azimuth spectrum to find its occupied band.*

## 0. Status of these tests
The seven scenes (Giza 02-07, 02-08, 03-08; Bingham; Komati; Butte; Cairo) have been analysed before in this
project, and results at other settings are known. These tests are therefore **pre-specified follow-ups, not
independent confirmation**. Fixing the rules first limits analyst freedom; it does not make old data new.
Known beforehand: the published ratios and pinning; a one-seed synthetic trial in which motion added before look
formation was not recovered on speckle; synthetic noise runs reaching ratios near 5 at N = 11.

**A defect found while preparing this file.** SICD products are zero-padded: the azimuth spectrum is occupied over
78-83 % of the grid in all seven scenes. The published look banks were cut across the whole grid, so their first and
last looks contain empty spectrum. Tests S, U and V use the occupied band; S also repeats the published geometry so
that the effect can be read directly.

## 1. Common definitions
Depth z is in resolution cells (cycles per record). "Pinned" = peak at z <= 2. Looks: Hann, 80 % overlap, 64-px
patches, unless stated. **Motion-free surrogate** of a crop = independent circular Gaussian speckle multiplied by the
crop's local mean-brightness map (9 x 9 boxcar of intensity) and given the crop's mean range and azimuth amplitude
spectra. It has the scene's bright features and bandwidth and, by construction, no motion and no depth information.
Monte Carlo p = (1 + exceedances)/(1 + draws). Holm correction over the seven scenes.
A small p says "unlike motion-free speckle of the same brightness". It does **not** say "structure at depth": real
scatterers differ from speckle in other ways. Hence every rule below also uses the control scenes.

## 2. Test S — is the decision rule calibrated?
Published 24 patches on the centre row of the 512 x 512 centre crop, whitened phase correlation, accumulation,
degree-2 detrend. N = 11, 16, 32, 64, 128. Statistics at each N: (i) the published ratio (contrast over the median
alignment null, 0-5.5 cells); (ii) the same over the full axis 0-N/2; (iii) the largest value at z >= 2 over the
profile median. One p per scene from the maximum over the 15 standardised statistics; 499 surrogates.
- **Primary (occupied band).** *Evidence of something beyond motion-free speckle at Giza*: Holm p < 0.05 in at least
  two of three Giza scenes **and** in none of the four control scenes. Significant at controls too: "a property of real
  imagery, not of Giza". No Giza scene significant: "Giza indistinguishable from motion-free speckle".
- Secondary: the same with normalised cross-correlation (occupied band), judged by the same rule.
- **Reported regardless:** null 50/95/99 % quantiles of the ratio at each N (the calibrated replacement for the fixed
  factor of 5), share of null draws >= 5, share pinned, and the published geometry side by side.

## 3. Test T — what ground motion do the trackers transmit?
A common azimuth displacement A sin(2 pi c u), u = slow time over the occupied band, is imposed on the signal **before**
looks are formed (spectral phase), c = 1, 2, 3, 4, 6 cycles, A = 0, 0.25, 0.5, 1, 2, 4, 8 px. Scenes: pure speckle, point
scatterers in weak speckle, and the 1024 x 1024 centre crops of Giza 02-07 and 03-08. Schemes: accumulated adjacent
looks N = 11 and N = 32; fixed-separation pairs (half-band looks, separation 0.05 and 0.20 of the band, N = 32, no
accumulation). Trackers: whitened phase correlation and normalised cross-correlation.
- gain = median regression slope of the measured series on the series an ideal tracker would report from the same looks;
  hit rate = share of ten disjoint 24-patch stacks whose profile peaks within 0.5 cell of the target.
  Target = c x the share of the record that the bank sweeps (0.73, 0.89, 0.46, 0.31 for the four schemes).
- *Depth recovered* at (c, A): hit rate >= 0.8 **and** the A = 0 hit rate at that target <= 0.2. *Amplitude preserved*:
  gain 0.5-1.5. The two are reported separately, because a tracker may shrink a motion and still place it at the right depth.
  The smallest A at which depth is recovered (or "none up to 8 px") is the result. It replaces the earlier positive controls,
  which shifted finished patches, as the statement of what the pipeline can detect.
- If depth is not recovered at any A up to 8 px on the Giza crops, the nulls must be worded as "the output carries no
  information", never as "nothing moved"; otherwise they are worded as limits at the smallest A recovered.

## 4. Test U — the fixed-separation master/slave reading
Closest reading of the 2022 paper (section 3.1) and the patent: a master and a slave Doppler band a fixed distance apart, swept
together over the band; the instantaneous range and azimuth shifts at each step form a complex series; no accumulation,
no detrend; mean removed. Undisclosed settings are ours. 64 patches tiling the 512 x 512 crop.
Primary: N = 32 steps, look width 1/2 of the band, separation 0.05, normalised cross-correlation. Secondary: phase
correlation (plain and Hann-windowed patches), separation 0.20, look width 1/3.
Statistics (z >= 2): peak over median of the stacked profile; mean over patches of each patch's peak over median.
199 surrogates per scene; per scene p = min(1, 2 x the smaller of the two); Holm over scenes.
- Same decision rule as S. Secondary configurations are descriptive.

## 5. Test V — which error model fits, and does it predict the peak?
Adjacent increments of 1024 patches (2048 x 2048 crop), N = 11 and 32, both trackers; patches with any |increment| > 8 px
dropped and counted; common mean removed; patches split at random into halves. From half one: the increment covariance and
its lag correlations. Closed-form expected depth profiles are computed for (a) the measured covariance, (b) independent pair
errors, (c) errors shared by consecutive pairs (lag-1 = -1/2), (d) a tridiagonal model matched to the measured variance and lag-1 of either sign, and compared
with half two.
- *Mechanism supported* if (N = 11, phase correlation) the measured-covariance prediction peaks within 0.25 cell of
  half two's peak in at least 6 of 7 scenes. The model with the higher correlation to half two is named per scene. If (b)
  is not the best model in most scenes, the paper's random-walk wording is to be amended to the model that is.
- Descriptive: the peak of the un-accumulated increments with a patch-bootstrap interval, real and surrogate, both trackers.
  If the shallow peak reported in section 4.3 of the paper is absent with cross-correlation, or present in the surrogates, it is
  attributed to the tracker; if present only in real scenes with both trackers, it stays open.

## 6. Test W — Test G with dependence-aware uncertainty
Same regions, tiles, look geometry and mask as Test G. The random brightness matching is replaced by its expectation
(weights). Run with phase correlation (as Test G) and with cross-correlation. Tiles overlap, so intervals come from resampling 6 x 6-tile blocks (144 px), 2,000 draws.
Control: the motion of Test T (c = 4; 1, 2, 4, 8 px) imposed on whole cemetery crops before looks are formed.
- Reported: d, 95 % and 90 % intervals, minimum effect detectable at 80 % power (2.8 SE). *Equivalence* within +-0.2 only
  if the 90 % interval lies inside it. If the pre-look motion does not move d by 0.2, Test G is re-labelled "insensitive to
  ground motion of this size" and cannot be cited as a test of whether voids move the surface.

## 7. Deviations
Any change after this commit is listed in the results file with its reason. All scenes and all configurations are reported.
