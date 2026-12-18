"""Seam check: offset of linear features (roads, railways, rivers) where they cross a join between two sheets.

Each warped sheet is clipped to its own neatline, so neighbours abut on the global 25 m grid without
overlap; any misfit shows as a kink where a feature crosses the join. The offsets are read by eye from
magnified crops (an automatic matcher of colour-masked line crossings was tried and was too noisy: the
features are sparse at a seam, contours are ambiguous, and the black 10,000-yd grid is printed
independently on each sheet and does not join).

  crops    contact sheets (to --outdir, outside the repo) for the points in map/mosaic/seam_picks.csv:
           6 x 4 km at the seam, x3, magenta ticks where the join meets the crop border
  report   per-point and summary statistics of the picked offsets (offset_m: displacement of the feature
           on the second-named (S or E) sheet relative to the first, measured ALONG the seam; positive
           = east for N-S neighbours, south for E-W neighbours)
  samples  writes the committed sample crops to map/mosaic/samples/ (each < 500 kB)

Usage: .venv-map/bin/python map/seams.py crops --outdir /tmp/scratch/seams
       .venv-map/bin/python map/seams.py report
       .venv-map/bin/python map/seams.py samples
"""
import argparse, csv, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from pyproj import Transformer

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tiles import sheets, read_global, RES

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "map/mosaic"
PICKS = OUT / "seam_picks.csv"
T = Transformer.from_crs(4326, 3857, always_xy=True)
SAMPLES = [  # (lon, lat, file, w, h) at native 25 m/px, magnified x2
    (101.31, 4.0, "seam_2N-3B_sungkai.jpg", 360, 240),
    (101.79, 3.0, "seam_3B-3F_kajang.jpg", 360, 240),
    (100.465, 7.0, "seam_2A-2E_hatyai_standin.jpg", 360, 240),
]


def crop(sh, lon, lat, w, h, mag):
    X, Y = T.transform(lon, lat)
    c, r = int(X / RES) - w // 2, int(-Y / RES) - h // 2
    arr = read_global(sh, c, r, w, h)
    own = np.zeros((h, w), int)
    for i, m in enumerate(sh):
        own[read_global([m], c, r, w, h)[:, :, 3] > 0] = i + 1
    im = Image.fromarray(arr, "RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    im = bg.convert("RGB").resize((w * mag, h * mag), Image.LANCZOS)
    d = ImageDraw.Draw(im); s = mag
    for j in range(1, w):  # ticks where the sheet owner changes along the crop border
        if own[0, j] != own[0, j - 1]:
            d.polygon([(j * s, 0), (j * s - 6, 12), (j * s + 6, 12)], fill=(255, 0, 255))
        if own[-1, j] != own[-1, j - 1]:
            d.polygon([(j * s, h * s - 1), (j * s - 6, h * s - 13), (j * s + 6, h * s - 13)], fill=(255, 0, 255))
    for i in range(1, h):
        if own[i, 0] != own[i - 1, 0]:
            d.polygon([(0, i * s), (12, i * s - 6), (12, i * s + 6)], fill=(255, 0, 255))
        if own[i, -1] != own[i - 1, -1]:
            d.polygon([(w * s - 1, i * s), (w * s - 13, i * s - 6), (w * s - 13, i * s + 6)], fill=(255, 0, 255))
    L = 500 / RES * s  # scale bar: 500 m
    d.rectangle([10, h * s - 30, 10 + L, h * s - 24], fill=(0, 0, 0)); d.text((14 + L, h * s - 36), "500 m", fill=(0, 0, 0))
    return im


def crops(outdir):
    sh = sheets()
    out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    for r in csv.DictReader(open(PICKS)):
        im = crop(sh, float(r["lon"]), float(r["lat"]), 240, 160, 3)
        ImageDraw.Draw(im).text((16, 16), f"{r['seam']}: {r['feature']}", fill=(0, 0, 160))
        p = out / f"seam_{r['seam'].replace('/', '-').replace('*', '')}.jpg"
        im.save(p, quality=88)
        print(p)


def report():
    rows = [r for r in csv.DictReader(open(PICKS)) if r["offset_m"] != ""]
    for r in rows:
        print(f"  {r['seam']:9s} {r['feature'][:52]:52s} {float(r['offset_m']):6.0f} m  {r['note']}")
    o = np.abs([float(r["offset_m"]) for r in rows])
    print(f"n={len(o)}  median |offset| {np.median(o):.0f} m  mean {o.mean():.0f} m  max {o.max():.0f} m")


def samples():
    sh = sheets()
    (OUT / "samples").mkdir(parents=True, exist_ok=True)
    for lon, lat, name, w, h in SAMPLES:
        p = OUT / "samples" / name
        crop(sh, lon, lat, w, h, 2).save(p, quality=82)
        print(p, p.stat().st_size // 1000, "kB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["crops", "report", "samples"])
    ap.add_argument("--outdir", default="/tmp/seams")
    a = ap.parse_args()
    {"crops": lambda: crops(a.outdir), "report": report, "samples": samples}[a.cmd]()


if __name__ == "__main__":
    main()
