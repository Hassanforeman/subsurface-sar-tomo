#!/usr/bin/env python3
"""explore_x_checks.py - exploratory checks added after test X: (1) gain on homogeneous speckle at separation 0.20 in 6,400 fresh patches;
(2) sparse points by placement, and the covariance condition of the speckle proposition; (3) the check of (1) repeated through the phase-history
simulator of test X in both geometries ((1) uses the image-domain operator of test T). Usage: explore_x_checks.py speckle | points | speckle_ph"""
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


def speckle_ph(sch="pair32_s20", images=100):
    """As speckle(), but the ground is imaged by test X's phase-history simulator (corrected image), with the image-domain operator alongside on the same ground.
    Intervals resample whole images, because the 64 patches of one image are not independent."""
    out = {}
    for si, sc in enumerate(tx.GEO):
        S = tx.Sar(tx.GEO[sc]); q = np.exp(-2j * np.pi * S.x ** 2 / (tx.LAM * S.R)).astype(np.complex64)[None]; g = S.R / S.V / S.dx
        lo, hi = lp.support(S.image(tx.ground("speckle", (512, 1024), np.random.default_rng(40))) * q); res = {}
        for r in range(images):
            a = tx.ground("speckle", (512, 1024), np.random.default_rng([63, si, r])); im0 = S.image(a) * q; Y0 = tx.series(lp.spectrum(im0), sch, "ncc", lo, hi, rc)
            for c in (1, 2, 3):
                f = c / S.T; v = 1. / g; x = lambda w: np.cos(2 * np.pi * f * (.5 - w) * S.T); d = tx.ideal(x, sch, lo, hi); n = d @ d
                Y = tx.series(lp.spectrum(S.image(a, lambda t: v / (2 * np.pi * f) * np.sin(2 * np.pi * f * t)) * q), sch, "ncc", lo, hi, rc); YT = tx.series(lp.spectrum(lp.inject_motion(im0, x, lo, hi)), sch, "ncc", lo, hi, rc)
                res.setdefault(c, []).append((Y @ d / n, YT @ d / n, Y0 @ d / n))
            if r % 10 == 9: print(sc, r + 1, flush=True)
        for c, v in res.items():
            A = np.array(v); pick = np.random.default_rng([64, si, c]).integers(images, size=(1000, images)); ci = lambda B: [float(np.median(B)), *map(float, np.quantile([np.median(B[p]) for p in pick], [.05, .95]))]
            out[f"{sc} c{c}"] = dict(n=int(A[:, 0].size), phase_history=ci(A[:, 0]), image_domain=ci(A[:, 1]), still=ci(A[:, 2]), moving_minus_still_mean=float((A[:, 0] - A[:, 2]).mean()), mean_se=float((A[:, 0] - A[:, 2]).mean(1).std(ddof=1) / images ** .5))
    json.dump(out, open(f"{OUT}/explore_speckle_phase_history.json", "w"), indent=1); print(json.dumps(out, indent=1))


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
