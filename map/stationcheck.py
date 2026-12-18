"""Absolute accuracy check of the warped mosaic against railway stations with known WGS84 positions.

The raw scans are deleted after warping, so the check works on the warped 25 m mosaic:
  crops   writes contact sheets (to --outdir, outside the repo) with a 3 km crop around each station's
          modern position (crosshair), magnified x3, for picking the station symbol by eye;
  report  reads the picks in map/mosaic/stationcheck.csv and prints residuals in ground metres. A pick
          (dx, dy, warped 25 m pixels, east and south positive) is the vector from the crosshair to the
          nearest point of the railway's centreline, i.e. the CROSS-TRACK residual: as in the pilot, the
          station's position along the track is ambiguous at 1:253,440 (the "RS" box sits beside the
          line), and several modern stations were rebuilt when the line was double-tracked.
Picks were read by eye from the x3 crops (about +/-1 px = +/-25 m reading error).

Usage: .venv-map/bin/python map/stationcheck.py crops --outdir /tmp/scratch
       .venv-map/bin/python map/stationcheck.py report
"""
import argparse, csv, math, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from pyproj import Transformer

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tiles import sheets, read_global, RES

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSV = ROOT / "map/mosaic/stationcheck.csv"
T = Transformer.from_crs(4326, 3857, always_xy=True)


def crops(outdir, half=60, mag=3, per=6):
    sh = sheets()
    rows = list(csv.DictReader(open(CSV)))
    out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    tiles = []
    for r in rows:
        X, Y = T.transform(float(r["lon"]), float(r["lat"]))
        c, rr = X / RES, -Y / RES
        c0, r0 = int(math.floor(c)) - half, int(math.floor(rr)) - half
        arr = read_global(sh, c0, r0, 2 * half, 2 * half)
        im = Image.fromarray(arr, "RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
        im = bg.convert("RGB").resize((2 * half * mag, 2 * half * mag), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        cx, cy = (c - c0) * mag, (rr - r0) * mag
        for k in range(-5, 6):  # 5-px tick scale every 125 m
            d.line([(cx + k * 5 * mag, cy - 3), (cx + k * 5 * mag, cy + 3)], fill=(0, 160, 0))
            d.line([(cx - 3, cy + k * 5 * mag), (cx + 3, cy + k * 5 * mag)], fill=(0, 160, 0))
        d.line([(cx - 25 * mag, cy), (cx + 25 * mag, cy)], fill=(0, 160, 0))
        d.line([(cx, cy - 25 * mag), (cx, cy + 25 * mag)], fill=(0, 160, 0))
        d.text((4, 4), r["name"], fill=(0, 0, 0))
        tiles.append(im)
    for i in range(0, len(tiles), per):
        grp = tiles[i:i + per]
        w = grp[0].width
        sheet = Image.new("RGB", (w * 3, w * ((len(grp) + 2) // 3)), "white")
        for j, t in enumerate(grp):
            sheet.paste(t, ((j % 3) * w, (j // 3) * w))
        p = out / f"stations_{i // per + 1}.jpg"
        sheet.save(p, quality=88)
        print(p, [r["name"] for r in rows[i:i + per]])


def report():
    rows = list(csv.DictReader(open(CSV)))
    res = []
    for r in rows:
        if r["dx_px"] == "":
            continue
        k = RES * math.cos(math.radians(float(r["lat"])))  # ground metres per 3857 pixel
        de, dn = float(r["dx_px"]) * k, -float(r["dy_px"]) * k
        res.append((r["name"], r["sheet"], de, dn, math.hypot(de, dn), r.get("note", "")))
        print(f"  {r['name'][:32]:32s} {r['sheet']:8s} dE {de:6.0f} m  dN {dn:6.0f} m  |d| {math.hypot(de, dn):5.0f} m  {r.get('note', '')}")
    d = np.array([x[4] for x in res]); de = np.array([x[2] for x in res]); dn = np.array([x[3] for x in res])
    print(f"n={len(d)}  median {np.median(d):.0f} m  RMS {np.sqrt((d ** 2).mean()):.0f} m  max {d.max():.0f} m  "
          f"mean shift E {de.mean():.0f} N {dn.mean():.0f} m")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["crops", "report"])
    ap.add_argument("--outdir", default="/tmp/stationcheck")
    a = ap.parse_args()
    crops(a.outdir) if a.cmd == "crops" else report()


if __name__ == "__main__":
    main()
