"""Per-sheet pipeline for the HIND 1076 mosaic: download -> neatline fit -> datum shift + warp -> check -> delete raw.

For every HIND 1076 sheet in map/sheets.csv (plus stand-ins listed in STANDINS) this
  1. downloads the 300 dpi TIFF from ANU into cache/maps/anu/ (upcoming sheets are prefetched
     with --ahead parallel downloads, so at most ahead+1 raw TIFFs are on disk at once);
  2. fits the neatline with fitframe.py            -> map/frames/<key>.json
  3. warps to EPSG:3857 at 25 m/px on the global 25 m grid (origin 0,0), clipped to the neatline,
     with the Kertau -> WGS84 datum shift (warp.py) -> cache/maps/warped/<key>_3857.tif (+ .json world file)
     A fit is accepted only if every edge fits a straight line within 3 px RMS, the face is within 2 %
     of its nominal size (inventory_bbox.FACE lists the sheets whose face is not a full degree) and
     the corners are square within 1 deg (paper shear up to ~0.4 deg occurs and is absorbed by the
     projective fit); otherwise the raw TIFF is kept and the sheet is reported as failed for review
     (set "manual": true in the frame JSON after fixing it by hand).
  4. runs towncheck.py if map/checkpoints_<sheet>.csv exists
  5. deletes the raw TIFF
and rewrites map/mosaic/sheets_fit.csv from all frame JSONs.

Resumable: sheets whose warped GeoTIFF and world file exist are skipped.
Usage:  .venv-map/bin/python map/mosaic.py [--only 3B 2E ...] [--keep-raw] [--redo]
"""
import argparse, csv, json, os, pathlib, subprocess, sys, time
import numpy as np
import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "map"))
from inventory_bbox import sheet_bbox

PY = sys.executable
RAW = ROOT / "cache/maps/anu"
WARPED = ROOT / "cache/maps/warped"
FRAMES = ROOT / "map/frames"
FITCSV = ROOT / "map/mosaic/sheets_fit.csv"
PX_M = 0.0254 / 300 * 253440  # ground metres per scan pixel at 300 dpi, 1:253,440 (21.46 m)

# Stand-ins for sheets ANU does not hold. key -> spec. The frame is fitted on the stand-in's own neatline
# (fit_bbox, in its own datum), drawn on its own projection/datum, and clipped to the missing HIND sheet's
# square (clip_wsen, expressed in the stand-in's datum so that its edge meets the Kertau-datum neighbours).
def _l509_clip():
    """2A square in Indian 1954 coordinates. E and W edges: the Kertau meridians 100 and 101 E, so they line up
    with the HIND sheets. S edge: the L509 face itself stops at 7 N (Indian 1954), which in WGS84 lies ~300 m
    north of 7 N (Kertau), the top of HIND 2E; that strip is on neither sheet and is left as a gap (no data)
    rather than filled with the L509 collar. 0.0003 deg (~33 m) inset drops the neatline."""
    from pyproj import Transformer
    k2i = Transformer.from_crs(4245, 4239, always_xy=True)  # Kertau 1968 -> Indian 1954
    w = k2i.transform(100.0, 7.5)[0]; e = k2i.transform(101.0, 7.5)[0]
    return [round(w, 6), 7.0003, round(e, 6), 8.0]


STANDINS = {
    "standin_2A_L509": dict(
        series="L509", sheet="NB 47-3", hind_square=[100, 7, 101, 8], fit_bbox=[99.5, 7.0, 101.0, 8.0],
        frame_extra=dict(proj="+proj=utm +zone=47", ellps="+a=6377276.345 +rf=300.8017", datum_epsg=4239,
                         clip_wsen=_l509_clip, series="AMS L509 (1964)"),
        note="STAND-IN for missing HIND 1076 sheet 2A: AMS Series L509 sheet NB 47-3 'Changwat Songkhla', "
             "1st edn 1964, 1:250,000, Transverse Mercator (UTM 47, Everest), Indian 1954 datum; "
             "clipped to the 2A square (100-101E, 7-8N; ~300 m datum gap along 7N). Post-war content: not a 1941 map."),
}


def key_of(series, sheet):
    for k, sp in STANDINS.items():
        if sp["series"] == series and sp["sheet"] == sheet:
            return k
    s = sheet.replace(" ", "").replace("&", "")
    return ("hind1076_" if series == "HIND 1076" else series.lower().replace(" ", "") + "_") + s.replace("-", "")


def sheets():
    rows = list(csv.DictReader(open(ROOT / "map/sheets.csv")))
    out = [r for r in rows if r["series"] == "HIND 1076" and r["tif_url"]]
    for sp in STANDINS.values():
        out += [r for r in rows if r["series"] == sp["series"] and r["sheet"] == sp["sheet"]]
    for r in out:
        r["key"] = key_of(r["series"], r["sheet"])
    return out


