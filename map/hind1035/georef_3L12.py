"""Georeference HIND 1035 sheet 3L/12 "Singapore & Johore Bahru" (1:63,360, 4th edn 1945) and cut it into map tiles.

Input: the two committed half-resolution halves (hind1035_3L12_half_W.jpg x 0..5034, _E.jpg x 4634..9669; README).
Model: map/georef.py Sheet (the same model as the HIND 1076 mosaic): the four neatline corners are graticule
intersections read off the sheet, 103 deg 37'30" - 104 deg 00' E, 1 deg 12' - 1 deg 30' N; pixel -> sheet plane by
homography (absorbs scan rotation, about 0.2 deg, and paper shrinkage); polyconic on Everest 1830 for the plane
(over 22' x 18' the choice of projection is far below a pixel); sheet datum -> WGS84 by EPSG:4245 (Kertau 1968),
as for HIND 1076. Corner pixels (half-res) were read on 4x crops to about 1 px (5 m).
Check: checkpoints_3L12.csv (features read on the sheet with independent WGS84 coordinates: Copernicus DEM hill
summits and HIND 1076 / modern references), residuals in georef_3L12.json. Coastal features are not used
(landfill since 1942).
Outputs: map/frames/hind1035_3L12.json, map/hind1035/georef_3L12.json, cache/hind1035/tiles/{z}/{x}/{y}.webp
(z --zmin..--zmax, alpha = inside the map face), then:
    python3 map/pack_tiles.py cache/hind1035/tiles map/hind1035/tiles_3L12 --groups 11-13 14 15 --quality 72
usage: .venv-map/bin/python -I map/hind1035/georef_3L12.py [--zmin 11 --zmax 15] [--check-only]
"""
import argparse, csv, json, math, os, sys

import numpy as np
from PIL import Image
from pyproj import Transformer
from scipy.ndimage import map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "map"))
from georef import load  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
ORIG = 20037508.342789244
CORNERS = {"NW": {"px": [389.0, 543.0], "lonlat": [103.625, 1.5]}, "NE": {"px": [8162.5, 569.0], "lonlat": [104.0, 1.5]},
           "SW": {"px": [361.5, 6719.0], "lonlat": [103.625, 1.2]}, "SE": {"px": [8137.0, 6757.5], "lonlat": [104.0, 1.2]}}


