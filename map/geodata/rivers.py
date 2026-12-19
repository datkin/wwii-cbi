"""River network from DEM flow accumulation (flow.py) as simplified GeoJSON, with names for major rivers.

Stream cells: upstream area >= --min-km2 (default 100 km2). Strahler order is computed on that network.
Lines follow the main stem (at each confluence the larger inflow continues the line) and are split where
the Strahler order changes, so each feature is a reach of constant order that ends where it joins a larger
river, at an order change, or at the sea (outlets are extended one cell into the sea). Coordinates are
smoothed (one Chaikin pass), simplified (--tol degrees) and rounded to 4 decimals; clipped to the map bounds.

Names: each river in MOUTHS is matched to the outlet with the largest upstream area within `r` km of an
approximate mouth position, accepted only if that area falls in the expected range (published basin areas,
loosely); the name is carried up the main stem until the first confluence of comparable branches (smaller >=
40% of larger) or until the stem has less than 15% of the mouth area. TRIBS names a tributary found by a point
on it, carried down to the named trunk and up its own main stem. Unmatched rivers stay unnamed (reported).

Properties: name (str or null), area_km2 (upstream area at the reach's downstream end, int), strahler (int),
            major (bool, area_km2 >= 1000), basin (name of the named river the reach drains to, or null).

Inputs : cache/geodata/work/flow.npz (flow.py), sea90.tif
Outputs: map/geodata/rivers.geojson

Usage: .venv-geo/bin/python -I map/geodata/rivers.py [--min-km2 100 --tol 0.0008]
"""
import argparse, json, math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from shapely.geometry import LineString, box
from common import WORK, OUT, MAP_BOUNDS

