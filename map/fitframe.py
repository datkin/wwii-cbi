"""Find the map-face neatline of a 1-degree HIND 1076 / GSGS 4218 sheet scan.

The sheets have a thick decorative border and, ~12 mm inside it, a thin line that is the
graticule neatline (corner values like 101 deg E / 4 deg N are printed in the box between them).
For each edge we sample the thin line every ~150 px, fit a straight line robustly, and
intersect adjacent edges to get the four corner pixels (sub-pixel).

Usage:  python map/fitframe.py cache/maps/anu/hind1076_3B.tif --sheet "3 B" > map/frames/hind1076_3B.json
"""
import argparse, json, sys
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None


def dark(g, thr):
    return (g < thr).astype(np.float32)


def black(rgb, thr):
    """Black-ink mask: all three channels dark (excludes purple grid figures, red, blue, brown)."""
    return (rgb.max(axis=2) < thr).astype(np.float32)


def thick_border(d, axis, frac=0.5, nseg=8):
    """Return (first, last) index ranges of the outer thick border along an axis.
    d: dark mask. axis=0 -> rows (horizontal lines), axis=1 -> cols.
    The profile is taken in nseg short segments (so a slightly rotated scan does not smear the
    border below `frac`), and the median of the per-segment runs is returned."""
    n = d.shape[1 - axis]
    firsts, lasts = [], []
    for k in range(1, nseg - 1):
        a, b = k * n // nseg, (k + 1) * n // nseg
        core = d[:, a:b] if axis == 0 else d[a:b, :]
        prof = core.mean(axis=1 if axis == 0 else 0)
        strong = np.where(prof > frac)[0]
        if len(strong) == 0:
            continue
        # group consecutive runs; keep runs >= 6 px (thick border is ~10 px)
        runs, start = [], strong[0]
        for p, q in zip(strong[:-1], strong[1:]):
            if q != p + 1:
                runs.append((start, p)); start = q
        runs.append((start, strong[-1]))
        L = len(prof)
        runs = [r for r in runs if r[1] - r[0] >= 6]
        lo = [r for r in runs if r[1] < 0.25 * L]; hi = [r for r in runs if r[0] > 0.75 * L]
        if lo:
            firsts.append(lo[0])
        if hi:
            lasts.append(hi[-1])
    med = lambda rs: tuple(int(np.median([r[i] for r in rs])) for i in (0, 1))
    return med(firsts), med(lasts)


def edge_samples(d, side, inner, band=(40, 320), step=150, width=40, lo=0.1, hi=0.9):
    """Sample thin-line positions along one edge. side in top/bottom/left/right.
    inner: pixel index of the thick border's inner face."""
    H, W = d.shape
    pts = []
    along = range(int((lo if side in "topbottom" else lo) * (W if side in ("top", "bottom") else H)),
                  int(hi * (W if side in ("top", "bottom") else H)), step)
    for t in along:
        if side in ("top", "bottom"):
            sgn = 1 if side == "top" else -1
            idx = [inner + sgn * k for k in range(band[0], band[1])]
            prof = d[idx, t - width // 2: t + width // 2].mean(1)
        else:
            sgn = 1 if side == "left" else -1
            idx = [inner + sgn * k for k in range(band[0], band[1])]
            prof = d[t - width // 2: t + width // 2, idx].mean(0)
        k = np.where(prof > 0.6)[0]
        if len(k) == 0:
            continue
        k0 = k[0]
        win = slice(max(k0 - 3, 0), k0 + 4)
        wts = prof[win]
        c = (np.arange(len(prof))[win] * wts).sum() / wts.sum()
        pos = idx[0] + sgn * c
        pts.append((t, pos))
    return np.array(pts)


def robust_line(pts, tol=2.0):
    """Fit pos = a + b*t with iterative outlier rejection; return a, b, rms, n_used."""
    keep = np.ones(len(pts), bool)
    for _ in range(5):
        b, a = np.polyfit(pts[keep, 0], pts[keep, 1], 1)
        r = pts[:, 1] - (a + b * pts[:, 0])
        med = np.median(np.abs(r[keep])) + 0.3
        new = np.abs(r) < max(tol, 3 * med)
        if (new == keep).all():
            break
        keep = new
    return a, b, float(np.sqrt((r[keep] ** 2).mean())), int(keep.sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--sheet", required=True, help='e.g. "3 B"')
    ap.add_argument("--thr", type=int, default=140)
    ap.add_argument("--bbox", type=float, nargs=4, metavar=("W", "S", "E", "N"),
                    help="graticule values of the neatline corners (default: from the HIND sheet number)")
    ap.add_argument("--gray", action="store_true", help="use grey level < thr (pilot behaviour) instead of black ink")
    a = ap.parse_args()
    rgb = np.asarray(Image.open(a.image).convert("RGB"))
    g = rgb[:, :, 1]
    d = dark(rgb.mean(2), a.thr) if a.gray else black(rgb, a.thr)
    del rgb
    (t0, t1), (b0, b1) = thick_border(d, 0)
    (l0, l1), (r0, r1) = thick_border(d, 1)
    edges = {}
    for side, inner in (("top", t1), ("bottom", b0), ("left", l1), ("right", r0)):
        pts = edge_samples(d, side, inner)
        ia, ib, rms, n = robust_line(pts)
        edges[side] = dict(a=ia, b=ib, rms_px=round(rms, 2), n=n, of=len(pts))
    # corners: horizontal edges y = a + b x ; vertical edges x = a + b y
    def meet(h, v):
        # y = ha + hb x ; x = va + vb y  ->  x = va + vb (ha + hb x)
        x = (v["a"] + v["b"] * h["a"]) / (1 - v["b"] * h["b"])
        return [round(x, 2), round(h["a"] + h["b"] * x, 2)]
    from inventory_bbox import sheet_bbox
    W_, S_, E_, N_ = a.bbox if a.bbox else sheet_bbox(a.sheet)
    out = dict(image=a.image, sheet=a.sheet, size=list(g.shape[::-1]), thick_border=dict(
        top=[int(t0), int(t1)], bottom=[int(b0), int(b1)], left=[int(l0), int(l1)], right=[int(r0), int(r1)]),
        edges=edges,
        corners=dict(NW=dict(px=meet(edges["top"], edges["left"]), lonlat=[W_, N_]),
                     NE=dict(px=meet(edges["top"], edges["right"]), lonlat=[E_, N_]),
                     SW=dict(px=meet(edges["bottom"], edges["left"]), lonlat=[W_, S_]),
                     SE=dict(px=meet(edges["bottom"], edges["right"]), lonlat=[E_, S_])),
        lonlat_datum="sheet graticule (Everest 1830 / pre-war FMS triangulation, ~Kertau)")
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    sys.path.insert(0, __import__("os").path.dirname(__file__))
    main()
