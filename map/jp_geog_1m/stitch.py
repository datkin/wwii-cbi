"""Pairwise SIFT+RANSAC similarity transforms between neighbouring tiles of the JACAR 4x6 split shot,
then a global least-squares placement. Usage: python3 -I stitch.py [pairs|mosaic]"""
import cv2, numpy as np, json, sys, os, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PG = os.path.join(ROOT, 'cache/jp_geog_1m/pages')
OUT = os.path.join(ROOT, 'cache/jp_geog_1m')
S = 0.25  # working scale for matching
FOOT = 0.075  # bottom fraction masked (JACAR footer)

def load(i, s=S):
    im = cv2.imread(os.path.join(PG, 'p-%03d.png' % i), cv2.IMREAD_GRAYSCALE)
    if s != 1: im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    return im

def feats(im):
    m = np.full(im.shape, 255, np.uint8); m[int(im.shape[0]*(1-FOOT)):, :] = 0
    m[:int(im.shape[0]*0.02), :] = 0
    sift = cv2.SIFT_create(nfeatures=20000)
    return sift.detectAndCompute(cv2.GaussianBlur(im, (3, 3), 0), m)

def match(fa, fb):
    ka, da = fa; kb, db = fb
    bf = cv2.BFMatcher(cv2.NORM_L2)
    ms = bf.knnMatch(da, db, k=2)
    good = [m for m, n in ms if m.distance < 0.75 * n.distance]
    if len(good) < 8: return None, 0
    pa = np.float32([ka[m.queryIdx].pt for m in good]); pb = np.float32([kb[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=3.0, maxIters=5000)
    if M is None: return None, 0
    return M, int(inl.sum())

def tile(r, c): return r * 4 + c + 1  # page index p-001 = tile 1

if __name__ == '__main__':
    F = {}
    for i in range(1, 25): F[i] = feats(load(i))
    res = {}
    for r in range(6):
        for c in range(4):
            a = tile(r, c)
            nb = []
            if c < 3: nb.append(tile(r, c+1))
            if r < 5: nb.append(tile(r+1, c))
            if c < 3 and r < 5: nb.append(tile(r+1, c+1))
            if c > 0 and r < 5: nb.append(tile(r+1, c-1))
            for b in nb:
                M, n = match(F[a], F[b])
                if M is None: print(a, b, 'none'); continue
                sc = np.hypot(M[0, 0], M[1, 0]); rot = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
                print(a, b, n, 'scale %.3f rot %.2f t %.0f %.0f' % (sc, rot, M[0, 2], M[1, 2]))
                res['%d-%d' % (a, b)] = dict(M=M.tolist(), n=n)
    json.dump(res, open(os.path.join(OUT, 'pairs.json'), 'w'), indent=1)
