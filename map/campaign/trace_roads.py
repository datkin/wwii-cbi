"""Trace road centrelines on the HIND 1076 tile pyramid (red road ink) between hand-picked waypoints.

The period map prints metalled roads in red. For each consecutive pair of waypoints this script
cuts the z12 tiles for the pair's bounding box, scores red pixels as cheap and everything else as
expensive (so the path bridges gaps where labels or milestone numerals sit on the road), and runs
Dijkstra on the 8-connected pixel grid. The output polyline follows the printed road to about one
pixel (~38 m at z12) plus the sheet's georeferencing error (README: median ~70 m, worst ~450 m).

Waypoints are only guides: each is snapped to the nearest red pixel within 30 px (~1.1 km).
Roads whose waypoints are marked "straight" are not traced (towns joined by straight segments).
A fourth waypoint element "rail" traces the segment ending at that waypoint on the thin black railway line
instead of red road ink (used where the railway is the only communication, e.g. Kuala Krai - Gua Musang).

usage: python3 -I map/campaign/trace_roads.py cache/maps/tiles map/campaign/roads_waypoints.json map/campaign/roads.json [--only a,b]
(--only re-traces the named roads and keeps the others already in the output file.) A road with "kind": "rail"
is traced on railway ink throughout. Each road's output has "parts" split by kind (road / rail / straight).
Run with -I: the tiles are downloaded data.
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

Z = 12


def px(lat, lon, z=Z):
    n = 2 ** z * 256
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def ll(x, y, z=Z):
    n = 2 ** z * 256
    lon = x / n * 360 - 180
    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    return lat, lon


def load(td, x0, y0, x1, y1, rail=False, z=Z):
    W, H = x1 - x0, y1 - y0
    im = Image.new("RGB", (W, H), (255, 255, 255))
    for tx in range(x0 // 256, x1 // 256 + 1):
        for ty in range(y0 // 256, y1 // 256 + 1):
            p = os.path.join(td, str(z), str(tx), f"{ty}.webp")
            if os.path.exists(p):
                im.paste(Image.open(p).convert("RGB"), (tx * 256 - x0, ty * 256 - y0))
    a = np.asarray(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if rail:   # railway ink: thin near-black line (road ink is red)
        dark = (np.maximum(np.maximum(r, g), b) < 110) & (np.abs(r - b) < 45)
        # drop the printed graticule / grid: perfectly vertical or horizontal dark runs of 40+ px
        for st in (np.array([[0, 1, 0]] * 3), np.array([[0, 0, 0], [1, 1, 1], [0, 0, 0]])):
            lab, n = ndimage.label(dark, structure=st)
            if n:
                sizes = ndimage.sum(dark, lab, index=np.arange(1, n + 1))
                for k, (sl, sz) in enumerate(zip(ndimage.find_objects(lab), sizes), 1):
                    h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
                    if (h >= 40 and w <= 3) or (w >= 40 and h <= 3):
                        dark[sl][lab[sl] == k] = False
        return dark
    if z >= 14:   # HIND 1035 3L/12: roads are a thinner, browner red than on HIND 1076
        return (r > 110) & (r - g > 40) & (r - b > 35)
    return (r > 140) & (r - g > 60) & (r - b > 50)


def trace_pair(td, p, q, margin=40, off_cost=25.0, rail=False, z=Z):
    (xa, ya), (xb, yb) = px(*p, z), px(*q, z)
    x0 = int(min(xa, xb)) - margin; x1 = int(max(xa, xb)) + margin
    y0 = int(min(ya, yb)) - margin; y1 = int(max(ya, yb)) + margin
    red = load(td, x0, y0, x1, y1, rail, z)
    H, W = red.shape
    cost = np.where(red, 1.0, off_cost)

    def snap(x, y):
        cx, cy = int(round(x - x0)), int(round(y - y0))
        best, bd = (cx, cy), 1e9
        for dy in range(-30, 31):
            for dx in range(-30, 31):
                u, v = cx + dx, cy + dy
                if 0 <= u < W and 0 <= v < H and red[v, u] and dx * dx + dy * dy < bd:
                    best, bd = (u, v), dx * dx + dy * dy
        return best, bd < 1e9

    (sa, oka), (sb, okb) = snap(xa, ya), snap(xb, yb)
    idx = np.arange(H * W).reshape(H, W)
    rows, cols, wts = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        ys, ye = 0, H - dy
        xs, xe = max(0, -dx), W - max(0, dx)
        a = idx[ys:ye, xs:xe].ravel()
        b = idx[ys + dy:ye + dy, xs + dx:xe + dx].ravel()
        w = (cost[ys:ye, xs:xe].ravel() + cost[ys + dy:ye + dy, xs + dx:xe + dx].ravel()) / 2 * math.hypot(dx, dy)
        rows += [a, b]; cols += [b, a]; wts += [w, w]
    G = coo_matrix((np.concatenate(wts), (np.concatenate(rows), np.concatenate(cols))), shape=(H * W, H * W)).tocsr()
    s, t = idx[sa[1], sa[0]], idx[sb[1], sb[0]]
    dist, pred = dijkstra(G, indices=s, return_predecessors=True)
    path, k = [], t
    while k != s and k >= 0:
        path.append(k); k = pred[k]
    path.append(s); path.reverse()
    pts = [(int(k % W), int(k // W)) for k in path]
    onred = sum(red[v, u] for u, v in pts) / max(1, len(pts))
    return [ll(u + x0 + 0.5, v + y0 + 0.5, z) for u, v in pts], float(onred), oka and okb


def length_km(pts):
    t = 0.0
    for (a, b), (c, d) in zip(pts, pts[1:]):
        t += math.hypot((d - b) * 111.32 * math.cos(math.radians((a + c) / 2)), (c - a) * 110.54)
    return t


def simplify(pts, tol_m=15.0):
    """Douglas-Peucker in a local metric frame."""
    if len(pts) < 3:
        return pts
    lat0 = math.radians(pts[0][0])
    xy = [(lo * 111320 * math.cos(lat0), la * 110540) for la, lo in pts]

    def rec(i, j):
        (x1, y1), (x2, y2) = xy[i], xy[j]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for k in range(i + 1, j):
            d = abs(dy * (xy[k][0] - x1) - dx * (xy[k][1] - y1)) / L
            if d > best:
                best, bi = d, k
        if best > tol_m:
            return rec(i, bi)[:-1] + rec(bi, j)
        return [i, j]
    return [pts[k] for k in rec(0, len(pts) - 1)]


def seg_kind(road, b):
    if road.get("straight") or (len(b) > 3 and b[3] == "straight"):
        return "straight"
    if road.get("kind") == "rail" or (len(b) > 3 and b[3] == "rail"):
        return "rail"
    return "road"


def main():
    args = sys.argv[1:]
    only = None
    if "--only" in args:
        i = args.index("--only"); only = set(args[i + 1].split(",")); del args[i:i + 2]
    td, wpf, out = args[:3]
    spec = json.load(open(wpf))
    res = json.load(open(out)) if only and os.path.exists(out) else {}
    for name, road in spec.items():
        if name.startswith("_") or (only and name not in only):
            continue
        wps = road["waypoints"]
        # "tiles": "hind1035" traces on the HIND 1035 3L/12 Singapore sheet (cache/hind1035/tiles, z14) instead
        # (a 4th waypoint element "sg" does the same for the segment ending at that waypoint)
        sgtd = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(td))), "hind1035", "tiles")
        line, stats, parts = [], [], []
        for (a, b) in zip(wps, wps[1:]):
            p, q = (a[0], a[1]), (b[0], b[1])
            kind = seg_kind(road, b)
            rtd, rz = (sgtd, 14) if road.get("tiles") == "hind1035" or (len(b) > 3 and b[3] == "sg") else (td, Z)
            st = kind == "straight"
            if st:
                seg, onred, ok = [p, q], 0.0, True
            else:
                seg, onred, ok = trace_pair(rtd, p, q, rail=kind == "rail", z=rz, **({"margin": 150} if rz != Z else {}))
            km, skm = length_km(seg), length_km([p, q])
            stats.append({"from": a[2] if len(a) > 2 else "", "to": b[2] if len(b) > 2 else "", "kind": kind,
                          "on_red": round(onred, 3), "snapped": ok, "straight": st,
                          "km": round(km, 2), "straight_km": round(skm, 2),
                          "ratio": round(km / skm, 2) if skm > 0.05 else 1.0})
            if not st and (km / max(skm, 0.05) > 1.8 or not ok or onred < 0.5):
                print("  SUSPECT", name, stats[-1]["from"], "->", stats[-1]["to"], stats[-1])
            line += seg if not line else seg[1:]
            if parts and parts[-1]["kind"] == kind:
                parts[-1]["line"] += seg[1:]
            else:
                parts.append({"kind": kind, "line": list(seg)})
        line = simplify(line)
        for pt in parts:
            pt["line"] = [[round(a, 5), round(b, 5)] for a, b in simplify(pt["line"])]
        res[name] = {"desc": road.get("desc", ""), "traced": not road.get("straight"),
                     "waypoints": wps, "segments": stats,
                     "km_traced": round(sum(t["km"] for t in stats if not t["straight"]), 1),
                     "km_straight": round(sum(t["km"] for t in stats if t["straight"]), 1),
                     "line": [[round(a, 5), round(b, 5)] for a, b in line], "parts": parts}
        print(name, len(line), "pts", "min on_red", min(s["on_red"] for s in stats))
    json.dump(res, open(out, "w"), indent=0, separators=(",", ":"))


if __name__ == "__main__":
    main()
