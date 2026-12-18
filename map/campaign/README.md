# Campaign-state prototype: Malaya, 7–14 January 1942

This is a date-slider Leaflet map on the HIND 1076 period map. It covers Slim River, the withdrawal through Kuala Lumpur, and the first Westforce contact at Gemencheh and Gemas. For each hour it shows:

- unit positions;
- the front on each road axis;
- movement arrows;
- command sectors;
- a modelled local force ratio.

Every element carries the source sentence ids it rests on, and a popup quotes their text. Anything inferred or modelled is drawn differently and labelled as such.

## Build

```sh
# 1. unit alias table and resolver (units/)
python3 units/build_aliases.py extract/pilot/gold_*.jsonl      # -> units/aliases.csv
python3 units/resolve.py extract/pilot/gold_*.jsonl            # report of unresolved names
# 2. roads traced on the period-map tiles (only needed if waypoints change; reads cache/ -> run isolated)
python3 -I map/campaign/trace_roads.py cache/maps/tiles map/campaign/roads_waypoints.json map/campaign/roads.json
# 3. gazetteer for every place string in the inputs
python3 map/campaign/build_gazetteer.py extract/pilot/gold_*.jsonl   # -> gazetteer.csv, milestones.csv
# 4. campaign state
python3 map/campaign/build_state.py extract/pilot/gold_*.jsonl       # -> campaign.json
# 5. publishable bundle
python3 -I map/pack_tiles.py cache/maps/tiles map/campaign/dist --groups 6-10 11
cp map/campaign/index.html map/campaign/campaign.json map/campaign/dist/
```

The pipeline accepts any set of `.jsonl` files in the v0.2 record schema. To switch to a full model extraction, point steps 1, 3 and 4 at those files instead of the gold files.

`dist/` holds only `index.html`, `campaign.json`, `tilepack.json` and `tp_*.webp`. The `tp_*.webp` bundles are not committed (see `dist/.gitignore`); rebuild them from `cache/` with step 5. To view it, serve `dist/` (or `map/campaign/`, which falls back to `dist/tilepack.json`) with any static server.

URL parameters:
- `?t=1942-01-07T08:30` sets the time.
- `&view=lat,lon,zoom` sets the view.
- `&panel=open` opens the options panel.

## Files

| file | what |
|---|---|
| `units/units.csv` | 108 units: id, side, short name, echelon, type, parent, establishment (men, tanks), source |
| `units/aliases.csv`, `build_aliases.py`, `resolve.py` | name → unit id rules: exact, OCR fixes, patterns, persons, sentence-range context rows, generic side |
| `gazetteer.csv` | every place string in the inputs: lat/lon, method, accuracy (m), milestone, note |
| `milestones.csv` | Perak-count MS 55–91 and KL-count MS 0–52 along the traced trunk road |
| `roads_waypoints.json`, `trace_roads.py`, `roads.json` | trunk road (Tapah–KL–Tampin–Gemas–Labis), Buloh and Klang roads, traced on the red road ink of the z12 tiles |
| `geo.py` | chainage, projection and milestone calibration helpers |
| `build_state.py` → `campaign.json` | units/tracks, fronts, moves, sectors, force, coverage, cited sentence texts |
| `index.html` | the viewer (Leaflet 1.9.4 from cdnjs) |

## Place gazetteer for the full extraction (places.csv, place_map.csv)

`build_places.py` resolves every distinct place string in `extract/runs/sonnet-v0.3-full/*.jsonl` (re-runnable while batches are still landing) to a canonical place id. It extends the prototype above: the prototype `BASE` places and the hand-read gold rows are reused as method `existing`. Inputs are `places_seed.csv` (hand place list), `place_alias.csv` (hand aliases for hard strings), `place_fix.csv` (HIND tile reads) and `wiki_cache.json` (`fetch_wiki.py`). Outputs are `places.csv`, `place_map.csv` and `GAZETTEER_REPORT.md` (coverage, top unresolved strings, conflicts; hand notes in `report_notes.md`).

```sh
python3 map/campaign/fetch_wiki.py          # only if new `wiki` titles were added to places_seed.csv
python3 map/campaign/build_places.py        # -> places.csv, place_map.csv, GAZETTEER_REPORT.md
```

## Layers and what they mean

