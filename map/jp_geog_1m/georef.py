"""Georeference the main map of the mosaic from town GCPs.
Model-guided snapping: Hough circle candidates around each labelled town; a robust 2nd-order polynomial
(pixel -> EPSG:3857) is fitted, each GCP is re-snapped to the candidate closest to the model prediction,
outliers (> 3 x median residual and > 8 km) are dropped, repeat. Writes gcps.csv, georef.json,
cache/jp_geog_1m/mosaic_3857.png + .pgw/.prj (warped, 250 m/px) and map/jp_geog_1m/mosaic_3857.jpg (preview overlay).
python3 -I georef.py"""
import csv, json, math, os, cv2, numpy as np
cv2.setNumThreads(4)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
C = os.path.join(ROOT, 'cache/jp_geog_1m')
R_EARTH = 6378137.0
def merc(lat, lon): return R_EARTH * math.radians(lon), R_EARTH * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
def unmerc(x, y): return math.degrees(2 * math.atan(math.exp(y / R_EARTH)) - math.pi / 2), math.degrees(x / R_EARTH)
def terms(x, y, order):
    x = np.asarray(x, float); y = np.asarray(y, float)
    t = [np.ones_like(x), x, y]
    if order >= 2: t += [x * x, x * y, y * y]
    if order >= 3: t += [x ** 3, x * x * y, x * y * y, y ** 3]
    return np.stack(t, -1)
class Poly:
    def __init__(s, src, dst, order, norm):
        s.order, s.n = order, norm
        A = terms(*((src - norm[0]) / norm[1]).T, order)
        s.c, *_ = np.linalg.lstsq(A, dst, rcond=None)
    def __call__(s, p):
        p = np.atleast_2d(p); return terms(*((p - s.n[0]) / s.n[1]).T, s.order) @ s.c

ann = [r for r in csv.DictReader(open(os.path.join(HERE, 'annot_src.tsv')), delimiter='\t')]
for r in ann: r['X'] = int(r['x0']) + 2 * int(r['u']); r['Y'] = int(r['y0']) + 2 * int(r['v'])
refs = list(csv.DictReader(open(os.path.join(HERE, 'gcp_ref.csv'))))
m = cv2.imread(os.path.join(C, 'mosaic.png'), 0)
G = []
for ref in refs:
    k, k2 = ref['key'].lower(), ref['match_en'].lower()
    cands = [r for r in ann if r['kind'] == 'place' and r['area'] == 'main' and (r['text_en'].lower().startswith(k) or r['text_en'].lower().startswith(k2))]
    if not cands: continue
    r = cands[0]; X, Y = r['X'], r['Y']; R = 600
    x0, y0 = max(X - R, 0), max(Y - R, 0)
    sub = cv2.GaussianBlur(m[y0:Y + R, x0:X + R], (5, 5), 1.5)
    cs = cv2.HoughCircles(sub, cv2.HOUGH_GRADIENT, dp=1, minDist=10, param1=120, param2=14, minRadius=8, maxRadius=22)
    pts = np.array([[cx + x0, cy + y0] for cx, cy, _ in cs[0]]) if cs is not None else np.zeros((0, 2))
    G.append(dict(name=ref['key'], label=r['text_ja'], lat=float(ref['lat']), lon=float(ref['lon']), ref=ref['ref'],
                  lab=np.array([X, Y], float), cands=pts, M=np.array(merc(float(ref['lat']), float(ref['lon'])))))
# initial: nearest candidate to the label point within 150 px, else label
for g in G:
    d = np.hypot(*(g['cands'] - g['lab']).T) if len(g['cands']) else np.array([])
    g['px'] = g['cands'][d.argmin()] if len(d) and d.min() < 150 else g['lab'].copy()
pn = (np.array([8000., 9000.]), 5000.); mn = None
use = np.ones(len(G), bool)
for it in range(6):
    P = np.array([g['px'] for g in G]); Mx = np.array([g['M'] for g in G])
    mn = (Mx[use].mean(0), 300000.)
    fwd = Poly(P[use], Mx[use], 2, pn); inv = Poly(Mx[use], P[use], 2, mn)
    pred = inv(Mx)
    for i, g in enumerate(G):  # re-snap to candidate nearest the model prediction (within 350 px of the label)
        if len(g['cands']):
            dl = np.hypot(*(g['cands'] - g['lab']).T); ok = dl < 350
            if ok.any():
                c = g['cands'][ok]; dp = np.hypot(*(c - pred[i]).T)
                if dp.min() < 160: g['px'] = c[dp.argmin()]; g['snap'] = 'circle'; continue
        g['px'] = g['lab'].copy(); g['snap'] = 'label'
    P = np.array([g['px'] for g in G])
    fwd = Poly(P[use], Mx[use], 2, pn)
    res = np.hypot(*(fwd(P) - Mx).T) / 1000 * math.cos(math.radians(4))  # km (mercator scale at ~4N)
    med = np.median(res[use])
    use = (res < max(3 * med, 8.0))
    print('iter', it, 'n', use.sum(), 'median km %.2f rms km %.2f' % (np.median(res[use]), np.sqrt((res[use] ** 2).mean())))
