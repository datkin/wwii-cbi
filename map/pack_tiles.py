"""Pack the XYZ WebP tile pyramid into a few binary bundles for single-page hosting.

Artifact hosting serves only a handful of file types and copes better with a few files than with
thousands of tiles. Each bundle is therefore a WebP sprite sheet (atlas) of up to 16x16 tiles, re-encoded once.
tilepack.json maps "z/x/y" -> [atlas index, col, row] and keeps the pyramid metadata.
map/mosaic/viewer.html reads it with a canvas GridLayer.

usage: python3 map/pack_tiles.py cache/maps/tiles OUTDIR --groups 6-10 11 [12]
"""
import argparse
import json
import os


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tiles")
    ap.add_argument("out")
    ap.add_argument("--groups", nargs="+", default=["6-10", "11"])
    ap.add_argument("--quality", type=int, default=85)
    ap.add_argument("--grid", type=int, default=16)
    ap.add_argument("--alpha-quality", type=int, default=100, help="WebP alpha plane quality (100 = lossless)")
    ap.add_argument("--lossless", action="store_true", help="lossless WebP (flat categorical layers)")
    a = ap.parse_args()
    meta = json.load(open(os.path.join(a.tiles, "tiles.json")))
    os.makedirs(a.out, exist_ok=True)
    index, bundles, zooms = {}, [], []
    from PIL import Image
    ts, n = meta["tile_size"], a.grid
    for g in a.groups:
        lo, hi = (int(v) for v in g.split("-")) if "-" in g else (int(g), int(g))
        paths = []
        for z in range(lo, hi + 1):
            zooms.append(z)
            zd = os.path.join(a.tiles, str(z))
            for x in sorted(os.listdir(zd), key=int):
                for fn in sorted(os.listdir(os.path.join(zd, x)), key=lambda s: int(s.split(".")[0])):
                    paths.append((f"{z}/{x}/{fn.split('.')[0]}", os.path.join(zd, x, fn)))
        for k in range(0, len(paths), n * n):
            part = paths[k:k + n * n]
            cols = min(n, len(part)); rows = -(-len(part) // n)
            atlas = Image.new("RGBA", (cols * ts, rows * ts), (0, 0, 0, 0))
            ai = len(bundles)
            for i, (key, path) in enumerate(part):
                c, r = i % n, i // n
                atlas.paste(Image.open(path).convert("RGBA"), (c * ts, r * ts))
                index[key] = [ai, c, r]
            name = f"tp_{g}_{k // (n * n)}.webp"
            atlas.save(os.path.join(a.out, name), "WEBP", quality=a.quality, method=6,
                       alpha_quality=a.alpha_quality, lossless=a.lossless)
            size = os.path.getsize(os.path.join(a.out, name))
            bundles.append({"file": name, "zooms": [lo, hi], "bytes": size})
            print(name, atlas.size, round(size / 1e6, 2), "MB")
    out = {k: meta[k] for k in ("format", "tile_size", "bounds_wgs84")}
    out.update(zmin=min(zooms), zmax=max(zooms), bundles=bundles, index=index)
    json.dump(out, open(os.path.join(a.out, "tilepack.json"), "w"), separators=(",", ":"))
    print(len(index), "tiles")


if __name__ == "__main__":
    main()
