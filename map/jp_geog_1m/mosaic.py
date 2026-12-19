"""Global least-squares placement of the 24 tiles from pairs.json (similarity per tile), then
render cache/jp_geog_1m/mosaic.png (full res, 400 ppi) choosing per pixel the tile whose edge is furthest.
python3 -I mosaic.py"""
import cv2, numpy as np, json, os
cv2.setNumThreads(4)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, 'cache/jp_geog_1m')
HERE = os.path.dirname(os.path.abspath(__file__))
S = 0.25; W, H = 6617, 4680; FOOT = 0.075; MINN = 150
pairs = json.load(open(os.path.join(C, 'pairs.json')))
w, h = W * S, H * S
grid = [(x, y) for x in np.linspace(0, w, 7) for y in np.linspace(0, h * (1 - FOOT), 6)]
rows, rhs, wts, used = [], [], [], []
# unknowns per tile k (0..23): a,b,tx,ty ; X = a x - b y + tx ; Y = b x + a y + ty
def coef(k, x, y, sign):
    r1 = np.zeros(96); r2 = np.zeros(96)
    r1[4*k:4*k+4] = [x, -y, 1, 0]; r2[4*k:4*k+4] = [y, x, 0, 1]
    return r1 * sign, r2 * sign
for key, v in pairs.items():
    a, b = map(int, key.split('-')); n = v['n']
    if n < MINN: continue
    M = np.array(v['M'])
    pts = [(x, y) for x, y in grid]
    q = [M @ [x, y, 1] for x, y in pts]
    sel = [(p, qq) for p, qq in zip(pts, q) if 0 <= qq[0] <= w and 0 <= qq[1] <= h * (1 - FOOT)]
    if len(sel) < 3: continue
    used.append((a, b, n))
    wt = np.sqrt(n)
    for p, qq in sel:
        ra1, ra2 = coef(a - 1, p[0], p[1], 1); rb1, rb2 = coef(b - 1, qq[0], qq[1], -1)
        rows += [ra1 + rb1, ra2 + rb2]; rhs += [0, 0]; wts += [wt, wt]
# anchor tile 1 = identity
for i, val in enumerate([1, 0, 0, 0]):
    r = np.zeros(96); r[i] = 1; rows.append(r); rhs.append(val); wts.append(1e4)
A = np.array(rows) * np.array(wts)[:, None]; B = np.array(rhs) * np.array(wts)
X, *_ = np.linalg.lstsq(A, B, rcond=None)
T = X.reshape(24, 4)
# residuals per pair (working px -> full px)
res = []
for a, b, n in used:
    M = np.array(pairs['%d-%d' % (a, b)]['M'])
    e = []
    for x, y in grid:
        qq = M @ [x, y, 1]
        if not (0 <= qq[0] <= w and 0 <= qq[1] <= h * (1 - FOOT)): continue
        A1 = T[a-1]; B1 = T[b-1]
        pa = (A1[0]*x - A1[1]*y + A1[2], A1[1]*x + A1[0]*y + A1[3])
        pb = (B1[0]*qq[0] - B1[1]*qq[1] + B1[2], B1[1]*qq[0] + B1[0]*qq[1] + B1[3])
        e.append(np.hypot(pa[0]-pb[0], pa[1]-pb[1]) / S)
    res.append((a, b, n, float(np.mean(e)), float(np.max(e))))
# full-res affine per tile
full = []
for k in range(24):
    a, b, tx, ty = T[k]
    full.append(np.array([[a, -b, tx / S], [b, a, ty / S]]))
corners = np.array([[0, 0, 1], [W, 0, 1], [0, H * (1 - FOOT), 1], [W, H * (1 - FOOT), 1]]).T
allc = np.hstack([M @ corners for M in full])
x0, y0 = np.floor(allc.min(1)); x1, y1 = np.ceil(allc.max(1))
MW, MH = int(x1 - x0), int(y1 - y0)
for M in full: M[0, 2] -= x0; M[1, 2] -= y0
print('mosaic', MW, MH)
mos = np.full((MH, MW), 255, np.uint8); best = np.zeros((MH, MW), np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
for k in range(24):
    im = cv2.imread(os.path.join(C, 'pages/p-%03d.png' % (k + 1)), cv2.IMREAD_GRAYSCALE)
    hv = H * (1 - FOOT)
    wgt = np.minimum.reduce([xx, W - xx, yy, hv - yy]).clip(0, None)
    M = full[k]
    c = M @ corners; bx0, by0 = np.floor(c.min(1)).astype(int); bx1, by1 = np.ceil(c.max(1)).astype(int)
    bx0, by0 = max(bx0, 0), max(by0, 0); bx1, by1 = min(bx1, MW), min(by1, MH)
    Ml = M.copy(); Ml[0, 2] -= bx0; Ml[1, 2] -= by0
    sz = (bx1 - bx0, by1 - by0)
    wi = cv2.warpAffine(im, Ml, sz, flags=cv2.INTER_LINEAR, borderValue=255)
    ww = cv2.warpAffine(wgt, Ml, sz, flags=cv2.INTER_NEAREST, borderValue=0)
    sub = best[by0:by1, bx0:bx1]; m = ww > sub
    mos[by0:by1, bx0:bx1][m] = wi[m]; sub[m] = ww[m]
    print('tile', k + 1, flush=True)
cv2.imwrite(os.path.join(C, 'mosaic.png'), mos)
sc = 4000 / max(MW, MH)
prev = cv2.resize(mos, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
cv2.imwrite(os.path.join(HERE, 'mosaic_preview.jpg'), prev, [cv2.IMWRITE_JPEG_QUALITY, 80])
json.dump(dict(mosaic_px=[MW, MH], preview_px=[prev.shape[1], prev.shape[0]], preview_scale=sc,
               tiles={str(k + 1): full[k].round(5).tolist() for k in range(24)},
               pair_residuals_px=[dict(a=a, b=b, n=n, mean=round(m1, 1), max=round(m2, 1)) for a, b, n, m1, m2 in res]),
          open(os.path.join(C, 'layout.json'), 'w'), indent=1)
r = np.array([x[3] for x in res]); print('pairs', len(res), 'mean resid px %.1f max-of-mean %.1f' % (r.mean(), r.max()))
for x in sorted(res, key=lambda x: -x[3])[:6]: print(x)
