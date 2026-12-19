"""Build the data and images of the static Sungkai tactical-layer inspector (Leaflet, CRS.Simple in sheet pixels).

Writes into OUT (the page itself, OUT/index.html, is hand-written and not touched here):
  sheet/overview.webp        whole stitched sheet, ~3000 px wide
  sheet/c_<row>_<col>.webp   full-resolution chunks (5 rows x 4 cols), loaded by the page on zoom
  data.json                  all layers in full-res sheet px (y down), edits, history checks, hand check, georef fit
  grid/<metric>.png          grid100 rasters at 1/4 sheet resolution, palette PNG, one colour per legend bin
  grid/cells.b64.txt         grid100 values for hover, packed then base64 (artifacts cannot serve .bin) (layout in data.json grid.fields)
Inputs: map/tactical/sungkai/*, map/hind1035/sungkai_3B2/sungkai_full_[NS].jpg (S starts at y 7664; see stitch.py).
Usage: python3 -I map/tactical/build_viewer.py OUT [--data-only]   (--data-only keeps the sheet images; run from the repo root; needs numpy, Pillow with WebP, pyproj)
"""
import csv, gzip, json, math, os, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
SRC = "map/hind1035/sungkai_3B2"
SK = C.OUT
S0, CUT = 7664, 7864  # S half starts at y 7664; take rows >= 7864 from S (as stitch.py)
NROW, NCOL, Q = 5, 4, 70
OV_W = 3000
GRID_SCALE = 4  # grid raster px = sheet px / 4
LAYERS = ["areas", "water", "roads", "railways", "bridges", "buildings", "milestones", "points"]

# grid legends: bins (upper bounds) and colours; the page draws the legend from the same lists in data.json
COST_BINS = [0.5, 1, 2, 3, 5, 12, 18, 30]
COST_COL = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0f4a96", "#0e3d7e"]
INF_COL = "#2a2a2a"
COVER = [(0, "none", "#fbe3cf"), (100, "100 m", "#f6a26b"), (50, "50 m", "#e06a1f"), (25, "25 m", "#9a400c")]
LOS = [("L3", "L3 1000 m+", "#e4dcfb"), ("L2", "L2 150–400 m", "#b3a0f0"), ("L1", "L1 75 m", "#7f62e4"),
       ("L0", "L0 25 m", "#4a2db5"), ("L1r", "L1r along trunk road", "#f2a600")]
CLASSES = ["open", "rubber", "jungle", "swamp_tree", "swamp_open", "kampong", "water"]
ROADS = ["", "aw_2", "law_2", "aw_1", "law_1", "fw", "uncl", "cart", "bridle", "foot"]
# verdicts as in map/tactical/README.md (History checks table)
VERDICT = {"MS 60 -> MS 79 (penetration)": "✓ by milestones; measured road 5.7% short",
           "MS 60 -> Trolak bridge (break-in)": "✓",
           "Trolak bridge -> Slim River road bridge": "✗ JACAR sketch ~40% short; use 18.5 km",
           "Slim River road bridge -> MS 79 (tank stop)": "~ JACAR short by ~1.6 km",
           "MS 60 -> Slim River road bridge": "✓"}


def load_sheet():
    n = Image.open(f"{SRC}/sungkai_full_N.jpg").convert("RGB")
    s = Image.open(f"{SRC}/sungkai_full_S.jpg").convert("RGB")
    W, H = n.size[0], S0 + s.size[1]
    full = Image.new("RGB", (W, H))
    full.paste(n.crop((0, 0, W, CUT)), (0, 0))
    full.paste(s.crop((0, CUT - S0, W, s.size[1])), (0, CUT))
    return full


