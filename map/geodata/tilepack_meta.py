"""Add display metadata (label, attribution, legend) to the packed tilepack.json files.

map/pack_tiles.py keeps only format, tile_size, bounds_wgs84, zmin, zmax, bundles and index; viewers ignore
unknown keys, so the extra fields are safe.

Usage: .venv-geo/bin/python -I map/geodata/tilepack_meta.py
"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import OUT
from landcover import CLASSES
from hillshade import SHADOW_RGB, SHADOW_A

META = {
    "hillshade": dict(
        label="Relief shading (modern DEM)",
        modern=True,
        note="Shadow-only hillshade: one ink colour %s, alpha up to %.2f; flat ground and sea transparent. "
             "Light from the NW (315/270/0 deg blend, 45 deg altitude); vertical exaggeration grows at low zoom." % (list(SHADOW_RGB), SHADOW_A),
        attribution="Relief: Copernicus DEM GLO-30 &copy; DLR e.V. 2010-2014 and &copy; Airbus Defence and Space GmbH 2014-2018, "
                    "provided under COPERNICUS by the European Union and ESA"),
    "landcover": dict(
        label="MODERN land cover (ESA WorldCover 2021) - not 1941",
        modern=True,
        note="Plurality class per ~280 m cell (1/400 deg) from the 10 m map. Rubber and oil palm estates are 'tree cover'.",
        attribution="Land cover: &copy; ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021), CC BY 4.0",
        legend=[dict(code=c, label=lab, color="#%02x%02x%02x" % rgb, worldcover=src) for c, (lab, src, rgb) in CLASSES.items()]),
}


def main():
    for name, extra in META.items():
        p = OUT / name / "tilepack.json"
        t = json.loads(p.read_text())
        t.update(extra)
        p.write_text(json.dumps(t, separators=(",", ":")))
        print(p, t["zmin"], t["zmax"], len(t["index"]), "tiles", sum(b["bytes"] for b in t["bundles"]), "bytes")


if __name__ == "__main__":
    main()
