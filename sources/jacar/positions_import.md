# JACAR progress-map positions → campaign map (2026-12-19)

Input: `sources/jacar/*/positions.csv` (7 items, 194 rows). Imported by `map/campaign/build_state.py` (`load_jacar_positions`,
`merge_jacar_maps`) into `map/campaign/campaign.json` as track points of the Japanese units; counts below are from
`coverage.jacar_maps` of that build. `map/campaign/dist/` was not rebuilt.

## Rules
- Japanese rows with a `unit_id` only. `objective` marks become k=order points (inferred), all others k=stated.
- Places: `place_en` through the places gazetteer (`build_places.Resolver`: place_alias.csv, places.csv), then `place_as_written`;
  hand decisions in `JACAR_PLACE` (build_state.py) for labels the gazetteer gets wrong. Places vaguer than 10 km are not used;
  Singapore-map rows must resolve inside Singapore / south Johore. Route arrows (`arrow_from_to`) are not points and are not imported.
- Times: `time_malaya` when given; else a clock in `time_as_written` is Tokyo time and shifted −1h30 (Tokyo = Malaya + 1:30);
  else a part of the day (黎明 06:30, 早朝 06:00, 夕 18:30, 夜 22:00, 夜半 00:00); else 12:00. Of the 44 rows with `time_as_written` and no
  `time_malaya`, only two carry a clock, both with an illegible hour digit (Patani 0?30, Kota Bharu 0?00, map_campaign_progress):
  their `time_malaya` now records the conversion ('?:00' / '?:30', hour illegible) and they are placed at 12:00. The rest are day
  or part-of-day marks and need no conversion.
- Provenance on every point: `id` = jacar:REF@FRAME, `jm` = item, ref, frame, sheet, reading conf, kind, unit/place/time as written,
  source row; the cited text is in sentences.json. Same unit, day and place on two maps → one point, both rows cited (`jm_also`).
- Conf low readings are kept (flagged) but do not set the J front; JACAR points are not dropped against the extraction.

## Counts
- Rows: 194 (J 95, C/blank 99).
- **Imported: 46** points (38 stated, 8 order; conf high 22, med 19, low 5) on 16 units.
- Not imported, not Japanese: 99
- Not imported, no unit id: 33
- Not imported, unplaced: 6
- Not imported, duplicate: 6
- Not imported, route arrow: 4
- **Unplaced: 6** (below). Conflicts over 10 km with another position of the same unit on the same day: **11 pairs, 7 JACAR points** (below).
- The 6 Japanese Wikipedia (secondary_ja) points now within 24 h of a JACAR stated point are dropped by the existing rule; 3 more chronology
  `jump` flags (2 on JACAR points: J_18DIV Kluang 31 Jan, J_42INF Betong 11 Dec).

## Unplaced (Japanese rows with a unit id)
| row | unit | date | place | why |
|---|---|---|---|---|
| map_campaign_progress:7 | J_5DIV | 1941-12-10 | Thai-Kedah frontier (國境) | place too vague (40 km: kedah) |
| map_campaign_progress:16 | J_11INF | 1942-01-09 | Selangor coast () | place too vague (40 km: selangor) |
| map_malaya_progress:14 | J_5DIV | 1942-02-08 | Johore Strait NW () | place too vague (15 km: johore_strait) |
| map_sg_island_progress:24 | J_18DIV | 1942-02-15 | Tg Berlayer () | Tanjong Berlayer (W of Keppel Harbour): not in the gazetteer |
| map_takumi:7 | J_56INF | 1941-12-08 | Nasu creek (那須川) | 'Nasu' creek (island ニ) near Sabak: not in the gazetteer |
| map_takumi:8 | J_56INF | 1941-12-08 | creek island () | creek island off the Kota Bharu beaches: not identified (the gazetteer would match Singapore island) |

Japanese rows without a unit id (33: axes, front lines, ships, the surrender mark) and the 4 route arrows are listed in
`coverage.jacar_maps.skipped_rows`; give them a `unit_id` in the positions.csv to import them.

