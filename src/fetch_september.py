#!/usr/bin/env python3
"""fetch_september.py - project fixed ground points into a Capella SICD and download one area around each by byte range.
Usage: fetch_september.py header <url> <folder> | areas <url> <folder> <october folder>     The October header gives the ground points (section 3 of the plan)."""
import json, os, re, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_new_scenes as fn
URL = "https://capella-open-data.s3.us-west-2.amazonaws.com/data/{y}/{m}/{d}/{n}/{n}.ntf"
HAE = 80.


def header(url, out):
    """NITF header and the SICD metadata: image segments as (first byte, rows, columns)."""
    os.makedirs(out, exist_ok=True); h = fn.ranges(url, [(0, 4096)])[0]; HL = int(h[354:360]); n = int(h[360:363]); p = 363; seg = []
    for _ in range(n): seg.append((int(h[p:p + 6]), int(h[p + 6:p + 16]))); p += 16
    for size, length in ((4, 5), (4, 6), (4, 3)):                                                       # graphics, reserved and text segments
        m = int(h[p:p + 3]); p += 3
        for _ in range(m): p += size + length
    nd = int(h[p:p + 3]); p += 3; des = []
    for _ in range(nd): des.append((int(h[p:p + 4]), int(h[p + 4:p + 13]))); p += 13
    o = HL; S = []
    for lh, li in seg:
        ih = fn.ranges(url, [(o, o + lh)])[0]; rows, cols = int(ih[333:341]), int(ih[341:349]); assert rows * cols * 4 == li, (rows, cols, li); S.append([o + lh, rows, cols]); o += lh + li
    xml = b""
    for lh, ld in des:
        d = fn.ranges(url, [(o + lh, o + lh + ld)])[0]; o += lh + ld
        if b"<SICD" in d and not xml: xml = d[d.index(b"<SICD"):]
    open(f"{out}/sicd.xml", "wb").write(xml); json.dump(dict(url=url, segments=S), open(f"{out}/header.json", "w")); return S


def load(folder):
    from sarpy.io.complex.sicd_elements.SICD import SICDType
    return json.load(open(folder + "/header.json")), SICDType.from_xml_string(open(folder + "/sicd.xml", "rb").read())


def rows(url, seg, r0, c0, H, W):
    """H x W samples from row r0, column c0; rows may run over several image segments."""
    sp, first = [], np.cumsum([0] + [s[1] for s in seg])
    for r in range(r0, r0 + H): i = int(np.searchsorted(first, r, "right")) - 1; o, _, C = seg[i]; b = o + 4 * ((r - first[i]) * C + c0); sp.append((b, b + 4 * W))
    return np.frombuffer(b"".join(fn.ranges(url, sp)), ">i2").reshape(H, W, 2).astype(np.int16)


def centres(windows):
    """Centres of the October areas: midway between the south and west windows of each pyramid, and eight open-ground points."""
    W = json.load(open(windows)); T, C = W["targets"], W["controls"]; o = {q: [(T[q + "_S"]["capella"][i] + T[q + "_W"]["capella"][i]) / 2 for i in (0, 1)] for q in ("khufu", "khafre", "menkaure")}
    for c in list(C)[::5][:8]: o[c] = C[c]["capella"]
    return o


def plan(folder, october, windows):
    from sarpy.geometry.point_projection import image_to_ground_geo, ground_to_image_geo
    h, s = load(folder); _, q = load(october); C = centres(windows); g = image_to_ground_geo(np.array([C[k] for k in C], float), q, projection_type="HAE", hae0=HAE); px = ground_to_image_geo(np.asarray(g), s)[0]
    size = []
    for full, a, b in ((1024, q.Grid.Row.SS, s.Grid.Row.SS), (6144, q.Grid.Col.SS, s.Grid.Col.SS)): size.append(full if .8 <= b / a <= 1.2 else int(round(full * a / b / 256)) * 256)
    R, N = sum(x[1] for x in h["segments"]), h["segments"][0][2]; o = {}
    for k, (r, c), ll in zip(C, px, np.asarray(g)): r0, c0 = int(round(r)) - size[0] // 2, int(round(c)) - size[1] // 2; o[k] = dict(row0=r0, col0=c0, rows=size[0], cols=size[1], lat=float(ll[0]), lon=float(ll[1]), inside=bool(r0 >= 0 and c0 >= 0 and r0 + size[0] <= R and c0 + size[1] <= N))
    return h, s, o


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "header": print(header(a[1], a[2]))
    else:
        here = os.path.dirname(os.path.abspath(__file__)); h, s, o = plan(a[1] if len(a) == 3 else a[2], a[-1], here + "/../docs/new_scenes_windows_v2.json"); f = a[1] if len(a) == 3 else a[2]; json.dump(o, open(f + "/areas.json", "w"), indent=1)
        print("spacing", s.Grid.Row.SS, s.Grid.Col.SS, "duration", s.Timeline.CollectDuration); print({k: (v["row0"], v["col0"], v["rows"], v["cols"], v["inside"]) for k, v in o.items()})
        import time; t = time.time()
        for k, v in o.items():
            p = f"{f}/{k}.npy"
            if v["inside"] and not os.path.exists(p) and time.time() - t < 140: np.save(p, rows(h["url"], h["segments"], v["row0"], v["col0"], v["rows"], v["cols"])); print(k, flush=True)
