# Subsurface SAR Doppler Tomography — Controlled Reproduction & Refutation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21065675.svg)](https://doi.org/10.5281/zenodo.21065675)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An independent, **controls-first reproduction** of the single-pass SAR Doppler
"micro-motion tomography" method of F. Biondi & C. Malanga — the method behind the
disputed 2025 claims of an "underground city" beneath the Giza plateau.

**Result, in short (paper v7.4):** the method, as published, gives no measurement of depth; the pipelines that can be
rebuilt from its paper and patent show, at Giza, no reproducible excess over motion-free radar speckle; and the tomograms
shown in the published figures do not by themselves establish the detailed shapes presented beside them.

- **Depth is a label.** The patent's "steering matrix" is, in its own words, an approximation of a **discrete Fourier
  transform**. Multiply the assumed sound wavelength (or divide the assumed ~22 kHz frequency) and every reported depth
  scales with it, while no pixel changes. A single pass does not measure that number.
- **Looks from one image are poor carriers of ground motion.** For ideal homogeneous speckle a motion common to the scene leaves
  the statistics of the image unchanged, so no estimator can detect it; simulations showed no consistent recovery.
  Textured ground and bright scatterers carry part of it. One pixel already means 2.5-10 mm/s of ground velocity.
- **The shallow peak is made by the processing.** A running total of equal, independent errors places it at 1.7 resolution
  cells without any satellite data, within 0.11 cell of what seven real scenes show.
- **Two pipelines, no detection at Giza.** This holds for the earlier accumulated reconstruction and for the fixed
  master-slave pair that the paper and patent describe, each compared with matched, motion-free surrogates.
- **One unexplained value.** On the lit faces of the pyramids, the accumulated reconstruction exceeds the surrogates in one of nine windows
  (Khafre, 8 February 2023; p = 0.004, 0.036 corrected). It lies at the usual shallow peak and is not repeated the day before or a month later.
- **Hot spots lie on the surface.** On twelve scenes drawn by lot, with rules time-stamped beforehand, the hottest spots of the depth map lay
  on the most sharply peaked tenth of the surface image in 12 of 12 (median 76% in a shared window, 24% with a small one, 10% by chance).
- **One number becomes a shaft.** On twelve further scenes the deepest layer repeated the difference between the last and first reading of the
  measured shift (rank correlation 0.98 or more). It leaks into every depth and draws an upright shaft, in noise as well. This needs looks that
  fade gently at the edge; the shape of the published looks is not disclosed.
- **The published imagery** has been audited separately; that audit does not depend on any reconstruction.

What this does **not** show: that nothing lies beneath Giza, or that surface vibration of strongly driven structures cannot
be measured from space. Earlier statements that the reconstruction was "faithful", that Bingham Canyon was "known-empty",
and that known burial shafts had been shown to have no effect are withdrawn (supplement, S17).

This is a critique of method and mathematics, openly reproducible and falsifiable — **not an
allegation of intent.**

## The paper

`paper/Giza_SAR_Doppler_Reproduction_v7.4.pdf` is the current version (source: `paper/PAPER_v7.4_2026-12-23.md`). Tests that failed or
decided nothing, and further detail, are in `paper/Giza_SAR_Doppler_Reproduction_v7.4_Supplement.pdf`.
Earlier versions are kept in `paper/` for the record. Build it (pandoc and xelatex) with:

```bash
bash paper/build_v7.4.sh
bash paper/build_v7.4.sh supplement
```

The follow-up tests run with (X needs no satellite data):

```bash
python3 src/tests_s_to_w.py --selftest          # no data needed
SAR_DATA=/path/to/sicds python3 src/tests_s_to_w.py S
SAR_DESKEW=1 python3 src/test_x_phase_history.py giza_0308 points 8 main
SAR_DATA=/path/to/sicds python3 src/tests_y_z.py Y butte
```

## Reproduce the analysis

```bash
# 1. install
pip install -r requirements.txt

# 2. fetch a free scene (example: Butte, MT) — see data/README.md for IDs
python3 src/fetch_umbra.py --task "Butte" --collect 2024-03-07-04-48-26_UMBRA-04 --products SICD

# 3. run the end-to-end pipeline + all controls on that scene
python3 src/tomogram.py --sicd data/2024-03-07-04-48-26_UMBRA-04_SICD.nitf \
        --ground-truth --stability --f-compare

# 4. reproduce the artifact at the authors' aggressive settings
python3 src/tomogram.py --sicd data/<butte>.nitf --n-sub 256 --n-chirp 3 --lrsd --f-investigation 22000

# 5. the stacking experiment (five same-geometry passes)
python3 src/stack.py --sicds data/<pass1>.nitf data/<pass2>.nitf ... --n-sub 128
```

Every stage also has a **pure-numpy self-test** that needs no data and validates the code
against known truth:

```bash
python3 src/tomogram.py --selftest      # also: subaperture.py, micromotion.py, stack.py
```

## Repository layout

```
subsurface-sar-tomo/
├── paper/        the preprint and its build scripts, pandoc and xelatex (build_v7.4.sh is current)
├── src/          the pipeline: subaperture, micromotion, tomogram, stack, steering stress test
├── second_analysis/  independent code and results of the second analyst
├── docs/         method analysis, patent decode, ground-truth dossiers, technical reference
├── reference/    pinned scene metadata
├── data/         raw SAR scenes land here (gitignored — fetched from open buckets)
└── runs/         result files (JSON) of the tests; large outputs are not committed
```

## Data availability

All scenes are **free, openly licensed** third-party data — **Umbra Open Data**,
**Capella Open Data** (CC-BY 4.0), from the AWS Registry of Open Data, and one open **ICEYE** collect. The raw products
(hundreds of MB to several GB each) are **not committed**; `src/fetch_umbra.py` and
`src/fetch_capella.py` retrieve them from source, and `data/README.md` lists the exact
scene identifiers used in the paper.

## Falsifiability

The conclusion would be withdrawn if the method, run with these controls on a site of
independently documented subsurface structure, produced an above-null, leakage-clean,
depth-stable band matching the known structure (under a physically defensible velocity
model, not a 22 kHz relabelling). The pipeline, controls, and scene IDs are open for exactly
that test.

## Citation

See `CITATION.cff`. Code is released under the MIT License (`LICENSE`); the third-party SAR
data retains its own CC-BY 4.0 license from Umbra/Capella.