## Conflicts (> 10 km, same unit, same day; both kept)
| unit | day | JACAR point | other position | km |
|---|---|---|---|---|
| J_5DIV | 1942-01-07 | Slim (jacar:C14110792900@1785, map_malaya_progress/positions.csv:10) | TROLAK (stated jma02.jsonl:228) | 11.8 |
| J_5DIV | 1942-01-11 | Kuala Lumpur (jacar:C14110770200@0101, map_campaign_progress/positions.csv:17) | RAWANG (stated jma02.jsonl:232) | 23.4 |
| J_5DIV | 1942-02-08 | Johore shore W of Skudai (jacar:C14110793700@1859, map_sg_island_progress/positions.csv:2) | Johore Strait / NW Singapore Island (Sarimbun) (secondary_ja j_unit_events.csv:99) | 12.9 |
| J_56INF | 1941-12-08 | Sabak beach spit (jacar:C14110753900@0465, map_takumi/positions.csv:3) | Kota Bharu (secondary_ja j_unit_events.csv:4) | 10.9 |
| J_56INF | 1941-12-08 | Sabak beach spit (jacar:C14110753900@0465, map_takumi/positions.csv:3) | Kota Bharu airfield (secondary_ja j_unit_events.csv:7) | 10.9 |
| J_25ARMY | 1942-01-31 | Johore Bahru (jacar:C14110770200@0102, map_campaign_progress/positions.csv:29) | Kluang (secondary_ja j_unit_events.csv:95) | 80.1 |
| J_18DIV | 1942-01-31 | Kluang (jacar:C14110792900@1787, map_malaya_progress/positions.csv:13) | the Sungei Skudai area (stated kir07.jsonl:56) | 67.3 |
| J_18DIV | 1942-01-31 | Kluang (jacar:C14110792900@1787, map_malaya_progress/positions.csv:13) | the area of the Sungei Skudai (stated wgm09.jsonl:1) | 67.3 |
| J_18DIV | 1942-01-31 | Kluang (jacar:C14110792900@1787, map_malaya_progress/positions.csv:13) | Fort CHANGI (order jma03.jsonl:170) | 103.0 |
| J_18DIV | 1942-02-08 | W Johore shore opposite Tg Murai (jacar:C14110793700@1862, map_sg_island_progress/positions.csv:5) | the southern area of the PERUMA [sic?] River (stated jma03.jsonl:193) | 20.7 |
| J_18DIV | 1942-02-08 | W Johore shore opposite Tg Murai (jacar:C14110793700@1862, map_sg_island_progress/positions.csv:5) | the southern area of the PERUMA [sic?] River (stated jma03.jsonl:194) | 20.7 |

Likely readings (editorial, not checked; nothing changed): Slim / Trolak and Kuala Lumpur / Rawang set the map's day-mark for the
division against the leading element in JM-54; on 31 Jan the map marks the formation front or main body (25 Army at Johore Bahru, 18 Div
at Kluang) where the other sources give the HQ (Kluang, Japanese Wikipedia) or the lead (Sungei Skudai, Kirby / Wigmore), and Fort
Changi is an order objective; 18 Div on 8 Feb 'the southern area of the PERUMA [sic?] River' is a doubtful extraction place; J_56INF on
8 Dec is the landing beach against Japanese Wikipedia's day objective (Kota Bharu, the airfield).

