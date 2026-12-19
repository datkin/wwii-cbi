"""Georeference the stitched 1:25,000 Singapore mosaic from ground control points and cut it into map tiles.

GCPs (map/sg25k/gcps.csv): name, kind (junction / hill / trig / bridge / reservoir), px, py (pixels on
cache/sg25k/mosaic.png, x right, y down), lat, lon (WGS84), acc_m (accuracy of the reference coordinate),
use (1/0), ref (where lat/lon come from). Use inland road junctions, hill tops and trig points: the island's
coastline has moved by up to several km since 1942 (landfill at Jurong, Tuas, Changi, Marina, Punggol,
Pasir Ris and the Kranji / Sungei Kadut reclamation), so modern coastal features are never control points.
Candidates with modern coordinates are in gcp_ref.csv; read px/py off the mosaic for each one you can find.

Model: polynomial of order --order (1 affine, 2 default, 3 needs >= 15 GCPs) from mosaic pixels to EPSG:3857
metres on normalised coordinates, fitted by least squares with iterative rejection of GCPs whose residual is
> 3 x the median and > --reject-m metres. Reported: RMS, median and maximum residual, leave-one-out RMS for
orders 1-3, and a Jacobian sign check (no folding) over the mapped area.

Outputs: map/sg25k/georef.json (coefficients and the report), map/sg25k/gcps_report.csv (per-GCP residuals),
cache/sg25k/tiles/{z}/{x}/{y}.webp z --zmin..--zmax (white made transparent outside the sheet) + tiles.json,
then pack with:  python3 map/pack_tiles.py cache/sg25k/tiles map/sg25k --groups 11-13 14 15
usage: python3 -I map/sg25k/georef.py [--order 2] [--zmin 11 --zmax 15] [--no-tiles]
"""
import argparse, csv, json, math, os

import cv2
import numpy as np

cv2.setNumThreads(4)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
R = 6378137.0
ORIG = 20037508.342789244


def merc(lat, lon):
    return R * math.radians(lon), R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def unmerc(x, y):
    return math.degrees(2 * math.atan(math.exp(y / R)) - math.pi / 2), math.degrees(x / R)


def terms(p, order):
    x, y = p[:, 0], p[:, 1]
    t = [np.ones_like(x), x, y]
    if order >= 2: t += [x * x, x * y, y * y]
    if order >= 3: t += [x ** 3, x * x * y, x * y * y, y ** 3]
    return np.stack(t, -1)


class Poly:
    def __init__(s, src, dst, order):
        s.order = order
        s.no, s.ns = src.mean(0), float(np.abs(src - src.mean(0)).max() or 1)
        s.c = np.linalg.lstsq(terms((src - s.no) / s.ns, order), dst, rcond=None)[0]

    def __call__(s, p):
        p = np.atleast_2d(np.asarray(p, float))
        return terms((p - s.no) / s.ns, s.order) @ s.c

    def js(s):
        return {"order": s.order, "src_offset": s.no.tolist(), "src_scale": s.ns, "coeffs": s.c.tolist(),
                "terms": "[1, x, y, x^2, xy, y^2, x^3, x^2y, xy^2, y^3][:n] on (p - src_offset) / src_scale"}


def fit(P, M, order, reject_m):
    use = np.ones(len(P), bool)
    for _ in range(10):
        f = Poly(P[use], M[use], order)
        r = np.hypot(*(f(P) - M).T)
        med = np.median(r[use])
        bad = use & (r > 3 * med) & (r > reject_m)
        if not bad.any():
            break
        use[np.argmax(np.where(bad, r, -1))] = False
    return f, r, use