def assemble():
    out = os.path.join(ROOT, "cache/hind1035/3L12_halfres.png")
    if not os.path.exists(out):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        w = Image.open(os.path.join(HERE, "hind1035_3L12_half_W.jpg")); e = Image.open(os.path.join(HERE, "hind1035_3L12_half_E.jpg"))
        full = Image.new("RGB", (9669, 7226), "white"); full.paste(w, (0, 0)); full.paste(e, (4634, 0)); full.save(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zmin", type=int, default=11); ap.add_argument("--zmax", type=int, default=15)
    ap.add_argument("--quality", type=int, default=80)
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    img_path = assemble()
    frame = {"image": os.path.relpath(img_path, ROOT), "sheet": "HIND 1035 3L/12", "size": [9669, 7226], "corners": CORNERS,
             "lonlat_datum": "sheet graticule (Everest 1830; treated as Kertau 1968, EPSG:4245)",
             "note": "corner pixels read by eye on 4x crops of the half-resolution assembly; see map/hind1035/georef_3L12.py"}
    fpath = os.path.join(ROOT, "map/frames/hind1035_3L12.json")
    json.dump(frame, open(fpath, "w"), indent=1)
    sh = load(fpath, "kertau")
    # checkpoints
    k = math.cos(math.radians(1.35)); to_m = Transformer.from_crs(4326, 3857, always_xy=True)
    rows = list(csv.DictReader(open(os.path.join(HERE, "checkpoints_3L12.csv"))))
    res = []
    for r in rows:
        lon, lat = sh.px_to_wgs(np.array([float(r["px"])]), np.array([float(r["py"])]))
        dx = (float(lon[0]) - float(r["lon"])) * 111320 * math.cos(math.radians(float(r["lat"])))
        dy = (float(lat[0]) - float(r["lat"])) * 110570
        res.append({"name": r["name"], "kind": r["kind"], "ref": r["ref"], "de_m": round(dx), "dn_m": round(dy), "d_m": round(math.hypot(dx, dy))})
    allres = res
    res = [x for x in allres if not x["kind"].endswith("?")]  # kind ending "?" = doubtful identification, listed but not scored
    d = np.array([x["d_m"] for x in res]) if res else np.array([np.nan])
    rep = {"checkpoints": len(res), "rms_m": round(float(np.sqrt(np.mean(d ** 2))), 1), "median_m": round(float(np.median(d)), 1),
           "max_m": round(float(d.max()), 1), "mean_shift_e_m": round(float(np.mean([x["de_m"] for x in res])), 1) if res else None,
           "mean_shift_n_m": round(float(np.mean([x["dn_m"] for x in res])), 1) if res else None, "per_point": allres}
    lon, lat = sh.outline_wgs()
    bounds = [[float(np.min(lat)), float(np.min(lon))], [float(np.max(lat)), float(np.max(lon))]]
    xs = np.array([CORNERS[c]["px"][0] for c in CORNERS]); mpp = (41700 / (xs.max() - xs.min()))
    json.dump({"source": "HIND 1035 3L/12 Singapore & Johore Bahru, 4th edn 1945 (NLA), half-resolution halves in map/hind1035/",
               "frame": "map/frames/hind1035_3L12.json", "model": "map/georef.py Sheet: corner homography + polyconic (Everest) + Kertau->WGS84",
               "ground_m_per_px_approx": round(mpp, 2), "bounds_wgs84": bounds, "check": rep}, open(os.path.join(HERE, "georef_3L12.json"), "w"), indent=1)
    print(json.dumps({k2: v for k2, v in rep.items() if k2 != "per_point"}), file=sys.stderr)
    for x in res:
        print(f"  {x['name']:32s} {x['kind']:9s} dE {x['de_m']:5d}  dN {x['dn_m']:5d}  |d| {x['d_m']:4d} m  ({x['ref']})", file=sys.stderr)
    if a.check_only:
        return
    img = np.asarray(Image.open(img_path).convert("RGB"))
    to_g = Transformer.from_crs(3857, 4326, always_xy=True)
    (la0, lo0), (la1, lo1) = bounds
    x0m, y0m = to_m.transform(lo0, la0); x1m, y1m = to_m.transform(lo1, la1)
    td = os.path.join(ROOT, "cache/hind1035/tiles"); per = {}
    for z in range(a.zmin, a.zmax + 1):
        span = 2 * ORIG / 2 ** z
        # pre-smooth by the zoom's reduction factor (anti-aliasing): sample a downscaled copy
        f = min(1.0, mpp / (span / 256))
        src = img if f >= 0.99 else np.asarray(Image.fromarray(img).resize((max(1, int(img.shape[1] * f)), max(1, int(img.shape[0] * f))), Image.LANCZOS))
        n = 0
        for tx in range(int((x0m + ORIG) // span), int((x1m + ORIG) // span) + 1):
            for ty in range(int((ORIG - y1m) // span), int((ORIG - y0m) // span) + 1):
                c = (np.arange(256) + .5) / 256 * span
                MX, MY = np.meshgrid(-ORIG + tx * span + c, ORIG - ty * span - c)
                glon, glat = to_g.transform(MX, MY)
                inside = sh.inside(glon, glat)
                if not inside.any():
                    continue
                px, py = sh.wgs_to_px(glon, glat)
                out = np.zeros((256, 256, 4), np.uint8)
                for b in range(3):
                    out[..., b] = np.clip(map_coordinates(src[..., b], [py * f, px * f], order=1, mode="constant", cval=255), 0, 255)
                out[..., 3] = inside * 255
                os.makedirs(os.path.join(td, str(z), str(tx)), exist_ok=True)
                Image.fromarray(out, "RGBA").save(os.path.join(td, str(z), str(tx), f"{ty}.webp"), "WEBP", quality=a.quality)
                n += 1
        per[z] = n; print("z", z, n, "tiles", file=sys.stderr)
    json.dump({"format": "webp", "tile_size": 256, "bounds_wgs84": bounds, "zmin": a.zmin, "zmax": a.zmax, "per_zoom": per},
              open(os.path.join(td, "tiles.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
