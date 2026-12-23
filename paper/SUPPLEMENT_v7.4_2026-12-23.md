# Supplement to "No Reproducible Evidence for Deep Subsurface Structures Beneath the Giza Plateau"

**Hassan Foreman** — independent researcher\
Supplement to preprint v7.4, 23 December 2026.

This supplement holds the tests that failed, decided nothing or support a statement of the paper at more length than it needs there. Section, table and figure numbers without an S refer to the paper, and so do the references in brackets.

## S1. Test T in detail (§4.3)

Earlier versions planted their positive controls by shifting finished patches. That tests everything after the tracker and nothing before it. It also favours the tracker used, because a circular shift of a patch is read exactly by phase correlation, whereas a real displacement of the scene is not: at 11 looks a true two-pixel displacement of the image is returned as 0.18 pixel by whitened phase correlation and 1.9 pixels by normalised cross-correlation, and at 32 looks as 0.02 and 1.1–1.4 [27]. Test T instead imposes a common azimuth displacement, A sin(2πcu) over the collect, on the complex signal before any look is formed. It was applied to pure speckle, to point scatterers in weak speckle and to crops of two Giza scenes, with both pipelines and both trackers. The gain is the slope of the measured series on the series that an ideal tracker would report from the same looks.

**On speckle no scheme returns the motion** (Fig. 2). With either tracker, in the accumulated pipeline and in the fixed pair at separation 0.05, the gain stays within ±0.02 of zero for every motion of one to eight pixels that the looks could resolve. At the wider separation it scatters about zero. The depth of the imposed motion was never recovered on speckle at any frequency that could be scored. This is what Proposition 2 leads one to expect, and it was first seen in a synthetic design check in November 2026.

On bright points the choice of tracker matters. Cross-correlation returns 0.70 of the motion in the accumulated pipeline, and 0.81 and 0.98 in the two fixed-pair schemes; phase correlation returns 0.03, 0.07 and 0.14. The Giza crops lie in between, as ground with some persistent scatterers should. Cross-correlation returns 0.05 (03-08) and 0.13 (02-07) of the motion in the accumulated pipeline, and 0.33 and 0.54 in the fixed pair at separation 0.20. Phase correlation returns a median of at most 0.022 on either crop.

A tracker may shrink a motion and still place it at the right depth, so the plan scored the two separately. The accumulated pipeline of version 6.3 (phase correlation, 11 looks) placed a four-cycle motion at its proper depth on 02-07 at an amplitude of four pixels only, and on 03-08 at none up to eight. At 32 looks it did so on neither scene at any frequency that could be scored. By the rule fixed in advance, the null results of that pipeline must be read as "the procedure did not reliably recover ground motion that was put in", and not as "nothing moved". With cross-correlation the same depth is recovered from one pixel on 02-07 and from two on 03-08, which is still 5–10 mm/s of coherent ground velocity.

One further limit is independent of the tracker. A look averages the motion over its own duration. Half-band looks, the width described in the publications, with a Hann taper pass 0.91 of the amplitude of a motion with one cycle per collect, 0.39 at three cycles, 0.17 at four, nothing at six, and less than 0.5% beyond. The difference of two looks can double what remains, to 0.81% beyond six cycles for the two separations used. In the fixed-pair scheme the bank sweeps less than half of the record, so that six cycles correspond to only 2.8 resolution cells. **With the taper used here, and as far as a look reports the mean position of a scatterer during the look, a fixed pair of half-band looks therefore reduces any signal at more than about three resolution cells to below 1% of its amplitude.** This is an attenuation and not an absolute limit: a strong enough motion on a clean enough target would survive it, and a different taper would change the figure. At the 3.71 m resolution stated in the preprint, three cells are 11 m.

## S2. Test X in detail (§4.4)

Test T displaces the azimuth signal by a computed amount. A moving scatterer does something less direct: it changes the phase of the radar echoes, and the image processor turns that phase into a displacement and a blur. Test X starts from the echoes. For each range line the phase history of a set of scatterers, all moving by u(t) along the line of sight, is generated as exp{−i(4π/λ)[√(R² + (Vt − x)²) − u(t)]} with the wavelength, ranges, speeds, collect times and pixel spacings of the 02-07 and 03-08 scenes. It is focused with the filter for ground at rest and passed to the unchanged looks and trackers. The simulation is one-dimensional: each range line stands alone, and receiver noise, range migration and the range response are left out. The rules were fixed before the run [30], after an external critique of a draft of them.

The results are in Table 5 of the paper. Patches come in blocks of 64 from one simulated image (eight images; two for one point), so intervals that treat them as independent are approximate. NCC: normalised cross-correlation. Weak clutter: total power in a patch 0.01 of that of its points (mean two per patch). Strong clutter: 0.01 of a point's peak power in every pixel. Texture: log-intensity standard deviation 1, correlation length four pixels.

Global agreement between test T and the physics, which required every condition to pass, was not reached, either as registered or after the correction described here. The agreement for cross-correlation is close, however. As first run, the two agreed within the limits fixed in advance (gain within 0.10, residual below 0.10 of the expected series) in 41 and 46 of 48 conditions in the March geometry (one point; sparse points) but in only 11 and 28 of 48 in the February geometry. The cause lay in the simulated image and not in the motion. Back-projection leaves a quadratic phase across the image, which for a scatterer 200 m from the centre of the February crop displaces the spectrum by 2% of the processed band, so that slow time and spectral position no longer correspond exactly. The real products do not share this property: the metadata of all seven scenes give polar-format processing with an azimuth band whose centre does not vary across the image. With that phase removed, a correction made after the registered run had been read, every condition with cross-correlation on points and on textured ground passes in both geometries. Phase correlation still fails at the wider separation and on isolated points, where it jumps between peaks and its gain has no useful meaning. The numbers in Table 5 are from the corrected run; the registered run gives the same medians to within 0.03 for cross-correlation on points and texture. The largest differences are on homogeneous speckle at separation 0.20 (0.10 as registered, 0.05 corrected) and for phase correlation on one point (0.63 against 0.68, and −1.10 against −1.21).

Three results follow. First, homogeneous speckle returns no systematic motion, in line with Proposition 2, which holds exactly only for an ideal, wide scene: the medians are within 0.02 of zero in the accumulated pipeline and at separation 0.05 with either tracker. At separation 0.20 cross-correlation is too noisy for 512 patches to decide: at one pixel the median gains were 0.17 to 0.41, with most 90% intervals above zero, and the operator of test T gave similar values on the same ground. The check was therefore repeated with 6,400 fresh patches in each geometry, through the full simulator. The gain was −0.05 to 0.12 with motion and −0.03 to 0.12 for the same ground at rest, and the mean difference between the two was within 1.3 standard errors of zero in all six cases. A gain above zero in this scheme is thus a property of the estimator on noise, not a trace of the motion. Second, isolated bright scatterers are not required. Texture alone lets cross-correlation return about a sixth of the motion in the accumulated pipeline and two-fifths at separation 0.20. Third, phase correlation, the tracker of versions up to 6.3, returns less than 0.07 of it on every ground except isolated points. An independent implementation of the simulation, written from the physics without sight of this code and exchanged only after both sets of results had been fixed, gave the same cross-correlation gains to within 0.02 for one point and, once the points were placed alike, for sparse points (two cycles, March geometry, where the two were compared condition by condition); its values for speckle in the first two schemes were within 0.03 of zero.

