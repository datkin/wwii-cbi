# Campaign state: Malaya, 8 December 1941 - 15 February 1942

A date-slider Leaflet map on the HIND 1076 period map, built from the full v0.3 extraction (`extract/runs/sonnet-v0.3-full/*.jsonl`, 40 batches, 10,564 records). Per hour it shows unit positions, movement arrows, the front on each road axis, command sectors and a modelled local force ratio. Every drawn element carries its record id (`file:line`) and sentence ids; a popup quotes the sentences. Anything inferred or modelled is drawn differently and labelled.

The positions are model-extracted and have not been hand-checked. The earlier 7-14 Jan prototype used 342 hand-checked gold records; that version is in git history.

## Build

```sh
# upstream inputs (separate jobs; build_state.py only reads their output)
python3 units/rebuild.py                        # units.csv, aliases.csv, oob_timeline.csv, strength_timeline.csv, commanders.csv
python3 map/campaign/build_places.py            # places.csv, place_map.csv (re-run when batches land)
# campaign state
python3 map/campaign/build_state.py             # -> campaign.json, sentences.json  (about 10 s)
# publishable bundle (tilepack and tp_*.webp are already in dist/; rebuild with map/pack_tiles.py if needed)
python3 map/campaign/build_airfields.py        # -> airfields.json
python3 map/campaign/build_roads_layer.py      # -> roads_layer.json (after trace_roads.py)
cp map/campaign/index.html map/campaign/campaign.json map/campaign/sentences.json map/campaign/airfields.json map/campaign/roads_layer.json map/campaign/dist/
mkdir -p map/campaign/dist/geodata map/campaign/dist/hind1035 && cp -r map/geodata/{hillshade,landcover,contours.geojson,rivers.geojson} map/campaign/dist/geodata/ && cp -r map/hind1035/tiles_3L12 map/campaign/dist/hind1035/
```

`build_state.py [files...] [--seg extract/full/seg] [--out ...] [--sents ...]` takes any `.jsonl` files in the v0.2/v0.3 schema (default: the full run). It is re-runnable: unit aliases, parents, strengths and place maps are read at run time, so later versions of `units/*.csv` and `place_map.csv` are picked up by re-running it. It writes nothing under `extract/` or `units/`.

URL parameters: `?t=1942-01-07T08:30`, `&view=lat,lon,zoom`, `&panel=open`, `&force=closed`, `&key=open|closed`. Serve `dist/` (or `map/campaign/`, which falls back to `dist/tilepack.json`) with any static server. `sentences.json` (cited sentence texts, capped at 420 characters) loads lazily.

## What goes in

