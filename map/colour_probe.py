"""Probe how well the HIND 1076 print colours separate, per pixel and per ~1 km cell.

Classes (simple RGB rules tuned on sheet 3B): paper, black (rail, buildings, text, boundaries),
red (roads, road numbers), brown (contours, form-lines), blue (water, swamp ornament, sea tint),
purple (Malay grid overprint). Writes a class-coloured preview of a window and per-1 km cell
fractions (npz) for the whole warped sheet.

Usage: python map/colour_probe.py cache/maps/warped/hind1076_3B_3857.tif --cell 1000 \
         --npz cache/maps/warped/hind1076_3B_cells.npz --preview map/samples/3B_colour_classes.png
"""
import argparse
import numpy as np
import rasterio
from PIL import Image

NAMES = ["paper", "black", "red", "brown", "blue", "purple"]
SHOW = np.array([[235, 225, 195], [20, 20, 20], [220, 30, 30], [150, 90, 40], [40, 110, 220], [170, 60, 170]], np.uint8)


def classify(rgb):
    r, g, b = [rgb[..., i].astype(int) for i in range(3)]
    mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
    cls = np.zeros(r.shape, np.uint8)
    cls[(b > r + 3) & (g >= r - 5)] = 4                               # blue (incl. blue-grey stipple)
    cls[(r - g > 22) & (g - b > 12) & (r < 215) & (r - g < 75)] = 3   # brown
    cls[(r - g > 70) & (r - b > 60)] = 2                              # red
    cls[(r - g > 40) & (b - g > 20)] = 5                              # purple
    cls[(mx < 125) & (mx - mn < 40)] = 1                              # black
    return cls


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tif"); ap.add_argument("--cell", type=float, default=1000)
    ap.add_argument("--npz"); ap.add_argument("--preview")
    ap.add_argument("--window", type=int, nargs=4, default=(1250, 650, 2050, 1250), help="x0 y0 x1 y1 (25 m px)")
    a = ap.parse_args()
    with rasterio.open(a.tif) as src:
        arr = src.read(); res = src.res[0]; tr = src.transform
    rgb = np.moveaxis(arr[:3], 0, 2); alpha = arr[3] > 0
    cls = classify(rgb)
    k = int(round(a.cell / res)); H, W = cls.shape; h, w = H // k, W // k
    frac = np.zeros((len(NAMES), h, w), np.float32)
    al = alpha[:h * k, :w * k].reshape(h, k, w, k).mean((1, 3))
    for i in range(len(NAMES)):
        m = (cls[:h * k, :w * k] == i) & alpha[:h * k, :w * k]
        frac[i] = m.reshape(h, k, w, k).mean((1, 3)) / np.maximum(al, 1e-6)
    tot = [(cls[alpha] == i).mean() for i in range(len(NAMES))]
    print("whole-sheet pixel shares:", {n: round(float(t) * 100, 1) for n, t in zip(NAMES, tot)})
    for i, n in enumerate(NAMES):
        v = frac[i][al > 0.99]
        print(f"  {n:6s} per-cell share: p10 {np.percentile(v,10)*100:5.1f}%  p50 {np.percentile(v,50)*100:5.1f}%  p90 {np.percentile(v,90)*100:5.1f}%")
    if a.npz:
        np.savez_compressed(a.npz, frac=frac, names=NAMES, cell_m=a.cell, transform=np.array(tr)[:6], coverage=al)
    if a.preview:
        x0, y0, x1, y1 = a.window
        left = Image.fromarray(rgb[y0:y1, x0:x1])
        right = Image.fromarray(SHOW[cls[y0:y1, x0:x1]])
        o = Image.new("RGB", (2 * (x1 - x0) + 10, y1 - y0), "white")
        o.paste(left, (0, 0)); o.paste(right, (x1 - x0 + 10, 0)); o.save(a.preview, optimize=True)


if __name__ == "__main__":
    main()