How small a motion would an ideal instrument show? On sparse points without noise, stacks of 24 patches recovered the depth of a motion of 1 mm/s in at least 38 of 40 trials with cross-correlation, in the accumulated pipeline and at separation 0.05, in both geometries. They also returned the same depth from ground at rest, in 27 to 31 of 40 trials at two cycles and in 4 to 15 at four, so they fail the rule fixed for a recovery. At two cycles no such scheme could have passed: that depth is where noise alone puts the peak, and two false hits in 40 already exceed the limit of the rule. The failure says that the peak position cannot separate this motion from noise, not that the tracker missed it. Only phase correlation at separation 0.05 and two cycles met it, at 1, 3 and 10 mm/s in the February geometry and at 1 and 3 mm/s in the March geometry, and not at higher velocities. At 4 µm/s, the reference level of §4.1, no scheme placed the peak at the proper depth more often than it did for ground at rest. A regression on the known waveform over all 1,280 patches gave gains of 0.62 to 0.79 at two cycles in the March geometry, with intervals above zero, and −0.47 to −0.17 in the February geometry, with intervals that include it. The limit is one of noise, not of principle, but such a regression uses the answer to find the answer. Vibration at 10, 30 and 100 Hz, with peak velocities up to 0.1 m/s, left the shifts at their level for ground at rest. Each look averages over many cycles of it. The rates at which the publications place the seismic signal are far beyond what the look sequence can follow (§3.3).

## S3. Tests V, Z, H and I: the shallow peak (§5)

### S3.1 Tests V and Z: do the errors of real scenes behave as the model says?

Errors of successive look pairs need not be independent. Two alternatives are natural. If each increment is the difference of two independent errors of equal variance, one per look, consecutive pairs share one, the running total telescopes, and the correlation between successive increments is −1/2. If overlap makes successive errors alike, it is positive.

In test V the covariance of the increments was measured on half of 1,024 patches in each scene and used in the formula of §5, with C = LΣLᵀ for a running total L, to predict the average depth profile of the other half. With phase correlation at 11 looks the prediction peaked within 0.09 cell of the observed peak in all seven scenes (observed 1.54–1.78 cells); the plan required 0.25 cell in six. The model of errors shared between consecutive pairs was excluded, since it puts the peak at 4.95 cells for 11 looks and at 14 for 32. That test had two weaknesses. Training and validation patches were neighbours, and the agreement was not compared with the simplest alternative, the constant of §5.

Test Z repairs both. The scene is divided into four quadrants; each is predicted from the other three, leaving out a margin of 256 pixels; and the whole profile is scored as well as its peak. **Independent, equal errors, a model with no quantity taken from the scene, place the peak within 0.11 cell of the observed one in all seven scenes** (mean over four quadrants, phase correlation, 11 looks). The measured covariance does no better. By the rule fixed in advance it had to reduce the error of the whole profile in six of seven scenes and by a tenth in the median; it reduced it in three, and the median error rose from 0.12 to 0.16. With cross-correlation it reduced it in five of seven, from 0.19 to 0.13, and the covariance measured on motion-free surrogates did so in six (0.12), which is the sign of the correlation that overlap puts between successive errors (0.12 to 0.84 with that tracker, against −0.09 to 0.11 with phase correlation). When patches with shifts above eight pixels are left out, a variant listed in the plan, the measured covariance meets the rule with cross-correlation as well (six of seven scenes, 0.19 to 0.11). These comparisons concern the shape of the profile. Its total power is not predicted where some shifts are very large: with phase correlation the predicted power is on average 72 times the observed at Butte and 50 times at Bingham Canyon, and close to it at Giza.

The conclusion is simpler than the one drawn from test V alone. The position of the shallow peak needs no property of the scene, only a running total, a detrend and errors that are roughly equal and independent. This does not identify the source of the errors, and it cannot exclude motion as one contributor, because a peak that appears whatever the input says nothing about the input.

### S3.2 The un-accumulated residual (test H)

The August 2026 pre-registration listed, as a condition that would count against the random-walk account, "a peak that survives removal of the cumulative sum". Without the running total the peak left the surface on 02-08 (3.83 cells) and at Bingham Canyon and Cairo, but stayed within two cells on 02-07 (1.88) and on the primary scene 03-08 (1.95). The condition was met on two of three Giza scenes. A follow-up test (H) that shuffled the order of the looks found the peak near the surface in only 13–16% of shuffles, which made two of three such scenes improbable (about 0.05), and version 6.3 reported an unexplained residual.

The shuffles were the wrong reference. Reordering the increments destroys the correlation that overlap puts between neighbours. Motion-free surrogates of each scene, passed through the identical procedure (an exploratory analysis made for this version), keep it. They place the un-accumulated peak within two cells in 30%, 28% and 34% of 1,000 trials for the three Giza scenes, so that two or more of three scenes do so with probability 0.23. With 32 looks and 1,024 patches the un-accumulated peak lies well below the surface in all three Giza scenes (4.0, 5.3 and 6.2 cells), so the near-surface position belongs to the 11-look bank. The residual therefore needs no source other than overlapping looks. What fails is the statement, in earlier versions, that accumulation is what creates a shallow peak: it makes the peak certain and strong, but overlap alone favours it.

### S3.3 Registration to a common reference (test I)

Registering every look to the central look avoids accumulation. A pre-registered variant of that kind (test I) could not be evaluated, because its control, a planted half-pixel shift, was not recovered in any of 24 patches on any Giza scene with either tracker. §4.2 supplies the reason: looks more than four steps apart share no spectrum, so they cannot be registered on homogeneous speckle; persistent scatterers or strong texture would be needed. That test had no scatterer screen, and its failure is a limit of the design. A reimplementation that uses a common reference [7] supports the findings on the depth scale and on the absence of discrimination between sites, not the mechanism of §5.

## S4. Test S: why the earlier rule was replaced (§6.1)

