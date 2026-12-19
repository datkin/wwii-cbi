"""Stitch the JACAR split-shot pages of the 1:25,000 Singapore map into one mosaic (as map/jp_geog_1m, generalised).

1. SIFT features on each tile at a working scale (JACAR footer and top strip masked).
2. Every pair of tiles is matched (RANSAC similarity, cv2.estimateAffinePartial2D); pairs with at least
   --min-inliers inliers are kept. No grid order is assumed, so a shuffled or partial page set still works.
3. A global least-squares similarity per tile (tile 1 fixed), weighted by sqrt(inliers), from point pairs on a grid.
4. Composite at full resolution: each output pixel comes from the tile whose edge is furthest away.
Writes cache/sg25k/mosaic.png, cache/sg25k/stitch.json (per-tile transforms, pair residuals) and prints the
seam report (mean / worst residual in full-resolution pixels).

usage: python3 -I map/sg25k/stitch.py [--cache cache/sg25k] [--scale 0.25] [--min-inliers 120]
Downloaded data: run with -I.
"""
import argparse, csv, itertools, json, os

import cv2
import numpy as np

cv2.setNumThreads(4)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def feats(im, foot):
    m = np.full(im.shape, 255, np.uint8)
    m[int(im.shape[0] * (1 - foot)):, :] = 0
    m[:int(im.shape[0] * 0.02), :] = 0
    return cv2.SIFT_create(nfeatures=20000).detectAndCompute(cv2.GaussianBlur(im, (3, 3), 0), m)


