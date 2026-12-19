"""Shared helpers for the Sungkai tactical extraction: sheet image access, neatline, pixel -> WGS84, GeoJSON I/O."""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "map"))
from georef import load  # noqa: E402

FRAME = os.path.join(ROOT, "map/frames/hind1035_3B2_grid.json")
CACHE = os.path.join(ROOT, "cache/tactical/sungkai")
OUT = os.path.join(ROOT, "map/tactical/sungkai")
SHEET = "HIND1035-3B2-4ed-1945"
M_PER_PX = 63360 * 0.0254 / 600  # full-res pixel = 2.682 m
# neatline (graticule 101°15'-101°30' E, 3°45'-4°00' N) in full-res px, predicted by the grid model and
# confirmed on the printed neatline to <= 18 px (georef_check.json)
NEAT = np.array([[863.7, 1519.4], [11223.8, 1535.7], [11202.8, 11845.4], [857.1, 11827.4]])

_sheet = None


def sheet():
    global _sheet
    if _sheet is None:
        _sheet = load(FRAME)
    return _sheet


def full():
    return np.load(os.path.join(CACHE, "full.npy"), mmap_mode="r")


def px2ll(xy, scale=1.0):
    """xy: (N,2) array in pixels of an image downsampled by `scale` (full res = 1) -> (N,2) lon/lat."""
    xy = np.asarray(xy, float) * scale
    lon, lat = sheet().px_to_wgs(xy[:, 0], xy[:, 1])
    return np.stack([np.asarray(lon), np.asarray(lat)], -1)


def ll2px(ll):
    ll = np.asarray(ll, float)
    x, y = sheet().wgs_to_px(ll[:, 0], ll[:, 1])
    return np.stack([np.asarray(x), np.asarray(y)], -1)


def neat_mask(shape, scale):
    """Boolean mask of the sheet face for an image at full/scale resolution."""
    import cv2
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [np.round(NEAT / scale).astype(np.int32)], 1)
    return m.astype(bool)


def geom_to_ll(geom, scale):
    """shapely geometry in px (of an image at 1/scale) -> geometry in lon/lat."""
    from shapely.ops import transform

    def tf(x, y, z=None):
        ll = px2ll(np.stack([np.atleast_1d(x), np.atleast_1d(y)], -1), scale)
        return ll[:, 0], ll[:, 1]
    return transform(tf, geom)


def write_fc(path, feats, **meta):
    fc = {"type": "FeatureCollection", "name": os.path.basename(path).split(".")[0], "crs_note": "WGS84 (EPSG:4326)",
          "sheet": SHEET, **meta, "features": feats}
    with open(path, "w") as fh:
        json.dump(fc, fh, separators=(",", ":"))
    return path


def rnd(geom_json, nd=6):
    """Round coordinates of a GeoJSON geometry dict to nd decimals (0.1 m at 6)."""
    def r(c):
        if isinstance(c, (list, tuple)) and c and isinstance(c[0], (int, float)):
            return [round(float(v), nd) for v in c]
        return [r(v) for v in c]
    return {"type": geom_json["type"], "coordinates": r(geom_json["coordinates"])}
