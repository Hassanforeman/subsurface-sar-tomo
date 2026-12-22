#!/usr/bin/env python3
"""
lookpair.py — shared, vectorised building blocks for tests S, T, U, V and W.

Conventions
  azimuth = image columns (axis 1); slow time maps linearly onto azimuth spatial frequency.
  Only the OCCUPIED azimuth band of a product is split into looks (`support`); SICD products are
  zero-padded, so looks cut across the full FFT grid would include empty spectrum at the edges.
  "bank" = list of (lo, hi) index pairs into the fftshifted azimuth spectrum.

Two observation schemes
  adjacent bank   : N overlapping looks; look k-1 against look k; the shifts are accumulated (v6.3 pipeline)
  fixed-pair bank : a master and a slave band a fixed distance apart, swept together across the band in
                    N rigid steps; the shift of the pair at each step IS the observation (2022 paper s3.1,
                    patent WO2024008365A1); no accumulation
"""
import os
import numpy as np
import scipy.fft as sf

PATCH = 64
CHUNK = 64
WORKERS = int(os.environ.get("SAR_WORKERS", "-1"))
EST = ("phasecorr", "ncc", "hann_pc")


# ---------------------------------------------------------------- spectra and banks
def spectrum(img):
    """fftshifted azimuth spectrum, complex64."""
    return sf.fftshift(sf.fft(np.asarray(img, np.complex64), axis=1, workers=WORKERS), axes=1)


