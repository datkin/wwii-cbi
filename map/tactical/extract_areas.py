"""Area classes of the Sungkai sheet: colour + hatch texture rules at half resolution, morphological clean-up, polygons.

Pixel model (half-res, 5.36 m/px):
  ink   = dark (max channel < 135) | blue (B > R+12, B > G-8) | red-brown (R-G > 12, max < 175): line work and lettering
  t     = projection of the RGB on the paper-cream -> jungle-green axis (0 = cream, ~1.05 = solid jungle green)
  mt,sd = mean and std of t over non-ink pixels in a 9x9 window (normalised convolution, so ink is ignored).
          Diagonal hatching (tree cultivation) alternates green/cream at a ~5 px period, so it has a high sd (~0.2);
          solid jungle and plain cream have sd < 0.1.
Rules:  jungle mt >= 0.82 & sd < 0.16 | open mt < 0.25 | tree cultivation otherwise.
        Swamp = density of short flat dashes, blue on cream or dark teal on green (components <= 30 x 6 px, aspect >= 2) over 25x25 px >= 5 %, regions >= 2 ha,
        tree-covered if jungle beneath, else open. Water = blue fill (blue fraction in 7x7 > 55 %).
        Kampong = clusters of >= 3 detected building squares (extract_buildings.py, full res) each buffered by 50 m;
        water and kampong are laid over the cleaned classes, not mode-filtered.
Clean-up: majority (mode) filter 7x7, then regions smaller than MIN_HA are absorbed by their neighbours.
Outputs: cache/tactical/sungkai/areas_half.npy (class raster), map/tactical/sungkai/areas.geojson.
Usage: python3 -I map/tactical/extract_areas.py [--img half|150dpi]   (150dpi: the NLA 3875x5000 JPG, for comparison)
"""
import argparse, os, sys
import numpy as np
import cv2
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

CLASSES = {1: "open", 2: "rubber", 3: "jungle", 4: "swamp_tree", 5: "swamp_open", 6: "kampong", 7: "water"}
CREAM = np.array([231, 224, 206.])
JUNGLE = np.array([145, 166, 113.])
MIN_HA = 0.75


def load_img(kind):
    if kind == "half":
        p = os.path.join(C.CACHE, "half.png")
        im = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
        return im, 2.0
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    im = np.asarray(Image.open(os.path.join(C.ROOT, "map/hind1035/sungkai_3B2/sungkai_150dpi.jpg")).convert("RGB"))
    return im, 12188 / im.shape[1]  # the NLA JPG is the same scan at 3875 px wide


