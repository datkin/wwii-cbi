#!/usr/bin/env bash
# Rebuild every map/geodata output from cache/geodata (run fetch.sh first). About 10 minutes on 4 cores.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
PY="$ROOT/.venv-geo/bin/python -I"
W=cache/geodata/work
$PY map/geodata/dem.py                      # dem30.tif, dem90.tif, sea90.tif
$PY map/geodata/flow.py                     # flow.npz (Priority-Flood D8 + accumulation)
$PY map/geodata/rivers.py                   # map/geodata/rivers.geojson
$PY map/geodata/contours.py                 # map/geodata/contours.geojson
rm -rf $W/hillshade_tiles $W/landcover_tiles
$PY map/geodata/hillshade.py                # $W/hillshade_tiles z6-11
$PY map/geodata/landcover.py                # $W/landcover_400.tif, $W/landcover_tiles z6-10
rm -rf map/geodata/hillshade map/geodata/landcover
$PY map/pack_tiles.py $W/hillshade_tiles map/geodata/hillshade --groups 6-10 11 --quality 45 --alpha-quality 35
$PY map/pack_tiles.py $W/landcover_tiles map/geodata/landcover --groups 6-10 --lossless
$PY map/geodata/tilepack_meta.py            # adds label / legend / attribution to the two tilepack.json files
du -sh map/geodata/hillshade map/geodata/landcover map/geodata/*.geojson
