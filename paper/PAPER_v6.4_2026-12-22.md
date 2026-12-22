# No Reproducible Evidence for Deep Subsurface Structures Beneath the Giza Plateau: A Pre-Registered Reproduction of Single-Pass SAR Doppler Micro-Motion Tomography, and an Audit of Its Published Imagery

**Hassan Foreman** — independent researcher\
Preprint v6.4, 22 December 2026. Supersedes v6.3 (9 November 2026) and earlier versions. Under review at PCI Archaeology (#1130), which received an earlier version; not yet peer reviewed.\
Code, data identifiers, pre-registrations and result files: <https://github.com/Hassanforeman/subsurface-sar-tomo> (Zenodo DOI 10.5281/zenodo.21065675).

---

## Abstract

Between 2022 and 2026, F. Biondi and C. Malanga reported that Doppler sub-aperture "micro-motion tomography" of single spaceborne radar images reveals structures hundreds of metres beneath the Giza plateau. The 2022 article was retracted in August 2026. This paper examines the method in three steps of decreasing generality.

First, the published mathematics does not yield a depth. The steering matrix is a discrete Fourier transform, and the depth of every feature is proportional to an assumed sound wavelength that a single pass does not measure. Changing the assumption rescales the axis and alters no pixel. The published sources disagree among themselves by a factor of four on the resulting resolution.

Second, looks cut from one image are poor carriers of ground motion. Overlapping looks of ordinary, speckled ground correlate only through the data they share, and motion of up to eight pixels, imposed before the looks were formed, was not recovered on speckle by either of two trackers. Only persistent bright scatterers transmit it. One pixel corresponds to 2.5–10 mm/s of ground velocity, against a few micrometres per second for ambient noise. Looks as wide as those described in the publications also average away any motion corresponding to more than about three resolution cells of depth.

Third, on free data the reconstructions detect nothing at Giza. Two pipelines were tested on three Giza acquisitions and four comparison sites: the accumulated reconstruction of earlier versions, and the fixed master–slave pair that the paper and patent describe, which earlier versions had not tested. Each was compared with motion-free speckle carrying the scene's own brightness and bandwidth. In neither pipeline does any Giza acquisition differ from it. One comparison site, Butte, does in the fixed-pair pipeline; the excess is shallow and its cause is not identified. The shallow peak that the accumulated pipeline returns everywhere is predicted from its registration errors alone. An earlier null result on known burial shafts is withdrawn as uninformative, because the tracker it used did not respond to ground motion of up to eight pixels.

Independently of any reconstruction, the recognisable geometry in the published figures examined is not present in the tomograms shown beside it; the authors' figures and slides show or name other sources, including CAD models, photographs and generative tools. The results do not show that nothing lies beneath Giza. They show that this method, as published and as reconstructed here, provides no evidence that anything does.

**Keywords:** synthetic aperture radar; Doppler tomography; micro-motion; sub-aperture; reproducibility; null result; Giza; image provenance.

---


## 1. The claims under examination

Between 2022 and 2026 F. Biondi and C. Malanga reported that a single spaceborne synthetic aperture radar (SAR) acquisition, split into Doppler sub-apertures and analysed for "micro-motion", reveals structures deep inside and beneath the monuments of the Giza plateau. The claims are stated here as fairly as I can from the 2022 paper [1], the patent application WO2024008365A1 [3], which is the fullest public method disclosure, and the presentations of 2025–2026 [4, 5].

The argument has five parts. (C1) Microwaves do not penetrate rock, but ambient seismic energy makes the ground vibrate, and the subsurface becomes observable through the motion of the surface. (C2) Splitting the azimuth (Doppler) spectrum of one SAR image into sub-apertures, and tracking sub-pixel shifts between them, recovers that vibration field. (C3) A steering matrix A(K_z, z) focuses the shifts in depth, giving tomograms with depth resolution δz = λR/2A, where λ = v/f is a seismic wavelength. (C4) At Giza the method shows paired shafts to about 648 m, spiral structures, large chambers and, in 2026, a buried second Sphinx; elsewhere it is said to image the Gran Sasso laboratory at about 1.4 km. (C5) More than 200 acquisitions from four operators return the same structures, which is offered as independent confirmation. The 2022 article was retracted on 10 August 2026. The notice cites serious methodological flaws and statistical errors without itemising them, and the authors disagreed with the retraction [1, 11].

Two standards apply throughout. A result counts as a detection only if it exceeds what the same pipeline returns from an input with no motion and no depth information, survives controls fixed in advance, and corresponds to independent ground truth. And a null counts against a claim only as far as the instrument that produced it could have seen the effect. Earlier versions of this paper applied the first standard more strictly than the second. This version measures the second (§4) and rewords every null accordingly.

The paper asks three separate questions, and the answers have different strengths. Does the disclosed mathematics yield a depth (§3)? That can be answered without any choice of tracker or any data. Can looks cut from one image carry the ground motion that C2 requires (§4), and does anything in real scenes exceed what motion-free noise returns (§§5–6)? Those answers hold for the reconstructions tested. Where does the recognisable geometry of the published images come from (§7)? That rests on the images and the authors' own materials, and does not depend on any reconstruction.

## 2. Disclosed method, reconstructions and data

### 2.1 What is disclosed, and how it was read
The 2022 paper (its §3.1 and equations 4–5 and 20–24) and the patent (Fig. 0.5, blocks 1–11) describe the following chain. The two-dimensional spectrum of the complex image is divided into a *master* and a *slave* band a fixed distance apart, the master covering about half of the Doppler band. The pair is moved rigidly across the spectrum in N_D steps. At each step the slave is co-registered to the master, the range and azimuth shifts form one complex number, and the N_D numbers form the vector Y. A steering matrix, described in the patent as the best approximation of a digital Fourier transform, focuses Y in depth. The number of steps, the band separation, the taper, the tracker and the sound wavelength used at Giza are not disclosed.

My original reconstruction, used in every version of this paper up to v6.3, departs from that description. It forms a bank of overlapping looks, registers each look to the previous one, and *accumulates* the shifts into a trajectory, which is then detrended, made analytic and transformed. Earlier versions described accumulation as my reading "where the patent is silent". That was wrong. The patent and the paper describe a fixed-separation pair, and mention no running total, no detrending and no analytic-signal step. My pipeline also discarded the range shifts. This version therefore tests two pipelines and names them separately. The *accumulated pipeline* is the earlier reconstruction. The *fixed-pair pipeline* (§6.2) is the closest reading I can make of the published description. Table 1 sets the three side by side.

*Table 1 — the published chain and the two reconstructions.*

| Step | Published description [1, 3] | Accumulated pipeline (v1–v6.3) | Fixed-pair pipeline (this version) |
|---|---|---|---|
| Looks | master and slave a fixed distance apart, moved rigidly in N_D steps | N looks at 80% overlap | as published; 32 steps |
| Look width | about half the Doppler band | 1/(1 + 0.2(N − 1)) of the band; 1/3 at N = 11 | 1/2 (also 1/3) |
| Taper | not disclosed | Hann | Hann |
| Tracker | sub-pixel co-registration; estimator not disclosed | whitened phase correlation, 64-pixel patches | normalised cross-correlation; also phase correlation |
| Observation | range and azimuth shift at each step, as a complex number | azimuth shift only, look to look, **accumulated** | as published |
| Before focusing | nothing described | degree-2 detrend; analytic signal | mean removed |
| Focusing | steering matrix (DFT) | DFT, 300 plotted depths | DFT, 300 plotted depths |
| Depth label | v and f, or λ_s, chosen by the analyst | as published | as published |

### 2.2 The published settings conflict with one another
The settings that are published do not agree. Table 2 lists them. The preprint and the journal version of the same paper report the same images with depth resolutions that differ by a factor of four, because the frequency and the aperture length entered in δz = λR/2A differ. The journal text states 12,500 Hz and uses 25,000 Hz. The exponent of equation 22 also contains both a wavenumber and a time, and is not dimensionless as printed. A reader cannot tell from the publications which scale belongs to the published images.

*Table 2 — published values entering the depth scale.*

| Source | Frequency f | λ = v/f | Aperture A | δz |
|---|---|---|---|---|
| arXiv:2208.00811 | 12,500 Hz | 0.48 m | 42 km | 3.71 m |
| *Remote Sensing* 14:5231 | 12,500 Hz stated; 25,000 Hz used | 0.24 m | 42 km stated; 84 km used | 0.92 m |
| WO2024008365A1 | about 22,000 Hz | — | about 75 km | — |

### 2.3 Data
All scenes are free, openly licensed X-band spotlight products (Umbra and Capella Open Data, CC BY 4.0) [12]. Giza is covered by three Umbra acquisitions: 2023-02-07 (UMBRA-05), 2023-02-08 (UMBRA-04) and 2023-03-08 (UMBRA-04), the last being the pre-registered primary. The 512 × 512-pixel centre crops used in the site tests lie on the pyramids themselves, Khufu for the two February scenes and Khafre for the March scene; the cemetery test (§6.4) uses other crops. The comparison sites are Butte, Montana, with densely mapped underground workings [13]; the Bingham Canyon mine, Utah; Komati power station, South Africa; central Cairo (Capella, 35 s collect); and Mount Vesuvius, one of the authors' own published sites [2]. Earlier versions called Bingham Canyon free of subsurface voids. It is not: the mine has drainage tunnels and underground workings. It is used here only as a site for which no buried target has been claimed at the location of the crop, and nothing below depends on its being empty.

Complex SAR products are usually delivered with a zero-padded spectrum. In all seven scenes analysed in this version the azimuth spectrum is occupied over only 78–83% of the grid. The look banks used up to v6.3 were cut across the full grid, so their outermost looks were partly empty, and at 64 or more looks some were wholly empty. This was found while preparing the present version. Sections 5 and 6 use the occupied band, and §6.1 reports both.

### 2.4 Status of each analysis
From August 2026 each Giza test was specified in a document committed to the public repository before it was run. The time-stamps are git commit times, which the author controls; no external registry was used. The tests added in this version (S, T, U, V and W) were specified in the same way [22], but they use scenes already analysed in earlier versions, by an author who knew the earlier results. They are pre-specified follow-ups, not independent confirmation. Appendix B gives the status of every analysis and every deviation from its plan.

*Table 3 — evidential status.*

| Status | Analyses |
|---|---|
| Specified before the data were analysed for that purpose | Giza site tests (§6.1, original rule); cemeteries, test G (§6.4); image audits (§7); invented shafts, test P (§6.6) |
| Pre-specified follow-up on data already analysed | tests H, I, J, S, U, V, W (§§5–6); test T (§4.3); repeat passes, test R (§6.6) |
| Descriptive or exploratory | geometry (§3.2); all non-Giza runs before August 2026; overlap sweep (§6.1) |

## 3. The depth axis is a label

This section does not depend on how the looks are tracked. It concerns only the published steering operator and the geometry of a single pass.

### 3.1 The operator is a Fourier transform of a short record
The patent states that the steering matrix "represents the best approximation of a matrix operator performing the Digital Fourier Transform (DFT) of Y" [3]. A tomogram is therefore the power spectrum of a short series of shifts, and "depth" is the number of cycles per record. The implementation used here agrees with direct evaluation of the transform to one part in 10¹⁵.

Two consequences follow. The first concerns resolution. A series of N = 11 values supports 11 numbers, whatever the number of depths plotted. The 300 depth bins of a typical profile come from a steering matrix whose effective rank (participation ratio of its singular values) is 6.0; a degree-2 detrend leaves eight degrees of freedom. Neighbouring depths in such an image are interpolation, not information. Applying Capon or MUSIC to the same trajectories does not change where the peak falls (1.75 and 1.99 cells, against 1.75 for the plain transform).

The second concerns scale. Write the published wavenumber as K_z = 4πB/(λ_s r sin θ). Every element of the steering matrix depends on depth and on the assumed wavelength only through the ratio z/λ_s, so that A(az, aλ_s) = A(z, λ_s) for any a > 0. Whatever the data, multiplying the assumed wavelength by a multiplies every reported depth by a and leaves every pixel unchanged. No quantity computed from the tomogram can tell one choice from another. **Depth is proportional to a number the analyst supplies**, and the acquisition does not measure that number. (Version 6.3 stated the proportionality the wrong way round in one sentence.)

### 3.2 The baseline in a single pass
In multi-pass SAR tomography the ladder of wavenumbers comes from flight tracks separated across the line of sight [23]. A single pass offers only the platform's own displacement during the collect. Table 4 gives it for the three Giza acquisitions, evaluated at the eleven look centres from the orbit polynomial in each product.

*Table 4 — single-pass geometry of the Giza acquisitions, at the look centres of the 11-look bank.*

| | 02-07 | 02-08 | 03-08 |
|---|---|---|---|
| Processed aperture | 1.27 s | 1.18 s | 5.04 s |
| Incidence angle; slant range | 36.8°; 635.8 km | 29.4°; 591.9 km | 35.3°; 635.0 km |
| Spacing of look centres | 0.085 s | 0.079 s | 0.336 s |
| Displacement perpendicular to line of sight (span) | 6,510 m | 6,059 m | 25,784 m |
| of which true cross-track (span) | 0.47 m | 0.34 m | 7.1 m |
| Coefficient of variation of ΔK_z, line-of-sight reading | 3.8 × 10⁻⁶ | 2.2 × 10⁻⁶ | 2.3 × 10⁻⁵ |
| Depth repeat per metre of λ_s, line-of-sight reading | 292 m | 240 m | 71 m |

If B is read as the displacement perpendicular to the line of sight, which is the reading adopted in an independent reimplementation [7], it is almost entirely along-track motion. The ladder is then uniform to a few parts in 10⁵, as near-linear flight requires, and the operator is a DFT whose depth axis repeats every λ_s r sin θ/(2ΔB). With one value of λ_s, the three acquisitions place the same ground on depth axes that differ by a factor of four. Along-track motion, however, is what forms the azimuth dimension of the image; it is not an elevation baseline.

If B is read as the true cross-track displacement, which is the quantity that gives elevation resolution in SAR tomography, it amounts to less than a metre in the February passes. It also does not form a ladder. Relative to mid-aperture the cross-track displacement is quadratic in time, because the orbit curves. It falls to zero at mid-aperture and rises again, so looks placed symmetrically about the centre share the same baseline to within about a millimetre. (Version 6.3 assumed linear growth and gave spans for the full aperture beside values at the look centres; both are corrected here.) A cross-track span of this order agrees with the baseline of about 0.6 m found by Pomposi [8]. Under this reading the axis has no useful depth resolution.

Neither reading therefore turns the axis into a measurement. Under the first, depth is a Fourier bin with a free scale. Under the second, there is no usable baseline.

### 3.3 The investigation frequency is not in the data
The patent sets depth at an investigation frequency near 22 kHz. This frequency appears in the published chain only through δz = vR/2Af, after the transform. The look sequence itself samples the scene a few times per second: its centres are 0.08–0.34 s apart in the products used here, so ground motion faster than a few hertz cannot be followed from look to look. Figure 1 shows one tomogram labelled with three frequencies.

![](../docs/figures/fig1_fcompare_butte.png)

*Figure 1 — one tomogram, three frequencies.* The same Butte tomogram (Umbra, 2024-03-07; 24 patches; 256 looks) labelled with f = 22,000, 1,000 and 50 Hz, for which δz = 2.1, 46 and 930 m. One feature, about two cells down, reads roughly 5 m, 100 m or 2,000 m. Only the label changes (v = 6,000 m/s). The dashed line marks 160 m, the approximate level of the mine pool. Script: src/tomogram.py.

Passive seismology does obtain depth from ambient vibration, but each established route needs something a single SAR pass lacks. Surface-wave methods [17–19] measure phase velocity against frequency across an array of sensors and invert that curve. The H/V spectral ratio [20] gives a resonance frequency, which becomes a depth only with an independently known shear-wave velocity, and guidelines call for minutes of recording [21]. A spotlight pass provides seconds of data and no measured velocity, so none of these routes supplies the missing scale.

## 4. What looks from one image can carry

C2 requires that shifts between looks report the motion of the ground. This section asks how much ground motion is needed to produce a shift, and whether the shift can be read at all.

### 4.1 From pixels to ground velocity
A scatterer moving towards the radar at velocity v_r is displaced in azimuth by (R/V)v_r, where R is slant range and V platform speed [24]. From the orbit data R/V is 82.7, 77.0 and 82.7 s for the three Giza scenes. A shift of one pixel therefore corresponds to a line-of-sight ground velocity of 10.0, 10.4 and 2.5 mm/s respectively. Peterson's high-noise model, the conventional upper envelope of ambient ground noise [25], integrates to about 4 µm/s r.m.s. (vertical) between 0.05 and 10 Hz. Ambient motion at that level would shift a scatterer by 0.0004 pixel in the February scenes and 0.0016 pixel in the March scene. Giza lies beside a city and may be noisier than the model, and strongly driven structures such as bridges move far more; but even a tracker accurate to a tenth of a pixel would be too coarse by a factor of 60 to 250.

### 4.2 Overlapping looks share data, not observations
Two adjacent looks at 80% overlap contain four-fifths of the same spectrum. On ground without dominant scatterers the image is speckle, and speckle formed from different parts of the spectrum is uncorrelated. The only thing that correlates between two such looks is the part of the spectrum they have in common, and that part is the same data in both. Whatever the ground did while it was collected, it did identically in the two copies, so the correlation peak stays at zero shift. The unshared fifths, which do record different moments, contribute noise. Ouchi and Wang derived this for overlapping sub-apertures over the sea, one of the fastest-moving surfaces imaged by SAR: the correlation of speckle between looks is set by the weighting function of the looks and does not depend on the coherence time of the surface [26]. Increasing the overlap makes the registration look better and the comparison emptier; removing it leaves nothing to register. The exception is a scatterer that stays bright across the whole band, such as a corner or a metal object, whose image in each look records its mean position during that look.

The measured similarity of looks agrees. In the three Giza scenes adjacent looks have magnitude correlations of 0.58–0.71, close to the 0.55–0.61 that the same bank gives for synthetic speckle, and looks that share no spectrum fall to 0.06–0.18.

### 4.3 Test T: motion imposed before the looks are formed
Earlier versions planted their positive controls by shifting finished patches. That tests everything after the tracker and nothing before it. It also favours the tracker used, because a circular shift of a patch is read exactly by phase correlation, whereas a real displacement of the scene is not: at 11 looks a true two-pixel displacement of the image is returned as 0.18 pixel by whitened phase correlation and 1.9 pixels by normalised cross-correlation, and at 32 looks as 0.02 and 1.1–1.4 [27]. Test T instead imposes a common azimuth displacement, A sin(2πcu) over the collect, on the complex signal before any look is formed. It was applied to pure speckle, to point scatterers in weak speckle and to crops of two Giza scenes, with both pipelines and both trackers. The gain is the slope of the measured series on the series that an ideal tracker would report from the same looks.

![](../docs/figures/fig2_transfer.png)

*Figure 2 — test T: share of an imposed motion that each tracker returns.* An azimuth motion was imposed on the complex signal before the looks were formed. Points are medians and bars the full range over motions of 1–4 cycles and amplitudes of 1, 2 and 4 pixels. (a) Accumulated pipeline, 11 looks. (b, c) Fixed pair of half-band looks, separated by 0.05 and 0.20 of the band. An ideal tracker returns 1.

**On speckle no scheme returns the motion** (Fig. 2). With either tracker, in the accumulated pipeline and in the fixed pair at separation 0.05, the gain stays within ±0.02 of zero for every motion of one to eight pixels that the looks could resolve. At the wider separation it scatters about zero. The depth of the imposed motion was never recovered on speckle. This is the behaviour §4.2 predicts, and it was first seen in a synthetic design check in November 2026.

On bright points the choice of tracker matters. Cross-correlation returns 0.70 of the motion in the accumulated pipeline, and 0.81 and 0.98 in the two fixed-pair schemes; phase correlation returns 0.03, 0.07 and 0.14. The Giza crops lie in between, as ground with some persistent scatterers should. Cross-correlation returns 0.05 (03-08) and 0.13 (02-07) of the motion in the accumulated pipeline, and 0.33 and 0.54 in the fixed pair at separation 0.20. Phase correlation returns no more than 0.02 on either crop (medians).

A tracker may shrink a motion and still place it at the right depth, so the plan scored the two separately. The accumulated pipeline of version 6.3 (phase correlation, 11 looks) placed a four-cycle motion at its proper depth on 02-07 at an amplitude of four pixels only, and on 03-08 at none up to eight. At 32 looks it did so on neither scene at any frequency that could be scored. By the rule fixed in advance, the null results of that pipeline must be read as "the output carries no information about ground motion", and not as "nothing moved". With cross-correlation the same depth is recovered from one pixel on 02-07 and from two on 03-08, which is still 5–10 mm/s of coherent ground velocity.

One further limit is independent of the tracker. A look averages the motion over its own duration. Half-band looks, the width described in the publications, pass 0.91 of the amplitude of a motion with one cycle per collect, 0.39 at three cycles, 0.17 at four, and nothing at six. In the fixed-pair scheme the bank sweeps less than half of the record, so that six cycles correspond to only 2.8 resolution cells. **With the taper used here, a fixed pair of half-band looks therefore cannot carry a signal at more than about three resolution cells, whatever the tracker.** At the 3.71 m resolution stated in the preprint that is 11 m. A different taper would change the figure somewhat, not its order.


## 5. Where the shallow peak comes from

Every run of the accumulated pipeline at 11 looks, on every scene and in every version of this paper, has its strongest peak 1.5–1.9 resolution cells below the surface. This section shows that inputs without motion or depth information place it there.

### 5.1 A running total of noise
A running total of independent errors is a random walk, whose power lies at low frequency. Removing a fitted polynomial takes out the lowest part, and what remains peaks just above it. The expected tomogram is a quadratic form without free parameters,

  E[P(z)] = f(z)ᴴ H M C Mᵀ Hᴴ f(z),  f(z)_k = exp(+iK_k z),

where C is the covariance of the trajectory, M removes a polynomial of degree 2 and H forms the analytic signal. (The sign of the exponent was printed wrongly up to version 6.3. The code, and every value derived from it, used the correct one.) For independent, equal errors C_ij = min(i, j) + 1, and the peak lies at 1.705 cells for 11 looks, 1.691 for 16, 1.682 for 32 and 1.680 from 128 looks upward. With a detrend of degree 0 or 4 it lies at 0.87 or 2.47 cells. No satellite data enter this calculation.

### 5.2 Test V: the measured errors predict the peak
Errors of successive look pairs need not be independent. Two alternatives are natural. If each look carries its own registration error, consecutive pairs share one, the running total telescopes, and the correlation between successive increments is −1/2. If overlap makes successive errors alike, it is positive. In test V the covariance of the increments was measured on half of 1,024 patches in each scene and used in the formula of §5.1, with C = LΣLᵀ for a running total L, to predict the average depth profile of the other half.

The prediction from the measured covariance peaks within 0.08 cell of the observed peak in all seven scenes with phase correlation at 11 looks (observed peaks 1.54–1.78 cells); the plan required 0.25 cell in six. It does so within 0.07 cell for cross-correlation and for 32 looks as well. The model of errors shared between consecutive pairs is excluded: it puts the peak at 4.95 cells for 11 looks and at 14 for 32. Between the other two models there is little to choose. Successive errors are weakly and mostly positively correlated (−0.09 to 0.11 with phase correlation at 11 looks; 0.12 to 0.84 with cross-correlation), and a model with that correlation fits slightly better than independent errors in five of seven scenes. "Random walk" is therefore an approximation, and the accurate statement is that the trajectory is a running total of errors that are close to independent. Surrogates without motion give the same behaviour.

### 5.3 The un-accumulated residual, resolved
The August 2026 pre-registration listed, as a condition that would count against the random-walk account, "a peak that survives removal of the cumulative sum". Without the running total the peak left the surface on 02-08 (3.83 cells) and at Bingham Canyon and Cairo, but stayed within two cells on 02-07 (1.88) and on the primary scene 03-08 (1.95). The condition was met on two of three Giza scenes. A follow-up test (H) that shuffled the order of the looks found the peak near the surface in only 13–16% of shuffles, which made two of three such scenes improbable (about 0.05), and version 6.3 reported an unexplained residual.

The shuffles were the wrong reference. Reordering the increments destroys the correlation that overlap puts between neighbours. Motion-free surrogates of each scene, passed through the identical procedure (an exploratory analysis made for this version), keep it. They place the un-accumulated peak within two cells in 30%, 28% and 34% of 1,000 trials for the three Giza scenes, so that two or more of three scenes do so with probability 0.23. With 32 looks and 1,024 patches the un-accumulated peak lies well below the surface in all three Giza scenes (4.0, 5.3 and 6.2 cells), so the near-surface position belongs to the 11-look bank. The residual therefore needs no source other than overlapping looks. What fails is the statement, in earlier versions, that accumulation is what creates a shallow peak: it makes the peak certain and strong, but overlap alone favours it.

### 5.4 Registration to a common reference
Registering every look to the central look avoids accumulation. A pre-registered variant of that kind (test I) could not be evaluated, because its control, a planted half-pixel shift, was not recovered in any of 24 patches on any Giza scene with either tracker. §4.2 supplies the reason: looks more than four steps apart share no spectrum, so only persistent scatterers could link them. That test had no scatterer screen, and its failure is a limit of the design. A reimplementation that uses a common reference [7] supports the findings on the depth scale and on the absence of discrimination between sites, not the mechanism of §5.1.

## 6. Results on real scenes

### 6.1 Test S: a calibrated decision rule
Up to version 6.3 a run counted as a detection if its contrast exceeded five times the median contrast obtained after displacing each patch's profile at random in depth, and if its peak lay deeper than two cells. The factor of five was arbitrary. For runs with 16 or more looks the ratio was also computed over the shallowest 5.5 cells only, which was not stated. Test S replaces the rule by a comparison with 499 motion-free surrogates of each scene: independent speckle given the scene's own brightness map and spectral envelope, passed through the same pipeline. Three statistics (the published ratio, the same ratio over the full depth axis, and the largest value beyond two cells relative to the median) at five look counts are combined into one p-value per scene by their standardised maximum, and corrected over seven scenes by Holm's method. P-values are computed as in [29].

*Table 5 — test S: accumulated pipeline. The ratio is that of the earlier rule (published threshold 5).*

| Scene | Ratio, v6.3 (11 looks) | Ratio, occupied band | Surrogates: median; 95% | p, phase correlation | p, cross-correlation |
|---|---|---|---|---|---|
| Giza 03-08 (primary) | 2.51 | 2.44 | 2.45; 3.47 | 0.85 | 0.50 |
| Giza 02-07 | 3.67 | 2.45 | 2.40; 3.37 | 0.25 | 0.40 |
| Giza 02-08 | 2.28 | 2.64 | 2.38; 3.45 | 0.50 | 0.70 |
| Butte | 1.53 | 1.20 | 2.31; 3.38 | 0.99 | 0.97 |
| Komati | 1.88 | 2.95 | 2.33; 3.41 | 0.55 | 0.54 |
| Bingham Canyon | 2.40 | 1.99 | 2.43; 3.40 | 0.50 | 0.54 |
| Cairo | 1.76 | 2.33 | 2.40; 3.36 | 0.55 | 0.80 |

*p: maximum over 15 statistics, uncorrected for the number of scenes; every Holm-adjusted value is 1.00. Vesuvius (ratio 2.85 in v6.3) was not available for the new test.*

**No scene at any site differs from motion-free speckle** (Table 5, Fig. 3a), with either tracker, and with the look banks cut as in earlier versions or within the occupied band. With phase correlation the surrogates' own peak lies within two cells in at least 99% of draws. Their 95th percentile at 11 looks is 3.4–3.5. A factor of five was therefore stricter than needed at this overlap for phase correlation, and slightly too lenient for cross-correlation, for which up to 6% of motion-free draws exceed it. The highest contrast reported at Giza in earlier versions, 3.67 on 02-07, would have been nominally unusual taken alone (p = 0.04 among surrogates with the same look bank). It is not after allowance for the other statistics examined (0.24), and it falls to the surrogates' median when the empty spectrum is excluded.

![](../docs/figures/fig3_real_vs_surrogate.png)

*Figure 3 — real scenes against motion-free speckle.* Diamonds are real scenes. (a) Test S, contrast ratio at 11 looks within the occupied band; grey bars run from 1 to the 95th percentile of 499 surrogates and the dashed line is the earlier rule. (b) Test U, fixed-pair scheme, strongest value at two cells or deeper relative to the median; grey bars are the 5th to 95th percentiles of 999 surrogates. Ticks mark medians. Script: src/plot_v64_figures.py.

Two statements in earlier versions need amendment. One configuration, Butte with untapered looks, had exceeded five (5.07), which was attributed to leakage between looks and called specific to Butte. The same association between leakage and ratio is present at Giza when each scene is examined over four tapers (correlations of 0.22, 0.97 and 0.77, four points each), so it is not specific to Butte. And no decision statistic of this kind means much without the full processing chain. A five-tap filter applied to each patch, found by search, carries 98% of inputs containing no scene past both parts of the earlier rule. A confidence figure attached to a tomogram cannot be evaluated against an undisclosed pipeline, and that applies to this paper's figures as much as to others.

### 6.2 Test U: the published fixed-pair scheme
Test U implements the published description as closely as I can: a master and a slave band, each half the Doppler band wide, 0.05 of the band apart, are moved together in 32 steps; the range and azimuth shifts of 64 patches at each step form a complex series; nothing is accumulated or detrended; the series is transformed. The statistics are the strongest value at two cells or deeper relative to the median, for the stacked profile and averaged over patches, each compared with 999 surrogates.

*Table 6 — test U: fixed master–slave pair, primary configuration.*

| Scene | Stacked statistic | Surrogates, 5–95% | p (stacked; patches) | p, both statistics, Holm-adjusted | Strongest peak (cells) |
|---|---|---|---|---|---|
| Giza 03-08 (primary) | 111 | 85–135 | 0.38; 0.63 | 1.00 | 0.91 |
| Giza 02-07 | 78 | 78–146 | 0.95; 0.91 | 1.00 | 1.02 |
| Giza 02-08 | 75 | 77–139 | 0.96; 1.00 | 1.00 | 0.96 |
| Butte | **197** | 86–146 | 0.001; 0.008 | **0.014** | 1.07 |
| Komati | 153 | 79–150 | 0.044; 0.47 | 0.53 | 0.86 |
| Bingham Canyon | 117 | 83–139 | 0.30; 0.15 | 1.00 | 0.80 |
| Cairo | 75 | 94–183 | 1.00; 1.00 | 1.00 | 0.86 |

**None of the three Giza scenes differs from motion-free speckle** (Table 6, Fig. 3b). The strongest peak lies near one cell in every scene and in the surrogates (0.8–1.1 cells), because neighbouring steps of a rigidly moved pair share most of their spectrum and the noise in the series is therefore smooth. The objection that the shallow peak exists only because my earlier reconstruction accumulates the shifts is thus met: the published scheme produces its own.

Butte exceeds its surrogates, and since Butte is undermined this needs a plain statement. The excess is not a separate feature at depth. It is greatest at the two-cell limit of the statistic and lies below the surrogates' 95th percentile from three cells downward. It recurs in most of eight neighbouring crops of the scene (uncorrected p ≤ 0.05 in six; exploratory), and in none of eight around the centre of Giza 03-08. It was not found with the wider separation or, after correction, with phase correlation. The shifts at Butte are nearly twice as large as in its surrogates, so something in that scene does move or change between looks in a way that stationary speckle does not. The town has many strong persistent scatterers and the collect lasts 10.7 s. Residual focusing error, real surface motion and scatterers seen only over part of the aperture are all possible causes; I have not separated them. Without a measured scale the excess cannot be assigned to any depth, and by the rule fixed in advance it is not evidence concerning Giza.

In five secondary configurations, none of the Giza scenes is significant after correction in the stacked statistic. With phase correlation at separation 0.20, the patch-averaged statistic is at its floor (p = 0.005, 199 surrogates) in two Giza scenes, at Butte and at Komati, and at most 0.045 in the other three scenes. It is therefore a property of several real scenes rather than of Giza, and the registered surrogate count was too small to assess it further.

### 6.3 Half-band looks (test J)
In November 2026 the accumulated pipeline was run with looks half the Doppler band wide, the reading closest to settings the first author has described in recorded interviews (known to me from machine transcripts, not verified), and, where the collect was long enough, with looks of six seconds. The prediction that no run would exceed five failed: six of 18 runs on real scenes did so (Butte 5.59 and 5.09; Giza 02-07 5.85 and 6.23; Giza 03-08 5.41; Vesuvius 5.33). All 20 runs, including two on noise, peaked between 1.62 and 1.86 cells, and the condition that would have contradicted the artifact account, a deep peak stable between look counts, was not met. An exploratory sweep then showed that the ratio rises with overlap on noise alone: at 80% overlap five noise images gave 1.5–3.1, at 95% they gave 4.0–6.8. At 90% overlap four real scenes lay above the range of the five noise images, still with their peak at the surface. The factor of five is not a usable rule at high overlap, which is one reason for test S.


### 6.4 Known shafts: the cemeteries (tests G and W)
The Western and Eastern Cemeteries contain many excavated mastabas with burial shafts, from about a metre to a few tens of metres deep. One expedition-diary page records shafts of 1.25, 2.80, 7.30 and 7.80 m in the Western Cemetery [14]; G 7000 X in the Eastern Cemetery reaches more than 27 m [15]. Beside them lies bare plateau. Test G compared cemetery tiles with plateau tiles in the same acquisition, matched for brightness; the statistic d is the standardised difference in the centroid of the depth profile. It was reported as "not distinguished" (d = −0.10 and −0.03 in the two primary scenes). The secondary scene, 02-08, crossed the rule (d = +0.30, against −0.28 between two halves of the same desert), a verdict of DIFFERS that version 6.3 marked only as excluded. Its exclusion had been fixed beforehand.

Those results carried no intervals, and their positive control shifted finished patches. Test W repeats the comparison with the same regions and tiles, replaces one random brightness matching by its expectation, resamples blocks of 6 × 6 overlapping tiles for the intervals, and adds a control in which motion (four cycles over the collect) is imposed on the whole cemetery crop before the looks are formed. Table 7 gives the results.

*Table 7 — test W: cemetery minus plateau, standardised.*

| Scene | Tracker | d | 95% interval | d with imposed motion of 1, 2, 4 and 8 px |
|---|---|---|---|---|
| 03-08 (primary; 469 matched tiles) | phase correlation | −0.02 | −0.15 to 0.10 | 0.05, 0.12, 0.07, 0.01 |
| | cross-correlation | +0.08 | −0.09 to 0.23 | 0.36, 0.70, 0.89, 0.37 |
| 02-07 (primary; 91) | phase correlation | −0.03 | −0.25 to 0.30 | 0.07, 0.13, 0.11, 0.09 |
| | cross-correlation | +0.26 | −0.03 to 0.53 | 0.63, 0.92, 1.11, 0.56 |
| 02-08 (secondary; 61) | phase correlation | +0.32 | −0.05 to 0.82 | 0.36, 0.15, −0.02, 0.26 |
| | cross-correlation | −0.26 | −0.79 to 0.15 | 0.02, 0.48, 0.90, 0.20 |

With phase correlation, the tracker of test G, motion of up to eight pixels does not move d by 0.2 in either primary scene. By the rule fixed in advance, **test G as published is insensitive to ground motion of this size and is withdrawn as evidence about the shafts.** With cross-correlation the comparison responds: imposed motion of one pixel raises d by 0.28 and 0.37 in the two primary scenes. The cemeteries themselves show no difference whose 95% interval excludes zero, in any scene or with either tracker. In the March scene, which has the most tiles, the 90% interval with cross-correlation (−0.06 to 0.21) narrowly fails the ±0.2 equivalence margin set in advance, so equivalence is not shown.

Table 7 keeps the look bank of test G, which extends into empty spectrum. Repeating it within the occupied band, a check added after the registered run, again gives no difference that excludes zero (cross-correlation: 0.07 in the March scene, 0.14 and −0.21 in the February scenes), but the response to imposed motion is weaker: d changes by 0.2 from two pixels upward on 02-07, and by no more than 0.16 at any amplitude on 03-08. The supported statement is therefore modest. Fields of known shafts produce no detectable change in the output, in a comparison that responds, at best weakly, to one or two pixels of common surface motion. A pixel is 2.5–10 mm/s of ground velocity (§4.1), so the comparison says nothing about effects at ambient level.

Tiles are 13–50 m across, far larger than a shaft, and brightness was matched but surface roughness and layover were not. An independent reimplementation reports a similar null at the cemeteries on ICEYE data [7].

### 6.5 Shape, streaks and the planted-shift floor
A shape statistic (median vertical run and number of connected components among the brightest 1% of voxels, scored against a speckle volume passed through the same pipeline) was calibrated on synthetic volumes and fixed before any Giza volume was built. Under a rule of five of eight rendering treatments, the three Giza scenes scored 0, 4 and 0. Three of the eight treatments are monotone rescalings that leave the statistic unchanged, a design flaw found after the run. On the six distinct treatments scene 02-08 scores four of six and would count as "architecture-like" by simple majority. In a pre-registered follow-up its bright blobs were no more elongated than those of noise (median elongation 26 in both; 74–82 for planted shafts). It is reported as an unexplained positive of a flawed statistic. The planted shafts in this test were painted into the finished volume and test only the statistic.

Test F asked whether streaks in the tomograms sit under tiles with poor registration or distinctive backscatter. That hypothesis was rejected: rank correlations with brightness, texture and registration quality were at most 0.16 in magnitude, as in noise.

An earlier experiment shifted whole finished looks of scene 02-07 by a known sub-pixel series. The peak moved to the planted depth from 0.2 pixel upward, which version 6.3 gave as the detection floor. By the paper's own decision rule, which also required a contrast above 8.25 on that scene, detection begins only at 0.5 pixel (contrast at 0.2 pixel: 5.40). Because the shift was applied after the looks had been formed, this describes the tracker and the inversion, not sensitivity to ground motion.

### 6.6 Invented shafts and repeated passes (tests P and R)
Two further tests concern a different analyst's work. In a public video, M. Seyfzadeh describes adjusting depth scale and filtering until a tomogram beside the Osiris Shaft at Giza showed bright patches at its three surveyed levels. His code and data are not public, so test P applied a reconstruction of the described steps to two Umbra scenes, and asked how often invented three-level shafts would match under the same freedom to tune. Invented shafts matched at all three levels in at least one of 315 configurations for 12% (same image), 15% (bare desert) and 24% (pure noise) of targets in the February scene, and for 6%, 6% and 4.5% in the March scene. The real shaft matched in none. The registered p-value of 1.0 follows from that zero count and carries no further information. The useful result is the rate for invented targets: under this much freedom, a three-level match is not evidence by itself. This does not reproduce or refute his image.

Test R asked whether the pattern of patches repeats between passes over the same ground, along 16 lines. The excess correlation of same-line over different-line pairs was +0.10 for the two passes one day apart (one-sided p = 0.014, or 0.042 after correction for three pairs), and −0.02 and −0.13 for the pairs a month apart. By its registered rule the test returned "does not repeat". That verdict is stronger than the evidence. The correlations had been seen in an earlier inconclusive test, the control needed about one pixel of repeating shift to be detected, and one of the two negative values is as extreme as the positive one. The question of repeatability is unresolved.


## 7. Where the published imagery's geometry comes from

This section audits published figures and materials. It records what they contain and what the authors' own materials state. It does not depend on any reconstruction or tracker, and makes no claim about motive.

### 7.1 The 2022 paper: a CAD model, tags and overlays
All 16 figures captioned "Tags association from tomography to 3D model" pair a three-dimensional model with a tomogram. A statistic of independent spatial detail was fixed and validated before the paper was obtained. By that statistic the model panel carries more detail than the tomogram in 15 of 16 pairs (median ratio 9.7 on the preprint, 10.5 on the journal images); in the exception, the heat map is laid over an engraving whose hatching supplies the detail. The test was weak by design, since a rendered model will usually beat a heat map on detail, and the descriptive findings carry the weight. Every tomogram panel is a colour-mapped image without axes or scale. The link to the model is a set of hand-placed labels. Four of the 16 heat maps are composited over existing drawings or photographs of the known interior. The only axis-labelled tomograms in that part of the paper are in pixels, while the model is dimensioned in metres. A reviewer of an earlier submission made the same point in the journal's published review record, noting that "none of the tomograms have meaningful axes" and asking for automated alignment and for validation on well-known targets [16].

### 7.2 The 2026 "second Sphinx" presentation
Fifty-eight slides were published with the author's permission on a third-party site [5]. The measured product is of the same kind as in 2022: four two-dimensional heat maps, none of which states a voxel size or threshold. The only metric depth axis in the set is the frequency-set label of §3.3. By the slides' own account the three-dimensional sphinx is built downstream of those maps. The pipeline slide, presented as a dialogue with an AI system, lists multi-view registration, a "Thermal-to-Visible GAN (Pix2Pix / CycleGAN)", face-landmark and face-embedding tools, facial approximation, and golden-ratio and Egyptian-canon grids. An image-to-image generative network produces plausible detail that is not in its input, and face-landmark tools are built to find faces. Facial-proportion grids are drawn on the heat maps, one of which is warped onto a photograph of the Great Sphinx. The renders carry the known form of the Great Sphinx, and the stated length of 73.0 m equals the figure commonly quoted for it. The confidence figures on the slides (78–96%) are attributed there to two AI chat systems and a neural network; the inputs and prompts of the "blind test" are not public.

### 7.3 Other published imagery, and repeated acquisitions
A 2026 post presents a "blind test" on the wreck of the *Titanic* [6], stating a "structural correlation" of 91.4% between radar data "at 3,800 meters" and optical imagery. The posted frame carries the label "In-situ Photo Overlay (tilted for alignment)" (recorded 3 September 2026). The field of a 9.6 GHz wave in seawater falls by a factor of e within two to three millimetres, so no return from the wreck is possible, and the visible wreck detail is that of the overlaid photograph.

The statement that more than 200 scans agree (C5) is not independent confirmation. An operator that returns the same shallow peak from every input, including inputs with no scene (§5), will agree with itself however often it is applied.

### 7.4 What this section does not show
It does not show which tool produced which pixel, why the images were made as they were, or whether anything lies beneath the ground depicted. It shows that the recognisable geometry in the figures examined is not present in the tomograms displayed beside it, and that the authors' own figures and slides show or name other sources for it: models, drawings, photographs, templates and generative tools.

## 8. Independent work

Pomposi [8] gives a geometric argument that the single-pass cross-track baseline (about 0.6 m) implies an elevation resolution of order 285 m, and a sweep of Giza against desert that finds no target-specific discrimination. The baseline agrees with §3.2. (I privately informed the author of issues in parts of the accompanying code; I rely on the geometric argument, not on that code.) A reimplementation published in September 2026 under the name "SAR Depth, Tested" [7] uses the paper's K_z form with common-reference tracking on two ICEYE dwell acquisitions. Its author withdrew several early results and kept two that bear on this paper: a periodic, freely scaled depth axis, and monuments that are indistinguishable from desert, including at surveyed cemetery shafts. It is not peer reviewed and its data are not public. A supporter-side package [9] stated that several pieces of information needed to reproduce the method had not been published. The repositories behind [7] and [9] were no longer publicly accessible when checked on 12 November 2026, so these works are cited as they stood when read.

## 9. What is established, and what would change the conclusion

Measuring the deformation or vibration of strongly driven, coherent structures from space is an established technique [10], and sub-aperture analysis of moving targets has a sound literature, including work by the first author of the claims examined here [28]. Those methods measure the motion of the surface that reflects the radar. Nothing in this paper questions them.

The step at issue is from surface motion to structure at depth. A minimal public demonstration would change the conclusion. First, the parameters of one published Giza result are disclosed: scene identifier, number of steps, band separation, taper, tracker, and λ_s or f. Second, the shift measurement is shown to recover a known motion imposed before look formation, on the same kind of ground. Third, on a public scene containing a surveyed void, the same configuration places a peak at the surveyed depth with the scale fixed beforehand, and does not place one where there is no void. Fourth, the peak exceeds matched, motion-free surrogates, and a third party reproduces it from the published configuration. I would withdraw the conclusion on that evidence.

## 10. Limitations

All scenes used for tests S to W had been analysed before, and no untouched acquisition was available under an externally time-stamped protocol. The tests are follow-ups, and a confirmatory study on new scenes would be stronger.

The authors' settings are undisclosed. The fixed-pair pipeline is my closest reading of the published description, and conclusions about it hold for that reading: 32 steps, two look widths, two separations, two trackers. A tracker of complex amplitudes on selected persistent scatterers, or processing from raw phase history, was not tested. Either could be more sensitive on suitable targets. Neither would supply the missing depth scale.

The surrogates reproduce the brightness map and the spectral envelope of a scene, not its individual persistent scatterers. A real scene can therefore differ from them without anything moving, which is why the decision rules also consult the comparison sites. A sharper reference would model stationary scatterers explicitly.

The motion imposed in test T is common to the whole scene and sinusoidal. Real ground motion varies in space, which makes it harder to recover, not easier. The comparison with ambient noise in §4.1 uses a global model, not a measurement at Giza.

The cemetery comparison has few matched tiles in the February scenes and as few as eight resampling blocks in one region of the secondary scene, so its intervals are approximate there. The shape statistic is flawed (§6.5). The registered tests at mines and at Gran Sasso were not run. All data are X-band spotlight products, and nothing here bears on longer wavelengths.

## 11. Conclusion

The claim that a single radar pass images structures deep beneath Giza requires three things: that the ground's motion can be read from looks cut out of one image, that the motion carries information about depth, and that the depth can be expressed in metres. The third fails on the published mathematics alone, because the metre scale is an input. The first holds only for persistent bright scatterers and for motions about three orders of magnitude above ambient noise; on ordinary ground, overlapping looks return the data they share and nothing else. The second was not observed: neither the earlier reconstruction nor the scheme described in the paper and patent returned anything at Giza that motion-free speckle does not.

This paper corrects its own earlier versions in several places. The most important is that a null from an instrument that cannot respond is not evidence of absence, and results that rested on such a null are withdrawn or reworded. The correction does not help the claims examined, since the same limit applies to any method that reads ground motion from overlapping looks of one image.

The recognisable shafts, chambers and faces in the published figures examined here are not in the tomograms displayed. Whether anything lies beneath the plateau is a question this method, as published, cannot answer. A disclosed configuration, tested on a surveyed void with the scale fixed beforehand, would be the way to show otherwise.

---

**Data and code availability.** All scenes are Umbra and Capella Open Data (CC BY 4.0); identifiers are in the repository. Code (MIT), pre-registrations, result files and figure scripts are at github.com/Hassanforeman/subsurface-sar-tomo and archived at Zenodo, 10.5281/zenodo.21065675. Ratios for the non-Giza sites at 16 or more looks in versions up to 6.3 rest on a July 2026 results document and are superseded here by test S. Figures from the 2022 article and its preprint are analysed under their CC BY 4.0 licences with attribution. Third-party slides and social-media images are analysed for the purpose of criticism and review (Copyright Act 1968 (Cth), s 41) with acknowledgement and are not redistributed.

**Conflict of interest.** No financial interest. I did not contact *Remote Sensing* or MDPI about the 2022 article and make no claim to have prompted its retraction. In 2026 I briefly explored a commercial idea for the surface-vibration front end; it is set aside, not ruled out (no product, no income, no client). I privately informed the author of [8] of issues in parts of his code (§8).

**Funding.** None.

**Use of artificial intelligence.** Anthropic's Claude was used extensively. It wrote most of the analysis code, drafted pre-registrations, results documents and this manuscript, and ran analyses under my direction; many of the commits it wrote are marked in the repository. xAI's Grok and OpenAI's ChatGPT were used as adversarial reviewers, and several corrections in this version arose from those reviews. I directed the research, made the scientific decisions and checked outputs against data and primary sources, but not every line of AI-written code was re-derived by hand; all code is public for that reason. No figure is AI-generated imagery.

## References

[1] Biondi, F. & Malanga, C. (2022). Synthetic Aperture Radar Doppler Tomography Reveals Details of Undiscovered High-Resolution Internal Structure of the Great Pyramid of Giza. *Remote Sensing* 14(20):5231; arXiv:2208.00811. **Retracted** 10 Aug 2026, *Remote Sensing* 18:2679, doi:10.3390/rs18162679.

[2] Biondi, F. (2022). Scanning Inside Volcanoes with Synthetic Aperture Radar Echography Tomographic Doppler Imaging. *Remote Sensing* 14(15):3828.

[3] Patent application WO2024008365A1 (PCT/EP2023/064345), Tomographic Doppler imaging. Listed as ceased on Google Patents, which does not give legal advice on status.

[4] Khafre Research Project (2025). Press presentations on structures beneath the Khafre pyramid (not peer reviewed).

[5] Biondi, F. & Malanga, C. (2026). "Giza — La città nascosta: Atto finale", presentation slides, 21 June 2026, published with permission at archaeologicalrescue.org/secondsphinx.

[6] Biondi, F. (2026). Post on X, 15 Aug 2026, x.com/Filippobiondi_1/status/2088558729146830895.

[7] ejhong (2026). SAR Depth, Tested. ejhong.github.io/sar and github.com/ejhong/sar (not peer reviewed; first investigation corrected by its author 28 Sep 2026; repository not publicly accessible 12 Nov 2026).

[8] Pomposi, S. (2026). Independent Reproduction Attempt of SAR Doppler Tomography for Subsurface Imaging of the Great Pyramid of Giza. Zenodo, doi:10.5281/zenodo.19574701.

[9] BiondiProtocol (2026). Replication-and-Verification-Biondi-Protocol, GitHub (v1.5, v1.7; not publicly accessible 12 Nov 2026).

[10] Milillo, P. et al. (2016). Space geodetic monitoring of engineered structures: the ongoing destabilization of the Mosul dam, Iraq. *Scientific Reports* 6:37408.

[11] Retraction Watch (2026). Journal retracts paper claiming network of corridors inside the Great Pyramid of Giza, 31 Aug 2026.

[12] Umbra Open Data; Capella Open Data. AWS Registry of Open Data (CC BY 4.0).

[13] Butte district mine maps: Montana Bureau of Mines and Geology; USGS I-2050-C; OSMRE National Mine Map Repository.

[14] Reisner, G. A. (1942). *A History of the Giza Necropolis*, Vol. I. Harvard University Press. Individual shaft depths: Reisner, G. A., expedition diary, 11 Dec 1925, Vol. 14 p. 63, Digital Giza, Harvard University, giza.fas.harvard.edu/diarypages/5163/full/ (accessed 11 Oct 2026).

[15] Der Manuelian, P. (2017). The Lost Throne of Queen Hetepheres from Giza: An Archaeological Experiment in Visualization and Fabrication. *Journal of the American Research Center in Egypt* 53.

[16] *Remote Sensing* 14(20):5231, Peer Review Report (earlier submission, Round 1, Reviewer 2). mdpi.com/2072-4292/14/20/5231/review_report (accessed 11 Oct 2026).

[17] Aki, K. (1957). Space and time spectra of stationary stochastic waves, with special reference to microtremors. *Bulletin of the Earthquake Research Institute* 35:415–456.

[18] Park, C. B., Miller, R. D. & Xia, J. (1999). Multichannel analysis of surface waves. *Geophysics* 64(3):800–808.

[19] Bensen, G. D. et al. (2007). Processing seismic ambient noise data to obtain reliable broad-band surface wave dispersion measurements. *Geophysical Journal International* 169(3):1239–1260.

[20] Nakamura, Y. (1989). A method for dynamic characteristics estimation of subsurface using microtremor on the ground surface. *Quarterly Report of RTRI* 30(1):25–33.

[21] SESAME (2004). Guidelines for the implementation of the H/V spectral ratio technique on ambient vibrations. European research project SESAME, WP12, Deliverable D23.12.

[22] Pre-registration of tests S–W, 22 Dec 2026: docs/PREREGISTRATION_FOLLOWUP_S_TO_W_2026-12-22.md in the project repository.

[23] Reigber, A. & Moreira, A. (2000). First demonstration of airborne SAR tomography using multibaseline L-band data. *IEEE Transactions on Geoscience and Remote Sensing* 38(5):2142–2152, doi:10.1109/36.868873.

[24] Raney, R. K. (1971). Synthetic aperture imaging radar and moving targets. *IEEE Transactions on Aerospace and Electronic Systems* AES-7(3):499–505, doi:10.1109/TAES.1971.310292.

[25] Peterson, J. (1993). Observations and modeling of seismic background noise. USGS Open-File Report 93-322.

[26] Ouchi, K. & Wang, H. (2005). Interlook cross-correlation function of speckle in SAR images of sea surface processed with partially overlapped subapertures. *IEEE Transactions on Geoscience and Remote Sensing* 43(4):695–701, doi:10.1109/TGRS.2004.842439.

[27] Tracker check, 10 Nov 2026: docs/RESULTS_TRACKER_BIAS_2026-11-10.md in the project repository.

[28] Biondi, F. (2019). COSMO-SkyMed Staring Spotlight SAR Data for Micro-Motion and Inclination Angle Estimation of Ships by Pixel Tracking and Convex Optimization. *Remote Sensing* 11(7):766, doi:10.3390/rs11070766.

[29] Phipson, B. & Smyth, G. K. (2010). Permutation P-values should never be zero: calculating exact P-values when permutations are randomly drawn. *Statistical Applications in Genetics and Molecular Biology* 9(1):39, doi:10.2202/1544-6115.1585.


## Appendix A. Where each result comes from

Paths are in the project repository. Tests S to W share src/lookpair.py and src/tests_s_to_w.py.

| Result | Script | Result file | Plan |
|---|---|---|---|
| Single-pass geometry (§3.2) | src/kz_ladder_umbra.py | runs/kz_ladder_umbra.json | descriptive |
| Capon and MUSIC (§3.1) | src/robustness_inverters.py | docs/RESULTS_INVERTERS_2026-09-02.md | none |
| Look similarity (§4.2) | src/known_voids_umbra.py | runs/known_voids_umbra.json | descriptive |
| Tracker check (§4.3) | src/check_tracker_bias.py | docs/RESULTS_TRACKER_BIAS_2026-11-10.md | none |
| Test T (§4.3) | src/tests_s_to_w.py | runs/test_T_\*.json | [22] |
| Peak position (§5.1) | src/derive_depth_constant.py | docs/RESULTS_DEPTH_CONSTANT_2026-09-02.md | none |
| Test V (§5.2) | src/tests_s_to_w.py | runs/test_V_\*.json | [22] |
| Test I, common reference (§5.4) | src/common_reference.py | runs/common_reference.json | docs/PREREGISTRATION_COMMON_REFERENCE_2026-10-07.md |
| Test H, increments (§5.3) | src/increments_order_null.py | runs/increments_order_null.json; runs/followup_increments_giza_\*.json | docs/PREREGISTRATION_INCREMENTS_2026-09-27.md |
| Site ratios as published (§6.1) | src/followup_experiments.py | runs/followup_nsub_\*.json | docs/PREREGISTRATION_GIZA_2026-08-13.md (Giza) |
| Un-accumulated surrogates (§5.3) | src/explore_unaccumulated_surrogates.py | runs/explore_unaccumulated_surrogates.json | exploratory |
| Test S (§6.1) | src/tests_s_to_w.py | runs/test_S_\*.json | [22] |
| Taper and leakage (§6.1) | src/followup_experiments.py | runs/followup_leakage_giza_\*.json | none |
| Test U (§6.2) | src/tests_s_to_w.py | runs/test_U_\*.json; runs/test_U999_\*.json | [22] |
| Butte excess (§6.2) | src/explore_fixed_pair_butte.py | runs/explore_fixed_pair_\*.json | exploratory |
| Test J and overlap sweep (§6.3) | src/test_j_disclosed_config.py; src/overlap_sweep_posthoc.py | runs/test_j_\*.json; runs/overlap_sweep_posthoc_2026-11-09.json | docs/PREREGISTRATION_DISCLOSED_CONFIG_2026-11-09.md; sweep exploratory |
| Test G (§6.4) | src/known_voids_umbra.py | runs/known_voids_umbra.json | docs/PREREGISTRATION_KNOWN_VOIDS_2026-09-27.md |
| Test W (§6.4) | src/tests_s_to_w.py | runs/test_W_\*.json; runs/test_Wocc_\*.json | [22] |
| Shape (§6.5) | src/shape_metric_giza.py | runs/shape_metric_giza.json | docs/PREREGISTRATION_MINES_AND_GRANSASSO.md §C |
| Test F, streaks (§6.5) | src/streak_surface.py | runs/streak_surface.json | docs/PREREGISTRATION_STREAKS_2026-09-27.md |
| Planted-shift floor (§6.5) | src/experiment_e12_planted.py | runs/e12_planted_giza_2023-02-07_UMBRA-05_tone.json | docs/PREREGISTRATION_GIZA_2026-08-13.md |
| Test P (§6.6) | src/test_p_fake_targets.py | runs/test_p_02-07.json; runs/test_p_03-08.json | docs/PREREGISTRATION_FAKE_TARGETS_2026-11-12.md |
| Test R (§6.6) | src/test_r_repeat_pass.py | runs/test_r_giza.json | docs/PREREGISTRATION_REPEAT_PASS_R_2026-11-12.md |
| Filter attack (§6.1) | src/guard_attack.py; src/guard_confirm.py | runs/guard_attack_confirm.json | none |
| 2022 figures (§7.1) | src/figure_information.py | runs/figure_information\*.json | docs/PREREGISTRATION_FIGURES_2026-09-27.md |
| 2026 slides (§7.2) | src/press_image_audit.py | runs/press_image_audit.json | docs/PREREGISTRATION_PRESS_IMAGES_2026-09-27.md |

## Appendix B. Deviations from the plans, and the August predictions

| Item | Planned | What happened |
|------|-----|-----------|
| Giza primary scene | 03-08 | 02-07 was analysed first, because the smaller file arrived first |
| Geometry sweep (E5) on Giza | peak stable to ±0.05 cells over 13 configurations | not run, not reported. An August score that substituted another quantity is withdrawn |
| Falsification condition (ii), "a peak that survives removal of the cumulative sum" | listed | met on two of three Giza scenes; the August statement that no condition was met is withdrawn (§5.3) |
| Planted-shift floor | on 03-08 | run on 02-07 only |
| Mines and Gran Sasso | registered | not run; no suitable free scenes |
| Shape statistic | 8 treatments, rule 5 of 8 | three treatments are identical by construction (§6.5) |
| Test G | two desert controls, three scenes | one desert box contained a building and was dropped; 02-08 was made secondary for a geolocation error. Both were decided from amplitude images before any tomogram was made |
| Test J | no run above 5 | six of 18 runs on real scenes exceeded 5 (§6.3) |
| Test P | hit threshold at the 90th percentile | changed to the 75th after the synthetic self-test failed, before any real data were read |
| Test R | blinded comparison | the pass-to-pass correlations were already known from an inconclusive earlier test (Q) |
| Prior exposure | none | whole-scene Giza depth slices were viewed in August, before test G and the shape statistic were registered |
| Tests S–W | as in [22] | test U was registered with 199 surrogates, with which no result could have reached significance after correction, and scanned one half of the spectrum of a complex series; both were corrected after the registered run had been read, and both sets of results are filed. Test V also computes the un-accumulated peak without the leading zero of the series. Test W was repeated within the occupied band. The surrogate check of §5.3 is exploratory |

Eight predictions for Giza were committed in August 2026. On the primary scene (03-08) five were met: every run surface-pinned; no ratio above 5; raw contrast between 3 and 5 at 11 looks; raw contrast of order 100 at 128 looks (62, a lenient reading); and agreement of peak position between scenes to about 0.1 cell. Two were partly missed. The peak lay between 1.6 and 1.8 cells at only four of eight look counts, and the un-accumulated peak did not leave the surface. One, the geometry sweep, was not run. On 02-07, four were met, one was missed (raw contrast 6.06) and two were partly missed.

## Appendix C. What changed from version 6.3

The conclusions about the depth scale and the published imagery are unchanged in substance. The empirical part has been rebuilt after four adversarial reviews of version 6.3 and earlier drafts. The principal corrections are as follows.

The statement that depth is proportional to 1/λ_s is corrected to λ_s (§3.1). The sign of the exponent in the peak-position formula is corrected; the code was right and the printed formula wrong (§5.1). The cross-track baseline is quadratic in time, not linear, and is now given at the look centres (§3.2). The published method is acknowledged to describe a fixed-separation pair without accumulation, and that version is tested (§§2.1, 6.2). The site tests are described as lying on the pyramids. Bingham Canyon is no longer called empty (§2.3). Look banks are cut within the occupied spectrum (§2.3). The fixed factor-of-five rule is replaced by calibrated thresholds, and it is disclosed that ratios published for 16 or more looks had been computed over the shallowest 5.5 cells only (§6.1). Positive controls that shifted finished patches are re-labelled as tests of the inversion, and are supplemented by motion imposed before look formation (§4.3). The cemetery test is given intervals, a sensitive tracker and the verdict of the secondary scene (§6.4). The statement that a leakage effect was specific to Butte is withdrawn (§6.1). The planted-shift floor is restated as 0.5 pixel by the paper's own rule (§6.5). Tests J, P and R, run in November 2026, are included (§§6.3, 6.6). The description of the retraction notice is corrected (§1). The revision history of versions 1 to 6.3 is in the repository.

