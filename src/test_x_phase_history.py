#!/usr/bin/env python3
"""test_x_phase_history.py - test X: raw azimuth phase history of vibrating ground, exact focusing, unchanged looks and trackers.

s(t) = sum_j a_j exp{-i 4 pi/lambda [ sqrt(R^2 + (V t - x_j)^2) - u(t) ]};  image I(x) = sum_t s(t) exp{+i 4 pi/lambda sqrt(R^2+(V t-x)^2)}.
u(t) = displacement towards the radar. Each range line is independent (ground motion is far below a range cell)."""
import os, sys, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookpair as lp
LAM = 0.0312
GEO = {"giza_0207": dict(R=635756., V=7688., T=1.2704, dx=0.827), "giza_0308": dict(R=634971., V=7676., T=5.0405, dx=0.209)}


class Sar:
    """Azimuth-only spotlight simulator. Nt pulses over T; image grid n pixels at spacing dx; scatterers on a finer grid."""
    def __init__(s, geo, n=512, over=2):
        s.__dict__.update(geo); s.n = n
        s.x = (np.arange(n) - n / 2) * s.dx
        s.xs = (np.arange(n * over) - n * over / 2) * s.dx / over
        need = 2 * s.V * s.T / (LAM * s.R) * (n * s.dx)                       # cycles across the swath -> pulses for no wrap
        s.Nt = int(np.ceil(1.3 * need / 2) * 2); s.t = (np.arange(s.Nt) + .5) / s.Nt * s.T - s.T / 2
        ph = lambda x: np.exp(-4j * np.pi / LAM * (np.sqrt(s.R ** 2 + (s.V * s.t[:, None] - x[None]) ** 2) - np.sqrt(s.R ** 2 + (s.V * s.t[:, None]) ** 2)))
        s.F = ph(s.xs).astype(np.complex64); s.B = ph(s.x).conj().astype(np.complex64)
        s.occ = 2 * s.V * s.T / (LAM * s.R) * s.dx                            # occupied share of the image's azimuth spectrum

    def image(s, a, u=None):
        """a: (range lines, scatterers) complex; u: callable displacement (m) at time t."""
        raw = a.astype(np.complex64) @ s.F.T
        if u is not None: raw = raw * np.exp(4j * np.pi / LAM * u(s.t)).astype(np.complex64)[None]
        return (raw @ s.B / s.Nt).astype(np.complex64)


# ------------------------------------------------------------------ experiment
SCH = {"adj11": ("a", 11, .8), "pair32_s05": ("p", 32, .05), "pair32_s20": ("p", 32, .20)}
VEL = (4e-6, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1); CYC = (1, 2, 3, 4, 6); FAST = (10., 30., 100.)


def ground(kind, shape, rng, over=2):
    n, m = shape
    if kind == "speckle": return lp.cgauss(shape, rng)
    a = lp.cgauss(shape, rng) * .1 / over ** .5; k = rng.poisson(2 * n * m / over / 64 ** 2)
    a[rng.integers(n, size=k), rng.integers(m, size=k)] += (10 * np.exp(2j * np.pi * rng.random(k))).astype(np.complex64); return a


def run_series(img, sch, est, lo, hi):
    k, n, q = SCH[sch]; r, c = lp.grid(*img.shape); sp = lp.spectrum(img)
    if k == "a":
        b = lp.adjacent_bank(lo, hi, n, q); return lp.poly_resid(np.cumsum(lp.adjacent_increments(lp.looks(sp, b), r, c, est), 1), 2)
    m, s = lp.pair_bank(lo, hi, n, .5, q); return lp.poly_resid(lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, s), r, c, est)[1], 0)


def ideal(x, sch, lo, hi):
    k, n, q = SCH[sch]
    if k == "a": return lp.poly_resid(lp.look_mean(x, lp.adjacent_bank(lo, hi, n, q), lo, hi)[None], 2)[0]
    m, s = lp.pair_bank(lo, hi, n, .5, q); return lp.poly_resid((lp.look_mean(x, s, lo, hi) - lp.look_mean(x, m, lo, hi))[None], 0)[0]


def span(sch):
    k, n, q = SCH[sch]; return n * (1 - q) / (n - (n - 1) * q) if k == "a" else (1 - .5 - q) * n / (n - 1)


def run(scene, kind, reps, out):
    S = Sar(GEO[scene]); rows = []; g = S.R / S.V / S.dx; seed = [31, list(GEO).index(scene), kind == "points"]
    G = [ground(kind, (512, len(S.xs)), np.random.default_rng(seed + [r])) for r in range(reps)]; lo, hi = lp.support(S.image(G[0]))
    def one(imgs, x, meta):
        for sch in SCH:
            for est in ("phasecorr", "ncc"):
                Y = [run_series(im, sch, est, lo, hi) for im in imgs]; idl = ideal(x, sch, lo, hi) if x else None
                z = lp.zaxis(Y[0].shape[1]); pk = []
                for i, y in enumerate(Y):
                    T = lp.focus(lp.analytic(y), z); o = np.random.default_rng(i).permutation(len(y)); pk += [float(z[T[o[j:j + 24]].sum(0).argmax()]) for j in (0, 24)]
                gains = [float(np.median(y @ idl / (idl @ idl))) for y in Y] if x and (idl @ idl) > 1e-12 else None
                rows.append(dict(meta, scheme=sch, est=est, gain=gains, peaks=pk, noise_iqr=float(np.median([np.subtract(*np.percentile(y, [75, 25])) for y in Y])),
                                 ideal_rms=float(np.sqrt((idl ** 2).mean())) if x else None, target=meta["cycles"] * span(sch) if meta["cycles"] else None))
    one([S.image(a) for a in G], None, dict(op="still", cycles=0, v=0, px=0))
    for f, c in [(c / S.T, c) for c in CYC] + [(f, None) for f in FAST]:
        for v in VEL:
            u = lambda t: v / (2 * np.pi * f) * np.sin(2 * np.pi * f * t); x = lambda w: g * v * np.cos(2 * np.pi * f * (.5 - w) * S.T)   # frequency runs against slow time
            cy = f * S.T; m = dict(cycles=cy, v=v, px=g * v, fast=c is None); one([S.image(a, u) for a in G], x, dict(m, op="physical"))
            if c and .5 < g * v < 60: one([lp.inject_motion(S.image(a), x, lo, hi) for a in G], x, dict(m, op="test_T"))
    json.dump(dict(scene=scene, ground=kind, reps=reps, band=[lo, hi], occupied=S.occ, rows=rows), open(out, "w"))


if __name__ == "__main__":
    sc, kd = sys.argv[1:3]; run(sc, kd, int(sys.argv[3]) if len(sys.argv) > 3 else 10, f"{os.environ.get('SAR_OUT', 'runs')}/test_X_{sc}_{kd}.json"); print("X", sc, kd, flush=True)
