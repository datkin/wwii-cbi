# Tactical map schema (pilot: HIND 1035 sheet 3B/2 "Sungkai", 4th edn 1945)

Date: 2026-12-19. Status: **proposal**. The values in the movement and line-of-sight tables are `hypothesis` or
`design choice` in the sense of `rule-ledger.md`; none is calibrated yet. Section 9 records what the pilot
extraction could and could not fill.

## 1. What the tactical layer is for

The operational game (`2026-12-19-campaign-framing.md`) moves brigades along a road/rail network with daily turns.
A tactical layer would replay the decisive stands (S13 Trolak, S14 Kampong Slim to the Slim River bridge, and
others like them) at **company/battalion scale with turns of 1–3 hours** (night and day phases). The units are
companies (100–150 men), tank platoons/companies, batteries and road-bound columns. Positions are given by
milestone (MS) or by named estate/bridge.

The ground model has to answer, cell by cell and edge by edge:

1. **How fast can each mode move here, and can it move at all?** Foot (deployed or in column), wheeled MT, tracked.
2. **What can be seen and hit from here?** LOS distance class and whether it depends on direction.
3. **What cover and concealment does a unit get?**
4. **Where are the choke points?** These are bridges, culverts, cuttings, embankments, defiles and road blocks.
5. **Where did things happen?** Milestones, estates, villages, bridges and stations are the coordinates the sources use.

### 1.1 What the Slim River events require (source-driven requirements)

| Event (source) | What the terrain must represent |
|---|---|
| Ten medium tanks went 6 km through 7 lines in 3 h 10 min, on a "6 m wide paved" road that is a "sunken road with much dead ground" (JACAR 0877–0878; S13) | **Road class and width** (6 m two-way, all-weather), **sunken road / cutting** as an attribute of road edges (cover from flanking fire, no lateral exit for vehicles) |
| "Troops cannot be deployed more than 200–300 m either side of the road" between Trolak and Slim (JACAR 0878) | A **defile** emerges from the data: a narrow corridor of passable vegetation (rubber, open) between jungle. Jungle must be **impassable to MT and tracks** and slow for foot |
| "Inside the rubber the tanks' observation, movement and fire are not impeded" (JACAR 0878); a dozen tanks "halted 10 min firing into the rubber" at 2/1 GR (Bellers p118) | **Rubber is tank-passable and has a medium LOS** (long along the rows, short across them). It is not jungle |
| Kirby: the Trolak defile MS 60–62½ was "tank proof except the road"; the Japanese used "old road loops" to outflank road blocks (kirby1:4784, 4801–4802) | **Disused road loops** (old alignments beside the new road) must be kept as separate road segments. **Jungle-edge polygons** must be accurate to about 50 m |
| Trolak bridge: demolition failed; Slim River road bridge taken intact; the railway bridge had been blown earlier, and a plank bridge was used to withdraw (S13, S14; Kirby Map 16) | **Bridges as edge features** with type (RCB/MB/WB/IB/FB, as on the sheet), the road or rail they carry, a demolition state (an event, not a map attribute) and an implied capacity class |
| 5/14 Punjab (MS 68) and 2/1 GR (MS 71) were caught "in column of route" and overrun in about 10 minutes (Kirby Map 16; Bellers p117–118) | A **road-column state** for units on road cells. The map has to place MS 68 and MS 71 on the right road cell, and the cells either side must say what cover is there (rubber at MS 71) |
| Hanawa and Maruya Bns marched round both flanks through the "jungle belt" in about 20 h (JACAR Map 3) | **Foot movement cost in jungle** of the right order (a few km in 20 h, on slopes); **relief/slope** matters for foot movement off-road |
| 2/2 and 2/9 GR withdrew down the railway; "many swept away crossing the river" (S14; wig10:617–618) | **Railway as a foot route** (and an obstacle line), **rivers with width/fordability** |
| 155 Fd Regt's 4.5-in howitzer stopped the leading tank at 30 yd, about 2 mi south of the bridge, near MS 78–79 (S14) | **Milestone positions** to ±100 m, plus a **short LOS on bends in rubber/jungle**, the kind of ground where a gun sees a tank only at point-blank range |
| JACAR: villages are wooden; a shell hit takes effect easily (0878) | **Kampong/built-up**: concealment, but **little hard cover** |

