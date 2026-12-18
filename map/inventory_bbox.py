"""Sheet number -> (W, S, E, N) degrees for the Indian degree-sheet system used on HIND 1076."""
import re


# Sheets whose printed face is not the full degree square (read off the corner values on the scans):
# 3F stops at 2 deg 15' N, the combined 3 G & K at 1 deg 45' N, and 3L and 4I at 1 deg 10' N.
FACE = {"3F": (101, 2.25, 102, 3), "3G&K": (102, 1.75, 103, 3),
        "3L": (103, 1 + 1 / 6, 104, 2), "4I": (104, 1 + 1 / 6, 105, 2)}


def sheet_bbox(sheet):
    s = sheet.replace(" ", "").upper()
    if s in FACE:
        return FACE[s]
    m = re.fullmatch(r"([234])([A-P])", s)
    if not m:
        raise ValueError(sheet)
    blk, let = int(m[1]), "ABCDEFGHIJKLMNOP".index(m[2])
    top, left = {2: (8, 100), 3: (4, 100), 4: (4, 104)}[blk]
    r, c = divmod(let, 4)
    return (left + c, top - r - 1, left + c + 1, top - r)
