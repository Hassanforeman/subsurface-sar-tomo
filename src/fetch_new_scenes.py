#!/usr/bin/env python3
"""fetch_new_scenes.py - download 512 x 2048-pixel windows of two open acquisitions of Giza by byte range (nothing else of the products is read).
Capella CAPELLA_C13_SP_SICD_HH_20241004001939_20241004002012 (int16 I, Q; big-endian) and ICEYE ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP (uint16 amplitude and phase codes).
Usage: fetch_new_scenes.py windows.json iceye_header_bytes outdir     windows.json: {name: {iceye: [row, col], capella: [row, col]}}"""
import json, os, subprocess, sys, tempfile, numpy as np
CAP = "https://capella-open-data.s3.us-west-2.amazonaws.com/data/2024/10/4/CAPELLA_C13_SP_SICD_HH_20241004001939_20241004002012/CAPELLA_C13_SP_SICD_HH_20241004001939_20241004002012.ntf"
ICE = "https://iceye-open-data-catalog.s3.amazonaws.com/data/dwell-precise/ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP/ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP_SLC.tif"
H, W = 512, 2048; CAP_OFF, CAP_COLS = 929, 118909


def ranges(url, spans, par=40):
    """Read many byte ranges with curl; every length is checked."""
    with tempfile.TemporaryDirectory() as d:
        for i in range(0, len(spans), 600):
            part = spans[i:i + 600]; cfg = os.path.join(d, "c")
            open(cfg, "w").write("\n".join(f'url="{url}"\nrange="{a}-{b - 1}"\noutput="{d}/{i + j}"\nfail\nretry=5\nsilent\nshow-error\n' + ("next\n" if j < len(part) - 1 else "") for j, (a, b) in enumerate(part)))
            subprocess.run(["curl", "-Z", "--parallel-max", str(par), "-K", cfg], check=True)
        out = [open(f"{d}/{i}", "rb").read() for i in range(len(spans))]
    assert all(len(o) == b - a for o, (a, b) in zip(out, spans)); return out


def capella(r, c):
    r0, c0 = r - H // 2, c - W // 2; b = ranges(CAP, [(CAP_OFF + 4 * ((r0 + i) * CAP_COLS + c0), CAP_OFF + 4 * ((r0 + i) * CAP_COLS + c0 + W)) for i in range(H)])
    return np.frombuffer(b"".join(b), ">i2").reshape(H, W, 2).astype(np.int16)


def iceye(r, c, page):
    r0, c0 = r - H // 2, c - W // 2; n = -(-page.shape[1] // 512); R = range(r0 // 512, (r0 + H - 1) // 512 + 1); C = range(c0 // 512, (c0 + W - 1) // 512 + 1)
    t = ranges(ICE, [(page.dataoffsets[i * n + j], page.dataoffsets[i * n + j] + 512 * 512 * 4) for i in R for j in C], 8)
    m = np.stack([np.frombuffer(x, "<u2").reshape(512, 512, 2) for x in t]).reshape(len(R), len(C), 512, 512, 2).transpose(0, 2, 1, 3, 4).reshape(len(R) * 512, len(C) * 512, 2)
    a, b = r0 - R[0] * 512, c0 - C[0] * 512; return m[a:a + H, b:b + W]


if __name__ == "__main__":
    import tifffile
    win, page, out = json.load(open(sys.argv[1])), tifffile.TiffFile(sys.argv[2]).pages[0], sys.argv[3]; os.makedirs(out, exist_ok=True)
    for k, w in win.items():
        for s in ("capella", "iceye"):
            f = f"{out}/{s}_{k}.npy"
            if s in w and not os.path.exists(f): np.save(f, capella(*w[s]) if s == "capella" else iceye(*w[s], page)); print(s, k, flush=True)
