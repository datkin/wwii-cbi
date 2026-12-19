#!/usr/bin/env python3
"""Build map/geodata/regions_1941.geojson: 1941 political units of Malaya (+ southern Siam) from Natural Earth 10m admin-1.

Source: Natural Earth ne_10m_admin_1_states_provinces (public domain), nvkelso/natural-earth-vector. The polygons are MODERN
boundaries, adjusted below to 1941 where they differ. Clipped to lon 99-105, lat 0.8-8, coordinates rounded to 4 dp.
  python3 map/geodata/build_regions_1941.py [--src ne_admin1.geojson]   # downloads if --src is absent
Thai provinces kept: Songkhla, Pattani, plus any province that contains a places.csv point (read from map/campaign/places.csv).
"""
import argparse, csv, json, os, sys, urllib.request
from shapely.geometry import shape, box, mapping
from shapely.ops import unary_union
from shapely.strtree import STRtree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_1_states_provinces.geojson"
SRC = "Natural Earth 10m admin-1 (public domain), nvkelso/natural-earth-vector; modern boundaries adjusted to 1941"
CLIP = box(99, 0.8, 105, 8)

# NE name -> (id, name, kind, parent, note)
STATES = {
    "Perlis": ("perlis", "Perlis", "state", "malaya", "Unfederated Malay State (Kedah-Perlis boundary as modern)."),
    "Kedah": ("kedah", "Kedah", "state", "malaya", "Unfederated Malay State; includes Langkawi. Modern boundary."),
    "Kelantan": ("kelantan", "Kelantan", "state", "malaya", "Unfederated Malay State."),
    "Terengganu": ("trengganu", "Trengganu", "state", "malaya", "Unfederated Malay State (1941 spelling Trengganu)."),
    "Perak": ("perak", "Perak", "state", "malaya", "FMS. Includes the Dindings (Lumut, Pangkor), which were Straits Settlements until 1935, and Belum in the north."),
    "Pahang": ("pahang", "Pahang", "state", "malaya", "FMS. Includes Tioman and the east-coast islands."),
    "Selangor": ("selangor", "Selangor", "state", "malaya", "FMS. Kuala Lumpur (modern Federal Territory, 1974) and Putrajaya (2001) are merged back into Selangor; KL was Selangor's capital and the FMS capital."),
    "Negeri Sembilan": ("negri_sembilan", "Negri Sembilan", "state", "malaya", "FMS (1941 spelling Negri Sembilan)."),
    "Johor": ("johore", "Johore", "state", "malaya", "Unfederated Malay State (1941 spelling Johore)."),
}
SETTLEMENTS = {
    "Pulau Pinang": ("penang", "Penang (with Province Wellesley)", "settlement", "straits_settlements",
                     "Straits Settlements: Penang island plus Province Wellesley on the mainland (modern Pulau Pinang state = same extent). One feature; Province Wellesley is not split out."),
    "Melaka": ("malacca_settlement", "Malacca", "settlement", "straits_settlements",
               "Straits Settlements. Id is malacca_settlement because places.csv `malacca` is the town."),
}
THAI = {"Songkhla": ("songkhla", "Songkhla (Singora)", "province"), "Pattani": ("pattani", "Pattani (Patani)", "province")}
SINGAPORE = ("singapore_island", "Singapore island (with offshore islands)", "settlement", "straits_settlements",
             "Straits Settlements. Union of the five modern Singapore districts in Natural Earth (incl. Tekong, Ubin, Brani, Blakang Mati). Reclaimed land is not removed, so the coast is the modern one.")
NOTE_COASTS = " Natural Earth coastlines are generalised; points up to ~5 km offshore are snapped by build_place_parents.py."


def feat(id_, name, kind, parent, geom, note):
    return {"type": "Feature", "properties": dict(id=id_, name=name, kind=kind, parent=parent, source=SRC, note=note),
            "geometry": mapping(geom)}