- **Units.** Each dot is a unit's latest observation that is no more than 3 days old.
  - Colour: blue is Commonwealth, red is Japanese. Size scales with echelon.
  - Fading: dots fade after 12 h and again after 36 h. A label suffix "(2d)" gives the age in days.
  - Stated positions come from pos, mv (destination, plus origin when stated), eng (both parties at the engagement place), dem and ud (`loc`) records.
  - Dashed hollow dots with italic labels are INFERRED from an order (ord with hold, occupy, relieve, block, delay, rest, deny or form). An order places a unit only if the place is within 40 km of the unit's last stated position.
  - The popup gives:
    - the place and time;
    - the time quality: clock, JM-shifted clock, part of day, none (shown at 12:00), or a date inherited from context;
    - the gazetteer method and accuracy;
    - the unit name as written and how it was resolved;
    - the quoted sentences;
    - earlier observations.
  - Optional tracks join observations from the last 3 days.
- **Fronts** are DERIVED, not stated. They are worked out separately on four axes:
  - trunk: Tapah to Tampin on the traced road;
  - johore: Tampin to Labis, from 11 Jan;
  - coast: Kuala Selangor to Batu Pahat, as straight segments;
  - east: Kuantan to Bentong, as straight segments.

  Within 15 km of an axis:
  - The **J front** (red bar) is the furthest point down the axis that any stated Japanese observation has reached so far, generic "the Japanese" included. The road behind it is tinted red.
  - The **C front** (blue bar) is the most forward Commonwealth position no more than 3 days old that is not behind the J front.
  - The orange dashed stretch is the gap between the two.
  - Each bar's popup quotes the observation that set it.
- **Moves.** Arrows are drawn from mv records for 18 h after their time.
  - A solid arrow means the start was stated.
  - A dotted arrow means the start is the unit's previous stated position (inferred).
  - A dashed arrow is an order (ord move/withdraw/pursue…), not confirmed as carried out.
  - Inferred arrows longer than 60 km (40 km for orders) are dropped: they were mostly orders to distant destinations such as Singapore or Tampin.
- **Sectors** are HAND-DRAWN schematic outlines. Each cites the sentences that define it and is shown only for its period:

  | sector | period | sources |
  |---|---|---|
  | 12 Bde Trolak sector (MS 59.5–65) | 4–7 Jan | kirby1 4747, 4759–4761; perc 2099 |
  | 28 Bde Slim River sector (MS 65–77) | 4–7 Jan | kirby1 4747, 4762–4763; prasad 4236 |
  | KL trunk road sector (28 Bde) | 8–11 Jan | kirby1 4990; perc 2192–2194; prasad 4642–4650 |
  | KL central sector (15 Bde) | 8–11 Jan | same as KL trunk road |
  | KL coastal sector (Moir) | 8–11 Jan | same as KL trunk road |
  | Westforce | from 13 Jan | perc 2161; prasad 4796; kirby1 5176, 5178 |
  | 27 Aus Bde, 9 Div, 45 Bde (within Westforce) | from 13 Jan | perc 2161; prasad 4796; kirby1 5176, 5178 |
  | Eastforce (box only) | from 13 Jan | perc 2174 |

- **Force ratio J : C** is MODELLED. It is computed at 18:00 each day, per axis, within 40 km of the contact point (the J front, or the C front if there is no J front).
  - Each unit's latest position up to 3 days old is used, falling back to its brigade's or regiment's position.
  - Only infantry, cavalry, armoured cars and mixed detachments count. Tanks are counted separately.
  - Establishments come from units.csv:
    - Commonwealth battalion 800 (Australian 900);
    - Japanese regiment 2,600 (Kirby App. 15), battalion 867, tank regiment 57.
  - Low bound is 60% of establishment, high bound is 100%.
  - Stated strengths (ud men/all/off+ors; brigade totals spread pro rata) override the establishment at ±15%.
  - "Destroyed" losses set a unit to 0 (all) or 10% (most).
  - A few qualitative statements are turned into a share, cited in `QUAL` in build_state.py. For example, "12 Bde virtually ceased to exist" becomes 15%.
  - Commonwealth units more than 2 km behind the J front are listed as cut off and not counted.
  - The ratio band is J low / C high to J high / C low. "!" marks an axis where one side has no located infantry.
  - Click a row to list the units counted and the basis for each.

## Coverage (gold v1.1, 860 records incl. jm54 totals)

- Records:
  - 754 records fall in the 1–15 Jan window, including 111 whose date is inherited from the preceding dated record within 12 sentences.
  - 24 undated records are left out.
  - **342 records are used**: pos 140, mv 76, ord 58, eng 47, dem 6, ud 4 as positions plus 10 as strengths, and 3 "destroyed" losses.
