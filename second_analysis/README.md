# Second analysis

Independent implementations by the second analyst named in the paper's statement on the use of artificial intelligence (OpenAI's ChatGPT). They were written without this project's code, with rules fixed before each run. The files are as supplied, except where a note below says otherwise. The checksums in `pyramid_and_surface/lock` are the analyst's own; they were not registered with an outside service.

| Folder | What it holds | In the paper |
|---|---|---|
| `pyramid_and_surface/` | simulated pyramid with nothing inside; simulated version of the surface test; stationary objects | S14 |
| `simulation_test_x/` | independent version of test X | §4.4, S2 |
| `longer_collects/` | second analysis of the Capella collect of 4 October 2024 and the ICEYE collect of 2 June 2025 | §6.4, S11 |

Not included: detector B of the blind test (§4.5). Its answers were scored, but its code was not supplied.

## Repeat of the results by this project, 23 December 2026

- `pyramid_and_surface/`: the four rule files match `lock`. The pyramid part was run again from the seeds with NumPy 2.5.3 and SciPy 1.18.1. The verdict at all 5,760 sites, the counts per window and the growth figures agree exactly; one distance between peaks, of 11,520, differs by one pixel and changes no figure. The 32 images of the surface control agree to 1e-16, including every null draw summarised in `control.csv`. The stationary objects (conditions A to E) were not run again.
- `simulation_test_x/`: all 14,640 gains in `individual.csv` agree to 1e-11.
- `longer_collects/`: not run again. The ICEYE scene is void by the rules of this project's own plan (S11), so results from it are descriptive only.

## Notes

- `pyramid_and_surface/`: one part of the supplied archive, about a different subject, is left out, with its rule file (`SHIP.md` in `lock`) and the script that drew the figures. `run.sh` is shortened accordingly. It also runs the stationary objects (`python sim.py`); the parts repeated here are `stepped.py`, `sim.py stepped`, `measure.py`, `control.py` and `crop.py`. Large intermediate volumes are left out; they are made again from the seeds (about 16 GB of disk).
- "Shaft" in these files means a dark core closed off by a brighter rim for at least six consecutive spectral slices, at any of five chosen places in an image (the projected apex and the four brightest separate points). It is not the definition used in `src/tests_shafts.py`, where a shaft is a bright column.
- `longer_collects/`: the supplied read-me file and a copy of a repository are left out. To run it, set `SAR_DATA` to the folder with the six windows listed in `inputs.sha256`.
