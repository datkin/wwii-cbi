"""Shared paths, extents and tile helpers for the map/geodata build scripts."""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
CACHE = ROOT / "cache/geodata"
WORK = CACHE / "work"
OUT = ROOT / "map/geodata"

# Campaign map bounds (map/campaign/index.html) and the slightly larger processing extent.
MAP_BOUNDS = dict(lat0=1.15, lat1=8.0, lon0=99.9, lon1=105.0)
PROC = dict(lat0=1.0, lat1=8.0, lon0=99.8, lon1=105.0)

R = 20037508.342789244


def lonlat_to_merc(lon, lat):
    x = lon * R / 180.0
    y = math.log(math.tan((90 + lat) * math.pi / 360.0)) * R / math.pi
    return x, y


def tile_range(z, b=MAP_BOUNDS):
    """XYZ tile index range (inclusive) covering bounds b at zoom z."""
    n = 2 ** z

    def tx(lon):
        return int((lon + 180) / 360 * n)

    def ty(lat):
        la = math.radians(lat)
        return int((1 - math.log(math.tan(la) + 1 / math.cos(la)) / math.pi) / 2 * n)
    return tx(b["lon0"]), tx(b["lon1"] - 1e-9), ty(b["lat1"]), ty(b["lat0"])


def tile_bounds_merc(z, x, y):
    s = 2 * R / 2 ** z
    return -R + x * s, R - (y + 1) * s, -R + (x + 1) * s, R - y * s   # left, bottom, right, top
