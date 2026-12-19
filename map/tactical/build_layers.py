"""Assemble the Sungkai line and point layers as WGS84 GeoJSON in map/tactical/sungkai/ (areas.geojson is written by
extract_areas.py). Inputs, all in sheet pixels:
  cache/.../trunk_px.json   trunk road traced through the printed milestones (trace_road.py)
  cache/.../rail_px.json    railway traced through the printed mileposts (trace_rail.py)
  cache/.../lines_raw.json  raw line traces (extract_lines.py): black double-line tracks and blue water
  cache/.../buildings_px.npy building symbols (extract_buildings.py)
  sungkai/points_read.csv   milestones, bridges, names, heights read by eye
  sungkai/edits.geojson     hand fixes, applied last (see apply_edits)
Writes roads, railways, water, bridges, milestones, points, buildings (.geojson) and cache/.../layers_px.json (the same
features in sheet px, for sheet_svg.py and grid100.py).
Usage: python3 -I map/tactical/build_layers.py
"""
import csv, json, os, sys
import numpy as np
from shapely.geometry import LineString, Point, shape, mapping
from shapely.ops import unary_union

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

MI = 1609.344


def cum(p):
    return np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.asarray(p), axis=0).T))])


def straight_reaches(p, tol_px=6):
    """Douglas-Peucker breakpoints of the line at tol (6 px = 16 m): length (m) of the straight reach at each vertex."""
    ls = LineString(p).simplify(tol_px)
    q = np.asarray(ls.coords)
    return q, np.hypot(*np.diff(q, axis=0).T) * C.M_PER_PX


def load_csv():
    return list(csv.DictReader(open(os.path.join(C.OUT, "points_read.csv"))))


def feat(geom_px, props, scale=1.0):
    return {"type": "Feature", "properties": props, "geometry": C.rnd(mapping(C.geom_to_ll(geom_px, scale)))}


def base(cls, src, conf, **kw):
    return dict(cls_=cls, src=src, conf=conf, sheet=C.SHEET, period="1945 edn (survey pre-war)", **kw)


def fix(p):
    p = dict(p); p["class"] = p.pop("cls_"); return p


# ---------------------------------------------------------------------------------------------------------------- roads
def roads(raw, areas):
    t = json.load(open(os.path.join(C.CACHE, "trunk_px.json")))
    p = np.array(t["px"]); c = cum(p) * C.M_PER_PX
    out = []
    ms = [(n, i) for n, i in zip(t["names"], t["idx"])]
    for (n0, i0), (n1, i1) in zip(ms[:-1], ms[1:]):
        seg = p[i0:i1 + 1]
        q, reach = straight_reaches(seg)
        out.append((LineString(seg).simplify(1), base("aw_2", "auto", "h", route="trunk", name="Ipoh-Kuala Lumpur trunk road",
                                         ms_from=n0, ms_to=n1, chain_from_m=round(c[i0]), chain_to_m=round(c[i1]),
                                         width_m=6, lanes=2, straight_m=round(float(reach.max())) if len(reach) else 0,
                                         note="least-cost trace through the red road band between printed milestones")))
    # black double-line roads and tracks: keep only those mostly outside jungle (in jungle the mask is dominated by
    # dense contour/hatch ink and the hand check found most traces false)
    H, W = areas.shape
    sc = (C.full().shape[0] / H)
    keep = 0
    near_trunk = LineString(p).buffer(30)  # black casings/old loops beside the trunk duplicate it
    for l in raw["black"]:
        if l["cls"] == "rail":
            continue  # the railway is traced separately
        q = np.asarray(l["px"])
        a = areas[np.clip((q[:, 1] / sc).astype(int), 0, H - 1), np.clip((q[:, 0] / sc).astype(int), 0, W - 1)]
        lq = LineString(q)
        if (a == 3).mean() > 0.4 or cum(q)[-1] * C.M_PER_PX < 400 or lq.intersection(near_trunk).length > 0.5 * lq.length:
            continue
        keep += 1
        out.append((LineString(q).simplify(2), base(l["cls"], "auto", "l", width_m=3 if l["cls"] == "uncl" else 2.5,
                                                   lanes=1, note=f"black double line, corridor fill {l['fill']:.2f}")))
    print(f"roads: trunk {len(ms) - 1} segments, {keep} black tracks kept of {len(raw['black'])}")
    return out