def loo(P, M, use, order):
    e = []
    idx = np.where(use)[0]
    for i in idx:
        m = use.copy(); m[i] = False
        if m.sum() < {1: 3, 2: 6, 3: 10}[order] + 2:
            return None
        e.append(float(np.hypot(*(Poly(P[m], M[m], order)(P[i:i + 1]) - M[i])[0])))
    return float(np.sqrt(np.mean(np.square(e))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(ROOT, "cache/sg25k"))
    ap.add_argument("--gcps", default=os.path.join(HERE, "gcps.csv"))
    ap.add_argument("--order", type=int, default=2)
    ap.add_argument("--reject-m", type=float, default=150.0)
    ap.add_argument("--zmin", type=int, default=11); ap.add_argument("--zmax", type=int, default=15)
    ap.add_argument("--quality", type=int, default=72)
    ap.add_argument("--no-tiles", action="store_true")
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    rows = [r for r in csv.DictReader(open(a.gcps)) if r.get("px") and r.get("use", "1") != "0"]
    P = np.array([[float(r["px"]), float(r["py"])] for r in rows])
    M = np.array([merc(float(r["lat"]), float(r["lon"])) for r in rows])
    k = math.cos(math.radians(1.35))           # Mercator scale factor at Singapore: report ground metres
    f, res, use = fit(P, M, a.order, a.reject_m / k)
    g = res * k
    rep = {"gcps": len(rows), "used": int(use.sum()), "rejected": [rows[i]["name"] for i in np.where(~use)[0]],
           "order": a.order, "rms_m": round(float(np.sqrt(np.mean(g[use] ** 2))), 1),
           "median_m": round(float(np.median(g[use])), 1), "max_m": round(float(g[use].max()), 1)}
    for o in (1, 2, 3):
        l = loo(P, M, use, o)
        rep[f"loo_rms_m_order{o}"] = None if l is None else round(l * k, 1)
    inv = Poly(M[use], P[use], a.order)
    m = cv2.imread(os.path.join(a.cache, "mosaic.png"), cv2.IMREAD_COLOR)
    H, W = m.shape[:2]
    # mapped area: non-white pixels' bounding hull (the sheet), for the Jacobian check and the tile mask
    grey = cv2.cvtColor(cv2.resize(m, None, fx=1 / 8, fy=1 / 8, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    ys, xs = np.where(grey < 245)
    hull = cv2.convexHull(np.stack([xs, ys], -1).astype(np.int32)) * 8 if len(xs) else np.array([[[0, 0]], [[W, 0]], [[W, H]], [[0, H]]])
    gx, gy = np.meshgrid(np.linspace(0, W, 40), np.linspace(0, H, 40)); q = np.stack([gx.ravel(), gy.ravel()], -1)
    J = np.stack([(f(q + [1, 0]) - f(q)), (f(q + [0, 1]) - f(q))], -1)
    det = J[:, 0, 0] * J[:, 1, 1] - J[:, 0, 1] * J[:, 1, 0]
    rep["jacobian_one_sign"] = bool((det > 0).all() or (det < 0).all())
    mpp = np.sqrt(np.abs(det)) * k
    rep["ground_m_per_px"] = {"min": round(float(mpp.min()), 2), "median": round(float(np.median(mpp)), 2), "max": round(float(mpp.max()), 2)}
    rep["implied_scale_at_400ppi"] = round(float(np.median(mpp)) / (0.0254 / 400))
    corners = f(np.array([[0, 0], [W, 0], [0, H], [W, H]], float))
    sw, ne = unmerc(corners[:, 0].min(), corners[:, 1].min()), unmerc(corners[:, 0].max(), corners[:, 1].max())
    rep["bounds_wgs84"] = [[sw[0], sw[1]], [ne[0], ne[1]]]
    with open(os.path.join(a.out, "gcps_report.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["name", "kind", "px", "py", "lat", "lon", "used", "resid_m"])
        for r, u, e in zip(rows, use, g):
            w.writerow([r["name"], r.get("kind", ""), r["px"], r["py"], r["lat"], r["lon"], int(u), round(float(e), 1)])
    json.dump({"source": "JACAR C14110770300 シンガポール（昭南島）全図 1/2.5万, stitched by map/sg25k/stitch.py",
               "crs": "EPSG:3857", "forward": f.js(), "inverse": inv.js(), "report": rep},
              open(os.path.join(a.out, "georef.json"), "w"), indent=1)
    print(json.dumps(rep, indent=1))
    if a.no_tiles:
        return
    # XYZ tiles straight from the mosaic through the inverse polynomial (no intermediate raster)
    td = os.path.join(a.cache, "tiles"); n_t = 0
    mask = np.zeros((H, W), np.uint8); cv2.fillPoly(mask, [hull.reshape(-1, 2)], 255)
    x0m, y0m, x1m, y1m = corners[:, 0].min(), corners[:, 1].min(), corners[:, 0].max(), corners[:, 1].max()
    per = {}
    for z in range(a.zmin, a.zmax + 1):
        span = 2 * ORIG / 2 ** z
        tx0, tx1 = int((x0m + ORIG) // span), int((x1m + ORIG) // span)
        ty0, ty1 = int((ORIG - y1m) // span), int((ORIG - y0m) // span)
        # source pre-scaled so a source pixel is about one output pixel (anti-aliasing)
        f_src = min(1.0, float(np.median(mpp)) / (span / 256))
        src = cv2.resize(m, None, fx=f_src, fy=f_src, interpolation=cv2.INTER_AREA) if f_src < 1 else m
        msk = cv2.resize(mask, (src.shape[1], src.shape[0]), interpolation=cv2.INTER_NEAREST)
        cnt = 0
        for tx in range(tx0, tx1 + 1):
            for ty in range(ty0, ty1 + 1):
                px = (np.arange(256) + .5) / 256 * span
                X = -ORIG + tx * span + px; Y = ORIG - ty * span - px
                gxx, gyy = np.meshgrid(X, Y)
                pp = inv(np.stack([gxx.ravel(), gyy.ravel()], -1)) * f_src
                mx = pp[:, 0].reshape(256, 256).astype(np.float32); my = pp[:, 1].reshape(256, 256).astype(np.float32)
                al = cv2.remap(msk, mx, my, cv2.INTER_NEAREST, borderValue=0)
                if not al.any():
                    continue
                rgb = cv2.remap(src, mx, my, cv2.INTER_LINEAR, borderValue=(255, 255, 255))
                out = np.dstack([rgb, al])
                os.makedirs(os.path.join(td, str(z), str(tx)), exist_ok=True)
                cv2.imwrite(os.path.join(td, str(z), str(tx), f"{ty}.webp"), out, [cv2.IMWRITE_WEBP_QUALITY, a.quality])
                cnt += 1
        per[z] = cnt; n_t += cnt
        print("z", z, cnt, "tiles")
    json.dump({"format": "webp", "tile_size": 256, "bounds_wgs84": rep["bounds_wgs84"], "zmin": a.zmin, "zmax": a.zmax, "per_zoom": per},
              open(os.path.join(td, "tiles.json"), "w"), indent=1)
    print(n_t, "tiles ->", td)


if __name__ == "__main__":
    main()
