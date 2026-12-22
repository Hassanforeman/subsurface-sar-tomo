# Pre-registration: fixed-pair and accumulated Doppler tomography on two new long-dwell acquisitions of Giza

First draft 22 December 2026, 15:15 AEST; revised after an outside check of the draft. Locked only when a hash of this file and of `new_scenes_windows_v2.json` has been stamped by an outside service. The analyst of this plan has formed no look, measured no shift and computed no depth profile on either acquisition.

## 1. Data
| | Capella | ICEYE |
|---|---|---|
| Product | CAPELLA_C13_SP_SICD_HH_20241004001939_20241004002012 | ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP |
| Processed aperture | 32.9 s, about 18.0 deg | 17.8 s collected, about 11.0 deg; 86.9 kHz of Doppler processed |
| Image formation | polar format | zero-Doppler grid |
| Viewed from | south-west | east |
| One pixel of shift between looks, line of sight | 0.41 mm/s | 0.71 mm/s |

The last line is v = dx V / R, with dx the azimuth spacing (0.0421 and 0.0656 m), V the platform speed (7,264 and 7,648 m/s) and R the slant range (754.2 and 711.2 km).

## 2. Prior exposure
Neither acquisition has been analysed in this project: no trace in the repository, its history, the working folder or the logs. The project has used seven other scenes, so the behaviour of the pipelines is known. Both products and their previews are public. **The Capella collect has already been processed by someone else:** a public code repository names this collect, and the one of 16 September 2024 (CAPELLA_C13_SP_CPHD_HH_20240916215711_20240916215743), among its inputs. Its results have not been read here and will not be before locking. The Capella scene is therefore new to this project but not to the public, and the ICEYE scene is the cleaner of the two. No earlier use of the ICEYE scene was found. **A second analysis exists.** An independent implementation by a second analyst was run on the same day on the centres of the supplied crops, under its own predictions written beforehand (tests AA to AF of that file; its forecast was no rejection in four primary tests). Draft 1 of this plan (SHA-256 07e6a431...bd6f91) and the first window list (4d4d804e...5511) were frozen before that was discovered. The analyst has read the predictions and not the results. The two are compared only after both are complete, and both are published. The scenes are therefore not untouched by the project as a whole; the protection offered here is that this plan was fixed without knowledge of the outcomes. The windows differ: the other analysis used crop centres, which lie on dark faces at Khafre and Khufu (section 3).

Seen before this draft: metadata, checksums, power spectra, amplitude images.

The Capella collect of 16 September 2024 has not been downloaded or examined. It is held back as a third acquisition under the rule in section 8.

## 3. Validation already done (no tomography)
- *Files.* All checksums of the supplied package match. The six crops come from **two** acquisitions and are not six independent observations.
- *Decoding.* Capella: I + iQ from 16-bit integers; empty part of the azimuth spectrum about 32 dB below the occupied part. ICEYE: amplitude = (code x 3.9535e-4)^4, phase = code x 9.58753e-5 - pi. Of the exponents 1, 2, 3, 3.5, 4, 4.5, 5 the documented value 4 leaves the least power outside the stated band in both directions.
- *Occupied azimuth band.* 0.828 (Capella) and 0.820 (ICEYE), as stated in the metadata. The ICEYE edges are soft, about 5% of the band on each side. The ICEYE metadata give a Doppler centroid of -0.16 of the sampling rate; the measured band is centred within 0.004 of zero, as the stated cone angle and times imply (about 400 Hz). **The measured band is used.**
- *Position.* Capella: rigorous projection agrees with the supplied crop centres to one or two pixels at 84 m height. ICEYE: outlines projected with the supplied rational coefficients fall on the pyramids in the amplitude image; positions derived from the orbit and range fields are about 1,000 rows (100 m in range) away. **The rational coefficients are used.** The cause of the difference is not known.
- *The supplied crops are not usable as they stand.* Each is centred on the centre of a pyramid's base, which in both images falls on the dark side facing away from the radar. The central 512-pixel windows at Khufu and Khafre are 7 to 10 dB darker than the bright patches of the same crop.
- *The satellites see different faces.* ICEYE sees the east faces, Capella the west and south faces; the south faces are seen by both, by ICEYE at a grazing angle.

## 4. Windows (fixed in `new_scenes_windows_v2.json`)
SHA-256 of the window list: b909df7d20a9d58187996bba4a11aee98a3132e8c840ac7d6de6b3a5730b46d4.

