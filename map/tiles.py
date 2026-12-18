"""Mosaic the warped sheets into an XYZ tile pyramid and a single downscaled preview.

Inputs : cache/maps/warped/<key>_3857.tif + .json (from mosaic.py; all on the global 25 m EPSG:3857 grid)
Outputs: cache/maps/tiles/{z}/{x}/{y}.webp   256 px WebP (alpha = no data), z = --zmin .. --zmax
         cache/maps/tiles/tiles.json          bounds, zooms, per-zoom tile count and bytes
         map/mosaic/preview.webp + preview.json  whole mosaic at --preview-res m/px (Leaflet imageOverlay)

The sheets abut without overlap (each warped sheet is clipped to its own neatline), so compositing
is a plain copy where alpha > 0. z12 tiles are resampled from the 25 m mosaic (Lanczos,
premultiplied alpha); lower zooms are built from their four children.

Usage: .venv-map/bin/python map/tiles.py [--zmin 6 --zmax 12 --quality 80] [--preview-res 120] [--no-tiles] [--no-preview]
"""
import argparse, json, math, os, pathlib, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
import rasterio
from rasterio.windows import Window

ROOT = pathlib.Path(__file__).resolve().parents[1]
WARPED = ROOT / "cache/maps/warped"
TILES = ROOT / "cache/maps/tiles"
OUTDIR = ROOT / "map/mosaic"
R = 20037508.342789244
RES = 25.0
Image.MAX_IMAGE_PIXELS = None


def sheets(prefixes=("hind1076_", "standin_")):
    out = []
    for j in sorted(WARPED.glob("*_3857.json")):
        m = json.loads(j.read_text())
        if m.get("key", "").startswith(prefixes) and (WARPED / m["tif"]).exists():
            m["path"] = str(WARPED / m["tif"])
            x0, y0, x1, y1 = m["bounds_3857"]
            m["c0"], m["r0"] = int(round(x0 / RES)), int(round(-y1 / RES))  # global grid col/row of the UL pixel
            out.append(m)
    return out


def read_global(sh, c0, r0, w, h):
    """Composite all sheets into an RGBA array covering global grid cols c0..c0+w, rows r0..r0+h."""
    out = np.zeros((h, w, 4), np.uint8)
    for m in sh:
        W, H = m["size"]
        a0, b0 = max(c0, m["c0"]), max(r0, m["r0"])
        a1, b1 = min(c0 + w, m["c0"] + W), min(r0 + h, m["r0"] + H)
        if a1 <= a0 or b1 <= b0:
            continue
        with rasterio.open(m["path"]) as d:
            blk = d.read(window=Window(a0 - m["c0"], b0 - m["r0"], a1 - a0, b1 - b0))
        blk = np.moveaxis(blk, 0, 2)
        sub = out[b0 - r0:b1 - r0, a0 - c0:a1 - c0]
        msk = blk[:, :, 3] > 0
        sub[msk] = blk[msk]
    return out


def tile_bounds(z, x, y):
    s = 2 * R / 2 ** z
    return -R + x * s, R - (y + 1) * s, -R + (x + 1) * s, R - y * s


def save(im, path, q):
    a = np.asarray(im)[:, :, 3]
    if not a.any():
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "WEBP", quality=q, method=4, alpha_quality=90)
    return path.stat().st_size


_SH = None


def _init(sh):
    global _SH
    _SH = sh


def make_top(args):
    z, x, y, q = args
    X0, Y0, X1, Y1 = tile_bounds(z, x, y)
    c0, r0 = math.floor(X0 / RES) - 3, math.floor(-Y1 / RES) - 3
    c1, r1 = math.ceil(X1 / RES) + 3, math.ceil(-Y0 / RES) + 3
    arr = read_global(_SH, c0, r0, c1 - c0, r1 - r0)
    if not arr[:, :, 3].any():
        return 0
    im = Image.fromarray(arr, "RGBA")
    box = (X0 / RES - c0, -Y1 / RES - r0, X1 / RES - c0, -Y0 / RES - r0)
    im = im.resize((256, 256), Image.LANCZOS, box=box)
    return save(im, TILES / f"{z}/{x}/{y}.webp", q)