# name: (lat, lon of approximate mouth, search radius km, (min, max) acceptable basin km2[, comparable-branch ratio])
MOUTHS = {
    "Kedah": (6.10, 100.29, 8, (500, 6000)),
    "Muda": (5.58, 100.35, 8, (2000, 8000)),
    "Krian": (5.15, 100.38, 10, (600, 3000)),
    "Perak": (4.03, 100.82, 12, (9000, 20000), 0.6),   # Batang Padang (Kinta) joins at Telok Anson at ~0.45
    "Bernam": (3.84, 100.83, 10, (1800, 6000)),
    "Selangor": (3.34, 101.24, 8, (1000, 4000)),
    "Klang": (3.00, 101.38, 10, (700, 2500)),
    "Muar": (2.05, 102.56, 8, (4000, 9500)),
    "Batu Pahat": (1.80, 102.89, 10, (1200, 4500)),
    "Johore": (1.60, 103.96, 10, (1200, 4500)),   # the DEM sea runs up the estuary to ~1.62N
    "Mersing": (2.43, 103.84, 8, (100, 1500)),
    "Endau": (2.65, 103.62, 10, (2500, 8000)),
    "Kuantan": (3.80, 103.34, 8, (800, 3000)),
    "Pahang": (3.53, 103.46, 12, (20000, 36000)),
    "Terengganu": (5.34, 103.14, 8, (3000, 7000)),
    "Kelantan": (6.20, 102.23, 12, (9000, 17000)),
}
# tributary name: (lat, lon of a point on it, search radius km, parent name)
TRIBS = {
    "Slim": (3.826, 101.405, 3, "Bernam"),
    "Bernam": (3.686, 101.52, 3, "Bernam"),     # upper Bernam at Tanjong Malim, above the Slim confluence
}
DIRS = {64: (-1, 0), 128: (-1, 1), 1: (0, 1), 2: (1, 1), 4: (1, 0), 8: (1, -1), 16: (0, -1), 32: (-1, -1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-km2", type=float, default=100)
    ap.add_argument("--major-km2", type=float, default=1000)
    ap.add_argument("--tol", type=float, default=0.0008)
    a = ap.parse_args()
    f = np.load(WORK / "flow.npz")
    fdir, acc, t = f["fdir"], f["acc"], f["transform"]
    res, lon0, lat1 = t[0], t[2], t[5]
    H, W = fdir.shape
    stream = acc >= a.min_km2
    idx = np.flatnonzero(stream)
    print(len(idx), "stream cells")
    pos = -np.ones(H * W, np.int64); pos[idx] = np.arange(len(idx))
    r, c = np.divmod(idx, W)
    # downstream neighbour (cell index, -1 if off-grid), and whether it is a stream cell
    dr = np.zeros(len(idx), int); dc = np.zeros(len(idx), int)
    fd = fdir.ravel()[idx]
    for k, (y, x) in DIRS.items():
        m = fd == k; dr[m] = y; dc[m] = x
    rr, cc = r + dr, c + dc
    ok = (fd > 0) & (rr >= 0) & (rr < H) & (cc >= 0) & (cc < W)
    dcell = np.where(ok, rr * W + cc, -1)
    ds = np.where(ok, pos[np.maximum(dcell, 0)], -1)          # downstream stream-node id, -1 = outlet
    ds[~ok] = -1
    n = len(idx)
    A = acc.ravel()[idx]
    # main parent (largest inflow), inflow counts, Strahler
    order = np.argsort(A, kind="stable")
    nin = np.zeros(n, int); main = -np.ones(n, int); second = np.zeros(n)
    for i in order:
        j = ds[i]
        if j < 0:
            continue
        nin[j] += 1
        if main[j] < 0 or A[i] > A[main[j]]:
            if main[j] >= 0:
                second[j] = max(second[j], A[main[j]])
            main[j] = i
        else:
            second[j] = max(second[j], A[i])
    st = np.zeros(n, int); mx = np.zeros(n, int); cmx = np.zeros(n, int)
    for i in order:
        st[i] = 1 if nin[i] == 0 else (mx[i] + 1 if cmx[i] >= 2 else mx[i])
        j = ds[i]
        if j >= 0:
            if st[i] > mx[j]:
                mx[j] = st[i]; cmx[j] = 1
            elif st[i] == mx[j]:
                cmx[j] += 1
    # names
    lat = lat1 - (r + 0.5) * res; lon = lon0 + (c + 0.5) * res
    name = np.array([None] * n, object); basin = np.array([None] * n, object)
    outlets = np.flatnonzero(ds < 0)
    km = lambda la, lo, la2, lo2: np.hypot((la2 - la) * 111.2, (lo2 - lo) * 111.2 * math.cos(math.radians(la)))
    report = {}

    # children lists for basin labelling
    kids = [[] for _ in range(n)]
    for i in range(n):
        if ds[i] >= 0:
            kids[ds[i]].append(i)

    def label_basin(root, nm):
        stack = [root]
        while stack:
            i = stack.pop(); basin[i] = nm; stack.extend(kids[i])

    def name_stem(start, nm, mouth_area, stop_frac=0.15, ratio=0.4):
        i = start
        while i >= 0 and name[i] is None:
            name[i] = nm
            m = main[i]
            if m < 0 or A[m] < stop_frac * mouth_area:
                break
            if second[i] >= ratio * A[m]:
                break   # comparable branches: the name is ambiguous above this confluence
            i = m
        return i

    for nm, (la, lo, rad, (amin, amax), *opt) in MOUTHS.items():
        d = km(la, lo, lat[outlets], lon[outlets])
        cand = outlets[d <= rad]
        if not len(cand):
            report[nm] = "no outlet within %d km" % rad; continue
        best = cand[np.argmax(A[cand])]
        if not (amin <= A[best] <= amax):
            report[nm] = "rejected: largest outlet within %d km drains %d km2 (expected %d-%d)" % (rad, A[best], amin, amax)
            continue
        top = name_stem(best, nm, A[best], ratio=opt[0] if opt else 0.4)
        label_basin(best, nm)
        report[nm] = "mouth %.3fN %.3fE, %d km2; named up to %.3fN %.3fE (%d km2)" % (lat[best], lon[best], A[best], lat[top], lon[top], A[top])
    for nm, (la, lo, rad, parent) in TRIBS.items():
        d = km(la, lo, lat, lon)
        cand = np.flatnonzero((d <= rad) & (basin == parent) & (name != parent))
        if not len(cand):
            report[nm] = "not found within %d km in the %s basin" % (rad, parent); continue
        p = cand[np.argmax(A[cand])]
        i = p
        while ds[i] >= 0 and name[ds[i]] != parent and name[i] is None:   # down to the trunk
            name[i] = nm; i = ds[i]
        name[p] = None
        top = name_stem(p, nm, A[p], stop_frac=0.3)
        report[nm] = "point %.3fN %.3fE drains %d km2; joins the %s at %.3fN %.3fE" % (lat[p], lon[p], A[p], parent, lat[i], lon[i])
    # lines
    starts = np.flatnonzero((nin == 0) | ((main >= 0) & (st != st[np.maximum(main, 0)])) | ((main >= 0) & (name != name[np.maximum(main, 0)])))
    b = MAP_BOUNDS
    clip = box(b["lon0"], b["lat0"], b["lon1"], b["lat1"])
    feats = []

    def chaikin(p):
        if len(p) < 3:
            return p
        q = [p[0]]
        for u, v in zip(p[:-1], p[1:]):
            q.append(0.75 * u + 0.25 * v); q.append(0.25 * u + 0.75 * v)
        q.append(p[-1])
        return np.array(q)
    for s in starts:
        cells = [s]; i = s
        while True:
            j = ds[i]
            if j < 0:
                break
            cells.append(j)
            if main[j] != i or st[j] != st[i] or name[j] != name[i]:
                break
            i = j
        pts = np.c_[lon[cells], lat[cells]]
        last = cells[-1]
        if ds[last] < 0 and dcell[last] >= 0:   # extend into the sea
            y, x = divmod(dcell[last], W)
            pts = np.r_[pts, [[lon0 + (x + 0.5) * res, lat1 - (y + 0.5) * res]]]
        if len(pts) < 2:
            continue
        end = cells[-2] if (len(cells) > 1 and ds[cells[-1]] >= 0 and cells[-1] != cells[0] and (main[cells[-1]] != cells[-2] or st[cells[-1]] != st[s])) else cells[-1]
        g = LineString(chaikin(pts)).simplify(a.tol).intersection(clip)
        if g.is_empty:
            continue
        props = dict(name=name[s], area_km2=int(round(A[end])), strahler=int(st[s]), major=bool(A[end] >= a.major_km2),
                     basin=basin[s])
        for gg in getattr(g, "geoms", [g]):
            if gg.geom_type != "LineString" or len(gg.coords) < 2:
                continue
            feats.append(dict(type="Feature", properties=props,
                              geometry=dict(type="LineString", coordinates=[[round(x, 4), round(y, 4)] for x, y in gg.coords])))
    feats.sort(key=lambda f: f["properties"]["area_km2"])
    fc = dict(type="FeatureCollection", name="rivers",
              source="Derived from Copernicus DEM GLO-30 (3 arcsec) by D8 flow accumulation; see map/geodata/README.md",
              min_area_km2=a.min_km2, features=feats)
    p = OUT / "rivers.geojson"
    p.write_text(json.dumps(fc, separators=(",", ":")))
    print(len(feats), "features", p, round(p.stat().st_size / 1e6, 2), "MB")
    print("max strahler", st.max())
    for k, v in report.items():
        print(f"  {k:11s} {v}")
    json.dump(report, open(WORK / "rivers_names.json", "w"), indent=1)


if __name__ == "__main__":
    main()
