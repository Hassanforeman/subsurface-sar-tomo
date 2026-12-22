#!/usr/bin/env python3
"""explore_x_checks.py - exploratory checks added after test X: (1) gain on homogeneous speckle at separation 0.20 in 6,400 fresh patches;
(2) sparse points by placement, and the covariance condition of the speckle proposition. Usage: explore_x_checks.py speckle | points"""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp, test_x_phase_history as tx
OUT = os.environ.get("SAR_OUT", "runs"); rc = lp.grid(512, 512)


def speckle(lo=46, hi=468, sch="pair32_s20", images=100):
    res = {}
    for r in range(images):
        im = lp.cgauss((512, 512), np.random.default_rng([61, r])).astype(np.complex64); Y0 = tx.series(lp.spectrum(im), sch, "ncc", lo, hi, rc)
        for c in (1, 2, 3):
            x = lambda w: np.cos(2 * np.pi * c * (.5 - w)); d = tx.ideal(x, sch, lo, hi); y = tx.series(lp.spectrum(lp.inject_motion(im, x, lo, hi)), sch, "ncc", lo, hi, rc)
            res.setdefault(c, []).append((y @ d / (d @ d), Y0 @ d / (d @ d)))
    o = {}
    for c, v in res.items():
        a = np.array(v); g, s = a[:, 0].ravel(), a[:, 1].ravel(); o[str(c)] = dict(gain=tx.med_ci(g), still=tx.med_ci(s), paired=tx.med_ci(g - s), paired_mean=float((g - s).mean()))
    json.dump(o, open(f"{OUT}/explore_speckle_invariance.json", "w")); print(o)


def two(rng):
    """Two points per patch, both clear of its border; total clutter power 0.01 of the two."""
    a = np.zeros((512, 1024), np.complex64)
    for i in range(0, 512, 64):
        for j in range(0, 1024, 128):
            for _ in range(2): a[i + rng.integers(16, 48), j + rng.integers(32, 96)] += np.exp(2j * np.pi * rng.random())
    c = lp.cgauss((512, 1024), rng); return (a + c * np.sqrt(.01 * 2 / (64 * 128) / (np.abs(c) ** 2).mean())).astype(np.complex64)


def points():
    S = tx.Sar(tx.GEO["giza_0308"]); g = S.R / S.V / S.dx; q = np.exp(-2j * np.pi * S.x ** 2 / (tx.LAM * S.R)).astype(np.complex64)[None]
    lo, hi = lp.support(S.image(tx.ground("speckle", (512, 1024), np.random.default_rng(1))) * q); G = dict(two_interior=[], poisson=[]); N = []
    core = (np.arange(512)[:, None] % 64 >= 16) & (np.arange(512)[:, None] % 64 < 48) & (np.arange(1024)[None] % 128 >= 32) & (np.arange(1024)[None] % 128 < 96)
    cnt = lambda P: np.add.reduceat(np.add.reduceat(P.astype(int), np.arange(0, 512, 64), 0), np.arange(0, 1024, 128), 1).ravel()
    for r in range(4):
        for nm in G:
            rng = np.random.default_rng([62, r, nm == "poisson"]); a = two(rng) if nm == "two_interior" else tx.ground("points", (512, 1024), rng); row = []
            if nm == "poisson": P = np.abs(a) > .5; N.append(np.c_[cnt(P), cnt(P & core)])
            for D in (1., 4.):
                v = D / g; f = 2 / S.T; x = lambda w: g * v * np.cos(2 * np.pi * f * (.5 - w) * S.T); sp = lp.spectrum(S.image(a, lambda t: v / (2 * np.pi * f) * np.sin(2 * np.pi * f * t)) * q)
                for h in tx.SCH: d = tx.ideal(x, h, lo, hi); row.append(tx.series(sp, h, "ncc", lo, hi, rc) @ d / (d @ d))
            G[nm].append(np.array(row))
    A, B, N = np.concatenate(G["two_interior"], 1), np.concatenate(G["poisson"], 1), np.concatenate(N); k = (N[:, 0] > 0) & (N[:, 0] == N[:, 1]); o = {}
    o["sparse"] = dict(labels=["adj 1", "p05 1", "p20 1", "adj 4", "p05 4", "p20 4"], two_interior=np.median(A, 1).tolist(), poisson=np.median(B, 1).tolist(), poisson_all_interior=np.median(B[:, k], 1).tolist(),
                       share_no_point=float((N[:, 0] == 0).mean()), share_outside=float((N[:, 0] > N[:, 1]).mean())); o["eta"] = {}
    for s in tx.GEO:
        T = tx.Sar(tx.GEO[s]); C = T.F @ T.F.conj().T; g = T.R / T.V / T.dx
        for c in (1, 2, 4):
            for D in (1., 4., 8.):
                f = c / T.T; e = np.exp(4j * np.pi / tx.LAM * D / g / (2 * np.pi * f) * np.sin(2 * np.pi * f * T.t)); o["eta"][f"{s} c{c} D{D:g}"] = float(np.linalg.norm(C * np.outer(e, e.conj()) - C) / np.linalg.norm(C))
    json.dump(o, open(f"{OUT}/explore_x_checks.json", "w")); print(o)


if __name__ == "__main__": globals()[sys.argv[1]]()