def make_parent(args):
    z, x, y, q = args
    im = Image.new("RGBA", (512, 512))
    anyc = False
    for dx in (0, 1):
        for dy in (0, 1):
            p = TILES / f"{z + 1}/{2 * x + dx}/{2 * y + dy}.webp"
            if p.exists():
                im.paste(Image.open(p).convert("RGBA"), (256 * dx, 256 * dy)); anyc = True
    if not anyc:
        return 0
    return save(im.resize((256, 256), Image.LANCZOS), TILES / f"{z}/{x}/{y}.webp", q)


def tiles(sh, zmin, zmax, q, workers):
    X0 = min(m["bounds_3857"][0] for m in sh); Y0 = min(m["bounds_3857"][1] for m in sh)
    X1 = max(m["bounds_3857"][2] for m in sh); Y1 = max(m["bounds_3857"][3] for m in sh)
    s = 2 * R / 2 ** zmax
    xs = range(int((X0 + R) // s), int((X1 + R) // s) + 1)
    ys = range(int((R - Y1) // s), int((R - Y0) // s) + 1)
    # only tiles that touch some sheet's bounding box
    jobs = []
    for x in xs:
        for y in ys:
            a, b, c, d = tile_bounds(zmax, x, y)
            if any(a < m["bounds_3857"][2] and c > m["bounds_3857"][0] and b < m["bounds_3857"][3] and d > m["bounds_3857"][1] for m in sh):
                jobs.append((zmax, x, y, q))
    stats = {}
    t0 = time.time()
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(sh,)) as ex:
        n = nb = 0
        for i, b in enumerate(ex.map(make_top, jobs, chunksize=8)):
            n += b > 0; nb += b
            if (i + 1) % 500 == 0 or i + 1 == len(jobs):
                el = time.time() - t0
                print(f"  z{zmax}: {i + 1}/{len(jobs)} tiles, {el / 60:.1f} min, ETA {el / (i + 1) * (len(jobs) - i - 1) / 60:.1f} min", flush=True)
        stats[zmax] = dict(tiles=int(n), mb=round(nb / 1e6, 2))
        for z in range(zmax - 1, zmin - 1, -1):
            kids = [(int(p.parent.name), int(p.stem)) for p in (TILES / str(z + 1)).glob("*/*.webp")]
            par = sorted({(x // 2, y // 2) for x, y in kids})
            res = list(ex.map(make_parent, [(z, x, y, q) for x, y in par], chunksize=8))
            stats[z] = dict(tiles=int(sum(b > 0 for b in res)), mb=round(sum(res) / 1e6, 2))
            print(f"  z{z}: {stats[z]}", flush=True)
    from pyproj import Transformer
    t = Transformer.from_crs(3857, 4326, always_xy=True)
    (lo0, la0), (lo1, la1) = t.transform(X0, Y0), t.transform(X1, Y1)
    meta = dict(format="webp", tile_size=256, quality=q, zmin=zmin, zmax=zmax, bounds_wgs84=[[la0, lo0], [la1, lo1]],
                per_zoom={str(k): v for k, v in sorted(stats.items())},
                total_tiles=sum(v["tiles"] for v in stats.values()), total_mb=round(sum(v["mb"] for v in stats.values()), 1),
                sheets=[m["key"] for m in sh])
    (TILES / "tiles.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta["per_zoom"]), "total", meta["total_tiles"], "tiles", meta["total_mb"], "MB")


def preview(sh, res, q, max_mb):
    """Whole mosaic at `res` m/px (an integer multiple k of 25 m): box-average each sheet by k on the global grid."""
    k = int(round(res / RES))
    C0 = min(m["c0"] for m in sh) // k * k; R0 = min(m["r0"] for m in sh) // k * k
    C1 = -(-max(m["c0"] + m["size"][0] for m in sh) // k) * k; R1 = -(-max(m["r0"] + m["size"][1] for m in sh) // k) * k
    W, H = (C1 - C0) // k, (R1 - R0) // k
    acc = np.zeros((H, W, 3), np.float64); wsum = np.zeros((H, W), np.float64)
    for m in sh:
        a0, b0 = (m["c0"] - C0) // k * k + C0, (m["r0"] - R0) // k * k + R0
        a1 = -(-(m["c0"] + m["size"][0] - C0) // k) * k + C0; b1 = -(-(m["r0"] + m["size"][1] - R0) // k) * k + R0
        arr = read_global([m], a0, b0, a1 - a0, b1 - b0).astype(np.float64)
        h, w = (b1 - b0) // k, (a1 - a0) // k
        al = arr[:, :, 3] / 255
        pre = (arr[:, :, :3] * al[:, :, None]).reshape(h, k, w, k, 3).sum((1, 3))
        al = al.reshape(h, k, w, k).sum((1, 3))
        oy, ox = (b0 - R0) // k, (a0 - C0) // k
        acc[oy:oy + h, ox:ox + w] += pre; wsum[oy:oy + h, ox:ox + w] += al
        print("  preview", m["key"], flush=True)
    rgb = acc / np.maximum(wsum, 1e-9)[:, :, None]
    alpha = np.clip(wsum / (k * k), 0, 1)
    img = np.dstack([np.clip(rgb, 0, 255), alpha * 255]).round().astype(np.uint8)
    im = Image.fromarray(img, "RGBA")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    out = OUTDIR / "preview.webp"
    while True:
        im.save(out, "WEBP", quality=q, method=6, alpha_quality=80)
        if out.stat().st_size <= max_mb * 1e6 or q <= 40:
            break
        q -= 5
    from pyproj import Transformer
    t = Transformer.from_crs(3857, 4326, always_xy=True)
    X0, Y1, X1, Y0 = C0 * RES, -R0 * RES, C1 * RES, -R1 * RES
    (lo0, la0), (lo1, la1) = t.transform(X0, Y0), t.transform(X1, Y1)
    meta = dict(image="preview.webp", bounds_wgs84=[[la0, lo0], [la1, lo1]], bounds_3857=[X0, Y0, X1, Y1], res=k * RES,
                size=[W, H], quality=q, mb=round(out.stat().st_size / 1e6, 2), crs="EPSG:3857",
                sheets=[dict(key=m["key"], sheet=m["sheet"], place=m["place"], date=m["date"], bounds_wgs84=m["bounds_wgs84"],
                             standin=m.get("standin", "")) for m in sh],
                credit="HIND 1076 (Survey of India edn of GSGS 4218), 1944-45, ANU Map Collection, copyright expired")
    (OUTDIR / "preview.json").write_text(json.dumps(meta, indent=1))
    print("preview", out, meta["size"], meta["mb"], "MB, q", q)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zmin", type=int, default=6); ap.add_argument("--zmax", type=int, default=12)
    ap.add_argument("--quality", type=int, default=80); ap.add_argument("--workers", type=int, default=os.cpu_count())
    ap.add_argument("--preview-res", type=float, default=125); ap.add_argument("--preview-quality", type=int, default=75)
    ap.add_argument("--preview-max-mb", type=float, default=8)
    ap.add_argument("--no-tiles", action="store_true"); ap.add_argument("--no-preview", action="store_true")
    a = ap.parse_args()
    sh = sheets()
    print(len(sh), "sheets:", " ".join(m["key"] for m in sh))
    if not a.no_preview:
        preview(sh, a.preview_res, a.preview_quality, a.preview_max_mb)
    if not a.no_tiles:
        tiles(sh, a.zmin, a.zmax, a.quality, a.workers)


if __name__ == "__main__":
    main()
