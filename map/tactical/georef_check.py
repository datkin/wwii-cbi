"""Independent check of the Sungkai grid georeference against the printed graticule.

The frame (map/frames/hind1035_3B2_grid.json) is fitted to the 961 intersections of the red-brown
1000-yd Malay grid (map/gridfit.py --mask brown). The neatline corners (101°15'/101°30' E, 3°45'/4°00' N)
and the 5' ticks in the margin are a separate printed element in the same pre-war datum. This script
predicts their pixel positions from the grid model and measures where the thin black lines actually are
(nearest peak of a dark-ink profile within +-40 px), then reports the residuals in metres.
Usage: python3 -I map/tactical/georef_check.py
"""
import json, os, sys
import numpy as np
from pyproj import CRS, Transformer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import gridfit  # noqa: E402
from georef import load  # noqa: E402

FRAME = "map/frames/hind1035_3B2_grid.json"
M_PER_PX = 63360 * 0.0254 / 600  # 1:63,360 at 600 dpi = 2.68 m per pixel


def dark(a):
    a = a.astype(int)
    mx, mn = a.max(-1), a.min(-1)
    return ((mx < 120) & (mx - mn < 25)).astype(float)  # neutral black only: the brown grid is excluded


def peak_near(p, c, w=40):
    lo = max(0, c - w); seg = p[lo:c + w]
    return lo + int(np.argmax(seg)) if seg.max() > 0.3 else None


def main():
    f = np.load("cache/tactical/sungkai/full.npy", mmap_mode="r")
    S = load(FRAME)
    geo = CRS.from_proj4("+proj=longlat +a=6377304.063 +rf=300.8017 +no_defs")
    t = Transformer.from_crs(geo, gridfit.MALAY_GRID, always_xy=True)
    W, E, Sl, N = 101.25, 101.5, 3.75, 4.0
    pts = []
    for lon in (W, E):
        for lat in (Sl, N):
            pts.append(("corner", lon, lat))
    for k in (1, 2):
        pts += [("tick_ew", W, Sl + k / 12), ("tick_ew", E, Sl + k / 12)]
        pts += [("tick_ns", W + k / 12, N), ("tick_ns", W + k / 12, Sl)]
    rows = []
    for kind, lon, lat in pts:
        x, y = t.transform(lon, lat)
        px, py = (float(v) for v in S.wgs_to_px(*gridfit.grid_to_wgs(x / gridfit.YD, y / gridfit.YD)))
        cx, cy = int(round(px)), int(round(py))
        win = dark(np.asarray(f[cy - 60:cy + 60, cx - 60:cx + 60]))
        mx = my = None
        out_x = -1 if lon == W else 1  # margin side
        out_y = -1 if lat == N else 1
        if kind in ("corner", "tick_ns"):  # vertical neatline/tick: column profile
            band = win[60 + out_y * 25 - 15:60 + out_y * 25 + 15] if kind == "tick_ns" else win
            mx = peak_near(band.mean(0), 60)
        if kind in ("corner", "tick_ew"):
            band = win[:, 60 + out_x * 25 - 15:60 + out_x * 25 + 15] if kind == "tick_ew" else win
            my = peak_near(band.mean(1), 60)
        dx = None if mx is None else (cx - 60 + mx) - px
        dy = None if my is None else (cy - 60 + my) - py
        rows.append(dict(kind=kind, lon=round(lon, 5), lat=round(lat, 5), pred_px=[round(px, 1), round(py, 1)],
                         dx_m=None if dx is None else round(dx * M_PER_PX, 1), dy_m=None if dy is None else round(-dy * M_PER_PX, 1)))
    res = [r[k] for r in rows for k in ("dx_m", "dy_m") if r[k] is not None]
    rms = float(np.sqrt(np.mean(np.square(res))))
    for r in rows:
        print(r)
    fr = json.load(open(FRAME))
    print(f"grid fit: {len(fr['gcps'])} GCPs, poly2 rms {fr['gcp_rms_m']} m, max {fr['gcp_max_m']} m")
    print(f"graticule check: {len(res)} measured offsets, rms {rms:.1f} m, max {max(map(abs, res)):.1f} m")
    json.dump(dict(rows=rows, n=len(res), rms_m=round(rms, 1), max_m=round(max(map(abs, res)), 1)),
              open("map/tactical/sungkai/georef_check.json", "w"), indent=1)


if __name__ == "__main__":
    main()