## 2. Layers and files

All outputs are in `map/tactical/<sheet>/`. GeoJSON is **WGS84 (EPSG:4326)**. Each feature carries the common
properties in 2.1. Pixel coordinates refer to the stitched full-resolution sheet: 12188 × 15728 px, 600 dpi,
1 px ≈ 2.68 m. The frame is `map/frames/hind1035_3B2_grid.json`.

| File | Geometry | Content |
|---|---|---|
| `areas.geojson` | Polygon | Area classes (vegetation, swamp, cultivation, built-up), one class per polygon |
| `roads.geojson` | LineString | Roads and tracks by legend class |
| `railways.geojson` | LineString | Railway by class. Cuttings and embankments are attributes of segments |
| `water.geojson` | LineString / Polygon | Rivers (double-line, as polygon + centreline) and streams (single line) |
| `bridges.geojson` | Point | Bridges and culverts with type, carrying route and crossing water |
| `milestones.geojson` | Point | Road milestones (red numerals) and railway mileposts |
| `points.geojson` | Point | Spot heights, trig stations, named places, estates, stations, buildings of note (cemeteries, PTO, PS, HB) |
| `boundaries.geojson` | LineString | Limit of cultivation (estate edges), forest reserve and administrative boundaries |
| `relief.geojson` | (Phase 2) LineString | 50 ft contours. In the pilot, relief is represented by spot heights plus a **contour-density slope proxy** in the grid |
| `grid100.geojson` / `grid100.csv` | Polygon / table | Derived 100 m cells with cost per mode, cover and LOS class (section 7) |
| `sheet.svg` | SVG, sheet px | One `<g>` per layer, for design work |
| `qa.html` | Leaflet | QA overlay on the sheet image |

### 2.1 Common properties

| Property | Type | Meaning |
|---|---|---|
| `id` | str | Stable ID, `<layer>-<n>` |
| `class` | enum | Layer-specific class (below) |
| `name` | str? | Name as printed (spelling of the sheet), e.g. "TROLAK ESTATE", "Kg Slim" |
| `src` | enum | `auto` (colour/line extraction), `read` (read by eye from a crop), `edit` (override in `edits.geojson`) |
| `conf` | enum | `h` / `m` / `l`. For `auto`, set from the hand-check accuracy of the class; for `read`, my legibility judgement |
| `period` | enum | `1942` (believed present in Jan 1942), `1945?` (possibly a 1942–45 revision), `unknown` |
| `sheet` | str | `HIND1035-3B2-4ed-1945` |
| `note` | str? | Free text |

## 3. Area classes (`areas.geojson`)

The sheet's legend (`map/tactical/sungkai/legend.md`) has **solid green = jungle**; **diagonal green hatching = tree
cultivation**, with tree symbols for rubber, oil palm, coconut and orchard; and **plain cream = everything else**
(open, padi, cleared land, lalang). It has **no separate symbol for belukar** (secondary jungle). Belukar appears only as
the abbreviation "Blu.", and "Ladang"/"Ldg" marks a cultivated or abandoned clearing in jungle. Swamp is shown by blue
dashes on green (tree-covered) or on cream (open). Padi has a dotted-outline symbol and its abbreviation.

| `class` | Sheet evidence | Extraction | Tactical meaning |
|---|---|---|---|
| `jungle` | solid green, no hatching | colour (auto) | Primary or old secondary forest. No MT/tracks; foot slow; LOS 25–50 m; concealment high |
| `rubber` | green hatching + rubber tree symbol (most of the hatching on this sheet) | hatching texture (auto); `crop` set by symbol check | Rows about 6 m apart, canopy closed in mature stands. Tanks pass; LOS ~150 m across rows and longer along them; concealment medium |
| `tree_cult_other` | hatching + oil palm / coconut / orchard symbol | not separated automatically (none found on the battlefield area) | As rubber |
| `belukar` | "Blu." label only | `read` (labels) | Secondary scrub, denser near the ground than jungle. Foot very slow; MT no; LOS 10–25 m |
| `ladang` | "Ldg" label, cream patch in jungle | colour = open + label | Clearing; treat as open, small |
| `open` | cream (cleared land, lalang, padang, cemetery) | colour (auto) | All modes; LOS long, set by relief |
| `padi` | dotted padi symbol / "Padi" | `read` or edit (none found on the battlefield area) | Wet: foot slow, MT no, tracks poor in the wet season; LOS long; no cover |
| `swamp_tree` | blue dashes on green | colour + blue-dash density (auto) | Foot very slow, vehicles no; LOS as jungle |
| `swamp_open` | blue dashes on cream | colour + blue-dash density (auto) | Foot very slow, vehicles no; LOS long |
| `kampong` | clusters of building squares (with fruit trees) | density of black building symbols (auto), then edits | Built-up. Concealment high, hard cover low (wooden: JACAR 0878); MT/tracks on tracks only |
| `water` | blue fill (double-line rivers) | colour (auto) | Not passable except at bridges and fords |

