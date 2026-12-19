"""First-cut movement / cover / LOS grid for the Sungkai sheet (schema section 7; rules are proposals in section 6).

Cells are 100 yd (91.4 m) squares of the Malay grid, so each cell is one six-figure map reference of the period
(e.g. 'Slim bridge 256843' style references in war diaries resolve to a cell directly). Grid model: map/frames/hind1035_3B2_grid.json.
Per cell:
  frac_<class>  area fractions from cache areas.npy (half res, the same raster that made areas.geojson)
  class_major   the largest fraction
  road_best     best road class crossing the cell (aw_2 > law_2 > ... > cart), from layers_px.json (after edits)
  rail, river, stream_cross   flags
  slope_class   0-3 from contour density: brown contour ink fraction f (road band, grid lines and lettering-sized blobs
                removed), smoothed over 3x3 cells; slope ~= 15.24 m * f / w, w = drawn contour width (measured, below)
  cost_foot/_mt/_trk   minutes per 100 m (schema 6): road cost where a road crosses the cell, else the fraction-weighted
                mean of the finite area costs x slope multiplier, inf if more than 50% of the cell is impassable to the mode
  conceal_m, los_class from class_major; los 'L1r' where the trunk road crosses (LOS along the road axis)
Writes map/tactical/sungkai/grid100.csv.gz (gzip, ~8 MB unpacked; + a small preview PNG in cache).
Usage: python3 -I map/tactical/grid100.py
"""
import csv, json, os, sys
import numpy as np
import cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import lines as L  # noqa: E402

CLS = {1: "open", 2: "rubber", 3: "jungle", 4: "swamp_tree", 5: "swamp_open", 6: "kampong", 7: "water"}
INF = np.inf
# minutes per 100 m: foot, MT, tracked (schema 6). rubber MT: inf unless an estate road/track crosses the cell
AREA_COST = {"open": (2.5, 3, 1.5), "rubber": (3, INF, 2), "jungle": (12, INF, INF), "swamp_tree": (20, INF, INF),
             "swamp_open": (15, INF, INF), "kampong": (3, 4, 3), "water": (INF, INF, INF)}
ROAD_COST = {"aw_2": (1.5, .25, .4), "law_2": (1.5, .25, .4), "aw_1": (1.5, .4, .5), "law_1": (1.5, .4, .5), "fw": (1.5, .4, .5),
             "uncl": (1.7, 1.0, .8), "cart": (1.7, 1.0, .8), "bridle": (2, INF, 3), "foot": (2, INF, 3)}
ROAD_RANK = ["aw_2", "law_2", "aw_1", "law_1", "fw", "uncl", "cart", "bridle", "foot"]
RAIL_COST = (2, INF, 4)
SLOPE_MULT = [1, 1.2, 1.5, 2.5]
CONCEAL = {"jungle": 25, "swamp_tree": 25, "rubber": 100, "kampong": 50, "open": 0, "swamp_open": 0, "water": 0}
LOS = {"jungle": "L0", "swamp_tree": "L0", "kampong": "L1", "rubber": "L2", "open": "L3", "swamp_open": "L3", "water": "L3"}
CELL = 100  # yards


