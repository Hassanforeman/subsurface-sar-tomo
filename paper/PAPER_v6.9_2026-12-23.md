# No Reproducible Evidence for Deep Subsurface Structures Beneath the Giza Plateau: A Reproduction of Single-Pass SAR Doppler Micro-Motion Tomography, and an Audit of Its Published Imagery

**Hassan Foreman** — independent researcher\
Preprint v6.9, 23 December 2026. Supersedes v6.3 (9 November 2026) and earlier versions. Under review at PCI Archaeology (#1130), which received an earlier version; not yet peer reviewed.\
Code, data identifiers, pre-registrations and result files: <https://github.com/Hassanforeman/subsurface-sar-tomo> (Zenodo DOI 10.5281/zenodo.21065675).

---

## Abstract

Between 2022 and 2026, F. Biondi and C. Malanga reported that Doppler sub-aperture "micro-motion tomography" of single spaceborne radar images reveals structures hundreds of metres beneath the Giza plateau. The 2022 article was retracted in August 2026. This paper examines the method in three steps of decreasing generality.

First, the published mathematics does not yield a depth. The steering matrix is a discrete Fourier transform, and the depth of every feature is proportional to an assumed sound wavelength that a single pass does not measure. Changing the assumption rescales the axis and alters no pixel, whatever the baselines. The published sources disagree among themselves by a factor of four on the resulting resolution.

Second, looks cut from one image are poor carriers of ground motion. For ideal homogeneous speckle a motion common to the scene leaves the statistics of the image unchanged, so that no estimator can detect it from one acquisition; in simulations from the radar phase history, with a finite scene, the trackers used here showed no consistent recovery of motion from speckle. Textured ground and persistent bright scatterers do transmit motion, to a degree that depends strongly on the tracker. One pixel corresponds to 2.5–10 mm/s of ground velocity, against a few micrometres per second in a global model of ambient noise. Half-band looks, the width described in the publications, reduce motion corresponding to more than about three resolution cells of depth to below 1% of its amplitude (with a Hann taper). In a blind test a detector that follows bright points found motions of two pixels in 29 of 32 images when a bright point carried them, and in none of 32 when bare ground did.

Third, on free data the reconstructions yield no reproducible detection at Giza. Two pipelines were tested on three Giza acquisitions and four comparison sites: the accumulated reconstruction of earlier versions, and the fixed master–slave pair that the paper and patent describe, which earlier versions had not tested. Each was compared with motion-free speckle carrying the scene's own brightness and bandwidth, on the centre of each scene and on the radar-facing sides of the three large pyramids. In the published scheme no Giza window shows a significant excess under the primary statistics. In the accumulated pipeline one of twelve does, at Khafre on 8 February 2023 (p = 0.004; 0.036 corrected for the nine windows of its set). It lies at the shallow peak that the pipeline gives everywhere, does not extend to the neighbouring rows of patches, is absent with the other tracker, and is not repeated the day before or a month later. One comparison site, Butte, does in the fixed-pair pipeline. Neither of two fitted models with stationary bright scatterers reproduces that excess, and its cause is not identified. At Giza one scene shows more structure than one of the two models in a secondary, patch-level statistic, and another shows less than both in the primary patch-level statistic; neither departure has a common depth, and the models are evidently an incomplete description of real ground. The shallow peak that the accumulated pipeline returns everywhere lies where a running total of equal, independent errors puts it, within 0.11 resolution cell in all seven scenes and with no fitted quantity. Two longer collects of Giza, new to this project, gave no excess either, but three checks of that plan failed and it is not counted as confirmation. A third collect, tested once under time-stamped rules, gives no answer about the pyramids, because the bright spots that could be followed turned out to lie beside them. An earlier null result on known burial shafts is withdrawn as uninformative, because the tracker it used did not respond to ground motion of up to eight pixels.

Pictures of the published kind do not need a buried structure. Cuts through blocks of processed noise match the published "second Sphinx" maps about as well as they match other noise maps, and bare desert and open river water do as well as noise, though no cut reproduces a map in detail. One bright point in noise becomes a sharp-edged rectangle, filled or hollow, with the size of the tracking window. Two rules were fixed and time-stamped before their scenes were downloaded, and each was tested once on twelve images of other places drawn by lot. The hottest spots of the depth map lay on the most sharply peaked tenth of the surface image in all twelve (median 76% when both are measured in the same window, 24% with a 16-pixel surface window, 10% by chance). And in all twelve new scenes the deepest layer repeated one number per place, the difference between the last and the first reading of the measured shift (rank correlation 0.98 or more). That number is copied into every depth and draws an upright shaft, in real scenes as in pure noise. The first result held with a second, separately written tracker. The second depends on the looks: with soft-edged looks both trackers gave shafts, with hard-edged looks neither did in noise, and the shape of the published looks is not disclosed. An analyst who sees such shapes in his own output has a good reason to find them striking, and needs a control to learn where they come from.

Independently of any reconstruction, the recognisable geometry in the published figures examined is not present in the tomograms shown beside it; the authors' figures and slides show or name other sources, including CAD models, photographs and generative tools. The results do not show that nothing lies beneath Giza. They show that this method, as published and as reconstructed here, provides no evidence that anything does.

**Keywords:** synthetic aperture radar; Doppler tomography; micro-motion; sub-aperture; reproducibility; null result; Giza; image provenance.

---


## 1. The claims under examination

Between 2022 and 2026 F. Biondi and C. Malanga reported that a single spaceborne synthetic aperture radar (SAR) acquisition, split into Doppler sub-apertures and analysed for "micro-motion", reveals structures deep inside and beneath the monuments of the Giza plateau. The claims are stated here as fairly as I can from the 2022 paper [1], the patent application WO2024008365A1 [3], which is the fullest public method disclosure, and the presentations of 2025–2026 [4, 5].

The argument has five parts. (C1) Microwaves do not penetrate rock, but ambient seismic energy makes the ground vibrate, and the subsurface becomes observable through the motion of the surface. (C2) Splitting the azimuth (Doppler) spectrum of one SAR image into sub-apertures, and tracking sub-pixel shifts between them, recovers that vibration field. (C3) A steering matrix A(K_z, z) focuses the shifts in depth, giving tomograms with depth resolution δz = λR/2A, where λ = v/f is a seismic wavelength. (C4) At Giza the method shows paired shafts to about 648 m, spiral structures, large chambers and, in 2026, a buried second Sphinx; elsewhere it is said to image the Gran Sasso laboratory at about 1.4 km. (C5) More than 200 acquisitions from four operators return the same structures, which is offered as independent confirmation. The 2022 article was retracted on 10 August 2026. The notice cites serious methodological flaws and statistical errors without itemising them, and the authors disagreed with the retraction [1, 11].

Two standards apply throughout. A result counts as a detection only if it exceeds what the same pipeline returns from an input with no motion and no depth information, survives controls fixed in advance, and corresponds to independent ground truth. And a null counts against a claim only as far as the instrument that produced it could have seen the effect. Earlier versions of this paper applied the first standard more strictly than the second. This version measures the second (§4) and rewords every null accordingly.

The paper asks three separate questions, and the answers have different strengths. Does the disclosed mathematics yield a depth (§3)? That can be answered without any choice of tracker or any data. Can looks cut from one image carry the ground motion that C2 requires (§4), and does anything in real scenes exceed what motion-free noise returns (§§5–6)? Those answers hold for the reconstructions tested. Where does the recognisable geometry of the published images come from (§7)? That rests on the images and the authors' own materials, and does not depend on any reconstruction.

## 2. Disclosed method, reconstructions and data

**Terms.** *Range* is distance along the line of sight of the radar, *azimuth* the direction of flight. In a spotlight collect the radar watches one place for several seconds. Splitting the azimuth (Doppler) spectrum of the image into overlapping bands gives *looks*, images from slightly different parts of the collect. *Speckle* is the grain that many unresolved scatterers make in each pixel. *Layover* folds steep slopes, such as the faces of a pyramid, towards the radar. *Glint* is an apparent shift of a bright spot as its unresolved reflectors interfere differently at another angle. A *taper* fades a series or a band to zero at both ends.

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
All scenes are free, openly licensed X-band spotlight products (Umbra, Capella and ICEYE open data) [12]. The main tests use three Umbra acquisitions of Giza: 2023-02-07 (UMBRA-05), 2023-02-08 (UMBRA-04) and 2023-03-08 (UMBRA-04), the last being the pre-registered primary. The site tests first used the 512 × 512-pixel centre crop of each scene. Earlier versions said that these lie on the pyramids, which was not checked against the images and is only partly true. The February 7 crop contains Khufu with its lit and dark sides. The March crop, in the primary scene, lies almost wholly on the side of Khafre turned away from the radar, 3 to 4 dB darker than the ground around it. The February 8 crop contains no pyramid: that product's coordinates are displaced by several hundred metres, an error already found and corrected for the cemetery test (§6.5) but not for the site tests. Tests S and U were therefore repeated on the radar-facing side of each of the three pyramids in all three scenes, with windows and rules fixed before the run (§6.2, Table 7b, Fig. 4) [31]. The comparison sites are Butte, Montana, with densely mapped underground workings [13]; the Bingham Canyon mine, Utah; Komati power station, South Africa; central Cairo (Capella, 35 s collect); and Mount Vesuvius, one of the authors' own published sites [2]. Earlier versions called Bingham Canyon free of subsurface voids. It is not: the mine has drainage tunnels and underground workings. It is used here only as a site for which no buried target has been claimed at the location of the crop, and nothing below depends on its being empty.

Three further collects of Giza are used in §§6.8 and 6.9 only. None had been analysed in this project before: Capella-13 of 4 October 2024 (33 s) and 16 September 2024 (32 s), and ICEYE-X50 of 2 June 2025 (18 s; ICEYE open data). Both Capella collects are named among the inputs of a public code repository, so they are new to this project and not to the public.

Complex SAR products are usually delivered with a zero-padded spectrum. In all seven scenes of the main tests the azimuth spectrum is occupied over only 78–83% of the grid. The look banks used up to v6.3 were cut across the full grid, so their outermost looks were partly empty, and at 64 or more looks some were wholly empty. This was found while preparing the present version. Sections 5 and 6 use the occupied band, and §6.1 reports both.

### 2.4 Status of each analysis
From August 2026 each Giza test was specified in a document committed to the public repository before it was run. The time-stamps are git commit times, which the author controls; no external registry was used. The two plans for the new Giza collects (§§6.8, 6.9) were in addition time-stamped by an outside service before the data were analysed [32, 33], as were the plans of the surface test and the leak test before their scenes were downloaded [38, 39]. The tests added in version 6.6 (S to Z) were specified in the same way [22, 30], but they use scenes already analysed in earlier versions, by an author who knew the earlier results. They are pre-specified follow-ups, not independent confirmation. Appendix B gives the status of every analysis and every deviation from its plan.

*Table 3 — evidential status.*

| Status | Analyses |
|---|---|
| Specified before the data were analysed for that purpose | Giza site tests (§6.1, original rule); cemeteries, test G (§6.5); image audits (§7); invented shafts, test P (§6.7) |
| Pre-specified follow-up on data already analysed | tests H, I, J, S, U, V, W, Y, Z and the repeat of S, U and T on the lit faces (§§5–6); test T (§4.3); repeat passes, test R (§6.7) |
| Specified and time-stamped before the scene was analysed | new collects (§6.8), not confirmatory because checks failed; bright spots, September 2024 (§6.9), no answer about the pyramids |
| Specified and time-stamped before the scenes were downloaded; all checks passed | hot spots and surface, twelve scenes outside Giza; origin of shafts, twelve further scenes (§7.4) |
| Pre-specified simulation, no satellite data | test X (§4.4) |
| Pre-specified, on noise, desert, water and scenes used before | shared motion (§4.5); recreation, tests N4, N5 and N6 (§7.4) |
| Descriptive or exploratory | geometry (§3.2); all non-Giza runs before August 2026; overlap sweep (§6.4); tracking window (§7.4); spots on the pyramids only (§6.9) |

## 3. The depth axis is a label

This section does not depend on how the looks are tracked. It concerns only the published steering operator and the geometry of a single pass.

### 3.1 The operator is a Fourier transform of a short record
The patent states that the steering matrix "represents the best approximation of a matrix operator performing the Digital Fourier Transform (DFT) of Y" [3]. A tomogram is therefore the power spectrum of a short series of shifts, and "depth" is the number of cycles per record. The implementation used here agrees with direct evaluation of the transform to one part in 10¹⁵.

Two consequences follow. The first concerns resolution. A series of N = 11 values supports 11 numbers, whatever the number of depths plotted. The 300 depth bins of a typical profile come from a steering matrix whose effective rank, (Σσ²)²/Σσ⁴ over its singular values σ, is 6.0; a degree-2 detrend leaves eight degrees of freedom. Neighbouring depths in such an image are interpolation, not information. Applying Capon or MUSIC to the same trajectories does not change where the peak falls (1.75 and 1.99 cells, against 1.75 for the plain transform).

The second concerns scale. Write the published wavenumber as K_z = 4πB/(λ_s r sin θ). 

> **Proposition 1 (depth scale).** *Let the k-th element of the steering vector be exp(i4πB_kz/(λ_s r_k sin θ_k)), for any baselines B_k, ranges r_k and angles θ_k. Then A(az, aλ_s) = A(z, λ_s) for every a > 0. Two analyses of the same data that assume wavelengths λ_s and aλ_s give tomograms that are identical except that every depth is multiplied by a.*

The proof is that z and λ_s enter only as the ratio z/λ_s. Uniform spacing is not needed, and the result holds for Capon, MUSIC or any other estimator that sees depth only through A. No quantity computed from the tomogram can tell one choice from another. **Depth is proportional to a number the analyst supplies**, and the acquisition does not measure that number. The ambiguity would be broken by an independent constraint on the wavelength, such as a measured frequency together with a measured velocity at the site, or by a reflector at a known depth. Neither is reported in the publications. (Version 6.3 stated the proportionality the wrong way round in one sentence.)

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

*Cross-track spans over the full aperture are 1.05, 0.77 and 16.0 m; those at the look centres are 4/9 of them.*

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
A scatterer moving towards the radar at velocity v_r is displaced in azimuth by (R/V)v_r, where R is slant range and V the effective radar velocity, approximated here by platform speed (within about 10% in low Earth orbit) [24]. A constant velocity displaces every look alike, so a shift *between* looks reports a change of velocity. From the orbit data R/V is 82.7, 77.0 and 82.7 s for the three Giza scenes, and a shift of one pixel between looks corresponds to a change of 10.0, 10.4 and 2.5 mm/s in line-of-sight velocity. Peterson's high-noise model, the conventional upper envelope of ambient ground noise [25], integrates to about 4 µm/s r.m.s. (vertical) between 0.05 and 10 Hz. Even before projection onto the line of sight, motion at that level would shift a scatterer by about 0.0004 pixel in the February scenes and 0.0016 pixel in the March scene. Giza lies beside a city and may be noisier than the model, and strongly driven structures such as bridges move far more; but even a tracker accurate to a tenth of a pixel would be too coarse by a factor of 60 to 250.

### 4.2 Overlapping looks share data, not observations
On ground without dominant scatterers the image is speckle, and there is a general reason why motion is hard to see in it.

> **Proposition 2 (invariance of speckle).** *Let s be the complex phase-history samples of the ground at rest, a zero-mean circular Gaussian vector with covariance C, and let a motion common to the ground multiply sample k by exp(iφ_k). If the matrix D = diag(exp(iφ_k)) satisfies DCDᴴ = C, then every set of looks, and every quantity computed from them, has the same distribution with and without the motion. Any test for the motion based on that acquisition detects it no more often than it raises a false alarm.*

The proof is one line: Ds is again circular Gaussian, with covariance DCDᴴ = C. The condition holds for every motion when samples at different slow times are uncorrelated, that is, when C is diagonal. Homogeneous ground approaches that only as an ideal: a finite scene or antenna beam, sampled faster than its Doppler bandwidth, leaves neighbouring pulses correlated. In the simulated geometries of §4.4 the entries off the diagonal hold 48% of the norm of C. What matters is then how far the motion moves the image compared with the width of the illuminated ground, and for the motions tested here the condition is close to being met, as the next lines show. The result covers every tracker and every use of the complex data, not just those tested here. It is an idealisation, and it can fail in four ways. A finite crop breaks the condition at its edges (for a crop of 512 pixels and motions of 1–8 pixels, the relative change ‖DCDᴴ − C‖/‖C‖ is 0.02–0.13, roughly the square root of the share of the crop that is moved across its edge). Texture, that is, brightness that varies from place to place, correlates the samples. So do persistent scatterers. And motion that differs from place to place is not a common phase. What a pipeline can recover of common motion therefore comes from these departures, chiefly texture and bright scatterers, and not from ideal speckle.

The behaviour of overlapping looks is an instance of this. Two adjacent looks at 80% overlap contain four-fifths of the same spectrum. Speckle formed from different parts of the spectrum is uncorrelated. The only thing that correlates between two such looks is the part of the spectrum they have in common, and that part is the same data in both. Whatever the ground did while it was collected, it did identically in the two copies, so the correlation peak stays at zero shift. The unshared fifths, which do record different moments, contribute noise. Ouchi and Wang derived this for overlapping sub-apertures over the sea, one of the fastest-moving surfaces imaged by SAR: the correlation of speckle between looks is set by the weighting function of the looks and does not depend on the coherence time of the surface [26]. Increasing the overlap makes the registration look better and the comparison emptier; removing it leaves nothing to register. Scatterers that stay bright across the whole band, such as corners or metal objects, are different, as are contrasts of brightness such as edges: their images in each look record a mean position during that look.

The measured similarity of looks agrees. In the three Giza scenes adjacent looks have magnitude correlations of 0.58–0.71, close to the 0.55–0.61 that the same bank gives for synthetic speckle, and looks that share no spectrum fall to 0.06–0.18.

### 4.3 Test T: motion imposed before the looks are formed
Earlier versions planted their positive controls by shifting finished patches. That tests everything after the tracker and nothing before it. It also favours the tracker used, because a circular shift of a patch is read exactly by phase correlation, whereas a real displacement of the scene is not: at 11 looks a true two-pixel displacement of the image is returned as 0.18 pixel by whitened phase correlation and 1.9 pixels by normalised cross-correlation, and at 32 looks as 0.02 and 1.1–1.4 [27]. Test T instead imposes a common azimuth displacement, A sin(2πcu) over the collect, on the complex signal before any look is formed. It was applied to pure speckle, to point scatterers in weak speckle and to crops of two Giza scenes, with both pipelines and both trackers. The gain is the slope of the measured series on the series that an ideal tracker would report from the same looks.

![](../docs/figures/fig2_transfer.png)

*Figure 2 — test T: share of an imposed motion that each tracker returns.* An azimuth motion was imposed on the complex signal before the looks were formed. Points are medians and bars the full range over motions of 1–4 cycles and amplitudes of 1, 2 and 4 pixels. (a) Accumulated pipeline, 11 looks. (b, c) Fixed pair of half-band looks, separated by 0.05 and 0.20 of the band. An ideal tracker returns 1.

**On speckle no scheme returns the motion** (Fig. 2). With either tracker, in the accumulated pipeline and in the fixed pair at separation 0.05, the gain stays within ±0.02 of zero for every motion of one to eight pixels that the looks could resolve. At the wider separation it scatters about zero. The depth of the imposed motion was never recovered on speckle at any frequency that could be scored. This is what Proposition 2 leads one to expect, and it was first seen in a synthetic design check in November 2026.

On bright points the choice of tracker matters. Cross-correlation returns 0.70 of the motion in the accumulated pipeline, and 0.81 and 0.98 in the two fixed-pair schemes; phase correlation returns 0.03, 0.07 and 0.14. The Giza crops lie in between, as ground with some persistent scatterers should. Cross-correlation returns 0.05 (03-08) and 0.13 (02-07) of the motion in the accumulated pipeline, and 0.33 and 0.54 in the fixed pair at separation 0.20. Phase correlation returns a median of at most 0.022 on either crop.

A tracker may shrink a motion and still place it at the right depth, so the plan scored the two separately. The accumulated pipeline of version 6.3 (phase correlation, 11 looks) placed a four-cycle motion at its proper depth on 02-07 at an amplitude of four pixels only, and on 03-08 at none up to eight. At 32 looks it did so on neither scene at any frequency that could be scored. By the rule fixed in advance, the null results of that pipeline must be read as "the procedure did not reliably recover ground motion that was put in", and not as "nothing moved". With cross-correlation the same depth is recovered from one pixel on 02-07 and from two on 03-08, which is still 5–10 mm/s of coherent ground velocity.

One further limit is independent of the tracker. A look averages the motion over its own duration. Half-band looks, the width described in the publications, with a Hann taper pass 0.91 of the amplitude of a motion with one cycle per collect, 0.39 at three cycles, 0.17 at four, nothing at six, and less than 0.5% beyond. The difference of two looks can double what remains, to 0.81% beyond six cycles for the two separations used. In the fixed-pair scheme the bank sweeps less than half of the record, so that six cycles correspond to only 2.8 resolution cells. **With the taper used here, and as far as a look reports the mean position of a scatterer during the look, a fixed pair of half-band looks therefore reduces any signal at more than about three resolution cells to below 1% of its amplitude.** This is an attenuation and not an absolute limit: a strong enough motion on a clean enough target would survive it, and a different taper would change the figure. At the 3.71 m resolution stated in the preprint, three cells are 11 m.

### 4.4 Test X: the same question from the radar phase history
Test T displaces the azimuth signal by a computed amount. A moving scatterer does something less direct: it changes the phase of the radar echoes, and the image processor turns that phase into a displacement and a blur. Test X starts from the echoes. For each range line the phase history of a set of scatterers, all moving by u(t) along the line of sight, is generated as exp{−i(4π/λ)[√(R² + (Vt − x)²) − u(t)]} with the wavelength, ranges, speeds, collect times and pixel spacings of the 02-07 and 03-08 scenes. It is focused with the filter for ground at rest and passed to the unchanged looks and trackers. The simulation is one-dimensional: each range line stands alone, and receiver noise, range migration and the range response are left out. The rules were fixed before the run [30], after an external critique of a draft of them.

*Table 5 — test X: share of the motion returned (median of 16 conditions: 1–4 cycles, 1 and 4 pixels, two geometries; 512 patches each, 128 for one point).*

| Ground | Accumulated: NCC | phase corr. | Pair 0.05: NCC | phase corr. | Pair 0.20: NCC | phase corr. |
|---|---|---|---|---|---|---|
| One point per patch | 1.02 | 0.68 | 1.00 | 0.39 | 1.03 | −1.21 |
| Sparse points, weak clutter | 0.83 | 0.04 | 0.93 | 0.06 | 1.00 | 0.05 |
| Sparse points, strong clutter | 0.09 | 0.00 | 0.05 | 0.00 | 0.50 | 0.02 |
| Textured speckle | 0.17 | 0.00 | 0.08 | 0.01 | 0.42 | 0.01 |
| Homogeneous speckle | 0.00 | 0.00 | 0.00 | 0.00 | 0.05 | 0.00 |

*Patches come in blocks of 64 from one simulated image (eight images; two for one point), so intervals that treat them as independent are approximate. NCC: normalised cross-correlation. Weak clutter: total power in a patch 0.01 of that of its points (mean two per patch). Strong clutter: 0.01 of a point's peak power in every pixel. Texture: log-intensity standard deviation 1, correlation length four pixels.*

Global agreement between test T and the physics, which required every condition to pass, was not reached, either as registered or after the correction described here. The agreement for cross-correlation is close, however. As first run, the two agreed within the limits fixed in advance (gain within 0.10, residual below 0.10 of the expected series) in 41 and 46 of 48 conditions in the March geometry (one point; sparse points) but in only 11 and 28 of 48 in the February geometry. The cause lay in the simulated image and not in the motion. Back-projection leaves a quadratic phase across the image, which for a scatterer 200 m from the centre of the February crop displaces the spectrum by 2% of the processed band, so that slow time and spectral position no longer correspond exactly. The real products do not share this property: the metadata of all seven scenes give polar-format processing with an azimuth band whose centre does not vary across the image. With that phase removed, a correction made after the registered run had been read, every condition with cross-correlation on points and on textured ground passes in both geometries. Phase correlation still fails at the wider separation and on isolated points, where it jumps between peaks and its gain has no useful meaning. The numbers in Table 5 are from the corrected run; the registered run gives the same medians to within 0.03 for cross-correlation on points and texture. The largest differences are on homogeneous speckle at separation 0.20 (0.10 as registered, 0.05 corrected) and for phase correlation on one point (0.63 against 0.68, and −1.10 against −1.21).

Three results follow. First, homogeneous speckle returns no systematic motion, in line with Proposition 2, which holds exactly only for an ideal, wide scene: the medians are within 0.02 of zero in the accumulated pipeline and at separation 0.05 with either tracker. At separation 0.20 cross-correlation is too noisy for 512 patches to decide: at one pixel the median gains were 0.17 to 0.41, with most 90% intervals above zero, and the operator of test T gave similar values on the same ground. The check was therefore repeated with 6,400 fresh patches in each geometry, through the full simulator. The gain was −0.05 to 0.12 with motion and −0.03 to 0.12 for the same ground at rest, and the mean difference between the two was within 1.3 standard errors of zero in all six cases. A gain above zero in this scheme is thus a property of the estimator on noise, not a trace of the motion. Second, isolated bright scatterers are not required. Texture alone lets cross-correlation return about a sixth of the motion in the accumulated pipeline and two-fifths at separation 0.20. Third, phase correlation, the tracker of versions up to 6.3, returns less than 0.07 of it on every ground except isolated points. An independent implementation of the simulation, written from the physics without sight of this code and exchanged only after both sets of results had been fixed, gave the same cross-correlation gains to within 0.02 for one point and, once the points were placed alike, for sparse points (two cycles, March geometry, where the two were compared condition by condition); its values for speckle in the first two schemes were within 0.03 of zero.

How small a motion would an ideal instrument show? On sparse points without noise, stacks of 24 patches recovered the depth of a motion of 1 mm/s in at least 38 of 40 trials with cross-correlation, in the accumulated pipeline and at separation 0.05, in both geometries. They also returned the same depth from ground at rest, in 27 to 31 of 40 trials at two cycles and in 4 to 15 at four, so they fail the rule fixed for a recovery. At two cycles no such scheme could have passed: that depth is where noise alone puts the peak, and two false hits in 40 already exceed the limit of the rule. The failure says that the peak position cannot separate this motion from noise, not that the tracker missed it. Only phase correlation at separation 0.05 and two cycles met it, at 1, 3 and 10 mm/s in the February geometry and at 1 and 3 mm/s in the March geometry, and not at higher velocities. At 4 µm/s, the reference level of §4.1, no scheme placed the peak at the proper depth more often than it did for ground at rest. A regression on the known waveform over all 1,280 patches gave gains of 0.62 to 0.79 at two cycles in the March geometry, with intervals above zero, and −0.47 to −0.17 in the February geometry, with intervals that include it. The limit is one of noise, not of principle, but such a regression uses the answer to find the answer. Vibration at 10, 30 and 100 Hz, with peak velocities up to 0.1 m/s, left the shifts at their level for ground at rest. Each look averages over many cycles of it. The rates at which the publications place the seismic signal are far beyond what the look sequence can follow (§3.3).


### 4.5 A blind test: which kind of ground gives its motion away?
Tests T and X measure how much of a known motion comes back. A stricter question is whether a detector that is not told anything can find it. A set of 144 images (256 × 256 pixels, half on speckle, half on real ground) was made with rules fixed beforehand [34]. In some a bright point moved, in some the bare ground moved, in some nothing did; motion was always put in before the looks were formed. Two detectors, written separately, were frozen, and both sets of answers were fixed before the key was opened.

*Table 5b — blind test: images in which the moving object was found, of 16 (false alarms: of 32).*

| What moved | A: follows bright points | B: tracks a window at every pixel |
|---|---|---|
| Bright point, 2 px, 2.5 cycles | 15 | 0 |
| Bright point, 2 px, 3.2 cycles | 14 | 0 |
| Bright point, 2 px, 6 cycles | 0 | 0 |
| Bright point, 0.4 px, 3.2 cycles | 2 | 0 |
| Bright point, 0.4 px in range, 3.2 cycles | 11 | 0 |
| Bare ground, 2 px, 2.5 and 3.2 cycles (32 images) | 0 | 0 |
| Nothing: false alarms (32 images) | 3 | 8 |

Motion can thus be read blind from one image, where a bright and point-like object carries it, for slow motion of a pixel or two. On the Capella scene of October 2024 two pixels are 0.8 mm/s. At six cycles the motion is gone, as the transfer function of §4.3 requires, and from bare ground neither detector recovered anything. Detector B, the kind that makes a map, searched only the middle of each image and exceeded the limit for false alarms; its misses had a pattern that is taken up in §7.4. Detector A was designed with knowledge of the kinds of target in the set, so the comparison between the two favours it.

## 5. Where the shallow peak comes from

Every run of the accumulated pipeline at 11 looks, on every scene and in every version of this paper, has its strongest peak 1.5–1.9 resolution cells below the surface. This section shows that inputs without motion or depth information place it there.

### 5.1 A running total of noise
A running total of independent errors is a random walk, whose power lies at low frequency. Removing a fitted polynomial takes out the lowest part, and what remains peaks just above it. The expected tomogram is a quadratic form,

  E[P(z)] = f(z)ᴴ H M C Mᵀ Hᴴ f(z),  f(z)_k = exp(+iK_k z),

where C is the covariance of the trajectory, M removes a polynomial of degree 2 and H forms the analytic signal. (The sign of the exponent was printed wrongly up to version 6.3. The code, and every value derived from it, used the correct one.) For independent, equal errors C_ij = min(i, j), up to a scale and a constant that the detrend removes; the shape of the profile then has no free parameter, and its peak lies at 1.705 cells for 11 looks, 1.691 for 16, 1.682 for 32 and 1.680 from 128 looks upward. With a detrend of degree 0 or 4 it lies at 0.87 or 2.47 cells. No satellite data enter this calculation.

### 5.2 Tests V and Z: do the errors of real scenes behave this way?
Errors of successive look pairs need not be independent. Two alternatives are natural. If each increment is the difference of two independent errors of equal variance, one per look, consecutive pairs share one, the running total telescopes, and the correlation between successive increments is −1/2. If overlap makes successive errors alike, it is positive.

In test V the covariance of the increments was measured on half of 1,024 patches in each scene and used in the formula of §5.1, with C = LΣLᵀ for a running total L, to predict the average depth profile of the other half. With phase correlation at 11 looks the prediction peaked within 0.09 cell of the observed peak in all seven scenes (observed 1.54–1.78 cells); the plan required 0.25 cell in six. The model of errors shared between consecutive pairs was excluded, since it puts the peak at 4.95 cells for 11 looks and at 14 for 32. That test had two weaknesses. Training and validation patches were neighbours, and the agreement was not compared with the simplest alternative, the constant of §5.1.

Test Z repairs both. The scene is divided into four quadrants; each is predicted from the other three, leaving out a margin of 256 pixels; and the whole profile is scored as well as its peak. **Independent, equal errors, a model with no quantity taken from the scene, place the peak within 0.11 cell of the observed one in all seven scenes** (mean over four quadrants, phase correlation, 11 looks). The measured covariance does no better. By the rule fixed in advance it had to reduce the error of the whole profile in six of seven scenes and by a tenth in the median; it reduced it in three, and the median error rose from 0.12 to 0.16. With cross-correlation it reduced it in five of seven, from 0.19 to 0.13, and the covariance measured on motion-free surrogates did so in six (0.12), which is the sign of the correlation that overlap puts between successive errors (0.12 to 0.84 with that tracker, against −0.09 to 0.11 with phase correlation). When patches with shifts above eight pixels are left out, a variant listed in the plan, the measured covariance meets the rule with cross-correlation as well (six of seven scenes, 0.19 to 0.11). These comparisons concern the shape of the profile. Its total power is not predicted where some shifts are very large: with phase correlation the predicted power is on average 72 times the observed at Butte and 50 times at Bingham Canyon, and close to it at Giza.

The conclusion is simpler than the one drawn from test V alone. The position of the shallow peak needs no property of the scene, only a running total, a detrend and errors that are roughly equal and independent. This does not identify the source of the errors, and it cannot exclude motion as one contributor, because a peak that appears whatever the input says nothing about the input.

### 5.3 The un-accumulated residual, resolved
The August 2026 pre-registration listed, as a condition that would count against the random-walk account, "a peak that survives removal of the cumulative sum". Without the running total the peak left the surface on 02-08 (3.83 cells) and at Bingham Canyon and Cairo, but stayed within two cells on 02-07 (1.88) and on the primary scene 03-08 (1.95). The condition was met on two of three Giza scenes. A follow-up test (H) that shuffled the order of the looks found the peak near the surface in only 13–16% of shuffles, which made two of three such scenes improbable (about 0.05), and version 6.3 reported an unexplained residual.

The shuffles were the wrong reference. Reordering the increments destroys the correlation that overlap puts between neighbours. Motion-free surrogates of each scene, passed through the identical procedure (an exploratory analysis made for this version), keep it. They place the un-accumulated peak within two cells in 30%, 28% and 34% of 1,000 trials for the three Giza scenes, so that two or more of three scenes do so with probability 0.23. With 32 looks and 1,024 patches the un-accumulated peak lies well below the surface in all three Giza scenes (4.0, 5.3 and 6.2 cells), so the near-surface position belongs to the 11-look bank. The residual therefore needs no source other than overlapping looks. What fails is the statement, in earlier versions, that accumulation is what creates a shallow peak: it makes the peak certain and strong, but overlap alone favours it.

### 5.4 Registration to a common reference
Registering every look to the central look avoids accumulation. A pre-registered variant of that kind (test I) could not be evaluated, because its control, a planted half-pixel shift, was not recovered in any of 24 patches on any Giza scene with either tracker. §4.2 supplies the reason: looks more than four steps apart share no spectrum, so they cannot be registered on homogeneous speckle; persistent scatterers or strong texture would be needed. That test had no scatterer screen, and its failure is a limit of the design. A reimplementation that uses a common reference [7] supports the findings on the depth scale and on the absence of discrimination between sites, not the mechanism of §5.1.

## 6. Results on real scenes

### 6.1 Test S: a calibrated decision rule
Up to version 6.3 a run counted as a detection if its contrast exceeded five times the median contrast obtained after displacing each patch's profile at random in depth, and if its peak lay deeper than two cells. The factor of five was arbitrary. For runs with 16 or more looks the ratio was also computed over the shallowest 5.5 cells only, which was not stated. Test S replaces the rule by a comparison with 499 motion-free surrogates of each scene: independent speckle given the scene's own brightness map and spectral envelope, passed through the same pipeline. Three statistics (the published ratio, the same ratio over the full depth axis, and the largest value beyond two cells relative to the median) at five look counts are combined into one p-value per scene by their standardised maximum, and corrected over seven scenes by Holm's method. P-values are computed as in [29].

*Table 6 — test S: accumulated pipeline. The ratio is that of the earlier rule (published threshold 5).*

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

**No scene at any site shows a significant excess over motion-free speckle** (Table 6, Fig. 3a), with either tracker, and with the look banks cut as in earlier versions or within the occupied band. With phase correlation the surrogates' own peak lies within two cells in at least 99% of draws. Their 95th percentile at 11 looks is 3.4–3.5. A factor of five was therefore stricter than needed at this overlap for phase correlation, and slightly too lenient for cross-correlation, for which up to 6% of motion-free draws exceed it. The highest contrast reported at Giza in earlier versions, 3.67 on 02-07, would have been nominally unusual taken alone (p = 0.04 among surrogates with the same look bank). It is not after allowance for the other statistics examined (0.24), and it falls to the surrogates' median when the empty spectrum is excluded.

![](../docs/figures/fig3_real_vs_surrogate.png)

*Figure 3 — real scenes against motion-free speckle.* Diamonds are real scenes. (a) Test S, contrast ratio at 11 looks within the occupied band; grey bars run from 1 to the 95th percentile of 499 surrogates and the dashed line is the earlier rule. (b) Test U, fixed-pair scheme, strongest value at two cells or deeper relative to the median; grey bars are the 5th to 95th percentiles of 999 surrogates. Ticks mark medians. Script: src/plot_v64_figures.py.

Two statements in earlier versions need amendment. One configuration, Butte with untapered looks, had exceeded five (5.07), which was attributed to leakage between looks and called specific to Butte. The same association between leakage and ratio is present at Giza when each scene is examined over four tapers (correlations of 0.22, 0.97 and 0.77, four points each), so it is not specific to Butte. And no decision statistic of this kind means much without the full processing chain. A five-tap filter applied to each patch, found by search, carries every input containing no scene past both parts of the earlier rule, and 98% past a 95th-percentile threshold. A confidence figure attached to a tomogram cannot be evaluated against an undisclosed pipeline, and that applies to this paper's figures as much as to others.

### 6.2 Test U: the published fixed-pair scheme
Test U implements the published description as closely as I can: a master and a slave band, each half the Doppler band wide, 0.05 of the band apart, are moved together in 32 steps; the range and azimuth shifts of 64 patches at each step form a complex series; nothing is accumulated or detrended; the series is transformed. The statistics are the strongest value at two cells or deeper relative to the median, for the stacked profile and averaged over patches, each compared with 999 surrogates.

*Table 7 — test U: fixed master–slave pair, primary configuration.*

| Scene | Stacked statistic | Surrogates, 5–95% | p (stacked; patches) | p, both statistics, Holm-adjusted | Strongest peak (cells) |
|---|---|---|---|---|---|
| Giza 03-08 (primary) | 111 | 85–135 | 0.38; 0.63 | 1.00 | 0.91 |
| Giza 02-07 | 78 | 78–146 | 0.95; 0.91 | 1.00 | 1.02 |
| Giza 02-08 | 75 | 77–139 | 0.96; 1.00 | 1.00 | 0.96 |
| Butte | **197** | 86–146 | 0.001; 0.008 | **0.014** | 1.07 |
| Komati | 153 | 79–150 | 0.044; 0.47 | 0.53 | 0.86 |
| Bingham Canyon | 117 | 83–139 | 0.30; 0.15 | 1.00 | 0.80 |
| Cairo | 75 | 94–183 | 1.00; 1.00 | 1.00 | 0.86 |

**None of the three Giza scenes shows a significant excess over motion-free speckle under the primary statistics** (Table 7, Fig. 3b). The strongest peak lies near one cell in every scene and in the surrogates (0.8–1.1 cells), because neighbouring steps of a rigidly moved pair share most of their spectrum and the noise in the series is therefore smooth. The objection that the shallow peak exists only because my earlier reconstruction accumulates the shifts is thus met: the published scheme produces its own.

Butte exceeds its surrogates, and since Butte is undermined this needs a plain statement. The excess is not a separate feature at depth. It is greatest at the two-cell limit of the statistic and lies below the surrogates' 95th percentile from three cells downward. It recurs in most of eight neighbouring crops of the scene (uncorrected p ≤ 0.05 in six; exploratory), and in none of eight around the centre of Giza 03-08. It was not found with the wider separation or, after correction, with phase correlation. The shifts at Butte are nearly twice as large as in its surrogates, so something in that scene does move or change between looks in a way that stationary speckle does not. The town has many strong persistent scatterers and the collect lasts 10.7 s. Because the excess lies at the two-cell boundary and not in a distinct deep peak, and because undermined and unmined ground nearby were not compared by rule, Butte cannot be read as a detection of the mine. Its cause is open.

**The lit faces of the pyramids.** The centre crops are poor places to look for an effect at the pyramids (§2.3). The two tests were repeated without change on nine windows, centred one third of the way up the face that each pyramid turns to the radar (Table 7b). In the fixed-pair pipeline no window shows a significant excess: the smallest p-value is 0.028, for Menkaure on 02-07, or 0.50 after correction for eighteen. **In the accumulated pipeline one window does:** Khafre on 02-08, with phase correlation, p = 0.004, or 0.036 after correction for nine. None does with cross-correlation (smallest corrected value 1.00).

This excess was followed up under rules written before the follow-up [31]. It is not a feature at depth. It comes from the banks of 11 and 16 looks, and its peak lies at 1.75 cells, where the pipeline puts its peak on any input; what is unusual is how strongly that peak is shared by the 24 patches. With 1,999 fresh surrogates the p-value is 0.0075, which would be 0.07 after the same correction. Stationary bright scatterers do not account for it (ranks 0.004 and 0.010 against the two families of test Y, only 1% of the power being in points). It does not extend across the window: the statistic reads one row of patches, and none of the eight rows that tile the window shows it (p = 0.13 to 0.93), including the two that each share half of their pixels with the original row. It is absent at Khafre on the day before (p = 0.67) and a month later (0.52), with cross-correlation (0.48) and in the fixed-pair pipeline. It is reported as unexplained and not reproduced. One such value among 27 window-and-pipeline results may be chance.

Nor were the new windows more sensitive: a motion put into the signal about the lit face of Khafre in the March scene was returned at 0.04 of its size by the accumulated pipeline with cross-correlation (0.05 about the centre of the scene), and its depth was recovered in most trials only from four pixels. About Khufu on 02-07 one pixel was enough. Test Y (§6.3) was not repeated on these windows, because its own statistics show no excess there; its two families were used in the follow-up instead.

![](../docs/figures/fig_windows.png)

*Figure 4 — where the tests looked.* Radar brightness of the three Giza scenes, near range at the top. Dashed: the scene-centre crop of tests S, U and Y. Solid: the windows of the repeat. The March crop lies on the dark side of Khafre; the 8 February crop lies on no pyramid.

*Table 7b — tests U and S on the radar-facing sides of the pyramids (999 and 499 surrogates).*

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

### 6.3 Test Y: surrogates with stationary bright scatterers
Test Y adds them. Bright points were extracted from each crop by successive subtraction of the scene's own estimated point response, and put back as ideal stationary points in speckle matched to the remainder (Y1), or with each point's own brightness in eight parts of the aperture but no motion (Y2). A full bootstrap with refitting was out of reach. The results are therefore ranks among 499 draws, conditional on the fitted scatterers, and not calibrated p-values.

*Table 8 — test Y: two-sided rank, twice the smaller tail, of the real scene among speckle, Y1 and Y2 surrogates (199, 499 and 499 draws; smallest possible value 0.004 for 499 draws). The sign tells the side: + above, − below the median.*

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

Two checks on simulated scenes bear on how far these ranks can be trusted. In 60 pseudo-scenes drawn from the family fitted to Butte, and fitted again from the beginning, upper ranks of 0.05 or less occurred in 0 to 7% of cases for the four statistics, against a nominal 5%. A check of this size, at one site, does not establish calibration for the other scenes or for ranks near 0.004. And when a common motion of one or four pixels was put into such a scene and the scene was refitted, the refit did not remove the response to it, although it may have absorbed part. At three cycles over the collect it raised the primary stacked statistic to the highest rank, as at Butte. At two cycles, where the peak falls short of the two-cell limit, it lowered the statistic to the lowest rank or near it. A slow common component, whether ground motion or an uncorrected error of focus, can therefore produce either sign, in the patch statistic as well as in the stacked one. It lowered the patch statistic at separation 0.20 in all four cases, so it does not explain the excess on 02-07. The models have a further gap: they describe bright structure as isolated points, whereas walls, pyramid faces and mine benches are extended, and their apparent centre can move as the viewing angle changes. The departures at Butte and in scene 02-08 may be of either kind. Neither has a depth. The fourth statistic of the plan, the stacked one at separation 0.20 with phase correlation, is compatible with both families in all seven scenes (ranks 0.11 to 0.98) and is left out of Table 8 for space.

### 6.4 Half-band looks (test J)
In November 2026 the accumulated pipeline was run with looks half the Doppler band wide, the reading closest to settings the first author has described in recorded interviews (known to me from machine transcripts, not verified), and, where the collect was long enough, with looks of six seconds. The prediction that no run would exceed five failed: six of 18 runs on real scenes did so (Butte 5.59 and 5.09; Giza 02-07 5.85 and 6.23; Giza 03-08 5.41; Vesuvius 5.33). All 20 runs, including two on noise, peaked between 1.62 and 1.86 cells, and the condition that would have contradicted the artifact account, a deep peak stable between look counts, was not met. An exploratory sweep then showed that the ratio rises with overlap on noise alone: at 80% overlap five noise images gave 1.5–3.1, at 95% they gave 4.0–6.8. At 90% overlap four real scenes lay above the range of the five noise images, still with their peak at the surface. The factor of five is not a usable rule at high overlap, which is one reason for test S.


### 6.5 Known shafts: the cemeteries (tests G and W)
The Western and Eastern Cemeteries contain many excavated mastabas with burial shafts, from about a metre to a few tens of metres deep. One expedition-diary page records shafts of 1.25, 2.80, 7.30 and 7.80 m in the Western Cemetery [14]; G 7000 X in the Eastern Cemetery reaches more than 27 m [15]. Beside them lies bare plateau. Test G compared cemetery tiles with plateau tiles in the same acquisition, matched for brightness; the statistic d is the standardised difference in the centroid of the depth profile. It was reported as "not distinguished" (d = −0.10 and −0.03 in the two primary scenes). The secondary scene, 02-08, crossed the rule (d = +0.30, against −0.28 between two halves of the same desert), a verdict of DIFFERS that version 6.3 marked only as excluded. Its exclusion had been fixed beforehand.

Those results carried no intervals, and their positive control shifted finished patches. Test W repeats the comparison with the same regions and tiles, replaces one random brightness matching by its expectation, resamples blocks of 6 × 6 overlapping tiles for the intervals, and adds a control in which motion (four cycles over the collect) is imposed on the whole cemetery crop before the looks are formed. Table 9 gives the results.

*Table 9 — test W: cemetery minus plateau, standardised.*

| Scene | Tracker | d | 95% interval | d with imposed motion of 1, 2, 4 and 8 px |
|---|---|---|---|---|
| 03-08 (primary; 469 matched tiles) | phase correlation | −0.02 | −0.15 to 0.10 | 0.05, 0.12, 0.07, 0.01 |
| | cross-correlation | +0.08 | −0.09 to 0.23 | 0.36, 0.70, 0.89, 0.37 |
| 02-07 (primary; 91) | phase correlation | −0.03 | −0.25 to 0.30 | 0.07, 0.13, 0.11, 0.09 |
| | cross-correlation | +0.26 | −0.03 to 0.53 | 0.63, 0.92, 1.11, 0.56 |
| 02-08 (secondary; 61) | phase correlation | +0.32 | −0.05 to 0.82 | 0.36, 0.15, −0.02, 0.26 |
| | cross-correlation | −0.26 | −0.79 to 0.15 | 0.02, 0.48, 0.90, 0.20 |

With phase correlation, the tracker of test G, motion of up to eight pixels does not move d by 0.2 in either primary scene. By the rule fixed in advance, **test G as published is insensitive to ground motion of this size and is withdrawn as evidence about the shafts.** With cross-correlation the comparison responds: imposed motion of one pixel raises d by 0.28 and 0.37 in the two primary scenes. The cemeteries themselves show no difference whose 95% interval excludes zero, in any scene or with either tracker. In the March scene, which has the most tiles, the 90% interval with cross-correlation (−0.06 to 0.21) narrowly fails the ±0.2 equivalence margin set in advance, so equivalence is not shown.

Table 9 keeps the look bank of test G, which extends into empty spectrum. Repeating it within the occupied band, a check added after the registered run, again gives no difference that excludes zero (cross-correlation: 0.07 in the March scene, 90% interval −0.06 to 0.18; 0.14 and −0.21 in the February scenes). The response to imposed motion is weaker, however: d changes by 0.20 and 0.28 at two and four pixels on 02-07 and by −0.04 at eight, and by no more than 0.17 at any amplitude on 03-08. The narrower interval on 03-08 is therefore not evidence of equivalence. The supported statement is therefore modest. Fields of known shafts produce no detectable change in the output, in a comparison that responds, at best weakly, to one or two pixels of common surface motion. A pixel is 2.5–10 mm/s of ground velocity (§4.1), so the comparison says nothing about effects at ambient level.

Tiles are 13–50 m across, far larger than a shaft, and brightness was matched but surface roughness and layover were not. An independent reimplementation reports a similar null at the cemeteries on ICEYE data [7].

### 6.6 Shape, streaks and the planted-shift floor
A shape statistic (median vertical run and number of connected components among the brightest 1% of voxels, scored against a speckle volume passed through the same pipeline) was calibrated on synthetic volumes and fixed before any Giza volume was built. Under a rule of five of eight rendering treatments, the three Giza scenes scored 0, 4 and 0. Three of the eight treatments are monotone rescalings that leave the statistic unchanged, a design flaw found after the run. On the six distinct treatments scene 02-08 scores four of six and would count as "architecture-like" by simple majority. In a pre-registered follow-up its bright blobs were no more elongated than those of noise (median elongation 26 in both; 74–82 for planted shafts). It is reported as an unexplained positive of a flawed statistic. The planted shafts in this test were painted into the finished volume and test only the statistic.

Test F asked whether streaks in the tomograms sit under tiles with poor registration or distinctive backscatter. That hypothesis was rejected: rank correlations with brightness, texture and registration quality were at most 0.16 in magnitude, as in noise.

An earlier experiment shifted whole finished looks of scene 02-07 by a known sub-pixel series. The peak moved to the planted depth from 0.2 pixel upward, which version 6.3 gave as the detection floor. By the paper's own decision rule, which also required a contrast above 8.25 on that scene, detection begins only at 0.5 pixel (contrast at 0.2 pixel: 5.40). Because the shift was applied after the looks had been formed, this describes the tracker and the inversion, not sensitivity to ground motion.

### 6.7 Invented shafts and repeated passes (tests P and R)
Two further tests concern a different analyst's work. In a public video, M. Seyfzadeh describes adjusting depth scale and filtering until a tomogram beside the Osiris Shaft at Giza showed bright patches at its three surveyed levels. His code and data are not public, so test P applied a reconstruction of the described steps to two Umbra scenes, and asked how often invented three-level shafts would match under the same freedom to tune. Invented shafts matched at all three levels in at least one of 315 configurations for 12% (same image), 15% (bare desert) and 24% (pure noise) of targets in the February scene, and for 6%, 6% and 4.5% in the March scene. The real shaft matched in none. The registered p-value of 1.0 follows from that zero count and carries no further information. The useful result is the rate for invented targets: under this much freedom, a three-level match is not evidence by itself. This does not reproduce or refute his image.

Test R asked whether the pattern of patches repeats between passes over the same ground, along 16 lines. The excess correlation of same-line over different-line pairs was +0.10 for the two passes one day apart (one-sided p = 0.014, or 0.042 after correction for three pairs), and −0.02 and −0.13 for the pairs a month apart. By its registered rule the test returned "does not repeat". That verdict is stronger than the evidence. The correlations had been seen in an earlier inconclusive test, the control needed about one pixel of repeating shift to be detected, and one of the two negative values is as extreme as the positive one. The question of repeatability is unresolved.

### 6.8 Two longer collects
Supporters of the method may object that the Umbra collects are short (1 to 5 s). A plan was therefore fixed and time-stamped for the Capella collect of 4 October 2024 and the ICEYE collect of 2 June 2025, before any look was formed on either [32]. It covers 12 windows on the lit faces of the three pyramids and 39 control windows on the ground around them.

**By its own rules the run is not confirmatory.** The two halves of the ICEYE band disagree by a median of 5.6 pixels, against a limit of 0.5, which voids that scene. False alarms on speckle reached 11% against a limit of 10%, a limit badly chosen for two statistics at 5% each. And the motion control scored full marks even without motion, so it could not fail and cannot support a null.

For the record, no window shows an excess in the fixed-pair scheme (smallest p 0.10 before correction, all 1.0 after it). The excess of the accumulated pipeline at Khafre (§6.2) does not recur in eight values from 0.13 to 0.98. No pyramid window stands above all controls. More time did not bring more departures: at a quarter, half and the whole of the Capella collect, 4, 2 and 1 of the 39 controls passed 0.05. No place stood out in both sensors. A second, independent implementation, run on other windows of the same two scenes with predictions written beforehand and compared only after both were complete, also found no excess (four primary tests, all at least 0.77 after correction). It found almost none of a motion that was put into the real window, 0.07% on Capella and 0.3% on ICEYE [35]. Both analyses found the fixed-pair statistics at Khafre on Capella unusually low, which neither had asked about.

### 6.9 Do bright spots on a pyramid move in step?
§4.5 suggests a better question. Bright spots can be followed, but they wobble between looks even when nothing moves, because each is usually several stones whose echoes interfere differently as the satellite passes (glint). In simulation six still points close together wobble by 1.4 pixels in the median and up to 4.7. Glint differs from spot to spot, whereas motion of a building is shared. The plan [33] followed the 120 brightest spots of an area around each pyramid, kept those with a stable image, removed a straight drift, and asked whether the paths of distant spots agree. All settings were chosen on the October scene. An outside check of the first draft found that paths cut off at the edge of the search range can imitate a shared motion; this was corrected before locking. The Capella collect of 16 September 2024 was then opened and tested once.

The rule returned "not in step" for the Khufu area (21 spots, r = 0.002, p = 0.42), and every check passed: a shared motion of one pixel (0.42 mm/s), put in before the looks were formed, was found in 20 of 20 cases at both 2.5 and 3.2 cycles. **The result nevertheless says nothing about the pyramid.** When the spots were marked on the image afterwards, none of the 21 lay on it. Seventeen belong to one bright triangular structure beside the road to the west. The plan had asked for the brightest spots of the area and not for spots on the pyramid, an error of mine that the outside check did not catch either. In the October scene 36 of 48 spots also lie beside the pyramid.

A look at the pyramids alone, made afterwards and exploratory, explains why. Of the 300 brightest places on each, the number stable enough to follow was 20 (Khufu), 1 (Khafre) and 4 (Menkaure) in October, and 0, 0 and 4 in September. In these two scenes the visible stone offers almost nothing that keeps its appearance during the pass. That does not show that the pyramids are still. It shows that this kind of tracking can hardly tell.


## 7. Where the published imagery's geometry comes from

This section audits published figures and materials. Sections 7.1 to 7.3 record what they contain and what the authors' own materials state, and do not depend on any reconstruction or tracker. Section 7.4 uses my reconstruction to show how such pictures can arise. No claim is made about motive.

### 7.1 The 2022 paper: a CAD model, tags and overlays
All 16 figures captioned "Tags association from tomography to 3D model" pair a three-dimensional model with a tomogram. A statistic of independent spatial detail was fixed and validated before the paper was obtained. By that statistic the model panel carries more detail than the tomogram in 15 of 16 pairs (median ratio 9.7 on the preprint, 10.5 on the journal images); in the exception, the heat map is laid over an engraving whose hatching supplies the detail. The test was weak by design, since a rendered model will usually beat a heat map on detail, and the descriptive findings carry the weight. Every tomogram panel is a colour-mapped image without axes or scale. The link to the model is a set of hand-placed labels. Four of the 16 heat maps are composited over existing drawings or photographs of the known interior. The only axis-labelled tomograms in that part of the paper are in pixels, while the model is dimensioned in metres. A reviewer of an earlier submission made the same point in the journal's published review record, noting that "none of the tomograms have meaningful axes" and asking for automated alignment and for validation on well-known targets [16].

### 7.2 The 2026 "second Sphinx" presentation
Fifty-eight slides were published with the author's permission on a third-party site [5]. The measured product is of the same kind as in 2022: four two-dimensional heat maps, none of which states a voxel size or threshold. The only metric depth axis in the set is the frequency-set label of §3.3. By the slides' own account the three-dimensional sphinx is built downstream of those maps. The pipeline slide, presented as a dialogue with an AI system, lists multi-view registration, a "Thermal-to-Visible GAN (Pix2Pix / CycleGAN)", face-landmark and face-embedding tools, facial approximation, and golden-ratio and Egyptian-canon grids. An image-to-image generative network produces plausible detail that is not in its input, and face-landmark tools are built to find faces. Facial-proportion grids are drawn on the heat maps, one of which is warped onto a photograph of the Great Sphinx. The renders carry the known form of the Great Sphinx, and the stated length of 73.0 m equals the figure commonly quoted for it. The confidence figures on the slides (78–96%) are attributed there to two AI chat systems and a neural network; the inputs and prompts of the "blind test" are not public.

### 7.3 Other published imagery, and repeated acquisitions
A 2026 post presents a "blind test" on the wreck of the *Titanic* [6], stating a "structural correlation" of 91.4% between radar data "at 3,800 meters" and optical imagery. The posted frame carries the label "In-situ Photo Overlay (tilted for alignment)" (recorded 3 September 2026). The field of a 9.6 GHz wave in seawater falls by a factor of e within two to three millimetres, so no direct return from the wreck is possible. The authors do not claim one; their argument is that vibration reaches the surface. But the surface here is the open sea, which moves and renews itself many times during a collect of seconds, and no account is given of how a vibration from 3,800 m would be read from it. Because a photograph of the wreck lies over the frame, the posted image does not show that any wreck detail comes from the radar. In §7.4 the reconstructed processing gives the same general kind of heat map over the open water of the Nile as over noise and desert.

The statement that more than 200 scans agree (C5) is not independent confirmation by itself. For the depth profile, an operator that returns the same shallow peak from every input, including inputs with no scene (§5), agrees with itself however often it is applied. Whether spatial patterns repeat between passes is a separate question. It cannot be tested on the authors' data, which are not public, and is unresolved on mine (§6.7).

### 7.4 How pictures of this kind can arise with nothing below
It is fair to ask why careful people should see shafts and faces in their output. This section shows ways in which the published kind of processing makes convincing shapes from inputs that contain nothing. It does not claim that the published pictures were made in this way: the settings are not public, and each choice below is marked in the plan as stated by the authors or assumed by me [36].

**Slices through noise.** 295 overlapping pairs of half-band looks, a number given in a public talk, were tracked at every pixel with a sliding window (an unnormalised local covariance; Appendix B) and transformed in depth. Because the window moves one pixel at a time, neighbouring values share most of their data, and pure noise takes on broad patches crossed by fine threads without any smoothing. Cut, stacked and coloured, a block of it shows bodies, layers and upright bars (Fig. 5). In this reconstruction the upright bars become tall when every depth is levelled to the same mean before display: without that step the tallest body fell from 0.60 to 0.11 of the height of the block. Whether the published figures are levelled is not disclosed. Where the bars come from is shown below.

![](../docs/figures/fig6_noise_block.png)

*Figure 5 — noise only.* Left: an upright cut through a block made from computer-generated speckle. Centre: many cuts joined into a block. Right: the brightest parts of the block, the rest removed; every depth was levelled. Nothing was put in.

The published maps were then searched for in such cuts (test N4: 120,000 from speckle, 60,000 from bare desert). The best correlations with the four "second Sphinx" maps and the section beside the Great Sphinx were 0.52 to 0.70 for speckle and 0.53 to 0.70 for desert. These are moderate, and no cut reproduces a published map in detail. The useful comparison is with 100 other noise maps, searched for in the same way: the published maps were matched better than 43 to 72 of them. They are neither harder nor easier to find in noise than noise itself. Open water of the Nile did as well (0.52 to 0.71, test N6, with equal budgets). To the eye the published maps have rounder contours than the noise maps, so the processing used here is not theirs in every respect [37].

**One stone becomes a room.** The second way was found through the failures of detector B in §4.5, whose answers lay beside the moving object at a distance set by its tracking window. Figure 6 repeats this with separate code and a normalised correlation. One bright point in noise, a single resolution cell, becomes a filled, sharp-edged rectangle if it moves: 35, 56 and 80 pixels wide for windows of 24, 48 and 72. Near the point the strongest response lay on the rim of the window in 79 of 80 images. A point at rest leaves a quieter rectangle, 0.53 to 0.75 of the median of the map, and its rim stands out less often: in 47 of 80 images, against 25 of 80 with no point. Version 6.7 gave 75 of 80 for the point at rest; most of that came from the missing normalisation of the tracker used there. A solid bright patch at rest gets bright borders as well: with the normalised correlation the distance between them grew from 23 to 38.5 pixels as the window grew from 12 to 36, and a separately written tracker of another type gave a similar growth. All this was exploratory. It gives a test that anyone with the original software can make: **if the size of a chamber changes when the tracking window changes, the chamber belongs to the processing.**

![](../docs/figures/window_normalised.png)

*Figure 6 — one bright point (cross) in noise, at rest (top) and moving by two pixels (bottom), for three widths of the tracking window.* The window is 48 pixels high throughout. Colours show strength divided by the median of the map. Normalised correlation, one image per case.

**The hot spots lie on the surface.** If bright stones make rooms, the hottest parts of a depth map should lie where the surface image has its strongest points and contrasts. This was seen first in five Giza crops and then fixed as a rule, time-stamped, and tested once on scenes that had not been downloaded [38]. Twelve Capella images were drawn by lot from the open catalogue, passing over scenes without contrast by a fixed rule (two were). They show towns, a port, lava, fields and desert, from Shanghai to Botswana. For each, the hottest 2% of the depth map was compared with the most sharply peaked tenth of the surface image. Unrelated maps would share 10%.

The rule was met in 12 of 12 scenes (p = 0.007 in each, the smallest value possible; Fig. 7). The share was 43% to 99%, median 76%. None of 20 noise images gave a false alarm, and structure planted elsewhere in noise was recognised as such in 10 of 10 images, so the answer could have been no. Images with only the brightness and spectrum of each scene, without motion or depth, predicted where the real map is hot in all twelve (rank correlation 0.16 to 0.62). The real maps showed no sign of an excess over these models. This is the first test of this project on new scenes that was specified beforehand, passed all its checks and answered the question it was built for.

![](../docs/figures/twelve_scenes.png)

*Figure 7 — twelve scenes drawn by lot.* Left of each pair: radar image of the surface, with the hottest 2% of the depth map outlined. Right: the depth map (window 64 pixels, one separation). Percentages: share of the hot spots on the most peaked tenth of the surface, median of 18 settings.

Three limits matter. Much of the headline figure is the tracking window, which spreads a strong point over a rectangle in both maps: with a 16-pixel window for the surface the share falls to 15–41% (median 24%), still p ≤ 0.05 in 11 of 12 scenes. A second tracker with other looks and depths, written by the second analyst (§6.8), gave the same result on the same scenes, 12 of 12 with medians of 71% and 58% for two windows; on twelve scenes drawn without the rule on contrast it gave 8 and 7 of 12, failing on the smoothest. The rule concerns this reconstruction, and others only as far as they track a moving window between looks. And the surface can hide as well as imitate: squares planted in five of the real scenes held between 1% and 86% of the hot spots, so a map governed by its surface does not show that nothing lies below. The check for anyone with the original software is simple: **lay the brightness image under the tomogram, and see whether the structures sit on bright stones.**

**One number becomes a shaft.** Even pure noise shows upright shafts that run through all depths. A first idea, that they are single bad readings, was tested and is wrong. The cause is simpler. Half-band looks with soft edges overlap so much that the measured shift of a pixel is one slow curve (Fig. 8a). The steering matrix is a Fourier transform, which treats the curve as if it repeated without end, and at the seam the curve jumps from its last value to its first. A jump holds every frequency, so the mismatch of one pixel is copied into every layer. The rule was fixed, time-stamped, and tested once on twelve further scenes drawn by lot, from Gibraltar and Etna to Oslo and Managua [39]. In all twelve the layer at 16 cycles had a rank correlation of 0.981 to 0.988 with the difference between last and first reading alone, and 1.8% to 2.0% of the pixels stayed among the brightest 2% in at least 8 of 15 layers. Independent layers would give almost none. All ten checks passed: a motion planted at one depth was seen at that depth and not elsewhere.

When the layers are computed more finely than one cycle, the shafts carry rungs, one per cycle (Fig. 8b), also in pure noise. This follows from the transform. It is mentioned because spirals around shafts have been described; whether there is a connection cannot be said without the original processing.

![](../docs/figures/shaft_origin.png)

*Figure 8 — how a shaft arises (Gibraltar, one of the twelve scenes).* a: shift of one pixel over 64 look pairs, repeated once; the jump is the gap between last and first reading. b: upright cut, each layer levelled. c: the gap for every pixel. d: the layer at 16 cycles.

Given a slow curve the relation is arithmetic; the test shows that series from real scenes are that slow. It holds for wide, overlapping looks and a plain Fourier transform: in further, exploratory runs it was as strong with looks of 0.7 of the band, weaker with a third, and absent with a fifth. The publications describe about half.

**The edge of the looks decides.** In exploratory runs with two trackers and three shapes of look, Hann looks gave the relation with both trackers (0.98 to 0.99 in noise and five scenes), Hamming looks a weaker one (0.76 to 0.93), and rectangular looks almost none (−0.01 to 0.46), with no shafts in noise and few in scenes. The tracker made no difference. The taper of the published looks is not disclosed (Table 1). If they were cut with hard edges, this explanation does not apply to them. A taper on the series removes the shafts in noise and in four of the twelve scenes; in the others up to 82% of their area remains, because strong points of the surface keep a place bright at all depths. Whether the published processing uses a taper is not stated in the sources I know. The check is again simple: **compare the deepest layer with the last reading minus the first, and repeat the transform with a taper.**

**Calibration on a known shaft.** Tuning until a known shaft appears is a natural way to gain confidence, and has been described for this method. In test N5 every setting and depth scale (1,800 combinations) was tried at a known shaft, Campbell's Tomb, and the best was applied unchanged at the Osiris Shaft. Osiris did not stand out from unknown places in either of two scenes (p = 0.44 and 0.99), although the same scoring found an oscillation planted in the measured shifts (0.001 and 0.003). The reason is instructive: with that freedom the median *unknown* place could also be tuned to a perfect score, in all ten images including pure noise. A match after tuning feels like a discovery and carries no information until it is tried, unchanged, somewhere else. The processing is a reconstruction and the scenes are not those of the original work.

### 7.5 What this section does not show
It does not show which tool produced which pixel, why the images were made as they were, or whether anything lies beneath the ground depicted. It shows that the recognisable geometry in the figures examined is not present in the tomograms displayed beside it, and that the authors' own figures and slides show or name other sources for it: models, drawings, photographs, templates and generative tools.

## 8. Independent work

Pomposi [8] gives a geometric argument that the single-pass cross-track baseline (about 0.6 m) implies an elevation resolution of order 285 m, and a sweep of Giza against desert that finds no target-specific discrimination. The baseline agrees with §3.2. (I privately informed the author of issues in parts of the accompanying code; I rely on the geometric argument, not on that code.) A reimplementation published in September 2026 under the name "SAR Depth, Tested" [7] uses the paper's K_z form with common-reference tracking on two ICEYE dwell acquisitions. Its author withdrew several early results and kept two that bear on this paper: a periodic, freely scaled depth axis, and monuments that are indistinguishable from desert, including at surveyed cemetery shafts. It is not peer reviewed and its data are not public. A supporter-side package [9] stated that several pieces of information needed to reproduce the method had not been published. The repositories behind [7] and [9] were no longer publicly accessible when checked on 12 November 2026, so these works are cited as they stood when read.

## 9. What is established, and what would change the conclusion

Measuring the deformation or vibration of strongly driven, coherent structures from space is an established technique [10], and sub-aperture analysis of moving targets has a sound literature, including work by the first author of the claims examined here [28]. Those methods measure the motion of the surface that reflects the radar. Nothing in this paper questions them.

The step at issue is from surface motion to structure at depth. A minimal public demonstration would change the conclusion. First, the parameters of one published Giza result are disclosed: scene identifier, number of steps, band separation, taper, tracker, and λ_s or f. Second, the shift measurement is shown to recover a known motion imposed before look formation, on the same kind of ground. Third, on a public scene containing a surveyed void, the same configuration places a peak at the surveyed depth with the scale fixed beforehand, and does not place one where there is no void. Fourth, the peak exceeds matched, motion-free surrogates, and a third party reproduces it from the published configuration. I would withdraw the conclusion on that evidence.

## 10. Limitations

The windows of tests S, U and Y in versions before this one were not placed with care (§2.3), and test Y still uses the centre crops. All scenes used for tests S to W, Y and Z had been analysed before, so these tests are follow-ups. Two attempts at confirmation on new collects under time-stamped plans did not succeed: three checks failed in the first (§6.8), and the second followed objects beside the pyramids (§6.9). Both faults were in my plans and not in the data. A confirmatory test at Giza is still missing. The two tests of §7.4 are confirmatory, but their scenes are elsewhere, and they concern the origin of shapes in my reconstruction and not what lies beneath.

The authors' settings are undisclosed. The fixed-pair pipeline is my closest reading of the published description, and conclusions about it hold for that reading: 32 steps, two look widths, two separations, two trackers. A tracker of complex amplitudes on selected persistent scatterers, or processing from raw phase history, was not tested. Either could be more sensitive on suitable targets. Neither would supply the missing depth scale (§3.1) or the missing baseline (§3.2).

The surrogates of tests S and U reproduce the brightness map and the spectral envelope of a scene, not its individual persistent scatterers. Those of test Y add them, with a point response estimated from the scene itself, and give ranks that are conditional on the fitted scatterers rather than calibrated p-values.

The motion imposed in tests T and X is common to the whole scene and sinusoidal. Real ground motion varies in space. Proposition 2 does not cover that case, and I have not tested it. Test X has no receiver noise and no range migration, so its sensitivities are those of an ideal instrument. The comparison with ambient noise in §4.1 uses a global model, not a measurement at Giza.

The cemetery comparison has few matched tiles in the February scenes and as few as eight resampling blocks in one region of the secondary scene, so its intervals are approximate there. The shape statistic is flawed (§6.6). The controls of §6.8 are flat ground and do not match the slope or masonry of a pyramid. The recreation of §7.4 uses my reconstruction with assumed settings, and its score sees broad shapes only. Tests N4 to N6 use a local covariance that is not normalised. The rectangle is shown for a box window only; the published tracker is not disclosed. The scenes of the surface test have contrasts by selection and come from one operator. The registered tests at mines and at Gran Sasso were not run. All data are X-band spotlight products, and nothing here bears on longer wavelengths.

## 11. Conclusion

The claim that a single radar pass images structures deep beneath Giza requires three things: that the ground's motion can be read from looks cut out of one image, that the motion carries information about depth, and that the depth can be expressed in metres. The third fails on the published mathematics alone, because the metre scale is an input. The first holds in part. Ideal homogeneous speckle carries no information about a motion common to the scene, and no consistent recovery from it was demonstrated in simulation. Textured ground and bright scatterers do, but a shift of one pixel corresponds to motion about three orders of magnitude above the reference level of ambient noise. The second was not observed: neither the earlier reconstruction nor the scheme described in the paper and patent showed a reproducible excess over motion-free speckle at Giza under the primary statistics. One window, at Khafre in one acquisition, shows an excess in the earlier reconstruction only. It is at the shallow depth where that pipeline always peaks, and two other acquisitions of the same face do not repeat it. A patch-level excess in one secondary statistic remains unexplained in one acquisition, without evidence of a common depth. Outside Giza, the undermined town of Butte does show a significant excess in the published scheme. It is strongest at the shallow limit of the statistic, two fitted models of stationary ground do not reproduce it, its cause is unknown, and it has no depth scale.

Shapes of this kind have ordinary explanations. In the reconstructions tested here, overlapping looks and a sliding window turn noise into patches and threads; a moving bright point takes the shape of the tracking window; the hottest parts of a map mark the strongest points and contrasts of the surface, in twelve of twelve places drawn by lot; with soft-edged looks the gap between two readings is copied into every depth and draws a shaft, in twelve of twelve further places; and enough freedom to tune will find a known shaft anywhere. None of this requires carelessness or bad faith, and all of it can be checked by the authors on their own data, by changing the window, by laying the brightness image under the tomogram, by comparing the deepest layer with the last reading minus the first, by feeding the software noise, and by moving a calibration unchanged to a second known shaft. I would welcome the results whatever they show.

This paper corrects its own earlier versions in several places. The most important is that a null from an instrument that cannot respond is not evidence of absence, and results that rested on such a null are withdrawn or reworded. The correction does not help the claims examined, since the limits of §4 apply to the fixed-pair scheme as tested here as well, and the missing depth scale of §3 applies whatever the tracker.

The recognisable shafts, chambers and faces in the published figures examined here are not in the tomograms displayed. Whether anything lies beneath the plateau is a question this method, as published, cannot answer. A disclosed configuration, tested on a surveyed void with the scale fixed beforehand, would be the way to show otherwise.

---

**Data and code availability.** All scenes are open data of Umbra, Capella Space and ICEYE; identifiers are in the repository. Code (MIT), pre-registrations, result files and figure scripts are at github.com/Hassanforeman/subsurface-sar-tomo and archived at Zenodo, 10.5281/zenodo.21065675. Ratios for the non-Giza sites at 16 or more looks in versions up to 6.3 rest on a July 2026 results document and are superseded here by test S. Figures from the 2022 article and its preprint are analysed under their CC BY 4.0 licences with attribution. Third-party slides and social-media images are analysed for the purpose of criticism and review (Copyright Act 1968 (Cth), s 41) with acknowledgement and are not redistributed.

**Conflict of interest.** No financial interest. I did not contact *Remote Sensing* or MDPI about the 2022 article and make no claim to have prompted its retraction. In 2026 I briefly explored a commercial idea for the surface-vibration front end; it is set aside, not ruled out (no product, no income, no client). I privately informed the author of [8] of issues in parts of his code (§8).

**Funding.** None.

**Use of artificial intelligence.** Anthropic's Claude was used extensively. It wrote most of the analysis code, drafted pre-registrations, results documents and this manuscript, and ran analyses under my direction; many of the commits it wrote are marked in the repository. xAI's Grok and OpenAI's ChatGPT were used as adversarial reviewers, and several corrections in this version arose from those reviews. ChatGPT also wrote the independent implementation of test X, criticised the draft rules of tests X to Z, and supplied the covariance form of Proposition 2. It also made the second analysis of §6.8 and detector B of §4.5, first noticed the effect of the tracking window, and made the second reconstruction of a solid patch mentioned in §7.4. Grok checked the plans of §6.9 and of the surface test, found the missing normalisation, and wrote a referee report on version 6.8. The plan of the leak test was not checked by an outside reader. I directed the research, made the scientific decisions and checked outputs against data and primary sources, but not every line of AI-written code was re-derived by hand; all code is public for that reason. No figure is AI-generated imagery.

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

[30] Pre-registration of tests X–Z, 22 Dec 2026: docs/PREREGISTRATION_FOLLOWUP_X_TO_Z_2026-12-22.md in the project repository.

[31] Rules for the repeat on the lit faces, 22 Dec 2026: docs/PREREGISTRATION_LIT_WINDOWS_2026-12-22.md in the project repository.


[32] Plan for the new collects, 22 Dec 2026, time-stamped: docs/PREREGISTRATION_NEW_SCENES_2026-12-22.md; results: docs/RESULTS_NEW_SCENES_2026-12-22.md.

[33] Plan for the September 2024 collect, 23 Dec 2026, time-stamped: docs/PREREGISTRATION_SEPTEMBER_2026-12-23.md; results: docs/RESULTS_SEPTEMBER_2026-12-23.md.

[34] Shared motion test, 22 Dec 2026: docs/PREREGISTRATION_SHARED_MOTION_2026-12-22.md; docs/RESULTS_SHARED_MOTION_2026-12-22.md.

[35] Comparison of the two analyses, 23 Dec 2026: docs/COMPARISON_SECOND_ANALYSIS_2026-12-23.md.

[36] Rules for the recreation, 22 Dec 2026: docs/PREREGISTRATION_RECREATION_2026-12-22.md; results: docs/RESULTS_RECREATION_N4_2026-12-22.md, N5 and N6.

[37] Line-up and tracking window, 23 Dec 2026: docs/RESULTS_LINEUP_AND_WINDOW_2026-12-23.md.

[38] Plan for the surface test, 23 Dec 2026, time-stamped: docs/PREREGISTRATION_SURFACE_2026-12-23.md; results: docs/RESULTS_SURFACE_2026-12-23.md.

[39] Plan for the leak test, 23 Dec 2026, time-stamped: docs/PREREGISTRATION_LEAK_2026-12-23.md; results: docs/RESULTS_LEAK_2026-12-23.md.

## Appendix A. Where each result comes from

Paths are in the project repository. Tests S to Z share src/lookpair.py.

| Result | Script | Result file | Plan |
|---|---|---|---|
| Single-pass geometry (§3.2) | src/kz_ladder_umbra.py | runs/kz_ladder_umbra.json | descriptive |
| Capon and MUSIC (§3.1) | src/robustness_inverters.py | docs/RESULTS_INVERTERS_2026-09-02.md | none |
| Speckle proposition: covariance check, invariance checks (§§4.2, 4.4) | src/explore_x_checks.py | runs/explore_x_checks.json; runs/explore_speckle_invariance.json; runs/explore_speckle_phase_history.json | exploratory |
| Lit faces (§6.2, Table 7b) | src/tests_lit_windows.py | runs/test_U999_giza_\*_\*.json; runs/test_S_giza_\*_\*.json; runs/test_T_giza_0308_khafre.json; runs/test_T_giza_0207_khufu.json | rules fixed before the run [31] |
| Follow-up of the excess at Khafre, 02-08 (§6.2) | src/followup_lit_khafre.py | runs/followup_lit_khafre_\*.json | addendum to [31], after the run |
| Look similarity (§4.2) | src/known_voids_umbra.py | runs/known_voids_umbra.json | descriptive |
| Tracker check (§4.3) | src/check_tracker_bias.py | docs/RESULTS_TRACKER_BIAS_2026-11-10.md | none |
| Test T (§4.3) | src/tests_s_to_w.py | runs/test_T_\*.json | [22] |
| Peak position (§5.1) | src/derive_depth_constant.py | docs/RESULTS_DEPTH_CONSTANT_2026-09-02.md | none |
| Test V (§5.2) | src/tests_s_to_w.py | runs/test_V_\*.json | [22] |
| Test X (§4.4) | src/test_x_phase_history.py | runs/test_X_\*.json | [30] |
| Test Z (§5.2) | src/tests_y_z.py | runs/test_Z_\*.json | [30] |
| Test I, common reference (§5.4) | src/common_reference.py | runs/common_reference.json | docs/PREREGISTRATION_COMMON_REFERENCE_2026-10-07.md |
| Test H, increments (§5.3) | src/increments_order_null.py | runs/increments_order_null.json; runs/followup_increments_giza_\*.json | docs/PREREGISTRATION_INCREMENTS_2026-09-27.md |
| Site ratios as published (§6.1) | src/followup_experiments.py | runs/followup_nsub_\*.json | docs/PREREGISTRATION_GIZA_2026-08-13.md (Giza) |
| Un-accumulated surrogates (§5.3) | src/explore_unaccumulated_surrogates.py | runs/explore_unaccumulated_surrogates.json | exploratory |
| Test S (§6.1) | src/tests_s_to_w.py | runs/test_S_\*.json | [22] |
| Taper and leakage (§6.1) | src/followup_experiments.py | runs/followup_leakage_giza_\*.json | none |
| Test U (§6.2) | src/tests_s_to_w.py | runs/test_U_\*.json; runs/test_U999_\*.json | [22] |
| Test Y (§6.3) | src/tests_y_z.py | runs/test_Y_\*.json; runs/test_Ycal_butte.json | [30] |
| Butte excess (§6.2) | src/explore_fixed_pair_butte.py | runs/explore_fixed_pair_\*.json | exploratory |
| Test J and overlap sweep (§6.4) | src/test_j_disclosed_config.py; src/overlap_sweep_posthoc.py | runs/test_j_\*.json; runs/overlap_sweep_posthoc_2026-11-09.json | docs/PREREGISTRATION_DISCLOSED_CONFIG_2026-11-09.md; sweep exploratory |
| Test G (§6.5) | src/known_voids_umbra.py | runs/known_voids_umbra.json | docs/PREREGISTRATION_KNOWN_VOIDS_2026-09-27.md |
| Test W (§6.5) | src/tests_s_to_w.py | runs/test_W_\*.json; runs/test_Wocc_\*.json | [22] |
| Shape (§6.6) | src/shape_metric_giza.py | runs/shape_metric_giza.json | docs/PREREGISTRATION_MINES_AND_GRANSASSO.md §C |
| Test F, streaks (§6.6) | src/streak_surface.py | runs/streak_surface.json | docs/PREREGISTRATION_STREAKS_2026-09-27.md |
| Planted-shift floor (§6.6) | src/experiment_e12_planted.py | runs/e12_planted_giza_2023-02-07_UMBRA-05_tone.json | docs/PREREGISTRATION_GIZA_2026-08-13.md |
| Test P (§6.7) | src/test_p_fake_targets.py | runs/test_p_02-07.json; runs/test_p_03-08.json | docs/PREREGISTRATION_FAKE_TARGETS_2026-11-12.md |
| Test R (§6.7) | src/test_r_repeat_pass.py | runs/test_r_giza.json | docs/PREREGISTRATION_REPEAT_PASS_R_2026-11-12.md |
| Filter attack (§6.1) | src/guard_attack.py; src/guard_confirm.py | runs/guard_attack_confirm.json | none |
| Shared motion (§4.5) | src/shared_motion_test.py; src/shared_motion_detector.py | docs/RESULTS_SHARED_MOTION_2026-12-22.md | [34] |
| New collects (§6.8) | src/tests_new_scenes.py | runs/new/\*.json | [32] |
| Bright spots in step (§6.9) | src/tests_september.py; src/fetch_september.py | runs/september/\*.json | [33] |
| Recreation, tests N4, N5, N6 (§7.4) | src/test_n4_slices.py; src/test_n5_known.py | docs/RESULTS_RECREATION_\*.md | [36] |
| Tracking window (§7.4) | src/test_window_edges.py; src/check_solid_square.py | runs/window_edges.json; runs/window_edges_ncc.json; runs/check_solid_square.json | exploratory |
| Hot spots and surface (§7.4) | src/tests_surface.py; src/fetch_surface.py | runs/surface_locked/\*.json | [38] |
| Origin of shafts (§7.4) | src/tests_leak.py; src/explore_leak.py; src/explore_leak_robust.py; src/explore_leak_taper.py; src/explore_glitch.py | runs/leak_locked/\*.json | [39] |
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
| Shape statistic | 8 treatments, rule 5 of 8 | three treatments are identical by construction (§6.6) |
| Test G | two desert controls, three scenes | one desert box contained a building and was dropped; 02-08 was made secondary for a geolocation error. Both were decided from amplitude images before any tomogram was made |
| Test J | no run above 5 | six of 18 runs on real scenes exceeded 5 (§6.4) |
| Test P | hit threshold at the 90th percentile | changed to the 75th after the synthetic self-test failed, before any real data were read |
| Test R | blinded comparison | the pass-to-pass correlations were already known from an inconclusive earlier test (Q) |
| Prior exposure | none | whole-scene Giza depth slices were viewed in August, before test G and the shape statistic were registered |
| Tests S–W | as in [22] | test U was registered with 199 surrogates, with which no result could have reached significance after correction, and scanned one half of the spectrum of a complex series; both were corrected after the registered run had been read, and both sets of results are filed. Test V also computes the un-accumulated peak without the leading zero of the series. Test W was repeated within the occupied band. The surrogate check of §5.3 is exploratory |
| Tests X–Z | as in [30] | test X was repeated with the image's quadratic phase removed, after its registered run had failed the agreement rule in the February geometry; both runs are filed, and Table 5 is from the second. The checks of the speckle proposition were added after the run |
| New collects | confirmatory | three checks failed; reported as not confirmatory (§6.8) |
| Bright spots, September 2024 | spots on the Khufu face | the plan did not require spots to lie on the pyramid, and none did (§6.9) |
| Recreation, tests N4, N5 and N6 | normalised correlation at every pixel | the code computed an unnormalised local covariance; all comparisons within these tests used the same tracker, and the window check was repeated with a normalised one (§7.4) |
| Recreation, tests N and N3 | full searches | stopped early because their maps were too smooth; replaced by N4 before its search; not reported as complete |

Eight predictions for Giza were committed in August 2026. On the primary scene (03-08) five were met: every run surface-pinned; no ratio above 5; raw contrast between 3 and 5 at 11 looks; raw contrast of order 100 at 128 looks (62, a lenient reading); and agreement of peak position between scenes to about 0.1 cell. Two were partly missed. The peak lay between 1.6 and 1.8 cells at only four of eight look counts, and the un-accumulated peak did not leave the surface. One, the geometry sweep, was not run. On 02-07, four were met, one was missed (raw contrast 6.06) and two were partly missed.

## Appendix C. What changed

**From version 6.8.** Added: a second time-stamped test on twelve further scenes, which explains upright shafts in the reconstruction (§7.4, Fig. 8). Corrected or tightened after a referee report: the headline of the surface test is given with its small-window value, Figure 6 uses a normalised tracker, the line-up with one judge is removed (it stays in the repository [37]), and the sentence on the *Titanic* image says only what the image shows. Changes between earlier versions are in docs/PAPER_CHANGELOG.md. The conclusions on the depth scale, the Umbra scenes and the published imagery are unchanged.