Up to version 6.3 a run counted as a detection if its contrast exceeded five times the median contrast obtained after displacing each patch's profile at random in depth, and if its peak lay deeper than two cells. The factor of five was arbitrary. For runs with 16 or more looks the ratio was also computed over the shallowest 5.5 cells only, which was not stated. Test S replaces the rule by a comparison with 499 motion-free surrogates of each scene: independent speckle given the scene's own brightness map and spectral envelope, passed through the same pipeline. Three statistics (the published ratio, the same ratio over the full depth axis, and the largest value beyond two cells relative to the median) at five look counts are combined into one p-value per scene by their standardised maximum, and corrected over seven scenes by Holm's method. P-values are computed as in [29].
**No scene at any site shows a significant excess over motion-free speckle** (Table 7, Fig. 3a), with either tracker, and with the look banks cut as in earlier versions or within the occupied band. With phase correlation the surrogates' own peak lies within two cells in at least 99% of draws. Their 95th percentile at 11 looks is 3.4–3.5. A factor of five was therefore stricter than needed at this overlap for phase correlation, and slightly too lenient for cross-correlation, for which up to 6% of motion-free draws exceed it. The highest contrast reported at Giza in earlier versions, 3.67 on 02-07, would have been nominally unusual taken alone (p = 0.04 among surrogates with the same look bank). It is not after allowance for the other statistics examined (0.24), and it falls to the surrogates' median when the empty spectrum is excluded.

Two statements in earlier versions need amendment. One configuration, Butte with untapered looks, had exceeded five (5.07), which was attributed to leakage between looks and called specific to Butte. The same association between leakage and ratio is present at Giza when each scene is examined over four tapers (correlations of 0.22, 0.97 and 0.77, four points each), so it is not specific to Butte. And no decision statistic of this kind means much without the full processing chain. A five-tap filter applied to each patch, found by search, carries every input containing no scene past both parts of the earlier rule, and 98% past a 95th-percentile threshold. A confidence figure attached to a tomogram cannot be evaluated against an undisclosed pipeline, and that applies to this paper's figures as much as to others.

## S5. Test U: Butte, the lit faces and secondary configurations (§6.2)

Butte exceeds its surrogates, and since Butte is undermined this needs a plain statement. The excess is not a separate feature at depth. It is greatest at the two-cell limit of the statistic and lies below the surrogates' 95th percentile from three cells downward. It recurs in most of eight neighbouring crops of the scene (uncorrected p ≤ 0.05 in six; exploratory), and in none of eight around the centre of Giza 03-08. It was not found with the wider separation or, after correction, with phase correlation. The shifts at Butte are nearly twice as large as in its surrogates, so something in that scene does move or change between looks in a way that stationary speckle does not. The town has many strong persistent scatterers and the collect lasts 10.7 s. Because the excess lies at the two-cell boundary and not in a distinct deep peak, and because undermined and unmined ground nearby were not compared by rule, Butte cannot be read as a detection of the mine. Its cause is open.

**The lit faces of the pyramids.** The centre crops are poor places to look for an effect at the pyramids (§2.3). The two tests were repeated without change on nine windows, centred one third of the way up the face that each pyramid turns to the radar (Table S1). In the fixed-pair pipeline no window shows a significant excess: the smallest p-value is 0.028, for Menkaure on 02-07, or 0.50 after correction for eighteen. **In the accumulated pipeline one window does:** Khafre on 02-08, with phase correlation, p = 0.004, or 0.036 after correction for nine. None does with cross-correlation (smallest corrected value 1.00).

This excess was followed up under rules written before the follow-up [31]. It is not a feature at depth. It comes from the banks of 11 and 16 looks, and its peak lies at 1.75 cells, where the pipeline also peaks on motion-free speckle; what is unusual is how strongly that peak is shared by the 24 patches. With 1,999 fresh surrogates the p-value is 0.0075, which would be 0.07 after the same correction. Stationary bright scatterers do not account for it (ranks 0.004 and 0.010 against the two families of test Y, only 1% of the power being in points). It does not extend across the window: the statistic reads one row of patches, and none of the eight rows that tile the window shows it (p = 0.13 to 0.93), including the two that each share half of their pixels with the original row. It is absent at Khafre on the day before (p = 0.67) and a month later (0.52), with cross-correlation (0.48) and in the fixed-pair pipeline. It is reported as unexplained and not reproduced. One such value among 27 window-and-pipeline results may be chance.

Nor were the new windows more sensitive: a motion put into the signal about the lit face of Khafre in the March scene was returned at 0.04 of its size by the accumulated pipeline with cross-correlation (0.05 about the centre of the scene), and its depth was recovered in most trials only from four pixels. About Khufu on 02-07 one pixel was enough. Test Y (S6) was not repeated on these windows, because its own statistics show no excess there; its two families were used in the follow-up instead.

![](../docs/figures/fig_windows.png)

*Figure S1 — where the tests looked.* Radar brightness of the three Giza scenes, near range at the top. Dashed: the scene-centre crop of tests S, U and Y. Solid: the windows of the repeat. The March crop lies on the dark side of Khafre; the 8 February crop lies on no pyramid.

*Table S1 — tests U and S on the radar-facing sides of the pyramids (999 and 499 surrogates).*

| Window | Stacked statistic (U) | Surrogates, 5–95% | p (stacked; patches) | p, Holm-adjusted (U) | p, test S (phase corr.; cross-corr.) |
|---|---|---|---|---|---|
| 03-08 Khufu | 80 | 86–137 | 0.98; 0.99 | 1.00 | 0.15; 0.72 |
| 03-08 Khafre | 100 | 84–139 | 0.67; 0.45 | 1.00 | 0.52; 0.75 |
| 03-08 Menkaure | 77 | 83–143 | 0.98; 0.42 | 1.00 | 0.58; 0.67 |
| 02-07 Khufu | 87 | 81–143 | 0.88; 0.70 | 1.00 | 0.39; 0.97 |
| 02-07 Khafre | 114 | 79–140 | 0.35; 0.21 | 1.00 | 0.67; 0.38 |
| 02-07 Menkaure | 143 | 83–137 | 0.028; 0.35 | 0.50 | 0.10; 0.36 |
| 02-08 Khufu | 94 | 81–134 | 0.78; 0.93 | 1.00 | 0.98; 0.20 |
| 02-08 Khafre | 120 | 83–134 | 0.18; 0.61 | 1.00 | 0.004; 0.48 |
| 02-08 Menkaure | 101 | 83–137 | 0.62; 0.88 | 1.00 | 0.94; 0.46 |

*Holm adjustment over 18 p-values for U. Values for S are uncorrected; adjusted over nine, the value for Khafre on 02-08 is 0.036.*

In five secondary configurations none of the Giza scenes is significant after correction in the stacked statistic. With phase correlation at separation 0.20, however, the patch-averaged statistic is at its floor (p = 0.005, 199 surrogates) in two Giza scenes, at Butte and at Komati, and at most 0.045 in the other three scenes. Real scenes thus differ from speckle surrogates in this configuration as a class, and the likely reason is that the surrogates contain no persistent scatterers.

## S6. Test Y: surrogates with stationary bright scatterers (§6.2)

Test Y adds bright, persistent scatterers to the surrogates of test U. Bright points were extracted from each crop by successive subtraction of the scene's own estimated point response, and put back as ideal stationary points in speckle matched to the remainder (Y1), or with each point's own brightness in eight parts of the aperture but no motion (Y2). A full bootstrap with refitting was out of reach. The results are therefore ranks among 499 draws, conditional on the fitted scatterers, and not calibrated p-values.

