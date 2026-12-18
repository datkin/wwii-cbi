"""Pixel <-> WGS84 model for a 1-degree sheet, from a frame JSON written by fitframe.py.

Model: the sheet is drawn on a polyconic projection (printed on the sheet) of the Everest
spheroid; its four neatline corners are whole degrees in the sheet's own geodetic datum.
pixel -> sheet plane: 8-parameter projective (homography) through the 4 corners, which
absorbs scan rotation and differential paper shrinkage.
sheet plane -> sheet lon/lat: inverse polyconic (Everest 1830 Modified, a=6377304.063).
sheet lon/lat -> WGS84: datum = "kertau" (EPSG:4245 -> 4326, ~150-190 m shift) or "none".
Optional frame-JSON keys for other series: "proj" (sheet-plane proj string without the ellipsoid),
"ellps" (ellipsoid proj params), "datum_epsg" (sheet datum, used when datum="kertau"),
"clip_wsen" (keep only this graticule box of the face, in the sheet's own datum).
"""
import json
import numpy as np
from pyproj import CRS, Transformer

EVEREST = "+a=6377304.063 +rf=300.8017"


def homography(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    _, _, vt = np.linalg.svd(np.array(A, float))
    H = vt[-1].reshape(3, 3)
    return H / H[2, 2]


def apply_h(H, x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    w = H[2, 0] * x + H[2, 1] * y + H[2, 2]
    return (H[0, 0] * x + H[0, 1] * y + H[0, 2]) / w, (H[1, 0] * x + H[1, 1] * y + H[1, 2]) / w


class Sheet:
    def __init__(self, frame_json, datum="kertau", shift_m=(0.0, 0.0)):
        f = json.load(open(frame_json)) if isinstance(frame_json, str) else frame_json
        self.f = f
        c = f["corners"]
        lons = [c[k]["lonlat"][0] for k in c]
        lats = [c[k]["lonlat"][1] for k in c]
        self.bbox = (min(lons), min(lats), max(lons), max(lats))
        self.clip = tuple(f["clip_wsen"]) if f.get("clip_wsen") else None  # keep only this part of the face
        lon0 = (min(lons) + max(lons)) / 2
        # sheet plane: polyconic on Everest 1830 Modified (HIND 1076) unless the frame JSON names another
        # projection (e.g. AMS L509: UTM zone 47 on Everest 1830) and its geodetic datum (EPSG code)
        ell = f.get("ellps", EVEREST)
        proj = f.get("proj") or f"+proj=poly +lat_0={min(lats)} +lon_0={lon0}"
        self.poly = CRS.from_proj4(f"{proj} {ell} +units=m +no_defs")
        geo = CRS.from_proj4(f"+proj=longlat {ell} +no_defs")
        self.p2g = Transformer.from_crs(self.poly, geo, always_xy=True)
        self.g2p = Transformer.from_crs(geo, self.poly, always_xy=True)
        if datum == "kertau":  # "kertau" = the sheet's own datum -> WGS84 (EPSG:4245 Kertau 1968 by default)
            self.d2w = Transformer.from_crs(CRS.from_epsg(f.get("datum_epsg", 4245)), CRS.from_epsg(4326), always_xy=True)
        else:
            self.d2w = None
        self.datum = datum
        self.shift_m = shift_m  # extra empirical (east, north) metres added after the datum step
        px = [c[k]["px"] for k in ("NW", "NE", "SW", "SE")]
        pl = [self.g2p.transform(*c[k]["lonlat"]) for k in ("NW", "NE", "SW", "SE")]
        self.H = homography(px, pl)
        self.Hi = np.linalg.inv(self.H)

    def _shift(self, lon, lat, sgn):
        e, n = self.shift_m
        if e == 0 and n == 0:
            return lon, lat
        return (lon + sgn * e / (111320 * np.cos(np.radians(lat))), lat + sgn * n / 110574)

    def px_to_wgs(self, x, y):
        X, Y = apply_h(self.H, x, y)
        lon, lat = self.p2g.transform(X, Y)
        if self.d2w:
            lon, lat = self.d2w.transform(lon, lat)
        return self._shift(np.asarray(lon), np.asarray(lat), 1)

    def outline_wgs(self, n=50):
        if self.clip:
            W, S, E, N = self.clip; t = np.linspace(0, 1, n)
            lon = np.concatenate([W + t * (E - W), np.full(n, E), E - t * (E - W), np.full(n, W)])
            lat = np.concatenate([np.full(n, N), N - t * (N - S), np.full(n, S), S + t * (N - S)])
            if self.d2w:
                lon, lat = self.d2w.transform(lon, lat)
            return self._shift(np.asarray(lon), np.asarray(lat), 1)
        t = np.linspace(0, 1, n); c = self.f["corners"]; xs, ys = [], []
        for p, q in (("NW", "NE"), ("NE", "SE"), ("SE", "SW"), ("SW", "NW")):
            xs.append(c[p]["px"][0] + t * (c[q]["px"][0] - c[p]["px"][0]))
            ys.append(c[p]["px"][1] + t * (c[q]["px"][1] - c[p]["px"][1]))
        return self.px_to_wgs(np.concatenate(xs), np.concatenate(ys))

    def inside(self, lon, lat):
        W, S, E, N = self.clip or self.bbox
        lon, lat = self._shift(np.asarray(lon, float), np.asarray(lat, float), -1)
        if self.d2w:
            lon, lat = self.d2w.transform(lon, lat, direction="INVERSE")
        return (lon >= W) & (lon <= E) & (lat >= S) & (lat <= N)

    def wgs_to_px(self, lon, lat):
        lon, lat = self._shift(np.asarray(lon, float), np.asarray(lat, float), -1)
        if self.d2w:
            lon, lat = self.d2w.transform(lon, lat, direction="INVERSE")
        X, Y = self.g2p.transform(lon, lat)
        return apply_h(self.Hi, X, Y)


class GridSheet:
    """Sheet georeferenced from Malayan-grid intersections (frame JSON from gridfit.py)."""

    def __init__(self, frame_json, datum="kertau", shift_m=(0.0, 0.0)):
        import gridfit
        self.gf = gridfit
        f = json.load(open(frame_json)) if isinstance(frame_json, str) else frame_json
        self.f = f
        G = np.array(f["gcps"])
        A = gridfit.poly_terms(G[:, 0], G[:, 1])
        self.ce, self.cn = np.array(f["coef_E"]), np.array(f["coef_N"])
        B = gridfit.poly_terms(G[:, 2] - 500000, G[:, 3] - 300000)
        self.cx, *_ = np.linalg.lstsq(B, G[:, 0], rcond=None)
        self.cy, *_ = np.linalg.lstsq(B, G[:, 1], rcond=None)
        self.datum = datum

    def outline_wgs(self, n=50):
        (e0, e1), (n0, n1) = self.f["grid_E_range"], self.f["grid_N_range"]
        t = np.linspace(0, 1, n)
        E = np.concatenate([e0 + t * (e1 - e0), np.full(n, e1), e1 - t * (e1 - e0), np.full(n, e0)])
        N = np.concatenate([np.full(n, n1), n1 - t * (n1 - n0), np.full(n, n0), n0 + t * (n1 - n0)])
        return self.gf.grid_to_wgs(E, N)

    def inside(self, lon, lat):
        (e0, e1), (n0, n1) = self.f["grid_E_range"], self.f["grid_N_range"]
        E, N = self.gf.wgs_to_grid(lon, lat)
        return (E >= e0) & (E <= e1) & (N >= n0) & (N <= n1)

    def px_to_wgs(self, x, y):
        A = self.gf.poly_terms(x, y)
        return self.gf.grid_to_wgs(A @ self.ce, A @ self.cn)

    def wgs_to_px(self, lon, lat):
        E, N = self.gf.wgs_to_grid(lon, lat)
        B = self.gf.poly_terms(np.asarray(E) - 500000, np.asarray(N) - 300000)
        return B @ self.cx, B @ self.cy


def load(frame_json, datum="kertau", shift_m=(0.0, 0.0)):
    f = json.load(open(frame_json))
    return (GridSheet if f.get("kind") == "malay_grid_poly2" else Sheet)(f, datum, shift_m)
