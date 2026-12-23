# No Reproducible Evidence for Deep Subsurface Structures Beneath the Giza Plateau: A Reproduction of Single-Pass SAR Doppler Micro-Motion Tomography, and an Audit of Its Published Imagery

**Hassan Foreman** — independent researcher\
Preprint v7.4, 23 December 2026. Supersedes v6.3 (9 November 2026) and earlier versions. Under review at PCI Archaeology (#1130), which received an earlier version; not yet peer reviewed.\
Code, data identifiers, pre-registrations and result files: <https://github.com/Hassanforeman/subsurface-sar-tomo> (Zenodo DOI 10.5281/zenodo.21065675). Sections, tables and figures marked S are in the Supplement.

---

## Abstract

Between 2022 and 2026 F. Biondi and C. Malanga reported that Doppler "micro-motion tomography" of single spaceborne radar images reveals structures hundreds of metres beneath the Giza plateau. The 2022 article was retracted in August 2026. This paper asks four questions about the method.

*Does the published mathematics give a depth?* No. The published steering equation fixes depth only relative to an assumed sound wavelength, which a single pass does not measure. Changing the assumption rescales the axis and alters no pixel, whatever the spacing of the baselines. With regular spacing the operator is a discrete Fourier transform.

*Can looks cut from one image carry the motion of the ground?* Poorly. A motion common to ideal homogeneous speckle cannot be detected from one acquisition by any estimator. Textured ground and bright scatterers do transmit motion, but one pixel corresponds to 2.5–10 mm/s of ground velocity, against a few micrometres per second in a global model of ambient noise.

*Do free data show an effect at Giza?* Not a reproducible one. Two reconstructions, one of them the fixed master–slave pair of the paper and patent, were compared with motion-free speckle on three acquisitions of Giza and four other sites. In the published scheme no Giza window shows a significant excess under the primary statistics. In the older reconstruction, tested on three scene centres and nine windows on lit pyramid faces, one window at Khafre did (p = 0.036, corrected for the nine). A repeat with four times as many surrogates gave about 0.07. The excess lies at the shallow depth where that pipeline also peaks on motion-free speckle, and two other passes do not show it. The undermined town of Butte does show an excess in the published scheme, in one of two statistics; its cause is not identified and it has no depth scale. Two attempts at confirmation on new Giza collects did not succeed, for faults in my plans.

*How can such pictures arise with nothing below?* Two rules were fixed and time-stamped before their scenes were downloaded, and each was tested once on twelve images of other places drawn by lot. In twelve scenes that met a contrast criterion fixed beforehand, the hottest spots of the depth map lay on the most sharply peaked tenth of the surface image (median 76% when both are measured in the same window; 24% with a 16-pixel surface window, still significant in eleven of twelve; 10% by chance). In twelve further scenes, drawn without that criterion, the deepest layer followed one number per place, the mismatch between the last and the first reading of the measured shift (rank correlation 0.98 or more). With the half-band Hann looks used here this mismatch leaks into every depth and draws upright shafts, in real scenes as in pure noise. How much depends on the shape of the looks: other shapes that fade gently to almost nothing act alike, while rectangular looks leave no shafts in noise. Six of the twelve scenes keep some even then, which is consistent with strong points of the surface. The shape of the published looks is not disclosed.

Independently of any reconstruction, the tomograms displayed in the published figures examined do not by themselves show the detailed geometry presented beside them; the authors' figures and slides show or name other sources, including CAD models, photographs and generative tools. The results do not show that nothing lies beneath Giza. They show that this method, as published and as reconstructed here, provides no evidence that anything does.

**Keywords:** synthetic aperture radar; Doppler tomography; micro-motion; sub-aperture; reproducibility; null result; Giza; image provenance.

---

## 1. The claims under examination

The claims are stated here as fairly as I can from the 2022 paper [1], the patent application WO2024008365A1 [3], which is the fullest public method disclosure, and the presentations of 2025–2026 [4, 5]. The argument has five parts. (C1) Microwaves do not penetrate rock, but ambient seismic energy makes the ground vibrate, and the subsurface becomes observable through the motion of the surface. (C2) Splitting the azimuth (Doppler) spectrum of one SAR image into sub-apertures, and tracking sub-pixel shifts between them, recovers that vibration field. (C3) A steering matrix A(K_z, z) focuses the shifts in depth, giving tomograms with depth resolution δz = λR/2A, where λ = v/f is a seismic wavelength. (C4) At Giza the method shows paired shafts to about 648 m, spiral structures, large chambers and, in 2026, a buried second Sphinx; elsewhere it is said to image the Gran Sasso laboratory at about 1.4 km. (C5) More than 200 acquisitions from four operators return the same structures, which is offered as independent confirmation. The 2022 article was retracted on 10 August 2026. The notice cites serious methodological flaws and statistical errors without itemising them, and the authors disagreed with the retraction [1, 11].

Two standards apply throughout. A result counts as a detection only if it exceeds what the same pipeline returns from an input with no motion and no depth information, survives controls fixed in advance, and corresponds to independent ground truth. And a null counts against a claim only as far as the instrument that produced it could have seen the effect.

The answers have different strengths. The depth scale (§3) can be settled without any data. The answers about motion and about real scenes (§§4–6) hold for the reconstructions tested. The audit of the published images (§§7.1–7.3) rests on the authors' own materials. How shapes arise (§§7.4–7.7) is shown for my reconstruction.

## 2. Disclosed method, reconstructions and data

**Terms.** *Range* is distance along the line of sight of the radar, *azimuth* the direction of flight. In a spotlight collect the radar watches one place for several seconds. Splitting the azimuth (Doppler) spectrum of the image into overlapping bands gives *looks*, images from slightly different parts of the collect. *Speckle* is the grain that many unresolved scatterers make in each pixel. *Glint* is an apparent shift of a bright spot as its unresolved reflectors interfere differently at another angle. A *taper* fades a series or a band to zero at both ends.

### 2.1 What is disclosed, and how it was read
The 2022 paper (its §3.1 and equations 4–5 and 20–24) and the patent (Fig. 0.5, blocks 1–11) describe the following chain. The two-dimensional spectrum of the complex image is divided into a *master* and a *slave* band a fixed distance apart, the master covering about half of the Doppler band. The pair is moved rigidly across the spectrum in N_D steps. At each step the slave is co-registered to the master, the range and azimuth shifts form one complex number, and the N_D numbers form the vector Y. A steering matrix, described in the patent as the best approximation of a digital Fourier transform, focuses Y in depth. The number of steps, the band separation, the taper, the tracker and the sound wavelength used at Giza are not disclosed.

Two reconstructions are tested (Table 1). The *fixed-pair pipeline* is the closest reading I can make of the published description. The *accumulated pipeline*, the only one used up to version 6.3 of this paper, registers each look to the previous one and adds the shifts into a trajectory. The patent and the paper mention no such running total; earlier versions wrongly called it a reading "where the patent is silent".

*Table 1 — the published chain and the two reconstructions.*

| Step | Published description [1, 3] | Accumulated pipeline | Fixed-pair pipeline |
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
All scenes are free, openly licensed X-band spotlight products (Umbra, Capella and ICEYE open data) [12]. The main tests use three Umbra acquisitions of Giza: 2023-02-07 (UMBRA-05), 2023-02-08 (UMBRA-04) and 2023-03-08 (UMBRA-04), the last being the pre-registered primary. The first site tests used the 512 × 512-pixel centre crop of each scene. Only the February 7 crop contains a pyramid face turned to the radar; the March crop lies on the dark side of Khafre, and the February 8 crop on no pyramid, because that product's coordinates are displaced by several hundred metres. The tests were therefore repeated on the radar-facing side of each of the three pyramids in all three scenes, with windows and rules fixed before the run (§6.2; Fig. S1) [31].

The comparison sites are Butte, Montana, with densely mapped underground workings [13]; the Bingham Canyon mine, Utah; Komati power station, South Africa; central Cairo (Capella, 35 s collect); and Mount Vesuvius, one of the authors' own published sites [2]. Bingham Canyon is not free of voids and serves only as a site where no buried target has been claimed at the location of the crop. Three further collects of Giza, new to this project, are used in §6.4: Capella-13 of 4 October 2024 (33 s) and 16 September 2024 (32 s), and ICEYE-X50 of 2 June 2025 (18 s). The twenty-four scenes of §§7.5 and 7.6 are Capella images of other places.

Complex SAR products are usually delivered with a zero-padded spectrum. In the seven scenes of the main tests the azimuth spectrum is occupied over only 78–83% of the grid. Look banks used up to version 6.3 were cut across the full grid, so their outermost looks were partly empty. Sections 5 and 6 use the occupied band.

### 2.4 Status of each analysis
From August 2026 each Giza test was specified in a document committed to the public repository before it was run. The time-stamps are git commit times, which the author controls; no external registry was used. The plans for the new Giza collects [32, 33], the surface test [38] and the shaft test [39] were in addition time-stamped by an outside service before their data were analysed. Table 3 groups the analyses. Table S7 lists every deviation from a plan, and Table S6 gives the script and result file behind every number.

*Table 3 — evidential status.*

| Status | Analyses |
|---|---|
| Specified and time-stamped before the scenes were downloaded; all checks passed | hot spots and surface (§7.5); origin of shafts (§7.6). Twelve scenes each, none at Giza |
| Specified before the data were analysed for that purpose | Giza site tests, original rule (S4); cemeteries, test G (S8); image audits (§§7.1–7.3); invented shafts, test P (S10) |
| Pre-specified follow-ups on data already analysed, by an author who knew the earlier results | tests S, U, V, W, Y and Z, and their repeat on the lit faces (§§5–6); tests H, I, J and R (S3, S7, S10); test T (§4.3) |
| Specified and time-stamped, but not confirmatory | new Giza collects: checks failed (S11), or the spots followed were not on a pyramid (S12) |
| Pre-specified, on simulated data, noise, desert or water | test X (§4.4); blind test (§4.5); recreation, tests N4 to N6 (§§7.4, 7.7) |
| Descriptive or exploratory | geometry (§3.2); simulated pyramid and simulated surfaces (S14); non-Giza runs before August 2026; overlap sweep (S7); tracking window (§7.4); effect of the shape of the looks (§7.6) |

## 3. The depth axis is a label

This section does not depend on how the looks are tracked. It concerns only the published steering operator and the geometry of a single pass.

### 3.1 The operator is a Fourier transform of a short record
The patent states that the steering matrix "represents the best approximation of a matrix operator performing the Digital Fourier Transform (DFT) of Y" [3]. A tomogram is therefore the power spectrum of a short series of shifts, and "depth" is the number of cycles per record. The implementation used here agrees with direct evaluation of the transform to one part in 10¹⁵.

Two consequences follow. The first concerns resolution. A series of N = 11 values supports 11 numbers, whatever the number of depths plotted. The 300 depth bins of a typical profile come from a steering matrix whose effective rank, (Σσ²)²/Σσ⁴ over its singular values σ, is 6.0; a degree-2 detrend leaves eight degrees of freedom. Neighbouring depths in such an image are interpolation, not information. Applying Capon or MUSIC to the same trajectories leaves the strongest peak in the same shallow region (1.75 and 1.99 cells, against 1.75 for the plain transform).

The second concerns scale. Write the published wavenumber as K_z = 4πB/(λ_s r sin θ). 

> **Proposition 1 (depth scale).** *Let the k-th element of the steering vector be exp(i4πB_kz/(λ_s r_k sin θ_k)), for any baselines B_k, ranges r_k and angles θ_k. Then A(az, aλ_s) = A(z, λ_s) for every a > 0. Two analyses of the same data that assume wavelengths λ_s and aλ_s give tomograms that are identical except that every depth is multiplied by a.*

The proof is that z and λ_s enter only as the ratio z/λ_s. Uniform spacing is not needed, and the result holds for Capon, MUSIC or any other estimator that sees depth only through A. No quantity computed from the tomogram can tell one choice from another. **Depth is proportional to a number the analyst supplies**, and the acquisition does not measure that number. The ambiguity would be broken by an independent constraint on the wavelength, such as a measured frequency together with a measured velocity at the site, or by a reflector at a known depth. Neither is reported in the publications.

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

If B is read as the true cross-track displacement, which is the quantity that gives elevation resolution in SAR tomography, it amounts to less than a metre in the February passes. It also does not form a ladder. Relative to mid-aperture the cross-track displacement is quadratic in time, because the orbit curves. It falls to zero at mid-aperture and rises again, so looks placed symmetrically about the centre share the same baseline to within about a millimetre. A cross-track span of this order agrees with the baseline of about 0.6 m found by Pomposi [8]. Under this reading the axis has no useful depth resolution.

Neither reading therefore turns the axis into a measurement. Under the first, depth is a Fourier bin with a free scale. Under the second, there is no usable baseline.

### 3.3 The investigation frequency is not in the data
The patent sets depth at an investigation frequency near 22 kHz. In the published equations it enters only through the wavelength λ = v/f, which converts the Fourier coordinate into metres and is not measured by the looks (δz = vR/2Af). The look sequence itself samples the scene a few times per second: its centres are 0.08–0.34 s apart in the products used here, so ground motion faster than a few hertz cannot be followed from look to look. Figure 1 shows one tomogram labelled with three frequencies.

![](../docs/figures/fig1_depth_label.png)

*Figure 1 — one tomogram, three labels.* The same Butte tomogram (Umbra, 2024-03-07; 24 patches; 256 looks; each patch divided by its maximum) with an assumed frequency of 22,000, 1,000 and 50 Hz, for which δz = 2.1, 46 and 930 m (v = 6,000 m/s). The numbers and colours are identical in the three panels. The dashed line marks the strongest depth of the mean profile, 1.88 cells down, which reads as 4 m, 90 m or 1,700 m. Only the first 12 cells are shown. Script: src/plot_depth_label.py.

Passive seismology does obtain depth from ambient vibration, but each established route needs something a single SAR pass lacks. Surface-wave methods [17–19] measure phase velocity against frequency across an array of sensors and invert that curve. The H/V spectral ratio [20] gives a resonance frequency, which becomes a depth only with an independently known shear-wave velocity, and guidelines call for minutes of recording [21]. A spotlight pass provides seconds of data and no measured velocity, so none of these routes supplies the missing scale.

## 4. What looks from one image can carry

C2 requires that shifts between looks report the motion of the ground. This section asks how much ground motion is needed to produce a shift, and whether the shift can be read at all.

### 4.1 From pixels to ground velocity
A scatterer moving towards the radar at velocity v_r is displaced in azimuth by (R/V)v_r, where R is slant range and V the effective radar velocity, approximated here by platform speed (within about 10% in low Earth orbit) [24]. A constant velocity displaces every look alike, so a shift *between* looks reports a change of velocity. From the orbit data R/V is 82.7, 77.0 and 82.7 s for the three Giza scenes, and a shift of one pixel between looks corresponds to a change of 10.0, 10.4 and 2.5 mm/s in line-of-sight velocity. Peterson's high-noise model, the conventional upper envelope of ambient ground noise [25], integrates to about 4 µm/s r.m.s. (vertical) between 0.05 and 10 Hz. Even before projection onto the line of sight, motion at that level would shift a scatterer by about 0.0004 pixel in the February scenes and 0.0016 pixel in the March scene. Giza lies beside a city and may be noisier than the model, and strongly driven structures such as bridges move far more; but even a tracker accurate to a tenth of a pixel would be too coarse by a factor of 60 to 250.

### 4.2 Overlapping looks share data, not observations
On ground without dominant scatterers the image is speckle, and there is a general reason why motion is hard to see in it.

> **Proposition 2 (invariance of speckle).** *Let s be the complex phase-history samples of the ground at rest, a zero-mean circular Gaussian vector with covariance C, and let a motion common to the ground multiply sample k by exp(iφ_k). If the matrix D = diag(exp(iφ_k)) satisfies DCDᴴ = C, then every set of looks, and every quantity computed from them, has the same distribution with and without the motion. Any test for the motion based on that acquisition detects it no more often than it raises a false alarm.*

The proof is one line: Ds is again circular Gaussian, with covariance DCDᴴ = C. The condition holds for every motion when samples at different slow times are uncorrelated. Homogeneous ground approaches that only as an ideal, because a finite scene leaves neighbouring pulses correlated (in the simulated geometries of §4.4 the entries off the diagonal hold 48% of the norm of C). What matters is how far the motion moves the image compared with the illuminated ground: for a crop of 512 pixels and motions of 1–8 pixels the relative change ‖DCDᴴ − C‖/‖C‖ is 0.02–0.13. The result covers every tracker and every use of the complex data. It fails where brightness varies from place to place, where scatterers persist, at the edge of a crop, and where the motion is not common. What a pipeline can recover of common motion comes from these departures, chiefly texture and bright scatterers, and not from ideal speckle.

The behaviour of overlapping looks is an instance of this. Two adjacent looks at 80% overlap contain four-fifths of the same spectrum. Speckle formed from different parts of the spectrum is uncorrelated, so the only thing that correlates between the two looks is the part they have in common, and that part is the same data in both. Whatever the ground did while it was collected, it did identically in the two copies, and the correlation peak stays at zero shift. Ouchi and Wang derived this for overlapping sub-apertures over the sea, one of the fastest-moving surfaces imaged by SAR: the correlation of speckle between looks is set by the weighting function of the looks and does not depend on the coherence time of the surface [26]. Increasing the overlap makes the registration look better and the comparison emptier; removing it leaves nothing to register. In the three Giza scenes adjacent looks have magnitude correlations of 0.58–0.71, close to the 0.55–0.61 of synthetic speckle, and looks that share no spectrum fall to 0.06–0.18.

### 4.3 Test T: motion imposed before the looks are formed
Test T imposes a common azimuth displacement, A sin(2πcu) over the collect, on the complex signal before any look is formed. It was applied to pure speckle, to point scatterers in weak speckle and to crops of two Giza scenes, with both pipelines and both trackers. The gain is the slope of the measured series on the series that an ideal tracker would report from the same looks (Fig. 2; details in S1).

![](../docs/figures/fig2_transfer.png)

*Figure 2 — test T: share of an imposed motion that each tracker returns.* An azimuth motion was imposed on the complex signal before the looks were formed. Points are medians and bars the full range over motions of 1–4 cycles and amplitudes of 1, 2 and 4 pixels. (a) Accumulated pipeline, 11 looks. (b, c) Fixed pair of half-band looks, separated by 0.05 and 0.20 of the band. An ideal tracker returns 1.

**On speckle no scheme returns the motion.** With either tracker, in the accumulated pipeline and in the fixed pair at separation 0.05, the gain stays within ±0.02 of zero for every motion of one to eight pixels that the looks could resolve. On bright points the choice of tracker matters: cross-correlation returns 0.70 to 0.98 of the motion, phase correlation 0.03 to 0.14. The Giza crops lie in between. Cross-correlation returns 0.05 and 0.13 of the motion in the accumulated pipeline, and 0.33 and 0.54 in the fixed pair at separation 0.20; phase correlation returns a median of at most 0.022.

It follows that null results of the accumulated pipeline with phase correlation must be read as "the procedure did not reliably recover ground motion that was put in", and not as "nothing moved". With cross-correlation the depth of an imposed motion is recovered from one pixel on 02-07 and from two on 03-08, which is still 5–10 mm/s of coherent ground velocity.

One further limit is independent of the tracker. A look averages the motion over its own duration. Half-band looks with a Hann taper pass 0.91 of the amplitude of a motion with one cycle per collect, 0.17 at four cycles and less than 0.5% beyond six. **With the taper used here, and as far as a look reports the mean position of a scatterer during the look, a fixed pair of half-band looks therefore reduces any signal at more than about three resolution cells to below 1% of its amplitude.** A strong enough motion on a clean enough target would survive this, and a different taper would change the figure. At the 3.71 m resolution stated in the preprint, three cells are 11 m.

### 4.4 Test X: the same question from the radar phase history
Test X starts from the echoes. The phase history of scatterers moving along the line of sight is generated with the wavelength, ranges, speeds, collect times and pixel spacings of the 02-07 and 03-08 scenes, focused with the filter for ground at rest, and passed to the unchanged looks and trackers. The rules were fixed before the run [30]. The simulation is one-dimensional and leaves out receiver noise and range migration.

*Table 5 — test X: share of the motion returned (median of 16 conditions: 1–4 cycles, 1 and 4 pixels, two geometries; 512 patches each, 128 for one point).*

| Ground | Accumulated: NCC | phase corr. | Pair 0.05: NCC | phase corr. | Pair 0.20: NCC | phase corr. |
|---|---|---|---|---|---|---|
| One point per patch | 1.02 | 0.68 | 1.00 | 0.39 | 1.03 | −1.21 |
| Sparse points, weak clutter | 0.83 | 0.04 | 0.93 | 0.06 | 1.00 | 0.05 |
| Sparse points, strong clutter | 0.09 | 0.00 | 0.05 | 0.00 | 0.50 | 0.02 |
| Textured speckle | 0.17 | 0.00 | 0.08 | 0.01 | 0.42 | 0.01 |
| Homogeneous speckle | 0.00 | 0.00 | 0.00 | 0.00 | 0.05 | 0.00 |

*NCC: normalised cross-correlation. Phase correlation on isolated points jumps between peaks, and its gain there has no useful meaning. The kinds of ground are defined in S2.*

The registered run failed its overall agreement rule against test T, because of a quadratic phase in the simulated February images that the real products do not have. Table 5 is from a second run with that phase removed, a correction made after the first had been read; both are filed and described in S2. Three results follow. Homogeneous speckle returns no systematic motion, in line with Proposition 2. Isolated bright scatterers are not required: texture alone lets cross-correlation return about a sixth of the motion in the accumulated pipeline and two-fifths at separation 0.20. And phase correlation returns less than 0.07 on every ground except isolated points. An independent implementation, written from the physics without sight of this code, gave the same cross-correlation gains to within 0.02 for points, and values within 0.03 of zero for speckle in the first two schemes.

At 4 µm/s, the reference level of §4.1, no scheme placed the peak at the proper depth more often than it did for ground at rest. Vibration at 10, 30 and 100 Hz, with peak velocities up to 0.1 m/s, left the shifts at their level for ground at rest, because each look averages over many cycles of it. The rates at which the publications place the seismic signal are far beyond what the look sequence can follow (§3.3).

### 4.5 A blind test: which kind of ground gives its motion away?
A stricter question is whether a detector that is told nothing can find a motion. A set of 144 images (256 × 256 pixels, half on speckle, half on real ground) was made with rules fixed beforehand [34]. In some a bright point moved, in some the bare ground moved, in some nothing did. Two detectors, written separately, were frozen, and both sets of answers were fixed before the key was opened.

*Table 6 — blind test: images in which the moving object was found, of 16 (false alarms: of 32).*

| What moved | A: follows bright points | B: tracks a window at every pixel of the central area |
|---|---|---|
| Bright point, 2 px, 2.5 cycles | 15 | 0 |
| Bright point, 2 px, 3.2 cycles | 14 | 0 |
| Bright point, 2 px, 6 cycles | 0 | 0 |
| Bright point, 0.4 px, 3.2 cycles | 2 | 0 |
| Bright point, 0.4 px in range, 3.2 cycles | 11 | 0 |
| Bare ground, 2 px, 2.5 and 3.2 cycles (32 images) | 0 | 0 |
| Nothing: false alarms (32 images) | 3 | 8 |

Slow motion of a pixel or two can thus be read blind from one image where a bright, point-like object carries it. On the Capella scene of October 2024 two pixels are 0.8 mm/s. At six cycles neither detector recovered it, as the transfer function of §4.3 leads one to expect, and from bare ground neither detector recovered anything. Detector B, the kind that makes a map, searched only rows and columns 80 to 176, so some targets lay outside its reach; but it also placed none of the 47 bright points inside that area within 12 pixels, and it exceeded the limit for false alarms. Its strongest responses often lay near the edge of its tracking window, a pattern that is taken up in §7.4. Detector A was designed with knowledge of the kinds of target in the set, so the comparison between the two favours it.

## 5. Where the shallow peak comes from

Every run of the accumulated pipeline at 11 looks, on every scene and in every version of this paper, has its strongest peak 1.5–1.9 resolution cells below the surface. Inputs without motion or depth information place it there.

A running total of independent errors is a random walk, whose power lies at low frequency. Removing a fitted polynomial takes out the lowest part, and what remains peaks just above it. The expected tomogram is a quadratic form,

  E[P(z)] = f(z)ᴴ H M C Mᵀ Hᴴ f(z),  f(z)_k = exp(+iK_k z),

where C is the covariance of the trajectory, M removes a polynomial of degree 2 and H forms the analytic signal. For independent, equal errors C_ij = min(i, j), up to a scale and a constant that the detrend removes; the shape of the profile then has no free parameter, and its peak lies at 1.705 cells for 11 looks, 1.691 for 16, 1.682 for 32 and 1.680 from 128 looks upward. With a detrend of degree 0 or 4 it lies at 0.87 or 2.47 cells. No satellite data enter this calculation.

Real scenes behave this way (test Z, S3). With each of four quadrants predicted from the other three, **independent, equal errors, a model with no quantity taken from the scene, place the peak within 0.11 cell of the observed one in all seven scenes** (phase correlation, 11 looks). The covariance measured in the scene does no better. The position of the shallow peak needs only a running total, a detrend and errors that are roughly equal and independent. This does not identify the source of the errors, and it cannot exclude motion as one contributor, because a peak that appears without any motion cannot show whether there was some.

An earlier condition that would have counted against this account, a peak that survives removal of the running total, was met on two of three Giza scenes. Motion-free surrogates passed through the same procedure do the same in about 30% of trials, so two or more of three scenes do so with probability 0.23. Overlap between looks alone favours a shallow peak; accumulation makes it certain and strong (S3).

## 6. Results on real scenes

### 6.1 Test S: the accumulated pipeline
Test S compares each scene with 499 motion-free surrogates: independent speckle given the scene's own brightness map and spectral envelope, passed through the same pipeline [22]. Three statistics at five look counts are combined into one p-value per scene by their standardised maximum, and corrected over seven scenes by Holm's method. P-values are computed as in [29]. The ratio in Table 7 is that of the rule used up to version 6.3, which called a contrast above five a detection; S4 explains why that rule was replaced.

*Table 7 — test S: accumulated pipeline.*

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

**No scene at any site shows a significant excess over motion-free speckle** (Table 7, Fig. 3a), with either tracker, and with the look banks cut as in earlier versions or within the occupied band.

![](../docs/figures/fig3_real_vs_surrogate.png)

*Figure 3 — real scenes against motion-free speckle.* Diamonds are real scenes. (a) Test S, contrast ratio at 11 looks within the occupied band; grey bars run from 1 to the 95th percentile of 499 surrogates and the dashed line is the earlier rule. (b) Test U, fixed-pair scheme, strongest value at two cells or deeper relative to the median; grey bars are the 5th to 95th percentiles of 999 surrogates. Ticks mark medians. Script: src/plot_v64_figures.py.

### 6.2 Test U: the published fixed-pair scheme
Test U implements the published description as closely as I can: a master and a slave band, each half the Doppler band wide, 0.05 of the band apart, are moved together in 32 steps; the range and azimuth shifts of 64 patches at each step form a complex series; nothing is accumulated or detrended; the series is transformed. The statistics are the strongest value at two cells or deeper relative to the median, for the stacked profile and averaged over patches, each compared with 999 surrogates.

*Table 8 — test U: fixed master–slave pair, primary configuration.*

| Scene | Stacked statistic | Surrogates, 5–95% | p (stacked; patches) | Smaller Holm-adjusted p of the two | Strongest peak (cells) |
|---|---|---|---|---|---|
| Giza 03-08 (primary) | 111 | 85–135 | 0.38; 0.63 | 1.00 | 0.91 |
| Giza 02-07 | 78 | 78–146 | 0.95; 0.91 | 1.00 | 1.02 |
| Giza 02-08 | 75 | 77–139 | 0.96; 1.00 | 1.00 | 0.96 |
| Butte | **197** | 86–146 | 0.001; 0.008 | **0.014** | 1.07 |
| Komati | 153 | 79–150 | 0.044; 0.47 | 0.53 | 0.86 |
| Bingham Canyon | 117 | 83–139 | 0.30; 0.15 | 1.00 | 0.80 |
| Cairo | 75 | 94–183 | 1.00; 1.00 | 1.00 | 0.86 |

*Holm adjustment over the fourteen p-values.*

**None of the three Giza scenes shows a significant excess over motion-free speckle under the primary statistics** (Table 8, Fig. 3b). The strongest peak lies near one cell in every scene and in the surrogates, because neighbouring steps of a rigidly moved pair share most of their spectrum. The published scheme thus produces a shallow peak of its own, without any running total.

**Butte exceeds its surrogates**, and since Butte is undermined this needs a plain statement. The stacked statistic survives the correction (0.014); the patch statistic does not (0.10). The excess is not a separate feature at depth: it is greatest at the two-cell limit of the statistic and lies below the surrogates' 95th percentile from three cells downward. It recurs in most of eight neighbouring crops. Two models of the scene with stationary bright scatterers, fitted in test Y (S6), do not reproduce it (rank 0.004 against both). Something in that scene moves or changes between looks in a way that stationary speckle does not. Residual focusing error, real surface motion and changes of a scatterer's appearance with angle are possible causes, and I have not separated them. Undermined and unmined ground nearby were not compared by rule, so Butte cannot be read as a detection of the mine.

**The lit faces of the pyramids.** Both tests were repeated without change on nine windows, centred one third of the way up the face that each pyramid turns to the radar (Table S1). In the fixed-pair pipeline no window shows a significant excess (smallest p 0.028, or 0.50 after correction for eighteen). In the accumulated pipeline one does: Khafre on 02-08, with phase correlation, p = 0.004, or 0.036 after correction for nine. Rules for a follow-up were written before it was run [31]. The excess lies at 1.75 cells, where the pipeline also peaks on motion-free speckle. It is absent from the neighbouring rows of patches, at Khafre on the day before (p = 0.67) and a month later (0.52), with cross-correlation (0.48) and in the fixed-pair pipeline. With 1,999 fresh surrogates p is 0.0075, or 0.07 after the same correction. It is reported as unexplained and not reproduced. One such value among 27 window-and-pipeline results may be chance.

Real scenes do differ from speckle in secondary, patch-level statistics. Adding bright scatterers to the surrogates removes most of these differences. One remains unexplained, more structure than either model in scene 02-07 in a secondary configuration (0.016 and 0.004), without evidence of a common depth and absent in the other two Giza scenes; and scene 02-08 shows less structure than both models in the primary patch statistic (S5, S6).

### 6.3 Known shafts: the cemeteries
The Western and Eastern Cemeteries contain many excavated mastabas with burial shafts, from about a metre to a few tens of metres deep [14, 15]. Beside them lies bare plateau. Test G compared the two within the same acquisition. It found no difference in the two primary scenes; the secondary scene, excluded beforehand, crossed the rule (S8). Test W repeated it with intervals and with a control in which motion was imposed on the whole cemetery crop before the looks were formed (S8). With phase correlation, the tracker of test G, motion of up to eight pixels does not move the statistic by 0.2 in either primary scene. **Test G as published is therefore insensitive to ground motion of this size and is withdrawn as evidence about the shafts.** With cross-correlation the comparison responds to one pixel of imposed motion, less so within the occupied band, and the cemeteries show no difference whose 95% interval excludes zero, in any scene or with either tracker. Equivalence is not shown. A pixel is 2.5–10 mm/s of ground velocity, so the comparison says nothing about effects at ambient level. An independent reimplementation reports a similar null at the cemeteries on ICEYE data [7].

### 6.4 Tests that failed, or that decide nothing
These are described in full in the Supplement. They are listed here because a reader should know of them before weighing the rest.

- **Half-band looks in the accumulated pipeline (test J, S7).** The prediction that no run would exceed five was wrong: six of 18 runs on real scenes did. All peaked at the usual shallow depth, and noise alone exceeds five at high overlap.
- **Shape statistic (S9).** One Giza scene scores as "architecture-like" on four of six distinct treatments of a statistic with a design flaw. It is an unexplained positive.
- **Invented shafts (test P, S10).** With the freedom to tune depth scale and filter, invented three-level shafts were matched for 4.5% to 24% of targets, in noise as in desert. A three-level match is not evidence by itself. This does not reproduce or refute the image that prompted the test.
- **Repeated passes (test R, S10).** Whether spatial patterns repeat between passes is unresolved.
- **Two longer Giza collects (S11) [32, 35].** Collects of 33 s (Capella) and 18 s (ICEYE) gave no excess in the fixed-pair scheme (smallest p 0.10 before correction), and the Khafre excess of §6.2 did not recur. But three checks of the plan failed, so the run is not confirmatory and does not support a null. The ICEYE scene failed its alignment check and is void; its values are descriptive only. A second, independent implementation also found no excess, and almost none of a motion that was put in.
- **Bright spots on a third Giza collect (S12) [33].** The rule returned "not in step" and every check passed, but none of the 21 spots followed lay on the pyramid, an error of mine. The result says nothing about the pyramid.

A confirmatory test at Giza is still missing.

## 7. Where the published imagery's geometry comes from

Sections 7.1 to 7.3 record what published figures contain and what the authors' own materials state. Sections 7.4 to 7.7 use my reconstruction to show how such pictures can arise from inputs that contain nothing. They do not claim that the published pictures were made in this way: the settings are not public, and each choice is marked in the plans as stated by the authors or assumed by me [36]. No claim is made about motive.

### 7.1 The 2022 paper: a CAD model, tags and overlays
All 16 figures captioned "Tags association from tomography to 3D model" pair a three-dimensional model with a tomogram. A statistic of independent spatial detail was fixed and validated before the paper was obtained. By that statistic the model panel carries more detail than the tomogram in 15 of 16 pairs (median ratio 9.7 on the preprint, 10.5 on the journal images); in the exception, the heat map is laid over an engraving whose hatching supplies the detail. The test was weak by design, since a rendered model will usually beat a heat map on detail, and the descriptive findings carry the weight. Every tomogram panel is a colour-mapped image without axes or scale. The link to the model is a set of hand-placed labels. Four of the 16 heat maps are composited over existing drawings or photographs of the known interior. The only axis-labelled tomograms in that part of the paper are in pixels, while the model is dimensioned in metres. A reviewer of an earlier submission made the same point in the journal's published review record, noting that "none of the tomograms have meaningful axes" and asking for automated alignment and for validation on well-known targets [16].

### 7.2 The 2026 "second Sphinx" presentation
Fifty-eight slides were published with the author's permission on a third-party site [5]. The measured product is of the same kind as in 2022: four two-dimensional heat maps, none of which states a voxel size or threshold. The only metric depth axis in the set is the frequency-set label of §3.3. By the slides' own account the three-dimensional sphinx is built downstream of those maps. The pipeline slide, presented as a dialogue with an AI system, lists multi-view registration, a "Thermal-to-Visible GAN (Pix2Pix / CycleGAN)", face-landmark and face-embedding tools, facial approximation, and golden-ratio and Egyptian-canon grids. An image-to-image generative network produces plausible detail that is not in its input, and face-landmark tools are built to find faces. Facial-proportion grids are drawn on the heat maps, one of which is warped onto a photograph of the Great Sphinx. The renders carry the known form of the Great Sphinx, and the stated length of 73.0 m equals the figure commonly quoted for it. The confidence figures on the slides (78–96%) are attributed there to two AI chat systems and a neural network; the inputs and prompts of the "blind test" are not public.

### 7.3 Other published imagery, and repeated acquisitions
A 2026 post presents a "blind test" on the wreck of the *Titanic* [6], stating a "structural correlation" of 91.4% between radar data "at 3,800 meters" and optical imagery. The posted frame carries the label "In-situ Photo Overlay (tilted for alignment)" (recorded 3 September 2026). The field of a 9.6 GHz wave in seawater falls by a factor of e within two to three millimetres, so no direct return from the wreck is possible. The authors do not claim one; their argument is that vibration reaches the surface. But the surface here is the open sea, which renews itself many times during a collect of seconds, and no account is given of how a vibration from 3,800 m would be read from it. Because a photograph of the wreck lies over the frame, the posted image does not show that any wreck detail comes from the radar.

The statement that more than 200 scans agree (C5) is not independent confirmation by itself. An operator that returns the same shallow peak from inputs with no scene at all (§5), agrees with itself however often it is applied. Whether spatial patterns repeat between passes cannot be tested on the authors' data, which are not public, and is unresolved on mine (S10).

### 7.4 Noise makes bodies, and one stone makes a room
**Slices through noise.** 295 overlapping pairs of half-band looks, a number given in a public talk, were tracked at every pixel with a sliding window and transformed in depth. Because the window moves one pixel at a time, neighbouring values share most of their data, and pure noise takes on broad patches crossed by fine threads without any smoothing. Cut, stacked and coloured, a block of it shows bodies, layers and upright bars (Fig. 4). The bars become tall when every depth is levelled to the same mean before display; whether the published figures are levelled is not disclosed.

![](../docs/figures/fig6_noise_block.png)

*Figure 4 — noise only.* Left: an upright cut through a block made from computer-generated speckle. Centre: many cuts joined into a block. Right: the brightest parts of the block, the rest removed; every depth was levelled. Nothing was put in.

The four published "second Sphinx" maps and the section beside the Great Sphinx were searched for in 120,000 such cuts from speckle and 60,000 from bare desert (S13). The best correlations were 0.52 to 0.70 for speckle, 0.53 to 0.70 for desert and 0.52 to 0.71 for open water of the Nile. These are moderate, and no cut reproduces a published map in detail. The useful comparison is with 100 other noise maps, searched for in the same way: the published maps were matched better than 43 to 72 of them. Their scores lie within the ordinary range of noise maps searched for in the same noise.

**One stone becomes a room.** One bright point in noise, a single resolution cell, becomes a filled, sharp-edged rectangle if it moves: 35, 56 and 80 pixels wide for tracking windows of 24, 48 and 72 (Fig. 5). Near the point the strongest response lay on the rim of the window in 79 of 80 images. A point at rest leaves a quieter rectangle, whose rim stands out in 47 of 80 images, against 25 of 80 with no point. A solid bright patch at rest gets bright borders as well, further apart as the window grows. All this was exploratory [37]. A simulated pyramid with stones on the outside and nothing inside gives shafts too, and they do not need the shape of the pyramid (S14). It gives a test that anyone with the original software can make: **if the size of a chamber follows the size of the tracking window, that size is not a measurement of a chamber.**

![](../docs/figures/window_normalised.png){width=70%}

*Figure 5 — one bright point (cross) in noise, at rest (top) and moving by two pixels (bottom), for three widths of the tracking window.* The window is 48 pixels high throughout. Colours show strength divided by the median of the map. Normalised correlation, one image per case.

### 7.5 The hot spots lie on the surface
If bright stones make rooms, the hottest parts of a depth map should lie where the surface image has its strongest points and contrasts. This was seen first in five Giza crops and then fixed as a rule, time-stamped, and tested once on scenes that had not been downloaded [38]. Twelve Capella images were drawn by lot from the open catalogue, passing over scenes without contrast by a fixed rule (two were). They show towns, a port, lava, fields and desert, from Shanghai to Botswana. For each, the hottest 2% of the depth map was compared with the most sharply peaked tenth of the surface image. Unrelated maps would share 10%.

**The rule was met in 12 of 12 scenes** (p = 0.007 in each, the smallest value possible; Fig. 6). The share was 43% to 99%, median 76%. None of 20 noise images gave a false alarm, and structure planted elsewhere in noise was recognised as such in 10 of 10 images, so the answer could have been no. Images with only the brightness and spectrum of each scene, without motion or depth, predicted where the real map is hot in all twelve (rank correlation 0.16 to 0.62). The real maps showed no sign of an excess over these models.

![](../docs/figures/twelve_scenes.png)

*Figure 6 — twelve scenes drawn by lot.* Left of each pair: radar image of the surface, with the hottest 2% of the depth map outlined. Right: the depth map (window 64 pixels, one separation). Percentages: share of the hot spots on the most peaked tenth of the surface, median of 18 settings.

Three limits matter. First, much of the headline figure is the tracking window, which spreads a strong point over a rectangle in both maps: with a 16-pixel window for the surface the share falls to 15–41% (median 24%), still p ≤ 0.05 in 11 of 12 scenes. Second, the rule needs contrast. A second tracker with other looks and depths, written by the second analyst and run here on the real scenes, gave 12 of 12 on the same scenes (medians of 71% and 58% for two windows), but on twelve scenes drawn without the rule on contrast it gave 8 and 7 of 12, failing on the smoothest. On simulated surfaces its author found a median overlap of only 13.7%, so the size of the effect in real scenes has not been reproduced by simulation (S14). The rule concerns this reconstruction, and others only as far as they track a moving window between looks. Third, the surface can hide as well as imitate: squares planted in five of the real scenes held between 1% and 86% of the hot spots, so a map governed by its surface does not show that nothing lies below. The check for anyone with the original software is simple: **lay the brightness image under the tomogram, and see whether the structures sit on bright stones.**

### 7.6 One number becomes a shaft
Even pure noise shows upright shafts that run through all depths. Half-band looks with soft edges overlap so much that the measured shift of a pixel is one slow curve (Fig. 7a). The steering matrix is a Fourier transform, which treats the curve as if it repeated without end, and at the seam the curve jumps from its last value to its first. A jump holds every frequency, so the mismatch of one pixel leaks into every layer. How strongly depends on the layer and on the rest of the curve; levelling each layer hides the first dependence.

The rule was fixed, time-stamped, and tested once on twelve further scenes drawn by lot, from Gibraltar and Etna to Oslo and Managua [39]. **In all twelve the layer at 16 cycles had a rank correlation of 0.981 to 0.988 with the difference between last and first reading alone**, and 1.8% to 2.0% of the pixels stayed among the brightest 2% in at least 8 of 15 layers. Independent layers would give almost none. All ten checks passed: a motion planted at one depth was seen at that depth and not elsewhere. Given a slow curve the relation is arithmetic; the test shows that series from real scenes are that slow.

![](../docs/figures/shaft_origin.png){width=72%}

*Figure 7 — how a shaft arises (Gibraltar, one of the twelve scenes).* a: shift of one pixel over 64 look pairs, repeated once; the jump is the gap between last and first reading. b: upright cut, each layer levelled. c: the gap for every pixel. d: the layer at 16 cycles.

When the layers are computed more finely than one cycle, the shafts carry rungs, one per cycle (Fig. 7b), also in pure noise. This follows from the transform. It is mentioned because spirals around shafts have been described; whether there is a connection cannot be said without the original processing.

**The shape of the looks decides.** In exploratory runs two trackers and three shapes were crossed. Hann looks gave the relation with both trackers (0.98 to 0.99), Hamming looks a weaker one (0.76 to 0.93), rectangular looks almost none (−0.01 to 0.46); both trackers depended on the shape of the looks in the same way. Ten shapes were then tried on noise and on the twelve scenes (Table S4). Looks that fade gently to almost nothing at the edge (Hann, Blackman, Kaiser 6, Tukey 0.5) gave 0.96 to 0.99 and shafts everywhere. A Taylor window of −30 dB, common in radar processing, gave 0.21 to 0.30 in noise and a negligible area of shafts there (at most 0.01%). Width matters as well: the relation was as strong with looks of 0.7 of the band, weaker with a third, and absent with a fifth; the publications describe about half. The taper of the published looks is not disclosed (Table 1). **If they were cut with hard edges or with such a window, the leakage would be much weaker and may not be enough to explain comparable structures.**

Shafts can then still have another source. With rectangular looks noise gives none, but six of the twelve scenes keep them on 0.4% to 1.7% of the pixels, although the correlation with the end gap is at most 0.48 there. This is consistent with strong points of the surface, but the cause was not tested by rule.

The gap can also be removed one step later, by a taper on the series of shifts before the transform. That is a different taper from the one on the looks: the first closes the seam, the second makes the curve smooth and so leaves a gap. A taper on the series removes the shafts in noise and in four of the twelve scenes; in the others up to 82% of their area remains, which is consistent with strong points of the surface that stay bright at all depths. The check is again simple: **compare the deepest layer with the last reading minus the first, and repeat the transform with a taper.**

### 7.7 Calibration on a known shaft
Tuning until a known shaft appears is a natural way to gain confidence, and has been described for this method. In test N5 every setting and depth scale (1,800 combinations) was tried at a known shaft, Campbell's Tomb, and the best was applied unchanged at the Osiris Shaft. Osiris did not stand out from unknown places in either of two scenes (p = 0.44 and 0.99), although the same scoring found an oscillation planted in the measured shifts (0.001 and 0.003). The reason is instructive: with that freedom the median *unknown* place could also be tuned to a perfect score, in all ten images including pure noise. A match after tuning feels like a discovery and carries no information until it is tried, unchanged, somewhere else. The processing is a reconstruction and the scenes are not those of the original work.

### 7.8 Summary, and what this section does not show
The mechanisms of this section are separate and can occur together. A setting that removes one can leave another (Table 9).

*Table 9 — ways in which the reconstruction makes shapes, and the check for each.*

| Mechanism | What it makes | Check |
|---|---|---|
| Footprint of the tracking window | rectangles, apparent rooms | change the size of the window |
| Strong points and contrasts of the surface | hot spots, some upright shafts | lay the brightness image under the tomogram |
| Mismatch of the series at its two ends | upright shafts through all depths | compare the deepest layer with the last reading minus the first; taper the series |
| Depth steps finer than one cycle | evenly spaced rungs | compute whole cycles only |
| Assumed sound wavelength | the scale in metres | change the assumed value |
| Freedom to tune | a match with a known shaft | apply the same settings, unchanged, somewhere else |

The section does not show which tool produced which pixel, why the images were made as they were, or whether anything lies beneath the ground depicted. It shows that the tomograms displayed in the figures examined do not by themselves establish the detailed geometry presented beside them, and that the authors' own figures and slides show or name other sources for it: models, drawings, photographs, templates and generative tools.

## 8. Independent work

Pomposi [8] gives a geometric argument that the single-pass cross-track baseline (about 0.6 m) implies an elevation resolution of order 285 m, and a sweep of Giza against desert that finds no target-specific discrimination. The baseline agrees with §3.2. (I privately informed the author of issues in parts of the accompanying code; I rely on the geometric argument, not on that code.) A reimplementation published in September 2026 under the name "SAR Depth, Tested" [7] uses the paper's K_z form with common-reference tracking on two ICEYE dwell acquisitions. Its author withdrew several early results and kept two that bear on this paper: a periodic, freely scaled depth axis, and monuments that are indistinguishable from desert, including at surveyed cemetery shafts. It is not peer reviewed and its data are not public. A supporter-side package [9] stated that several pieces of information needed to reproduce the method had not been published. The repositories behind [7] and [9] were no longer publicly accessible when checked on 12 November 2026, so these works are cited as they stood when read.

## 9. What is established, and what would change the conclusion

Measuring the deformation or vibration of strongly driven, coherent structures from space is an established technique [10], and sub-aperture analysis of moving targets has a sound literature, including work by the first author of the claims examined here [28]. Those methods measure the motion of the surface that reflects the radar. Nothing in this paper questions them.

The step at issue is from surface motion to structure at depth. A minimal public demonstration would change the conclusion. First, the parameters of one published Giza result are disclosed: scene identifier, number of steps, band separation, taper, tracker, and λ_s or f. Second, the shift measurement is shown to recover a known motion imposed before look formation, on the same kind of ground. Third, on a public scene containing a surveyed void, the same configuration places a peak at the surveyed depth with the scale fixed beforehand, and does not place one where there is no void. Fourth, the peak exceeds matched, motion-free surrogates, and a third party reproduces it from the published configuration. I would withdraw the conclusion on that evidence.

## 10. Limitations

**The published settings are unknown.** The fixed-pair pipeline is my closest reading of the published description, and conclusions about it hold for that reading: 32 steps, two look widths, two separations, two trackers. Sections 7.4 to 7.7 use the same reconstruction with assumed settings. A tracker of complex amplitudes on selected persistent scatterers, or processing from raw phase history, was not tested. Either could be more sensitive on suitable targets. Neither would supply the missing depth scale (§3.1) or the missing baseline (§3.2).

**Nothing here confirms a null at Giza.** The Giza scenes of tests S to W, Y and Z had been analysed before, so those tests are follow-ups. Two attempts on new collects did not succeed (§6.4). The two confirmatory tests (§§7.5, 7.6) concern the origin of shapes in my reconstruction, on scenes elsewhere, and not what lies beneath. The scenes of the surface test have contrast by selection, and all twenty-four come from one operator. The plan of the shaft test was checked by an outside reader only after it was run.

**The models of ground are incomplete.** The surrogates of tests S and U reproduce the brightness map and the spectral envelope of a scene, not its persistent scatterers. Those of test Y add them as isolated points, whereas walls and pyramid faces are extended; they give ranks and not calibrated p-values. The motion imposed in tests T and X is common to the whole scene and sinusoidal; real ground motion varies in space, and Proposition 2 does not cover that case. Test X has no receiver noise. The comparison with ambient noise in §4.1 uses a global model, not a measurement at Giza.

**Some instruments were weak or faulty.** The cemetery comparison has few matched tiles in the February scenes. The shape statistic is flawed (S9). Tests N4 to N6 use a local covariance that is not normalised, against their plan (Table S7). The registered tests at mines and at Gran Sasso were not run. All data are X-band spotlight products, and nothing here bears on longer wavelengths.

## 11. Conclusion

The claim that a single radar pass images structures deep beneath Giza requires three things: that the ground's motion can be read from looks cut out of one image, that the motion carries information about depth, and that the depth can be expressed in metres. The third fails on the published mathematics alone, because the metre scale is an input. The first holds in part: textured ground and bright scatterers carry motion, ideal speckle does not, and a shift of one pixel corresponds to motion about three orders of magnitude above the reference level of ambient noise. The second was not observed. Neither reconstruction showed a reproducible excess over motion-free speckle at Giza under the primary statistics. The excess at Butte in the published scheme is significant and unexplained, and has no depth scale.

Shapes of this kind have ordinary explanations. In the reconstructions tested here a sliding window turns noise into patches and threads; a moving bright point takes the shape of the window; the hottest parts of a map mark the strongest points of the surface, in twelve of twelve places drawn by lot; with looks that fade gently at the edge the gap between two readings leaks into every depth and draws a shaft, in twelve of twelve further places; and with the freedom to tune that was tested, a known shaft could be matched at unknown places and in pure noise. None of this requires carelessness or bad faith. All of it can be checked by the authors on their own data: change the window, lay the brightness image under the tomogram, compare the deepest layer with the last reading minus the first, feed the software noise, and move a calibration unchanged to a second known shaft. I would welcome the results whatever they show.

The tomograms displayed in the published figures examined here do not by themselves establish the detailed shafts, chambers and faces of the reconstructions beside them. Whether anything lies beneath the plateau is a question this method, as published, cannot answer. A disclosed configuration, tested on a surveyed void with the scale fixed beforehand, would be the way to show otherwise.

---

**Data and code availability.** All scenes are open data of Umbra, Capella Space and ICEYE; identifiers are in the repository. Code (MIT), pre-registrations, result files and figure scripts are at github.com/Hassanforeman/subsurface-sar-tomo and archived at Zenodo, 10.5281/zenodo.21065675. Figures from the 2022 article and its preprint are analysed under their CC BY 4.0 licences with attribution. Third-party slides and social-media images are analysed for the purpose of criticism and review (Copyright Act 1968 (Cth), s 41) with acknowledgement and are not redistributed.

**Corrections to earlier versions.** This paper corrects its own earlier versions in several places, listed in S17. The most important is that a null from an instrument that cannot respond is not evidence of absence; results that rested on such a null are withdrawn or reworded.

**Conflict of interest.** No financial interest. I did not contact *Remote Sensing* or MDPI about the 2022 article and make no claim to have prompted its retraction. In 2026 I briefly explored a commercial idea for the surface-vibration front end; it is set aside, not ruled out (no product, no income, no client). I privately informed the author of [8] of issues in parts of his code (§8).

**Funding.** None.

**Use of artificial intelligence.** Anthropic's Claude was used extensively. It wrote most of the analysis code, drafted pre-registrations, results documents and this manuscript, and ran analyses under my direction; many of the commits it wrote are marked in the repository. xAI's Grok and OpenAI's ChatGPT were used as adversarial reviewers, and several corrections in this version arose from those reviews. ChatGPT also wrote the independent implementation of test X, criticised the draft rules of tests X to Z, and supplied the covariance form of Proposition 2. It also made the second analysis of the two longer Giza collects (S11) and detector B of §4.5, first noticed the effect of the tracking window, and made the second reconstruction of a solid patch mentioned in S13, the second simulated pyramid and the surface test on simulated scenes (S14). These are independently written programs, not the work of an independent research group. Grok checked the plans of the bright-spot test (S12) and of the surface test, found the missing normalisation, and wrote a referee report on version 6.8. The plan of the shaft test was not checked by an outside reader; Grok checked its result afterwards, and the comparison of ten shapes of look (S13) follows from that check. I directed the research, made the scientific decisions and checked outputs against data and primary sources, but not every line of AI-written code was re-derived by hand; the code is public for that reason, including the second analyst's in second_analysis/. The one exception is detector B (§4.5), whose code was not supplied. No figure is AI-generated imagery.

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

