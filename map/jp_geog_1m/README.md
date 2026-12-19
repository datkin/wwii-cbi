# 英領馬来兵要地誌図, 1:1,000,000 (25th Army HQ, 1 Oct 1941): stitched, georeferenced and translated

Source: JACAR C14110770600, folder cover C14110770700 (1 page) and the map C14110770800 (25 pages, 1-bit JBIG2
scans at 400 ppi). The PDFs are in `cache/uploads/jacar/map_malaya_geog_1m/`. The title block reads
"英領馬来兵要地誌図（一分ノ百万）" and the signature reads "昭和十六年十月一日調製 富集団司令部" (prepared 1 Oct 1941 by
Tomi Group, the 25th Army HQ), so the sheet was finished about ten weeks before the landings.

## What the map shows

This is a hand-drawn military-geography sheet, not a topographic survey. It has no graticule, contours or
spot heights apart from a few named peaks. It shows the following:

- **Main map.** Southern Thailand from Surat Thani and Phuket down to Johore Bahru, with English place
  names, motor roads by class, ox-cart tracks, railways, rivers, airfields and the frontier. Leader lines link
  boxed Japanese notes on roads, bridges, rivers, landing beaches, ports and terrain. Ringed numbers give
  road distances in miles between pairs of towns.
- **Eight landing insets** at large scale: Singora, Patani, Kota Bharu/Tumpat, Kuantan, Mersing, Batu Pahat,
  and Singapore west and east. The Singapore insets show coast batteries, pillboxes, barracks and oil tanks.
- **Notes boxes** in the left margin: the west and east coasts, swamps (with a section drawing), forests
  (jungle, coconut and rubber), a railway outline in 19 points, a road outline with a 1938 motor-vehicle
  census, billeting, supply (rations, fodder, water and fuel), a distance table, and a bridge diagram for the
  Hat Yai - Sadao - Alor Star road.
- **The legend**: see `legend.md`.

## Layout and stitch

`pages.csv` classifies each page. The C14110770700 page is the folder cover. Page 1 of C14110770800 is
JACAR's split-photography target card: a 4 x 6 grid, shot row by row, because the sheet is larger than A3.
Pages 2-25 are tiles 1-24. Each tile is a double-width 6617 x 4680 px image, and neighbouring tiles overlap by
about 50% across and 40-65% down. All 24 tiles are present. They form one sheet, and nothing is missing.

`stitch.py` runs SIFT and a RANSAC similarity fit on 68 neighbour pairs (horizontal, vertical and diagonal),
with the JACAR footer masked. 66 of the pairs have at least 150 inliers and are used. `mosaic.py` then solves a global
least-squares similarity per tile and composites each pixel from the tile whose edge is furthest away.

- Scale differences between tiles are within ±0.5%, and rotations within ±2.3°.
- Mean seam residual: 3.2 px (0.2 mm on the sheet, about 230 m on the ground). The worst pair mean is 8 px.
- No manual fallback was needed.

Outputs:

- `cache/jp_geog_1m/mosaic.png`: 16565 x 18331 px, full resolution.
- `mosaic_preview.jpg`: 3615 x 4000 px.

Scan defects: tiles 14 and 18 (Perak and Selangor, around Kuala Lumpur) have a grey speckle patch. The
"road outline" box near Port Swettenham is faint, so its translation has low confidence.

## Georeferencing

There is no graticule, so the sheet is georeferenced from 82 town symbols. Each GCP is snapped to the town
circle (Hough circles), guided by the fitted model. Coordinates come from `map/campaign/gazetteer.csv` where
the town is listed there (31 towns), otherwise from modern town centres (`gcp_ref.csv`).

- **Model:** a 2nd-order polynomial from mosaic pixels to EPSG:3857. This matches the repo's mosaic CRS.
- **Residuals:** RMS 1.54 km, median 1.06 km, maximum 4.2 km (Kuala Lumpur).
- **Leave-one-out:** RMS 1.67 km.
- **Other models:** an affine fit gives RMS 2.55 km; a cubic fit gives 1.49 km and adds little.
- **Effective scale:** 72-75 m per mosaic pixel, which is about 1:1.16M at 400 ppi. The sketch is
  internally consistent to roughly 1-2 km, so it is good enough to place notes on the HIND mosaic but not to
  digitise geometry.

Outputs:

- `gcps.csv` and `georef.json`, which hold the coefficients, the bounds, the main-map polygon and a Jacobian
  check (no folding).
- `cache/jp_geog_1m/mosaic_3857.png` with `.pgw` and `.prj`, at 250 m/px. GDAL is not installed, so there is
  a world file instead of a GeoTIFF.
- For the viewer, `mosaic_3857.webp` (the sheet) and `mosaic_3857_ink.webp` (red ink on a transparent
  background, for laying over HIND).

Only the main map is warped. The insets and notes boxes are masked out.

## Coverage

The main map runs from 9.8°N (Surat Thani) to Johore Bahru and Singapore at 1.3°N, and from Phuket (98.3°E)
to the east coast (104.3°E). Singapore island is drawn only schematically on the main map, but in detail in
the two insets.

## Translation

`annotations.csv` and `annotations.geojson` hold 598 items, read by eye at full resolution and transcribed
into `annot_src.tsv` (positions relative to the crops). No Japanese OCR was available.