def railway():
    r = json.load(open(os.path.join(C.CACHE, "rail_px.json")))
    p = np.array(r["px"])
    return [(LineString(p).simplify(1.5), base("single", "auto", "h", name="FMSR main line (metre gauge)",
                                               note="least-cost trace through black ink between printed mileposts"))]


def water(raw):
    out = []
    for l in raw["water"]:
        cls = "river_double" if l["cls"] == "river" else "stream"
        w = l["width_px"] * C.M_PER_PX
        out.append((LineString(l["px"]).simplify(2),
                    base(cls, "auto", "m" if cls == "river_double" else "h", drawn_width_m=round(w),
                         width_class="wide" if cls == "river_double" else "narrow",
                         fordable="no" if cls == "river_double" else "foot")))
    return out


# --------------------------------------------------------------------------------------------------------------- points
def kind_of(name, val):
    return val if val else ("kampong" if name.startswith("Kg") else "place")


def points(rows):
    out = []
    for r in rows:
        if r["layer"] != "points":
            continue
        pt = Point(float(r["px"]), float(r["py"]))
        if r["class"] in ("spot_height", "trig"):
            pr = base("spot_height", "read", r["conf"], elev_ft=float(r["value"]), trig=r["class"] == "trig",
                      bm="." in r["value"], name=r["name"] or None, note=r["note"])
        elif r["class"] == "place":
            pr = base("place", "read", r["conf"], name=r["name"], kind=r["value"], note=r["note"])
        else:
            pr = base(r["class"], "read", r["conf"], name=r["name"], kind=r["value"], note=r["note"])
        out.append((pt, pr))
    return out


def project(line, pt):
    return line.project(pt) * C.M_PER_PX


def milestones(rows, trunk_ls, rail_ls):
    out = []
    for r in rows:
        if r["layer"] != "milestones":
            continue
        cnt = "perak" if r["class"] == "ms_perak" else "fmsr"
        pt = Point(float(r["px"]), float(r["py"]))
        ref = trunk_ls if cnt == "perak" else rail_ls
        on = ref.interpolate(ref.project(pt))
        out.append((on, base("ms", "read", r["conf"], count=cnt, ms=int(float(r["value"])), name=r["name"],
                             chain_m=round(project(ref, pt)), off_line_m=round(pt.distance(on) * C.M_PER_PX),
                             note=(r["note"] + "; " if r["note"] else "") + "position snapped to the traced line")))
    return out


def bridges(rows, trunk_ls, rail_ls, water_feats):
    out = []
    read = []
    for r in rows:
        if r["layer"] != "bridges":
            continue
        pt = Point(float(r["px"]), float(r["py"]))
        typ = r["value"] or ("FB" if r["class"] == "foot" else "uncl")
        read.append(pt)
        cap = {"RCB": "T", "MB": "T", "IB": "T", "WB": "M", "FB": "F"}.get(typ, "T" if r["class"] in ("road", "rail") else "L")
        out.append((pt, base("bridge", "read", r["conf"], name=r["name"], type=typ, carries=r["class"], cap_class=cap,
                             demolition_point=r["class"] in ("road", "rail"), note=r["note"])))
    # auto crossings of the trunk road and railway with water lines
    nauto = 0
    for carrier, ls in (("road", trunk_ls), ("rail", rail_ls)):
        for g, pr in water_feats:
            x = ls.intersection(g)
            if x.is_empty:
                continue
            for q in getattr(x, "geoms", [x]):
                if q.geom_type != "Point" or any(q.distance(rp) < 90 for rp in read):
                    continue
                if any(q.distance(o[0]) < 40 and o[1]["carries"] == carrier for o in out):
                    continue
                big = pr["cls_"] == "river_double"
                out.append((q, base("bridge", "auto", "m", name=None, type="uncl" if big else "culvert", carries=carrier,
                                    cap_class="T", demolition_point=True,
                                    note=f"{carrier} x {'river' if big else 'stream'} crossing found by intersecting traced lines")))
                nauto += 1
    print(f"bridges: {len(read)} read, {nauto} auto crossings")
    return out


