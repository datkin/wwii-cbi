# HIND 1035 sheets (NLA) for the Singapore / Johore Strait layer

- `hind1035_3L12_half_W.jpg`, `hind1035_3L12_half_E.jpg`: HIND 1035 sheet 3L/12 "Singapore & Johore Bahru", 4th edn 1945 (NLA, copyright expired).
  - Made from the full-resolution TIF (19338x14453 px, about 2.2 m/px; cache/maps/nla_raw/singapore_tif/singapore.tif, not in git), downsampled 50% to 9669x7226 (about 4.4 m/px) and split into a west and an east half.
  - The halves overlap by 400 px: W covers x 0..5034 and E covers x 4634..9669, in half-res pixel coordinates.
  - The full-resolution TIF can be supplied on request if close zoom needs it.
  - Caveat: revised from 1945 air photographs. Some features, such as wartime Japanese airfield works, may postdate Feb 1942 (see docs/sources/survey-maps.md).
- `hind1035_3L11_kangkar_choh.jpg`: HIND 1035 sheet 3L/11 "Johore: Kangkar Choh" (part of), 2nd edn 1944, 3663x5000 JPG (NLA nla.obj-257427896). Pre-war FMS survey content. Covers SW Johore and the western Johore Strait.

## 3L/12 georeference and tiles (2026-12-19)

`georef_3L12.py` assembles the two halves into `cache/hind1035/3L12_halfres.png` and fits the sheet from its
neatline corners (103°37'30"-104°00'E, 1°12'-1°30'N; frame in `map/frames/hind1035_3L12.json`).
The model is the repo's usual `map/georef.py` one: corner homography, then polyconic on Everest 1830, then
Kertau (EPSG:4245), then WGS84. It writes `georef_3L12.json` and cuts z11-15 tiles to `cache/hind1035/tiles`.
`map/pack_tiles.py` then packs them into `tiles_3L12/` (14 MB, z11-15), which the campaign viewer shows
above zoom 11.5 as the island base layer.

**Checks.** The fit uses the neatline corners only. Independent checkpoints are in `checkpoints_3L12.csv`:
trig points printed on the sheet against Copernicus GLO-30 summits. Coastal points are avoided because of reclamation.

| point | sheet | error |
|---|---|---|
| Mount Faber | trig 345 | 52 m |
| Bukit Kalang | trig 326 | 35 m |
| Bukit Gombak | trig 437 | 68 m |
| Bukit Chandu (kind `trig?`, not scored) | trig 226 | 209 m: the DEM summit is probably not the trig hill |

**RMS 53 m (3 points).** Mean shift 12 m E, 39 m N, which is about the size of a 30 m DEM summit's own error.
The Bukit Timah summit has no trig on the sheet (forest reserve), so it is not used. More checkpoints would come
from inland road junctions with surveyed modern coordinates.

**Post-1942 features.** The sheet was revised from 1945 air photographs. These may not have existed in
Feb 1942: the Paya Lebar airfield (marked on the sheet; the civil airport opened in 1955), Japanese wartime airstrips
and camps, and road and reclamation changes of 1942-45. The viewer shows a note to this effect whenever the layer is visible.