512 x 512 pixels, as in v6.5 (64 patches of 64 x 64).
- *Targets, common to both:* the south faces of Khufu, Khafre and Menkaure, centred one third of the way up. Three windows per acquisition.
- *Targets, best lit:* the east faces (ICEYE) and west faces (Capella). Three per acquisition; not comparable between sensors.
- *Controls:* ground points common to both acquisitions, drawn at random with a fixed seed within 420 m of the Capella scene centre. In both products a control window overlaps no pyramid's image, layover or shadow, no target window and no other control. Up to 70 candidates are drawn in order; the first 39 whose brightness lies between 3 dB below and 10 dB above the median of all candidates in both products are used. If fewer pass, all that pass are used and the number is stated. (Done before locking, from brightness alone: 58 candidates, 56 pass, 39 used.) A height of 80 m is assumed; an error of 30 m moves a window by about 25 m in range. The controls are flat ground and do not match the slope, height or masonry of a pyramid face.

The nine-window repeat of v6.6 found one excess with the accumulated pipeline (Khafre, 2023-02-08, p = 0.004, not reproduced). Test AB is therefore also a check on whether such values recur at Khafre.

Khufu lies 370 to 405 m from the Capella scene centre, beyond the 313 m at which polar formatting starts to blur (rho x sqrt(2R/lambda)). Its Capella windows are reported and flagged. The controls span similar distances, so the effect is present in them too.

## 5. Processing, unchanged from v6.5
Code: commit 832035a9233f95438ef30d036284d346a58690f8 of the project repository (src/tests_new_scenes.py, src/tests_s_to_w.py, src/lookpair.py, src/tests_y_z.py, src/fetch_new_scenes.py). Seeds are fixed in the code. Python 3, numpy, scipy. Look banks lie inside the measured occupied band.
- **Primary (test AA):** fixed pair, half-band Hann looks, separation 0.05, 32 steps, normalised cross-correlation, complex shift, mean removed; largest value at |z| >= 2 cells over the median, stacked and patch-averaged; 999 motion-free surrogates.
- **Accumulated pipeline (AB):** test S, both trackers.

## 6. Predictions recorded before any run
| Prediction | Author | Analyst |
|---|---|---|
| More anomalies with longer collects | yes | 60% for an excess in the primary statistic in at least one acquisition |
| Accumulated pipeline peaks within two cells | — | 97% |
| Excess at the same place and depth in both sensors, stronger at the pyramids than in controls | open question | 3% |

## 7. Tests and rules
**Step 0. Is the ICEYE image focused as assumed?** Its metadata disagree with the image in two places (section 3). Before any test, up to twelve of the brightest isolated points outside the pyramids are cut out, and the images made from the first and the second half of the band are registered on each. The five sharpest are used (largest ratio of peak to mean power). The median azimuth offset must be below 0.5 pixel; otherwise the ICEYE scene is void.

**AA. Is there an excess at the pyramids?** For each of the 12 target windows (six per acquisition), p = 2 x min(p stacked, p patches) with 999 surrogates; Holm over the 12. *Excess:* adjusted p < 0.05.

**AB. Does the excess of v6.6 at Khafre recur?** Test S on all 12 target windows, both trackers. Confirmatory: the four Khafre windows x two trackers, 999 surrogates, Holm over eight. The other 16 values (499 surrogates) are corrected separately. A recurrence at Khafre is reported in the abstract. AB alone does not trigger "contradicts v6.5".

**AC. Is it specific to the pyramids?** The statistic that gave the smaller p in AA is standardised against the window's own surrogates, Z = (observed - median) / interquartile range (199 surrogates at the controls), and ranked among the controls of the same acquisition. *Specific:* above all controls, and an excess under AA. Raw ranks are reported too. This is specificity against flat ground only.

**AD. Does more time give more anomalies?** The azimuth band of every window is limited to its central 1/4, 1/2 and whole, that is about 8, 16 and 33 s (Capella) and 4, 9 and 18 s (ICEYE). Pixels, footprint and patches stay the same; resolution becomes coarser with less time, which cannot be avoided. For every window and duration: Z of both statistics, and whether p <= 0.05 before correction (an *anomaly*; 199 surrogates). The slope of Z on log2(time) is tested by permuting durations within windows (9,999 draws), one-sided, for the controls and for the targets minus the mean of the controls.
*Controls rise* (p < 0.025 for either statistic in both acquisitions): longer collects produce more departures from motion-free speckle on ordinary ground, a property of the processing or of real ground as such. *Targets rise more than controls* (same rule): the increase is specific to the pyramids. The number of anomalies at each duration is reported beside this.

