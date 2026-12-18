# Conflicts resolved

Triage of the 50 rows of the first `conflicts.md` (46 cross-source + 4 same-source, 8 Dec 1941 - 15 Feb 1942, `--km 30 --sents`). After the fixes below: **27 of the 50 are gone, 23 remain and are explained** (13 legitimate same-day movement, 6 index artefacts - pseudo-records made from sentences, not records, 4 real disagreements). `conflicts.md` is regenerated: 22 cross-source + 12 same-source conflicts (it now lists every conflict - 34 - instead of the top 50 cut-off, so a few lower-ranked ones that the cap had hidden are handled in section 4).

Row numbers (`#n`) are the rank in the original table (copy in git history of `search/reports/conflicts.md`). "A / B" = the two records; ids are `file:line` (`pra05:438` = `extract/runs/sonnet-v0.3-full/pra05.jsonl` line 438; `fix01:n` = `extract/runs/supp-fix/fix01.jsonl` line n).

## Fix layers (inputs changed, nothing in `extract/runs/sonnet-v0.3-full/` or `supp-jm54/supp01.jsonl` was edited)

| layer | where | conflicts removed |
|---|---|---|
| gazetteer: wrong coordinates / wrong merge | `map/campaign/places_seed.csv`, `place_fix.csv` (Chondong, Kedai Lalat, Sungei Raja Gali, Kubang Krian, Nithsdale Estate, Kati) | #15 #16 #22 #26 #41 #49 |
| gazetteer: hand alias for a string that is unambiguous but wrong/fuzzy | `map/campaign/place_alias.csv` ('the Grik road', 'Salak North', 'the river Bakok', Sayong Halt, Yong Peng junction, ...) | #19 #28 #29 #40 #43 |
| extraction: ambiguous bare string ('the Causeway', 'the Gap', 'Milestone 7x') or wrong date / non-position | `extract/runs/supp-fix/fix01.jsonl` (21 lines: 20 corrected copies + 1 `x_drop`) + a disambiguated key in `place_alias.csv` | #1 #3 #4 #5 #7 #10 #11 #12 #18 #21 #38 |
| unit resolution: a regiment/battalion "of the X Division" resolved to X | `units/build_aliases.py` (RULES: 21st Regt of 5th Div, I/4th and II/4th Guards; SUBHEAD: "another / a battalion of|from ...", "detached company of" = sub-unit) | #2 #17 #32 #44 |
| sentence date (index) | `search/common.py` (OCR-garbled days), `search/build_index.py` (bare "the 8th" month taken from the records citing the sentence) | #13 |

