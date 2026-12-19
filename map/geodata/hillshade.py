"""Hillshade XYZ tiles (grey + alpha, for overlay on the period map) from the Copernicus DEM.

For each zoom z the DEM is averaged onto that zoom's EPSG:3857 pixel grid (dem90 by default; dem30 from --src30-from),
shaded with a NW-light multi-directional model and a zoom-dependent vertical exaggeration, and written as
256 px RGBA PNG tiles. Default --mode shadow: one dark ink colour whose alpha is the shadow strength (flat
ground, sunlit slopes and sea transparent); it packs ~3x smaller than --mode grey (dark-to-light grey ramp with
alpha), which also lightens sunlit slopes. Empty tiles are skipped. Pack with map/pack_tiles.py afterwards (see README.md).

Inputs : cache/geodata/work/dem30.tif, dem90.tif, sea90.tif (dem.py)
Outputs: cache/geodata/work/hillshade_tiles/{z}/{x}/{y}.png + tiles.json

Usage: .venv-geo/bin/python -I map/geodata/hillshade.py [--zmin 6 --zmax 11]
"""
import argparse, json, math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import rasterio
from rasterio.warp import reproject, Resampling
from rasterio.transform import from_origin
from PIL import Image
from scipy import ndimage
from common import WORK, MAP_BOUNDS, R, tile_range

EXAG = {6: 14.0, 7: 10.0, 8: 7.0, 9: 4.5, 10: 2.6, 11: 1.6}   # vertical exaggeration per zoom
LIGHTS = [(315, 0.6), (270, 0.2), (0, 0.2)]   # azimuth (deg, clockwise from N), weight
ALT = 45.0
SHADOW_RGB, LIGHT_RGB = (28, 30, 36), (255, 255, 250)
SHADOW_A, LIGHT_A = 0.78, 0.45
DEAD = 0.03                       # |shade - flat| below this is transparent


def grid(z, bounds=MAP_BOUNDS):
    x0, x1, y0, y1 = tile_range(z, bounds)
    s = 2 * R / 2 ** z
    tr = from_origin(-R + x0 * s, R - y0 * s, s / 256, s / 256)
    return x0, y0, (x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256, tr


def warp(src_path, shape, tr, resampling, nodata):
    out = np.full(shape, nodata, np.float32)
    with rasterio.open(src_path) as src:
        reproject(rasterio.band(src, 1), out, dst_transform=tr, dst_crs="EPSG:3857", dst_nodata=nodata,
                  resampling=resampling, num_threads=4)
    return out


def shade(dem, tr, z, exag):
    # ground pixel size per row (Mercator scale = 1/cos(lat))
    H = dem.shape[0]
    ys = tr.f + (np.arange(H) + 0.5) * tr.e
    lat = np.degrees(2 * np.arctan(np.exp(ys / R * math.pi)) - math.pi / 2)
    px = tr.a * np.cos(np.radians(lat))[:, None]
    gy, gx = np.gradient(dem * exag)
    gx /= px; gy /= px          # gy: change per row (southwards)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)   # direction of steepest descent, clockwise from north (0 = N, pi/2 = E)
    zen = math.radians(90 - ALT)
    s = np.zeros_like(dem)
    for az, w in LIGHTS:
        s += w * (np.cos(zen) * np.cos(slope) + np.sin(zen) * np.sin(slope) * np.cos(math.radians(az) - aspect))
    return s - math.cos(zen)   # 0 = flat


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zmin", type=int, default=6)
    ap.add_argument("--zmax", type=int, default=11)
    ap.add_argument("--src30-from", type=int, default=12, help="use dem30 from this zoom up (else dem90)")
    ap.add_argument("--sigma", type=float, default=1.0, help="Gaussian smoothing of the gridded DEM, px")
    ap.add_argument("--mode", choices=["shadow", "grey"], default="shadow")
    ap.add_argument("--bbox", type=float, nargs=4, help="lat0 lon0 lat1 lon1 (test window)")
    ap.add_argument("--out", default=str(WORK / "hillshade_tiles"))
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    bounds = MAP_BOUNDS if not a.bbox else dict(lat0=a.bbox[0], lon0=a.bbox[1], lat1=a.bbox[2], lon1=a.bbox[3])
    per = {}
    for z in range(a.zmin, a.zmax + 1):
        x0, y0, W, H, tr = grid(z, bounds)
        src = WORK / ("dem30.tif" if z >= a.src30_from else "dem90.tif")
        dem = warp(src, (H, W), tr, Resampling.average, -9999.0)
        sea = warp(WORK / "sea90.tif", (H, W), tr, Resampling.average, 1.0) > 0.5
        nod = dem <= -9000
        dem[nod] = 0
        if a.sigma > 0:
            dem = ndimage.gaussian_filter(dem, a.sigma)
        d = shade(dem, tr, z, EXAG[z])
        d[sea | ndimage.binary_dilation(nod, iterations=3)] = 0   # no cliff shading at the DEM edge
        sh = np.clip((-d - DEAD) / (0.55 - DEAD), 0, 1) ** 0.8 * SHADOW_A   # dead zone keeps plains clear
        li = np.clip(d / 0.25, 0, 1) ** 0.9 * LIGHT_A
        rgba = np.zeros((H, W, 4), np.uint8)
        if a.mode == "shadow":       # one ink colour, alpha = shadow strength (compresses ~3x better)
            rgba[..., :3] = SHADOW_RGB
            rgba[..., 3] = (sh * 255).round().astype(np.uint8)
        else:                        # continuous grey ramp, alpha = |departure from flat|
            g = np.clip(0.5 + d / 0.9, 0, 1)
            for i in range(3):
                rgba[..., i] = (SHADOW_RGB[i] + g * (LIGHT_RGB[i] - SHADOW_RGB[i])).astype(np.uint8)
            rgba[..., 3] = (np.maximum(sh, li) * 255).round().astype(np.uint8)
        n = 0
        for ty in range(H // 256):
            for tx in range(W // 256):
                t = rgba[ty * 256:(ty + 1) * 256, tx * 256:(tx + 1) * 256]
                if t[..., 3].max() < 4:
                    continue
                p = out / str(z) / str(x0 + tx)
                p.mkdir(parents=True, exist_ok=True)
                Image.fromarray(t, "RGBA").save(p / f"{y0 + ty}.png", optimize=False, compress_level=1)
                n += 1
        per[z] = n
        print("z", z, (W, H), n, "tiles", flush=True)
    b = bounds
    meta = dict(format="webp", tile_size=256, zmin=a.zmin, zmax=a.zmax, mode=a.mode, sigma=a.sigma,
                bounds_wgs84=[[b["lat0"], b["lon0"]], [b["lat1"], b["lon1"]]], per_zoom=per)
    (out / "tiles.json").write_text(json.dumps(meta, indent=1))


if __name__ == "__main__":
    main()
