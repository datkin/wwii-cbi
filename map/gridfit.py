"""Georeference a sheet from its printed Malayan Northern Grid (yards), e.g. the 1942 War Office
reprints of FMS state maps (GSGS 4253/4254/4255) whose frames are grid- not graticule-aligned.

Malayan Northern Grid (printed on the sheets): Cassini, Everest spheroid, origin 4N 102E,
false origin 500,000 yd E / 300,000 yd N. Datum = pre-war FMS triangulation (Kertau origin);
we use EPSG:4245 (Kertau 1968) -> WGS84 for the datum step.

Steps: purple grid-line mask -> per-line sample points in strips -> straight-line fit per grid
line -> intersections = GCPs (known yard coordinates) -> 2nd-order polynomial pixel->yards
(reports GCP residuals) -> yards -> WGS84.

Usage: python map/gridfit.py cache/maps/pcl/gsgs4253_pahang1.jpg --e0 410000 --n0 400000 \
          --step 10000 --spacing-px 289 > map/frames/gsgs4253_pahang1_grid.json
"""
import argparse, json, sys, warnings
import numpy as np
from PIL import Image
from pyproj import CRS, Transformer

Image.MAX_IMAGE_PIXELS = None
warnings.simplefilter("ignore", np.exceptions.RankWarning)
YD = 0.9143984146  # British yard (Sears 1922), metres
MALAY_GRID = CRS.from_proj4(f"+proj=cass +lat_0=4 +lon_0=102 +x_0={500000*YD} +y_0={300000*YD} "
                            "+a=6377304.063 +rf=300.8017 +units=m +no_defs")


def grid_to_wgs(E_yd, N_yd):
    geo = Transformer.from_crs(MALAY_GRID, CRS.from_proj4("+proj=longlat +a=6377304.063 +rf=300.8017 +no_defs"), always_xy=True)
    lon, lat = geo.transform(np.asarray(E_yd) * YD, np.asarray(N_yd) * YD)
    return Transformer.from_crs(4245, 4326, always_xy=True).transform(lon, lat)


def wgs_to_grid(lon, lat):
    lon, lat = Transformer.from_crs(4245, 4326, always_xy=True).transform(lon, lat, direction="INVERSE")
    x, y = Transformer.from_crs(CRS.from_proj4("+proj=longlat +a=6377304.063 +rf=300.8017 +no_defs"), MALAY_GRID,
                                always_xy=True).transform(lon, lat)
    return np.asarray(x) / YD, np.asarray(y) / YD


def poly_terms(x, y):
    x, y = np.asarray(x, float) / 1000, np.asarray(y, float) / 1000
    return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y], -1)


