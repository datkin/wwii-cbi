"""History checks on the traced trunk road (Slim River, 7 Jan 1942).
Measures chainage along the traced trunk road (trunk_px.json) between the printed milestones and the bridges, and compares
the sheet distances with the milestone count and the sources' figures. Writes sungkai/history_check.json.
Usage: python3 -I map/tactical/history_check.py
"""
import csv, json, os, sys
import numpy as np
from shapely.geometry import LineString, Point

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

MI = 1609.344


def main():
    t = json.load(open(os.path.join(C.CACHE, "trunk_px.json")))
    ls = LineString(t["px"])
    ch = lambda x, y: ls.project(Point(x, y)) * C.M_PER_PX  # noqa: E731
    rows = list(csv.DictReader(open(os.path.join(C.OUT, "points_read.csv"))))
    ms = {int(float(r["value"])): ch(float(r["px"]), float(r["py"])) for r in rows if r["class"] == "ms_perak"}
    br = {r["name"]: ch(float(r["px"]), float(r["py"])) for r in rows if r["layer"] == "bridges" and r["class"] == "road"}
    keys = sorted(ms)
    gaps = [(a, b, (ms[b] - ms[a]) / MI) for a, b in zip(keys[:-1], keys[1:])]
    g = np.array([x[2] for x in gaps])
    out = {"milestone_spacing_mi": {"mean": round(float(g.mean()), 3), "sd": round(float(g.std()), 3), "min": [gaps[g.argmin()][:2], round(float(g.min()), 2)],
                                     "max": [gaps[g.argmax()][:2], round(float(g.max()), 2)],
                                     "all": {f"{a}-{b}": round(d, 2) for a, b, d in gaps}},
           "ms54_84_mi": round((ms[84] - ms[54]) / MI, 2)}
    trolak = br["Trolak bridge (S Trolak)"]; slim = br["Slim River road bridge (RCB)"]

    def ms_at(c):  # chainage -> milestone number by interpolation between printed milestones
        cs = np.array([ms[k] for k in keys]); return float(np.interp(c, cs, keys))
    checks = []

    def add(name, a, b, expect, src):
        d = (b - a) / MI
        checks.append(dict(check=name, sheet_mi=round(d, 2), sheet_km=round(d * 1.609, 2), expect=expect, source=src))
    add("MS 60 -> MS 79 (penetration)", ms[60], ms[79], "about 19 miles", "Kirby; Bellers (7 Jan 1942 tank thrust)")
    add("MS 60 -> Trolak bridge (break-in)", ms[60], trolak, "6 km, 7 lines in 3 h 10 min", "JACAR 0881-0882 (sources/jacar/slimriver)")
    add("Trolak bridge -> Slim River road bridge", trolak, slim, "MS 63.5 -> 76 = 12.5 mi by milestones; JACAR sketch ~11 km",
        "Kirby Map 16; JACAR Map 3 (sources/jacar/slimriver)")
    add("Slim River road bridge -> MS 79 (tank stop)", slim, ms[79], "near MS 79 (Kirby; Bellers pp. 121-122: 155 Fd Regt); JACAR: ~3 km S of Slim",
        "Kirby; 2/1 GR history; JACAR 0885")
    add("MS 60 -> Slim River road bridge", ms[60], slim, "16 mi by milestones", "milestone count")
    out["bridges_as_ms"] = {k: round(ms_at(v), 2) for k, v in br.items()}
    out["checks"] = checks
    json.dump(out, open(os.path.join(C.OUT, "history_check.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "milestone_spacing_mi"}, indent=1))
    print("spacing", {k: v for k, v in out["milestone_spacing_mi"].items() if k != "all"})


if __name__ == "__main__":
    main()