**AE. Are anomalies consistent?** Over the control points and the three south faces: (i) are points with p <= 0.05 in one sensor the same points as in the other, more often than expected (9,999 permutations of points, one-sided 0.05)? (ii) A peak at z cells corresponds to f = z / (0.45 T), with T = 32.9 and 17.8 s. Two peaks agree if their f differ by at most half of the coarser cell, 0.5 / (0.45 x 17.8 s) = 0.062 Hz. Agreement is stated for every point anomalous in both; the permutation test needs three such points. (iii) The same two questions between the first and the second half of the band within each acquisition.

**AF. Could a stationary scene have done it?** Runs only for windows with an excess under AA. Fixed now, in the code named above: families Y1 and Y2 of v6.5 (499 draws), and a *drift check* in which a polynomial of degree 2 is removed from every shift series, in the window and in 499 surrogates. The drift check is there because height above the focus plane and distance from the scene centre move features slowly between looks in a long collect although nothing on the ground moves. An excess with p > 0.05 against any of the three is attributed to stationary ground or geometry. Families invented later are exploratory.

**AG. Could the instrument have seen motion?** On every target window, a displacement D cos(2 pi c u + phi) is imposed before the looks are formed, with D of 0.25, 0.5, 1, 2, 4 and 8 pixels, c of 4.5 and 5 cycles over the band, and 40 random phases. (Half-band looks remove whole numbers of cycles from six upward, and below about 4.3 cycles the peak falls short of the two-cell limit.) The peak is sought at |z| >= 2 as in AA; recovery means within 0.5 cell of the ideal series. *Sensitive at D:* at least 32 of 40, and at most 8 of 40 for motion-free surrogates. A window not sensitive at any D up to 8 at either c is uninformative and supports no null.

## 8. What each outcome will mean
- **Contradicts v6.5:** in both acquisitions the south face of the same pyramid shows an excess (AA), above all controls (AC), not attributed to stationary ground or geometry (AF), with peaks that agree in frequency (AE ii, pairwise). This will be reported as a replicated, unexplained signal specific to the pyramid, and the abstract and conclusion of the paper will be changed. It would still not give a depth in metres.
- **Weakens v6.5:** an excess specific to a pyramid and not attributed under AF, in one acquisition only. Reported in the abstract as unexplained.
- **Agrees with v6.5:** no excess at target windows that are sensitive; or excesses that also occur at controls or are attributed under AF.
- **Uninformative:** target windows not sensitive under AG.

**Held-back scene.** If a target window passes AA, AC and AF in either acquisition, the Capella collect of 16 September 2024 is tested once: the same ground points are projected into it, a face that it does not see is "not testable", and *replicated* means AA with Holm over the testable faces, AC, AF and agreement in frequency.

## 9. Failure conditions
The run is void, and is repeated only after a dated amendment, if: synthetic speckle gives p <= 0.05 (either statistic, uncorrected) in more than 10% of 100 images with 99 surrogates each; the measured band differs from section 3 by more than 0.02; a re-downloaded sample differs from the supplied file; or fewer than 25 control windows can be used. Windows are never moved after a depth profile has been seen.

## 10. Reporting
Every window, statistic and p-value is published, including failures, and results that contradict v6.5 appear in the abstract. Changes after locking are listed as deviations with the time and reason. Two acquisitions are two observations: no claim is made about Giza in general from the number of windows or patches.

## 11. Known limits
The centre crops of v6.5 were partly misplaced (one on a dark face, one off the pyramids); the lit-face repeat of 22 December 2026 is the comparison for this plan.
Pyramid faces are steep and the controls are mostly flat, so a difference between them can come from shape alone; AF addresses this only as far as its models go. A 512-pixel window covers about 22 m (Capella) and 34 m (ICEYE) along track. The published processing is not fully disclosed.

## 12. Changes from draft 1 to this version
All came from an outside check of the method, made without access to any result on these scenes: motion tests moved to frequencies the scheme can pass; durations compared on a fixed footprint; frequency agreement defined; controls redrawn because three overlapped target windows in the Capella product, and matched for brightness in both products; test AB given a rule; the stationary families fixed in advance and a drift check added; a focusing check of the ICEYE image added; the rule for the held-back scene written out. No simulation of motionless ground on a height model is included; that is a limit of AF.
