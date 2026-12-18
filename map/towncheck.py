"""Accuracy check of a georeferenced sheet against points with known WGS84 coordinates.

Check points (map/checkpoints_<sheet>.csv) hold a manual pixel pick of the feature on the scan
(pick uncertainty ~ +/-3 px = +/-65 m at 21.5 m/px). kind=point: full 2-D residual.
kind=track: railway station whose along-track position is ambiguous on the sheet; only the
residual component across the track is meaningful, so the pick is the track point nearest to the
predicted position and the residual is the component across the track (track pixel direction tx, ty in the CSV).

Usage: python map/towncheck.py map/frames/hind1076_3B.json map/checkpoints_3B.csv [--json out.json]
"""
import argparse, csv, json, os, sys
import numpy as np
from pyproj import Geod

sys.path.insert(0, os.path.dirname(__file__))
from georef import Sheet, load

G = Geod(ellps="WGS84")


def run(frame, rows, datum, shift=(0, 0)):
    sh = load(frame, datum, shift)
    out = []
    for r in rows:
        lon, lat = sh.px_to_wgs(float(r["px"]), float(r["py"]))
        lon, lat = float(lon), float(lat)
        tlon, tlat = float(r["lon"]), float(r["lat"])
        az, _, d = G.inv(tlon, tlat, lon, lat)
        de, dn = d * np.sin(np.radians(az)), d * np.cos(np.radians(az))
        if r["kind"] == "track":  # keep only the component across the track (pixel y points ~south)
            te, tn = float(r["tx"]), -float(r["ty"]); L = np.hypot(te, tn)
            ne, nn = tn / L, -te / L
            c = de * ne + dn * nn
            de, dn, d = c * ne, c * nn, abs(c)
        out.append(dict(name=r["name"], kind=r["kind"], true=[tlat, tlon], map=[lat, lon],
                        de=round(de, 1), dn=round(dn, 1), d=round(d, 1),
                        used="excluded" not in r["note"]))
    return out


def stats(res):
    pts = [r for r in res if r["kind"] == "point" and r["used"]]
    trk = [r for r in res if r["kind"] == "track" and r["used"]]
    de = np.array([r["de"] for r in pts]); dn = np.array([r["dn"] for r in pts])
    return dict(n_point=len(pts), mean_de=round(de.mean(), 1), mean_dn=round(dn.mean(), 1),
                rms_point=round(float(np.sqrt((de ** 2 + dn ** 2).mean())), 1),
                rms_point_after_mean_removed=round(float(np.sqrt(((de - de.mean()) ** 2 + (dn - dn.mean()) ** 2).mean())), 1),
                max_point=round(float(np.hypot(de, dn).max()), 1),
                n_track=len(trk), median_track_d=round(float(np.median([r["d"] for r in trk])), 1) if trk else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame"); ap.add_argument("points"); ap.add_argument("--json")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.points)))
    report = {}
    grid = json.load(open(a.frame)).get("kind") == "malay_grid_poly2"
    for datum in (("kertau",) if grid else ("none", "kertau")):
        res = run(a.frame, rows, datum)
        report[datum] = dict(stats=stats(res), points=res)
        print(f"\n== datum={datum}: sheet graticule treated as {'WGS84' if datum == 'none' else 'Kertau 1968 (EPSG:4245)'}")
        for r in res:
            print(f"  {r['name'][:34]:34s} {r['kind']:5s} dE {r['de']:7.0f} m  dN {r['dn']:7.0f} m  |d| {r['d']:5.0f} m"
                  + ("" if r["used"] else "  (excluded)"))
        print("  stats:", report[datum]["stats"])
    if a.json:
        json.dump(report, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
