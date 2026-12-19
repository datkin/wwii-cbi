"""Building squares (solid black near-square symbols) at full resolution -> cache/tactical/sungkai/buildings_px.npy.

Neutral black (max channel < 105, chroma < 24), opened with a 9x9 square (removes lettering strokes, the brown grid,
contour/stream crossings and dotted boundaries), then components of 81-900 px (about 25-80 m on the ground),
aspect 0.5-2 and fill >= 0.6. Candidates that are part of a larger shape in the 5x5-opened ink (bold lettering such as forest-reserve names) are rejected.
False positives that remain: some numerals and railway single-track dashes.
Usage: python3 -I map/tactical/extract_buildings.py
"""
import os, sys
import numpy as np
import cv2
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402


def main():
    f = C.full()
    H, W = f.shape[:2]
    face = C.neat_mask((H // 8, W // 8), 8)
    pts = []
    band, pad = 2000, 40
    for y0 in range(0, H, band):
        a, b = max(0, y0 - pad), min(H, y0 + band + pad)
        c = np.asarray(f[a:b]).astype(np.int16)
        V = c.max(-1); S = V - c.min(-1)
        blk = ((V < 105) & (S < 24)).astype(np.uint8)
        op = cv2.morphologyEx(blk, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
        # the same ink opened only 5x5 (drops thin casings and dotted lines, keeps whole bold letters)
        op5 = cv2.morphologyEx(blk, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        lab5, _ = ndi.label(op5)
        size5 = np.bincount(lab5.ravel())
        lab, n = ndi.label(op)
        for i, so in enumerate(ndi.find_objects(lab), 1):
            hh, ww = so[0].stop - so[0].start, so[1].stop - so[1].start
            area = int((lab[so] == i).sum())
            l5 = lab5[so][lab[so] == i]
            parent = np.bincount(l5[l5 > 0]).argmax() if (l5 > 0).any() else 0
            letter = parent and size5[parent] > 2.2 * area  # blob is part of a bigger stroke shape: lettering
            if 81 <= area <= 900 and 0.5 <= ww / hh <= 2.0 and area / (hh * ww) >= 0.6 and not letter:
                cy, cx = a + (so[0].start + so[0].stop) / 2, (so[1].start + so[1].stop) / 2
                if y0 <= cy < y0 + band and face[int(cy) // 8, int(cx) // 8]:
                    pts.append((cx, cy, ww, hh))
    pts = np.array(pts)
    np.save(os.path.join(C.CACHE, "buildings_px.npy"), pts)
    print(len(pts), "building squares")


if __name__ == "__main__":
    main()