## Imported points
| unit | time (Malaya) | k | place | ref | conf |
|---|---|---|---|---|---|
| J_114INF | 1942-02-09 12:00 | stated | Tg Kliang - Sarimbun | jacar:C14110793700@1862 | med |
| J_11INF | 1941-12-30 12:00 | stated | Lumut | jacar:C14110792900@1785 | med |
| J_18DIV | 1942-01-31 12:00 | stated | Kluang | jacar:C14110792900@1787 | high |
| J_18DIV | 1942-02-08 12:00 | stated | W Johore shore opposite Tg Murai | jacar:C14110793700@1862 | med |
| J_18DIV | 1942-02-13 12:00 | stated | Pasir Panjang Village / Buona Vista | jacar:C14110793700@1866 | med |
| J_18DIV | 1942-02-14 12:00 | stated | Pasir Panjang Est | jacar:C14110793700@1866 | med |
| J_21BDE | 1942-02-08 22:50 | stated | Johore Strait W of S. Buloh | jacar:C14110793700@1859 | med |
| J_23BDE | 1942-02-08 22:40 | stated | Tg Murai - Sarimbun | jacar:C14110793700@1862 | low |
| J_25ARMY | 1942-01-31 12:00 | stated | Johore Bahru | jacar:C14110770200@0102 | high |
| J_42INF | 1941-12-08 12:00 | stated | Patani | jacar:C14110770000@0096 | high |
| J_42INF | 1941-12-11 09:30 | stated | Betong | jacar:C14110792900@1785 | med |
| J_42INF | 1941-12-15 12:00 | stated | Kroh | jacar:C14110770200@0103 | high |
| J_4GDS | 1942-01-21 12:00 | stated | S of Parit Sulong | jacar:C14110770100@0098 | med |
| J_55INF | 1942-01-20 12:00 | order | Mersing | jacar:C14110770200@0102 | high |
| J_56INF | 1941-12-08 00:40 | stated | Sabak beach spit | jacar:C14110753900@0465 | high |
| J_56INF | 1941-12-08 12:00 | stated | Kota Bharu | jacar:C14110770000@0096 | high |
| J_56INF | 1941-12-08 21:00 | stated | Kota Bharu airfield | jacar:C14110753900@0467 | high |
| J_56INF | 1941-12-08 22:30 | order | Kota Bharu airfield | jacar:C14110753900@0467 | high |
| J_56INF | 1941-12-19 12:00 | stated | Kuala Krai | jacar:C14110770200@0101 | high |
| J_56INF | 1941-12-31 12:00 | order | Kuantan | jacar:C14110770200@0101 | high |
| J_56INF | 1942-01-03 12:00 | order | Kuantan | jacar:C14110792900@1785 | high |
| J_5DIV | 1941-12-08 12:00 | stated | Singora | jacar:C14110770000@0096 | high |
| J_5DIV | 1941-12-12 12:00 | stated | Jitra | jacar:C14110770200@0103 | med |
| J_5DIV | 1941-12-13 12:00 | stated | Alor Star | jacar:C14110770200@0103 | med |
| J_5DIV | 1941-12-19 12:00 | order | Penang | jacar:C14110792900@1785 | high |
| J_5DIV | 1941-12-28 12:00 | stated | Ipoh | jacar:C14110770200@0104 | high |
| J_5DIV | 1942-01-07 12:00 | order | Slim River | jacar:C14110770200@0104 | high |
| J_5DIV | 1942-01-07 12:00 | order | Slim | jacar:C14110792900@1785 | high |
| J_5DIV | 1942-01-11 12:00 | stated | Kuala Lumpur | jacar:C14110770200@0101 | high |
| J_5DIV | 1942-01-25 12:00 | stated | Kluang | jacar:C14110770200@0102 | high |
| J_5DIV | 1942-02-08 12:00 | stated | Johore shore W of Skudai | jacar:C14110793700@1859 | med |
| J_5GDS | 1942-01-15 09:30 | stated | Muar river | jacar:C14110770100@0100 | med |
| J_5GDS | 1942-01-18 12:00 | stated | Bakri | jacar:C14110770100@0099 | high |
| J_5GDS | 1942-01-20 12:00 | stated | Bukit Pelandok [?] | jacar:C14110770100@0098 | med |
| J_9BDE | 1942-02-08 22:50 | stated | Johore Strait opposite S. Buloh | jacar:C14110793700@1859 | med |
| J_IGD | 1941-12-23 12:00 | stated | Haadyai | jacar:C14110792900@1785 | high |
| J_IGD | 1942-01-14 12:00 | stated | Malacca | jacar:C14110770200@0104 | med |
| J_IGD | 1942-02-09 21:15 | stated | Kranji - Causeway | jacar:C14110793700@1859 | med |
| J_IGD | 1942-02-09 22:00 | stated | Kranji | jacar:C14110792900@1787 | low |
| J_IGD | 1942-02-11 12:00 | stated | Woodlands - Mandai | jacar:C14110793700@1863 | low |
| J_IGD | 1942-02-13 12:00 | stated | Thomson Road Village | jacar:C14110793700@1863 | med |
| J_IGD | 1942-02-14 12:00 | stated | Paya Lebar | jacar:C14110793700@1867 | med |
| J_IGD | 1942-02-15 12:00 | stated | Geylang | jacar:C14110793700@1867 | low |
| J_III_4GDS | 1942-01-20 18:30 | stated | Parit Sulong | jacar:C14110770100@0098 | high |
| J_UBIN | 1942-02-07 23:05 | stated | Tg Gemok -> Pulau Ubin | jacar:C14110793700@1864 | med |
| J_UBIN | 1942-02-08 12:00 | order | Pulau Ubin | jacar:C14110793700@1864 | low |