- Positions:
  - **76 units have positions**, with 315 observations: 296 stated and 19 inferred from orders.
  - Time quality: 48 clock, 22 JM clock (shifted), 44 part of day, 183 untimed (12:00), 18 with an inherited date.
  - Place accuracy: ≤500 m 43, ≤1.5 km 178, ≤3 km 61, ≤10 km 33.
- Units observed per day (stated in brackets) and units with an own position no more than 3 days old at 18:00:

  | date | observed (stated) | C | J | current at 18:00 |
  |---|---|---|---|---|
  | 7 Jan | 22 (22) | 17 | 5 | 29 |
  | 8 Jan | 25 (23) | 22 | 3 | 44 |
  | 9 Jan | 20 (19) | 18 | 2 | 46 |
  | 10 Jan | 20 (19) | 16 | 4 | 39 |
  | 11 Jan | 23 (21) | 17 | 6 | 35 |
  | 12 Jan | 16 (15) | 12 | 4 | 39 |
  | 13 Jan | 10 (10) | 9 | 1 | 39 |
  | 14 Jan | 27 (27) | 22 | 5 | 42 |

- Gazetteer: 321 rows.
  - Methods: HIND map reading 101, modern coordinates 57, Perak milestone 43, KL milestone 9, midpoint 29, offset 21, road offset 13, unresolved 48.
  - Unresolved rows are mostly regions ("Johore"), place lists, order lines and vague phrases; each carries a note.
  - Accuracy: ≤500 m 22, ≤1.5 km 125, ≤3 km 72, ≤10 km 34, >10 km 20 (these are not used as positions).
- 43 moves are drawn (41 stated, 2 orders). 32 inferred long arrows are dropped.

## Known gaps and caveats

- **Milestone counts differ from the brief.** The Slim River milestones count from **Ipoh**, increasing southwards, not from Kuala Lumpur.
  - The HIND sheet prints MS 56 at Sungkai and MS 88 at Tanjong Malim. Kirby Map 16 puts the Slim River bridge at MS 76 and "Tg Malim 11 m" beyond MS 79.
  - South of Tanjong Malim the count is from KL.
  - Checks: Trolak at MS 63.5 lands about 600 m from the HIND village. Kampong Slim at MS 70 lands at the Kg Bantang bend.
  - `milestones.csv` holds both counts.
- **JM-54 times** are assumed to be Tokyo time and shifted −1h30. This is unverified. JM-54's "1330" for the tank company at the Slim River bridge becomes 12:00, but Kirby has the tanks there at about 08:30–08:40. So JM clock times may be report times, or the offset may be wrong.
- **Japanese positions are thin**: 1–6 units observed per day, against 9–22 Commonwealth. Fronts lean on generic "the Japanese/enemy" observations. The Japanese side of every force ratio is effectively one regiment-sized formation plus tanks, so the ratios are indicative at best. The 7 Jan trunk row shows C = 0: every 11 Div unit near the contact is behind the J front, which is accurate for the evening after Slim River.
- **East axis** has almost no data. Only one 9 Div position (Bentong) and no Japanese positions fall on it.
- The **coast axis** and **east axis** are straight segments between towns, not traced roads.
- **Inconsistent fronts on 14 Jan**: the trunk J front rests on JM-54 "RANSU", read as Rantau (a guess, ±4 km). That puts it behind the johore-axis J front (Mukaide at Gemencheh), because the two axes take their observations independently.
- **Modern coordinates** (57 gazetteer rows, mostly coast and east-coast towns and Johore) have not been checked against the period map.
- **Generic placements**: "the bridge", "the town", "the airfield" and similar strings are placed by sentence-range context rows. Relations such as "north of", "between" or "10 km from" are not modelled. The point is the named place, and the popup says so.
- **Order handling**: orders to move or withdraw draw only arrows, never positions. A unit's position does not change until a stated record moves it, so units can lag their real withdrawals by a day or more. This is visible as label ages, e.g. "(2d)".
- **Overlapping units** at the same place are fanned out in a small spiral, so dot positions within about 500 m of a place are not meaningful.
- **Sectors** are schematic outlines. Their widths and the southern limit of the Slim River sector are assumptions, noted in each popup.
- **Tiles**: rasterio is not installed, so the warped GeoTIFFs in cache/maps/warped were not used. Road tracing and checks use the z12 WebP tiles. The viewer bundle stops at z11 (about 75 m/px) to keep `dist/` near 12 MB.