Polygon properties in addition to 2.1: `estate` (the estate whose boundary contains the polygon, where known), `area_ha`.

**Period caveat.** The 4th edition was revised in 1945. Rubber felled or replanted during the war, and Japanese-era clearings,
can appear as open or young rubber. Treat open patches inside estates as `period: unknown`.

## 4. Lines

### 4.1 Roads (`roads.geojson`)

Classes follow the sheet legend exactly. The road classification is "in RED supplied by I.S.T.D. (SEAC) and NOT based on recce".
"Limited all-weather" means a road "whose normal capacity may be severely restricted in wet weather". The legend gives no widths.
Width comes from the **2-way/1-way** distinction (large dots on the red band = 2-way) and from sources (JACAR: the trunk road was 6 m and paved).

| `class` | Legend | `width_m` (proposal) | Lanes |
|---|---|---|---|
| `aw_2` | All Weather, 2-Way: solid red band with dots | 6 (JACAR) | 2 |
| `aw_1` | All Weather, 1-Way | 3.5 | 1 |
| `law_2` / `law_1` | Limited All Weather, dashed red | 6 / 3.5 | 2 / 1 |
| `fw` | Fair Weather only: red blocks between thin double lines | 3.5 | 1 |
| `uncl` | Unclassified, double line ("at least fairweather"), solid or dashed | 3 | 1 |
| `cart` | Cart track (generally jeep track), dashed double line ("Confirmed Jeep Track" in red where confirmed) | 2.5 | 1 |
| `bridle` | Bridle path, single solid line | – | foot |
| `foot` | Foot path, single dashed line | – | foot |

Extra properties: `route` (e.g. `trunk`), `ms_from`, `ms_to` (milestone range, Perak count from Ipoh), `sunken` (bool, per source),
`alignment_approx` (the sheet prints "Alignment approximate" on some tracks), `old_loop` (old alignment beside the new road).

### 4.2 Railways (`railways.geojson`)

Classes `double`, `single`, `light` (decauville). Segment attributes: `cutting` / `embankment` (hachured symbols on the sheet),
`station` points in `points.geojson`. Mileposts (black numerals by the line: 161–181 on this sheet, the FMSR count)
go in `milestones.geojson` with `count: fmsr`.

### 4.3 Water (`water.geojson`)

| `class` | Sheet | `width_class` | `fordable` (proposal) |
|---|---|---|---|
| `river_double` | double blue line with blue fill | `wide` (>15 m) | `no` (bridges/boats only) |
| `stream` | single blue line | `narrow` (<5 m), or `medium` where named "S." and long | `foot` (with delay); vehicles `no` unless the source says otherwise |
| `canal` / `drain` | straight single blue | `narrow` | `foot` |

The sheet does not give widths, depths or fordability. Width class is a proxy from the symbol, and `fordable` is a
**design choice** to be revisited from sources: the Slim River was deep enough to sweep men away (wig10:617–618).

### 4.4 Boundaries (`boundaries.geojson`)

Classes `cultivation_limit` (fine dotted line: estate/cultivation edges), `forest_reserve`, `state`, `district`, `mukim`.
Estates are carried as **named points plus the area polygons of tree cultivation**. The sheet does not print estate
boundaries as such; the "limit of type of cultivation" line is the nearest thing.

## 5. Points

