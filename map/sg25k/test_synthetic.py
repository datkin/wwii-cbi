"""End-to-end test of pages -> stitch.py -> georef.py on a synthetic JACAR-style split shot.

The "sheet" is the Singapore island window of the warped HIND 1076 sheet 3L (cache/maps/warped/hind1076_3L_3857.tif,
25 m/px, EPSG:3857), upscaled x3 so the pages have the size of real scans. It is cut into a 3 x 2 grid of
overlapping pages, each rotated (up to 1.5 deg) and rescaled (0.5%) like a hand-held split shot, with a fake
grey footer. Ground truth is known, so control points are projected into the mosaic exactly, then jittered by
1.5 px. A correct pipeline returns an RMS of a few tens of metres at this (coarse) source resolution.
usage: .venv-sg/bin/python -I map/sg25k/test_synthetic.py [--work cache/sg25k_test]
"""
import argparse, csv, json, math, os, subprocess, sys

import cv2
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
R = 6378137.0


def merc(lat, lon):
    return R * math.radians(lon), R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--work", default=os.path.join(ROOT, "cache/sg25k_test")); a = ap.parse_args()
    meta = json.load(open(os.path.join(ROOT, "cache/maps/warped/hind1076_3L_3857.json")))
    X0, Y0, X1, Y1 = meta["bounds_3857"]; res = meta["res"]
    import tifffile   # the warped sheets use a TIFF codec PIL cannot always decode
    im = tifffile.imread(os.path.join(ROOT, "cache/maps/warped", meta["tif"]))
    im = im[..., :3] if im.ndim == 3 else np.repeat(im[..., None], 3, 2)
    wx0, wy1 = merc(1.47, 103.60); wx1, wy0 = merc(1.22, 104.05)
    c0, c1 = int((wx0 - X0) / res), int((wx1 - X0) / res); r0, r1 = int((Y1 - wy1) / res), int((Y1 - wy0) / res)
    UP = 3.0
    sheet = cv2.resize(cv2.cvtColor(im[r0:r1, c0:c1], cv2.COLOR_RGB2BGR), None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
    sres = res / UP; sx0, sy1 = X0 + c0 * res, Y1 - r0 * res          # sheet pixel (u, v) -> (sx0 + u*sres, sy1 - v*sres)
    Hs, Ws = sheet.shape[:2]
    pg = os.path.join(a.work, "pages"); os.makedirs(pg, exist_ok=True)
    rng = np.random.default_rng(7)
    nc, nr = 3, 2; tw, th = int(Ws / nc * 1.8), int(Hs / nr * 1.6)
    rows, truth = [], {}
    k = 0
    for r in range(nr):
        for c in range(nc):
            k += 1
            cx = (c + .5) * Ws / nc; cy = (r + .5) * Hs / nr
            ang = rng.uniform(-1.5, 1.5); sc = 1 + rng.uniform(-.005, .005)
            # page pixel p -> sheet pixel: rotate/scale about the page centre, centred at (cx, cy)
            M = cv2.getRotationMatrix2D((tw / 2, th / 2), ang, sc); M[:, 2] += [cx - tw / 2, cy - th / 2]
            Minv = cv2.invertAffineTransform(M)
            page = cv2.warpAffine(sheet, Minv, (tw, th), flags=cv2.INTER_LINEAR, borderValue=(250, 250, 250))
            page[int(th * .94):] = (120, 120, 120)              # fake JACAR footer
            cv2.imwrite(os.path.join(pg, f"p-{k:03d}.png"), page)
            rows.append({"page": k, "file": "synthetic", "w": tw, "h": th, "mode": "RGB", "ink": 0, "kind": "tile"}); truth[k] = M
    with open(os.path.join(a.work, "pages.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    py = sys.executable
    subprocess.run([py, "-I", os.path.join(HERE, "stitch.py"), "--cache", a.work, "--scale", "0.35", "--min-inliers", "60"], check=True)
    st = json.load(open(os.path.join(a.work, "stitch.json")))
    T1 = np.array(st["transforms"]["1"]); off = np.array(st["offset"])
    M1inv = cv2.invertAffineTransform(truth[1])                           # sheet -> page 1
    pts = list(csv.DictReader(open(os.path.join(HERE, "gcp_hills.csv"))))
    out = []
    for p in pts:
        X, Y = merc(float(p["lat"]), float(p["lon"]))
        u, v = (X - sx0) / sres, (sy1 - Y) / sres
        if not (0 <= u < Ws and 0 <= v < Hs):
            continue
        q = M1inv @ [u, v, 1]; m = T1 @ [q[0], q[1], 1] - off + rng.normal(0, 1.5, 2)
        out.append(dict(p, px=round(float(m[0]), 1), py=round(float(m[1]), 1)))
    gc = os.path.join(a.work, "gcps.csv")
    with open(gc, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    subprocess.run([py, "-I", os.path.join(HERE, "georef.py"), "--cache", a.work, "--gcps", gc, "--out", a.work, "--zmin", "11", "--zmax", "13"], check=True)
    rep = json.load(open(os.path.join(a.work, "georef.json")))["report"]
    print("TEST: stitch seam mean", st["seam_mean_px"], "px; georef RMS", rep["rms_m"], "m (expected about", round(1.5 * sres), "m from the 1.5 px jitter)")


if __name__ == "__main__":
    main()
