"""Warp a sheet scan to Web Mercator (EPSG:3857), clipped to the neatline (or the fitted grid extent).

Usage: python map/warp.py map/frames/hind1076_3B.json --out cache/maps/warped/hind1076_3B_3857.tif
         [--res 25] [--datum kertau|none] [--shift E N] [--png map/viewer/hind1076_3B.png --png-scale 3]
         [--compress webp --quality 90] [--meta out.json]
Writes a GeoTIFF (RGBA, deflate) and optionally a downscaled PNG plus a .json with its
WGS84 bounds for Leaflet's imageOverlay.
"""
import argparse, json, os, sys
import numpy as np
from PIL import Image
from pyproj import Transformer
from scipy.ndimage import map_coordinates
import rasterio
from rasterio.transform import from_origin

sys.path.insert(0, os.path.dirname(__file__))
from georef import load

Image.MAX_IMAGE_PIXELS = None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame")
    ap.add_argument("--out", required=True)
    ap.add_argument("--res", type=float, default=25.0)
    ap.add_argument("--datum", default="kertau")
    ap.add_argument("--shift", type=float, nargs=2, default=(0, 0))
    ap.add_argument("--png")
    ap.add_argument("--png-scale", type=int, default=3)
    ap.add_argument("--png-colors", type=int, default=0, help="quantize PNG to N colours (0 = off)")
    ap.add_argument("--compress", default="deflate", help="GeoTIFF compression: deflate | webp (lossy, see --quality)")
    ap.add_argument("--quality", type=int, default=90, help="WebP quality for --compress webp")
    ap.add_argument("--meta", help="also write the bounds/resolution JSON (world file) here")
    a = ap.parse_args()
    sh = load(a.frame, a.datum, tuple(a.shift))
    img = np.asarray(Image.open(sh.f["image"]).convert("RGB"))
    lon, lat = sh.outline_wgs()
    to_m = Transformer.from_crs(4326, 3857, always_xy=True)
    mx, my = to_m.transform(lon, lat)
    x0, x1 = np.floor(mx.min() / a.res) * a.res, np.ceil(mx.max() / a.res) * a.res
    y0, y1 = np.floor(my.min() / a.res) * a.res, np.ceil(my.max() / a.res) * a.res
    nx, ny = int(round((x1 - x0) / a.res)), int(round((y1 - y0) / a.res))
    out = np.zeros((4, ny, nx), np.uint8)
    to_g = Transformer.from_crs(3857, 4326, always_xy=True)
    cols = x0 + (np.arange(nx) + 0.5) * a.res
    for r0 in range(0, ny, 256):
        rows = y1 - (np.arange(r0, min(r0 + 256, ny)) + 0.5) * a.res
        MX, MY = np.meshgrid(cols, rows)
        glon, glat = to_g.transform(MX, MY)
        px, py = sh.wgs_to_px(glon, glat)
        inside = sh.inside(glon, glat)
        for b in range(3):
            out[b, r0:r0 + len(rows)] = np.clip(map_coordinates(img[:, :, b], [py, px], order=1, mode="constant", cval=255), 0, 255)
        out[3, r0:r0 + len(rows)] = inside * 255
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    prof = dict(driver="GTiff", width=nx, height=ny, count=4, dtype="uint8", crs="EPSG:3857",
                transform=from_origin(x0, y1, a.res, a.res), compress=a.compress, tiled=True, photometric="RGB")
    if a.compress == "webp":
        prof.update(webp_level=a.quality)
    with rasterio.open(a.out, "w", **prof) as dst:
        dst.write(out)
    lon0, lat1 = to_g.transform(x0, y1)
    lon1, lat0 = to_g.transform(x1, y0)
    meta = dict(bounds_wgs84=[[lat0, lon0], [lat1, lon1]], bounds_3857=[x0, y0, x1, y1], res=a.res,
                datum=a.datum, shift_m=list(a.shift), size=[nx, ny])
    print(json.dumps(meta))
    if a.meta:
        json.dump(meta, open(a.meta, "w"), indent=1)
    if a.png:
        im = Image.fromarray(np.moveaxis(out, 0, 2), "RGBA")
        im = im.resize((nx // a.png_scale, ny // a.png_scale), Image.LANCZOS)
        if a.png_colors:
            im = im.quantize(a.png_colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
        im.save(a.png, optimize=True)
        json.dump(meta, open(os.path.splitext(a.png)[0] + ".json", "w"), indent=1)
        print(a.png, os.path.getsize(a.png) / 1e6, "MB", im.size, file=sys.stderr)


if __name__ == "__main__":
    main()
