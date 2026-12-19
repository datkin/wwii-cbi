"""Contours from the ~90 m Copernicus DEM as simplified GeoJSON.

Levels: every 100 m to 500 m, then every 250 m (750, 1000, ... 2000). The DEM is lightly smoothed (Gaussian,
sigma 1.5 px) before tracing; lines are simplified (Douglas-Peucker, --tol degrees, ~100 m), coordinates rounded
to 4 decimals, and closed loops / fragments shorter than --min-km are dropped. One MultiLineString per level.

Properties: elev (m, int), major (bool: 500 m multiples), interval (100 or 250).

Usage: .venv-geo/bin/python -I map/geodata/contours.py [--tol 0.001 --min-km 3]
"""
import argparse, json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import rasterio
from scipy import ndimage
from skimage import measure
from shapely.geometry import LineString, box, mapping
from shapely import set_precision
from common import WORK, OUT, MAP_BOUNDS

LEVELS = [100, 200, 300, 400, 500, 750, 1000, 1250, 1500, 1750, 2000]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tol", type=float, default=0.001)
    ap.add_argument("--min-km", type=float, default=3.0)
    a = ap.parse_args()
    with rasterio.open(WORK / "dem90.tif") as s:
        dem = s.read(1); tr = s.transform
    with rasterio.open(WORK / "sea90.tif") as s:
        sea = s.read(1).astype(bool)
    dem[(dem <= -9000) | sea] = -50
    dem = ndimage.gaussian_filter(dem, 1.5)
    b = MAP_BOUNDS
    clip = box(b["lon0"], b["lat0"], b["lon1"], b["lat1"])
    feats = []
    for lv in LEVELS:
        lines = []
        for c in measure.find_contours(dem, lv):
            lon = tr.c + (c[:, 1] + 0.5) * tr.a
            lat = tr.f + (c[:, 0] + 0.5) * tr.e
            if len(lon) < 3:
                continue
            ls = LineString(np.c_[lon, lat])
            if ls.length * 111 < a.min_km:
                continue
            ls = ls.simplify(a.tol, preserve_topology=False).intersection(clip)
            if ls.is_empty:
                continue
            for g in getattr(ls, "geoms", [ls]):
                if g.length * 111 >= a.min_km / 2:
                    lines.append([[round(x, 4), round(y, 4)] for x, y in g.coords])
        if lines:
            feats.append(dict(type="Feature", properties=dict(elev=lv, major=lv % 500 == 0, interval=100 if lv <= 500 else 250),
                              geometry=dict(type="MultiLineString", coordinates=lines)))
        print(lv, len(lines), "lines", sum(len(l) for l in lines), "vertices", flush=True)
    fc = dict(type="FeatureCollection",
              name="contours", source="Copernicus DEM GLO-30 (resampled to 3 arcsec), see map/geodata/README.md",
              features=feats)
    p = OUT / "contours.geojson"
    p.write_text(json.dumps(fc, separators=(",", ":")))
    print(p, round(p.stat().st_size / 1e6, 2), "MB")


if __name__ == "__main__":
    main()
