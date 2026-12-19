"""D8 flow routing on the ~90 m Copernicus DEM by Priority-Flood (Barnes et al. 2014), compiled with numba.

The flood starts from every land cell that touches the sea (or the grid edge) and grows inland, always
expanding from the lowest cell reached so far (ties first-in first-out). Each newly reached cell drains to
the cell it was reached from. On slopes that is the lowest neighbour (ordinary D8); in pits and on the flat,
flattened water surfaces of the big rivers it drains towards the spill point, so every land cell reaches the
sea and nothing needs filling. (pysheds' fill/resolve_flats left the lower Perak, Bernam and Muar as pits.)
The flood order is a topological order, so accumulation is one reverse pass, weighted by cell area (km2).

Inputs : cache/geodata/work/dem90.tif, sea90.tif (dem.py)
Outputs: cache/geodata/work/flow.npz  fdir int16 (dirmap 64=N,128=NE,1=E,2=SE,4=S,8=SW,16=W,32=NW; 0 = sea or
         drains off the grid edge), acc float32 (upstream area, km2, including the cell), transform

Usage: .venv-geo/bin/python -I map/geodata/flow.py   (about 1 min, ~3 GB RAM)
"""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import rasterio
from numba import njit
from common import WORK

DR = np.array([-1, -1, 0, 1, 1, 1, 0, -1], np.int64)
DC = np.array([0, 1, 1, 1, 0, -1, -1, -1], np.int64)
CODE = np.array([64, 128, 1, 2, 4, 8, 16, 32], np.int16)


@njit(cache=False)
def _push(he, hs, hi, n, e, s, i):
    k = n
    he[k] = e; hs[k] = s; hi[k] = i
    while k > 0:
        p = (k - 1) >> 1
        if he[p] < he[k] or (he[p] == he[k] and hs[p] < hs[k]):
            break
        he[p], he[k] = he[k], he[p]; hs[p], hs[k] = hs[k], hs[p]; hi[p], hi[k] = hi[k], hi[p]
        k = p
    return n + 1


@njit(cache=False)
def _pop(he, hs, hi, n):
    top_e, top_i = he[0], hi[0]
    n -= 1
    he[0] = he[n]; hs[0] = hs[n]; hi[0] = hi[n]
    k = 0
    while True:
        l = 2 * k + 1; r = l + 1; m = k
        if l < n and (he[l] < he[m] or (he[l] == he[m] and hs[l] < hs[m])):
            m = l
        if r < n and (he[r] < he[m] or (he[r] == he[m] and hs[r] < hs[m])):
            m = r
        if m == k:
            break
        he[m], he[k] = he[k], he[m]; hs[m], hs[k] = hs[k], hs[m]; hi[m], hi[k] = hi[k], hi[m]
        k = m
    return top_e, top_i, n


@njit(cache=False)
def flood(z, land, DR, DC, CODE):
    H, W = z.shape
    N = H * W
    he = np.empty(N, np.float64); hs = np.empty(N, np.int64); hi = np.empty(N, np.int64)
    rec = np.full(N, -1, np.int64)        # receiver cell, -1 = outlet
    fdir = np.zeros((H, W), np.int16)
    seen = np.zeros((H, W), np.bool_)
    order = np.empty(N, np.int64)
    n = 0; seq = 0; no = 0
    for r in range(H):                    # seeds: land cells touching sea or the edge
        for c in range(W):
            if not land[r, c]:
                continue
            best = -1
            for k in range(8):
                rr = r + DR[k]; cc = c + DC[k]
                if rr < 0 or rr >= H or cc < 0 or cc >= W:
                    if best < 0:
                        best = 8
                elif not land[rr, cc]:
                    if best < 0 or best == 8 or (k % 2 == 0 and best % 2 == 1):
                        best = k              # prefer an orthogonal sea neighbour
            if best >= 0:
                seen[r, c] = True
                if best < 8:
                    fdir[r, c] = CODE[best]
                n = _push(he, hs, hi, n, z[r, c], seq, r * W + c); seq += 1
    while n > 0:
        e, i, n = _pop(he, hs, hi, n)
        order[no] = i; no += 1
        r = i // W; c = i % W
        for k in range(8):
            rr = r + DR[k]; cc = c + DC[k]
            if rr < 0 or rr >= H or cc < 0 or cc >= W or seen[rr, cc] or not land[rr, cc]:
                continue
            seen[rr, cc] = True
            fdir[rr, cc] = CODE[(k + 4) % 8]  # neighbour drains back towards (r, c)
            rec[rr * W + cc] = i
            ne = z[rr, cc]
            n = _push(he, hs, hi, n, ne if ne > e else e, seq, rr * W + cc); seq += 1
    return fdir, rec, order[:no]


@njit(cache=False)
def accumulate(rec, order, w):
    acc = w.copy()
    for j in range(len(order) - 1, -1, -1):
        i = order[j]
        if rec[i] >= 0:
            acc[rec[i]] += acc[i]
    return acc


def main():
    t0 = time.time()
    with rasterio.open(WORK / "dem90.tif") as s:
        dem = s.read(1).astype(np.float64); tr = s.transform
    with rasterio.open(WORK / "sea90.tif") as s:
        sea = s.read(1).astype(bool)
    land = ~sea & (dem > -9000)
    fdir, rec, order = flood(dem, land, DR, DC, CODE)
    print("flood", len(order), "land cells", round(time.time() - t0), "s", flush=True)
    H, W = dem.shape
    lat = tr.f + (np.arange(H) + 0.5) * tr.e
    cell = (abs(tr.e) * 111.32) * (tr.a * 111.32 * np.cos(np.radians(lat)))   # km2 per row
    w = np.where(land, cell[:, None], 0.0).ravel()
    acc = accumulate(rec, order, w).reshape(H, W).astype(np.float32)
    np.savez_compressed(WORK / "flow.npz", fdir=fdir, acc=acc, transform=np.array(tr)[:6])
    print("max acc km2", float(acc.max()), "land km2", round(float(w.sum())), round(time.time() - t0), "s")


if __name__ == "__main__":
    main()
