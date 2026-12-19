"""Trace the railway between the railway mileposts I read by eye (points_read.csv, class ms_fmsr) plus its two sheet-edge
exits, as a least-cost path through black ink. The single-track symbol is a pair of thin black casings with solid
alternate blocks between them, so a closed-then-opened black mask marks it strongly.

Cost per pixel: 1 on the railway band mask (black ink closed along the anchor chord with a 41 px line kernel, so the
spaced solid blocks join up), 4 on other black ink, 30 elsewhere, plus 1 per 100 px of distance from the chord.
Anchors are first snapped to the nearest band pixel within 60 px. Path search runs on a window around each anchor pair (skimage.graph.route_through_array).
Writes cache/tactical/sungkai/rail_px.json (one polyline, sheet px).
Usage: python3 -I map/tactical/trace_rail.py
"""
import csv, json, os, sys
import numpy as np
import cv2
from skimage.graph import route_through_array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

# railway exits read from the crops: top edge N of Sungkai ('Bikam' direction) and bottom edge S of milepost 181
TOP = (3264, 1507)
BOTTOM = (9033, 11800)


def main():
    rows = [r for r in csv.DictReader(open(os.path.join(C.OUT, "points_read.csv"))) if r["class"] == "ms_fmsr"]
    rows.sort(key=lambda r: float(r["value"]))
    anchors = [TOP] + [(float(r["px"]), float(r["py"])) for r in rows] + [BOTTOM]
    f = C.full()
    path = []
    snapped = []
    for (ax, ay), (bx, by) in zip(anchors[:-1], anchors[1:]):
        pad = 150
        x0, y0 = int(min(ax, bx)) - pad, int(min(ay, by)) - pad
        x1, y1 = int(max(ax, bx)) + pad, int(max(ay, by)) + pad
        x0, y0 = max(0, x0), max(0, y0)
        c = np.asarray(f[y0:y1, x0:x1]).astype(np.int16)
        V = c.max(-1); S = V - c.min(-1)
        blk = ((V < 115) & (S < 24)).astype(np.uint8)
        # the solid blocks of the single-track symbol are spaced along the line: close with a line kernel along the
        # anchor chord (bridges the white gaps along the railway, not across it), then a small disk closing/opening
        ang = np.arctan2(by - ay, bx - ax); ln = np.zeros((41, 41), np.uint8)
        cv2.line(ln, (int(round(20 - 20 * np.cos(ang))), int(round(20 - 20 * np.sin(ang)))),
                 (int(round(20 + 20 * np.cos(ang))), int(round(20 + 20 * np.sin(ang)))), 1, 1)
        band = cv2.morphologyEx(blk, cv2.MORPH_CLOSE, ln)
        band = cv2.morphologyEx(cv2.morphologyEx(band, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), cv2.MORPH_OPEN,
                                cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        # weak prior towards the chord (railways run nearly straight between mileposts): +1 per 100 px off the chord
        yy, xx = np.mgrid[0:blk.shape[0], 0:blk.shape[1]]
        dch = np.abs((xx + x0 - ax) * np.sin(ang) - (yy + y0 - ay) * np.cos(ang))
        cost = np.full(blk.shape, 30.0); cost[blk > 0] = 4; cost[band > 0] = 1
        cost += dch / 100

        def snap(px, py):
            ys, xs = np.nonzero(band)
            if len(xs) == 0:
                return int(py - y0), int(px - x0)
            d = np.hypot(xs - (px - x0), ys - (py - y0)); i = d.argmin()
            return (int(ys[i]), int(xs[i])) if d[i] <= 60 else (int(py - y0), int(px - x0))
        s, e = snap(ax, ay), snap(bx, by)
        idx, _ = route_through_array(cost, s, e, fully_connected=True, geometric=True)
        seg = [(x + x0, y + y0) for y, x in idx]
        snapped.append((s[1] + x0, s[0] + y0))
        path += seg if not path else seg[1:]
    p = np.array(path, float)
    # light smoothing of the pixel staircase
    k = 7
    sm = np.vstack([np.convolve(p[:, i], np.ones(k) / k, mode="same") for i in (0, 1)]).T
    sm[:k] = p[:k]; sm[-k:] = p[-k:]
    json.dump(dict(px=sm.round(1).tolist(), anchors=anchors, snapped=snapped), open(os.path.join(C.CACHE, "rail_px.json"), "w"))
    print(len(p), "path px; length", round(float(np.hypot(*np.diff(sm, axis=0).T).sum()) * C.M_PER_PX / 1609.34, 2), "miles")


if __name__ == "__main__":
    main()
