"""Extract the page images of the JACAR 1:25,000 Singapore map (C14110770300, 28 images) to cache/sg25k/pages/.

The PDFs are downloaded data: run with python3 -I. Each sub-item PDF holds one or more page images (JACAR
scans are 1-bit JBIG2 or 8-bit JPEG at 400 ppi). poppler's pdfimages writes them losslessly; each image is then
converted to an 8-bit greyscale or RGB PNG p-NNN.png in reading order (file name, then page).
Writes cache/sg25k/pages.csv (page, file, w, h, mode, kind); kind is a guess: 'target' for JACAR's
split-photography card (small or near-blank), 'cover' for a folder cover, else 'tile'. Edit the kind column by
hand if a guess is wrong; stitch.py uses only rows with kind == tile.

usage: python3 -I map/sg25k/pages.py cache/uploads/jacar/<dir with the C14110770xxx PDFs> [--out cache/sg25k]
"""
import argparse, csv, glob, os, shutil, subprocess, tempfile

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdfdir")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "cache/sg25k"))
    a = ap.parse_args()
    pdfs = sorted(glob.glob(os.path.join(a.pdfdir, "*.pdf")))
    if not pdfs:
        raise SystemExit("no PDFs in " + a.pdfdir)
    pg = os.path.join(a.out, "pages"); os.makedirs(pg, exist_ok=True)
    rows, n = [], 0
    for f in pdfs:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["pdfimages", "-all", f, os.path.join(td, "i")], check=True)
            for g in sorted(os.listdir(td)):
                im = Image.open(os.path.join(td, g))
                if im.mode in ("1", "L", "P", "LA"):
                    im = im.convert("L")
                elif im.mode != "RGB":
                    im = im.convert("RGB")
                n += 1
                dst = os.path.join(pg, f"p-{n:03d}.png")
                im.save(dst)
                arr = np.asarray(im.convert("L").resize((max(1, im.width // 16), max(1, im.height // 16))))
                ink = float((arr < 128).mean())
                kind = "target" if (im.width < 2000 or ink < 0.004) else "tile"
                if n == 1 and "cover" in os.path.basename(f).lower():
                    kind = "cover"
                rows.append({"page": n, "file": os.path.basename(f), "w": im.width, "h": im.height, "mode": im.mode, "ink": round(ink, 4), "kind": kind})
                print(n, os.path.basename(f), im.size, im.mode, kind)
    with open(os.path.join(a.out, "pages.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(len(rows), "pages ->", pg)


if __name__ == "__main__":
    main()