| File / `class` | Properties | Notes |
|---|---|---|
| `milestones` `ms` | `count` (`perak` = trunk road from Ipoh, `fmsr` = railway mileposts), `ms` (number), `road_id` | **The sources' coordinate system.** On this sheet, red numerals 54–84 by the trunk road (Perak count from Ipoh, increasing southward) |
| `bridges` | `type` (`RCB`, `MB`, `WB`, `IB`, `uncl`, `FB`, `culvert`), `carries` (`road`/`rail`/`foot`), `road_class`, `crosses` (water name), `cap_class` (section 6.3) | The type is the sheet abbreviation where printed; otherwise `uncl` |
| `points` `spot_height` | `elev_ft`, `trig` (bool), `bm` (bool) | "Heights in feet"; `·123`, triangle = trig |
| `points` `place` | `kind` (`kampong`, `town`, `station`, `estate`, `hill`, `river`, `reserve`), `name` | Gazetteer seed; joins `map/campaign/gazetteer.csv` |
| `points` `building` | `kind` (`PTO`, `PS`, `HB`, `Sch`, `Cemy`, `church`, `mosque`) | Abbreviations indicate existence, not exact position (legend note) |

## 6. Movement, cover and LOS (proposals)

Costs are **minutes per 100 m** for a formed body (company or tank platoon) **by day, in dry weather**.
Night multiplies by 1.5 (foot, road), 2 (off-road) and 3 (jungle). Rain or wet season multiplies `law`, `fw`, `uncl`, `cart` and `padi` by 2.
`∞` = impassable. The numbers are ordinary march and cross-country rates, chosen so that:

- a road column on foot does 4 km/h (1.5 min/100 m);
- MT does 25 km/h on all-weather roads (0.25), and less in column with halts;
- tanks did the Trolak–Slim bridge exploitation at about 15 mph (Kirby Map 16: MS 64 → 76 in 1 h 40 min);
- Hanawa/Maruya flank marches made a few km through jungle in about 20 h (JACAR Map 3).

These are **hypothesis**: calibrate in the tactical replays.

| Class | Foot | MT (wheeled) | Tracked (Type 97 / 95) |
|---|---|---|---|
| road `aw_2`/`law_2` | 1.5 | 0.25 | 0.4 |
| road `aw_1`/`law_1`/`fw` | 1.5 | 0.4 | 0.5 |
| `uncl` / `cart` | 1.7 | 1.0 | 0.8 |
| `bridle` / `foot` path | 2 | ∞ | 3 (only if open/rubber either side) |
| railway (walking the track) | 2 | ∞ | 4 |
| `open` | 2.5 | 3 | 1.5 |
| `rubber` | 3 | 6 (estate tracks only, else ∞) | 2 |
| `kampong` | 3 | 4 | 3 |
| `ladang` / `belukar` | 8 / 15 | ∞ | 6 / ∞ |
| `jungle` | 12 (flat), ×1.5 if slope class 2, ×2.5 if 3 | ∞ | ∞ |
| `padi` | 6 | ∞ | 8 (dry) / ∞ (wet) |
| `swamp_open` / `swamp_tree` | 15 / 20 | ∞ | ∞ |
| `water` (double-line river) | ∞ (swim/boat: event) | ∞ | ∞ |
| stream crossing (edge) | +5 | ∞ off bridge | +10 off bridge where `narrow`, else ∞ |

**Slope.** Slope class comes from contour density (50 ft = 15.2 m interval): 0 = <5% (fewer than 1 contour per 300 m), 1 = 5–15%,
2 = 15–30%, 3 = >30%. Slope multiplies foot and tracked off-road costs by 1, 1.2, 1.5 and 2.5. Tracked vehicles on slope 3 off-road: ∞.

### 6.1 Cover and concealment

| Class | Concealment (hidden from observation beyond…) | Hard cover vs small arms / HE |
|---|---|---|
| `jungle`, `swamp_tree` | 25 m | medium (trees, ground) |
| `belukar` | 15 m | low |
| `rubber` | 100 m (across rows) | low–medium (trunks, drains, terraces) |
| `kampong` | 50 m | low (wooden: JACAR 0878) |
| `open`, `padi`, `ladang`, `swamp_open` | none (relief only) | none |
| road `sunken` / cutting | – | high vs flanking fire, none along the road |
| embankment | – | high on the far side |

