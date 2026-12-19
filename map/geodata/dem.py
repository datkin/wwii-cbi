"""Mosaic Copernicus DEM GLO-30 tiles into one EPSG:4326 raster, derive a ~90 m version and a sea mask.

Inputs : cache/geodata/dem30/Copernicus_DSM_COG_10_N??_00_E???_00_DEM.tif (fetch.sh)
Outputs: cache/geodata/work/dem30.tif   1 arcsec float32 (nodata -9999), extent common.PROC
         cache/geodata/work/dem90.tif   3 arcsec (3x3 mean of dem30)
         cache/geodata/work/sea90.tif   uint8 1 = sea (see write_sea)

Usage: .venv-geo/bin/python -I map/geodata/dem.py [--sea-only]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import rasterio
from rasterio.merge import merge
from rasterio.transform import from_origin
from scipy import ndimage
from common import CACHE, WORK, PROC

ND = -9999.0


def write(path, arr, tr, nodata=None, dtype=None):
    prof = dict(driver="GTiff", height=arr.shape[0], width=arr.shape[1], count=1, dtype=dtype or arr.dtype,
                crs="EPSG:4326", transform=tr, tiled=True, blockxsize=512, blockysize=512, compress="deflate",
                nodata=nodata, BIGTIFF="IF_SAFER")
    with rasterio.open(path, "w", **prof) as d:
        d.write(arr, 1)


def main():
    if "--sea-only" in sys.argv:
        with rasterio.open(WORK / "dem90.tif") as s:
            return write_sea(s.read(1), s.transform)
    WORK.mkdir(parents=True, exist_ok=True)
    files = sorted((CACHE / "dem30").glob("Copernicus_DSM_COG_10_*_DEM.tif"))
    print(len(files), "tiles")
    srcs = [rasterio.open(f) for f in files]
    res = 1 / 3600
    b = (PROC["lon0"], PROC["lat0"], PROC["lon1"], PROC["lat1"])
    arr, tr = merge(srcs, bounds=b, res=res, nodata=ND, dtype="float32")
    dem = arr[0]
    print("dem30", dem.shape, tr)
    write(WORK / "dem30.tif", dem, tr, ND)
    # 90 m: 3x3 block mean, ignoring nodata
    H, W = (dem.shape[0] // 3) * 3, (dem.shape[1] // 3) * 3
    d = dem[:H, :W]
    v = d != ND
    s = np.where(v, d, 0).reshape(H // 3, 3, W // 3, 3).sum((1, 3))
    c = v.reshape(H // 3, 3, W // 3, 3).sum((1, 3))
    d90 = np.where(c > 0, s / np.maximum(c, 1), ND).astype("float32")
    tr90 = from_origin(tr.c, tr.f, res * 3, res * 3)
    write(WORK / "dem90.tif", d90, tr90, ND)
    write_sea(d90, tr90)


def write_sea(d90, tr90, open_px=5):
    """Sea = nodata (missing ocean tiles) plus <= 0.5 m ground connected to it or to the array edge.
    The DEM flattens wide rivers to ~0 m, so that alone runs the 'sea' tens of km up the Perak, Pahang and
    Muar; an opening with a disk of radius open_px (~460 m) cuts channels narrower than ~0.9 km first."""
    low = (d90 <= 0.5) | (d90 == ND)
    yy, xx = np.mgrid[-open_px:open_px + 1, -open_px:open_px + 1]
    low = ndimage.binary_opening(low, structure=(yy ** 2 + xx ** 2) <= open_px ** 2) | (d90 == ND)
    lab, n = ndimage.label(low)
    edge = set(np.unique(lab[d90 == ND])) | set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    edge.discard(0)
    sea = np.isin(lab, list(edge))
    write(WORK / "sea90.tif", sea.astype("uint8"), tr90, None, "uint8")
    print("dem90", d90.shape, "sea share", round(float(sea.mean()), 3),
          "land elev p50/p99/max", np.percentile(d90[~sea], [50, 99]).round(1), float(d90[~sea].max()))


if __name__ == "__main__":
    main()
