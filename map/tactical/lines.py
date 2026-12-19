"""Raster-line helpers: printed-grid mask, skeleton -> polylines, spur pruning, endpoint gap joining."""
import json
import numpy as np
import cv2
from scipy import ndimage as ndi

import common as C

NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def grid_mask(shape, y0=0, x0=0, width=9):
    """The red-brown 1000-yd grid lines, drawn from the fitted intersections (frame JSON), for a window at (y0, x0)."""
    G = np.array(json.load(open(C.FRAME))["gcps"])
    m = np.zeros(shape, np.uint8)
    for col in (2, 3):
        for v in np.unique(G[:, col]):
            pts = G[G[:, col] == v][:, :2]
            pts = pts[np.argsort(pts[:, 1] if col == 2 else pts[:, 0])]
            # extend 1 spacing beyond the end intersections so the line reaches the neatline
            a, b = pts[0] - (pts[1] - pts[0]), pts[-1] + (pts[-1] - pts[-2])
            pts = np.vstack([a, pts, b]) - [x0, y0]
            cv2.polylines(m, [np.round(pts).astype(np.int32)], False, 1, width)
    return m.astype(bool)


def trace(skel):
    """Skeleton (bool) -> list of polylines (N,2 arrays of x,y), split at nodes (pixels whose neighbour count != 2)."""
    sk = skel.astype(np.uint8)
    nbr = cv2.filter2D(sk, -1, np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]], np.uint8), borderType=cv2.BORDER_CONSTANT) * sk
    H, W = sk.shape
    node = (sk > 0) & (nbr != 2)
    visited = np.zeros(sk.shape, bool)

    def nbrs(y, x):
        for dy, dx in NB:
            ny, nx = y + dy, x + dx
            if 0 <= ny < H and 0 <= nx < W and sk[ny, nx]:
                yield ny, nx

    def walk(n0, s):
        path = [n0, s]; prev, cur = n0, s
        while not node[cur]:
            visited[cur] = True
            cands = [q for q in nbrs(*cur) if q != prev]
            nodes = [q for q in cands if node[q]]
            nxt = nodes[0] if nodes else next((q for q in cands if not visited[q]), None)
            if nxt is None:
                break
            path.append(nxt); prev, cur = cur, nxt
        return np.array([(x, y) for y, x in path], float)

    lines = []
    ys, xs = np.nonzero(node)
    for y, x in zip(ys, xs):
        for q in nbrs(y, x):
            if node[q]:
                if q > (y, x):
                    lines.append(np.array([[x, y], [q[1], q[0]]], float))
            elif not visited[q]:
                lines.append(walk((y, x), q))
    rest = (sk > 0) & ~node & ~visited  # closed loops without nodes
    lab, n = ndi.label(rest, structure=np.ones((3, 3)))
    for so in ndi.find_objects(lab):
        yy, xx = np.nonzero(lab[so]); y, x = yy[0] + so[0].start, xx[0] + so[1].start
        node[y, x] = True
        q = next((q for q in nbrs(y, x) if not visited[q] and not node[q]), None)
        if q is not None:
            lines.append(walk((y, x), q))
    # collapse junction clusters (adjacent node pixels) to their centroid; drop the tiny edges inside a cluster
    clab, nc = ndi.label(node, structure=np.ones((3, 3)))
    cen = np.array(ndi.center_of_mass(node, clab, range(1, nc + 1))).reshape(-1, 2)
    out = []
    for l in lines:
        ca, cb = clab[int(l[0, 1]), int(l[0, 0])], clab[int(l[-1, 1]), int(l[-1, 0])]
        if ca and ca == cb and len(l) <= 4:
            continue
        l = l.copy()
        if ca:
            l[0] = cen[ca - 1][::-1]
        if cb:
            l[-1] = cen[cb - 1][::-1]
        out.append(l)
    return [l for l in out if len(l) >= 2]


def length(p):
    return float(np.hypot(*np.diff(p, axis=0).T).sum()) if len(p) > 1 else 0.0


def merge_chains(lines, tol=1.5):
    """Join polylines that share an endpoint where exactly two lines meet (degree-2 nodes left by tracing)."""
    from shapely.geometry import LineString, MultiLineString
    from shapely.ops import linemerge
    ml = linemerge(MultiLineString([LineString(l) for l in lines if len(l) >= 2]))
    geoms = [ml] if ml.geom_type == "LineString" else list(ml.geoms)
    return [np.array(g.coords) for g in geoms]


def prune(lines, min_spur):
    """Drop short dangling pieces (one end free) iteratively; keep short pieces that connect two others."""
    for _ in range(3):
        ends = {}
        for i, l in enumerate(lines):
            for e in (tuple(np.round(l[0]).astype(int)), tuple(np.round(l[-1]).astype(int))):
                ends.setdefault(e, []).append(i)

        def deg(e):
            x, y = e
            return sum(len(ends.get((x + dx, y + dy), [])) for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2))
        keep = []
        for l in lines:
            a, b = tuple(np.round(l[0]).astype(int)), tuple(np.round(l[-1]).astype(int))
            free = (deg(a) <= 1) + (deg(b) <= 1)
            if free >= 1 and length(l) < min_spur:
                continue
            keep.append(l)
        if len(keep) == len(lines):
            break
        lines = merge_chains(keep) if keep else keep
    return lines


def end_dir(p, at_start, k=15):
    q = p if at_start else p[::-1]
    a = q[0]; b = q[min(len(q) - 1, k)]
    d = a - b
    n = np.hypot(*d)
    return d / n if n else d


def join_gaps(lines, max_gap, max_angle_deg=40):
    """Connect free endpoints across gaps (lettering, bridges, symbol breaks) if both point at each other."""
    lines = [l.copy() for l in lines]
    ends = []
    for i, l in enumerate(lines):
        ends.append((i, True, l[0], end_dir(l, True)))
        ends.append((i, False, l[-1], end_dir(l, False)))
    cos_max = np.cos(np.radians(max_angle_deg))
    used = set(); links = []
    cand = []
    for a in range(len(ends)):
        for b in range(a + 1, len(ends)):
            i, si, pi, di = ends[a]; j, sj, pj, dj = ends[b]
            if i == j:
                continue
            v = pj - pi; d = np.hypot(*v)
            if d == 0 or d > max_gap:
                continue
            u = v / d
            if di @ u >= cos_max and dj @ (-u) >= cos_max:
                cand.append((d, a, b))
    for d, a, b in sorted(cand):
        if a in used or b in used:
            continue
        used |= {a, b}
        links.append(np.array([ends[a][2], ends[b][2]]))
    return merge_chains(lines + links), len(links)