*Table S2 — test Y: two-sided rank, twice the smaller tail, of the real scene among speckle, Y1 and Y2 surrogates (199, 499 and 499 draws; smallest possible value 0.004 for 499 draws). The sign tells the side: + above, − below the median.*

| Scene | Points (share of power) | Primary, stacked | Primary, patches | Phase corr. 0.20, patches |
|---|---|---|---|---|
| Giza 03-08 (primary) | 35 (1%) | +0.790, +0.796, +0.880 | −0.690, −0.652, −0.744 | +0.030, +0.092, +0.108 |
| Giza 02-07 | 256 (18%) | −0.160, −0.016, −0.048 | −0.160, −0.076, −0.080 | +0.010, +0.016, +0.004 |
| Giza 02-08 | 353 (27%) | −0.070, −0.124, −0.736 | −0.010, −0.004, −0.004 | +0.030, +0.860, −0.732 |
| Butte | 779 (44%) | +0.010, +0.004, +0.004 | +0.020, +0.076, +0.048 | +0.010, +0.924, +0.440 |
| Komati | 735 (30%) | +0.060, +0.552, +0.380 | +1.000, −0.404, −0.592 | +0.010, +0.024, +0.032 |
| Bingham Canyon | 96 (3%) | +0.680, +0.672, +0.732 | +0.320, +0.276, +0.332 | +0.080, +0.204, +0.256 |
| Cairo | 422 (37%) | −0.020, −0.064, −0.116 | −0.010, −0.016, −0.008 | +0.080, +0.900, +0.652 |

A rank of 0.01 or less was defined in advance as incompatible with a family, and one above 0.05 as compatible. **The excess at Butte in the primary statistic remains** (0.004 against both families). Neither fitted model of stationary scatterers reproduces it. Other kinds of stationary scattering are not excluded. Residual focusing error, real surface motion and changes of shape or phase centre with aspect are possible causes, and I have not separated them. The shifts carry no measured scale, so the excess cannot be assigned to a depth.

The departures at separation 0.20 are largely reproduced once bright scatterers are added: Butte, Cairo, Bingham Canyon and two Giza scenes become compatible, and Komati is borderline. **One exception is at Giza.** Scene 02-07 keeps more structure in this secondary configuration than either family (0.016 and 0.004). The stacked statistic shows no corresponding excess, so there is no positive evidence that the departure lies at a common depth, and it is absent in the other two Giza scenes. It is reported as unexplained.

In the primary configuration no Giza scene shows an excess that meets the criterion of incompatibility. Scene 02-08 lies below them in the patch statistic (0.004), and 02-07 and Cairo lean the same way: their patches show less structure beyond two cells than stationary ground does. This is not an excess, and the fitted families are evidently not a complete description of a real scene.

Two checks on simulated scenes bear on how far these ranks can be trusted. In 60 pseudo-scenes drawn from the family fitted to Butte, and fitted again from the beginning, upper ranks of 0.05 or less occurred in 0 to 7% of cases for the four statistics, against a nominal 5%. A check of this size, at one site, does not establish calibration for the other scenes or for ranks near 0.004. And when a common motion of one or four pixels was put into such a scene and the scene was refitted, the refit did not remove the response to it, although it may have absorbed part. At three cycles over the collect it raised the primary stacked statistic to the highest rank, as at Butte. At two cycles, where the peak falls short of the two-cell limit, it lowered the statistic to the lowest rank or near it. A slow common component, whether ground motion or an uncorrected error of focus, can therefore produce either sign, in the patch statistic as well as in the stacked one. It lowered the patch statistic at separation 0.20 in all four cases, so it does not explain the excess on 02-07. The models have a further gap: they describe bright structure as isolated points, whereas walls, pyramid faces and mine benches are extended, and their apparent centre can move as the viewing angle changes. The departures at Butte and in scene 02-08 may be of either kind. Neither has a depth. The fourth statistic of the plan, the stacked one at separation 0.20 with phase correlation, is compatible with both families in all seven scenes (ranks 0.11 to 0.98) and is left out of Table S2 for space.

## S7. Test J: half-band looks in the accumulated pipeline

In November 2026 the accumulated pipeline was run with looks half the Doppler band wide, the reading closest to settings the first author has described in recorded interviews (known to me from machine transcripts, not verified), and, where the collect was long enough, with looks of six seconds. The prediction that no run would exceed five failed: six of 18 runs on real scenes did so (Butte 5.59 and 5.09; Giza 02-07 5.85 and 6.23; Giza 03-08 5.41; Vesuvius 5.33). All 20 runs, including two on noise, peaked between 1.62 and 1.86 cells, and the condition that would have contradicted the artifact account, a deep peak stable between look counts, was not met. An exploratory sweep then showed that the ratio rises with overlap on noise alone: at 80% overlap five noise images gave 1.5–3.1, at 95% they gave 4.0–6.8. At 90% overlap four real scenes lay above the range of the five noise images, still with their peak at the surface. The factor of five is not a usable rule at high overlap, which is one reason for test S.

## S8. Tests G and W: the cemeteries (§6.3)

The Western and Eastern Cemeteries contain many excavated mastabas with burial shafts, from about a metre to a few tens of metres deep. One expedition-diary page records shafts of 1.25, 2.80, 7.30 and 7.80 m in the Western Cemetery [14]; G 7000 X in the Eastern Cemetery reaches more than 27 m [15]. Beside them lies bare plateau. Test G compared cemetery tiles with plateau tiles in the same acquisition, matched for brightness; the statistic d is the standardised difference in the centroid of the depth profile. It was reported as "not distinguished" (d = −0.10 and −0.03 in the two primary scenes). The secondary scene, 02-08, crossed the rule (d = +0.30, against −0.28 between two halves of the same desert), a verdict of DIFFERS that version 6.3 marked only as excluded. Its exclusion had been fixed beforehand.

Those results carried no intervals, and their positive control shifted finished patches. Test W repeats the comparison with the same regions and tiles, replaces one random brightness matching by its expectation, resamples blocks of 6 × 6 overlapping tiles for the intervals, and adds a control in which motion (four cycles over the collect) is imposed on the whole cemetery crop before the looks are formed. Table S3 gives the results.

*Table S3 — test W: cemetery minus plateau, standardised.*

| Scene | Tracker | d | 95% interval | d with imposed motion of 1, 2, 4 and 8 px |
|---|---|---|---|---|
| 03-08 (primary; 469 matched tiles) | phase correlation | −0.02 | −0.15 to 0.10 | 0.05, 0.12, 0.07, 0.01 |
| | cross-correlation | +0.08 | −0.09 to 0.23 | 0.36, 0.70, 0.89, 0.37 |
| 02-07 (primary; 91) | phase correlation | −0.03 | −0.25 to 0.30 | 0.07, 0.13, 0.11, 0.09 |
| | cross-correlation | +0.26 | −0.03 to 0.53 | 0.63, 0.92, 1.11, 0.56 |
| 02-08 (secondary; 61) | phase correlation | +0.32 | −0.05 to 0.82 | 0.36, 0.15, −0.02, 0.26 |
| | cross-correlation | −0.26 | −0.79 to 0.15 | 0.02, 0.48, 0.90, 0.20 |

