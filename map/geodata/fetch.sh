#!/usr/bin/env bash
# Download the raw inputs for map/geodata into cache/geodata/<dataset>/ (one directory per dataset; cache/ is gitignored).
# About 0.9 GB of DEM tiles, 165 MB of WorldCover and 30 MB of Natural Earth. Re-running skips files already present.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
C="$ROOT/cache/geodata"
mkdir -p "$C/dem30" "$C/worldcover" "$C/ne"

# Copernicus DEM GLO-30 (AWS Open Data, s3://copernicus-dem-30m): 1x1 deg COGs, N01-N07 x E099-E104 (ocean tiles do not exist)
cd "$C/dem30"
curl -sS --retry 3 -o tileList.txt https://copernicus-dem-30m.s3.amazonaws.com/tileList.txt
tr -d '\r' < tileList.txt > tl.txt
: > want.txt
for la in 01 02 03 04 05 06 07; do for lo in 099 100 101 102 103 104; do
  grep -x "Copernicus_DSM_COG_10_N${la}_00_E${lo}_00_DEM" tl.txt >> want.txt || true
done; done
while read -r n; do
  [ -s "$n.tif" ] || curl -sS --retry 3 -fo "$n.tif" "https://copernicus-dem-30m.s3.amazonaws.com/$n/$n.tif"
done < want.txt
echo "DEM: $(ls *.tif | wc -l) tiles"

# ESA WorldCover 2021 v200 (AWS Open Data, s3://esa-worldcover): 3x3 deg tiles
cd "$C/worldcover"
for t in N00E099 N00E102 N03E099 N03E102 N06E099 N06E102; do
  f="ESA_WorldCover_10m_2021_v200_${t}_Map.tif"
  [ -s "$f" ] || curl -sS --retry 3 -fo "$f" "https://esa-worldcover.s3.amazonaws.com/v200/2021/map/$f"
done
echo "WorldCover: $(ls *.tif | wc -l) tiles"

# Natural Earth 10m rivers (checked only; too coarse for Malaya, not used in the outputs)
cd "$C/ne"
for f in ne_10m_rivers_lake_centerlines ne_10m_rivers_lake_centerlines_scale_rank ne_10m_rivers_australia; do
  [ -s "$f.geojson" ] || curl -sS --retry 3 -fo "$f.geojson" "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/$f.geojson"
done