def download(url, dest):
    if dest.exists():
        return dest
    part = dest.with_suffix(".part")
    for attempt in range(5):
        try:
            have = part.stat().st_size if part.exists() else 0
            h = {"Range": f"bytes={have}-"} if have else {}
            with requests.get(url, stream=True, timeout=120, headers=h) as r:
                r.raise_for_status()
                mode = "ab" if have and r.status_code == 206 else "wb"
                with open(part, mode) as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            part.rename(dest)
            return dest
        except Exception as e:  # noqa: BLE001  (network hiccups: retry with Range)
            print(f"   download retry {attempt + 1}: {e}", file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"download failed: {url}")


def nominal_face(f):
    """Expected neatline width/height in scan px from the sheet-plane projection of the corner graticule."""
    from pyproj import CRS, Transformer
    c = f["corners"]
    W, N = c["NW"]["lonlat"]; E, S = c["SE"]["lonlat"]
    ell = f.get("ellps", "+a=6377304.063 +rf=300.8017")
    proj = f.get("proj") or f"+proj=poly +lat_0={S} +lon_0={(W + E) / 2}"
    t = Transformer.from_crs(CRS.from_proj4(f"+proj=longlat {ell} +no_defs"), CRS.from_proj4(f"{proj} {ell} +units=m +no_defs"),
                             always_xy=True)
    px = f.get("px_m", PX_M)
    P = {k: np.array(t.transform(*c[k]["lonlat"])) for k in c}
    w = (np.linalg.norm(P["NE"] - P["NW"]) + np.linalg.norm(P["SE"] - P["SW"])) / 2
    h = (np.linalg.norm(P["SW"] - P["NW"]) + np.linalg.norm(P["SE"] - P["NE"])) / 2
    return w / px, h / px


def fit_row(key, f):
    c = {k: np.array(v["px"]) for k, v in f["corners"].items()}
    w = (np.linalg.norm(c["NE"] - c["NW"]) + np.linalg.norm(c["SE"] - c["SW"])) / 2
    h = (np.linalg.norm(c["SW"] - c["NW"]) + np.linalg.norm(c["SE"] - c["NE"])) / 2
    nw, nh = nominal_face(f)
    rot = np.degrees(np.arctan2(*(c["NE"] - c["NW"])[::-1]))
    # skew: deviation of NW corner angle from 90 deg
    v1, v2 = c["NE"] - c["NW"], c["SW"] - c["NW"]
    skew = 90 - np.degrees(np.arccos(v1 @ v2 / np.linalg.norm(v1) / np.linalg.norm(v2)))
    e = f["edges"]
    rms = max(e[s]["rms_px"] for s in e)
    used = min(e[s]["n"] / max(e[s]["of"], 1) for s in e)
    dw, dh = 100 * (w / nw - 1), 100 * (h / nh - 1)
    flag = "ok"
    if rms > 3 or used < 0.6 or abs(dw) > 2 or abs(dh) > 2 or abs(skew) > 1.0:
        flag = "CHECK"
    return dict(key=key, sheet=f["sheet"], edge_rms_px_max=round(rms, 2), edge_rms_m_max=round(rms * PX_M, 1),
                edge_rms_px=" ".join(f"{s[0]}{e[s]['rms_px']}" for s in ("top", "bottom", "left", "right")),
                edge_used_min=round(used, 2), face_w_px=round(w, 1), face_h_px=round(h, 1),
                nominal_w_px=round(nw, 1), nominal_h_px=round(nh, 1), dW_pct=round(dw, 2), dH_pct=round(dh, 2),
                rotation_deg=round(rot, 3), skew_deg=round(skew, 3), flag=flag)


