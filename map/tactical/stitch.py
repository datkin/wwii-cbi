"""Stitch the Sungkai full-resolution halves into one sheet array (cache/, not in git).

N covers y 0..8064, S covers y 7664..15728 (400 px overlap, identical pixels; measured: the sheet README's "7464" is a slip).
Writes cache/tactical/sungkai/full.npy (uint8 HxWx3, ~575 MB), half.png (50%) and quarter.png (25%).
Usage: python3 -I map/tactical/stitch.py   (run from the repo root)
"""
import os
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
SRC = "map/hind1035/sungkai_3B2"
OUT = "cache/tactical/sungkai"


def main():
    os.makedirs(OUT, exist_ok=True)
    n = np.asarray(Image.open(f"{SRC}/sungkai_full_N.jpg").convert("RGB"))
    s = np.asarray(Image.open(f"{SRC}/sungkai_full_S.jpg").convert("RGB"))
    s0, cut = 7664, 7864
    H = s0 + s.shape[0]
    full = np.empty((H, n.shape[1], 3), np.uint8)
    full[:cut] = n[:cut]
    full[cut:] = s[cut - s0:]
    # overlap check: mean abs difference in the shared band
    d = np.abs(n[s0:8064].astype(int) - s[:8064 - s0].astype(int)).mean()
    print("full", full.shape, "overlap mean |N-S|", round(float(d), 2))
    np.save(f"{OUT}/full.npy", full)
    im = Image.fromarray(full)
    im.resize((full.shape[1] // 2, H // 2), Image.LANCZOS).save(f"{OUT}/half.png")
    im.resize((full.shape[1] // 4, H // 4), Image.LANCZOS).save(f"{OUT}/quarter.png")


if __name__ == "__main__":
    main()