def sheet_images(out, write=True):
    os.makedirs(f"{out}/sheet", exist_ok=True)
    full = load_sheet() if write else None
    W, H = full.size if write else (12188, 15728)
    if write:
        full.resize((OV_W, round(H * OV_W / W)), Image.LANCZOS).save(f"{out}/sheet/overview.webp", quality=72, method=6)
    xs = np.linspace(0, W, NCOL + 1).round().astype(int)
    ys = np.linspace(0, H, NROW + 1).round().astype(int)
    chunks = []
    for r in range(NROW):
        for c in range(NCOL):
            f = f"sheet/c_{r}_{c}.webp"
            chunks.append({"f": f, "b": [int(xs[c]), int(ys[r]), int(xs[c + 1]), int(ys[r + 1])]})
            if not write:
                continue
            full.crop((xs[c], ys[r], xs[c + 1], ys[r + 1])).save(f"{out}/{f}", quality=Q, method=6)
            print(f, os.path.getsize(f"{out}/{f}") // 1024, "KB", flush=True)
    return {"w": W, "h": H, "overview": "sheet/overview.webp", "chunks": chunks}


def to_px(coords):
    a = np.asarray(coords, float)
    p = C.ll2px(a.reshape(-1, 2)).reshape(a.shape)
    return np.round(p, 1).tolist()


def geom_px(g):
    t, c = g["type"], g["coordinates"]
    if t == "Point":
        return {"type": t, "coordinates": to_px([c])[0]}
    if t in ("LineString", "MultiPoint"):
        return {"type": t, "coordinates": to_px(c)}
    if t in ("Polygon", "MultiLineString"):
        return {"type": t, "coordinates": [to_px(r) for r in c]}
    if t == "MultiPolygon":
        return {"type": t, "coordinates": [[to_px(r) for r in p] for p in c]}
    raise ValueError(t)


def layers():
    out = {}
    for name in LAYERS:
        fc = json.load(open(f"{SK}/{name}.geojson"))
        out[name] = [{"p": {k: v for k, v in f["properties"].items() if k != "sheet"}, "g": geom_px(f["geometry"])}
                     for f in fc["features"]]
    return out


def fit_poly(x, y, vals, deg):
    """Least-squares polynomial in normalised x, y; returns dict for the page (same term order as poly_eval in JS)."""
    mx, my, s = float(x.mean()), float(y.mean()), float(max(np.ptp(x), np.ptp(y)) / 2)
    u, v = (x - mx) / s, (y - my) / s
    A = np.stack([u ** i * v ** j for i in range(deg + 1) for j in range(deg + 1 - i)], -1)
    co = [np.linalg.lstsq(A, t, rcond=None)[0] for t in vals]
    res = [float(np.abs(A @ c - t).max()) for c, t in zip(co, vals)]
    return {"deg": deg, "mx": mx, "my": my, "s": s, "c": [c.tolist() for c in co]}, res


def georef(W, H):
    xs, ys = np.meshgrid(np.linspace(0, W, 41), np.linspace(0, H, 51))
    x, y = xs.ravel(), ys.ravel()
    ll = C.px2ll(np.stack([x, y], -1))
    fit, res = fit_poly(x, y, [ll[:, 0], ll[:, 1]], 3)
    fit["max_err_m"] = round(max(res[0] * 111320 * math.cos(math.radians(3.9)), res[1] * 110570), 2)
    S = C.sheet()
    A = S.gf.poly_terms(x, y)
    gfit, gres = fit_poly(x, y, [A @ S.ce, A @ S.cn], 2)
    gfit["max_err_yd"] = round(max(gres), 3)
    print("px->lonlat fit max err m", fit["max_err_m"], "; px->grid fit max err yd", gfit["max_err_yd"])
    return fit, gfit


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def grid(out, W, H):
    """grid100 -> per-metric palette PNGs in sheet px / GRID_SCALE, plus packed cell values."""
    os.makedirs(f"{out}/grid", exist_ok=True)
    rows = list(csv.DictReader(gzip.open(f"{SK}/grid100.csv.gz", "rt")))
    e0, n1, nx, ny = 409000, 300000, 300, 300
    fl = lambda v: math.inf if v == "inf" else float(v)  # noqa: E731
    # packed record per cell (row-major from the north): 7 fractions u8 (x100), class u8, road u8, flags u8
    # (1 rail, 2 river, 4 stream_cross), slope_class u8, slope_est u8 (x100), conceal u8, los u8,
    # cost foot/mt/trk u16 (x100, 65535 = impassable)
    rec = np.zeros((ny * nx, 20), np.uint8)
    cost = np.full((3, ny * nx), np.inf)
    cover = np.zeros(ny * nx, np.int16); los = np.zeros(ny * nx, np.int16); valid = np.zeros(ny * nx, bool)
    lcode = {k: i for i, (k, _, _) in enumerate(LOS)}
    for r in rows:
        col = (int(r["E_yd"]) - e0) // 100; row = (n1 - 100 - int(r["N_yd"])) // 100
        k = row * nx + col
        valid[k] = True
        b = rec[k]
        b[0:7] = [round(float(r[f"frac_{c}"]) * 100) for c in CLASSES]
        b[7] = CLASSES.index(r["class_major"]); b[8] = ROADS.index(r["road_best"])
        b[9] = int(r["rail"]) | int(r["river"]) << 1 | int(r["stream_cross"]) << 2
        b[10] = int(r["slope_class"]); b[11] = min(255, round(float(r["slope_est"]) * 100))
        b[12] = int(r["conceal_m"]); b[13] = lcode[r["los_class"]]
        for m, key in enumerate(("cost_foot", "cost_mt", "cost_trk")):
            v = fl(r[key]); cost[m, k] = v
            u = 65535 if not math.isfinite(v) else min(65534, round(v * 100))
            b[14 + 2 * m] = u & 255; b[15 + 2 * m] = u >> 8
        cover[k] = int(r["conceal_m"]); los[k] = lcode[r["los_class"]]
    import base64
    open(f"{out}/grid/cells.b64.txt", "w").write(base64.b64encode(rec.tobytes()).decode())

    # cell index of every raster pixel (pixel centres, exact grid model)
    S = C.sheet()
    gw, gh = math.ceil(W / GRID_SCALE), math.ceil(H / GRID_SCALE)
    yy, xx = np.mgrid[0:gh, 0:gw]
    px, py = (xx.ravel() + .5) * GRID_SCALE, (yy.ravel() + .5) * GRID_SCALE
    A = S.gf.poly_terms(px, py)
    E, N = A @ S.ce, A @ S.cn
    ci, ri = np.floor((E - e0) / 100).astype(int), np.floor((n1 - N) / 100).astype(int)
    inside = (ci >= 0) & (ci < nx) & (ri >= 0) & (ri < ny)
    kk = np.where(inside, ri * nx + ci, 0)
    inside &= valid[kk]
    hatch = ((xx.ravel() + yy.ravel()) % 6) < 3  # diagonal stripes for impassable

    def save(name, idx, cols, inf_idx=None):
        # idx: palette index per cell (0 = transparent); cols: palette colours for 1..n
        pal = [(0, 0, 0)] + [hexrgb(c) for c in cols]
        p = np.where(inside, idx[kk], 0).astype(np.uint8)
        if inf_idx is not None:
            p[(p == inf_idx) & ~hatch] = 0
        im = Image.fromarray(p.reshape(gh, gw), "P")
        im.putpalette([v for c in pal for v in c])
        im.info["transparency"] = 0
        im.save(f"{out}/grid/{name}.png", optimize=True, transparency=0)
        print(name, os.path.getsize(f"{out}/grid/{name}.png") // 1024, "KB")

    metrics = {}
    for m, name in enumerate(("foot", "mt", "trk")):
        v = cost[m]
        idx = np.where(np.isfinite(v), np.searchsorted(COST_BINS, v) + 1, len(COST_BINS) + 1)
        idx = np.minimum(idx, len(COST_BINS) + 1)
        idx[np.isfinite(v) & (v > COST_BINS[-1])] = len(COST_BINS)
        save(name, idx, COST_COL + [INF_COL], inf_idx=len(COST_BINS) + 1)
        metrics[name] = {"f": f"grid/{name}.png", "kind": "cost",
                         "legend": [[f"≤{b:g}", c] for b, c in zip(COST_BINS, COST_COL)] + [["∞ impassable", INF_COL]]}
    cidx = np.zeros(ny * nx, np.int16)
    for i, (v, _, _) in enumerate(COVER):
        cidx[cover == v] = i + 1
    save("cover", cidx, [c for _, _, c in COVER])
    metrics["cover"] = {"f": "grid/cover.png", "kind": "cover", "legend": [[lab, c] for _, lab, c in COVER]}
    save("los", los + 1, [c for _, _, c in LOS])
    metrics["los"] = {"f": "grid/los.png", "kind": "los", "legend": [[lab, c] for _, lab, c in LOS]}
    return {"nx": nx, "ny": ny, "e0": e0, "n1": n1, "rec": 20, "bin": "grid/cells.b64.txt", "classes": CLASSES,
            "roads": ROADS, "los": [k for k, _, _ in LOS], "bounds": [0, 0, gw * GRID_SCALE, gh * GRID_SCALE],
            "metrics": metrics}


def trunk_path(lay, c0, c1):
    """Trunk-road polyline in px between chainages c0 and c1 (m), from the route=trunk segments."""
    segs = sorted((f for f in lay["roads"] if f["p"].get("route") == "trunk"), key=lambda f: f["p"]["chain_from_m"])
    pts = []
    for f in segs:
        a, b = f["p"]["chain_from_m"], f["p"]["chain_to_m"]
        if b < c0 or a > c1:
            continue
        xy = np.asarray(f["g"]["coordinates"])
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(xy, axis=0).T))]
        ch = a + (b - a) * d / d[-1]  # chainage along the segment, proportional to drawn length
        keep = (ch >= c0) & (ch <= c1)
        seg = [np.interp(c0, ch, xy[:, 0]), np.interp(c0, ch, xy[:, 1])] if a < c0 else None
        if seg:
            pts.append(seg)
        pts += xy[keep].tolist()
        if b > c1:
            pts.append([np.interp(c1, ch, xy[:, 0]), np.interp(c1, ch, xy[:, 1])])
    return [[round(float(x), 1), round(float(y), 1)] for x, y in pts]