def main():
    S = C.sheet(); gf = S.gf
    areas = np.load(os.path.join(C.CACHE, "areas.npy"))
    H2, W2 = areas.shape
    sc = C.full().shape[0] / H2
    (e0, e1), (n0, n1) = (409000, 439000), (270000, 300000)
    nx, ny = (e1 - e0) // CELL, (n1 - n0) // CELL

    def cell_of(x, y):  # full-res px -> (col, row); row 0 = north
        A = gf.poly_terms(np.asarray(x, float), np.asarray(y, float))
        E, N = A @ S.ce, A @ S.cn
        return np.floor((E - e0) / CELL).astype(int), np.floor((n1 - N) / CELL).astype(int)

    # --- area fractions and contour ink, row by row at half res
    ncls = 8
    cnt = np.zeros((ny * nx, ncls))
    brown_n = np.zeros(ny * nx); tot = np.zeros(ny * nx)
    f = C.full()
    gm = L.grid_mask(f.shape[:2], width=11)
    xs = (np.arange(W2) + 0.5) * sc
    for r0 in range(0, H2, 500):
        r1 = min(H2, r0 + 500)
        yy, xx = np.meshgrid((np.arange(r0, r1) + 0.5) * sc, xs, indexing="ij")
        ci, ri = cell_of(xx.ravel(), yy.ravel())
        ok = (ci >= 0) & (ci < nx) & (ri >= 0) & (ri < ny)
        a = areas[r0:r1].ravel()
        ok &= a > 0
        idx = ri[ok] * nx + ci[ok]
        np.add.at(cnt, (idx, a[ok]), 1)
        # contour ink (full-res chunk, then 2x2 -> half)
        c = np.asarray(f[int(r0 * sc):int(r1 * sc)]).astype(np.int16)
        r, g, b = c[..., 0], c[..., 1], c[..., 2]
        br = ((r - b > 22) & (r - g > 6) & (r < 150)) & ~gm[int(r0 * sc):int(r1 * sc)]
        br = br.astype(np.uint8)
        band = cv2.morphologyEx(br, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        br[cv2.dilate(band, np.ones((7, 7), np.uint8)) > 0] = 0  # road band, numerals, big lettering
        h, w = br.shape
        bh = cv2.resize(br.astype(np.float32), (W2, r1 - r0), interpolation=cv2.INTER_AREA).ravel()
        np.add.at(brown_n, idx, bh[ok]); np.add.at(tot, idx, 1)
        print(f"rows {r0}-{r1}", flush=True)
    frac = cnt[:, 1:] / np.maximum(cnt.sum(1, keepdims=True), 1)
    valid = cnt.sum(1) > 0.5 * cnt.sum(1).max()  # cells at least half inside the face
    # contour width (full-res px): median distance-transform width of thin brown ink in a sample window
    win = np.asarray(f[6000:7000, 6000:7000]).astype(np.int16)
    m = ((win[..., 0] - win[..., 2] > 22) & (win[..., 0] - win[..., 1] > 6) & (win[..., 0] < 150)).astype(np.uint8)
    from skimage.morphology import skeletonize
    dt = cv2.distanceTransform(m, cv2.DIST_L2, 3); sk = skeletonize(m > 0)
    w_px = float(np.median(dt[sk & (dt < 4)]) * 2)
    w_m = w_px * C.M_PER_PX
    fb = (brown_n / np.maximum(tot, 1)).reshape(ny, nx)
    fb = cv2.blur(fb.astype(np.float32), (3, 3))
    slope = 15.24 * fb / w_m
    sclass = np.digitize(slope, [0.05, 0.15, 0.30]).ravel()
    print(f"contour drawn width {w_px:.1f} px = {w_m:.1f} m; slope classes", np.bincount(sclass[valid], minlength=4))

    # --- line flags
    lay = json.load(open(os.path.join(C.CACHE, "layers_px.json")))

    def cells_on(coords, step=8):
        p = np.asarray(coords, float)
        seg = np.diff(p, axis=0); sl = np.hypot(*seg.T); cu = np.concatenate([[0], np.cumsum(sl)])
        s = np.arange(0, cu[-1] + step, step)
        ci, ri = cell_of(np.interp(s, cu, p[:, 0]), np.interp(s, cu, p[:, 1]))
        ok = (ci >= 0) & (ci < nx) & (ri >= 0) & (ri < ny)
        return np.unique(ri[ok] * nx + ci[ok])
    road = np.full(nx * ny, 99)
    trunk = np.zeros(nx * ny, bool)
    for ft in lay["roads"]:
        k = ROAD_RANK.index(ft["properties"]["class"])
        cs = cells_on(ft["geometry"]["coordinates"])
        road[cs] = np.minimum(road[cs], k)
        if ft["properties"].get("route") == "trunk":
            trunk[cs] = True
    rail = np.zeros(nx * ny, bool)
    for ft in lay["railways"]:
        rail[cells_on(ft["geometry"]["coordinates"])] = True
    river = np.zeros(nx * ny, bool); stream = np.zeros(nx * ny, bool)
    for ft in lay["water"]:
        cs = cells_on(ft["geometry"]["coordinates"])
        (river if ft["properties"]["class"] == "river_double" else stream)[cs] = True

    # --- costs
    names = [CLS[i] for i in range(1, 8)]
    ac = np.array([AREA_COST[n] for n in names])  # (7,3)
    major = frac.argmax(1)
    out_cost = np.full((nx * ny, 3), INF)
    for mode in range(3):
        cm = ac[:, mode].copy()
        imp = (frac * ~np.isfinite(cm)).sum(1)
        fin = np.where(np.isfinite(cm), cm, 0)
        wsum = (frac * np.isfinite(cm)).sum(1)
        mean = (frac * fin).sum(1) / np.maximum(wsum, 1e-9)
        if mode != 1:
            mult = np.array(SLOPE_MULT)[sclass]
            mean = mean * mult
            if mode == 2:
                mean[sclass == 3] = INF
        mean[imp > 0.5] = INF
        has_track = road < 99
        if mode == 1:  # rubber passable to MT where an estate road/track crosses the cell
            rub = frac[:, 1] > 0.5
            mean[rub & has_track] = np.minimum(mean[rub & has_track], 6)
        rc = np.array([ROAD_COST[ROAD_RANK[k]][mode] if k < 99 else INF for k in road])
        c = np.minimum(mean, rc)
        c[rail] = np.minimum(c[rail], RAIL_COST[mode])
        out_cost[:, mode] = c

    lonlat = None
    rows = []
    ii = np.nonzero(valid)[0]
    ri, ci = ii // nx, ii % nx
    E = e0 + (ci + 0.5) * CELL; N = n1 - (ri + 0.5) * CELL
    lon, lat = gf.grid_to_wgs(E, N)
    hdr = ["gr", "E_yd", "N_yd", "lon", "lat"] + [f"frac_{n}" for n in names] + [
        "class_major", "road_best", "rail", "river", "stream_cross", "slope_class", "slope_est", "cost_foot", "cost_mt",
        "cost_trk", "conceal_m", "los_class"]
    fmt = lambda v: "inf" if not np.isfinite(v) else (f"{v:.2f}".rstrip("0").rstrip("."))  # noqa: E731
    import gzip
    with gzip.open(os.path.join(C.OUT, "grid100.csv.gz"), "wt", newline="") as fh:
        wtr = csv.writer(fh); wtr.writerow(hdr)
        for j, k in enumerate(ii):
            e, n = int(E[j] - CELL / 2), int(N[j] - CELL / 2)
            cm = names[major[k]]
            wtr.writerow([f"{(e % 100000) // 100:03d}{(n % 100000) // 100:03d}", e, n, f"{lon[j]:.6f}", f"{lat[j]:.6f}"]
                         + [f"{v:.2f}".rstrip("0").rstrip(".") for v in frac[k]]
                         + [cm, ROAD_RANK[road[k]] if road[k] < 99 else "", int(rail[k]), int(river[k]), int(stream[k]),
                            int(sclass[k]), f"{slope.ravel()[k]:.2f}", fmt(out_cost[k, 0]), fmt(out_cost[k, 1]),
                            fmt(out_cost[k, 2]), CONCEAL[cm], "L1r" if trunk[k] else LOS[cm]])
    print("cells", len(ii), "csv KB", os.path.getsize(os.path.join(C.OUT, "grid100.csv.gz")) // 1024)
    # preview: foot cost (log) and slope class
    cf = out_cost[:, 0].reshape(ny, nx).copy(); cf[~np.isfinite(cf)] = 40
    img = cv2.applyColorMap(np.clip(np.log(cf + 1) / np.log(41) * 255, 0, 255).astype(np.uint8), cv2.COLORMAP_VIRIDIS)
    img[~valid.reshape(ny, nx)] = 255
    cv2.imwrite(os.path.join(C.CACHE, "grid100_foot.png"), cv2.resize(img, (nx * 2, ny * 2), interpolation=cv2.INTER_NEAREST))
    sl = cv2.applyColorMap((sclass.reshape(ny, nx) * 80).astype(np.uint8), cv2.COLORMAP_MAGMA)
    cv2.imwrite(os.path.join(C.CACHE, "grid100_slope.png"), cv2.resize(sl, (nx * 2, ny * 2), interpolation=cv2.INTER_NEAREST))
    stats = {m: {k: int(v) for k, v in zip(*np.unique(np.isfinite(out_cost[valid, i]), return_counts=True))}
             for i, m in enumerate(["foot", "mt", "trk"])}
    print("finite-cost cells per mode", stats)


if __name__ == "__main__":
    main()