def write_fitcsv():
    rows = []
    for fj in sorted(FRAMES.glob("*.json")):
        f = json.loads(fj.read_text())
        if "corners" not in f or "edges" not in f or f.get("kind"):   # e.g. hind1035_3L12 (corner-only frame)
            continue
        r = fit_row(fj.stem, f)
        chk = FRAMES / (fj.stem + "_check.json")
        if chk.exists():
            st = json.loads(chk.read_text())["kertau"]["stats"]
            r.update(check_n_point=st["n_point"], check_rms_point_m=st["rms_point"],
                     check_n_track=st["n_track"], check_median_track_m=st["median_track_d"])
        meta = WARPED / (fj.stem + "_3857.json")
        if meta.exists():
            m = json.loads(meta.read_text())
            r.update(standin=m.get("standin", ""))
        rows.append(r)
    keys = []
    for r in rows:
        keys += [k for k in r if k not in keys]
    FITCSV.parent.mkdir(parents=True, exist_ok=True)
    with open(FITCSV, "w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        w.writerows(rows)
    return rows


def process(r, raw, keep_raw):
    key = r["key"]
    frame = FRAMES / f"{key}.json"
    label = r["sheet"]
    if frame.exists() and json.loads(frame.read_text()).get("manual"):
        fj = frame.read_text()  # hand-checked corners: keep
    else:
        sp = STANDINS.get(key, {})
        extra = ["--bbox", *map(str, sp["fit_bbox"])] if sp else []
        fj = subprocess.run([PY, str(ROOT / "map/fitframe.py"), str(raw.relative_to(ROOT)), "--sheet", label, *extra],
                            cwd=ROOT, capture_output=True, text=True, check=True).stdout
        if sp:
            f = json.loads(fj)
            f.update({k: (v() if callable(v) else v) for k, v in sp["frame_extra"].items()})
            f["px_m"] = 0.0254 / 300 * 250000
            fj = json.dumps(f, indent=1)
        frame.write_text(fj)
    fr = fit_row(key, json.loads(fj))
    if fr["flag"] != "ok" and not json.loads(fj).get("manual"):
        raise RuntimeError(f"frame fit needs review (raw kept): rms {fr['edge_rms_px']}, dW {fr['dW_pct']}%, "
                           f"dH {fr['dH_pct']}%, skew {fr['skew_deg']}")
    out = WARPED / f"{key}_3857.tif"
    meta = WARPED / f"{key}_3857.json"
    subprocess.run([PY, str(ROOT / "map/warp.py"), str(frame.relative_to(ROOT)), "--out", str(out), "--res", "25",
                    "--datum", "kertau", "--compress", "webp", "--quality", "90", "--meta", str(meta) + ".tmp"],
                   cwd=ROOT, capture_output=True, text=True, check=True)
    m = json.loads(open(str(meta) + ".tmp").read())
    m.update(key=key, series=r["series"], sheet=label, place=r["place"], date=r["date"], item_url=r["item_url"],
             frame=str(frame.relative_to(ROOT)), tif=out.name)
    if key in STANDINS:
        m["standin"] = STANDINS[key]["note"]
        m["graticule_wsen"] = STANDINS[key]["hind_square"]
    meta.write_text(json.dumps(m, indent=1))
    os.remove(str(meta) + ".tmp")
    cp = ROOT / f"map/checkpoints_{label.replace(' ', '').replace('&', '')}.csv"
    if cp.exists():
        subprocess.run([PY, str(ROOT / "map/towncheck.py"), str(frame.relative_to(ROOT)), str(cp.relative_to(ROOT)),
                        "--json", str((FRAMES / f"{key}_check.json").relative_to(ROOT))],
                       cwd=ROOT, capture_output=True, text=True, check=True)
    if not keep_raw:
        raw.unlink()
    return fr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--keep-raw", action="store_true")
    ap.add_argument("--ahead", type=int, default=3, help="parallel downloads ahead of processing")
    ap.add_argument("--redo", action="store_true", help="re-warp even if the output exists (re-downloads)")
    a = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True); WARPED.mkdir(parents=True, exist_ok=True)
    allr = sheets()
    if a.only:
        allr = [r for r in allr if r["sheet"].replace(" ", "").replace("&", "") in a.only or r["key"] in a.only]
    todo = [r for r in allr if a.redo or not ((WARPED / f"{r['key']}_3857.tif").exists()
                                             and (WARPED / f"{r['key']}_3857.json").exists())]
    print(f"{len(allr)} sheets, {len(allr) - len(todo)} already warped, {len(todo)} to do", flush=True)
    t0 = time.time(); failed = []
    # downloads are rate-limited per connection (~0.6 MB/s), so fetch a few sheets ahead in parallel;
    # at most AHEAD+1 raw TIFFs (~125 MB each) are on disk at any time
    from concurrent.futures import ThreadPoolExecutor
    pool = ThreadPoolExecutor(a.ahead)
    futs = {}

    def want(j):
        if j < len(todo) and todo[j]["key"] not in futs:
            r_ = todo[j]
            futs[r_["key"]] = pool.submit(download, r_["tif_url"], RAW / f"{r_['key']}.tif")

    for j in range(a.ahead):
        want(j)
    for i, r in enumerate(todo):
        want(i)
        try:
            raw = futs.pop(r["key"]).result()
        except Exception as e:  # noqa: BLE001
            raw = e
        want(i + a.ahead)
        ts = time.time()
        try:
            if isinstance(raw, Exception):
                raise raw
            fr = process(r, raw, a.keep_raw)
            msg = (f"edge rms max {fr['edge_rms_px_max']} px ({fr['edge_rms_m_max']} m), face dW {fr['dW_pct']}% "
                   f"dH {fr['dH_pct']}%, skew {fr['skew_deg']} deg [{fr['flag']}]")
        except Exception as e:  # noqa: BLE001
            failed.append(r["key"]); msg = f"FAILED: {e}"
            if hasattr(e, "stderr") and e.stderr:
                msg += "\n" + e.stderr[-1500:]
        done = i + 1
        el = time.time() - t0
        eta = el / done * (len(todo) - done)
        print(f"[{done}/{len(todo)}] {r['key']} ({r['place']}) {time.time() - ts:.0f}s  {msg}  "
              f"| elapsed {el / 60:.1f} min, ETA {eta / 60:.1f} min", flush=True)
    write_fitcsv()
    print("failed:", failed or "none", flush=True)


if __name__ == "__main__":
    main()
