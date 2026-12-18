#!/usr/bin/env python3
"""Clip Natural Earth 10m layers (cache/ne/, from github.com/nvkelso/natural-earth-vector) to the theatre and write
map/viewer/basemap.json: a light modern reference for the viewer, which cannot load OSM tiles inside a claude.ai artifact.
Natural Earth 10m is coarse (roads and railways are generalised, ~hundreds of m), so it is a visual reference only;
the residual checks use the surveyed points, not this layer."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
W, S, E, N = 99.5, 0.9, 104.6, 7.6

def inside(c): return W <= c[0] <= E and S <= c[1] <= N

def clip_lines(geom):
    """Keep runs of vertices inside the box (cheap clip; fine for a reference layer)."""
    lines = geom["coordinates"] if geom["type"] == "MultiLineString" else [geom["coordinates"]]
    out = []
    for ln in lines:
        run = []
        for c in ln:
            if inside(c): run.append([round(c[1], 4), round(c[0], 4)])
            else:
                if len(run) > 1: out.append(run)
                run = []
        if len(run) > 1: out.append(run)
    return out

res = {}
for key, f, filt in [("coast", "ne_10m_coastline", None), ("rivers", "ne_10m_rivers_lake_centerlines", None),
                     ("roads", "ne_10m_roads", lambda p: p.get("type") in ("Major Highway", "Secondary Highway", "Road")),
                     ("rail", "ne_10m_railroads", None)]:
    d = json.load(open(ROOT / f"cache/ne/{f}.geojson"))
    res[key] = [run for ft in d["features"] if ft["geometry"] and (filt is None or filt(ft["properties"]))
                for run in clip_lines(ft["geometry"])]
d = json.load(open(ROOT / "cache/ne/ne_10m_populated_places_simple.geojson"))
res["towns"] = [[round(ft["geometry"]["coordinates"][1], 4), round(ft["geometry"]["coordinates"][0], 4), ft["properties"]["name"]]
                for ft in d["features"] if inside(ft["geometry"]["coordinates"])]
out = ROOT / "map/viewer/basemap.json"
out.write_text(json.dumps(res, separators=(",", ":")))
print({k: len(v) for k, v in res.items()}, f"{out.stat().st_size/1e3:.0f} kB")
