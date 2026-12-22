#!/usr/bin/env python3
"""tests_new_scenes.py - tests AA to AG on two long-dwell acquisitions of Giza. Rules: docs/PREREGISTRATION_NEW_SCENES_2026-12-22.md.
Statistics are those of tests S and U (tests_s_to_w.py), unchanged. Usage:
  tests_new_scenes.py AA|AB|AF|AG <sensor>_<window>  |  AD <sensor>_<window> <1|2|4>  |  AE <sensor>_<window> <10|11>  |  null <0..3>  |  step0  |  selftest       (SAR_NEW: folder of the windows; SAR_OUT: output)"""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tests_s_to_w as tw
lp = tw.lp; NEW = os.environ.get("SAR_NEW", "data/new"); SENSORS = ("capella", "iceye")
AMP_SCALE, PH_SCALE = 0.00039535450282336611, 9.5875262183254544e-05        # ICEYE band scales; stored amplitude is |A|^0.25


def load(key):
    """512 x 2048 complex window."""
    a = np.load(f"{NEW}/{key}.npy").astype(np.float32)
    z = a[..., 0] + 1j * a[..., 1] if key.startswith("capella") else (a[..., 0] * AMP_SCALE) ** 4 * np.exp(1j * (a[..., 1] * PH_SCALE - np.pi))
    return (z / np.sqrt((np.abs(z) ** 2).mean())).astype(np.complex64)


def cut_band(z, q=1, part=None):
    """Central 512 x 512 pixels, with the azimuth band limited to its central 1/q (or to its first or second half). Grid, footprint and patches never change."""
    lo, hi = lp.support(z); n = z.shape[1]; S = lp.spectrum(z); h = (hi - lo) / (2 * q); c = (lo + hi) / 2; a, b = c - h, c + h
    if part is not None: a, b = (lo, c) if part == 0 else (c, hi)
    a, b = int(round(a)), int(round(b))
    if q > 1 or part is not None: S = S.copy(); S[:, :a] = 0; S[:, b:] = 0; z = np.fft.ifft(np.fft.ifftshift(S, axes=1), axis=1).astype(np.complex64)
    k = n // 2 - 256; return z[:, k:k + 512], round(a * 512 / n), round(b * 512 / n)


def u_two(im, lo, hi, deg=0):
    """Test U, primary configuration, two-sided: stacked and patch statistic, |peak|, strongest |z| at two cells or deeper."""
    n, w, sf, est = tw.UCONF["primary"]; m, s = lp.pair_bank(lo, hi, n, w, sf); sp = lp.spectrum(im); r, c = lp.grid(*im.shape)
    dy, dx = lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, s), r, c, est); Y = resid(dx + 1j * dy, deg)
    z = np.linspace(-n / 2, n / 2, 599); T = lp.focus(Y, z); g = np.abs(z) >= tw.GUARD; p = T.sum(0)
    return [float(p[g].max() / np.median(p[g])), float(np.mean(T[:, g].max(1) / np.median(T[:, g], 1))), float(abs(z[p.argmax()])), float(abs(z[g][p[g].argmax()]))]


def resid(Y, deg): return lp.poly_resid(Y.real, deg) + 1j * lp.poly_resid(Y.imag, deg)


def u_test(im, lo, hi, nsur, seed, deg=0, draw=None):
    rng = np.random.default_rng(seed); real = u_two(im, lo, hi, deg); N = np.array([u_two(draw(rng) if draw else lp.surrogate(im, rng), lo, hi, deg) for _ in range(nsur)])
    p = [tw.pval(real[j], N[:, j]) for j in (0, 1)]
    return dict(real=real, band=[lo, hi], nsur=nsur, p=p, p_window=min(1., 2 * min(p)), null_q=np.quantile(N, [.05, .5, .95], 0).tolist(), Z=[float((real[j] - np.median(N[:, j])) / np.subtract(*np.percentile(N[:, j], [75, 25]))) for j in (0, 1)])


def seed(*k): return [81] + [sum(map(ord, x)) * 1000 + len(x) if isinstance(x, str) else int(x) for x in k]


