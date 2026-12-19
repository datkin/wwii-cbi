# Japanese Wikipedia events on the campaign map (k=secondary_ja)

Source: `sources/jawiki/j_unit_events.csv` (113 rows; Japanese Wikipedia, CC BY-SA, summarising Senshi Sōsho). Built by `map/campaign/build_state.py` (`load_jawiki`, `Builder.merge_secondary_ja`); `--no-jawiki` builds without it. This is a **secondary source**: the quotes were checked against the articles, but the articles were **not** checked against Senshi Sōsho itself.

## Rules

- A separate provenance class `secondary_ja`, labelled "Japanese Wikipedia, after Senshi Sōsho". On the map it is a solid red dot with a pink outline and a "w" after the label. It has its own legend entry and panel toggle (`lyJaW`). The popup shows detail_en, quote_ja, cites, the article and conf. Each row is also added to sentences.json as `j_unit_events.csv:<line>`, so the existing quote code works.
- Precedence: if the same unit has a stated or order observation within 24 h, that observation wins and the row is dropped (counted). A secondary_ja row beats inferred_enemy: an inferred_enemy observation of the same unit within 24 h is dropped. Units placed by secondary_ja are not modelled that day.
- Only conf h rows can set the J front. Fronts, sectors and force rows that use a secondary_ja row carry an `sj` flag (⚑w). The island row is also flagged when a unit is counted with its division only because a secondary_ja row shows it was in Malaya.
- Places go through `build_places.Resolver` (place_alias.csv, then places.csv). Before resolving, quotes, bracketed notes and "(as printed…)" notes are stripped. Eleven rows needed a hand decision; these are in `JAWIKI_PLACE` in build_state.py. One alias was added to place_alias.csv: `kampong kuala dipang` → dipang.
- Skipped rows: places outside the bounding box lat 1.1–10.7, lon 99.0–104.6 (Malaya, Singapore, southern Thailand); places vaguer than 10 km; unidentified places; multi-place strings. Two multi-place rows were kept with a single place: the 6 Tk attack is placed at Trolak (the start of the attack), and the 5 Div crossing at Sarimbun (the landing area the row names).
- Time: a row with only a date is placed at 12:00. If the detail says "night of <that day>", it is placed at 22:00. Clock times in the detail are **not** used, because Senshi Sōsho uses Tokyo time and they were not converted. For a date range, landed/attacked rows use the start date and captured/advanced_to rows use the end date; any other event with a date range is skipped.
- Unit ids: J_KAWAMURA → J_9BDE and J_KAWAGUCHI → J_35BDE. The other unknown ids (J_5DIV_RAIL, J_25ARMY_ARTY, J_3TKBDE) are skipped.

## Counts

- Rows: 113. Placed: 73. Dropped because a stated or order observation of the same unit falls within 24 h: 40. **Kept on the map: 33** (conf h 27, m 5, l 1). Skipped: 40.
- Skipped, by reason: multi-place / range 10; place unidentified 6; duplicate row 5; outside the theatre 5; no place 4; place too vague 4; unit not in units.csv 3; date range, event not landed/attacked/captured/advanced_to 2; outside the map window 1.
- Inferred-enemy observations kept: 47 before, 32 after. 15 were dropped because a secondary_ja row of the same unit falls within 24 h.
- Flags: 5 J-front keys set by a secondary_ja row, 25 sector-days and 50 force rows.

### Skipped rows