def classify(im, scale):
    k = max(3, int(round(9 * 2 / scale)) | 1)  # 9 px at half res, same ground size at other scales
    h = im.astype(np.int16)
    R, G, B = h[..., 0], h[..., 1], h[..., 2]
    V = h.max(-1)
    blue = (B > R + 12) & (B > G - 8)
    ink = (V < 135) | blue | ((R - G > 12) & (V < 175))
    d = JUNGLE - CREAM
    t = ((h - CREAM) @ d) / (d @ d)
    w = (~ink).astype(np.float32)
    sw = cv2.boxFilter(w, -1, (k, k), normalize=False)
    st = cv2.boxFilter((t * w).astype(np.float32), -1, (k, k), normalize=False)
    st2 = cv2.boxFilter((t * t * w).astype(np.float32), -1, (k, k), normalize=False)
    mt = st / np.maximum(sw, 1)
    sd = np.sqrt(np.maximum(st2 / np.maximum(sw, 1) - mt ** 2, 0))
    # where the window is all ink (thick roads, lettering), take the nearest valid estimate
    bad = sw < 3
    if bad.any():
        idx = ndi.distance_transform_edt(bad, return_distances=False, return_indices=True)
        mt, sd = mt[tuple(idx)], sd[tuple(idx)]
    cls = np.full(t.shape, 2, np.uint8)
    cls[(mt >= 0.82) & (sd < 0.16)] = 3
    cls[mt < 0.25] = 1  # cream, including stippled clearings whose dot edges raise sd

    # swamp: short, flat blue dashes
    s = 2.0 / scale  # pixel-size factor relative to half res
    teal = (V < 125) & (G > R + 12) & (B > R - 5)  # blue swamp dashes printed over the jungle green
    lab, n = ndi.label(blue | teal)
    sl = ndi.find_objects(lab)
    dash = np.zeros(n + 1, bool)
    for i, so in enumerate(sl, 1):
        hh, ww = so[0].stop - so[0].start, so[1].stop - so[1].start
        if ww <= 30 * s and hh <= 6 * s and ww >= 2 * hh:
            dash[i] = True
    dmask = dash[lab]
    kd = int(25 * s) | 1
    dd = cv2.boxFilter(dmask.astype(np.float32), -1, (kd, kd))
    swamp = cv2.morphologyEx((dd >= 0.05).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((kd, kd), np.uint8)).astype(bool)
    # keep the swamp tight to its dashes (the closing above bleeds ~70 m into neighbouring rubber/jungle)
    near_dash = cv2.dilate(dmask.astype(np.uint8), np.ones((int(9 * s) | 1,) * 2, np.uint8)).astype(bool)
    swamp = cv2.morphologyEx((swamp & near_dash).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((int(9 * s) | 1,) * 2, np.uint8)).astype(bool)
    lab, n = ndi.label(swamp)  # swamp regions under ~2 ha are stray dashes (intermittent streams, lettering)
    if n:
        sz = np.bincount(lab.ravel()); swamp = (sz[lab] * (C.M_PER_PX * scale) ** 2 >= 2e4) & (lab > 0)
    under_jungle = cv2.boxFilter((cls == 3).astype(np.float32), -1, (kd, kd)) > 0.4
    cls[swamp & under_jungle] = 4
    cls[swamp & ~under_jungle] = 5
    # water: blue fill at least ~25 m wide (single-line streams are 2-3 px wide and drop out in the opening)
    kw = int(7 * s) | 1
    water = cv2.boxFilter(blue.astype(np.float32), -1, (kw, kw)) > 0.55
    water = cv2.morphologyEx(water.astype(np.uint8), cv2.MORPH_OPEN, np.ones((int(5 * s) | 1,) * 2, np.uint8)).astype(bool)
    # kampong: clusters of >= 3 detected building squares (extract_buildings.py, full res) each buffered by 50 m
    pts = np.load(os.path.join(C.CACHE, "buildings_px.npy"))
    cent = np.zeros(t.shape, np.uint8)
    xi = np.clip((pts[:, 0] / scale).astype(int), 0, t.shape[1] - 1); yi = np.clip((pts[:, 1] / scale).astype(int), 0, t.shape[0] - 1)
    cent[yi, xi] = 1
    rb = max(1, int(round(50 / (C.M_PER_PX * scale))))
    disk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rb + 1, 2 * rb + 1))
    lab, n = ndi.label(cv2.dilate(cent, disk) > 0)
    nb = ndi.sum(cent, lab, range(1, n + 1))
    kamp = np.isin(lab, np.nonzero(nb >= 3)[0] + 1)  # >= 3 detected: the detector finds roughly 2 in 3 buildings
    kamp = cv2.morphologyEx(kamp.astype(np.uint8), cv2.MORPH_CLOSE, disk).astype(bool)
    return cls, dict(mt=mt, sd=sd, water=water, kampong=kamp, dash=dmask)


def mode_filter(cls, k):
    best = np.zeros(cls.shape, np.float32); out = cls.copy()
    for c in CLASSES:
        f = cv2.boxFilter((cls == c).astype(np.float32), -1, (k, k))
        sel = f > best; out[sel] = c; best[sel] = f[sel]
    return out


