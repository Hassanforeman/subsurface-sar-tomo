#!/usr/bin/env python3
"""shared_motion_detector.py - detector A for the shared motion test: follow the six brightest objects through pairs of looks and ask how much of each path one wave explains.
Frozen before the images existed. Usage: shared_motion_detector.py <image folder> <answers.csv>     (files are azimuth first)"""
import csv, glob, os, sys, numpy as np
from scipy.ndimage import maximum_filter, uniform_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
K, SEP, HALF, W, L, CY = 41, .15, .35, (9, 17), 3, np.arange(2.0, 8.01, .2)
QMIN, AMIN, THRESHOLD = .6, .03, 3.2


def tracks(img, n=6):
    """Bright local maxima, best correlation of each, and its shift (azimuth, range) between the two looks of every pair."""
    lo, hi = lp.support(img); e = uniform_filter(np.abs(img) ** 2, (5, 7), mode="wrap"); pk = maximum_filter(e, (17, 25)) == e; pk[:12] = pk[-12:] = 0; pk[:, :20] = pk[:, -20:] = 0
    yx = np.argwhere(pk); yx = yx[np.argsort(e[pk])[::-1][:n]]; sp = lp.spectrum(img); m, s = lp.pair_bank(lo, hi, K, HALF, SEP); A, B = lp.looks(sp, m), lp.looks(sp, s); hy, hx = W[0] // 2, W[1] // 2; X = np.zeros((len(yx), 2, K)); Q = np.zeros(len(yx))
    for i, (y, x) in enumerate(yx):
        a = A[:, y - hy:y + hy + 1, x - hx:x + hx + 1]; a = a - a.mean((1, 2), keepdims=True); top = []
        for q in range(2):
            C = []
            for l in range(-L, L + 1): dy, dx = (l, 0) if q else (0, l); b = B[:, y + dy - hy:y + dy + hy + 1, x + dx - hx:x + dx + hx + 1]; b = b - b.mean((1, 2), keepdims=True); C.append((a * b).sum((1, 2)) / np.sqrt((a * a).sum((1, 2)) * (b * b).sum((1, 2)) + 1e-12))
            C = np.array(C); j = np.clip(C.argmax(0), 1, 2 * L - 1); k = np.arange(K); l_, c_, r_ = C[j - 1, k], C[j, k], C[j + 1, k]; d = l_ - 2 * c_ + r_
            X[i, q] = j - L + np.clip(.5 * (l_ - r_) / np.where(np.abs(d) < 1e-9, 1e-9, d), -1, 1); top.append(C.max(0).mean())
        Q[i] = max(top)
    return yx, Q, X, (hi - lo) / img.shape[1]


u = np.arange(K) / K; SWEEP = 1 - HALF - SEP
BASIS = [np.linalg.qr(np.c_[np.ones(K), np.cos(2 * np.pi * c * SWEEP * u), np.sin(2 * np.pi * c * SWEEP * u)])[0] for c in CY]


def decide(yx, Q, X):
    best = (-9., 0, 0, 0.)
    for i in range(len(yx)):
        if Q[i] < QMIN: continue
        for q in range(2):
            y = X[i, q]; r0 = ((y - y.mean()) ** 2).sum(); r = np.array([((y - b @ (b.T @ y)) ** 2).sum() for b in BASIS]); k = int(r.argmin()); s = float(np.log((r0 - r[k]) / (r[k] + K * .004 ** 2)))
            if np.sqrt(2 * (r0 - r[k]) / K) >= AMIN and s > best[0]: best = (s, int(yx[i][0]), int(yx[i][1]), float(CY[k]))
    return best


if __name__ == "__main__":
    with open(sys.argv[2], "w", newline="") as f:
        w = csv.writer(f); w.writerow(["image", "row", "col", "cycles", "moving"])
        for i, p in enumerate(sorted(glob.glob(sys.argv[1] + "/img_*.npy"))):
            yx, Q, X, occ = tracks(np.load(p).T); s, y, x, c = decide(yx, Q, X); w.writerow([i, x, y, round(c / occ, 4), int(s > THRESHOLD)])