| line | unit | date | place_en | event | reason |
|---|---|---|---|---|---|
| 5 | J_56INF | 1941-12-08 | Kota Bharu | other | duplicate of an earlier row (same unit, day and place) |
| 6 | J_56INF | 1941-12-08 | Kota Bharu | landed | duplicate of an earlier row (same unit, day and place) |
| 11 | J_56INF | 1941-12-18 | Nal River south bank (N of Kuala Krai) | captured | place not identified / not in the gazetteer (unknown place: Nal) |
| 13 | J_56INF | 1941-12-22 | Kuala Krai to Kuantan | advanced_to | multi-place range: the move only began that day; Kuantan was reached 31 Dec |
| 17 | J_56INF | 1941-12-08 | Kota Bharu | landed | duplicate of an earlier row (same unit, day and place) |
| 19 | J_55INF | 1941-12-14 | (planned Kuantan landing) | other | planned, not carried out: no position |
| 20 | J_55INF | 1941-12-28 | Kota Bharu | landed | duplicate of an earlier row (same unit, day and place) |
| 21 | J_55INF | 1942-01-08 | Kuantan to Mersing | other | multi-place range: ordered toward Mersing (an order, not a position) |
| 26 | J_114INF | 1942-01-09 | Canton (Humen) | other | outside Malaya / Singapore / southern Thailand |
| 28 | J_18DIV | 1941-11 |  | other | no place |
| 29 | J_KAWAGUCHI | 1941-12-16 | Miri, Seria (British Borneo) | landed | multi-place string |
| 30 | J_KAWAGUCHI | 1941-12-13 | Cam Ranh Bay | other | outside Malaya / Singapore / southern Thailand |
| 31 | J_KAWAGUCHI | 1941-12-25 | Kuching airfield (Sarawak) | captured | outside Malaya / Singapore / southern Thailand |
| 32 | J_5DIV | 1941-12-08 | Singora, Patani | landed | two simultaneous landing places; 41st/42nd rows give each |
| 38 | J_5DIV_RAIL | 1941-12-12 | "Aro" station (unidentified, N of Alor Star) | captured | unit not in units.csv |
| 40 | J_42INF | 1941-12-08 | Patani, Tepha | landed | two simultaneous landing places (Tepha not in the gazetteer) |
| 41 | J_42INF | 1941-12-08 | Patani and Tepha airfields | captured | two places (Tepha not in the gazetteer) |
| 43 | J_42INF | 1941-12-23 | Kampong "Bokumerubau" (approach to Perak River bridge; unidentified) | other | place not identified / not in the gazetteer (unknown place: Kampong Bokumerubau) |
| 44 | J_4GDS | 1941-12-08 | Thailand (overland) / Bangkok (III Bn by sea) | advanced_to | outside Malaya / southern Thailand (Bangkok) |
| 47 | J_IGD | 1941-12-21/1942-01-10 | Thailand to Malaya | advanced_to | multi-place range, country level |
| 55 | J_42INF | 1941-12-30/1941-12-31 | Kampar (outflanking) | other | date range with event 'other' (neither start nor end justified) |
| 56 | J_11INF | 1941-12-31 | "Sungei Siput" (as printed; near Kampar R.) | attacked | place as printed (Sungei Siput, 50 km N of Kampar) contradicts the stated location |
| 62 | J_6TK | 1942-01-06/1942-01-07 | Trolak, Slim River, Slim | attacked | duplicate of the 7 Jan Trolak-Slim row, less precise (night 6/7, conf m) |
| 83 | J_5GDS | 1942-01-18 | Muar - Parit Sulong - Yong Peng road | advanced_to | multi-place route: sent along the road, endpoint not reached that day |
| 84 | J_4GDS | 1942-01-18 | Muar - Parit Sulong - Batu Pahat road | advanced_to | multi-place route: sent along the road, endpoint not reached that day |
| 89 | J_5GDS | 1942-01-31 | Johore Strait | advanced_to | water line, not a point (too vague) |
| 90 | J_4GDS | 1942-01-31 | "Kangkar Chou" (as printed; unidentified, NW of Johore Bahru) | advanced_to | place not identified / not in the gazetteer (unknown place: Kangkar Chou) |
| 91 | J_IGD | 1942-02-01/1942-02-07 | NW of Johore Bahru | reserve | date range with event 'reserve' (neither start nor end justified) |
| 92 | J_5GDS | 1942-01-08 | Thai-Malaya border | crossed | frontier line, not a point |
| 93 | J_5GDS | 1942-02-25 | Singapore | other | outside the map window (8 Dec 1941 - 15 Feb 1942) |
| 94 | J_3GDS | 1942-01 | Saigon (French Indochina) | reserve | outside Malaya / Singapore / southern Thailand |
| 97 | J_25ARMY_ARTY | 1942-02-04 | south Johore (vs Singapore Island) | attacked | unit not in units.csv |
| 98 | J_25ARMY | 1942-02-08 | Johore Strait | crossed | water line, not a point (too vague) |
| 100 | J_18DIV | 1942-02-08 | NW Singapore Island | landed | place too vague (20 km) |
| 106 | J_25ARMY | 1942-02-10 | "Panjang" line (probably Bukit Panjang / Jurong-Kranji line) | captured | place not identified / not in the gazetteer (unknown place: Panjang) |
| 109 | J_IGD | 1942-02-08 | (Singapore attack OOB) | other | order of battle, no place |
| 110 | J_3TKBDE | 1941-12 |  | other | unit not in units.csv |
| 111 | J_1TK | 1941-12 |  | other | no place |
| 113 | J_143INF | 1941-12-08 | Chumphon | landed | place not identified / not in the gazetteer (unknown place: Chumphon) |
| 114 | J_5DIV | 1941-12-11/1942-01-06 | Jitra, Kampar, Slim River | attacked | multi-place summary over four weeks (conf l) |