| step | rule |
|---|---|
| dates | own `d`; else the date of the preceding dated record of the same source within 12 sentences (`ctx_date`); else the record is left out. Kirby OCR days with a garbled leading digit (`gth` = 9th or 4th, `goth`, `grd`) are re-read against the neighbouring dated records and flagged `g_fixed` when changed. |
| times | clock, part of day (default hours), or none (12:00). JM-54/JM-107 clock times are read as Tokyo time and shifted -1h30 (`clock_jm_shifted`, unverified, low confidence, labelled "~"). |
| places | `place_map.csv` (raw string -> point, offsets and midpoints already applied), fallback `gazetteer.csv`. Places vaguer than 10 km are not used; fronts and force windows use only places within 5 km. Generic places ("the bridge", "the town", "the road") are read from the cited sentences and the three before them: the nearest named place, accuracy widened to 2.5 km, source sentence in `ctx_s`; otherwise dropped and counted. Bare milestones: 55-91 = Perak count; below 55 = KL count only on 8-12 Jan; 3-digit garbles ending in 3 or 4 (`414`, `444`) = N+0.5; other roads' milestones are not resolved. A place slot that names another unit ("left of 4 Norfolk") places the unit at that unit's latest position (accuracy +1 km, kind `rel`, dashed). |
| JACAR maps | `sources/jacar/*/positions.csv` (dated positions read off Japanese progress maps): Japanese rows with a `unit_id` become stated points (objective marks: order points), placed through `build_places.Resolver` (hand decisions in `JACAR_PLACE`), times in Malayan time (`time_malaya`, else a Tokyo clock − 1h30, else part of day / 12:00); each point keeps `jm` = item, ref, frame, sheet, reading conf. Route arrows, unit-less marks and Commonwealth rows are not imported; conf low does not set the J front. Same-day positions more than 10 km apart are listed in `coverage.jacar_maps.conflicts` (both kept). Report: `sources/jacar/positions_import.md`. `--no-jacar-maps` builds without them. |
| units | `units/resolve.py` with `aliases.csv` (person names by date). Sub-unit names (companies) resolve to the parent and are flagged `sub`; a unit's own position wins over its sub-unit's. |
| records used | `pos`, `mv` (destination, plus stated origin), `eng` (defender, and attacker unless the fight is artillery, air or mortar), `dem`, `ud` with a place, and `ord` with hold/occupy/relieve/block/delay/rest/deny/form (inferred positions, kept only if within 40 km of the unit's last stated position) or a move act (dashed arrows). |
| chronology | A stated position implying more than 80 km/day against the unit's other positions is flagged (orange ring, `jump`) and kept out of fronts, sectors and force windows. It is not deleted. |

## Layers

- **Units.** NATO-style symbols (see "Situation map rebuild"): blue rectangle Commonwealth, red diamond Japanese, echelon mark above. Latest position no older than 3 days (selectable up to 14); fades after 12 h and 36 h; label suffix "(2d)" is the age. Dashed frame = inferred (order or relative place); orange halo = contradicts the unit's chronology. At low zoom only larger echelons are drawn and labels are placed greedily from the largest echelon down, skipping overlaps.
- **Modelled positions** (checkbox "MODELLED", on by default). A unit with no stated or order-inferred position in the last 3 days is drawn as a hollow dotted ring, grey "~" label, popup badge MODELLED with its basis. Stated and inferred positions always win; the ring disappears as soon as the unit is observed. Rules, in order of anchor time (latest wins):
  1. **Carry-forward** from the last stated position, up to 10 days (label shows age). If the nearest parent in `oob_timeline.csv` (by date) has a newer stated position more than 30 km from where it was at the unit's last position, the unit is re-anchored to the parent (kind `parent`, low confidence, +5 km). Stopped by a stated loss of all / `eng` out = surrendered or overrun (`ended`). Commonwealth units last seen in Johore are not carried past 31 Jan across the Causeway.
  2. **Island dispositions** (`island_dispositions.csv`, written by `build_dispositions.py`): Commonwealth units on Singapore island are placed at their sector / position from the 8 Feb 1942 reconstruction (`sources/text/reconstructed/oob_1942-02-08.csv`, Percival, Kirby fold, Wigmore ch. 14, Prasad) and then as Wigmore ch. 15-17 / Percival state it changed (9-10 Feb Bulim and Kranji-Jurong lines, 11 Feb Reformatory road, Tomforce, Massy Force, 13 Feb perimeter, 14 Feb Mount Echo / Keppel Golf Links). Rows have unit, from/to date (blank to = until the next row), place, lat/lon read off the 1940s HIND sheet (acc_m 1-4 km, never finer), basis (`stated` / `assigned` sector centre / `derived` from right-left order, orders or inheritance), sentence ids or oob file line (`:L<n>`), conf. A row is an anchor of kind `disposition`: it beats carry-forward and the area table, and a newer stated observation beats it (anchor time = from_date 12:00). Battalions with no row of their own inherit the nearest brigade's row (jittered). Rows dated 1 Feb carry the 8 Feb disposition back to 1 Feb (flagged in `note`); 53 Bde / 15 Bde and Bidadari dates are assumed (5 Feb). A unit whose rows have all lapsed is carried (rule 1) but gets no area placement.
  2b. **Area assignment (fallback)**: `SECT_ASSIGN` in `build_state.py` (Northern / Western / Southern Area and Command Reserve; right/centre/left readings and place ids are this build's, from perc:3105-3125, wig14:248-256, prasad:5857-5878) places each formation and its descendants (oob_timeline) at the area's place with acc_m = area size and a small deterministic jitter, from **1 Feb 1942 (assumed: the despatch passages are undated)** for up to 15 days, only for units with no disposition row (HQs of 11 and 18 Div, III Corps, Singapore Fortress, 2/4 MG, 3 Cav). `SECT_SKIP` lists units that did not exist as such on the island (Laycol, Krohcol, Bancol, 22 Ind Bde, 6 Bde, 2 E Surrey, FMSVF 3 Sel / 3 NS, Anderson's Column). Johore forces (Westforce etc.) are carried at their stated place; children are not inherited.
  3. **Japanese**: `units/landings.csv` places units at their landing place from `land_date`; a Japanese unit with no newer observation advances along its axis at 12 km/day, never ahead of the J front (kind `advance`, low confidence).
  4. **Who is drawn**: only combat arms and formation HQs (no artillery, AA, coast, engineers, services; no company/battery). Battalion-level units only if they have at least one stated position in the campaign; units with none are drawn only as div / bde / fortress / regt / force (landing or area table) or as a **centroid** of their located subordinates (J: one is enough, C: two).
  The coverage readout (top left) splits units at 18:00 into stated / inferred / modelled per side.
- **Fronts.** Derived per axis. Axes are traced roads where one exists (Tapah - Labis) and straight segments between towns elsewhere, labelled as such in the popup. If `front_axes.json` exists (`{"<axis_id>": {"desc": str, "pts": [[lat, lon], ...], "straight": bool?}}`, ids as below) its `pts`/`desc` replace `AXES_DEF` for those axes (`--axes path` overrides the file); a missing or partial file falls back to `AXES_DEF`:

  | axis | course |
  |---|---|
  | `trunk` | Sadao - Jitra - Gurun - Ipoh - Tapah, then the traced road Tapah - Slim River - Kuala Lumpur - Gemas - Labis, then Yong Peng - Ayer Hitam - Johore Bahru - Singapore |
  | `kroh` | Patani - Betong - Kroh - Grik - Lenggong - Kuala Kangsar |
  | `kelantan` | Kota Bharu - Tanah Merah - Kuala Krai - Gua Musang - Kuala Lipis - Jerantut - Temerloh |
  | `pahang` | Kuantan - Maran - Temerloh - Bentong |
  | `east_coast` | Kuantan - Pekan - Endau - Mersing - Jemaluang - Kluang |
  | `coast` | Kuala Selangor - Klang - Port Dickson - Malacca - Muar - Batu Pahat - Pontian - Johore Bahru |
  | `kluang` | Labis - Paloh - Kluang - Rengam - Kulai |
  | `singapore` | Tanjong Murai - Bulim - Bukit Timah - Singapore |

  The **J front** (red bar) is the furthest chainage any stated Japanese observation within 15 km has reached, with an advance limit of 45 km/day between accepted observations (a first observation must be near the axis start; rejected ones are counted in `coverage.j_front_obs_rejected_speed_limit`). Air, naval, service units and area/army HQs do not set fronts. The **C front** (blue bar) is the most forward Commonwealth position (3 days or less) not behind the J front and within 150 km of it; it is shown only while a J front exists on that axis. Orange dashed = the gap. Stated front lines (`front_anchors.csv`: Percival 11 Feb and the 15 Feb cessation line, hand-read, coordinates about 3 km from memory of a modern map) are drawn dotted with cited sentences.
- **Moves.** Arrows from `mv` records for 18 h: solid = origin stated; dotted = origin is the previous stated position; dashed = order. Inferred arrows over 60 km (orders 40 km) are dropped.
- **Sectors.** Derived per day (12:00): for each corps, division, fortress, force, group and brigade, the convex hull (2.5 km margin) of the units that belonged to it that day and were located within 36 h. Parents come from `oob_timeline.csv` by date (undated rows are not applied; the units.csv parent is the base). Members further than 40 km from the median are left out; hulls wider than 90 km are not drawn (count in `coverage.sector_hulls_skipped_too_wide`). A selector chooses corps, division, or brigade/force level. These are not stated boundaries.
- **Force ratio J : C** is MODELLED, at 18:00 per axis within 40 km of the contact point (J front, else C front). Infantry, cavalry, armoured-car and mixed units count; tanks are counted separately. Strength is the latest stated value in `strength_timeline.csv` (men, all, officers+ORs, or a percentage of establishment) at +-15%, else establishment (`units.csv`, else a default for the echelon) at 60-100%. Commonwealth units more than 2 km behind the J front are listed as cut off. Click a row for the units counted. "!" = one side has no located infantry.
- **Line of communication** (off by default). Only a length: distance along the axis from its start (landing point) to the J front; on the trunk axis also from the C front to Singapore. No supply data. Captured ports, the sea route and rail capacity are not modelled.
- **Coverage readout** (top left, always visible): units placed at the slider time per side (stated / inferred / interpolated / modelled) and the day's position records used, dropped, and top drop reasons. The panel ("Map", collapsed by default) holds assumptions and overall coverage.

## Situation map rebuild (2026-12-19)

**Symbols.** Units are inline-SVG NATO / APP-6-style symbols drawn by the viewer (`symbol()` in `index.html`; no library).
- Commonwealth: a blue rectangle (friendly). Japanese: a red diamond (hostile).
- Branch icons: infantry, armour, recce/cavalry, artillery, engineers, machine gun, anti-aircraft, air, naval, HQ, combined arms.
- Echelon marks above the frame: I coy, II bn, III regt, X bde, XX div, XXX corps, XXXX army. A bracket marks a force / detachment / group.
- Provenance is shown by the frame:
  - stated: solid frame, full fill, fading after 12 h and 36 h;
  - inferred from an order or a relative place: dashed frame, half fill;
  - inferred enemy: fine dashes, nearly empty;
  - Japanese Wikipedia: pink frame;
  - MODELLED: grey dotted hollow frame, "~" label;
  - interpolated: long dashes, "→" label;
  - chronology jump: orange halo.
- "Symbols: dots" in the Map panel restores the old dots.

**Play / step.**
- ▶ plays; the step selector sets 1, 3, 6 or 24 h per tick; Space plays and the arrow keys step.
- Between two **stated** positions of the same unit at most **72 h** apart, the unit is interpolated, with a dotted trail.
  - The path follows the traced road network (`roads_layer.json`, Dijkstra; a junction snaps within 3 km). It falls back to a straight line if no road path is within 2.5 × the straight distance + 3 km.
  - Pairs implying more than 80 km/day, or less than 1.5 km apart, are not interpolated.
  - Modelled, inferred and Wikipedia positions are never interpolated and keep their own styles.
- Move arrows fade linearly over 36 h.

**Airfields** (`airfields.csv`, `airfield_events.csv`, `build_airfields.py` -> `airfields.json`).
- 21 aerodromes (RAF/RAAF, Japanese targets and the two Siamese fields at Singora and Patani). Positions come from the gazetteer and `map/jp_geog_1m/annotations.csv`.
- 41 dated status events, each cited by sentence id: in use, evacuated/abandoned, captured, used by the Japanese, Siamese.
- The icon shows the status on the slider date. A dashed ring marks an event date that is inferred, not stated. The popup quotes the sentences.

**Roads and railways.** See "Roads audit" below. `trace_roads.py` now:
- writes `parts` (road / rail / straight);
- takes `--only a,b` to re-trace some roads;
- reads `"kind": "rail"` for railways;
- reads `"tiles": "hind1035"` (or a 4th waypoint element `"sg"`) to trace Singapore roads on the 1945 3L/12 sheet at z14.

`build_roads_layer.py` writes `roads_layer.json` (the display / routing copy) with classes trunk / main / minor / rail / straight.

**Singapore detail.** From zoom 11.5 the island base is HIND 1035 sheet 3L/12 "Singapore & Johore Bahru" (4th edn 1945; `map/hind1035/`, checkpoint RMS 53 m).
- HIND 1076 is dimmed under it.
- A note warns that the sheet was revised from 1945 air photographs, so airstrips (e.g. Paya Lebar), camps, roads and reclamation may postdate Feb 1942.
- The JACAR 1:25k pipeline in `map/sg25k/` is tested but not built (optional overlay).

**Geodata** (`map/geodata/`, licences in its README). All are optional layers in the Map panel; a missing file disables its checkbox.
- Hillshade (Copernicus GLO-30, z6-11).
- Contours (100 m; 250 m above 500 m).
- Rivers derived from the DEM: 747 reaches, 16 named.
- MODERN land cover (ESA WorldCover 2021, labelled "not 1941").

**Legend.** The old key sat at the foot of the long collapsed panel, so it was invisible by default, and the panel's close button scrolled away with it. Many symbols had no entry.
- The key is now its own box (bottom right; `?key=open|closed`; closed by default on narrow screens).
- Its samples are drawn by the same symbol, line and airfield generators as the map.
- The panel header is sticky.

**Time consistency (fix, 2026-12-19).** The readout used to show the day's precomputed 18:00 counts ("units at 18:00") while the map drew units at the slider time. Modelled positions were a day bucket that could show an anchor up to 12 h ahead of the slider.
- The readout now counts the units placed at the slider time and shows that time.
- Modelled positions and the force table use the latest 18:00 snapshot at or before the slider. The force table says which one.
- The URL `view` is applied without animation, so the first render uses the right zoom.
- `test_time_sync.js` (Playwright) steps 3 h at a time. It asserts that the header time equals the slider time, that the step is exactly 3 h, that the header counts equal the drawn symbols, and that the force table date is right. Run it with `node map/campaign/test_time_sync.js [dist] [start] [steps]`, and set `LEAFLET_DIR` when cdnjs is unreachable.

**Place fixes (2026-12-19).**
- `gong_kedah` had RAF Alor Star's coordinates. The seed said "RAF Alor Star = Gong Kedah", which is wrong. It is now at the HIND "Gong Kedak Airfield" symbol (5.799 N 102.486 E), between Pasir Puteh and Kg Raja. The 1:1M sheet's JG0072 "Yong Kede" and JG0071 "hangars" mark the same field, but their placement there is shifted east into the sea.
- The new `alor_star_aerodrome` takes the Alor Star aerodrome and airfield strings and JM-54's "KEPARA-BATAS airfield".
- `niyor` moved from 2.18 N 103.75 E to the HIND "Niyor" beside the railway NNW of Kluang (2.095 N 103.285 E).
- `mengkibol` moved to the HIND Mengkibol estate label S of Kluang (2.008 N 103.300 E).
- The Kluang airfield in `airfields.csv` moved to the HIND symbol (2.059 N 103.298 E).
- Records moved:
  - C_80ATK (pra01:59) and C_FLTSQN (bpp3_02:19), 7 Dec: Gong Kedah, Kedah to Kelantan.
  - J_9BDE (jma02:375, j_unit_events:77) and C_5_11SIKH (pra06:15/29/31), 22-24 Jan: Niyor, about 47 km west.
  - C_1_13FFR (pra06:68/106): Mengkibol, 3 km.
  - C_2_10BAL (pra06:116), "the railway bridge": its context place is now Rengam rather than Mengkibol (both are named in prasad:5425).
  - No airfield events changed; only the Gong Kedah and Kluang icons moved.
- `build_places.py` was re-run on all batches, which adds 138 place strings, so 4 more observations are placed.

**Milestones (2026-12-19).**
- Bare milestones 55-91 are the Perak count: from Ipoh, increasing southwards. This is confirmed by the HIND 1035 3B/2 tactical pilot (branch `claude/tactical-sungkai`).
- The Perak anchors for MS 54-84 are now the pilot's 31 measured milestones (`milestones_sungkai_pilot.geojson`, read by `geo.py`). MS 88 stays a HIND 1076 reading.
- `milestones.csv` moved by 0-420 m. On the 1:253k trace the Slim road bridge falls at MS 76.3 (the pilot measures 76.16), and Trolak at MS 63.85 (pilot 63.75).
- Milestone positions in MS 54-84 now carry 1 km accuracy instead of 2.5 km. 16 observations moved, by a median of 405 m.
- The KL count (MS 0-52, 8-12 Jan only) is unchanged.
- The Kirby Map 16 note (`sources/text/kirby/map16_slim_river.md`) wrongly said "count from Kuala Lumpur"; it is corrected.

**Screenshots** (deviceScaleFactor 2, WebP q82) are in `shots/`: overview 7 Jan, Jitra 12 Dec, Slim River 7 Jan, Johore 18 Jan, Singapore 10 Feb on 3L/12, and Perak 2 Jan with hillshade, rivers and contours.

### Roads audit (2026-12-19)

The traced network was checked against the routes the campaign used and the HIND 1076 / 1035 sheets.

**Already present**
- West trunk road Sadao - Singapore.
- Kroh - Grik - Kuala Kangsar.
- Kota Bharu - Kuala Krai, with the railway on to Kuala Lipis - Temerloh.
- Kuantan - Maran - Temerloh - Bentong - KL.
- East coast Kuantan - Pekan, then Endau - Mersing - Jemaluang - Kluang. Pekan - Endau is straight: there was no road.
- West coast road.
- Labis - Kluang - Kulai, and Yong Peng - Kluang.
- Buloh and Klang roads.
- Singapore: Ama Keng - Bukit Timah, Jurong Road, Kranji.

**Gaps found and filled.** 30 new traced lines, all with a minimum share of on-ink pixels of 0.44 or more except where noted:

| group | added |
|---|---|
| Johore laterals | Muar - Parit Jawa - Semerah - Batu Pahat coast road (`muar_coast_bp`). Bakri - Parit Sulong - Yong Peng (`bakri_yong_peng`; the Parit Sulong - Yong Peng half is printed faint, 0.44 on ink). Batu Pahat - Ayer Hitam. Segamat - Jementah - Tangkak - Muar. Jemaluang - Kota Tinggi - Ulu Tiram - Johore Bahru. |
| Malacca / N. Sembilan | Tampin - Alor Gajah - Malacca. Seremban - Port Dickson. |
| Kedah / Perak / Selangor | Kroh - Baling - Kulim - Bukit Mertajam. Jitra - Kodiang - Kangar. Bidor - Telok Anson (0.47 on ink: part unmetalled). Kuala Selangor - Batang Berjuntai. |
| Pahang | Kuala Lipis - Raub - Bentong. Jerantut - Maran (the Kuala Lipis - Kuantan road). |
| Singapore (traced on HIND 1035 3L/12 at z14) | Lim Chu Kang Road. Mandai Road (faint, 0.13 on ink between waypoints read off the sheet). Thomson / Upper Thomson / Sembawang Road. Yio Chu Kang Road. Serangoon / Upper Serangoon to Ponggol. Changi Road. Keppel - Pasir Panjang - West Coast Road (0.24 on ink: the West Coast end is faint). Reformatory Road. Holland Road. Re-traced on 3L/12: Woodlands - Mandai - Bukit Panjang - Bukit Timah - Newton (trunk), Choa Chu Kang Road, Jurong Road, Kranji. |
| Railways (black ink) | West coast main line Padang Besar - Arau - Alor Star - Bukit Mertajam - Taiping - Ipoh - KL - Seremban - Gemas - Kluang - Layang Layang - Kulai - Johore Bahru - Tanjong Pagar (1003 km). Prai branch. East coast line Gemas - Temerloh - Jerantut - Kuala Lipis, and Kuala Krai - Pasir Mas - Tumpat. Branches to Telok Anson, Port Swettenham, Port Dickson and Malacca. |

**Remaining**
- `coast_road` (a front axis) still runs Muar - Bakri - Parit Sulong - Batu Pahat. It is a printed road, but the 1942 coast road is now `muar_coast_bp`. The axis was not changed, to keep fronts comparable.
- Pekan - Endau stays straight.
- Kluang - Paloh: the road beside the railway is faint (0.11 on ink).
- Minor estate roads, the Kranji - Jurong line tracks, and Singapore town streets are not traced.

The old traces were checked against the re-warped tiles (trunk_perak re-traced: median 38 m between vertices). The front axes were rebuilt with the trunk's new Singapore end and `campaign.json` regenerated (units unchanged; fronts and force rows shift slightly).

## Provenance classes and inferred enemy attribution

Every observation carries a `k`: `stated` (a record puts the unit at a place), `order` / `rel` (inferred from an order or a relative place), `inferred_enemy`, and the MODELLED layer (never an observation). Classes are never mixed in counts or styling.

**`inferred_enemy`** (new): ~600 position-bearing records name only "the enemy" / "the Japanese" / "enemy tanks" (alias class `generic`, side-level `J_GEN`). `units/enemy_attribution.py` infers the formation: record date + place -> nearest front axis and km -> rows of `units/j_axis_formations.csv` (axis, km window, date window, formation, level, cited sentence ids, conf; derived from stated J positions and corpus statements of campaign structure) -> `units/enemy_attribution.csv` (rid, role, surface, inferred_unit_id, alternatives, level, conf h/m/l, basis, method `enemy_inference`; unattributed rows keep a `reason`). Level follows the evidence (regiment/detachment only if it is the only formation there; division if two of its regiments share the axis). Several divisions on the same axis/date stay unattributed unless the cited sentences name exactly one of them (conf l) or exactly one has a stated observation within 24 h and 6 km (conf l). Remote fire (arty/air/mortar attackers) is not attributed. conf h needs a high-confidence table row AND a stated observation of that division within 24 h / 15 km AND a direct date and place.

`build_state.py` reads the CSV (`--no-inferred` ignores it). Rules: drawn as red hollow dots with a "?" label suffix; popup reads "INFERRED: the source says '<surface>'; attributed to <unit> because <basis>"; an inferred observation is dropped if the same unit has a stated one within 24 h; only conf h may advance the J front (and it duplicates the J_GEN observation already used, so fronts are unchanged in practice); coverage readout counts them separately per side (`inf_enemy_J/C`); fronts, force rows, sector hulls and tracks that include one carry `inf` and show "includes inferred enemy attribution". Panel toggle "INFERRED ENEMY" (default on) hides the dots and tracks; derived force/sector elements are computed at build time and stay, flagged. Modelled carry-forward never uses them as anchors.

Result on the current inputs: 626 generic references, 182 attributed (h 53, m 76, l 53; div 124, regt/det 46, tank bn 12), 47 kept after the 24 h rule (134 dropped as already stated). Japanese units placed per day (18:00): Dec 7.0 stated -> +1.0 inferred_enemy, Jan 7.4 -> +1.0, Feb 4.8 -> +0.0 (island references are mostly ambiguous between 5 Div, 18 Div and the Guards).

## Coverage (full run)

- 10,564 records; 6,184 position-bearing records dated in the window; **2,236 used** (pos 840, mv 532, ord 507, eng 312, dem 34, ud 6, relative pos 5); 481 undated left out; 1,620 inherit a date. 172 units have 1,891 positions (1,682 stated, 204 from orders, 5 relative); 295 moves drawn, 154 long inferred ones dropped.
- Units placed per day at 18:00 (3-day stale limit), mean and range:

  | period | Commonwealth | Japanese |
  |---|---|---|
  | 8-31 Dec | 20 (7-35) | 4 (2-7) |
  | 1-31 Jan | 31 (20-54) | 6 (2-9) |
  | 1-8 Feb | 4 (1-14) | 2 (0-8) |
  | 9-15 Feb | 46 (26-64) | 5 (2-7) |

- Main drop reasons: no unit resolved 807, no place named 635, vague place 550 + 421, mv without destination 450, place not in gazetteer 412 + not in place_map 205, milestone on another road 161, unit name in place slot 77, order destination too far 76, generic place with no context 47. Generic places read from context: 173. Kirby `g` days checked 82, re-read 8. 132 positions flagged by the chronology check.

## Known gaps and caveats

- **Japanese side is thin**: 2-9 units placed per day against 20-60 Commonwealth, from JM-54 (names such as "Takumi Detachment" and sea areas often do not resolve) and from Commonwealth accounts that mostly say "the Japanese". Fronts lean on generic `J_GEN` observations, and force ratios put one or two Japanese regiments against many Commonwealth battalions: indicative only.
  Stated + inferred only (the table above). With the modelled layer, 1-8 Feb shows C 4 stated + about 63 modelled (mean; 53-65), J 2 stated + about 8 modelled.
- **1-8 Feb gap**: few records are dated in the lull, so stated positions expire after 3 days; the gap is filled by the modelled layer (area table from an assumed 1 Feb date; Japanese from carry/advance). Island units sit at their recorded dispositions (`island_dispositions.csv`, battalion level where sources give it, otherwise the brigade sector centre); a few HQs still sit at area centres. The Japanese 5th, 18th and Guards Divisions appear only if they had a stated position within 10 days (Kluang / Johore Bahru / Tebrau on 30-31 Jan).
- **Generic "the Japanese" observations can be wrong**: the speed limit removes jumps but not a plausible-looking wrong place. Bombardment records no longer place the attacker (a 5 Feb shelling of Government House had put the J front in Singapore).
- **Straight-segment axes** put a front bar at the nearest point of a straight line, not on the road. Axes within 15 km share observations, so one observation can set fronts on two axes (Kuantan on `pahang` and `east_coast`).
- **place_map.csv** was built from fewer batches than the full run: 205 place strings are "not in place_map" until `build_places.py` is re-run; 412 more are unknown places (see GAZETTEER_REPORT.md). `modern_ref` coordinates there are unchecked against the HIND sheet.
- **Milestones** follow the earlier calibration (Perak count from Ipoh, KL count north of Kuala Lumpur); other roads (Singapore island, Johore, east coast) are not resolved.
- **JM clock times** (Tokyo time, shifted -1h30) are doubtful: JM-54's tank-company time at the Slim River bridge does not match Kirby. Marked low confidence.
- **Sectors** are hulls of sparse points; a division with two located units is a line or a capsule. Overlapping hulls in Singapore are unavoidable.
- **Force ratio** depends on strength_timeline coverage and on which units are located; an unlocated unit is simply absent.
- **Overlapping units** at one place are fanned out in a small spiral; dot positions within about 500 m of a place are not meaningful.
- **Order handling**: orders place a unit only for hold/occupy/etc. within 40 km of its last stated position; move/withdraw orders draw arrows only.
- Tiles come from the z11 pack (about 75 m/px); Singapore island from the 3L/12 pack to z15 (about 5 m/px source).
- **Interpolation** is visual only: it never feeds fronts, sectors or force ratios, and a unit whose two stated positions are on different road systems (e.g. across the Johore Strait) moves on a straight line.
- **Geodata are modern** (2010s DEM, 2021 land cover, DEM-derived river courses that can be km off in flat plains); the HIND sheets are the authority for 1941.
- **3L/12** checkpoint RMS 53 m from only 3 hill trigs; the sheet shows some 1942-45 works.

## Files

| file | what |
|---|---|
| `build_state.py` | records + places + units + OOB + strengths -> `campaign.json`, `sentences.json` |
| `island_dispositions.csv`, `build_dispositions.py` | Singapore island unit dispositions 1-15 Feb (rows are hand-transcribed in the script, which checks unit ids and sentence ids and writes the csv) |
| `front_anchors.csv` | hand-read stated front lines (id, date, side, order, place, lat/lon, acc_m, sentence ids) |
| `index.html` | the viewer (Leaflet 1.9.4 from cdnjs) |
| `places.csv`, `place_map.csv`, `build_places.py`, `places_seed.csv`, `place_alias.csv`, `place_fix.csv`, `GAZETTEER_REPORT.md` | gazetteer for the full run (method notes in `report_notes.md`; `fetch_wiki.py` refreshes `wiki_cache.json`) |
| `front_axes.json` (optional) | traced axes from another job, read by `build_state.py` if present |
| `roads.json`, `roads_waypoints.json`, `trace_roads.py` | roads traced on the HIND tiles (red road ink; thin black railway ink for the Kuala Krai - Temerloh line) between hand-placed waypoints: trunk Sadao - Singapore, Kroh, Kelantan, Pahang, east coast, west coast, Kluang and Singapore roads, plus Buloh and Klang roads. Only Pekan - Endau is straight |
| `front_axes.json`, `make_front_axes.py` | the eight front axes as single polylines (~300 m spacing) concatenated from `roads.json`, with traced_km / straight_km |
| `geo.py`, `milestones.csv`, `milestones_sungkai_pilot.geojson` | chainage and milestone helpers; Perak count anchors MS 54-84 from the HIND 1035 3B/2 pilot |
| `test_time_sync.js` | Playwright check that header, slider and drawn units agree |
| `gazetteer.csv`, `build_gazetteer.py` | prototype gazetteer; fallback only |
| `airfields.csv`, `airfield_events.csv`, `build_airfields.py` -> `airfields.json` | aerodromes and their dated, cited statuses |
| `build_roads_layer.py` -> `roads_layer.json` | display / routing copy of `roads.json` (classes trunk/main/minor/rail/straight) |
| `shots/` | screenshots (deviceScaleFactor 2) |
| `dist/` | `index.html`, `campaign.json`, `sentences.json`, `airfields.json`, `roads_layer.json`, `tilepack.json` (HIND 1076, z6-12); `tp_*.webp` and the `geodata/` and `hind1035/` copies are gitignored (rebuild with `map/pack_tiles.py` and the copy step under Build) |
