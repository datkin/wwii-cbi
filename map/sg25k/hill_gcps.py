"""Candidate ground control points on Singapore island from the Copernicus GLO-30 DEM: hill summits.

Hill tops do not move with the coast (Singapore's shoreline has been pushed out by landfill since 1942), so
they are the safest control points for the 1:25,000 sheets, together with inland road junctions.
Summits = local maxima in a 600 m window, height >= --min-h m, prominence over the 2 km window minimum
>= --min-prom m. Names are attached when a summit lies within 700 m of a named hill in NAMED (approximate
positions, used only to label; the coordinates written are the DEM's). The DEM is a surface model (trees,
buildings) at 30 m: summit positions are good to about 30-60 m, heights are modern and include canopy.
usage: python3 -I map/sg25k/hill_gcps.py cache/geodata/dem30/Copernicus_DSM_COG_10_N01_00_E103_00_DEM.tif 40 35 | head -26 > map/sg25k/gcp_hills.csv  (the 25 highest)
"""
import math, sys

import numpy as np
import tifffile
from scipy import ndimage

NAMED = {  # name: (lat, lon) approximate, for labelling only
    "Bukit Timah": (1.3546, 103.7764), "Bukit Gombak": (1.3602, 103.7537), "Bukit Panjang": (1.3790, 103.7710),
    "Bukit Batok": (1.3492, 103.7616), "Bukit Mandai": (1.4040, 103.7840), "Mount Faber": (1.2716, 103.8193),
    "Bukit Brown": (1.3330, 103.8270), "Fort Canning": (1.2948, 103.8460), "Pearl's Hill": (1.2830, 103.8390),
    "Mount Echo (Bukit Merah)": (1.2840, 103.8170), "Kent Ridge (Pasir Panjang ridge)": (1.2900, 103.7880),
    "Bukit Chandu (Opium Hill)": (1.2840, 103.7900), "Bukit Kalang": (1.3600, 103.8110),
    "Hill 95 / Bukit Panjang north": (1.3950, 103.7750), "Bukit Timah Hill east spur": (1.3500, 103.7850),
}


def main():
    f = sys.argv[1]
    min_h = float(sys.argv[2]) if len(sys.argv) > 2 else 40
    min_p = float(sys.argv[3]) if len(sys.argv) > 3 else 20
    with tifffile.TiffFile(f) as t:
        z = t.pages[0].asarray().astype(np.float32)
        tags = t.pages[0].tags
        sx, sy, _ = tags["ModelPixelScaleTag"].value
        tp = tags["ModelTiepointTag"].value
        lon0, lat0 = tp[3], tp[4]
    lat = lambda r: lat0 - (r + .5) * sy
    lon = lambda c: lon0 + (c + .5) * sx
    r0, r1 = int((lat0 - 1.48) / sy), int((lat0 - 1.22) / sy)
    c0, c1 = int((103.60 - lon0) / sx), int((104.05 - lon0) / sx)
    s = z[r0:r1, c0:c1]
    mx = ndimage.maximum_filter(s, size=21); mn = ndimage.minimum_filter(s, size=67)
    peaks = [p for p in np.argwhere((s == mx) & (s >= min_h) & (s - mn >= min_p)) if lat(p[0] + r0) < 1.455]  # island only (south of the Strait)
    print("name,kind,px,py,lat,lon,acc_m,use,ref")
    out = []
    for r, c in peaks:
        la, lo = lat(r + r0), lon(c + c0)
        name, dbest = "", 0.7
        for n, (a, b) in NAMED.items():
            d = math.hypot((a - la) * 110.6, (b - lo) * 111.3)
            if d < dbest:
                name, dbest = n, d
        out.append((float(s[r, c]), name or f"summit {s[r, c]:.0f} m", la, lo))
    for h, n, la, lo in sorted(out, reverse=True):
        print(f'"{n}",hill,,,{la:.5f},{lo:.5f},60,1,"Copernicus GLO-30 summit, {h:.0f} m (surface model)"')


if __name__ == "__main__":
    main()