## Before / after: J units per day at 18:00 (monthly means)

Before = the committed campaign.json (before this change). After = this build, which includes the 114th Infantry parent fix. Counts are J units by their latest observation type; modelled units are counted separately.

```
Dec mean/day: before stated 6.9 order/rel 0.2 infE 1.0 mod 6.0 | after stated 6.9 order/rel 0.2 infE 0.5 sj 1.4 mod 5.8
Jan mean/day: before stated 7.2 order/rel 0.5 infE 1.0 mod 6.7 | after stated 7.1 order/rel 0.5 infE 0.8 sj 1.4 mod 6.6
Feb mean/day: before stated 4.8 order/rel 0.4 infE 0.0 mod 5.5 | after stated 4.7 order/rel 0.4 infE 0.0 sj 0.2 mod 5.5
```

Stated counts drop slightly on a few days (22-26 Jan, 15 Feb) because a later secondary_ja row becomes the unit's latest observation. No stated observation is removed.

## Island force ratio (Singapore area row, 18:00)

| date | before J | before ratio | after J | after ratio | 114 Inf |
|---|---|---|---|---|---|
| 1942-02-09 | 12476–20793 | 0.62–1.68 | 12476–20793 | 0.62–1.68 | — |
| 1942-02-10 | 12956–21593 | 0.58–1.58 | 15071–25118 | 0.68–1.83 | with 18 Div (via J_18DIV), 2115–3525 |
| 1942-02-11 | 12956–21593 | 0.54–1.44 | 15071–25118 | 0.63–1.68 | with 18 Div (via J_18DIV), 2115–3525 |
| 1942-02-12 | 12956–21593 | 0.52–1.4 | 15071–25118 | 0.61–1.63 | with 18 Div (via J_18DIV), 2115–3525 |
| 1942-02-13 | 15551–25918 | 0.61–1.65 | 17666–29443 | 0.7–1.88 | with 18 Div (via J_18DIV), 2115–3525 |
| 1942-02-14 | 15551–25918 | 0.67–1.81 | 17666–29443 | 0.77–2.06 | with 18 Div (via J_18DIV), 2115–3525 |
| 1942-02-15 | 15551–25918 | 0.65–1.76 | 17666–29443 | 0.74–2.0 | with 18 Div (via J_18DIV), 2115–3525 |

- From 10 Feb the 114th is counted with the 18th Division, under the rule "a division on the island brings its unlocated combat sub-units". 18 Div is not on the island in the data at 18:00 on 9 Feb, so it is not counted that day. The 114th's only observation is the secondary_ja landing at Singora (22 Jan). Without it the 114th would still be left out, because a unit never located anywhere is not assumed present.
- 6 Tk Regt is also counted with its division on 14–15 Feb, for the same reason: its only observations are the Trolak and Slim River rows.

## Part A: 114th Infantry Regiment and the 55th

- The parent of `J_114INF` is now J_18DIV. The wrong J_35BDE correction was removed from `units/build_units.py` PARENT_FIX, and the note was rewritten (FIELD_FIX) to cite the jawiki events, Kirby App. 25 and JM-54 pp.102 and 111.
- The note on `J_35BDE` now reads: Kawaguchi Det = 35 Bde HQ + 124th only, to Borneo. It is set in `units/ext_defs.py`.
- JM-54 p.102 "6th Troop of the 114th" / "2nd Troop of the 55th" are sub-units. This is fixed in `units/build_aliases.py` (ordinal "Nth troop of the …" → subunit). Before the fix, the 31 Jan "detached from 18 Div" records were applied to the whole regiments; they are now skipped as sub-unit records.
- `J_55INF` short name: "55 Inf (Kiba)" (木庭支隊; Prasad reads "Koba"). The commander seed (`commanders_seed.py`) still says "Col Koba".
- `python3 units/rebuild.py` was re-run. oob_timeline now has J_114INF part_of J_18DIV from 1941-12-08, with no detached rows for the 114th or the 55th.

## Screenshots

`/tmp/claude-0/s/117239895164/scratchpad/camp_jawiki/` (dec12, dec12_popup, jan07, jan20, feb10). No console errors. Turning the toggle off removes every secondary_ja marker.

## Caveats

- Times are at 12:00, which can put a unit somewhere hours early. Example: J_SAEKI at Sadao at 12:00 on 8 Dec sets the trunk J front.
- Bukit Timah Road resolves to Bukit Timah village.
- "south of Muar River", "north of Kuantan" and "south of Kuala Lumpur" are placed 3 km out from the named place, with accuracy ±4.5–6 km.
- Chumphon (143 Inf landing) is not in the gazetteer and was not added.