| kind | n | | kind | n |
|---|---|---|---|---|
| place | 151 | | terrain | 53 |
| other (buildings, batteries, distance rings, mountains) | 114 | | airfield | 36 |
| note (landing grades, ports, notes boxes) | 102 | | rail | 14 |
| river | 58 | | bridge | 9 |
| road | 54 | | ford | 5 |

Placement:

- 387 main-map items are placed by the polynomial.
- 164 inset items are placed at their inset's town on a small spiral, with `placement=inset_anchor`.
- 47 items are notes, table, diagram or title text and have no coordinates.

Confidence: 297 items are at 0.8 or above, 231 at 0.5-0.8, and 70 below 0.5. The low ones are faint or
cramped handwriting, and the text says where a reading is uncertain. Place names are given in the 1941
English spelling: Kota Bharu, Kuala Trengganu, Telok Anson, Port Swettenham, Singora, Setul and Jemaluang.
Katakana mountain names are written right to left on the sheet (山ンハタ = Gunong Tahan, 2,190 m).

The scripts can be re-run in this order:

```
python3 -I map/jp_geog_1m/stitch.py
python3 -I map/jp_geog_1m/mosaic.py
python3 -I map/jp_geog_1m/georef.py
python3 -I map/jp_geog_1m/build_annotations.py
```

## Viewer

`index.html` uses Leaflet from cdnjs, the same as `map/campaign`. Serve it from `map/` so that it can find
`../mosaic/preview.webp`:

```
cd map
python3 -m http.server
```

Then open `/jp_geog_1m/index.html`. The viewer has:

- the warped Japanese sheet, in sheet or ink style, with an opacity slider;
- an optional HIND 1076 underlay and an optional OSM layer;
- annotation layers by kind, with popups that show the Japanese, the English, the value, the confidence and
  the sheet pixel;
- a confidence filter and an inset toggle;
- a side panel with the unplaced notes.

`map/campaign` is unchanged. A check screenshot is at `cache/jp_geog_1m/viewer_check.png`.

## For the game: what this adds over the HIND 1076 mosaic

HIND 1076 gives the geometry. This sheet gives the Japanese planners' assessment as of October 1941.

- **Road classes and trafficability.** The legend has three classes: trunk motor road, motor road and
  ox-cart track. The roads have 54 annotations, 13 of them with widths (3.5-10 m; the standard road is 5 m,
  and Mersing-Ayer Hitam is 6-7 m). There are 17 "passable to motor vehicles or heavy vehicles" statements
  and 5 "no motor road" statements. Others note bends, gradients, washouts and the wet-season risk, for
  example Patani-Yala and the hillside stretch west of the Phatthalung watershed.
- **Bridges and capacities.** The Hat Yai - Sadao - Alor Star diagram gives 29 bridges by type and
  length: permanent or wooden, 5-30 m. The temporary bridges carry about 5 t, and the six permanent
  rebuilds had only their piers finished in July 1941. The Mersing-Singapore road's wooden bridges take
  about 5 t, and a wooden bridge near Trang takes 5 t or less. The Johore Causeway is 1,055 m long and
  18.3 m wide, with road and rail. Rail bridges have spans of 30, 46 and 76 m, and floods have washed out
  76 m spans on the Kelantan line.
- **Rivers.** There are 16 width, depth or draught items, among them 150/4, 100/5 and 50/2 m (width/depth)
  in Pahang. Navigable reaches: Perak 40-80 mi, Bernam 90 mi, Klang 20 mi, Muar 15 mi, Rompin 30 mi and
  Linggi 30 mi. There are 5 fords or low-tide wading points (Mersing, Rompin, Endau), plus several ferries
  and the Kelantan coast's roughly 30 unbridged river crossings.
- **Passability classes.**
  - Swamp: "not even a single soldier" can always move; there is 0.45 m of litter over 3-4.5 m of mud;
    horses and vehicles cannot pass.
  - Ordinary forest: you can see 20-30 m, and single soldiers can move.
  - Jungle: movement is extremely difficult.
  - Coconut: easy for small units on firm sand.
  - Rubber: trees 5-6 m apart on firm dry soil, so movement is comparatively easy and there is good air cover.
  - Paddy: Kota Bharu's paddy is passable in the dry season.

  Spot terrain items: 12 swamp, 8 rubber, 5 jungle, 4 coconut and 2 paddy.
- **Landing beaches, graded.** There are 46 landing notes: 3 for a large force (Singora, Kuantan, Singapore
  east), 4 for a strong force (Kota Bharu, Malacca, Mersing, Kuantan), 10 for small forces, 3 unfit, and 26
  "possible" or "suitable". Most carry beach lengths, offshore anchorage distances, tide ranges and pillbox
  or wire notes.
- **Airfields.** 36 items: 5 military, 10 civil, 4 seaplane sites, and runway dimensions for Kota Bharu,
  Kluang and others.
- **Railway parameters.** Metre gauge, 1,728 km. Train speeds are 44, 35 and 25 km/h (express, ordinary and
  goods), and loops are 200-250 m. There are 178 locomotives and 5,270 wagons, a 1% grade near Taiping, and
  13 tunnels.
- **Logistics.** Populations for 20 towns and 28 mile-distance rings. The distance table has 15 pairs. The
  motor-vehicle census counts 40,688 vehicles in Malaya (1938). The notes also cover billeting, water (east
  coast clear, west coast needs purification), and food and fodder (little can be requisitioned).