def buildings():
    b = np.load(os.path.join(C.CACHE, "buildings_px.npy"))
    return [(Point(x, y), base("building", "auto", "m", w_m=round(w * C.M_PER_PX), h_m=round(h * C.M_PER_PX)))
            for x, y, w, h in b]


# ---------------------------------------------------------------------------------------------------------------- edits
def apply_edits(layers):
    """edits.geojson: features with properties {op, layer, ...}. Geometry is lon/lat unless properties.coords == 'px'.
    op 'delete_within': drop features of `layer` lying >= 50% inside the polygon (lines) or inside it (points).
    op 'add': add the feature to `layer`; its other properties become the feature's properties (class, name, conf...).
    op 'set': set `props` on features of `layer` that intersect the geometry."""
    path = os.path.join(C.OUT, "edits.geojson")
    if not os.path.exists(path):
        return
    for e in json.load(open(path))["features"]:
        p = e["properties"]; g = shape(e["geometry"])
        if p.get("coords") != "px":
            from shapely.ops import transform
            g = transform(lambda x, y, z=None: tuple(C.ll2px(np.stack([np.atleast_1d(x), np.atleast_1d(y)], -1)).T), g)
        L = layers[p["layer"]]
        if p["op"] == "delete_within":
            n0 = len(L)
            L[:] = [(gg, pr) for gg, pr in L if not (
                gg.intersection(g).length >= 0.5 * gg.length if gg.length else g.contains(gg))]
            print(f"edit {p.get('id')}: deleted {n0 - len(L)} from {p['layer']}")
        elif p["op"] == "add":
            pr = {k: v for k, v in p.items() if k not in ("op", "layer", "coords")}
            pr["cls_"] = pr.pop("class"); pr.setdefault("sheet", C.SHEET); pr["src"] = "edit"
            L.append((g, pr)); print(f"edit {p.get('id')}: added to {p['layer']}")
        elif p["op"] == "set":
            n = 0
            for gg, pr in L:
                if gg.intersects(g):
                    pr.update(p["props"]); n += 1
            print(f"edit {p.get('id')}: set on {n} in {p['layer']}")


def main():
    raw = json.load(open(os.path.join(C.CACHE, "lines_raw.json")))
    areas = np.load(os.path.join(C.CACHE, "areas.npy"))
    rows = load_csv()
    layers = dict(roads=roads(raw, areas), railways=railway(), water=water(raw), points=points(rows),
                  buildings=buildings())
    apply_edits(layers)  # line edits before bridges/milestones so crossings use the edited lines
    trunk_ls = LineString(np.array(json.load(open(os.path.join(C.CACHE, "trunk_px.json")))["px"]))
    rail_ls = layers["railways"][0][0]
    layers["milestones"] = milestones(rows, trunk_ls, rail_ls)
    layers["bridges"] = bridges(rows, trunk_ls, rail_ls, layers["water"])
    px = {}
    for name, L in layers.items():
        feats, pxf = [], []
        for i, (g, pr) in enumerate(L):
            pr = fix(pr); pr["id"] = f"{name}_{i:04d}"
            pr = {k: v for k, v in pr.items() if v is not None and v != ""}
            feats.append(feat(g, pr))
            pxf.append({"properties": pr, "geometry": mapping(g)})
        C.write_fc(os.path.join(C.OUT, f"{name}.geojson"), feats)
        px[name] = pxf
        print(f"{name}: {len(feats)} features, {os.path.getsize(os.path.join(C.OUT, name + '.geojson')) // 1024} KB")
    json.dump(px, open(os.path.join(C.CACHE, "layers_px.json"), "w"), default=lambda o: list(o))


if __name__ == "__main__":
    main()
