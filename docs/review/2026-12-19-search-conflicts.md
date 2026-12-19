Merged into 2026-12-19-search-decisions.md

# Search-index triage of conflict and unresolved lists (2026-12-19)

PROPOSE ONLY. Nothing in `units/`, `map/campaign/`, `analysis/`, `extract/` or any shared table was edited; every "Change if approved" is a proposal.
Evidence ids are index ids: book sentences `src:n` (`python3 search/q.py ctx src n`), document passages `jacar:item#pid` / `awm52:...#pid` / `uk_ind:...#pid`, records `file:line`.
Method: `q.py conflicts` was re-run in spirit against `search/reports/conflicts.md` (the 25 cross-source rows are the residue already triaged in `search/reports/conflicts_resolved.md`); each row got a third-source search (`q.py unit/text/doc`). Where a row below says "(prior)" the prior triage already explained it and this pass adds the third source.

## Summary

| input | rows | resolved by corpus | proposed (fix named, needs approval) | unresolvable in corpus |
|---|---|---|---|---|
| 1 `conflicts.md` cross-source | 25 | 12 real same-day movement (both records right) | 7 index artefacts, 4 wrong-unit-resolution (3 `C_FLTSQN` + 1 sub-unit), 2 genuine disagreements (third source sides with one) | 0 |
| 2 `oob_conflicts.csv` | 33 | 12 (temporary command/attachment, not a parent change; or one side settled) | 6 (new parent or date-scoped parent) | 15 (8 Feb reconstruction rows with no dated source in the corpus) |
| 3 `positions_import.md` | 11 pairs + 6 unplaced | 9 pairs (day-mark vs lead/HQ/objective) | 3 unplaced (Nasu creek, creek island, Tg Berlayer) | 2 pairs (18 Div 8 Feb "PERUMA"), 3 unplaced (area strings) |
| 4 `strength_unresolved` 204 / `oob_unresolved` 243 | 447 | - | 40 top rows (34 resolve to existing ids, 6 need a new id) | rest grouped by cause; ~60% have no resolvable referent by nature |
| 5 `ja_ambiguous` | 223 records (393 lines) | 142 are single-candidate (not ambiguous) | 81 genuine (18D / 18 Div), one item-level side rule | - |
| 6 alias / place proposals | 58 + 58 | alias 55 accept; place 32 accept | alias 3 modify; place 18 modify | place 8 reject |

**Takumi Det (佗美支隊): both tables are right at different echelons.** `J_23BDE` = the detachment (23rd Inf Bde HQ, Maj-Gen Takumi; units.csv:237, aliases `Takumi Det`/`WAMI Detachment` verified there). `J_56INF` = the 56th Inf Regt, its infantry (units.csv:102, parent `J_23BDE`). `map_takumi/positions.csv` rows are company/battalion fronts labelled `56i` (`1/56i`, `6 Coy (II/56)`), so `J_56INF` is correct for them. The error risk is the name: units.csv:102 calls J_56INF "56 Inf (Takumi)", which invites mapping 佗美支隊 to it. Evidence: `jacar:25army#2734` ("佗美支隊は第五師団主力と同行し...コタバル飛行場を占領") treats it as a detachment with its own orders; units.csv:237 note "55th + 56th Inf; Kota Bharu landing"; aliases.csv:3101 (jm54 051:10-25 23 Bde HQ + 56th Inf; 078:8 main force 56th Inf took Kuantan).

**Three most consequential findings** (also in the final report): (a) `C_FLTSQN` pools every RAF/RAAF squadron into one id, so 3 of 25 cross-source conflicts (up to 580 km) are different squadrons; (b) Percival App. B (perc 4269-4296) OCR variants (`i Hy. A A Regt.`, `22 A.I F. Bde.`, `9 Indian Div.`) make ~34 high-value OOB lines unresolved though every target id exists; (c) 142 of 223 `ja_ambiguous` cases are single-candidate (`5D`, `5 Div`, `8D`...) and only `18D`/`18 Div` is truly ambiguous: an item-level prior resolves it.

