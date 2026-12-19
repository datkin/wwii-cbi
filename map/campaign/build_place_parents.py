#!/usr/bin/env python3
"""Place hierarchy by point-in-polygon: map/campaign/place_parents.csv from places.csv + map/geodata/regions_1941.geojson.

  python3 map/campaign/build_place_parents.py        # run after build_places.py; read by search/build_index.py

Columns: place_id, parent_id, relation, method.
  relation in          the point is inside the parent region (the smallest unit: state / settlement / province).
  relation near_border within 2 km of a border (one row for the containing region and one per other candidate within 2 km), or
                       not inside any polygon but within 5 km of one (coast snap: NE coastlines are generalised).
  relation contains    place_id CONTAINS parent_id (column name kept for the shared schema; read it as "member"): a region contains its child regions,
                       an area contains every other place whose point lies within the area's acc_m circle (areas with acc_m < 100 km only).
Region chains are rows too (e.g. johore -> malaya; place `johore` itself gets parent malaya, method region). Regions' own ancestors come from their
`parent` property: leaf -> straits_settlements|siam_south -> malaya. places.csv is not modified; build_places.py may read this file later.
Method: pip | pip+border2km | coast_snap5km | region | circle.
"""
import csv, json, math, os
from shapely.geometry import shape, Point
from shapely import transform as _t
from shapely.strtree import STRtree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEAF = ("state", "settlement", "province")
BORDER_KM, SNAP_KM, MAX_AREA_KM = 2.0, 5.0, 100.0


def hav(a, b, c, d):
    p = math.pi / 180
    x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))


def main():
    fc = json.load(open(os.path.join(ROOT, "map", "geodata", "regions_1941.geojson")))
    # local equirectangular projection (km) around 4.5N, 102E: distances good to ~1% over the box
    k = 111.32 * math.cos(math.radians(4.5))
    import numpy as np
    proj = lambda g: _t(g, lambda a: np.column_stack(((a[:, 0] - 102) * k, (a[:, 1] - 4.5) * 110.57)))
    regs = {f["properties"]["id"]: f["properties"] for f in fc["features"]}
    leaves = [(f["properties"]["id"], proj(shape(f["geometry"]))) for f in fc["features"] if f["properties"]["kind"] in LEAF]
    geoms = [g for _, g in leaves]
    tree = STRtree(geoms)
    rows = []
    for rid, p in regs.items():
        if p["parent"]:
            rows += [(rid, p["parent"], "in", "region"), (p["parent"], rid, "contains", "region")]
    places = list(csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "places.csv"))))
    pts = []
    for r in places:
        if not (r["lat"] and r["lon"]):
            continue
        pid, lat, lon = r["id"], float(r["lat"]), float(r["lon"])
        pts.append((pid, lat, lon, float(r["acc_m"] or 0), r["kind"]))
        if pid in regs:
            continue  # a region's own row: parent from regs above (id equal to the region)
        if not (99 <= lon <= 105 and 0.8 <= lat <= 8) or (r["kind"] == "area" and float(r["acc_m"] or 0) / 1000 >= MAX_AREA_KM):
            continue
        pt = Point((lon - 102) * k, (lat - 4.5) * 110.57)
        inside = [i for i in tree.query(pt) if geoms[i].contains(pt)]
        near = {i: pt.distance(geoms[i]) for i in tree.query(pt.buffer(SNAP_KM))}
        if inside:
            i0 = inside[0]
            border = [i for i, d in near.items() if i != i0 and d <= BORDER_KM]
            if border:
                rows += [(pid, leaves[i][0], "near_border", "pip+border2km") for i in [i0] + border]
            else:
                rows.append((pid, leaves[i0][0], "in", "pip"))
        elif near:
            best = sorted(near, key=near.get)
            c = [i for i in best if near[i] <= BORDER_KM] or best[:1]
            rows += [(pid, leaves[i][0], "near_border", "coast_snap5km") for i in c]
    # areas contain the places within their circle
    for pid, lat, lon, acc, kind in pts:
        if kind == "area" and 0 < acc / 1000 < MAX_AREA_KM:
            rows += [(pid, q[0], "contains", "circle") for q in pts if q[0] != pid and q[4] != "area" and hav(lat, lon, q[1], q[2]) <= acc / 1000]
    seen, out = set(), []
    for r in rows:
        if r not in seen:
            seen.add(r); out.append(r)
    out.sort()
    path = os.path.join(HERE, "place_parents.csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["place_id", "parent_id", "relation", "method"]); w.writerows(out)
    from collections import Counter
    print(path, len(out), "rows;", dict(Counter((r[2], r[3]) for r in out)))
    placed = {r[0] for r in out if r[2] != "contains"}
    print("places without a parent:", sum(1 for p in pts if p[0] not in placed and p[0] not in regs))


if __name__ == "__main__":
    main()
