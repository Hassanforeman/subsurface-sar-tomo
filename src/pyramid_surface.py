#!/usr/bin/env python3
"""pyramid_surface.py - a motion-free radar image of the OUTSIDE of a stepped pyramid. Nothing is inside it and nothing moves.
Geometry: square base 230 m, height 139 m, 210 courses, on flat ground; incidence 40 degrees; layover from the slant range y sin(i) - h cos(i); shadow by ray casting. Pixels of 0.5 m.
Scatterers: rough ground and rough faces (many weak points with random phase) and one stone about every 1.3 m along every course, with log-normal amplitude. Band-limited like the noise of test N4.
make(seed, kind): kind "stones" | "smooth" (no single stones, same mean power on the faces)."""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_n4_slices as n4
N, PX, BASE, HEIGHT, COURSES, INC = 768, .5, 230., 139., 210, np.radians(40)


def height(x, y): return HEIGHT * np.maximum(0, 1 - 2 * np.maximum(np.abs(x), np.abs(y)) / BASE)


def lit(x, y, h, rot):
    """True where nothing stands between the point and the radar (radar at -y')."""
    c, s = np.cos(rot), np.sin(rot); u = np.arange(-520, 520, .5); X, Y = np.meshgrid(u, u, indexing="ij"); H = height(c * X + s * Y, -s * X + c * Y); cot = 1 / np.tan(INC); M = np.maximum.accumulate(H + Y * cot, 1)
    a, r = c * x - s * y, s * x + c * y; i, j = (np.clip(np.round((q + 520) / .5).astype(int), 0, len(u) - 1) for q in (a, r)); return M[i, np.maximum(j - 3, 0)] <= h + r * cot + .8, a, r


def make(seed, kind="stones", sigma=1.3, stone=3., rot=None):
    rng = np.random.default_rng([71, seed]); rot = np.radians(rng.uniform(5, 20)) if rot is None else rot; P = []
    n = int(1.2 * 700 ** 2 / PX ** 2); x, y = rng.uniform(-350, 350, (2, n)); h = height(x, y); face = h > 0; amp = np.where(face, 1.5, 1.) * rng.rayleigh(1, n); P.append((x, y, h, amp))
    for k in range(COURSES):
        a = BASE / 2 * (1 - k / COURSES); m = int(8 * a / 1.3); t = rng.uniform(-a, a, m); f = rng.integers(0, 4, m); X, Y = np.where(f < 2, t, np.where(f == 2, a, -a)), np.where(f >= 2, t, np.where(f == 0, a, -a)); g = rng.normal(0, sigma, m)
        if kind == "stones": P.append((X, Y, np.full(m, HEIGHT * k / COURSES), stone * np.exp(g)))
        else: q = 8; P.append((np.repeat(X, q) + rng.normal(0, 3, m * q), np.repeat(Y, q) + rng.normal(0, 3, m * q), np.full(m * q, HEIGHT * k / COURSES), stone * np.exp(sigma ** 2) / np.sqrt(q) * np.ones(m * q)))
    x, y, h, amp = (np.concatenate(z) for z in zip(*P)); ok, a, r = lit(x, y, h, rot); s = r * np.sin(INC) - h * np.cos(INC)
    U = 4; i, j = np.round((s + 45) / PX * U + N * U / 2).astype(int), np.round(a / PX * U + N * U / 2).astype(int); ok &= (i >= 0) & (i < N * U) & (j >= 0) & (j < N * U)
    G = np.zeros((N * U, N * U), np.complex64); np.add.at(G, (i[ok], j[ok]), (amp * np.exp(2j * np.pi * rng.random(len(amp))))[ok]); F = np.fft.fft2(G); q = np.r_[0:N // 2, N * U - N // 2:N * U]; F = F[np.ix_(q, q)]
    f = np.abs(np.fft.fftfreq(N)); B = (f < .5 - .09); F *= B[:, None] & B[None]; z = np.fft.ifft2(F); z += n4.noise((N, N), rng) * .3 * np.sqrt(np.median(np.abs(z) ** 2)); return (z / np.sqrt(np.mean(np.abs(z) ** 2))).astype(np.complex64)