# leave-one-out on final set
loo = np.full(len(G), np.nan)
idx = np.where(use)[0]
for i in idx:
    u2 = use.copy(); u2[i] = False
    f = Poly(P[u2], Mx[u2], 2, pn); loo[i] = np.hypot(*(f(P[i:i+1])[0] - Mx[i])) / 1000 * math.cos(math.radians(4))
aff = Poly(P[use], Mx[use], 1, pn); res_aff = np.hypot(*(aff(P) - Mx).T) / 1000 * math.cos(math.radians(4))
p3 = Poly(P[use], Mx[use], 3, pn); res3 = np.hypot(*(p3(P) - Mx).T) / 1000 * math.cos(math.radians(4))
fwd = Poly(P[use], Mx[use], 2, pn); inv = Poly(Mx[use], P[use], 2, mn)
res = np.hypot(*(fwd(P) - Mx).T) / 1000 * math.cos(math.radians(4))
def stats(r): return dict(rms_km=round(float(np.sqrt((r ** 2).mean())), 2), median_km=round(float(np.median(r)), 2), max_km=round(float(r.max()), 2))
summary = dict(n_used=int(use.sum()), n_total=len(G), poly2=stats(res[use]), poly2_leave_one_out=stats(loo[use]),
               affine=stats(res_aff[use]), poly3=stats(res3[use]))
