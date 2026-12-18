#!/usr/bin/env python3
"""OCR the Japanese Monograph page TIFFs (user-supplied, branch monographs-raw) with tesseract.

Pipeline (chosen on JM-54 p.020, see docs/design/2026-12-18-jm-ocr.md): 1-bit 300 dpi typescript ->
greyscale, 5x5 median (removes speckle from the carbon/photostat copy), half size with Lanczos
(x-height ~25 px suits tesseract), tesseract --psm 6.
Writes cache/jm_ocr/<vol>/<page>.txt and a small preview PNG cache/jm_png/<vol>/<page>.png (for vision correction).

Usage: python3 sources/ocr_jm.py [VOL ...]   (default: all under cache/jm_tif)
Unpack first: git archive origin/monographs-raw sources/raw/japanese-monographs | tar -x -C cache/jm_tif --strip-components=3
"""
import os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
TIF, OCR, PNG = ROOT / "cache/jm_tif", ROOT / "cache/jm_ocr", ROOT / "cache/jm_png"

def one(tif: Path):
    vol, page = tif.parent.name, tif.stem
    out = OCR / vol / f"{page}.txt"
    if out.exists():
        return 0
    im = Image.open(tif).convert("L").filter(ImageFilter.MedianFilter(5))
    im = im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
    (PNG / vol).mkdir(parents=True, exist_ok=True)
    im.save(PNG / vol / f"{page}.png", optimize=True)
    # One OpenMP thread per tesseract: several multi-threaded tesseracts on a few cores spin for many minutes.
    try:
        txt = subprocess.run(["tesseract", str(PNG / vol / f"{page}.png"), "-", "--psm", "6"],
                             capture_output=True, text=True, timeout=300,
                             env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout
    except subprocess.TimeoutExpired:
        print(f"timeout {vol}/{page}", flush=True)
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(txt)
    return 1

def main():
    vols = sys.argv[1:] or sorted(p.name for p in TIF.iterdir() if p.is_dir())
    tifs = sorted((t for v in vols for t in (TIF / v).glob("*.tif")), key=lambda t: (vols.index(t.parent.name), t.name))
    done = 0
    with ProcessPoolExecutor() as ex:
        for i, n in enumerate(ex.map(one, tifs, chunksize=2), 1):
            done += n
            if i % 25 == 0 or i == len(tifs):
                print(f"{i}/{len(tifs)} pages ({done} new)", flush=True)

if __name__ == "__main__":
    main()