With phase correlation, the tracker of test G, motion of up to eight pixels does not move d by 0.2 in either primary scene. By the rule fixed in advance, **test G as published is insensitive to ground motion of this size and is withdrawn as evidence about the shafts.** With cross-correlation the comparison responds: imposed motion of one pixel raises d by 0.28 and 0.37 in the two primary scenes. The cemeteries themselves show no difference whose 95% interval excludes zero, in any scene or with either tracker. In the March scene, which has the most tiles, the 90% interval with cross-correlation (−0.06 to 0.21) narrowly fails the ±0.2 equivalence margin set in advance, so equivalence is not shown.

Table S3 keeps the look bank of test G, which extends into empty spectrum. Repeating it within the occupied band, a check added after the registered run, again gives no difference that excludes zero (cross-correlation: 0.07 in the March scene, 90% interval −0.06 to 0.18; 0.14 and −0.21 in the February scenes). The response to imposed motion is weaker, however: d changes by 0.20 and 0.28 at two and four pixels on 02-07 and by −0.04 at eight, and by no more than 0.17 at any amplitude on 03-08. The narrower interval on 03-08 is therefore not evidence of equivalence. The supported statement is therefore modest. Fields of known shafts produce no detectable change in the output, in a comparison that responds, at best weakly, to one or two pixels of common surface motion. A pixel is 2.5–10 mm/s of ground velocity (§4.1), so the comparison says nothing about effects at ambient level.

Tiles are 13–50 m across, far larger than a shaft, and brightness was matched but surface roughness and layover were not. An independent reimplementation reports a similar null at the cemeteries on ICEYE data [7].

## S9. Shape, streaks and the planted-shift floor

A shape statistic (median vertical run and number of connected components among the brightest 1% of voxels, scored against a speckle volume passed through the same pipeline) was calibrated on synthetic volumes and fixed before any Giza volume was built. Under a rule of five of eight rendering treatments, the three Giza scenes scored 0, 4 and 0. Three of the eight treatments are monotone rescalings that leave the statistic unchanged, a design flaw found after the run. On the six distinct treatments scene 02-08 scores four of six and would count as "architecture-like" by simple majority. In a pre-registered follow-up its bright blobs were no more elongated than those of noise (median elongation 26 in both; 74–82 for planted shafts). It is reported as an unexplained positive of a flawed statistic. The planted shafts in this test were painted into the finished volume and test only the statistic.

Test F asked whether streaks in the tomograms sit under tiles with poor registration or distinctive backscatter. That hypothesis was rejected: rank correlations with brightness, texture and registration quality were at most 0.16 in magnitude, as in noise.

An earlier experiment shifted whole finished looks of scene 02-07 by a known sub-pixel series. The peak moved to the planted depth from 0.2 pixel upward, which version 6.3 gave as the detection floor. By the paper's own decision rule, which also required a contrast above 8.25 on that scene, detection begins only at 0.5 pixel (contrast at 0.2 pixel: 5.40). Because the shift was applied after the looks had been formed, this describes the tracker and the inversion, not sensitivity to ground motion.

## S10. Tests P and R: invented shafts and repeated passes

Two further tests concern a different analyst's work. In a public video, M. Seyfzadeh describes adjusting depth scale and filtering until a tomogram beside the Osiris Shaft at Giza showed bright patches at its three surveyed levels. His code and data are not public, so test P applied a reconstruction of the described steps to two Umbra scenes, and asked how often invented three-level shafts would match under the same freedom to tune. Invented shafts matched at all three levels in at least one of 315 configurations for 12% (same image), 15% (bare desert) and 24% (pure noise) of targets in the February scene, and for 6%, 6% and 4.5% in the March scene. The real shaft matched in none. The registered p-value of 1.0 follows from that zero count and carries no further information. The useful result is the rate for invented targets: under this much freedom, a three-level match is not evidence by itself. This does not reproduce or refute his image.

Test R asked whether the pattern of patches repeats between passes over the same ground, along 16 lines. The excess correlation of same-line over different-line pairs was +0.10 for the two passes one day apart (one-sided p = 0.014, or 0.042 after correction for three pairs), and −0.02 and −0.13 for the pairs a month apart. By its registered rule the test returned "does not repeat". That verdict is stronger than the evidence. The correlations had been seen in an earlier inconclusive test, the control needed about one pixel of repeating shift to be detected, and one of the two negative values is as extreme as the positive one. The question of repeatability is unresolved.

## S11. Two longer collects of Giza

Supporters of the method may object that the Umbra collects are short (1 to 5 s). A plan was therefore fixed and time-stamped for the Capella collect of 4 October 2024 and the ICEYE collect of 2 June 2025, before any look was formed on either [32]. It covers 12 windows on the lit faces of the three pyramids and 39 control windows on the ground around them.

**By its own rules the run is not confirmatory.** The ICEYE scene is void, and every value from it below is descriptive only. The two halves of the ICEYE band disagree by a median of 5.6 pixels, against a limit of 0.5, which voids that scene. False alarms on speckle reached 11% against a limit of 10%, a limit badly chosen for two statistics at 5% each. And the motion control scored full marks even without motion, so it could not fail and cannot support a null.

For the record, no window shows an excess in the fixed-pair scheme (smallest p 0.10 before correction, all 1.0 after it). The excess of the accumulated pipeline at Khafre (§6.2) does not recur in eight values from 0.13 to 0.98. No pyramid window stands above all controls. More time did not bring more departures: at a quarter, half and the whole of the Capella collect, 4, 2 and 1 of the 39 controls passed 0.05. A second, independent implementation, run on other windows of the same two scenes with predictions written beforehand and compared only after both were complete, also found no excess (four primary tests, all at least 0.77 after correction). It found almost none of a motion that was put into the real window, 0.07% on Capella and 0.3% on ICEYE [35]. Both analyses found the fixed-pair statistics at Khafre on Capella unusually low, which neither had asked about.

## S12. Do bright spots on a pyramid move in step?

§4.5 suggests a better question. Bright spots can be followed, but they wobble between looks even when nothing moves, because each is usually several stones whose echoes interfere differently as the satellite passes (glint). In simulation six still points close together wobble by 1.4 pixels in the median and up to 4.7. Glint differs from spot to spot, whereas motion of a building is shared. The plan [33] followed the 120 brightest spots of an area around each pyramid, kept those with a stable image, removed a straight drift, and asked whether the paths of distant spots agree. All settings were chosen on the October scene. An outside check of the first draft found that paths cut off at the edge of the search range can imitate a shared motion; this was corrected before locking. The Capella collect of 16 September 2024 was then opened and tested once.

