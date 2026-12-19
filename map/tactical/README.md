# Tactical map pilot: HIND 1035 sheet 3B/2 "Sungkai" (4th edn 1945)

This pilot turns one 1-inch sheet (1:63,360) of the Slim River battlefield (7 Jan 1942) into structured geodata, to test a
tactical layer for the game. The schema and the proposed movement, cover and LOS rules are in
`docs/design/tactical-map-schema.md`. The sheet legend is transcribed in `sungkai/legend.md`.

## Pipeline (run in this order; all image-reading scripts with `python3 -I`)

| Step | Script | Output |
|---|---|---|
| Stitch the two 600 dpi halves | `stitch.py` | `cache/tactical/sungkai/full.npy` (12188×15728), `half.png`, `quarter.png` |
| Georeference on the 1000-yd grid | `../gridfit.py --mask brown --face …` (command in `map/frames/hind1035_3B2_grid.json`) | `map/frames/hind1035_3B2_grid.json` |
| Independent check on the graticule | `georef_check.py` | `sungkai/georef_check.json` |
| Buildings | `extract_buildings.py` | `cache/…/buildings_px.npy` |
| Areas | `extract_areas.py [--img 150dpi]` | `sungkai/areas.geojson`, `cache/…/areas.npy` |
| Area hand check | `handcheck.py make` / `score [_150dpi]` | `sungkai/handcheck_*.csv/json` |
| Raw lines | `extract_lines.py` (background, ~5 min) | `cache/…/lines_raw.json` |
| Railway and trunk road | `trace_rail.py`, `trace_road.py` | `cache/…/rail_px.json`, `trunk_px.json` |
| Layers (applies `sungkai/edits.geojson`) | `build_layers.py` | `sungkai/{roads,railways,water,bridges,milestones,points,buildings}.geojson` |
| SVG and QA assets | `sheet_svg.py` | `sungkai/sheet.svg`, `sungkai/qa/` |
| 100-yd grid | `grid100.py` (background, ~3 min) | `sungkai/grid100.csv.gz` |
| History checks | `history_check.py` | `sungkai/history_check.json` |
| QA page test | `LEAFLET_DIR=… node test_qa.js [shot.png]` | pass/fail; cdnjs routed to a local `npm pack leaflet@1.9.4` |

Hand input lives in two files only: `sungkai/points_read.csv` (148 items read by eye, each with a confidence) and
`sungkai/edits.geojson` (GeoJSON overrides: `add`, `delete_within`, `set`; `coords: "px"` allows sheet-pixel geometry).
Outputs are never edited by hand.

`sungkai/qa.html` shows Leaflet (from cdnjs) over the sheet at 1/4 resolution, in sheet pixels, with a toggle per layer
and a popup with each feature's properties. Open it from a local checkout (it loads `qa/layers.js` and `qa/sheet_q.jpg`).

## Report

### Schema

- One GeoJSON file per layer, in WGS84.
- Common properties: `id`, `class`, `src` (`auto`/`read`/`edit`), `conf` (h/m/l), `sheet`, `period`, `note`.
- Area classes: jungle, rubber, open, swamp (tree-covered or open), kampong, water. The schema also defines belukar, ladang,
  padi and other tree crops, but the pilot sheet does not separate them.
- Roads use the sheet's legend classes. Only the trunk road is red-classified on this sheet (`aw_2`, 6 m, 2-way).
- Bridges carry `type`, `carries`, `cap_class` and `demolition_point`.
- Milestones are the linear reference used by the sources. The Perak count runs from Ipoh (MS 54 at Sungkai, MS 76 at the
  Slim bridge); the railway mileposts use the FMSR count (161–181).
- Movement costs are minutes per 100 m by foot, MT and tracked. Cover, concealment and LOS are classes.
- All numbers are proposals to calibrate in replays (schema sections 6–7).

### Georeferencing

- Method: 961 intersections of the printed 1000-yd Malay grid (31×31 lines), fitted with a 2nd-order polynomial.
  - The first west line is E 409,000. The "410,000" label belongs to the second line.
- Fit RMS: **8.9 m** (max 21.4 m). Grid-line straightness: 1.4 / 1.8 px.
- Independent check against the printed graticule (4 corners and 12 five-minute ticks): **RMS 21.6 m**, max 47.6 m (NE corner).
  - This combines Kertau→WGS84 datum error, drafting error and paper distortion.
  - At the tactical scale it is under one quarter of a 100-yd cell.

### Extraction quality, by layer

**Areas** (`areas.geojson`, 470 polygons; hand check `handcheck_score.json`):
- Method: colour plus hatch texture (normalised-convolution mean and std), mode filter, minimum mapping unit 0.75 ha.
- Hand check: 235 points I labelled by eye at full resolution (130 random, plus 15 per class).

