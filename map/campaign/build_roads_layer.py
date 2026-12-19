"""roads.json (trace_roads.py output) -> roads_layer.json, the light display / routing copy read by index.html.

Each road is split into parts by kind (road / rail / straight, from trace_roads.py "parts"; older outputs
without parts are one road part), classed by the road's "cls" in roads_waypoints.json (trunk / main / minor /
rail; default main), simplified to ~40 m and rounded to 5 decimals.
usage: python3 map/campaign/build_roads_layer.py [roads.json] [roads_waypoints.json] [out]
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def simplify(pts, tol_m):
    """Douglas-Peucker in a local metric frame (as trace_roads.simplify; repeated here so this needs no scipy)."""
    if len(pts) < 3:
        return pts
    lat0 = math.radians(pts[0][0])
    xy = [(lo * 111320 * math.cos(lat0), la * 110540) for la, lo in pts]
    keep, stack = {0, len(pts) - 1}, [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        (x1, y1), (x2, y2) = xy[i], xy[j]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for k in range(i + 1, j):
            d = abs(dy * (xy[k][0] - x1) - dx * (xy[k][1] - y1)) / L
            if d > best:
                best, bi = d, k
        if best > tol_m:
            keep.add(bi); stack += [(i, bi), (bi, j)]
    return [pts[k] for k in sorted(keep)]


def main():
    a = sys.argv[1:] + [None] * 3
    roads = json.load(open(a[0] or os.path.join(HERE, "roads.json")))
    spec = json.load(open(a[1] or os.path.join(HERE, "roads_waypoints.json")))
    out = a[2] or os.path.join(HERE, "roads_layer.json")
    lines = []
    for rid, r in roads.items():
        cls = spec.get(rid, {}).get("cls", "main")
        parts = r.get("parts") or [{"kind": "road", "line": r["line"]}]
        for p in parts:
            c = "rail" if p["kind"] == "rail" else "straight" if p["kind"] == "straight" else cls
            ln = simplify([tuple(x) for x in p["line"]], 40.0)
            lines.append({"id": rid, "cls": c, "line": [[round(x, 5), round(y, 5)] for x, y in ln]})
    json.dump({"doc": "Traced roads and railways (HIND 1076); see map/campaign/README.md. cls: trunk|main|minor|rail|straight.",
               "names": {k: v.get("desc", "") for k, v in roads.items()}, "lines": lines}, open(out, "w"), separators=(",", ":"))
    print(len(lines), "parts ->", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
