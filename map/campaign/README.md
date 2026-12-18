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
cp map/campaign/index.html map/campaign/campaign.json map/campaign/sentences.json map/campaign/dist/
```

`build_state.py [files...] [--seg extract/full/seg] [--out ...] [--sents ...]` takes any `.jsonl` files in the v0.2/v0.3 schema (default: the full run). It is re-runnable: unit aliases, parents, strengths and place maps are read at run time, so later versions of `units/*.csv` and `place_map.csv` are picked up by re-running it. It writes nothing under `extract/` or `units/`.

URL parameters: `?t=1942-01-07T08:30`, `&view=lat,lon,zoom`, `&panel=open`, `&force=closed`. Serve `dist/` (or `map/campaign/`, which falls back to `dist/tilepack.json`) with any static server. `sentences.json` (cited sentence texts, capped at 420 characters) loads lazily.

## What goes in

| step | rule |
|---|---|
| dates | own `d`; else the date of the preceding dated record of the same source within 12 sentences (`ctx_date`); else the record is left out. Kirby OCR days with a garbled leading digit (`gth` = 9th or 4th, `goth`, `grd`) are re-read against the neighbouring dated records and flagged `g_fixed` when changed. |
| times | clock, part of day (default hours), or none (12:00). JM-54/JM-107 clock times are read as Tokyo time and shifted -1h30 (`clock_jm_shifted`, unverified, low confidence, labelled "~"). |
| places | `place_map.csv` (raw string -> point, offsets and midpoints already applied), fallback `gazetteer.csv`. Places vaguer than 10 km are not used; fronts and force windows use only places within 5 km. Generic places ("the bridge", "the town", "the road") are read from the cited sentences and the three before them: the nearest named place, accuracy widened to 2.5 km, source sentence in `ctx_s`; otherwise dropped and counted. Bare milestones: 55-91 = Perak count; below 55 = KL count only on 8-12 Jan; 3-digit garbles ending in 3 or 4 (`414`, `444`) = N+0.5; other roads' milestones are not resolved. A place slot that names another unit ("left of 4 Norfolk") places the unit at that unit's latest position (accuracy +1 km, kind `rel`, dashed). |
| units | `units/resolve.py` with `aliases.csv` (person names by date). Sub-unit names (companies) resolve to the parent and are flagged `sub`; a unit's own position wins over its sub-unit's. |
| records used | `pos`, `mv` (destination, plus stated origin), `eng` (defender, and attacker unless the fight is artillery, air or mortar), `dem`, `ud` with a place, and `ord` with hold/occupy/relieve/block/delay/rest/deny/form (inferred positions, kept only if within 40 km of the unit's last stated position) or a move act (dashed arrows). |
| chronology | A stated position implying more than 80 km/day against the unit's other positions is flagged (orange ring, `jump`) and kept out of fronts, sectors and force windows. It is not deleted. |

## Layers

- **Units.** Blue Commonwealth, red Japanese, size by echelon. Latest position no older than 3 days (selectable up to 14); fades after 12 h and 36 h; label suffix "(2d)" is the age. Dashed hollow dot = inferred (order or relative place); orange ring = contradicts the unit's chronology. At low zoom only larger echelons are drawn and labels are placed greedily from the largest echelon down, skipping overlaps.
- **Fronts.** Derived per axis. Axes are traced roads where one exists (Tapah - Labis) and straight segments between towns elsewhere, labelled as such in the popup:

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
- **Coverage readout** (top left, always visible): units placed at 18:00 per side (observed that day in brackets) and the day's position records used, dropped, and top drop reasons. The panel ("Map", collapsed by default) holds assumptions and overall coverage.

## Coverage (full run)

- 10,564 records; 6,184 position-bearing records dated in the window; **2,236 used** (pos 840, mv 532, ord 507, eng 312, dem 34, ud 6, relative pos 5); 481 undated left out; 1,620 inherit a date. 172 units have 1,891 positions (1,682 stated, 204 from orders, 5 relative); 295 moves drawn, 154 long inferred ones dropped.
- Units placed per day at 18:00 (3-day stale limit), mean and range:

  | period | Commonwealth | Japanese |
  |---|---|---|
  | 8-31 Dec | 20 (7-35) | 4 (2-7) |
  | 1-31 Jan | 31 (20-54) | 6 (2-9) |
  | 1-8 Feb | 4 (1-14) | 3 (0-8) |
  | 9-15 Feb | 46 (26-64) | 5 (2-7) |

- Main drop reasons: no unit resolved 807, no place named 635, vague place 550 + 421, mv without destination 450, place not in gazetteer 412 + not in place_map 205, milestone on another road 161, unit name in place slot 77, order destination too far 76, generic place with no context 47. Generic places read from context: 173. Kirby `g` days checked 82, re-read 8. 132 positions flagged by the chronology check.

## Known gaps and caveats

- **Japanese side is thin**: 2-9 units placed per day against 20-60 Commonwealth, from JM-54 (names such as "Takumi Detachment" and sea areas often do not resolve) and from Commonwealth accounts that mostly say "the Japanese". Fronts lean on generic `J_GEN` observations, and force ratios put one or two Japanese regiments against many Commonwealth battalions: indicative only.
- **1-8 Feb gap**: few records are dated in the lull, and positions expire after 3 days, so units placed on 31 Jan vanish by 3 Feb. Use the 7- or 14-day age option to see last-known positions.
- **Generic "the Japanese" observations can be wrong**: the speed limit removes jumps but not a plausible-looking wrong place. Bombardment records no longer place the attacker (a 5 Feb shelling of Government House had put the J front in Singapore).
- **Straight-segment axes** put a front bar at the nearest point of a straight line, not on the road. Axes within 15 km share observations, so one observation can set fronts on two axes (Kuantan on `pahang` and `east_coast`).
- **place_map.csv** was built from fewer batches than the full run: 205 place strings are "not in place_map" until `build_places.py` is re-run; 412 more are unknown places (see GAZETTEER_REPORT.md). `modern_ref` coordinates there are unchecked against the HIND sheet.
- **Milestones** follow the earlier calibration (Perak count from Ipoh, KL count north of Kuala Lumpur); other roads (Singapore island, Johore, east coast) are not resolved.
- **JM clock times** (Tokyo time, shifted -1h30) are doubtful: JM-54's tank-company time at the Slim River bridge does not match Kirby. Marked low confidence.
- **Sectors** are hulls of sparse points; a division with two located units is a line or a capsule. Overlapping hulls in Singapore are unavoidable.
- **Force ratio** depends on strength_timeline coverage and on which units are located; an unlocated unit is simply absent.
- **Overlapping units** at one place are fanned out in a small spiral; dot positions within about 500 m of a place are not meaningful.
- **Order handling**: orders place a unit only for hold/occupy/etc. within 40 km of its last stated position; move/withdraw orders draw arrows only.
- Tiles come from the z11 pack (about 75 m/px).

## Files

| file | what |
|---|---|
| `build_state.py` | records + places + units + OOB + strengths -> `campaign.json`, `sentences.json` |
| `front_anchors.csv` | hand-read stated front lines (id, date, side, order, place, lat/lon, acc_m, sentence ids) |
| `index.html` | the viewer (Leaflet 1.9.4 from cdnjs) |
| `places.csv`, `place_map.csv`, `build_places.py`, `places_seed.csv`, `place_alias.csv`, `place_fix.csv`, `GAZETTEER_REPORT.md` | gazetteer for the full run (method notes in `report_notes.md`; `fetch_wiki.py` refreshes `wiki_cache.json`) |
| `roads.json`, `roads_waypoints.json`, `trace_roads.py`, `geo.py`, `milestones.csv` | trunk road traced on the HIND tiles, chainage and milestone helpers |
| `gazetteer.csv`, `build_gazetteer.py` | prototype gazetteer; fallback only |
| `dist/` | `index.html`, `campaign.json`, `sentences.json`, `tilepack.json`; `tp_*.webp` are not committed (rebuild with `map/pack_tiles.py`) |