The rule returned "not in step" for the Khufu area (21 spots, r = 0.002, p = 0.42), and every check passed: a shared motion of one pixel (0.42 mm/s), put in before the looks were formed, was found in 20 of 20 cases at both 2.5 and 3.2 cycles. **The result nevertheless says nothing about the pyramid.** When the spots were marked on the image afterwards, none of the 21 lay on it. Seventeen belong to one bright triangular structure beside the road to the west. The plan had asked for the brightest spots of the area and not for spots on the pyramid, an error of mine that the outside check did not catch either. In the October scene 36 of 48 spots also lie beside the pyramid.

A look at the pyramids alone, made afterwards and exploratory, explains why. Of the 300 brightest places on each, the number stable enough to follow was 20 (Khufu), 1 (Khafre) and 4 (Menkaure) in October, and 0, 0 and 4 in September. In these two scenes the visible stone offers almost nothing that keeps its appearance during the pass. That does not show that the pyramids are still. It shows that this kind of tracking can hardly tell.

## S13. Pictures from noise: details of §§7.4 and 7.6

**Tracker of tests N4 to N6.** These tests track with an unnormalised local covariance, not with the normalised correlation of their plan (Table S7). All comparisons within them used the same tracker.

**Levelling.** The upright bars in a block of noise become tall when every depth is levelled to the same mean before display. Without that step the tallest body fell from 0.60 to 0.11 of the height of the block.

**Search in noise (tests N4, N6).** The best correlations with the four "second Sphinx" maps and the section beside the Great Sphinx were 0.52 to 0.70 for speckle (120,000 cuts), 0.53 to 0.70 for bare desert (60,000) and 0.52 to 0.71 for open water of the Nile (test N6, with equal budgets). To the eye the published maps have rounder contours than the noise maps, so the processing used here is not theirs in every respect [37]. In §7.3 it matters that the reconstructed processing gives the same general kind of heat map over open water as over noise and desert.

**The outline of the tracking window.** This was found through the failures of detector B in §4.5, whose answers lay beside the moving object at a distance set by its tracking window. Figure 5 repeats it with separate code and a normalised correlation. A point at rest leaves a rectangle of 0.53 to 0.75 of the median of the map. Its rim stands out in 47 of 80 images, against 25 of 80 with no point. Version 6.7 gave 75 of 80; most of that came from the missing normalisation of the tracker used there. For a solid bright patch at rest the distance between the borders grew from 23 to 38.5 pixels as the window grew from 12 to 36, with the normalised correlation; a separately written tracker of another type gave a similar growth.

**A rejected explanation of the shafts.** The first idea was that upright shafts are single bad readings of the tracker. It was tested and is wrong; the cause is the gap between the last and the first reading (§7.6).

**Shape of the looks.** Table S4 extends the comparison of §7.6 to ten shapes of look (normalised correlation, half-band looks, separation 0.05, window 64; exploratory). Three noise images and the twelve scenes of the shaft test were used. The scenes that keep shafts with rectangular looks are Montserrat, Kunming, Buenos Aires, Wallis, Oslo and Managua.

*Table S4 — correlation of the layer at 16 cycles with the end gap, and area of shafts, by shape of look.*

| Shape | Edge value | Noise: correlation; shaft area | Twelve scenes: correlation | Twelve scenes: shaft area |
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
| rectangular | 1 | 0.02 to 0.15; 0.00 to 0.00% | −0.01 to 0.48 | 0.00 to 1.69% |

## S14. A pyramid with nothing inside

**First version.** A motion-free radar image was made of the outside of a stepped pyramid: base 230 m, height 139 m, 210 courses, 40 degrees incidence, layover and shadow, rough ground and faces, and stones of random strength along each course. Nothing is inside it and nothing moves. A shaft is an area of at least 100 connected pixels, each among the brightest 2% in at least 8 of 15 layers. Hann looks, half band, separation 0.05, window 64; eight images each; medians.

*Table S5 — shafts on a simulated pyramid.*

| Image | Shafts | Shaft area | Shaft area on the most peaked tenth of the surface | Shafts through all 15 layers |
|---|---|---|---|---|
| Plain noise | 13.5 | 1.9% | 11% | 1 |
| Pyramid, no single stones | 18 | 1.9% | 70% | 9 |
| Pyramid, mild stones | 14.5 | 1.9% | 44% | 2.5 |
| Pyramid, strong stones | 18 | 2.0% | 32% | 9 |
| Same brightness as the mild one, fresh speckle | 16 | 1.9% | 39% | 1.5 |

Shafts appear on the empty pyramid, and about as often in plain noise. What the surface decides is where they stand, and it makes more of them run through every layer.

**Second version.** The second analyst wrote separate code and fixed the rules before the run. It simulates a smaller pyramid of 15 courses at 60 degrees incidence, uses rectangular looks, and puts a Hann taper on the series before the transform. An outline here is a dark core closed off by a brighter rim through at least six consecutive layers, which are not independent of one another. It was looked for at five chosen places in each image, the apex and the four brightest separate points, and an image counts if at least one passed. At the main window (24 × 32 pixels) this was so in 35 of 48 pyramids, in 35 of 48 with the stones shuffled, in 39 of 48 with the pixels shuffled, and in 12 of 48 images of noise. The pyramid exceeds noise by 48 percentage points (95% interval 29 to 67). It does not differ clearly from the shuffled stones (0; −19 to 19) or the shuffled pixels (−8; −25 to 8). Of the 52 outlines in the pyramids 50 lay at bright points and only 2 at the apex.

The outlines follow the window. In an exploratory repeat with a larger crop, since the first was too small for wide outlines, they grew by 17.25 pixels when the window grew by 24 pixels in height, and by 25.00 pixels when it grew by 32 in width; for shuffled pixels by 20.50 and 25.50. Only places with an outline at both windows could be measured, for the pyramids 51 in each comparison, from 32 and 35 of the 48; the figures are not averages over all 48. By the measure fixed beforehand, the distance between the peaks on either side of a bright point, the growth was smaller, 5.75 and 9.75 pixels. No enclosed three-dimensional chamber, no spiral and no progressive diagonal structure met the rules set for them.

**The surface test on simulated scenes.** The second analyst also tried to overturn the result of §7.5 with twelve simulated scenes. The overlap of hot spots and peaked surface was significant in 2 of 12 by the ordinary comparison, and in none of 12 when the surface was kept and its speckle drawn afresh; in noise 1 of 20 passed by either comparison. The median overlap was 13.7%, against 76% in the real scenes. The fresh draws from the same surface gave 20% (median), more than the images tested. The largest overlap among the twelve was 38%; the one noise image that passed, by both comparisons, reached 43%. The simulation neither explains nor overturns the result on real scenes.