### Why the context-dependent place names are fixed in the extraction layer, not in `place_alias.csv`
`place_map.csv` is keyed by the raw string only (build_state, search and build_places all look up `raw`), so a name that means different places in different passages ("the Causeway" Singapore / Kota Tampan / Muar road; "the Gap" Fraser's Hill / Pasir Panjang; "Milestone 72" Perak / Ayer Hitam road) cannot be fixed by a scoped alias without changing every consumer. `build_places.py` has no context-scoped rules and I did not add any: the corrected record writes a disambiguated string (`the Gap (Pasir Panjang Ridge)`) and `place_alias.csv` resolves that unique key. Every such record carries `"x_inf": "place: ..."` (what was inferred from context) and a `supersedes <batch>:<line>` note; the `[fix01]` mark in `place_alias.csv` flags the keys that exist for it. Estimated positions (Milestone 71/72 road-block 6-7.5 km NE of Batu Pahat, Nithsdale/Milestone 74, Salak North, Bekok, Sayong, the Muar-road causeway) are confidence `l` with the reasoning in the alias note.

### x_drop
`"x_drop": true` was handled nowhere. `units/runs_io.materialise` now blanks the superseded batch line AND the x_drop record itself (shadow copy under `units/_runs/`), so every consumer that reads through `runs_io.landed()/materialise()` (build_places, build_state, units/rebuild, search/build_index) never sees either line; verified for build_places, units and the index. `map/campaign/build_state.py` goes through `materialise` (line ~1430), so it needs no change - but I did not run it (another agent owns it). `extract/check.py` accepts `x_drop` and `x_inf`.

## 1. Fixed (27)

| # | date, unit | cause | fix | before -> after |
|---|---|---|---|---|
| 1 | 21 Dec 5/2 Punjab | wrong place resolution: perc 'the Causeway' = Singapore Causeway; Prasad's 'Durian Causeway (MS 18/19)' unresolved | fix01:1 (perc 61 -> 'the Durian Causeway (MS 18/19)', x_inf) + alias -> Kota Tampan; also 'the small causeway a mile north of Kotah Tampan' | Singapore vs Chenderoh 498 km -> same area, 12 km |
| 2 | 8 Jan 5th Div | wrong unit: 'The 21st Regiment of the 5th Division' (wig11 234) = whole division | RULES: J_21INF | HQ at Slim vs Singora 385 km -> regiment separate |
| 3 | 14 Feb 11th Div | 'the gap' = Gap below Fraser's Hill; it is the Thomson Road gap between 53rd/55th Bdes | fix01:2 + alias -> Thomson | 353 km -> 0 (Woodleigh/Thomson) |
| 4 | 13 Feb 18th Div | 'the Gap' (perc, prasad, kirby) = Pasir Panjang Ridge gap | fix01:3-5 + alias -> Pasir Panjang | 351 km -> 0 |
| 5 | 23 Jan 5th Norfolk | Milestone 72 read on the Perak trunk road | fix01:10 + alias (Ayer Hitam road, ne_of Batu Pahat 7.5 km) | 341 km -> 0; a successor remains: kirby 'to Pontian Kechil' vs perc 'to Batu Pahat via Pontian Kechil' (destination vs intermediate stop, 63 km, section 2) |
| 7 | 27 Jan 2/18th | Milestone 74 read on the Perak road (Mersing-Jemaluang road) | fix01:11-12 + alias -> Nithsdale | 320 km -> 0 |
| 10, 11 | 22 Jan 5th Norfolk, British Bn | Milestone 71 on the Perak road | fix01:6-7 (+ 8-9 for Ms 72) + alias | 291 km -> 0 / 23 km |
| 12 | 23 Jan British Bn | Milestone 72 | as #5 | 280 km -> 0 |
| 13 | 8 Jan 25th Army | sentence date: jm54 641 "on the night of the 8th" got January; it is the 8 Dec Kota Bharu narrative | month from the citing records (`build_index`) | 217 km at 8 Jan -> sentence moves to 8 Dec; leaves a same-source pseudo-record pair (section 3) |
| 15 | 8 Dec 8th Bde | 'Kedai Lalat - Sungei Raja Gali' seeded in Kedah (Jitra line); it is the Kota Bharu line | `places_seed.csv` (Kelantan, acc 6 km) | 203 km -> 0 |
| 16 | 9 Dec 8th Bde | 'Chondong/Chongdong' merged into Changlun (Kedah) | `places_seed.csv`: new place Chondong, S of Ketereh | 203 km -> 25 km |
| 17 | 10 Jan Guards Div | wrong unit: 'II/4th Battalion of the Guards Division' = whole division | RULES: J_II_4GDS | Ipoh vs Port Swettenham 181 km -> separate units |
| 18 | 14 Jan 2/30th | Milestone 62 read on the Perak road ("3 miles west of Gemas") | fix01:13 + alias -> Gemas w_of 4.8 km | 201 km -> 0 |
| 19 | 22 Jan 8th Bde | 'the river Bakok' fuzzy-matched Sungei Balok (Pahang) | alias -> Labis s_of 20 km | 176 km -> 8 km |
| 21 | 23 Jan 8th Aus Div | extraction: "reinforcements for the 18th [sic] Australian Division reached Singapore" coded as the division moving to Singapore | fix01:21 `x_drop` (supersedes pra06:4) | 110 km -> 0 |
| 22 | 26 Jan 2/18th | 'Nithsdale Estate' seeded at Serangoon, Singapore; the ambush was in Johore; 'Gibraltar Hill' unresolved | `place_fix.csv` (2.40N 103.86E, ten miles N of Jemaluang) + alias for the Gibraltar Hill string | 119 km -> 0 |
| 26 | 21 Dec Argylls | Kati typed at 4.40 N, 55 km too far S (it is M.S. 8 on the Grik road, N of Kuala Kangsar) | `place_fix.csv` kati | 77 km -> 0 |
| 28 | 25 Jan 8th Bde | 'Sayong Halt' fuzzy-matched a halt near Kulai | alias (Kluang s_of 18 km; 'Sungei Sayong Halt' too) | 58 km -> 7 km |
| 29 | 21 Jan 27th Aus Bde | 'junction at Yong Peng of the road from Muar' placed at Muar | alias -> Yong Peng | 55 km -> 0 |
| 32 | 18 Jan Guards Div | wrong unit: Nishimura's 'I/4th Battalion' = whole division | RULES: J_I_4GDS | 48 km -> separate units |
| 38 | 9 Dec 4/19 Hyderabad | extraction date: 'had arrived in Kuala Krai' recorded on 9 Dec; arrival 8 Dec (kirby 3371, perc 1199, wig 129) | fix01:20 (d 1941-12-08, x_inf) | 47 km -> 0 |
| 40 | 19 Dec Argylls | 'the Grik road' = Grik town (60 km too far N) | alias -> Lenggong (all uses are Perak 17-22 Dec) | 43 km -> 0 |
| 41 | 22 Dec 12th Bde | Kati (see #26) | place_fix | 38 km -> 0 |
| 43 | 13 Dec 5/14 Punjab | 'the Grik road positions' = Kroh-Grik road N of Kroh (5/14 Punjab withdrew to Betong) | alias -> Betong | 40 km -> 0 |
| 44 | 23 Dec 28th Bde | 'another battalion of the 28th ...' counted as the whole brigade | SUBHEAD: another/detached, 'a battalion of|from' = sub-unit | 36 km -> excluded as sub-unit |
| 49 | 9 Dec 3/17 Dogra (same-src) | Chongdong in Kedah (see #16) | place_seed | 204 km -> 0 |

Not in the original table but fixed on the way (the 50-row cap had hidden them): 20-23 Jan 4th/5th/6th Norfolks 'defensive positions between the defile and the causeway' (108 km: Singapore Causeway; alias for that string, and fix01:14-16 for the bare 'the causeway' records (kirby 5484, wig 723/194): the causeway between Bukit Pelandok and Yong Peng); 20 Dec Argylls 'the causeway' (fix01:17-19, Kota Tampan); 9 Jan 11th Inf Regt 'SEREMDAN' = Serendah, not Seremban (alias, 98 km); 9 Jan 3/17 Dogra detached company (sub-unit rule).

Also fixed in passing (no conflict, same causes): 'Kubang Krian' was seeded in Perak (5.16N 100.50E), now Kelantan; 'the Ayer Hitam road near Milestone 72' was unresolved; 'Salak North' = Kg Salak, Selangor (300 km) -> Kuala Kangsar S.

## 2. Remaining: legitimate same-day movement (13) - both records right
#6 8 Dec RAF (aircraft left Kota Bharu for Kuantan by 1600), #27 24 Jan 53rd Bde (Ayer Hitam in the morning, on to Skudai), #30 3 Jan 12th Bde (Ct. Jong morning, Trolak evening), #33 21 Jan 22nd Bde (Labis morning, Kluang night), #34 30 Jan 8th Bde (Kulai afternoon, Singapore at night), #35 16 Dec 11th Div (south of the Muda; later report: withdrawing behind the Krian), #37 3 Jan 28th Bde (Tapah morning, Slim River village later), #42 13 Dec 11th Div (S of the Kedah river 9 am, Gurun that night), #45 27 Dec 28th Bde (Blanja front, then to Kampar right flank that night), #46 17 Dec Argylls (Titi Karangan to noon, then Terap), #47 22 Dec 5/2 Punjab (Grik road action, left Kati 22.30 for Salak North), #48 14 Dec 11th Special Base Force (one sentence, anchorages off Singora, Patani and Kota Bharu), #50 8 Dec 1st Escort Unit (covered Kota Bharu and Patani landings). Also the successor of #5 (5th Norfolk 23 Jan: kirby sent it by bus to Pontian Kechil, perc names the destination Batu Pahat via Pontian Kechil). The index cannot tell a `mv` destination from a later position; a time-of-day filter would remove most of these.

## 3. Remaining: index artefacts (6) - no record is wrong, the pseudo-record (`sent:`) is
Single-unit single-place stated-date sentences stand in for records. #8 11th Div 15 Jan ('keep the enemy north of Kuala Kubu until the 15th' - an intention), #9 55th Inf 28 Dec (kirby: a *planned* Kuantan landing; jm54 supp01:31 says the Kiniwa Detachment landed at Kota Bharu on the 28th and rushed to Kuantan, which agrees with the record), #14 8th Bde 12 Dec ('what was happening at Jitra' - place in a subordinate clause), #20 3/16 Punjab 12 Dec ('the Patani Road' tagged as Patani town), #24 11th Div 8 Dec (two sentences about different matters, Kroh front vs Jitra), #39 15th Bde 5 Jan ('Instead of occupying the position at Tanjong Malim' - negated). The same applies to the new 25th Army 8 Dec pair (jm54 51 Singora vs 641: the *Army Commander ordering* the transport to land at Kota Bharu), 1st Independent Company 19 Dec (the heading 'The Grik Road' tagged as Grik) and Muar Force 20 Jan. Suggested index improvement, not done: skip pseudo-records for plan/negation words and for a place directly followed by 'Road'.

## 4. Remaining: real disagreements or sub-element differences (4 + 2 new) - left as is
- **#23 14 Jan 28th Bde**: Percival's para 314 table "On completion of the withdrawal ... 28 Indian Infantry Brigade, Pontian Kechil" vs Prasad "moved to harbour in the Socfin Estate at Chaah near Labis" (108 km). Possibly successive stages; Percival's table is undated beyond the 14 Jan handover.
- **#25 31 Jan 18th Div**: jm54 'main body assembled in the vicinity of Kluang' vs Kirby 'concentrated 5th and 18th Divisions in the Sungei Skudai area' on reaching the south coast (67 km). Kirby generalises the arrival; JM-54 is the more specific.
- **#31 16 Dec Argylls**: kirby 'on the 16th moved the battalion to Titi Karangan' vs Prasad 'the company of 2 A and SH remained in contact at Grik' (a detached company, sub-element).
- **#36 22 Jan 5th Div**: jm54 'advanced to the north side of Yong Peng on the 22nd' vs Kirby 'had already reached Labis' (day approximate, carried 23-25 Jan). Kirby's day is the weaker one; consistent with a 22-23 Jan advance.
- same-source new: 16 Jan Guards Division 'the vicinity of Muar and Machi' vs 'southeast of Batu Pahat' (jm54 977/978: two stages of the same column), 8 Jan 8th Bde Jerantut vs Temerloh (one table row, two crossings).

## Dates
- **Garbled days** (`roth` 10th, `loth`, `gth` 9th, `rrth`/`rith` 11th, `r2th`, `2ist`, `3ist`, `2gth`, `joth` 30th, `I4th`, `Ist`): `common.fix_ocr_days` now repairs 356 sentences' ordinals before date parsing (only a legal day with the matching suffix is accepted, so 'the 5th Division' etc. are untouched). The records already carried the right day (`dq: ocr`); the sentence windows did not.
- **Bare "the 28th" in the wrong month**: 15 sentences re-dated from the records that cite them (e.g. kirby 4950 'reached Ipoh on the 10th' Feb -> 10 Jan; jm54 1009 22 Feb -> 22 Jan; jm54 641 8 Jan -> 8 Dec). Bare-day sentences with no citing record still use the forward-biased guess (e.g. kirby 4906 'On the 7th' is still 7 Feb), so `carried` windows remain guesses.
- Side effect: `gaps_J.md` flags 167 sentences (was 155) because the date windows changed; its false-positive estimate (~85%) was not re-measured.