print(json.dumps(summary))
with open(os.path.join(HERE, 'gcps.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['name', 'label_ja', 'lat', 'lon', 'coord_source', 'pixel_x', 'pixel_y', 'snap', 'used', 'resid_km', 'loo_km'])
    for i, g in enumerate(G):
        w.writerow([g['name'], g['label'], g['lat'], g['lon'], g['ref'], round(float(g['px'][0]), 1), round(float(g['px'][1]), 1), g['snap'], int(use[i]), round(float(res[i]), 2), '' if np.isnan(loo[i]) else round(float(loo[i]), 2)])
# main-map extent (pixels) for warping: the mapped land area, excluding the right-hand insets and left notes
H, W = m.shape
main_poly = np.array([[3000, 1500], [8000, 1500], [8000, 5300], [9600, 5500], [11100, 6300], [11000, 8700], [11800, 9300], [11800, 11200], [12500, 12300], [12600, 14700], [11000, 14800], [9800, 15100], [7300, 14400], [7300, 12000], [6500, 11500], [6300, 8300], [6000, 7000], [6000, 5300], [3000, 5300]], float)
# output grid in EPSG:3857 at 250 m
res_m = 250.0
corner = fwd(main_poly)
X0, X1 = np.floor(corner[:, 0].min() / res_m) * res_m, np.ceil(corner[:, 0].max() / res_m) * res_m
Y0, Y1 = np.floor(corner[:, 1].min() / res_m) * res_m, np.ceil(corner[:, 1].max() / res_m) * res_m
nx, ny = int((X1 - X0) / res_m), int((Y1 - Y0) / res_m)
gx, gy = np.meshgrid(X0 + (np.arange(nx) + 0.5) * res_m, Y1 - (np.arange(ny) + 0.5) * res_m)
pp = inv(np.stack([gx.ravel(), gy.ravel()], -1)).astype(np.float32)
mapx = pp[:, 0].reshape(ny, nx); mapy = pp[:, 1].reshape(ny, nx)
# downsample source to roughly the output resolution first (1 px = 63.5 m at 1:1M) for anti-aliasing
f = 0.5
small = cv2.resize(m, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
warped = cv2.remap(small, mapx * f, mapy * f, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=255)
mask = cv2.pointPolygonTest
inside = np.zeros((H // 8 + 1, W // 8 + 1), np.uint8); cv2.fillPoly(inside, [(main_poly / 8).astype(np.int32)], 255)
mi = cv2.remap(inside, mapx / 8, mapy / 8, cv2.INTER_NEAREST, borderValue=0)
rgba = cv2.cvtColor(warped, cv2.COLOR_GRAY2BGRA); rgba[..., 3] = np.where(mi > 0, 255, 0).astype(np.uint8)
# make white transparent-ish so the layer can sit over another map: alpha = darkness
dark = 255 - warped.astype(np.int32)
rgba_ink = np.zeros_like(rgba); rgba_ink[..., 0] = 20; rgba_ink[..., 1] = 20; rgba_ink[..., 2] = 160
rgba_ink[..., 3] = np.where(mi > 0, np.clip(dark * 1.4, 0, 255), 0).astype(np.uint8)
cv2.imwrite(os.path.join(C, 'mosaic_3857.png'), rgba)
open(os.path.join(C, 'mosaic_3857.pgw'), 'w').write('\n'.join(map(str, [res_m, 0, 0, -res_m, X0 + res_m / 2, Y1 - res_m / 2])) + '\n')
open(os.path.join(C, 'mosaic_3857.prj'), 'w').write('PROJCS["WGS 84 / Pseudo-Mercator",GEOGCS["WGS 84",DATUM["WGS_1984",SPHEROID["WGS 84",6378137,298.257223563]],PRIMEM["Greenwich",0],UNIT["degree",0.0174532925199433]],PROJECTION["Mercator_1SP"],PARAMETER["central_meridian",0],PARAMETER["scale_factor",1],PARAMETER["false_easting",0],PARAMETER["false_northing",0],UNIT["metre",1],AUTHORITY["EPSG","3857"]]\n')
sc = min(1.0, 4000 / max(nx, ny))
cv2.imwrite(os.path.join(HERE, 'mosaic_3857.webp'), cv2.resize(rgba, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 80])
cv2.imwrite(os.path.join(HERE, 'mosaic_3857_ink.webp'), cv2.resize(rgba_ink, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 80])
sw = unmerc(X0, Y0); ne = unmerc(X1, Y1)
# jacobian sign check over the main polygon area (folding)
gxs, gys = np.meshgrid(np.linspace(main_poly[:, 0].min(), main_poly[:, 0].max(), 40), np.linspace(main_poly[:, 1].min(), main_poly[:, 1].max(), 40))
q = np.stack([gxs.ravel(), gys.ravel()], -1); e = 1.0
J = np.stack([(fwd(q + [e, 0]) - fwd(q)) / e, (fwd(q + [0, e]) - fwd(q)) / e], -1)
det = J[:, 0, 0] * J[:, 1, 1] - J[:, 0, 1] * J[:, 1, 0]
scale_m_per_px = np.sqrt(np.abs(det)) * math.cos(math.radians(4))
geo = dict(source='JACAR C14110770800 (25 pp, 400 ppi) stitched to cache/jp_geog_1m/mosaic.png',
           mosaic_px=[W, H], crs='EPSG:3857', model='2nd-order polynomial, mosaic pixel (x right, y down) -> EPSG:3857 metres',
           pixel_norm=dict(offset=pn[0].tolist(), scale=pn[1]), merc_norm=dict(offset=mn[0].tolist(), scale=mn[1]),
           terms='[1, x, y, x^2, xy, y^2] on normalised coordinates',
           forward_coeffs=fwd.c.tolist(), inverse_coeffs=inv.c.tolist(),
           residuals=summary, main_map_polygon_px=main_poly.tolist(),
           jacobian_positive=bool((det < 0).all() or (det > 0).all()),
           ground_m_per_mosaic_px=dict(min=round(float(scale_m_per_px.min()), 1), median=round(float(np.median(scale_m_per_px)), 1), max=round(float(scale_m_per_px.max()), 1)),
           nominal_m_per_px_at_1to1M=round(1e6 * 0.0254 / 400, 1),
           warped=dict(image='mosaic_3857.webp', ink_image='mosaic_3857_ink.webp', full='cache/jp_geog_1m/mosaic_3857.png (+.pgw/.prj)', res_m=res_m,
                       preview_scale=sc, bounds_3857=[X0, Y0, X1, Y1], bounds_wgs84=[[sw[0], sw[1]], [ne[0], ne[1]]]))
json.dump(geo, open(os.path.join(HERE, 'georef.json'), 'w'), indent=1)
print('warped', nx, ny, 'bounds', geo['warped']['bounds_wgs84'], 'scale', geo['ground_m_per_mosaic_px'], 'jac ok', geo['jacobian_positive'])