def absorb_small(cls, min_px, keep=(6, 7)):
    for _ in range(3):
        changed = 0
        for c in CLASSES:
            if c in keep:  # kampong and water are kept at any size
                continue
            lab, n = ndi.label(cls == c)
            if n == 0:
                continue
            sizes = np.bincount(lab.ravel())
            small = np.nonzero(sizes < min_px)[0]; small = small[small > 0]
            if len(small) == 0:
                continue
            m = np.isin(lab, small)
            other = np.where(m, 0, cls)
            idx = ndi.distance_transform_edt(other == 0, return_distances=False, return_indices=True)
            cls = np.where(m, other[tuple(idx)], cls)
            changed += len(small)
        if not changed:
            break
    return cls


def clean(cls, face, scale, aux):
    cls = mode_filter(cls, int(7 * 2 / scale) | 1)
    px_area = (C.M_PER_PX * scale) ** 2
    # overlays exempt from the mode filter: water (>= 0.2 ha) and kampong
    lab, n = ndi.label(aux["water"])
    if n:
        sz = np.bincount(lab.ravel()); cls[(sz[lab] * px_area >= 2e3) & (lab > 0)] = 7
    cls[aux["kampong"] & (cls != 7)] = 6
    cls[~face] = 0
    cls = absorb_small(np.where(face, cls, 0), int(MIN_HA * 1e4 / px_area))
    cls[~face] = 0
    return cls


def vectorise(cls, scale, simplify_px=2.0):
    import rasterio.features
    from shapely.geometry import shape, mapping
    feats = []
    # vectorise at a coarser step for size: 2x2 blocks at half res (~10.7 m)
    step = 2 if scale <= 2 else 1
    sm = cls[::step, ::step] if step > 1 else cls
    sc = scale * step
    n = 0
    for geom, val in rasterio.features.shapes(sm, mask=sm > 0, connectivity=4):
        val = int(val)
        g = shape(geom).simplify(simplify_px, preserve_topology=True)
        if g.is_empty:
            continue
        gl = C.geom_to_ll(g, sc)
        n += 1
        area_ha = g.area * (C.M_PER_PX * sc) ** 2 / 1e4
        feats.append({"type": "Feature", "geometry": C.rnd(mapping(gl)),
                      "properties": {"id": f"area-{n}", "class": CLASSES[val], "src": "auto", "conf": None, "period": "unknown",
                                     "sheet": C.SHEET, "area_ha": round(area_ha, 2)}})
    return feats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--img", default="half", choices=["half", "150dpi"])
    a = ap.parse_args()
    im, scale = load_img(a.img)
    face = C.neat_mask(im.shape[:2], scale)
    raw, aux = classify(im, scale)
    cls = clean(raw, face, scale, aux)
    tag = "" if a.img == "half" else "_150dpi"
    np.save(os.path.join(C.CACHE, f"areas{tag}.npy"), cls)
    np.save(os.path.join(C.CACHE, f"areas_raw{tag}.npy"), np.where(face, raw, 0))
    cnt = np.bincount(cls.ravel(), minlength=8)
    tot = cnt[1:].sum()
    print({CLASSES[c]: f"{100 * cnt[c] / tot:.1f}%" for c in CLASSES})
    # preview
    pal = np.array([[255, 255, 255], [240, 232, 200], [190, 215, 110], [40, 120, 40], [60, 140, 150], [150, 200, 230],
                    [200, 60, 60], [40, 80, 220]], np.uint8)
    pv = pal[cls]
    q = 4 if a.img == "half" else 1
    cv2.imwrite(os.path.join(C.CACHE, f"areas_preview{tag}.png"), cv2.cvtColor(pv[::q // 2 or 1, ::q // 2 or 1], cv2.COLOR_RGB2BGR))
    if a.img == "half":
        feats = vectorise(cls, scale)
        C.write_fc(os.path.join(C.OUT, "areas.geojson"), feats, classes=list(CLASSES.values()),
                   method="map/tactical/extract_areas.py (colour + hatch-texture rules, half-res)")
        print(len(feats), "polygons")


if __name__ == "__main__":
    main()