| Subset | Accuracy | Notes |
|---|---|---|
| 130 random points | **0.954** | jungle 90/90, rubber 25/25, swamp_tree 6/8, kampong 1/5 |
| all 235 points | 0.906 | rubber P .86 / R .93; swamp_tree P .95 / R .79; kampong P 1.0 / R .46; water P .93 / R .93 |

- The first run scored 0.954 and 0.877 (`handcheck_score_v1.json`). I tuned the rules after that run, so later scores are optimistic.
- Weak classes:
  - Kampong is under-detected: it is built from the detected building symbols, and the detector finds about 2 in 3.
  - Open swamp is rare (3 points).
- Class shares: jungle 77%, rubber 17%, swamp 5%, open 1%, kampong and water 0.1% each.

**Trunk road** (`roads.geojson`, `route=trunk`, 32 segments between milestones):
- Traced as a least-cost path through the red road band, anchored on the 31 printed milestones (MS 54–84).
- It follows the band over the whole sheet (checked visually).
- Milestones sit a median **4 m** off the traced line (max 70 m).
- The raw skeleton trace had faults that the anchoring avoids:
  - a loop around the grid numeral "80";
  - gaps at lettering and bridges.
- Each segment carries `straight_m`, the longest straight reach (Douglas–Peucker at 16 m). The longest is 887 m.

**Other roads and tracks** (`uncl` 13, `cart` 16; conf `l`):
- These are black double lines, kept only where less than 40% of the line is in jungle.
- In jungle, dense contours and hatching swamp the mask.
- The kept lines are mostly estate roads in Klapa Bali, Tilau, Sungei Chinoh and Lima Blas.
- Edit e001 adds a track marked "Alignment approximate" that the mask missed.
- Footpaths and bridle paths are **not extracted**. The single thin black line cannot be separated from contour and boundary
  lines at this resolution with these rules.

**Railway** (`railways.geojson`):
- Least-cost trace through the single-track symbol, anchored on the 19 mileposts I read.
- The first trace cut across to nearby ink where the dashed symbol has gaps, which made it 12% too long against the mileposts.
- A line-kernel closing along the chord, plus a weak prior towards the chord, fixed that.
- Result: **1.03 sheet-miles per milepost mile**; mileposts a median **7 m** off the line.

**Water** (`water.geojson`, 99 river lines and 734 streams):
- Blue ink, skeletonised. Drawn width from the distance transform; 7 px or more counts as a river.
- Shape is good where blue lies on pale ground.
- On dark jungle green the blue goes teal and the mask breaks up. Example: the S Slim below Slim River station is partly missing.
- One wide stream is classed as a river (hand-check point 173).
- No numeric hand check for lines.

**Bridges** (`bridges.geojson`):
- 11 read by eye. Only one type label is legible: **RCB at the Slim River road bridge**.
- 25 found automatically where the trunk road or railway crosses traced water, typed `culvert` (stream) or `uncl` (river).
- Each read bridge suppresses auto crossings within 90 px of it.
- Bridges on the trunk road and railway carry `demolition_point: true`.

**Points** (87 read; `points.geojson`):
- 44 names, 36 spot heights, 2 trig points, stations and buildings.
- 667 building symbols detected automatically (`buildings.geojson`).

**Boundaries**:
- Not extracted. The dotted cultivation limits are too fine and too broken.
- Estates are carried as named points plus the rubber polygons.

### grid100 (first cut)

- Cells are **100-yd squares of the Malay grid**: one six-figure map reference each, so war-diary grid references resolve
  directly. That gives 90,000 cells (`grid100.csv.gz`, 1.2 MB).
- Columns:
  - area fractions and major class;
  - best road class crossing the cell, and rail, river and stream flags;
  - slope class;
  - cost per mode;
  - concealment and LOS class.
- Slope comes from contour-ink density.
  - Contours are drawn 3.8 px (10.2 m) wide at a 50-ft interval.
  - Classes 0–3 cover 27%, 33%, 30% and 10% of cells.
  - The NE massif comes out as class 3 and the river valleys as class 0.
- Finite cost: foot 99.9% of cells, tracked 18%, MT 1.8%.
  - MT runs only on roads and on open, kampong or estate land with a road.
- Rules and proposals: schema section 6 and the module docstring.

### History checks (`history_check.json`)

Chainage is measured along the traced trunk road.