The brightness of the surface is enough to give such outlines even when the shape of the pyramid is destroyed. An influence of the shape on single features is not excluded. The two versions differ on noise because they define shafts differently and the second uses rectangular looks and a taper on the series, which reduce the leakage of §7.6 (Table S4). Both images contain layover and shadow, but no multiple reflection and no real masonry. The second includes weak receiver noise, the first none. Both are exploratory. Neither reproduces the published pictures. Code and values: src/pyramid_surface.py, src/tests_shafts.py, runs/pyramid/; docs/EXPLORATORY_PYRAMID_SURFACE_2026-12-23.md. Second version and simulated surface test: second_analysis/pyramid_and_surface/. Run again here from the seeds: same results.

## S15. Where each result comes from

*Table S6 — scripts, result files and plans.* Paths are in the project repository. Tests S to Z share src/lookpair.py.

| Result | Script | Result file | Plan |
|---|---|---|---|
| Single-pass geometry (§3.2) | src/kz_ladder_umbra.py | runs/kz_ladder_umbra.json | descriptive |
| Capon and MUSIC (§3.1) | src/robustness_inverters.py | docs/RESULTS_INVERTERS_2026-09-02.md | none |
| Speckle proposition: covariance check, invariance checks (§§4.2, 4.4) | src/explore_x_checks.py | runs/explore_x_checks.json; runs/explore_speckle_invariance.json; runs/explore_speckle_phase_history.json | exploratory |
| Lit faces (§6.2, Table S1) | src/tests_lit_windows.py | runs/test_U999_giza_….json; runs/test_S_giza_….json; runs/test_T_giza_0308_khafre.json; runs/test_T_giza_0207_khufu.json | rules fixed before the run [31] |
| Follow-up of the excess at Khafre, 02-08 (§6.2) | src/followup_lit_khafre.py | runs/followup_lit_khafre_\*.json | addendum to [31], after the run |
| Look similarity (§4.2) | src/known_voids_umbra.py | runs/known_voids_umbra.json | descriptive |
| Tracker check (§4.3) | src/check_tracker_bias.py | docs/RESULTS_TRACKER_BIAS_2026-11-10.md | none |
| Test T (§4.3) | src/tests_s_to_w.py | runs/test_T_\*.json | [22] |
| Peak position (§5) | src/derive_depth_constant.py | docs/RESULTS_DEPTH_CONSTANT_2026-09-02.md | none |
| Test V (S3.1) | src/tests_s_to_w.py | runs/test_V_\*.json | [22] |
| Test X (§4.4) | src/test_x_phase_history.py | runs/test_X_\*.json | [30] |
| Test Z (S3.1) | src/tests_y_z.py | runs/test_Z_\*.json | [30] |
| Test I, common reference (S3.3) | src/common_reference.py | runs/common_reference.json | docs/PREREGISTRATION_COMMON_REFERENCE_2026-10-07.md |
| Test H, increments (S3.2) | src/increments_order_null.py | runs/increments_order_null.json; runs/followup_increments_giza_\*.json | docs/PREREGISTRATION_INCREMENTS_2026-09-27.md |
| Site ratios as published (§6.1) | src/followup_experiments.py | runs/followup_nsub_\*.json | docs/PREREGISTRATION_GIZA_2026-08-13.md (Giza) |
| Un-accumulated surrogates (S3.2) | src/explore_unaccumulated_surrogates.py | runs/explore_unaccumulated_surrogates.json | exploratory |
| Test S (§6.1) | src/tests_s_to_w.py | runs/test_S_\*.json | [22] |
| Taper and leakage (§6.1) | src/followup_experiments.py | runs/followup_leakage_giza_\*.json | none |
| Test U (§6.2) | src/tests_s_to_w.py | runs/test_U_\*.json; runs/test_U999_\*.json | [22] |
| Test Y (S6) | src/tests_y_z.py | runs/test_Y_\*.json; runs/test_Ycal_butte.json | [30] |
| Butte excess (§6.2) | src/explore_fixed_pair_butte.py | runs/explore_fixed_pair_\*.json | exploratory |
| Test J and overlap sweep (S7) | src/test_j_disclosed_config.py; src/overlap_sweep_posthoc.py | runs/test_j_\*.json; runs/overlap_sweep_posthoc_2026-11-09.json | docs/PREREGISTRATION_DISCLOSED_CONFIG_2026-11-09.md; sweep exploratory |
| Test G (S8) | src/known_voids_umbra.py | runs/known_voids_umbra.json | docs/PREREGISTRATION_KNOWN_VOIDS_2026-09-27.md |
| Test W (S8) | src/tests_s_to_w.py | runs/test_W_\*.json; runs/test_Wocc_\*.json | [22] |
| Shape (S9) | src/shape_metric_giza.py | runs/shape_metric_giza.json | docs/PREREGISTRATION_MINES_AND_GRANSASSO.md §C |
| Test F, streaks (S9) | src/streak_surface.py | runs/streak_surface.json | docs/PREREGISTRATION_STREAKS_2026-09-27.md |
| Planted-shift floor (S9) | src/experiment_e12_planted.py | runs/e12_planted_giza_2023-02-07_UMBRA-05_tone.json | docs/PREREGISTRATION_GIZA_2026-08-13.md |
| Test P (S10) | src/test_p_fake_targets.py | runs/test_p_02-07.json; runs/test_p_03-08.json | docs/PREREGISTRATION_FAKE_TARGETS_2026-11-12.md |
| Test R (S10) | src/test_r_repeat_pass.py | runs/test_r_giza.json | docs/PREREGISTRATION_REPEAT_PASS_R_2026-11-12.md |
| Filter attack (§6.1) | src/guard_attack.py; src/guard_confirm.py | runs/guard_attack_confirm.json | none |
| Shared motion (§4.5) | src/shared_motion_test.py; src/shared_motion_detector.py | docs/RESULTS_SHARED_MOTION_2026-12-22.md | [34] |
| New collects (S11) | src/tests_new_scenes.py | runs/new/\*.json | [32] |
| Bright spots in step (S12) | src/tests_september.py; src/fetch_september.py | runs/september/\*.json | [33] |
| Recreation, tests N4, N5, N6 (§§7.4, 7.7) | src/test_n4_slices.py; src/test_n5_known.py | docs/RESULTS_RECREATION_\*.md | [36] |
| Simulated pyramid, first version (S14) | src/pyramid_surface.py; src/tests_shafts.py | runs/pyramid/\*.json | exploratory |
| Simulated pyramid, second version; surface test on simulated scenes (S14) | second_analysis/pyramid_and_surface/ | in the same folder | SURFACE.md, CONTROL.md and CROP.md there |
| Test X, independent version (S2) | second_analysis/simulation_test_x/ | in the same folder | none |
| Longer collects, second analysis (S11) | second_analysis/longer_collects/ | in the same folder | Giza_predictions_AA_AF.md there |
| Tracking window (§7.4) | src/test_window_edges.py; src/check_solid_square.py | runs/window_edges.json; runs/window_edges_ncc.json; runs/check_solid_square.json | exploratory |
| Hot spots and surface (§7.5) | src/tests_surface.py; src/fetch_surface.py | runs/surface_locked/\*.json | [38] |
| Origin of shafts (§7.6) | src/tests_leak.py; src/explore_leak.py; src/explore_leak_robust.py; src/explore_leak_taper.py; src/explore_leak_windows.py; src/explore_glitch.py | runs/leak_locked/\*.json; runs/leak_windows.json | [39] |
| 2022 figures (§7.1) | src/figure_information.py | runs/figure_information\*.json | docs/PREREGISTRATION_FIGURES_2026-09-27.md |
| 2026 slides (§7.2) | src/press_image_audit.py | runs/press_image_audit.json | docs/PREREGISTRATION_PRESS_IMAGES_2026-09-27.md |