### 6.2 Line of sight

LOS is a **class per cell**: the maximum range at which a target in that cell can be seen and engaged from outside the cell,
plus a direction rule for rubber.

| Class | LOS class | Range (m) |
|---|---|---|
| `jungle`, `belukar`, `swamp_tree` | `L0` | 25 |
| `kampong` | `L1` | 75 |
| `rubber` | `L2` | 150 across rows, 400 along rows (row bearing unknown on the sheet; default isotropic 200) |
| `open`, `padi`, `ladang`, `swamp_open`, `water` | `L3` | 1000+, limited by relief (spot heights, contour density) and by the edge of the next cell class |
| road through jungle | `L1` along the road axis (straight sections only) | the length of the straight section |

The **road straight** matters (MS 59 "straight road swept by guns", JACAR 0876; the 4.5-in at 30 yd on a bend). So `roads.geojson`
carries a `straight_m` property for each segment, the length of the straight reach it lies on.

### 6.3 Bridge capacity class (proposal)

The sheet gives construction only, with no load class. Proposed mapping, a **design choice** to be overridden from sources:

| Type | `cap_class` | Carries |
|---|---|---|
| `RCB`, `MB`, `IB` on `aw`/`law` roads | `T` | tanks (Type 97, 15 t) and all MT |
| `WB` on `aw`/`law` roads | `M` | MT up to 3 t; tanks need an engineer check (event) |
| `WB`/`uncl` on lesser roads | `L` | light vehicles, carriers |
| `FB`, plank bridges | `F` | foot only |
| culvert | `T` on its road | – |

Demolition state (`intact` / `prepared` / `blown` / `repaired`) is **game state**, not map data. The map gives only `demolition_point: true` for
bridges and culverts on the trunk road and railway.

## 7. Derived grid (`grid100`)

The first cut is a **100-yard square grid** in the sheet's Malay grid (Cassini, aligned to the printed 1000-yd lines). *Implemented
change from the 100 m proposal:* a 100-yd cell (91.4 m) is exactly one six-figure map reference of the period, so grid references in war
diaries resolve to a cell without conversion. Each cell records:

- `frac_<class>`: area fractions from `areas.geojson`; `class_major`: the class with the largest fraction;
- `road_best`: best road class crossing the cell, `rail` (bool), `stream_cross` (bool), `river` (bool);
- `slope_class` (0–3) from contour density;
- `cost_foot`, `cost_mt`, `cost_trk`: minutes per 100 m = **road cost if a road crosses the cell** (for movement along it), else the cost of the area mix: the fraction-weighted mean of the finite costs, `∞` if more than 50% is impassable for the mode;
- `conceal_m`, `los_class`: from `class_major`, upgraded to the road LOS along straight road reaches.

Hexes (e.g. 250 m, for battalion turns) aggregate from the 100-yd cells with the same rules.

**As implemented in the pilot** (`map/tactical/grid100.py`):
- slope from contour density: slope ≈ 15.24 m × (contour-ink fraction) / (drawn contour width, measured 10.2 m), averaged over 3×3 cells;
- rubber is passable to MT (6 min/100 m) only where an estate road or track crosses the cell;
- the railway gives foot 2 and tracked 4 where it is cheaper than the area cost;
- LOS class `L1r` marks cells the trunk road crosses (LOS along the road axis; `straight_m` on the road segment gives the range).

## 8. Positions by milestone

Sources locate events as "MS 68", "1 mile north of Kampong Slim", "2 miles beyond the bridge". The milestone table is the **linear reference** of the trunk road:
a source position `MS m + d miles` is resolved as the point at chainage `chain(m) + d × 1609 m` along `roads.geojson` `route=trunk`, where
`chain(m)` comes from the printed milestones. Between printed milestones, interpolate by chainage, not by straight line.

## 9. What the pilot filled (see `map/tactical/README.md`)

The pilot report records, per layer, the extraction method, the hand-check accuracy, and which properties are `auto`, `read`, `edit` or still empty.
In short: areas, trunk road, railway, water, bridges, milestones, points, buildings and grid100 are filled. Footpaths, bridle paths,
boundaries, cuttings and embankments, belukar, ladang, padi and rubber row bearings are not.