def history(lay):
    h = json.load(open(f"{SK}/history_check.json"))
    ms = {f["p"]["ms"]: f for f in lay["milestones"] if f["p"].get("count") == "perak"}
    br = {f["p"].get("name"): f for f in lay["bridges"]}
    chk = {c["check"]: dict(c, verdict=VERDICT.get(c["check"], "")) for c in h["checks"]}
    pt = lambda f: f["g"]["coordinates"]  # noqa: E731
    trol, slim = br["Trolak bridge (S Trolak)"], br["Slim River road bridge (RCB)"]
    marks = [
        {"id": "ms60", "label": "MS 60", "xy": pt(ms[60]), "title": "MS 60: start of the tank thrust (Trolak defile)",
         "checks": [chk["MS 60 -> Trolak bridge (break-in)"], chk["MS 60 -> MS 79 (penetration)"]]},
        {"id": "trolak", "label": "Trolak br. MS 63.75", "xy": pt(trol), "title": "Trolak bridge (S Trolak), at MS 63.75",
         "pos": {"sheet": "MS 63.75", "source": "Kirby Map 16: MS 63½", "verdict": "✓"},
         "checks": [chk["MS 60 -> Trolak bridge (break-in)"], chk["Trolak bridge -> Slim River road bridge"]]},
        {"id": "slim", "label": "Slim R. br. MS 76.16", "xy": pt(slim), "title": "Slim River road bridge (RCB), at MS 76.16",
         "pos": {"sheet": "MS 76.16", "source": "Kirby Map 16: bridge at MS 76", "verdict": "✓"},
         "checks": [chk["Trolak bridge -> Slim River road bridge"], chk["MS 60 -> Slim River road bridge"]]},
        {"id": "ms79", "label": "MS 79 tanks halted", "xy": pt(ms[79]),
         "title": "MS 79 (Kg S Bil): leading tank stopped by a 4.5-in howitzer of 155 Fd Regt",
         "checks": [chk["Slim River road bridge -> MS 79 (tank stop)"], chk["MS 60 -> MS 79 (penetration)"]]},
    ]
    c0, c1 = ms[60]["p"]["chain_m"], ms[79]["p"]["chain_m"]
    keys = sorted(ms)
    chain = lambda m: float(np.interp(m, keys, [ms[k]["p"]["chain_m"] for k in keys]))  # noqa: E731
    c0, c1 = chain(60), chain(79)
    stops = [(marks[0]["label"], 60), (marks[1]["label"], 63.75), (marks[2]["label"], 76.16), (marks[3]["label"], 79)]
    route = {"from": "MS 60 (Trolak)", "to": "MS 79", "chain": [c0, c1], "len_m": round(c1 - c0),
             "xy": trunk_path(lay, c0, c1), "stops": [{"label": lab, "ms": m, "chain_m": round(chain(m))} for lab, m in stops]}
    return {"marks": marks, "route": route, "spacing": h["milestone_spacing_mi"], "ms54_84_mi": h["ms54_84_mi"],
            "bridges_as_ms": h["bridges_as_ms"]}