---
## 1. conflicts.md (25 cross-source)

Classes: **move** = real movement same day; **artefact** = a `sent:` pseudo-record (index builds one from a stated-date sentence with one unit and one place) is wrong, no record is; **unit** = wrong unit resolution; **disagree** = genuine disagreement.

| # | date, unit, km | class | third source | fix / file |
|---|---|---|---|---|
| 1 | 9 Dec `C_FLTSQN` 580 | unit | records name different squadrons: bpo01:37 "No. 62 Squadron" -> Butterworth; supp-maltby mal02:53 Tengah | `C_FLTSQN` is one id for all squadrons (units.csv:226). Exclude it (and `C_RAF`/`C_RAAF`) from `search/make_reports.py` conflicts, or key them on raw name |
| 2 | 8 Dec `C_FLTSQN` 411 | unit | bpo01:10 "No. 62 Squadron" -> Patani; mal02:15 Kuantan (another squadron) | same |
| 9 | 13 Dec `C_FLTSQN` 120 | unit | kir02:174 "453(F) Squadron" Butterworth vs mal02:115 Ipoh (other squadron) | same |
| 3 | 8 Dec `C_RAF` 285 | move | prior: aircraft left Kota Bharu for Kuantan by 1600 | none |
| 4 | 15 Jan `C_11DIV` 269 | artefact | kirby1:4904: "keep the enemy north of Kuala Kubu until the 15th" is an intention; per03:181 HQ Rengam is the position | `make_reports`/`build_index` pseudo-record: skip sentences with intention verbs (keep, hold, until) |
| 5 | 28 Dec `J_55INF` 285 | artefact | kirby1:4663 is a planned Kuantan landing; jm54 supp01:31 says Kiba Det landed Kota Bharu 28th, rushed to Kuantan | none |
| 6 | 12 Dec `C_8BDE` 207 | artefact | wig09:6 'Jitra' is a subordinate clause | as #4 |
| 7 | 12 Dec `C_3_16PJB` 133 | artefact | prasad:3259 'the Patani Road' tagged as Patani town | `search/build_index.py` Tagger: "X Road" must not tag place X |
| 8 | 14 Jan `C_28BDE` 108 | move | `uk_ind:2-1GR:fulltext#12625`: "11th and 15th January, through Kuala Lumpur, Tampin, Chaah and Ayer Hitam. Based on Pontian Kechil"; prasad:4833 Chaah night harbour; perc:2226 Pontian Kechil is the destination | none; optionally tag perc 184 `dq` "destination" |
| 10 | 8 Dec `C_11DIV` 88 | artefact | perc:1066 Kroh (Krohcol) vs prasad:2880 Jitra: one division, two fronts | none |
| 11 | 31 Jan `J_18DIV` 67 | disagree | settled for Kluang: jm54:1063 "assembled in the vicinity of KLUANG"; `jacar:map_malaya_progress#7609` "18D at Kluang" (high); wig14:595 Yamashita's CP Kluang 31 Jan | kir07:56 (kirby1:6347 "Sungei Skudai area") generalises the day of reaching the coast: proposal: supp-fix copy of kir07:56 with d=1942-02-01/02 and x_inf, or conf `l` |
| 12 | 24 Jan `C_53BDE` 68 | move | kirby1:5486 "During the morning ... moved by road to Skudai"; prasad:5201 lorried via Skudai; wig13:199 Ayer Hitam 24th then Skudai | none |
| 13 | 23 Jan `C_5NORF` 63 | move | perc:2559 "moving south via Pontian Kechil" (intermediate) vs kirby1:5482 destination | none (prior #5 successor) |
| 14 | 3 Jan `C_12BDE` 53 | move | perc:2046 / wig10:453 moved Bidor -> Changkat Jong area; Trolak later (kirby1:4357) | none |
| 15 | 16 Dec `C_2ASH` 57 | unit | prasad:3810 'a company of 2 A and SH remained at Grik' (prior #31) = detached company | extend SUBHEAD sub-unit rule in `units/build_aliases.py` to "the company of ..." |
| 16 | 21 Jan `C_22BDE` 51 | move | prior #33 | none |
| 17 | 30 Jan `C_8BDE` 50 | move | prior #34 | none |
| 18 | 16 Dec `C_11DIV` 46 | move | kirby1:3868 Heath/Percival plan to fall back behind the Krian that evening | none |
| 19 | 22 Jan `J_5DIV` 43 | disagree | `jacar:div5_cr_south#6608` (23 Jan 'Segamat-Labis': 5 Div still taking positions at Ms 86-88, sending a detour company toward Yong Peng) and #6609/#6611 (23 Jan: Yong Peng still enemy-held, Guards attacking SW of it) sides with Kirby (Labis) | jm54:1009 (jma02:395) "north side of YONPEN on the 22nd" is early by ~1-2 days: proposal: supp-fix copy with d=1942-01-23/24, x_inf citing div5_cr_south#6609 |
| 20 | 3 Jan `C_28BDE` 45 | move | prior #37 | none |
| 21 | 5 Jan `C_15BDE` 41 | artefact | wig10:575 negated ("Instead of occupying") | as #4 (negation cue) |
| 22 | 13 Dec `C_11DIV` 35 | move | prior #42 | none |
| 23 | 27 Dec `C_28BDE` 35 | move | prior #45 | none |
| 24 | 19 Dec `C_INDCOY` 43 | artefact | perc:1607 heading 'The Grik Road' tagged as Grik | heading-only place tags should not make pseudo-records |
| 25 | 17 Dec `C_2ASH` 35 | move | prior #46 | none |

Change if approved (all tooling, nothing in shared tables): `search/make_reports.py` skip `C_FLTSQN` and pseudo-records from headings, negations, intention verbs and "X Road"; supp-fix lines for #11 and #19.

---
## 2. oob_conflicts.csv (33 rows)

Finding: 12 are settled in the corpus as **temporary command or attachment**, not a change of parent; the right model is `under_command` with a date window, as already done for `C_53BDE`.

| unit | current | other | settling source (quote) | verdict, change |
|---|---|---|---|---|
| `C_2_12FF` | 22 Bde | 8 Bde | wig07:100 "2/12th Frontier Force Regiment (on loan from 22nd Indian Brigade ...)" | attached to 8 Bde from Nov 1941; keep parent 22 Bde, add under_command 8 Bde |
| `C_12BDE` | Malaya | 11 Div | kirby1:3813 "placed 12th Brigade ... at the disposal of III Corps"; kirby1:3866 | under_command III Corps 14-18 Dec; the 11 Div row is the Kroh/Grik task, temporary |
| `C_EASTFORCE`, `C_22AUSBDE` | Malaya / 8 Aus Div | III Corps | wig11:221 "22nd Australian Brigade Group ... to be known as Eastforce"; perc:2174 | Eastforce under Malaya Command (Percival), not III Corps: correct `C_EASTFORCE` parent to `C_MALAYA`; 22 Aus Bde keeps 8 Aus Div, under_command Eastforce |
| `C_3_16PJB` | 15 Bde | 53 Bde | kirby1:5293 "moved 3/16th Punjab to reinforce 53rd Brigade"; kirby1:5300 | attached 53 Bde from 19 Jan |
| `C_2_29AIF` | 27 Aus Bde | 12 Bde | kirby1:6410 "placed 2/29th Battalion under the command of 22nd Brigade" (10 Feb) | the 12 Bde cell is an error of the reader; under_command 22 Aus Bde 9-10 Feb |
| `C_2_30AIF` | 27 Aus Bde | 8 Aus Div | wig15:588 (2/30 sector of 27 Bde) | keep 27 Aus Bde; the 8 Aus Div cell is the grandparent |
| `C_2GORDON` | 2 Malaya Bde | 27 Aus Bde | kirby1:7018 "27th Australian Brigade was re-formed with its original battalions and 2nd Gordons" (13 Feb) | under_command 27 Aus Bde from 13 Feb |
| `C_5_14PJB` | Penang | 28 Bde | prasad:6133/6145 5/14 Punjab fights beside / under 8 Bde, 10 Feb (Hill 95) | under_command 8 Bde 10 Feb; neither parent table value is right for 8 Feb |
| `C_1_8PJB` | 6 Bde | III Corps | prasad:6132 "1/8 Punjab was transferred from the 8th Indian Infantry Brigade Command to divisional reserve" (10 Feb) | 8 Bde until 10 Feb; the 6 Bde value is stale |
| `C_3_17DOG` | 8 Bde | III Corps | prasad:6315 / kirby1:6837 under Massy Force 11-13 Feb; prasad:4817 carrier platoon with 28 Bde at Tampin 13 Jan | date-scoped parent: 28 Bde in Jan (to check), Massy Force from 12 Feb |
| `C_85ATK` | III Corps | 11 Div | wig16:105 / kirby1:6625 "a battery of the 85th Anti-Tank Regiment" supplied by 18 Div to Tomforce; kirby1:4414 arrived with 18 Div convoys | propose parent `C_18DIV` (needs one more source to confirm) |
| `C_7_6RAJ` | 45 Bde | III Corps | kirby1:5188 "45th Indian Infantry Brigade consisted of: 7/6th Rajputana ..."; perc:4804 | keep 45 Bde (remnant after 22 Jan); the 8 Feb III Corps cell is a reconstruction default |
| `C_2_18GARH` | 22 Bde | 8 Bde | kirby1:6642 8th Brigade attack on Pt 95/120/168 "and that the Garhwalis had suffered" | attached 8 Bde 10 Feb (proposal) |
| `C_272ATK` | 9 Div | 11 Div | perc:4269 (unresolved line, "One Bty 80 A/Tk. Regt" under 9 Indian Div); prasad:2950 | confirms 9 Div; prasad:2972 "272" is a slip for 273 (kirby 3347); as prior |
| `C_5FD` | 22 Bde | 54 Bde | prasad:5309 lists 8 Bde with 88 Fd; no corpus source for the 29 Jan move | unresolvable; keep 22 Bde |
| `C_FMSVF`, `C_FMSVF_AC` | L of C / 28 Bde | III Corps / 18 Div | prasad:2655 FMSVF/Volunteers at Gong Kedah under Kedah force; no dated source for 8 Feb | unresolvable |
| `J_15ENG`, `J_5FA`, `J_5RECON` | 25 Army / 5 Div | 11 Inf | jm54:779 lists them under the Watanabe Unit (11 Inf Regt) 26 Dec | attachments to the Watanabe Det: under_command J_11INF; keep parent |
| `J_42INF` | 21 Bde | `J_TKBN5` | jm54:836, wig10:548 (42nd Inf with a tank bn) | reversed u/par; the tank bn is attached to 42 Inf |
| `C_9NF`, `C_135FD`, `C_148FD`, `C_88FD`, `C_80ATK`, `C_2_18GARH`(8 Feb), `C_KAPISF`, `C_4_19HYD`, `C_1BAHAW` (x2), `C_5FD` | | | no dated reorganisation found by `q.py text` for 1-12 Feb 1942 | unresolvable (the 8 Feb reconstruction is an undated snapshot) |

Change if approved: `units/oob_timeline.csv` date-scoped `under_command` rows for the 12 settled lines, kept out of parent changes.

---
## 3. positions_import.md (11 conflict pairs, 6 unplaced)

| pair | verdict | evidence |
|---|---|---|
| J_5DIV 7 Jan Slim / Trolak (11.8 km) | resolved: lead vs HQ | same battle; no change |
| J_5DIV 11 Jan Kuala Lumpur / Rawang (23 km) | resolved: successive same-day points | `jacar:slimriver#11064` "5th Division leading units occupy Kuala Lumpur" (evening, 11 Jan), `jacar:div5_cr_central#5729` Kuala Kubu 9 Jan |
| J_5DIV 8 Feb Skudai / Sarimbun (12.9 km) | resolved: assembly vs crossing point | map_sg_island_progress |
| J_56INF 8 Dec x2 (10.9 km) | resolved: beach (00:40) vs objective (airfield, secondary_ja day summary) | `jacar:kotabharu#7238` f.0774; map_takumi rows 3, 8-10 (landing 00:40 -> airfield 21:00) |
| J_25ARMY 31 Jan JB / Kluang (80 km) | resolved: front vs HQ | wig14:595 "Yamashita issued his consequent orders from his command post at Kluang on 31st January"; map_malaya_progress#7609 "25A reaches Johore Bahru" |
| J_18DIV 31 Jan Kluang vs Skudai x2 (67 km), Changi (103 km) | resolved: Kluang correct; Kirby/Wigmore generalise, Changi an objective | jm54:1063; #7609 "18D at Kluang"; jma03:170 order objective |
| J_18DIV 8 Feb "PERUMA" x2 (20.7 km) | unresolvable: jm54:1230 is the only source ("southern area of the PERUMA [sic?] River"); no kana or other source reads it | keep out of the position set |

Unplaced: **Nasu creek (那須川)** and **creek island**: `jacar:kotabharu#7238` f.0774 puts the 那須川 mouth as the dividing line between the two second-trip landing groups, on the Sabak spit; `jacar:kotabharu#7196` "branches of the Kelantan River and tidal creeks" cut the spit into islands. Proposal: place_seed `nasu_creek` Sabak spit, acc 1.5 km, conf l (coordinates from the Fig. 3 plan, not read here); "creek island" = same area. **Tg Berlayer**: SW Singapore west of Keppel Harbour (`jacar:map_sg_island_progress#7644` the 15 Feb line); propose place_seed, acc 1 km. **Thai-Kedah frontier, Selangor coast, Johore Strait NW**: areas; keep unplaced, or give region ids (`kedah`, `selangor`, `johore_strait`) with a `relation=in` row.

---
## 4. strength_unresolved (204) and oob_unresolved (243)

**strength_unresolved.csv** has no `unit_id` on any row. By cause: enemy/Japanese/Thai aggregates 52 (not OOB units); aircraft counts 35 (types, not units); whole-army / ethnic-class totals 49 (`REGULAR ARMY`, `INDIAN`, `VOLUNTEERS`); no unit named 16; ships 3; sub-unit survivors / anaphora 49. Of the last, some are resolvable by hand: prasad:4965 "the latter division" = `C_11DIV`; prasad:6200 = `C_22AUSBDE`; wig12:883 "Anderson's battalion" = `C_2_19AIF` (Bakri); wig15:456 "Taylor's brigade" = `C_22AUSBDE`. The rest cannot reach a unit id from the sentence alone. Recommendation: leave as reported figures; add the four above to `units/strength_fix`-style hand rows if wanted.

**oob_unresolved.csv** by cause: Percival App. B OCR table (perc 4269-4296, 55 rows) = format/OCR variants; anaphoric or indefinite ("a field battery", "this force", 68); naval/air (ships, squadrons, 38); named but no alias (82). The 55 App. B rows are the high-value ones: App. B is the 8 Dec order of battle and every target id exists. Cause (checked with `Resolver.name`): trailing full stops and `Div.`/`Bde.` forms, `i` for `1`, `A I.F.` for AIF, `io` for 10, `22 A.I F.`, a split `2/1 8`.

Top-40 proposals (row = 0-based line of oob_unresolved.csv):

| row | raw | proposed id | evidence |
|---|---|---|---|
| 20 | 1 Malaya Inf. Bde. | `C_1MALAYABDE` | units.csv; parent Singapore Fortress resolved |
| 26 | 2 Malaya Inf Bde. | `C_2MALAYABDE` | same |
| 30 | i Manchester (M G.) | `C_1MANCH` | OCR `i`=1; parent 2 Malaya Bde |
| 21 / 22 | i Hy. A A Regt. / 2 Hy. A A Regt. | `C_1HAA` / `C_2HAA` | HKSRA regiments in units.csv; parent AA Defences resolved |
| 23 | One Bty. 8u A/'Tk. Regt | `C_272ATK` (sub of `C_80ATK`) | OCR 8u = 80; parent 9 Indian Div; ties to oob_conflict C_272ATK |
| 24 / 35 | One Sec. 21 Mtn. Bty / 21 Mtn Bty. | `C_21MTN` (sub) | parents 22 Bde / 8 Bde |
| 25 | 4 A Tk. Regt. (less one bty.) | `C_4ATKAUS` | parent AIF Malaya = `C_8AUSDIV` |
| 37 | A I.F. Malaya | `C_8AUSDIV` | alias `A.I.F. Malaya` already resolves to it (row 161) |
| 39 | 122 Fd. Regt | `C_122FD` | parent 12 Bde resolved |
| 41 | 2/15 Fd. Regt. | `C_2_15FD` | units.csv |
| 42 | 15 Fd Coy. S. & M. | `C_15FDCOY` | parent 12 Bde |
| 43 | 2 A. & S H. | `C_2ASH` | parent 12 Bde |
| 47 / 48 | 22 / 27 A.I F. Bde. | `C_22AUSBDE` / `C_27AUSBDE` | units.csv |
| 49 | 2/1 8 Bn. | `C_2_18AIF` | split numeral; parent 22 Aus Bde |
| 55 / 56 | 9 / 11 Indian Div(.) | `C_9DIV` / `C_11DIV` | trailing full stop |
| 59 / 60 | 137 / 155 Fd Regt. | `C_137FD` / `C_155FD` | parent 11 Div |
| 63 | 23 Fd. Coy. | `C_23FDCOY` | |
| 65 | 22 Ind. Inf Bde. | `C_22BDE` | parent 9 Div |
| 72 | 22 Mountaiin Regt. | `C_22MTN` | OCR typo; parent 6 Bde |
| 73 | 3 Fd. Coy. S & M. | `C_3FDCOY` | parent 15 Bde |
| 74 | 2/i Gurkhas | `C_2_1GR` | parent 28 Bde |
| 153 | the Pioneer Battalion | `C_PIONEER` | parent III Corps |
| 161 / 162 | 45 Ind Inf Bde Gp / 9 Ind Div | `C_45BDE` / `C_9DIV` | perc 4364/4370 |
| 163 | one twelve gun bty 80 A.Tk Regt | `C_80ATK` (sub) | |
| 214 | A Company Manchester Regiment | `C_1MANCH` (sub) | parent 2/2 GR |
| 224 | 27 Australian Infantry , Brigade | `C_27AUSBDE` | stray comma |
| 226 | The 2/15th Australian Field Regiment | `C_2_15FD` | |
| 238 | 127th Australian Brigade Headquarters | `C_27AUSBDE` | stray digit |
| 164 | the 29th Field Battery | none | needs new sub-unit id |
| 178 | the 2/9th Field Ambulance | none | new id under `C_8AUSDIV` |
| 208 / 106 | 344 / 501 Field Battery | none | new sub-unit ids; parent regiment not named |
| 44 / 45 | 2/io Fd. Coy. / 2/15 Fd. Coy. | none | AIF field companies, no ids |

Change if approved: perc-scoped alias rows (source `perc`, lines 4260-4300) in `units/aliases.csv` for these strings, or a normaliser in `units/resolve.py` (strip trailing `.`, `i`/`l` before a digit -> 1, `io` -> 10, `A I.F.` -> AIF). The normaliser fixes the whole class and avoids ~35 one-off rows.

---
## 5. ja_ambiguous.csv (393 lines = 223 records)

| surface | n | candidates | verdict |
|---|---|---|---|
| `5 Div`, `5D` | 87 + 38 | `J_5DIV` only | not ambiguous: no British 5th Division in Malaya. Tag as `J_5DIV`, conf `m` |
| `8D`, `8 Div` | 5 + 3 | `C_8AUSDIV` only | same; but note 8 Div is the AIF here |
| `11 Div`, `11D` | 4 + 3 | `C_11DIV` only | same (the J 11th Inf Regt is `11i`) |
| `9 Div`, `56 Div` | 1 + 1 | `C_9DIV`, `J_56DIV` | same |
| `18 Div`, `18D` | 58 + 23 | `J_18DIV` or `C_18DIV` | genuinely ambiguous |

142 of 223 are single-candidate and need no side cue. For 18: by item, `div5_cr_singapore` 30, `singapore_attack_cr` 14, `div18_combat_report` 6, `singapore_summary` 6, `map_malaya_progress` 5, campaign_summary 2 are Japanese operations reports (J); `sg_defence_diagram` 7 is a British disposition diagram (C: "18 Division, moved on the 13th", `jacar:sg_defence_diagram`); `map_sg_island_progress` 7 is mixed (J "18 Div (Mutaguchi) ... Tg Murai", but "British formation labels ... 8D, 11D, 18D").

Proposed rule for `search/ja_units.py` (yes, add; small): (1) a surface whose candidate list has one id is tagged without ambiguity; (2) 18D/18 Div: cue window first as now; else item prior `{sg_defence_diagram: C, intel_br_malaya_1941: C, lessons_malaya: C}`, other `jacar:` items J; (3) in a mixed item (`map_sg_island_progress`) the commander or place in the 100-char window decides: 牟田口/Mutaguchi/Tg Murai/Sarimbun/crossing = J; 英/oval/British labels/town perimeter = C. Expected effect: the 81 cases fall to roughly 10 genuinely mixed.

---
## 6. alias and place proposals

Verified files: `search/reports/alias_proposals_verified.csv`, `search/reports/place_proposals_verified.csv` (original columns + `verdict`, `evidence`, `note`). Checks: id exists in units.csv, surface found in the corpus (counts in `evidence`), side/echelon agrees. Accept 55 / modify 3 (J_I_4GDS bare 第一大隊 should not be a global alias; J_5GDS Ⅱ/5Gi is a battalion; J_3AIR 第三飛行団 is the wing below 第三飛行集団, `jacar:div5_cr_singapore#6321`). Notable accepts: J_14ENG evidence is the Patani shipment list (`jacar:div5_cr_landing#5870`), which settles oob-check open question 2 against assigning the 14th Ind Eng to Kota Bharu; J_12TRANS and J_25SIG are Takumi attachments at sub-unit level (`jacar:kotabharu#7212`).

Places: accept 32 / modify 18 / reject 8. Rejects are persons (Brooke-Popham, Pulford, Babington, Murray-Lyon, Simmons), a gun (Czech/Bren), a ship (Prince of Wales; romanised as Repulse) and アタップ (atap thatch, not Bedok). Modifies are mostly route/compound strings (two places) and parse errors (`コリス` = Koris airfield, not "SE"; `バツパハツト` = Batu Pahat, not "NW"; `バドー` = Batu near KL, not Batu Pahat; `ペランドツク` fragment of Bukit Pelandok). The 32 accepts rest on a kana-to-romanisation check and presence in the cited item; the Indochina and Thai places were not checked against an atlas.