def peaks(p, thr, sep):
    out = []
    for i in np.argsort(-p):
        if p[i] < thr:
            break
        if all(abs(i - j) > sep for j in out):
            out.append(int(i))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image"); ap.add_argument("--e0", type=float)
    ap.add_argument("--n0", type=float); ap.add_argument("--step", type=float, default=10000)
    ap.add_argument("--mask", default="purple", choices=["purple", "black", "brown"])
    ap.add_argument("--face", type=float, nargs=4, help="x0 y0 x1 y1: only look for grid lines inside this pixel box "
                    "(keeps margin text and legend tables out of the line profiles)")
    ap.add_argument("--thr", type=float, default=0.25, help="min fraction of strip on a line")
    ap.add_argument("--auto-from", help="neatline frame JSON: label grid lines by predicting their yards")
    ap.add_argument("--clip", type=float, nargs=4, help="x0 y0 x1 y1: keep GCPs inside this pixel box")
    ap.add_argument("--spacing-px", type=float, required=True); ap.add_argument("--strip", type=int, default=300)
    a = ap.parse_args()
    im = np.load(a.image, mmap_mode="r") if a.image.endswith(".npy") else np.asarray(Image.open(a.image))
    im = np.asarray(im).astype(np.int16)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    if a.mask == "brown":  # dark red-brown 1000-yd grid of the HIND 1035 one-inch sheets
        m = ((r - b > 22) & (r - g > 6) & (r < 150)).astype(np.float32)
    elif a.mask == "purple":
        m = ((b - g > 10) & (r - g > 5) & (r + g + b < 620)).astype(np.float32)
    else:  # thin dark-grey grid lines (HIND 1076)
        mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
        m = ((mx < 140) & (mx - mn < 45)).astype(np.float32)
    del im, r, g, b
    H, W = m.shape
    sep = int(a.spacing_px * 0.6)
    if a.face:
        fx0, fy0, fx1, fy1 = map(int, a.face)
        keep = np.zeros_like(m); keep[fy0:fy1, fx0:fx1] = 1; m *= keep
        yr, xr = range(fy0, fy1 - a.strip, a.strip), range(fx0, fx1 - a.strip, a.strip)
    else:
        yr, xr = range(int(0.12 * H), int(0.82 * H), a.strip), range(int(0.12 * W), int(0.85 * W), a.strip)
    # vertical lines: sample in horizontal strips
    vs, hs = [], []
    for y0 in yr:
        for x in peaks(m[y0:y0 + a.strip].mean(0), a.thr, sep):
            vs.append((y0 + a.strip / 2, x))
    for x0 in xr:
        for y in peaks(m[:, x0:x0 + a.strip].mean(1), a.thr, sep):
            hs.append((x0 + a.strip / 2, y))
    vs, hs = np.array(vs, float), np.array(hs, float)

    def cluster(pts, axis_len):
        # group samples into lines: x ~ a + b*t, seeded by the median strip
        ts = np.unique(pts[:, 0]); mid = ts[len(ts) // 2]
        seeds = np.sort(pts[pts[:, 0] == mid, 1])
        lines = []
        for s in seeds:
            sel = pts[np.abs(pts[:, 1] - s - 0) < sep * 0.6]
            for _ in range(3):
                if len(sel) < 4:
                    break
                bb, aa = np.polyfit(sel[:, 0], sel[:, 1], 1)
                pred = aa + bb * pts[:, 0]
                sel = pts[np.abs(pts[:, 1] - pred) < 4]
            if len(sel) >= 4:
                rms = float(np.sqrt(((sel[:, 1] - (aa + bb * sel[:, 0])) ** 2).mean()))
                lines.append((aa, bb, len(sel), rms))
        nmed = np.median([l[2] for l in lines])
        lines = [l for l in lines if l[2] >= 0.7 * nmed]  # drop short spurious lines (margin art)
        return sorted(lines, key=lambda l: l[0] + l[1] * axis_len / 2)

    V = cluster(vs, H); Hl = cluster(hs, W)
    # index lines by spacing from the first (west / north) line found
    def index(lines, L):
        pos = np.array([l[0] + l[1] * L / 2 for l in lines])
        k = np.round((pos - pos[0]) / a.spacing_px).astype(int)
        return k
    kv, kh = index(V, H), index(Hl, W)
    gcps = []
    for (va, vb, _, _), i in zip(V, kv):
        for (ha, hb, _, _), j in zip(Hl, kh):
            # x = va + vb*y ; y = ha + hb*x
            x = (va + vb * ha) / (1 - vb * hb); y = ha + hb * x
            gcps.append((x, y, (a.e0 or 0) + i * a.step, (a.n0 or 0) - j * a.step))
    G = np.array(gcps)
    if a.clip:
        x0, y0, x1, y1 = a.clip
        G = G[(G[:, 0] > x0) & (G[:, 0] < x1) & (G[:, 1] > y0) & (G[:, 1] < y1)]
    if a.auto_from:  # relabel each GCP with the nearest grid value predicted by the neatline model
        import os; sys.path.insert(0, os.path.dirname(__file__))
        from georef import load
        lon, lat = load(a.auto_from).px_to_wgs(G[:, 0], G[:, 1])
        E, N = wgs_to_grid(lon, lat)
        G[:, 2] = np.round(E / a.step) * a.step; G[:, 3] = np.round(N / a.step) * a.step
        print("auto-label max |pred - label| yd:", float(np.abs(E - G[:, 2]).max()), float(np.abs(N - G[:, 3]).max()), file=sys.stderr)
    gcps = G.tolist()
    A = poly_terms(G[:, 0], G[:, 1])
    ce, *_ = np.linalg.lstsq(A, G[:, 2], rcond=None); cn, *_ = np.linalg.lstsq(A, G[:, 3], rcond=None)
    re, rn = A @ ce - G[:, 2], A @ cn - G[:, 3]
    rms_m = float(np.sqrt((re ** 2 + rn ** 2).mean())) * YD
    out = dict(image=a.image, kind="malay_grid_poly2", n_vlines=len(V), n_hlines=len(Hl),
               line_rms_px=dict(v=round(float(np.mean([l[3] for l in V])), 2), h=round(float(np.mean([l[3] for l in Hl])), 2)),
               gcps=[[round(v, 2) for v in g] for g in gcps], coef_E=ce.tolist(), coef_N=cn.tolist(),
               gcp_rms_m=round(rms_m, 1), gcp_max_m=round(float(np.hypot(re, rn).max()) * YD, 1),
               grid_E_range=[float(G[:, 2].min()), float(G[:, 2].max())], grid_N_range=[float(G[:, 3].min()), float(G[:, 3].max())])
    json.dump(out, sys.stdout, indent=1)
    print(f"{len(V)} v-lines, {len(Hl)} h-lines, {len(gcps)} GCPs, poly2 GCP rms {rms_m:.1f} m", file=sys.stderr)


if __name__ == "__main__":
    main()
