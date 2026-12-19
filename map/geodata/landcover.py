"""ESA WorldCover 2021 (10 m) -> plurality classes on a 1/400 deg (~280 m) grid -> XYZ RGBA tiles. MODERN land cover.

WorldCover classes are folded into a small palette (CLASSES below). Each 30x30 block of 10 m pixels takes the
class with the most pixels. Sea (from the DEM sea mask) and missing data are transparent.

Inputs : cache/geodata/worldcover/ESA_WorldCover_10m_2021_v200_N??E???_Map.tif (fetch.sh)
         cache/geodata/work/sea90.tif (dem.py)
Outputs: cache/geodata/work/landcover_400.tif (uint8 class codes, 0 = none)
         cache/geodata/work/landcover_tiles/{z}/{x}/{y}.png + tiles.json

Usage: .venv-geo/bin/python -I map/geodata/landcover.py [--zmin 6 --zmax 10]
"""
import argparse, json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import rasterio
from rasterio.transform import from_origin
from rasterio.warp import reproject, Resampling
from rasterio.windows import Window
from PIL import Image
from common import CACHE, WORK, MAP_BOUNDS
from hillshade import grid

# code: (label, WorldCover source classes, RGB)
CLASSES = {
    1: ("Tree cover (incl. rubber, oil palm)", [10], (62, 120, 60)),
    2: ("Shrub, grass, bare", [20, 30, 60, 70, 100], (196, 192, 120)),
    3: ("Cropland (incl. padi)", [40], (236, 205, 95)),
    4: ("Built-up", [50], (196, 52, 48)),
    5: ("Herbaceous wetland", [90], (120, 178, 176)),
    6: ("Mangrove", [95], (28, 132, 118)),
    7: ("Inland water", [80], (72, 128, 200)),
}
K = 8
LUT = np.zeros(256, np.uint8)
for c, (_, src, _) in CLASSES.items():
    LUT[src] = c
F = 30                      # 10 m px per output cell (1/12000 deg -> 1/400 deg)
RES = 1 / 400
LON0, LAT1, LON1, LAT0 = 99.0, 9.0, 105.0, 0.0


def aggregate():
    W, H = int(round((LON1 - LON0) / RES)), int(round((LAT1 - LAT0) / RES))
    out = np.zeros((H, W), np.uint8)
    for f in sorted((CACHE / "worldcover").glob("ESA_WorldCover_10m_2021_v200_*_Map.tif")):
        with rasterio.open(f) as src:
            tr = src.transform
            c0 = int(round((tr.c - LON0) / RES)); r0 = int(round((LAT1 - tr.f) / RES))
            nb = src.width // F
            print(f.name, src.width, src.height, "-> cells at", r0, c0, flush=True)
            for br in range(src.height // F):
                if not (0 <= r0 + br < H):
                    continue
                cls = LUT[src.read(1, window=Window(0, br * F, src.width, F))]
                col = np.broadcast_to((np.arange(src.width) // F)[None, :], cls.shape)
                cnt = np.bincount((col * K + cls).ravel(), minlength=nb * K).reshape(nb, K)
                cnt[:, 0] = 0
                best = cnt.argmax(1).astype(np.uint8)
                best[cnt.max(1) == 0] = 0
                lo, hi = max(0, c0), min(W, c0 + nb)
                out[r0 + br, lo:hi] = best[lo - c0:hi - c0]
    tr = from_origin(LON0, LAT1, RES, RES)
    with rasterio.open(WORK / "landcover_400.tif", "w", driver="GTiff", width=W, height=H, count=1, dtype="uint8",
                       crs="EPSG:4326", transform=tr, compress="deflate", nodata=0) as d:
        d.write(out, 1)
    land = out[out > 0]
    print("class shares (land cells):", {CLASSES[c][0]: round(float((land == c).mean()) * 100, 1) for c in CLASSES})


def tiles(zmin, zmax):
    pal = np.zeros((K, 4), np.uint8)
    for c, (_, _, rgb) in CLASSES.items():
        pal[c] = (*rgb, 255)
    out = WORK / "landcover_tiles"
    per = {}
    for z in range(zmin, zmax + 1):
        x0, y0, W, H, tr = grid(z)
        cls = np.zeros((H, W), np.uint8)
        with rasterio.open(WORK / "landcover_400.tif") as src:
            reproject(rasterio.band(src, 1), cls, dst_transform=tr, dst_crs="EPSG:3857", dst_nodata=0,
                      resampling=Resampling.mode if z <= 8 else Resampling.nearest)
        sea = np.zeros((H, W), np.float32)
        with rasterio.open(WORK / "sea90.tif") as src:
            reproject(rasterio.band(src, 1), sea, dst_transform=tr, dst_crs="EPSG:3857", dst_nodata=1,
                      resampling=Resampling.average)
        cls[sea > 0.5] = 0
        rgba = pal[cls]
        n = 0
        for ty in range(H // 256):
            for tx in range(W // 256):
                t = rgba[ty * 256:(ty + 1) * 256, tx * 256:(tx + 1) * 256]
                if t[..., 3].max() == 0:
                    continue
                p = out / str(z) / str(x0 + tx)
                p.mkdir(parents=True, exist_ok=True)
                Image.fromarray(t, "RGBA").save(p / f"{y0 + ty}.png", compress_level=1)
                n += 1
        per[z] = n
        print("z", z, n, "tiles", flush=True)
    b = MAP_BOUNDS
    meta = dict(format="webp", tile_size=256, zmin=zmin, zmax=zmax,
                bounds_wgs84=[[b["lat0"], b["lon0"]], [b["lat1"], b["lon1"]]], per_zoom=per)
    (out / "tiles.json").write_text(json.dumps(meta, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zmin", type=int, default=6)
    ap.add_argument("--zmax", type=int, default=10)
    ap.add_argument("--skip-aggregate", action="store_true")
    a = ap.parse_args()
    if not a.skip_aggregate:
        aggregate()
    tiles(a.zmin, a.zmax)


if __name__ == "__main__":
    main()