def handcheck(lay):
    """Hand-check points with the class of the current areas layer at each point (the csv's `pred` is from the first run)."""
    from shapely.geometry import Point, shape
    from shapely.strtree import STRtree
    polys = [shape(f["g"]) for f in lay["areas"]]
    cls = [f["p"]["class"] for f in lay["areas"]]
    tree = STRtree(polys)
    pts = {r["id"]: r for r in csv.DictReader(open(f"{SK}/handcheck_points.csv"))}
    for r in csv.DictReader(open(f"{SK}/handcheck_labels.csv")):
        if r["id"] in pts:
            pts[r["id"]].update(label=r["label"], note=r["note"])
    out = []
    for p in pts.values():
        pt = Point(int(p["px"]), int(p["py"]))
        hit = [i for i in tree.query(pt) if polys[i].covers(pt)]
        now = cls[hit[0]] if hit else cls[int(tree.nearest(pt))]
        out.append({"id": int(p["id"]), "sample": p["sample"], "xy": [int(p["px"]), int(p["py"])], "pred": now,
                    "pred_v1": p["pred"], "truth": p.get("label"), "note": p.get("note") or "", "in_poly": bool(hit)})
    ok = sum(o["pred"] == o["truth"] for o in out)
    print(f"hand check vs current areas: {ok}/{len(out)} = {ok / len(out):.3f}")
    return {"points": out, "score": json.load(open(f"{SK}/handcheck_score.json"))}


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    sh = sheet_images(out, write="--data-only" not in sys.argv)
    lay = layers()
    ll, gfit = georef(sh["w"], sh["h"])
    g = grid(out, sh["w"], sh["h"])
    g["px2grid"] = gfit
    gc = json.load(open(f"{SK}/georef_check.json"))
    fr = json.load(open(C.FRAME))
    edits = json.load(open(f"{SK}/edits.geojson"))
    data = {"sheet": sh, "layers": lay, "edits": [f["properties"] for f in edits["features"]],
            "georef": {"px2ll": ll, "grid_rms_m": fr["gcp_rms_m"], "grid_max_m": fr["gcp_max_m"], "n_gcp": len(fr["gcps"]),
                       "graticule_rms_m": gc["rms_m"], "graticule_max_m": gc["max_m"], "graticule_n": gc["n"],
                       "m_per_px": round(C.M_PER_PX, 4), "neat": C.NEAT.round(1).tolist()},
            "history": history(lay), "handcheck": handcheck(lay), "grid": g}
    with open(f"{out}/data.json", "w") as fh:
        json.dump(data, fh, separators=(",", ":"), ensure_ascii=False)
    print("data.json", os.path.getsize(f"{out}/data.json") // 1024, "KB")


if __name__ == "__main__":
    main()
