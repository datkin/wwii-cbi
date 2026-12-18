"""Sheet number -> (W, S, E, N) degrees for the Indian degree-sheet system used on HIND 1076."""
import re


def sheet_bbox(sheet):
    s = sheet.replace(" ", "").upper()
    if s == "3G&K":
        return (102, 1, 103, 3)
    m = re.fullmatch(r"([234])([A-P])", s)
    if not m:
        raise ValueError(sheet)
    blk, let = int(m[1]), "ABCDEFGHIJKLMNOP".index(m[2])
    top, left = {2: (8, 100), 3: (4, 100), 4: (4, 104)}[blk]
    r, c = divmod(let, 4)
    return (left + c, top - r - 1, left + c + 1, top - r)
