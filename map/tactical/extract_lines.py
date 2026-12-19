"""Line layers of the Sungkai sheet at full resolution: red-band roads, black double-line roads/tracks and railway,
blue rivers and streams. Writes raw (pre-edit) traces to cache/tactical/sungkai/lines_raw.json (pixel space);
build_layers.py applies edits.geojson and writes the GeoJSON.

Masks (full res, 2.68 m/px):
  red-band roads: red-brown ink (R-B > 22, R-G > 6, R < 150) minus the fitted 1000-yd grid lines (drawn 11 px wide),
      closed 5x5 then opened with a 13 px disk: only bands >= ~13 px (35 m drawn) survive. Contours (3-5 px) and the grid
      go; big grid numerals survive but are dropped by length.
  black double lines: neutral black (max < 115, chroma < 24) closed with an 11 px disk (fills the gap between the two thin
      casings), opened with a 7 px disk (drops single lines). Each traced centreline is classified by the black fill
      fraction in a 13 px corridor and by how continuous that fill is:
        rail  : fill >= 0.50 (the single-track symbol has solid alternate blocks between its casings)
        uncl  : fill 0.28-0.50 and continuous (two solid casings)
        cart  : dashed (gaps along the line)
  water: blue ink (B > R+12, B > G-8), components >= 60 px; skeleton; drawn width from the distance transform:
        river if median drawn width >= 7 px (~19 m), else stream.
Each layer: skeletonise -> trace polylines -> prune spurs -> join gaps (lettering, bridges) -> drop short pieces.
Usage: python3 -I map/tactical/extract_lines.py   (about 5-10 min; run in the background)
"""
import json, os, sys, time
import numpy as np
import cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import lines as L  # noqa: E402


def disk(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))


def corridor_profile(mask, poly, half=6, step=3):
    """Sample a mask across a polyline: per-station fill fraction in a +-half px window perpendicular to the line."""
    p = np.asarray(poly)
    seg = np.diff(p, axis=0); sl = np.hypot(*seg.T); cum = np.concatenate([[0], np.cumsum(sl)])
    if cum[-1] < step:
        return np.array([])
    s = np.arange(0, cum[-1], step)
    x = np.interp(s, cum, p[:, 0]); y = np.interp(s, cum, p[:, 1])
    dx = np.gradient(x); dy = np.gradient(y); n = np.hypot(dx, dy) + 1e-9
    nx, ny = -dy / n, dx / n
    offs = np.arange(-half, half + 1)
    X = np.clip(np.round(x[:, None] + nx[:, None] * offs).astype(int), 0, mask.shape[1] - 1)
    Y = np.clip(np.round(y[:, None] + ny[:, None] * offs).astype(int), 0, mask.shape[0] - 1)
    return mask[Y, X].mean(1)


def vect(mask, min_spur, max_gap, min_len, angle=40):
    t = time.time()
    sk = skeletonize(mask > 0)
    ls = L.trace(sk)
    ls = L.merge_chains(ls)
    ls = L.prune(ls, min_spur)
    ls, nj = L.join_gaps(ls, max_gap, angle) if max_gap else (ls, 0)
    ls = [l for l in ls if L.length(l) >= min_len]
    print(f"  {len(ls)} lines, {nj} gaps joined, {time.time() - t:.0f}s", flush=True)
    return ls


def main():
    f = C.full()
    H, W = f.shape[:2]
    face = C.neat_mask((H, W), 1)
    out = {}
    print("masks...", flush=True)
    red = np.zeros((H, W), np.uint8); blk = np.zeros((H, W), np.uint8); blue = np.zeros((H, W), np.uint8)
    for y0 in range(0, H, 2000):
        c = np.asarray(f[y0:y0 + 2000]).astype(np.int16)
        r, g, b = c[..., 0], c[..., 1], c[..., 2]
        V = c.max(-1); S = V - c.min(-1)
        red[y0:y0 + 2000] = (r - b > 22) & (r - g > 6) & (r < 150)
        blk[y0:y0 + 2000] = (V < 115) & (S < 24)
        blue[y0:y0 + 2000] = (b > r + 12) & (b > g - 8)
    red &= face; blk &= face; blue &= face
    gm = L.grid_mask((H, W), width=11)

    print("red-band roads", flush=True)
    rr = red.copy(); rr[gm] = 0
    rr = cv2.morphologyEx(rr, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    rr = cv2.morphologyEx(rr, cv2.MORPH_OPEN, disk(13))
    # restore continuity where the grid crossed the road
    rr = cv2.morphologyEx(rr, cv2.MORPH_CLOSE, disk(15))
    ls = vect(rr, min_spur=60, max_gap=150, min_len=300)
    out["road_red"] = [dict(px=l.round(1).tolist(), width_px=float(np.median(corridor_profile(rr, l, 15)) * 31)) for l in ls]

    print("black double lines", flush=True)
    bb = blk.copy(); bb[gm & (blk == 0)] = 0
    band = cv2.morphologyEx(bb, cv2.MORPH_CLOSE, disk(11))
    band = cv2.morphologyEx(band, cv2.MORPH_OPEN, disk(7))
    band[rr > 0] = 0  # the trunk road casings
    ls = vect(band, min_spur=40, max_gap=60, min_len=150, angle=30)
    recs = []
    for l in ls:
        prof = corridor_profile(blk, l, 6)
        if len(prof) == 0:
            continue
        fill = float(prof.mean()); gaps = float((prof < 0.12).mean())
        cls = "rail" if fill >= 0.50 else ("uncl" if gaps < 0.12 else "cart")
        recs.append(dict(px=l.round(1).tolist(), fill=round(fill, 3), gap_frac=round(gaps, 3), cls=cls))
    out["black"] = recs

    print("water", flush=True)
    lab, n = ndi.label(blue, structure=np.ones((3, 3)))
    sz = np.bincount(lab.ravel()); keep = sz >= 60; keep[0] = False
    wm = keep[lab].astype(np.uint8)
    wm = cv2.morphologyEx(wm, cv2.MORPH_CLOSE, disk(5))
    dt = cv2.distanceTransform(wm, cv2.DIST_L2, 3)
    ls = vect(wm, min_spur=25, max_gap=45, min_len=80, angle=50)
    recs = []
    for l in ls:
        p = np.round(l).astype(int)
        w = 2 * np.median(dt[np.clip(p[:, 1], 0, H - 1), np.clip(p[:, 0], 0, W - 1)])
        recs.append(dict(px=l.round(1).tolist(), width_px=round(float(w), 1), cls="river" if w >= 7 else "stream"))
    out["water"] = recs
    json.dump(out, open(os.path.join(C.CACHE, "lines_raw.json"), "w"))
    print({k: len(v) for k, v in out.items()})


if __name__ == "__main__":
    main()