def rnd(g):
    from shapely import set_precision
    return set_precision(g, 0.0001)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--src"); a = ap.parse_args()
    path = a.src
    if not path:
        path = os.path.join(ROOT, "cache", "natural_earth_admin1.geojson")
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            urllib.request.urlretrieve(URL, path)
    ne = json.load(open(path))
    by = {}
    for f in ne["features"]:
        g = shape(f["geometry"])
        if g.intersects(CLIP):
            p = f["properties"]
            by.setdefault((p.get("admin") or "", p["name"]), []).append(g.intersection(CLIP))
    G = lambda adm, n: unary_union(by[(adm, n)])
    feats, malaya = [], []
    for n, (i, nm, k, par, note) in STATES.items():
        parts = [G("Malaysia", n)]
        if n == "Selangor":
            parts += [G("Malaysia", "Kuala Lumpur"), G("Malaysia", "Putrajaya")]
        g = unary_union(parts); malaya.append(g)
        feats.append(feat(i, nm, k, par, rnd(g), note + NOTE_COASTS))
    for n, (i, nm, k, par, note) in SETTLEMENTS.items():
        g = G("Malaysia", n); malaya.append(g)
        feats.append(feat(i, nm, k, par, rnd(g), note + NOTE_COASTS))
    sg = unary_union([unary_union(v) for (adm, n), v in by.items() if adm == "Singapore"])
    malaya.append(sg)
    feats.append(feat(*SINGAPORE[:4], rnd(sg), SINGAPORE[4]))
    # Thai provinces
    pts = []
    for r in csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "places.csv"))):
        if r["lat"] and r["lon"]:
            pts.append((float(r["lon"]), float(r["lat"])))
    from shapely.geometry import Point
    thai_names = {n for (adm, n) in by if adm == "Thailand"}
    keep = set(THAI)
    for n in thai_names:
        g = G("Thailand", n)
        if any(g.contains(Point(x, y)) for x, y in pts if 99 <= x <= 105 and 0.8 <= y <= 8):
            keep.add(n)
    siam = []
    for n in sorted(keep):
        g = G("Thailand", n); siam.append(g)
        i, nm, k = THAI.get(n, (n.lower().replace(" ", "_"), n, "province"))
        note = ("Siam (Thailand) in 1941; the Japanese landed at Singora (Songkhla) and Patani on 8 Dec 1941." if n in THAI
                else "Siam in 1941; kept because a gazetteer place falls inside it.") + " Modern province boundary (Yala, Satun, Narathiwat etc. were already provinces; Satun was under Kedah's suzerainty until 1909)."
        feats.append(feat(i, nm, k, "siam_south", rnd(g), note))
    feats.append(feat("malaya", "Malaya (British Malaya)", "country", "", rnd(unary_union(malaya)),
                      "Union of the Malay states and the three Straits Settlements parts; Thai provinces excluded. Straits Settlements parent id is straits_settlements (no polygon; union of penang, malacca_settlement, singapore_island)."))
    feats.append(feat("siam_south", "Southern Siam (Thai provinces in the study box)", "country", "",
                      rnd(unary_union(siam)), "Union of the kept Thai provinces only (clipped to the study box lon 99-105, lat 0.8-8)."))
    feats.append(feat("straits_settlements", "Straits Settlements (1941 parts)", "country", "malaya",
                      rnd(unary_union([shape(f["geometry"]) for f in feats if f["properties"]["parent"] == "straits_settlements"])),
                      "Penang with Province Wellesley, Malacca, Singapore island. Labuan (SS until 1946, outside the study box) and the Dindings (ceded to Perak 1935) are not included."))
    out = os.path.join(HERE, "regions_1941.geojson")
    json.dump({"type": "FeatureCollection", "features": feats}, open(out, "w"), separators=(",", ":"))
    print(out, os.path.getsize(out) // 1024, "KB;", ", ".join(f["properties"]["id"] for f in feats))


if __name__ == "__main__":
    main()