## S16. Deviations from the plans, and the August predictions

*Table S7 — deviations.*

| Item | Planned | What happened |
|------|-----|-----------|
| Giza primary scene | 03-08 | 02-07 was analysed first, because the smaller file arrived first |
| Geometry sweep (E5) on Giza | peak stable to ±0.05 cells over 13 configurations | not run, not reported. An August score that substituted another quantity is withdrawn |
| Falsification condition (ii), "a peak that survives removal of the cumulative sum" | listed | met on two of three Giza scenes; the August statement that no condition was met is withdrawn (S3.2) |
| Planted-shift floor | on 03-08 | run on 02-07 only |
| Mines and Gran Sasso | registered | not run; no suitable free scenes |
| Shape statistic | 8 treatments, rule 5 of 8 | three treatments are identical by construction (S9) |
| Test G | two desert controls, three scenes | one desert box contained a building and was dropped; 02-08 was made secondary for a geolocation error. Both were decided from amplitude images before any tomogram was made |
| Test J | no run above 5 | six of 18 runs on real scenes exceeded 5 (S7) |
| Test P | hit threshold at the 90th percentile | changed to the 75th after the synthetic self-test failed, before any real data were read |
| Test R | blinded comparison | the pass-to-pass correlations were already known from an inconclusive earlier test (Q) |
| Prior exposure | none | whole-scene Giza depth slices were viewed in August, before test G and the shape statistic were registered |
| Tests S–W | as in [22] | test U was registered with 199 surrogates, with which no result could have reached significance after correction, and scanned one half of the spectrum of a complex series; both were corrected after the registered run had been read, and both sets of results are filed. Test V also computes the un-accumulated peak without the leading zero of the series. Test W was repeated within the occupied band. The surrogate check of S3.2 is exploratory |
| Tests X–Z | as in [30] | test X was repeated with the image's quadratic phase removed, after its registered run had failed the agreement rule in the February geometry; both runs are filed, and Table 5 is from the second. The checks of the speckle proposition were added after the run |
| New collects | confirmatory | three checks failed; reported as not confirmatory (S11) |
| Bright spots, September 2024 | spots on the Khufu face | the plan did not require spots to lie on the pyramid, and none did (S12) |
| Origin of shafts | the plan says that at least nine scenes are needed for a confirmation | two thirds of twelve is eight, which the code uses; nine is the smallest number of usable scenes for any conclusion. Twelve of twelve passes either way |
| Recreation, tests N4, N5 and N6 | normalised correlation at every pixel | the code computed an unnormalised local covariance; all comparisons within these tests used the same tracker, and the window check was repeated with a normalised one (§7.4) |
| Recreation, tests N and N3 | full searches | stopped early because their maps were too smooth; replaced by N4 before its search; not reported as complete |

Eight predictions for Giza were committed in August 2026. On the primary scene (03-08) five were met: every run surface-pinned; no ratio above 5; raw contrast between 3 and 5 at 11 looks; raw contrast of order 100 at 128 looks (62, a lenient reading); and agreement of peak position between scenes to about 0.1 cell. Two were partly missed. The peak lay between 1.6 and 1.8 cells at only four of eight look counts, and the un-accumulated peak did not leave the surface. One, the geometry sweep, was not run. On 02-07, four were met, one was missed (raw contrast 6.06) and two were partly missed.

## S17. Corrections to earlier versions

- **Accumulation.** Up to version 6.3 the running total of shifts was called my reading "where the patent is silent". The patent and the paper describe a fixed-separation pair and mention no running total, no detrending and no analytic-signal step. My pipeline also discarded the range shifts (§2.1).
- **Positions of the crops.** Earlier versions said that the scene-centre crops lie on the pyramids. This was not checked against the images and is only partly true. The March crop lies almost wholly on the side of Khafre turned away from the radar, 3 to 4 dB darker than the ground around it (§2.3).
- **Bingham Canyon** was called free of subsurface voids. The mine has drainage tunnels and underground workings.
- **Empty spectrum.** At 64 or more looks some looks of the earlier banks were wholly empty (§2.3).
- **Depth scale.** Version 6.3 stated the proportionality of depth to the assumed wavelength the wrong way round in one sentence (§3.1).
- **Baseline.** Version 6.3 assumed that the cross-track displacement grows linearly, and gave spans for the full aperture beside values at the look centres (§3.2).
- **Sign.** The exponent in the formula of §5 was printed with the wrong sign up to version 6.3. The code, and every value derived from it, used the correct one.
- **Nulls.** Results that rested on an instrument that could not respond are withdrawn or reworded: the accumulated pipeline with phase correlation (§4.3) and test G (S8). This does not help the claims examined, since the limits of §4 apply to the fixed-pair scheme as tested here as well, and the missing depth scale of §3 applies whatever the tracker.
- **Ratios** for the non-Giza sites at 16 or more looks in versions up to 6.3 rest on a July 2026 results document and are superseded by test S.
- **Line-up.** A line-up of published maps among noise maps, with one judge, was removed from the paper; it stays in the repository [37].

Version 7.0 shortened version 6.9 and moved material into this supplement. Version 7.1 follows two outside reviews. It adds an exploratory comparison of ten shapes of look (S13), the simulated pyramid (S14) and Table 9; discloses the search area of detector B (§4.5); words the leakage, the size of chambers and the comparison of published figures more narrowly; and drops a sentence that compared the void ICEYE scene with the Capella scene (S11). Version 7.2 follows a second round of review. It has a new Figure 1; gives the repeat of the Khafre test in the abstract; states that only one of the two statistics at Butte survives correction; adds sample sizes and intervals to S14 and corrects its statement on receiver noise; and words the leakage more cautiously. Version 7.3 adds the second analyst's code and results to the repository and describes the second simulated pyramid more exactly (S14). Version 7.4 follows a last round of review: it words the effect of the shape of the looks, the place of the shallow peak and the power of tuning more exactly, corrects the largest overlap in S14, and completes the statement on the use of artificial intelligence. Changes between all versions are in docs/PAPER_CHANGELOG.md.