| Check | Sheet | Sources | Verdict |
|---|---|---|---|
| Milestones MS 60–80 located | all 31 printed milestones 54–84 read (conf h/m) | Kirby Map 16 positions | ✓ Trolak bridge at MS 63.75 (Kirby 63½); MS 79 at Kg S Bil |
| MS 60 → Trolak bridge | **5.8 km** | JACAR: 7 lines in **6 km**, 3 h 10 min | ✓ |
| MS 60 → MS 79 (tank thrust) | **17.9 mi measured** (19 by milestone count) | Kirby, Bellers: about **19 miles**; JACAR: "30 km defile" | ✓ by milestones; the measured road is 5.7% shorter (see conflict 2) |
| Trolak bridge → Slim road bridge | **18.5 km** (11.5 mi) | JACAR Map 3 sketch: about 11 km (±30%) | ✗ the sketch is ~40% short, so leg-3 speeds should use 18.5 km |
| Slim road bridge → MS 79 (tank stop) | **4.6 km** (2.9 mi) | Kirby / 2/1 GR (Bellers pp. 121–122): halted near MS 79 by a 4.5-in howitzer of 155 Fd Regt; JACAR: "about 3 km south of Slim" | ~ JACAR's figure is short by ~1.6 km |
| Slim road bridge position | at MS **76.16** | Kirby Map 16: bridge at MS 76 | ✓ |
| Earlier campaign milestones (`map/campaign/milestones.csv`, from 1:253,440 HIND 1076) | agree within **36–614 m** (median ~240 m) | – | ✓ refine that file from this sheet |

Conflicts to carry into the extraction notes:
1. **Milestone count.** `sources/text/kirby/map16_slim_river.md` says the trunk-road milestones "count from Kuala Lumpur".
   On the sheet they **increase southward** (54 at Sungkai, 84 near Behrang), so they count from Ipoh (Perak count).
   `map/campaign/milestones.csv` already uses the Perak count. The Kirby note should be corrected.
2. **Milestone spacing.**
   - Measured on the sheet, consecutive milestones average **0.955 mi** apart (sd 0.13). MS 54–84 spans 28.6 mi, not 30.
   - The railway against its mileposts measures 1.03, so this is not a scale error.
   - Most of the deficit is at **MS 64–68: 3.2 mi for 4**, including MS 66–67 = 0.51 mi.
   - Hypothesis: the road was realigned (Kirby mentions disused loops, and one shows beside MS 60–61), and the stones kept
     their numbers. The other possibility is that the compilers misplaced the labels.
   - Rule: **resolve source positions by milestone number** (schema section 8), not by measured distance.
3. **Thrust speed.** The JACAR README infers ~4 km/h for leg 3 from the 11 km sketch figure. The measured 18.5 km over
   about 2–3 h gives **6–9 km/h**, which fits Kirby's 08:40 at the bridge.
4. **MS 76 and the bridge.** On HIND 1076 the label "76" sits 0.7 km W of the bridge. Here the MS 76 tick is ~230 m W of
   the RCB, so the bridge is at MS 76.16.

### 150 dpi JPG or full-resolution TIFs?

I reran the area classifier on the NLA 150 dpi JPG (`extract_areas.py --img 150dpi`; `handcheck_score_150dpi.json`).

| Subset | 600 dpi (half-res) | 150 dpi |
|---|---|---|
| 130 random points | 0.954 | 0.900 |
| all 235 points | 0.906 | 0.787 |
| swamp_tree recall | 0.79 | **0.0** |
| open recall | 0.79 | 0.63 |
| water recall | 0.93 | 0.67 |

- At 150 dpi the jungle/rubber split survives, from mean colour alone.
- Swamp is lost entirely: the flat swamp dashes are not resolved.
- The 150 dpi kampong figure is optimistic, because the kampongs come from buildings detected at 600 dpi.

These things also need full resolution:
- the milestone and milepost numerals (2–3 mm red and black figures);
- bridge abbreviations;
- the railway symbol;
- the dashed/solid distinction between cart tracks and unclassified roads;
- the building symbols.

**Recommendation for other sheets:**
- Use the **full-resolution scans (≥400 dpi)** for any sheet that will carry a tactical layer.
- The 150 dpi JPG is enough only for an operational-scale vegetation layer (jungle vs cultivation).
- The rules port to other HIND 1035 sheets if they are re-tuned per sheet: ink colours vary between printings (these
  thresholds were tuned on this print).
- Reading the milestones and mileposts by eye is the slowest manual step: about 50 items, roughly an hour per sheet.
  It is also the most valuable, because it anchors the road and railway traces and every source position.

### Not done / next

- Footpaths, bridle paths and cultivation-limit boundaries.
- Cuttings and embankments on the road and railway (hachured symbols).
- Rubber row bearing (not on the sheet).
- Line accuracy measured against hand-traced samples.
- Water on dark-green ground needs a teal mask, as swamp did.
- Calibrate grid100 costs against the leg times in `sources/jacar/slimriver` (6 km in 3 h 10 min through 7 lines;
  18.5 km in ~2.5 h of exploitation).
