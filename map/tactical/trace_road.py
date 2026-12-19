"""Trace the trunk road (Ipoh-Kuala Lumpur, the 'all-weather, two or more lanes' red-band class) through the Perak
milestones I read by eye (points_read.csv, class ms_perak, MS 54-84) plus its two neatline exits, as a least-cost path
through the red road band. Same method as trace_rail.py. The anchors make the trace robust to the faults of the raw
skeleton trace (gaps at lettering and bridges, the loop round the grid numeral '80' at Kg Jerong, the big 'P').

Cost per pixel: 1 on the road band (red-brown ink closed 5x5 then opened with a 13 px disk), 5 on other red-brown ink,
30 elsewhere. Anchors are snapped to the band within 60 px (milestone ticks sit on the band edge).
Writes cache/tactical/sungkai/trunk_px.json: polyline (sheet px), anchors, and the path index of each anchor.
Usage: python3 -I map/tactical/trace_road.py
"""
import csv, json, os, sys
import numpy as np
import cv2
from skimage.graph import route_through_array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

TOP = (3335, 1525)       # trunk road leaves the N neatline at Sungkai (towards Bidor/Ipoh)
BOTTOM = (11080, 11840)  # and the S neatline below MS 84 (towards Tanjong Malim)


def main():
    rows = [r for r in csv.DictReader(open(os.path.join(C.OUT, "points_read.csv"))) if r["class"] == "ms_perak"]
    rows.sort(key=lambda r: float(r["value"]))
    names = ["N exit"] + [r["name"] for r in rows] + ["S exit"]
    anchors = [TOP] + [(float(r["px"]), float(r["py"])) for r in rows] + [BOTTOM]
    f = C.full()
    path, idx_at = [], [0]
    for (ax, ay), (bx, by) in zip(anchors[:-1], anchors[1:]):
        pad = 200
        x0, y0 = max(0, int(min(ax, bx)) - pad), max(0, int(min(ay, by)) - pad)
        x1, y1 = int(max(ax, bx)) + pad, int(max(ay, by)) + pad
        c = np.asarray(f[y0:y1, x0:x1]).astype(np.int16)
        r, g, b = c[..., 0], c[..., 1], c[..., 2]
        red = ((r - b > 22) & (r - g > 6) & (r < 150)).astype(np.uint8)
        band = cv2.morphologyEx(cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), cv2.MORPH_OPEN,
                                cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
        cost = np.full(red.shape, 30.0); cost[red > 0] = 5; cost[band > 0] = 1

        def snap(px, py):
            ys, xs = np.nonzero(band)
            if len(xs) == 0:
                return int(py - y0), int(px - x0)
            d = np.hypot(xs - (px - x0), ys - (py - y0)); i = d.argmin()
            return (int(ys[i]), int(xs[i])) if d[i] <= 60 else (int(py - y0), int(px - x0))
        s, e = snap(ax, ay), snap(bx, by)
        ix, _ = route_through_array(cost, s, e, fully_connected=True, geometric=True)
        seg = [(x + x0, y + y0) for y, x in ix]
        path += seg if not path else seg[1:]
        idx_at.append(len(path) - 1)
    p = np.array(path, float)
    k = 9
    sm = np.vstack([np.convolve(p[:, i], np.ones(k) / k, mode="same") for i in (0, 1)]).T
    sm[:k] = p[:k]; sm[-k:] = p[-k:]
    json.dump(dict(px=sm.round(1).tolist(), anchors=anchors, names=names, idx=idx_at),
              open(os.path.join(C.CACHE, "trunk_px.json"), "w"))
    cum = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(sm, axis=0).T))]) * C.M_PER_PX
    print(len(p), "path px; length", round(cum[-1] / 1609.34, 2), "miles")
    for n, i in zip(names, idx_at):
        print(f"  {n:8s} chainage {cum[i] / 1609.34:6.2f} mi")


if __name__ == "__main__":
    main()