def match(fa, fb):
    (ka, da), (kb, db) = fa, fb
    if da is None or db is None or len(ka) < 8 or len(kb) < 8:
        return None, 0
    ms = cv2.BFMatcher(cv2.NORM_L2).knnMatch(da, db, k=2)
    good = [m for m, n in (x for x in ms if len(x) == 2) if m.distance < 0.75 * n.distance]
    if len(good) < 8:
        return None, 0
    pa = np.float32([ka[m.queryIdx].pt for m in good]); pb = np.float32([kb[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=3.0, maxIters=5000)
    return (M, int(inl.sum())) if M is not None else (None, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(ROOT, "cache/sg25k"))
    ap.add_argument("--scale", type=float, default=0.25)
    ap.add_argument("--foot", type=float, default=0.075, help="bottom fraction masked (JACAR footer)")
    ap.add_argument("--min-inliers", type=int, default=120)
    a = ap.parse_args()
    S = a.scale
    pages = [r for r in csv.DictReader(open(os.path.join(a.cache, "pages.csv"))) if r["kind"] == "tile"]
    ids = [int(r["page"]) for r in pages]
    full = {i: cv2.imread(os.path.join(a.cache, "pages", f"p-{i:03d}.png"), cv2.IMREAD_COLOR) for i in ids}
    small = {i: cv2.resize(cv2.cvtColor(full[i], cv2.COLOR_BGR2GRAY), None, fx=S, fy=S, interpolation=cv2.INTER_AREA) for i in ids}
    F = {i: feats(small[i], a.foot) for i in ids}
    pairs = {}
    for p, q in itertools.combinations(ids, 2):
        M, n = match(F[p], F[q])
        if M is None or n < a.min_inliers:
            continue
        sc = float(np.hypot(M[0, 0], M[1, 0]))
        if not 0.85 < sc < 1.15:          # split shots are taken at one scale: anything else is a false match
            continue
        pairs[(p, q)] = (M, n)
        print(f"pair {p}-{q}: {n} inliers, scale {sc:.3f}, rot {np.degrees(np.arctan2(M[1, 0], M[0, 0])):.2f}")
    # global similarity per tile: X = a x - b y + tx, Y = b x + a y + ty  (working scale)
    k = {i: j for j, i in enumerate(ids)}; N = 4 * len(ids)
    rows, rhs, wts, used = [], [], [], []
    for (p, q), (M, n) in pairs.items():
        h, w = small[p].shape
        grid = [(x, y) for x in np.linspace(0, w, 7) for y in np.linspace(0, h * (1 - a.foot), 6)]
        hq, wq = small[q].shape
        sel = [((x, y), M @ [x, y, 1]) for x, y in grid]
        sel = [(pp, qq) for pp, qq in sel if 0 <= qq[0] <= wq and 0 <= qq[1] <= hq * (1 - a.foot)]
        if len(sel) < 3:
            continue
        used.append((p, q, n)); wt = np.sqrt(n)
        for (x, y), (u, v) in sel:
            for row in range(2):
                r = np.zeros(N)
                r[4 * k[p]:4 * k[p] + 4] = [x, -y, 1, 0] if row == 0 else [y, x, 0, 1]
                r[4 * k[q]:4 * k[q] + 4] -= np.array([u, -v, 1, 0] if row == 0 else [v, u, 0, 1])
                rows.append(r); rhs.append(0); wts.append(wt)
    for i, val in enumerate([1, 0, 0, 0]):
        r = np.zeros(N); r[i] = 1; rows.append(r); rhs.append(val); wts.append(1e4)
    # tiles with no accepted pair cannot be placed
    placed = {ids[0]} | {p for p, q, n in used} | {q for p, q, n in used}
    lost = [i for i in ids if i not in placed]
    for i in lost:
        for j, val in enumerate([1, 0, 0, 0]):
            r = np.zeros(N); r[4 * k[i] + j] = 1; rows.append(r); rhs.append(val); wts.append(1e-3)
    A = np.array(rows) * np.array(wts)[:, None]; B = np.array(rhs) * np.array(wts)
    T = np.linalg.lstsq(A, B, rcond=None)[0].reshape(len(ids), 4)
    tr = {i: np.array([[T[k[i]][0], -T[k[i]][1], T[k[i]][2] / S], [T[k[i]][1], T[k[i]][0], T[k[i]][3] / S]]) for i in ids}
    # seam residuals in full-resolution px
    rep = []
    for p, q, n in used:
        M = pairs[(p, q)][0]; h, w = small[p].shape; e = []
        for x in np.linspace(0, w, 7):
            for y in np.linspace(0, h * (1 - a.foot), 6):
                u, v = M @ [x, y, 1]
                if not (0 <= u <= small[q].shape[1] and 0 <= v <= small[q].shape[0] * (1 - a.foot)):
                    continue
                P = tr[p] @ [x / S, y / S, 1]; Q = tr[q] @ [u / S, v / S, 1]
                e.append(float(np.hypot(*(P - Q))))
        rep.append({"pair": f"{p}-{q}", "inliers": n, "mean_px": round(float(np.mean(e)), 2), "max_px": round(float(np.max(e)), 2)})
    # composite
    corners = []
    for i in ids:
        if i in lost:
            continue
        h, w = full[i].shape[:2]
        for x, y in ((0, 0), (w, 0), (0, h * (1 - a.foot)), (w, h * (1 - a.foot))):
            corners.append(tr[i] @ [x, y, 1])
    corners = np.array(corners); x0, y0 = np.floor(corners.min(0)); x1, y1 = np.ceil(corners.max(0))
    W, H = int(x1 - x0), int(y1 - y0)
    out = np.full((H, W, 3), 255, np.uint8); best = np.zeros((H, W), np.float32)
    for i in ids:
        if i in lost:
            continue
        h, w = full[i].shape[:2]; hv = int(h * (1 - a.foot))
        M = tr[i].copy(); M[:, 2] -= [x0, y0]
        d = np.zeros((h, w), np.float32); d[:hv] = 1
        d = cv2.distanceTransform((d > 0).astype(np.uint8), cv2.DIST_L2, 3)
        wi = cv2.warpAffine(full[i], M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(255, 255, 255))
        wd = cv2.warpAffine(d, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
        sel = wd > best
        out[sel] = wi[sel]; best[sel] = wd[sel]
    out[best <= 0] = 255
    cv2.imwrite(os.path.join(a.cache, "mosaic.png"), out)
    m = [r["mean_px"] for r in rep]
    summ = {"tiles": len(ids), "placed": len(ids) - len(lost), "unplaced": lost, "pairs_tried": len(ids) * (len(ids) - 1) // 2,
            "pairs_used": len(rep), "mosaic_px": [W, H], "seam_mean_px": round(float(np.mean(m)), 2) if m else None,
            "seam_worst_pair_mean_px": round(float(np.max(m)), 2) if m else None,
            "scale_range": [round(float(np.hypot(*tr[i][:, 0])), 4) for i in ids if i not in lost],
            "transforms": {str(i): tr[i].tolist() for i in ids}, "offset": [float(x0), float(y0)], "pairs": rep}
    json.dump(summ, open(os.path.join(a.cache, "stitch.json"), "w"), indent=1)
    print(f"mosaic {W}x{H}; {summ['placed']}/{len(ids)} tiles placed; {len(rep)} pairs; seam mean {summ['seam_mean_px']} px, worst pair {summ['seam_worst_pair_mean_px']} px; unplaced {lost}")


if __name__ == "__main__":
    main()
