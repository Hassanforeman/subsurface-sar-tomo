Independent Test X pilot. No author code imported or executed. No satellite imagery used in simulation.
Run OPENBLAS_NUM_THREADS=1 python test_x.py then python summarize.py and python validate.py.
NumPy 2.3.5 SciPy 1.17.0 pandas 2.2.3. gains.csv contains the compact X grid (two header rows).
summary.csv includes medians, quartiles and paired differences; individual.csv includes ideal and measured centred rms in pixels.
NA = zero reference, including both six-cycle half-band pairs. table.txt is the readable grid.
0207 and 0308 use paper ranges and rounded R/V=82.7 s. Same random scenes used across geometries.
Narrowband range-compressed azimuth-only idealisation, no receiver noise or range migration. 1024 slow-time midpoints.
Stationary matched filter over 256 pixels then azimuth FFT and Hann looks. Nominal occupied fraction 2VTp/(lambda R).
Time centred, positive toward radar, velocity cosine. Pair centres include both endpoints. Reference is Hann-squared mean.
one = centred deterministic point. sparse = two unit points per tile, complex Gaussian clutter power 0.01 PER CELL.
patch20 = two unit points per tile, clutter power 0.01 relative to points IN TOTAL (added sensitivity after first run).
speckle = iid circular complex Gaussian reflectivities. 20 seeds per stochastic condition. One central patch per seed.
Demeaned magnitudes, full circular 2D NCC or whitened cross spectrum (relative floor 1e-12), global maximum, parabolic azimuth offset.
One nonempty range line for one point, equivalent to including zero rows for azimuth argmax. Large signed gains include wrong-lobe locks.
Tcontinuous is a diagnostic only: exact continuous sinusoidal phase on the focused spectrum, not the authors' discrete cumulative implementation.
Gain = centred regression on ideal accumulated or slave-minus-master series. No clipping, no null subtraction, no depth or detection thresholds.
This covers requested 1 and 4 px grid only. No 10/30/100 Hz extension or ambient sensitivity experiment.