def run(test, key, q=1, nsur=None):
    part = q - 10 if q >= 10 else None                                                                  # 10, 11: first and second half of the band (test AE iii)
    if test in ("AA", "AD", "AE"): im, lo, hi = cut_band(load(key), 1 if part is not None else q, part); o = u_test(im, lo, hi, nsur or (999 if test == "AA" else 199), seed(test, key, q))
    elif test == "AB":
        im, lo, hi = cut_band(load(key)); o = {}
        for e in ("phasecorr", "ncc"):
            rng = np.random.default_rng(seed(test, key, e == "ncc")); real = tw.s_stats(im, lo, hi, rng, est=e); N = np.array([tw.vec(tw.s_stats(lp.surrogate(im, rng), lo, hi, rng, est=e)) for _ in range(nsur or (999 if "khafre" in key else 499))])
            p, m = tw.max_stat_p(tw.vec(real), N); o[e] = dict(real=real, p_max=p, max_z=m, p_each={f"{n}:{s}": tw.pval(tw.vec(real)[3 * i + j], N[:, 3 * i + j]) for i, n in enumerate(tw.NS) for j, s in enumerate(("legacy", "full", "unpinned"))})
    elif test == "AF":
        import tests_y_z as ty
        im, lo, hi = cut_band(load(key)); o = dict(drift=u_test(im, lo, hi, 499, seed(test, key, 0), deg=2))
        for f in (1, 2): d, info = ty.family(im, f == 2); o[f"Y{f}"] = dict(info, **u_test(im, lo, hi, 499, seed(test, key, f), draw=d))
    elif test == "AG":
        im, lo, hi = cut_band(load(key)); rng = np.random.default_rng(seed(test, key)); n, w, sf, est = tw.UCONF["primary"]; m, s = lp.pair_bank(lo, hi, n, w, sf); r, c = lp.grid(*im.shape); z = np.linspace(-n / 2, n / 2, 599); g = np.abs(z) >= tw.GUARD; o = dict(rows=[])
        prof = lambda Y: lp.focus(resid(Y, 0), z).sum(0); top = lambda p: abs(z[g][p[g].argmax()])
        def one(D, cy, ph, base=im):
            x = lambda u: D * np.cos(2 * np.pi * cy * u + ph); sp = lp.spectrum(lp.inject_motion(base, x, lo, hi) if D else base); dy, dx = lp.pair_shifts(lp.looks(sp, m), lp.looks(sp, s), r, c, est); return dx + 1j * dy, x
        for cy in (4.5, 5.):
            for D in (0., .25, .5, 1., 2., 4., 8.):
                h = 0; tg = []
                for _ in range(40):
                    ph = rng.uniform(0, 2 * np.pi); base = im if D else lp.surrogate(im, rng); Y, _x = one(D, cy, ph, base); x = lambda u: np.cos(2 * np.pi * cy * u + ph); t = top(prof((lp.look_mean(x, s, lo, hi) - lp.look_mean(x, m, lo, hi))[None].astype(complex))); h += abs(top(prof(Y)) - t) <= .5; tg.append(t)
                o["rows"].append(dict(cycles=cy, D=D, hits=int(h), of=40, target=float(np.median(tg))))
    name = f"test_{test}_{key}" + (f"_q{q}" if test in ("AD", "AE") else ""); tw.save(name, dict(o, test=test, window=key, q=q)); return o


def step0():
    """Focusing check of the ICEYE image: first against second half of the band, registered on the five sharpest of twelve bright points."""
    out = []
    for i in range(12):
        im, lo, hi = cut_band(load(f"iceye_p{i:02d}")); a = np.abs(im) ** 2; r, c = np.unravel_index(a.argmax(), a.shape); r0, c0 = min(max(r - 32, 0), 448), min(max(c - 32, 0), 448); h = [np.abs(cut_band(load(f"iceye_p{i:02d}"), 1, j)[0])[r0:r0 + 64, c0:c0 + 64] for j in (0, 1)]
        dy, dx = lp.shift_batch(h[0], h[1], "ncc"); out.append(dict(point=i, peak_to_mean=float(a.max() / a.mean()), dx=float(dx), dy=float(dy)))
    best = sorted(out, key=lambda q: -q["peak_to_mean"])[:5]; m = float(np.median([abs(q["dx"]) for q in best])); tw.save("test_new_step0", dict(points=out, used=[q["point"] for q in best], median_abs_dx=m, passed=m < .5)); print(out, m)


def null(block, n=25, nsur=99):
    """False-alarm check: synthetic speckle images with the same steps."""
    out = []
    for i in range(n):
        rng = np.random.default_rng([82, block, i]); im = tw.bandlimit(lp.cgauss((512, 512), rng)); lo, hi = lp.support(im); out.append(u_test(im, lo, hi, nsur, [83, block, i])["p"])
    tw.save(f"test_AAnull_{block}", dict(p=out, nsur=nsur))


def selftest():
    rng = np.random.default_rng(5); z = np.fft.ifft(np.fft.ifftshift(np.where(np.abs(np.arange(2048) - 1024) < 840, 1, 0) * np.fft.fftshift(np.fft.fft(lp.cgauss((512, 2048), rng), axis=1), axes=1), axes=1), axis=1).astype(np.complex64)
    for a in ((1, None), (2, None), (4, None), (1, 0), (1, 1)): im, lo, hi = cut_band(z, *a); print(a, im.shape, "band", lo, hi, "stat", [round(v, 2) for v in u_two(im, lo, hi)], "drift removed", [round(v, 2) for v in u_two(im, lo, hi, 2)])
    im, lo, hi = cut_band(z); assert np.allclose(im, z[:, 768:1280]); print("p", u_test(im, lo, hi, 9, 1)["p"]); print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "selftest": selftest()
    elif a[0] == "null": null(int(a[1]))
    elif a[0] == "step0": step0()
    else: run(a[0], a[1], int(a[2]) if len(a) > 2 else 1)
    print(*a, "done", flush=True)