def support(img, frac=0.25):
    """(lo, hi) of the occupied azimuth band: where the mean power exceeds `frac` of its median-top level."""
    p = (np.abs(spectrum(img)) ** 2).mean(0)
    k = max(9, len(p) // 64) | 1
    p = np.convolve(np.r_[p[-(k // 2):], p, p[:k // 2]], np.ones(k) / k, "valid")
    ok = np.flatnonzero(p > frac * np.median(np.sort(p)[-len(p) // 2:]))
    return int(ok[0]), int(ok[-1]) + 1


def adjacent_bank(lo, hi, n, overlap):
    B = hi - lo
    band = B / (n - (n - 1) * overlap)
    c0 = lo + np.arange(n) * band * (1 - overlap)
    return [(int(round(a)), int(round(a + band))) for a in c0]


def pair_bank(lo, hi, n, look_frac=0.5, shift_frac=0.05):
    """Master [a, a+w), slave [a+s, a+s+w), swept rigidly in n steps over the occupied band."""
    B = hi - lo
    w, s = look_frac * B, shift_frac * B
    a = lo + np.linspace(0, B - w - s, n)
    m = [(int(round(x)), int(round(x + w))) for x in a]
    d = int(round(s))
    return m, [(x + d, y + d) for x, y in m]


def looks(spec, bank, taper=np.hanning):
    """Look magnitudes, float32, (len(bank), rows, cols)."""
    out = np.empty((len(bank),) + spec.shape, np.float32)
    for i, (a, b) in enumerate(bank):
        w = np.zeros(spec.shape[1], np.float32)
        w[a:b] = taper(b - a)
        out[i] = np.abs(sf.ifft(sf.ifftshift(spec * w[None], axes=1), axis=1, workers=WORKERS))
    return out


def cut(stack, rows, cols, patch=PATCH):
    """(n, P, patch, patch) from (n, H, W) for every (r, c) in zip(rows, cols)."""
    return np.stack([stack[:, r:r + patch, c:c + patch] for r, c in zip(rows, cols)], axis=1)


def grid(H, W, patch=PATCH, stride=PATCH, margin=0):
    r = np.arange(margin, H - patch - margin + 1, stride); c = np.arange(margin, W - patch - margin + 1, stride)
    rr, cc = np.meshgrid(r, c, indexing="ij")
    return rr.ravel(), cc.ravel()


# ---------------------------------------------------------------- estimators (batched; same maths as the repo's)
_H2 = np.hanning(PATCH)[:, None] * np.hanning(PATCH)[None]


def shift_batch(A, B, est="phasecorr"):
    """(range, azimuth) shift of B relative to A for batches of magnitude patches (..., p, p)."""
    A = np.asarray(A, np.float64); B = np.asarray(B, np.float64)
    if est != "phasecorr":
        A = A - A.mean((-2, -1), keepdims=True); B = B - B.mean((-2, -1), keepdims=True)
    if est == "hann_pc":
        A = A * _H2; B = B * _H2
    X = sf.fft2(A, workers=WORKERS) * np.conj(sf.fft2(B, workers=WORKERS))
    if est != "ncc":
        X = X / (np.abs(X) + 1e-12)
    c = sf.ifft2(X, workers=WORKERS).real
    sh = c.shape[:-2]; H, W = c.shape[-2:]
    f = c.reshape(-1, H, W); i = np.arange(len(f))
    k = f.reshape(len(f), -1).argmax(1); py, px = np.unravel_index(k, (H, W))

    def par(l, m, r):
        d = l - 2 * m + r
        return np.where(d == 0, 0.0, 0.5 * (l - r) / np.where(d == 0, 1, d))
    m = f[i, py, px]
    dy = py + par(f[i, (py - 1) % H, px], m, f[i, (py + 1) % H, px])
    dx = px + par(f[i, py, (px - 1) % W], m, f[i, py, (px + 1) % W])
    dy = np.where(dy > H / 2, dy - H, dy); dx = np.where(dx > W / 2, dx - W, dx)
    return -dy.reshape(sh), -dx.reshape(sh)


def adjacent_increments(stack, rows, cols, est):
    """(P, n) azimuth increments, first column 0."""
    out = []
    for i in range(0, len(rows), CHUNK):                                  # bounded memory
        L = cut(stack, rows[i:i + CHUNK], cols[i:i + CHUNK])
        out.append(shift_batch(L[:-1], L[1:], est)[1].T)
    dx = np.concatenate(out)
    return np.concatenate([np.zeros((len(dx), 1)), dx], 1)


def pair_shifts(sm, ss, rows, cols, est):
    """(P, n) range and azimuth shifts of slave against master at each step."""
    out = [shift_batch(cut(sm, rows[i:i + CHUNK], cols[i:i + CHUNK]), cut(ss, rows[i:i + CHUNK], cols[i:i + CHUNK]), est)
           for i in range(0, len(rows), CHUNK)]
    return np.concatenate([a.T for a, _ in out]), np.concatenate([b.T for _, b in out])


# ---------------------------------------------------------------- depth focusing
def analytic(X):
    """Row-wise analytic signal (tomogram.analytic1d)."""
    n = X.shape[1]; h = np.zeros(n)
    if n % 2 == 0: h[0] = 1; h[n // 2] = 1; h[1:n // 2] = 2
    else: h[0] = 1; h[1:(n + 1) // 2] = 2
    return np.fft.ifft(np.fft.fft(X, axis=1) * h, axis=1)


def poly_resid(X, deg):
    n = X.shape[1]; V = np.vander(np.linspace(-1, 1, n), deg + 1)
    return X - X @ (V @ np.linalg.pinv(V)).T


def focus(Y, z):
    """|A^H y|^2 per row, z in resolution cells (cycles per record)."""
    n = Y.shape[1]
    return np.abs(Y @ np.exp(-2j * np.pi * np.outer(np.arange(n), z) / n)) ** 2


def zaxis(n, nz=300):
    return np.linspace(0, n / 2, nz)


def stat(T, z, zmax=None):
    """Stacked profile: (peak position in cells, contrast = max/median)."""
    k = slice(None) if zmax is None else z <= zmax + 1e-9
    p = T.sum(0)[k]
    return float(z[k][p.argmax()]), float(p.max() / np.median(p))


def align_ratio(T, nperm, rng, nz=None):
    """Contrast over the median contrast after rolling each patch's profile independently."""
    n = T.shape[1]; c0 = T.sum(0); c0 = c0.max() / np.median(c0)
    out = np.empty(nperm); idx = np.arange(n)
    for i in range(nperm):
        s = rng.integers(n, size=len(T))
        p = T[np.arange(len(T))[:, None], (idx[None] - s[:, None]) % n].sum(0)
        out[i] = p.max() / np.median(p)
    return float(c0 / np.median(out))


# ---------------------------------------------------------------- scenes
def cgauss(shape, rng):
    return ((rng.standard_normal(shape, np.float32) + 1j * rng.standard_normal(shape, np.float32)) / 2 ** .5).astype(np.complex64)


def shape_like(noise, img):
    """Give `noise` the mean azimuth and range amplitude spectra of `img`."""
    F = sf.fft2(np.asarray(img, np.complex64), workers=WORKERS); a = np.sqrt((np.abs(F) ** 2).mean(0)); r = np.sqrt((np.abs(F) ** 2).mean(1))
    return sf.ifft2(sf.fft2(noise, workers=WORKERS) * (a / a.mean())[None] * (r / r.mean())[:, None], workers=WORKERS).astype(np.complex64)


def surrogate(img, rng, texture=True, w=9):
    """Motion-free stand-in for `img`: independent speckle with the scene's spectral support, optionally carrying
    the scene's local mean-brightness map (w x w boxcar of intensity)."""
    n = cgauss(img.shape, rng)
    if texture:
        from scipy.ndimage import uniform_filter
        n = n * np.sqrt(uniform_filter(np.abs(img).astype(np.float64) ** 2, w)).astype(np.float32)
    return shape_like(n, img)


def inject_motion(img, x_of_u, lo, hi):
    """Impose a common azimuth displacement history BEFORE looks are formed. x_of_u(u): image displacement in pixels at
    slow time u in [0, 1) across the occupied band [lo, hi). A scatterer displaced by x while frequency f is being
    collected acquires the phase -2*pi*x*df, so the spectrum is multiplied by exp(-i*2*pi*cumsum(x)/N)."""
    N = img.shape[1]; u = (np.arange(N) - lo) / (hi - lo)
    x = np.where((u >= 0) & (u < 1), x_of_u(np.clip(u, 0, 1)), 0.0)
    ph = np.exp(-2j * np.pi * np.cumsum(x) / N).astype(np.complex64)
    return sf.ifft(sf.ifftshift(spectrum(img) * ph[None], axes=1), axis=1, workers=WORKERS)


def look_mean(x_of_u, bank, lo, hi, taper=np.hanning):
    """Displacement each look should show: the taper-power-weighted slow-time mean of x."""
    out = []
    for a, b in bank:
        u = (np.arange(a, b) - lo) / (hi - lo); w = taper(b - a) ** 2
        out.append((w * x_of_u(np.clip(u, 0, 1))).sum() / w.sum())
    return np.array(out)
