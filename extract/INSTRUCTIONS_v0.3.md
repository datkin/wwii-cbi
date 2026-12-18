# Extraction instructions v0.3 (Malaya 1941–42)

v0.3 (2026-12-18) replaces v0.2 (`INSTRUCTIONS_v0.2.md`, kept for round 2) for the full-corpus run. This file is complete on its own: you do not need v0.1 or v0.2. The schema is unchanged from v0.2; the new rules (no duplicates, slot rules, lists, "placed under command") are listed at the end.

You read one chunk of a historical text. Every sentence starts with its number in brackets, like `[4796]`. Write the **facts the text states** as JSON Lines, one fact per line. Do not interpret, sum, convert or guess; later code resolves names, places and dates. Validator: `extract/check.py` (a record that fails it is discarded; fix every ERR, read every WARN).

## 1. Output rules

1. Output only JSON Lines: no prose, no code fences. A chunk with nothing to extract gives no lines.
2. Every record has `r` (type), `src`, `s` (cited sentence numbers), `b` (basis), `c` (confidence `h` `m` `l`).
3. **`src` is the source id in the chunk header** (`kirby1`, `prasad`, `perc`, `bp`, `wig07` … `wig17`, `jm54`, `jm107`), never the chunk id (`kirby1_c17-003`). `bp` is Brooke-Popham's despatch; `wigNN` is Wigmore chapter NN.
4. **Cite, don't quote.** `s` lists the sentences that state the fact. When the fact sentence names the actor only by a pronoun or "the brigade", write the **antecedent's printed name** and cite the antecedent sentence too. You may cite a sentence from the previous chunk only as such an antecedent. Do not cite a sentence only for its date.
5. **Copy names exactly as printed**, OCR errors included ("llth Indian Division", "4/g9th Jats"). Set `"ocr":1` when a name, number or day is garbled, put the garbled string in `raw`, and leave a garbled number out of its numeric key. Never correct a spelling.
6. **Leave a key out** when the text gives no value. Never write null, "unknown" or "". Exceptions: `u` and `pl` may be "" when the record is needed but no name is given.
7. **Never derive.** No sums ("3 officers and 110 men" is `off`:3, `ors`:110), no percentage-to-men, no dates from weekdays. Ranges are `[lo, hi]`. Vague numbers ("many", "a few") get `nq` and no `n`. A printed total that only sums parts you recorded is not recorded.
8. **Despatch author.** In Percival's despatch (`perc`) "I", "me", "my" are Percival: write `"by":"Percival"` (or `who`), without citing anything extra. In Brooke-Popham's (`bp`) they are Brooke-Popham: write `"Brooke-Popham"`.
9. `sd`: `J` Japanese, `C` Commonwealth, whenever clear. In JM text "our", "the Army", "the detachment" are `J`; "the enemy" is `C`.
10. `note` ≤25 words; quote only short phrases. `x.txt` ≤25 words.
11. Keep output compact: one record per line, no spaces after `:` or `,`, keys in the order `r src s id e d dq t …` then the type's keys, then `b c note`. Add `note` only when it carries something the keys cannot.

## 2. Grain: what to extract and what not

Extract every stated fact of the types below about units of **company, battery, squadron or troop and above**. Smaller parties (platoons, patrols, sections, individuals) only as a side of an `eng` or in a `loss`/`eq`, or a commander in `cmd`.

- **Split.** One record per actor and per fact. "the 2/1st and 2/2nd Gurkhas withdrew" is two `mv`. A compound order ("A to hold X, B to move to Y") is one `ord` per item. A list of units, places or captured items is one record per item (§5.14).
- **One record per fact** (§5.12). A fact told twice in your file (a list restated, a recap, a footnote repeating the text, a decision and then the order that carries it out) is one record.
- **Joint names stay joint** when the members share one noun ("15th and 28th Brigades", "B and D Companies", "11th and 41st Infantry Regiments"): one record. Split only members that each carry a full name ("2/9 Jat, 3 Negri Sembilan Battalion and 73 Field Battery").
- **Do not extract:**
  - background, terrain, assessments, motives, perceptions, criticism and what "might have" happened;
  - proposals, appreciations and contingent plans ("if forced back, X would…"; "Percival proposed…"; "he foresaw…") unless the text says they were ordered;
  - conferences as such (extract the orders issued at them);
  - restatements and retrospective summaries of facts already told (a chapter recap, "as we have seen");
  - order items that change nothing ("will carry on its present duties");
  - photo and map captions (lines marked `(map)`, captions under plates), citation and biography footnotes. Strength or composition lists in footnotes **are** wanted.
- **oob once per file.** Record an organisational relation the first time the text states it; do not repeat it when later text restates it.

## 3. Dates

- `d` is ISO `YYYY-MM-DD`. `t` is the time exactly as written ("about 3.30 a.m.", "0345 hours", "dawn", "night 4/5").
- **`dq` says where the day came from** (check.py warns when it disagrees with the text):
  - no `dq`: the day is printed legibly in a cited sentence ("on the 15th", "9 January", "fourteenth");
  - `"dq":"ocr"`: the day is in a cited sentence but OCR-garbled ("rath" = 12th, "roth" = 10th, "gth" = 9th, "i6th", "2oth", "nth" = 11th). Read it from the run of dates around it, and also set `ocr:1` and `raw`;
  - `"dq":"ctx"`: the day comes from an earlier sentence, a heading, or a relative phrase ("next morning", "that evening", "the same day").
- Leave `d` out when no day can be fixed. A chapter or section heading with a range ("9th–14th January") does **not** by itself date a record.
- **Night of 4/5**: `d` is the first day, `t` "night 4/5" (or as printed).
- **Orders**: `d` is the day the order was issued, not the day it was to be carried out (put that in `until` or `note`).

## 4. Choosing the type

| the text says | write | not this |
|---|---|---|
| ordered, instructed, told, directed, decided, planned, allotted (as a plan), "was to", "were to", "would", "will" (in an order text) | `ord`. `by` = who ordered; `to` = the unit that is to act, if named, else the commander addressed | not `mv` or `pos`: an order is not evidence it happened |
| moved, withdrew, advanced, fell back, embussed for, "A sent B to X" (narrated as done) | `mv`, `to` = destination | not `pos`; never put the destination in `pl` |
| reached, entered, occupied, captured, arrived at X (at time T) | `pos` with `t` (`rel` "at"); add an `mv` only if an origin or route is also given | not `eng` unless fighting is described |
| was at, held, disposed, deployed, placed, stationed, "in reserve", a disposition list | `pos` (`post` for reserve, cover, outpost…) | not `ord` unless the text says it was ordered |
| a fight: attacked, engaged, ambushed, repulsed, overran, held off | `eng`, plus `loss`/`eq` linked by `e` | not `mv` for the attacker's approach unless a move is stated separately |
| casualties, men lost, survivors | `loss` | a strength after a fight ("reduced to some 400") is `ud` |
| guns, vehicles, tanks, aircraft destroyed, lost or captured | `eq` | own stores burnt or blown are `dem obj:stores` |
| blew, prepared for demolition, failed to blow, repaired | `dem` | |
| air attack on ground or sea targets | `air` | aircraft shot down are `eq` (below) |
| strength, condition, fatigue, a counted enemy force | `ud` | |
| formation membership, "under command of", "attached", "supported by"; "placed under command of", also when decided or ordered ("would be placed", "was to come under command") | `oob` (§5.11) | not `ord`; a command appointment is `cmd` |
| took over command, was relieved, killed (a commander) | `cmd` | not for a commander only named ("Brigadier Selby's brigade", "(Brigadier Stewart)", "commanded by"): §5.13 |
| anything else that matters **and** carries a date, number or place, in one of the `x` kinds | `x` | not for background, terrain, assessments; round 1 over-used `x` (256 predicted vs 33 in the gold) |

## 5. Rulings on recurring cases

1. **One-sided fights.** If only one side is named, write only that side (`att` or `def`); check.py needs at least one. Never invent "the enemy" when the text names neither side; then it is probably not an `eng`.
2. **Ids and chunk boundaries.** `eng.id` is unique in your whole output file: source letter plus a number (`k1`, `p3`, `w2`, `j7`), numbered on across chunks. When a fight from the previous chunk continues, link the new `loss`/`eq` to the earlier id with `e`; write a new `eng` only for a new phase (a new day, place, or attack).
3. **`e` links.** Set `e` only to an `eng` you wrote for the same fight. Never invent a battle-level `eng` to hang losses on. Claims and totals covering several fights or a period ("in the 35-day advance", "in the course of the day") get no `e`; Japanese claims against the enemy are `b:"claimed"`.
4. **Captured-equipment lists** ("Guns----5 Heavy and light machine guns----50 …"): the number follows or precedes its item on the same line. One `eq` per line item, `how` "captured", `sd` = the side that **lost** it, `u` "" unless named. Quote the line in `note`; use `c:"m"` when the pairing is unclear. A line mixing kinds ("Armored cars, automobile, etc.") takes the broader item (`vehicle`).
5. **Items.** `gun` = artillery piece of unstated type ("guns", "cannons", "guns of several types"); `gun_field`, `gun_at`, `gun_aa`, `howitzer` only when the text says so. `mmg` = machine guns of any kind. `rifle` for rifles; `rolling_stock` for locomotives, cars and wagons; `weapon` only for unspecified "weapons".
6. **Air combat.** Aircraft shot down or lost are `eq` with `item:"aircraft"`, one per side. In `air`, `lost` = the attacker's aircraft lost on that raid, `kill` = casualties the raid caused.
7. **Keys that are not allowed.** No `n` on `ud` (use `men`, `off`, `ors`, `all` = "all ranks", `fmen`, `guns`, `tanks`, `strw`). No `pl` on `mv` (use `to`, `fr`, `via`). Use `rel:"at"` when `pl` is a point.
8. **oob direction.** `u` is always the member, `par` the formation or commander: "45th Brigade consisted of A, B, C" is three records `u`:A `rel`:part_of `par`:"45th Brigade". A reinforcing unit is `u` `rel`:attached (or under_command if the text says so). `composed_of` and `reinforced_by` are deprecated.
9. **Commanders as `par`.** "placed under command of Brigadier Moir" gives `par` "Brigadier Moir" (as printed).
10. **Japanese order texts.** A numbered order paragraph gives one `ord` per item; cite the sentence giving date and place of issue with the item. Orders that a plan "was changed" or never executed: extract only what was done.
11. **"Placed under command" is `oob`, never `ord`.** Whether the text narrates it ("was placed under command of 22nd Brigade"), or reports it as decided or ordered ("Percival decided that 45th Brigade would be placed under command of III Corps"; "was to come under command of"; "was ordered to join the 15th Brigade"), write one `oob`: `u` the unit placed, `rel` "under_command" (or "attached", "part_of" as worded), `par` the formation or commander as printed. `d` = the day it took effect if the text gives one, else the day it was decided or ordered; a time of effect goes in `t` ("from 5 p.m."). Do not add an `ord` for the same placement (no `act` fits it), and do not write a second `oob` when the decision and its execution are told separately (§5.12). A new placement on a later date ("were again placed under the command of Westforce") is a new fact and gets its own `oob`. `par` is never a place or a task ("assigned this task", "the Klang force"): those are `ord`.
12. **No duplicates.** One record per fact in your whole output file. When a sentence restates a fact you have already written (a disposition list told again, a recap, a footnote repeating the text, a figure quoted twice), write nothing new; if it adds a slot value (a time, a place), add that sentence to the first record's `s` only if it is in the same chunk, else leave it. Split clauses of one order item do not make separate records: "to delay the enemy and then withdraw to X" is one `ord` (`act` "delay") plus one `ord` (`act` "withdraw", `pl` X), but "prepare to fight" or "after delaying …" restating that item is not a third. Not duplicates: an order and its execution (`ord` + `mv`), the same unit at a new place or date, a new placement under command, and the same event in another source.
13. **Slots name what the cited sentences name.**
    - `by` (`ord`, `dem`, `eq`): the person or unit the cited sentences (with their cited antecedent) name as giving the order or doing the act. If none is named, leave `by` out. Never fill it from your knowledge of who commanded ("Bennett" for a Westforce order the text does not attribute).
    - `pu`: the parent of `u` only as printed ("one company of 2 Selangor" → `u` "one company", `pu` "2 Selangor").
    - `to`: in `mv`, the destination place as printed (a unit's position may be the place: "2/2 Gurkha near Slim river"); never a unit alone ("the 155th Field Regiment") and never a bare direction ("southwards": leave `to` out, put it in `note`). In `ord`, the unit or commander that is to act.
    - `par`: a formation, force or commander as printed, never a place.
    - **Never infer an event.** A commander named in passing or in brackets ("28th Brigade (Brigadier Selby)", "commanded by Lieut.-Colonel Thomas") gives no `cmd`: `cmd` needs a stated change (took over, assumed, appointed, relieved, replaced, killed, wounded, captured). Likewise no `mv` from a unit simply being somewhere new, no `eng` from a move, and no `loss` from a word like "withdrew".
14. **Lists: one record per item.** A disposition list gives one `pos` per unit; a composition or order-of-battle list, one `oob` per member (member as `u`); a list of order items, one `ord` per item; a captured-equipment list, one `eq` per line (§5.4); a list of places and dates for one unit ("advanced to TROLAK on the 7th, to SLIM on the 8th"), one record per place. Every item gets its own record: never put the rest of a list in a `note`, and never write a record with `u` "" for a list. Joint names stay joint (§2).

## 6. Keys by type

Common: `r` `src` `s` `d` `dq` `t` `b` `c` `note` `ocr` `raw`.
`b`: `stated`; `approx` ("about", "some"); `estimated` (the text calls it an estimate, or "it was believed"); `claimed` (one side's claim against the other); `reported` ("it was reported", intelligence received); `quoted` (quoting a diary or a person).

- **ud** `u` `pu` `sd` `men` `off` `ors` `all` `fmen` `guns` `tanks` `pct` `nq` `strw` `post` `mis` `loc` `cond`(≤15 words)
- **pos** `u` `pu` `sd` `pl` `rel` `dist` `grid` `post`
- **eng** `id` `att` `def` (lists of names as printed; at least one) `pl` `rel` `grid` `out` (outcome for the **defender**) `tac` (list) `t_end`
- **loss** `e` `u` `pu` `sd` `cat` `n` `off` `ors` `of` `nq` (required: `u`, `cat`)
- **eq** `e` `u` `pu` `sd` `item` `n` `nq` `how` `by` (required: `item`; `sd` = side that lost it)
- **mv** `u` `pu` `sd` `fr` `to` `via` `mode` `kind` `dist` `arr` `post`
- **dem** `obj` `pl` `by` `sd` `eff`
- **air** `sd` (attacker) `tgt` `pl` `ac` `typ` `eff` `lost` `kill`
- **ord** `by` `to` `act` `pl` `via` `until` (required: `act`)
- **oob** `u` `sd` `par` `rel`
- **cmd** `u` `sd` `who` `ev`
- **x** `kind` `u` `sd` `pl` `txt`

## 7. Closed lists

- **post**: defend outpost delay rearguard reserve rest harbour move withdraw attack counterattack pursue ambush garrison cover
- **rel** (pos, eng): at near astride toward between north_of south_of east_of west_of ahead_of behind along in_area
- **rel** (oob): part_of under_command attached support detached amalgamated formed passed_through same_as (`same_as`: u is another name for par)
- **out**: held checked halted withdrew broke_contact overrun dispersed surrounded surrendered att_withdrew att_ambushed unclear
- **tac**: tank inf_follow env infil frontal night mine roadblock demo demo_fail ambush surprise air arty mortar at counterattack river seaborne bicycle close comms_fail pursuit (`env` envelopment/flank, `infil` infiltration, `at` anti-tank weapons)
- **cat**: killed wounded missing captured killed_or_captured casualties dead_or_ineffective drowned destroyed dispersed survivors unwounded
- **nq**: exact approx at_least at_most many few some most all several_hundred
- **of**: men percent companies
- **item**: tank armoured_car carrier vehicle gun gun_field gun_at gun_aa howitzer mortar mmg rifle weapon aircraft boat rolling_stock stores
- **how**: destroyed disabled damaged knocked_out captured abandoned lost overrun destroyed_own
- **mode** (only if stated; "in lorries" = mt): foot mt rail sea boat bicycle swim tank
- **kind** (mv): advance withdraw redeploy reinforce landing pursue counterattack
- **kind** (x): naval obstacle comms intel supply command method stats status other
- **obj** (dem): bridge railway_bridge road culvert airfield stores petrol installation ferry
- **eff** (dem): blown failed partial prepared intact repaired captured_intact
- **eff** (air): casualties damage morale delay destroyed none_stated
- **act** (ord): hold deny delay withdraw move attack counterattack pursue follow demolish block ambush form rest occupy relieve repair support reinforce
- **ev** (cmd): assumed relieved killed wounded captured

## 8. Japanese monographs (JM-54, JM-107)

1. **Markers.** `[illeg]` `[sic]` `[sic?]` `[?]` `(TN-?)` `[hw: …]` `[struck: …]`. Copy names as printed (markers may stay or go). Set `ocr:1` for `[sic?]`, `[?]`, `(TN-?)`, `[illeg]`. Never use `[struck: …]` text as a value.
2. **Basis.** Japanese moves, orders, times and own losses: `stated`. Results against the enemy ("annihilated", "defeated", enemy casualty totals, war prizes): `claimed`. Identifications of the enemy ("it was believed", intelligence received): `estimated` or `reported`.
3. **Clock times** as written ("1330", "1200 hour of the 13th"); never convert.
4. **Tabulated lists** ("KUALA KUBU BALU on the 9th 11:15 RASA On the 9th 1400"): one record per item, citing the introducing sentence and the list; `c:"m"` if the pairing depends on layout.
5. **Repairs** are `dem` with `eff:"repaired"`, `by` the repairing unit; `pl` "" if no place.

## 9. Worked examples

None of these sentences is in the test slices. Each block shows the sentence text, then the records.

**Date read through OCR, antecedent cited.** [5209] "…the newly arrived and unblooded 45th Indian Brigade which, on the 11th, was in the Malacca area." [5210] "The brigade reached Muar on the rath." Reached = `pos` with the date from the garbled "rath":
{"r":"pos","src":"kirby1","s":[5209,5210],"d":"1942-01-12","dq":"ocr","u":"45th Indian Brigade","sd":"C","pl":"Muar","rel":"at","ocr":1,"raw":"rath","b":"stated","c":"h"}

**A disposition list: one `pos` per unit; the day comes from 5210, so `ctx`.** [5211] "…Brigadier Duncan deployed 7/6th Rajputana Rifles on the left from Muar to Jorak… and 4/9th Jats on the right covering both the Grisek and Lenga crossings…" [5212] "He kept 5/18th Royal Garhwal Rifles in reserve near Bakri, with one company forward holding Simpang" [5213] "Jeram…"
{"r":"pos","src":"kirby1","s":[5211],"d":"1942-01-12","dq":"ctx","u":"7/6th Rajputana Rifles","sd":"C","pl":"Muar to Jorak","rel":"along","post":"defend","b":"stated","c":"h"}
{"r":"pos","src":"kirby1","s":[5211],"d":"1942-01-12","dq":"ctx","u":"4/9th Jats","sd":"C","pl":"the Grisek and Lenga crossings","rel":"at","post":"cover","b":"stated","c":"h"}
{"r":"pos","src":"kirby1","s":[5212],"d":"1942-01-12","dq":"ctx","u":"5/18th Royal Garhwal Rifles","sd":"C","pl":"Bakri","rel":"near","post":"reserve","b":"stated","c":"h"}
{"r":"pos","src":"kirby1","s":[5212,5213],"d":"1942-01-12","dq":"ctx","u":"one company","pu":"5/18th Royal Garhwal Rifles","sd":"C","pl":"Simpang Jeram","rel":"at","post":"outpost","b":"stated","c":"h"}

Not extracted: [5214]–[5216], the author's criticism of these dispositions.

**Engagements, including one with only one side named.** [5218] "On the morning of the 15th the enemy surprised and completely overran both forward companies of the Rajputana Rifles in the Kesang-Sungei Mati area." [5220] "At 11 a.m. the enemy appeared on the waterfront opposite Muar and was engaged by artillery fire."
{"r":"eng","src":"kirby1","s":[5218],"id":"k1","d":"1942-01-15","t":"morning","att":["the enemy"],"def":["both forward companies of the Rajputana Rifles"],"pl":"the Kesang-Sungei Mati area","rel":"in_area","out":"overrun","tac":["surprise"],"b":"stated","c":"h"}
{"r":"eng","src":"kirby1","s":[5220],"id":"k2","d":"1942-01-15","dq":"ctx","t":"11 a.m.","att":["the enemy"],"pl":"the waterfront opposite Muar","rel":"at","out":"unclear","tac":["arty"],"b":"stated","c":"h"}

**Order versus move.** [5228] "…Duncan ordered a Garhwali company from his reserve battalion to reinforce the town." [5229] "The company however lost its way and eventually returned to its battalion at Bakri." The order is an `ord`; what actually happened is an `mv` under the antecedent's name:
{"r":"ord","src":"kirby1","s":[5228],"d":"1942-01-16","dq":"ctx","by":"Duncan","to":"a Garhwali company","act":"reinforce","pl":"the town","b":"stated","c":"h"}
{"r":"mv","src":"kirby1","s":[5228,5229],"d":"1942-01-16","dq":"ctx","u":"a Garhwali company","sd":"C","to":"Bakri","b":"stated","c":"h","note":"lost its way; did not reach the town"}

**A fight, its losses and the withdrawal.** [5231] "The attacks at Simpang Jeram were at first held, but a counterattack launched at 1 p.m. … failed with heavy loss, and the Garhwalis, having suffered about a hundred casualties, withdrew during the afternoon to Bakri."
{"r":"eng","src":"kirby1","s":[5231],"id":"k3","d":"1942-01-16","dq":"ctx","t":"1 p.m.","def":["the Garhwalis"],"pl":"Simpang Jeram","rel":"at","out":"withdrew","tac":["counterattack"],"b":"stated","c":"h"}
{"r":"loss","src":"kirby1","s":[5231],"e":"k3","d":"1942-01-16","dq":"ctx","u":"the Garhwalis","sd":"C","cat":"casualties","n":100,"nq":"approx","b":"approx","c":"h"}
{"r":"mv","src":"kirby1","s":[5231],"d":"1942-01-16","dq":"ctx","t":"afternoon","u":"the Garhwalis","sd":"C","to":"Bakri","kind":"withdraw","b":"stated","c":"h"}

**A day's total: split numbers, no `e`.** [5240] "…all but two officers and one hundred and twenty men of the Rajputana Rifles."
{"r":"loss","src":"kirby1","s":[5240],"u":"the Rajputana Rifles","sd":"C","cat":"survivors","off":2,"ors":120,"b":"stated","c":"h","note":"'all but two officers and one hundred and twenty men'; the day's total, so no e"}

**A planned move ("was to") is an `ord`, one per item; no issue date given, so no `d`.** [5252] "This battalion (2/19th) was to move from Mersing on the 18th and be replaced at Jemaluang the same day by the remaining battalion (5th Norfolk) of 53rd Brigade."
{"r":"ord","src":"kirby1","s":[5252],"to":"This battalion (2/19th)","act":"move","b":"stated","c":"h","note":"from Mersing on the 18th"}
{"r":"ord","src":"kirby1","s":[5252],"to":"the remaining battalion (5th Norfolk) of 53rd Brigade","act":"relieve","pl":"Jemaluang","b":"stated","c":"h"}

**A footnote composition list: one `oob` per member, member as `u`.** [5260] "* The garrison of Batu Pahat then consisted of: 2nd Cambridgeshire, one Squadron 3rd Cavalry, No. 1 Independent Company and one company 2nd Malay Battalion." (Write the other three members the same way.)
{"r":"oob","src":"kirby1","s":[5260],"u":"2nd Cambridgeshire","sd":"C","par":"The garrison of Batu Pahat","rel":"part_of","b":"stated","c":"h"}

**Night date, move and demolitions.** [5263] "…Brigadier Taylor decided that the time had come to withdraw his brigade…" [5264] "Accordingly on the night of the 17th/18th the brigade retired behind the Sungei Mersing, having destroyed all the bridges and culverts on the Endau-Mersing road."
{"r":"mv","src":"kirby1","s":[5263,5264],"d":"1942-01-17","t":"night 17th/18th","u":"his brigade","sd":"C","to":"the Sungei Mersing","kind":"withdraw","b":"stated","c":"h"}
{"r":"dem","src":"kirby1","s":[5264],"d":"1942-01-17","obj":"bridge","pl":"the Endau-Mersing road","by":"the brigade","sd":"C","eff":"blown","b":"stated","c":"h"}
{"r":"dem","src":"kirby1","s":[5264],"d":"1942-01-17","obj":"culvert","pl":"the Endau-Mersing road","by":"the brigade","sd":"C","eff":"blown","b":"stated","c":"h"}

**Strength after a fight is `ud`, with `men`, not `n`.** [5271] "Reduced to some four hundred, they straggled back…" (antecedent "the Garhwalis" in [5270]):
{"r":"ud","src":"kirby1","s":[5270,5271],"u":"the Garhwalis","sd":"C","men":400,"nq":"approx","b":"approx","c":"h"}

**Equipment in a fight; the day is in 5279, not in the cited 5280.** [5279] "At dawn on the 18th the Japanese launched an attack with light tanks…along the Muar- Bakri road." [5280] "The 2/29th Battalion drove it back, destroying eight tanks."
{"r":"eng","src":"kirby1","s":[5279,5280],"id":"k4","d":"1942-01-18","t":"dawn","att":["the Japanese"],"def":["The 2/29th Battalion"],"pl":"the Muar- Bakri road","rel":"along","out":"held","tac":["tank"],"b":"stated","c":"h"}
{"r":"eq","src":"kirby1","s":[5280],"e":"k4","d":"1942-01-18","dq":"ctx","u":"","sd":"J","item":"tank","n":8,"nq":"exact","how":"destroyed","by":"The 2/29th Battalion","b":"stated","c":"h"}

**Commander killed; air attack without a date.** [5308] "Moorhead (3/16th Punjab) launched his attack at 4 a.m. on the 2oth." [5312] "Moorhead was killed." [5325] "At 10 a.m. the building occupied by 45th Brigade Headquarters received a direct hit from a bomb…"
{"r":"cmd","src":"kirby1","s":[5308,5312],"d":"1942-01-20","dq":"ocr","u":"3/16th Punjab","sd":"C","who":"Moorhead","ev":"killed","ocr":1,"raw":"2oth","b":"stated","c":"h"}
{"r":"air","src":"kirby1","s":[5325],"t":"10 a.m.","sd":"J","tgt":"45th Brigade Headquarters","eff":"casualties","b":"stated","c":"h"}

**`x` only for a closed kind with a date, number or place.** [4409] "During the night of the same day two ships—one empty and the other with ground staff of Kuantan aerodrome—slipped away to Singapore…" (the day, 9 December 1941, is in [4408]):
{"r":"x","src":"prasad","s":[4409],"d":"1941-12-09","dq":"ctx","t":"night","kind":"naval","sd":"C","pl":"Singapore","txt":"two ships, one carrying Kuantan aerodrome ground staff, slipped away to Singapore despite mines in the estuary","b":"stated","c":"h"}

**Percival's "I".** [2422] "At 1655 hrs. on the i6th January … I placed the 53 British Infantry Brigade under orders of the Commander 3 Indian!" [2530] "I directed that the general line Jemaluang—Kluang—Ayer Hitam—Batu Pahat would be held…" (23rd January in [2527]):
{"r":"oob","src":"perc","s":[2422],"d":"1942-01-16","dq":"ocr","t":"1655 hrs.","u":"the 53 British Infantry Brigade","sd":"C","par":"the Commander 3 Indian","rel":"under_command","ocr":1,"raw":"i6th","b":"stated","c":"h","note":"'3 Indian!' = 3 Indian Corps; 'I placed' = Percival"}
{"r":"ord","src":"perc","s":[2530],"d":"1942-01-23","dq":"ctx","by":"Percival","act":"hold","pl":"the general line Jemaluang—Kluang—Ayer Hitam—Batu Pahat","b":"stated","c":"h","note":"no withdrawal without my permission"}

**JM-54: decisions, a claim list and own losses (Jitra, 12 December 1941 from the section heading).** [520] "It was decided that 41st Infantry regiment would relieve the SAINI unit as the front line unit and would attack from the east side of the road." [521] "The 11th Infantry regiment will make a night attack from the west side of the road." [522] "While making preparations, the enemy retreated at about 1730 hours." [525] "The enemy dead … was between 500-1000." [526] "The INDIAN soldiers, who withdrew in confusion, and came in to surrender numbered over 1000." [527] "Captured weapons as follows." [528] "Guns----5[?] Heavy and light machine guns----50 Armored cars, automobile, etc.----210 Our losses: Dead----27 Wounded----83 Total--110" [531] "At 0900 on the 13th, the 11th Infantry regiment occupied the KEPARA-BATAS airfield."
{"r":"ord","src":"jm54","s":[520],"d":"1941-12-12","dq":"ctx","to":"41st Infantry regiment","act":"relieve","b":"stated","c":"h","note":"relieve the SAINI unit as front line unit"}
{"r":"ord","src":"jm54","s":[520],"d":"1941-12-12","dq":"ctx","to":"41st Infantry regiment","act":"attack","pl":"the east side of the road","b":"stated","c":"h"}
{"r":"ord","src":"jm54","s":[521],"d":"1941-12-12","dq":"ctx","t":"night","to":"The 11th Infantry regiment","act":"attack","pl":"the west side of the road","b":"stated","c":"h"}
{"r":"mv","src":"jm54","s":[522],"d":"1941-12-12","dq":"ctx","t":"about 1730 hours","u":"the enemy","sd":"C","kind":"withdraw","b":"stated","c":"h"}
{"r":"loss","src":"jm54","s":[525],"d":"1941-12-12","dq":"ctx","u":"The enemy","sd":"C","cat":"killed","n":[500,1000],"b":"estimated","c":"h"}
{"r":"loss","src":"jm54","s":[526],"d":"1941-12-12","dq":"ctx","u":"The INDIAN soldiers","sd":"C","cat":"captured","n":1000,"nq":"at_least","b":"claimed","c":"h"}
{"r":"eq","src":"jm54","s":[527,528],"d":"1941-12-12","dq":"ctx","u":"","sd":"C","item":"gun","how":"captured","ocr":1,"raw":"5[?]","b":"claimed","c":"m","note":"'Guns----5[?]'"}
{"r":"eq","src":"jm54","s":[527,528],"d":"1941-12-12","dq":"ctx","u":"","sd":"C","item":"mmg","n":50,"nq":"exact","how":"captured","b":"claimed","c":"h","note":"'Heavy and light machine guns----50'"}
{"r":"eq","src":"jm54","s":[527,528],"d":"1941-12-12","dq":"ctx","u":"","sd":"C","item":"vehicle","n":210,"nq":"exact","how":"captured","b":"claimed","c":"h","note":"'Armored cars, automobile, etc.----210'"}
{"r":"loss","src":"jm54","s":[528],"d":"1941-12-12","dq":"ctx","u":"","sd":"J","cat":"killed","n":27,"nq":"exact","b":"stated","c":"h"}
{"r":"loss","src":"jm54","s":[528],"d":"1941-12-12","dq":"ctx","u":"","sd":"J","cat":"wounded","n":83,"nq":"exact","b":"stated","c":"h"}
{"r":"pos","src":"jm54","s":[531],"d":"1941-12-13","t":"0900","u":"the 11th Infantry regiment","sd":"J","pl":"the KEPARA-BATAS airfield","rel":"at","b":"stated","c":"h"}

Not extracted: "Total--110" (a sum of the two parts), [523] and [529] (assessments).

**"Placed under command", decided and then restated: one `oob` (§5.11, §5.12); `by` from the cited antecedent (§5.13).** Singapore Island, 10 February 1942 (the day is in [6610]). [6621] "Realizing also that the security of 11th Division now largely depended on the co-ordination of its movements with those of 27th Brigade, Percival decided to place the latter under Key's command." [6622] "Pending the actual transfer, which he felt could not take place till he had seen Bennett, he sent a personal message by despatch rider to 27th Brigade instructing Maxwell to reoccupy Mandai Village, at the junction of the Mandai and Woodlands Roads." Next chunk: [6629] "Percival thereupon ordered Bennett to launch a counterattack, at the same time informing him that 27th Australian Brigade would be placed under command of 11th Division from 5 p.m. that day."
{"r":"oob","src":"kirby1","s":[6621],"d":"1942-02-10","dq":"ctx","u":"27th Brigade","sd":"C","par":"Key","rel":"under_command","b":"stated","c":"h","note":"decided by Percival"}
{"r":"ord","src":"kirby1","s":[6621,6622],"d":"1942-02-10","dq":"ctx","by":"Percival","to":"27th Brigade","act":"occupy","pl":"Mandai Village","b":"stated","c":"h","note":"message instructing Maxwell"}
{"r":"ord","src":"kirby1","s":[6629],"d":"1942-02-10","dq":"ctx","by":"Percival","to":"Bennett","act":"counterattack","b":"stated","c":"h"}

[6629] restates the placement of [6621] (now "11th Division … from 5 p.m."): the same fact, so no second `oob` and no `ord` for it. `to` of the counterattack is "Bennett", the commander addressed, because no unit is named. No `cmd` anywhere here: no command changed hands.

**A placement on a new date is a new fact; a list of two full names is two records.** [5124] "General Key ordered the 53rd Brigade to attack the Defile positions at 1400 hours on 21 January, with the Loyals as the spearhead." [5126] "At 1200 hours on 21 January, the 53rd Brigade and the 45th Indian Infantry Brigade were again placed under the command of Westforce, leading to some more uncertainty about the projected attack."
{"r":"ord","src":"prasad","s":[5124],"by":"General Key","to":"the 53rd Brigade","act":"attack","pl":"the Defile positions","b":"stated","c":"h","note":"at 1400 hours on 21 January, the Loyals as the spearhead; issue day not stated"}
{"r":"oob","src":"prasad","s":[5126],"d":"1942-01-21","t":"1200 hours","u":"the 53rd Brigade","sd":"C","par":"Westforce","rel":"under_command","b":"stated","c":"h","note":"'again placed': a new placement"}
{"r":"oob","src":"prasad","s":[5126],"d":"1942-01-21","t":"1200 hours","u":"the 45th Indian Infantry Brigade","sd":"C","par":"Westforce","rel":"under_command","b":"stated","c":"h"}

**A commander named in passing is not a `cmd`; a composition list is one `oob` per member, even in a footnote the segmenter did not flag.** [6619] "He accordingly ordered III Corps to form a force of three battalions and move it to a rendezvous near the Racecourse, where it was to come under the orders of Western Area." [6620] "This force, drawn from different brigades of 18th British Division and commanded by Lieut.-Colonel L. C. Thomas, became known as 'Tomforce'. It began to arrive at rendezvous at 5 p.m. on the roth." [6625] "1 'Tomforce' was composed of: 18th Battalion Reconnaissance Corps 4th Norfolk (from 54th Brigade) 1/5th Sherwood Foresters (from 55th Brigade) One battery 85th Anti-Tank Regiment The staff, signals and transport for the force were found by 18th Division." [6626] "One battery of 5th Field Regiment supported the force from the 11th February."
{"r":"ord","src":"kirby1","s":[6618,6619],"d":"1942-02-10","dq":"ctx","by":"Percival","to":"III Corps","act":"form","b":"stated","c":"h","note":"a force of three battalions"}
{"r":"ord","src":"kirby1","s":[6618,6619],"d":"1942-02-10","dq":"ctx","by":"Percival","to":"III Corps","act":"move","pl":"a rendezvous near the Racecourse","b":"stated","c":"h","note":"'move it' = the new force"}
{"r":"oob","src":"kirby1","s":[6619,6620],"d":"1942-02-10","dq":"ocr","u":"This force","sd":"C","par":"Western Area","rel":"under_command","ocr":1,"raw":"roth","b":"stated","c":"h","note":"'was to come under the orders of Western Area'; became known as Tomforce"}
{"r":"pos","src":"kirby1","s":[6619,6620],"d":"1942-02-10","dq":"ocr","t":"5 p.m.","u":"Tomforce","sd":"C","pl":"a rendezvous near the Racecourse","rel":"near","ocr":1,"raw":"roth","b":"stated","c":"h","note":"began to arrive"}
{"r":"oob","src":"kirby1","s":[6625],"u":"18th Battalion Reconnaissance Corps","sd":"C","par":"Tomforce","rel":"part_of","b":"stated","c":"h"}
{"r":"oob","src":"kirby1","s":[6625],"u":"4th Norfolk","sd":"C","par":"Tomforce","rel":"part_of","b":"stated","c":"h","note":"from 54th Brigade"}
{"r":"oob","src":"kirby1","s":[6625],"u":"1/5th Sherwood Foresters","sd":"C","par":"Tomforce","rel":"part_of","b":"stated","c":"h","note":"from 55th Brigade"}
{"r":"oob","src":"kirby1","s":[6625],"u":"One battery 85th Anti-Tank Regiment","sd":"C","par":"Tomforce","rel":"part_of","b":"stated","c":"h"}
{"r":"oob","src":"kirby1","s":[6626],"d":"1942-02-11","u":"One battery of 5th Field Regiment","sd":"C","par":"the force","rel":"support","b":"stated","c":"h"}

Not extracted: a `cmd` for Lieut.-Colonel Thomas ("commanded by" names a commander but states no change), and the staff, signals and transport of [6625] (not units of the §2 grain).

## 10. Checklist

- Every sentence stating a strength, loss, time, move, position, demolition, order, command change or organisation is covered, at the grain of §2.
- Every `u`, `pl`, `to`, `fr`, `att`, `def`, `by`, `pu`, `par` is findable in the cited sentences; antecedents cited; no inferred `cmd` (§5.13).
- One record per fact; lists split one record per item (§5.12, §5.14); "placed under command" is one `oob` (§5.11).
- `ord` only for orders and plans; `mv` and `pos` only for what happened.
- `dq` matches §3; `d` on orders is the issue date.
- `eng` ids unique in the file; every `e` names an `eng` you wrote.
- No sums, no corrected spellings, no `n` on `ud`, no `pl` on `mv`, no value outside §7, `x` used sparingly.
- Run `python3 extract/check.py <your file> --seg extract/full/seg` and fix every ERR.

## Changes from v0.2

- Sources for the full run: `bp` (Brooke-Popham's despatch) and Wigmore chapters `wig07` … `wig17` (§1.3, §1.8).
- §5.11 "placed under command" is `oob`, also when decided or ordered; never an `ord`; a new placement on a new date is a new record.
- §5.12 one record per fact (no duplicates for restated lists, recaps, decisions and their orders, restated clauses of one order).
- §5.13 slot rules: `by`, `pu`, `to`, `par` name only what the cited sentences name; no inferred events (no `cmd` for a commander only named).
- §5.14 lists: one record per item, never items left in a `note`.
- §4 table rows for `oob` and `cmd` updated to match; checklist (§10) updated; three new worked examples (Kirby s6618–6629, Prasad s5124–5126), all outside the test slices and cited by no gold record.
- The `check.py` date check no longer reads "lost" or "and" as OCR days, reads "the 15th Gemas" as a day, and reads "1 5 January" as an OCR-garbled 15th.

## Changes from v0.1 (in v0.2)

- Type decision table (§4) and rulings (§5) for: one-sided `eng`; ids across chunks; `e` links and claims; captured-equipment lists; items; air combat; `n` on `ud` and `pl` on `mv`; oob direction; Percival's "I"; heading date ranges; OCR days and "night of 4/5"; `src` vs chunk id; captions.
- Grain and exclusions (§2) made explicit. `x` restricted to a closed list of kinds.
- `dq` gains `ocr`; a legible day in a cited sentence means no `dq` (§3).
- Schema: item `gun`, `rifle`, `rolling_stock`; act `reinforce`; x kinds closed; `eng` needs `att` or `def` (not both); oob `composed_of` and `reinforced_by` deprecated.
- Worked examples are all from outside the test slices.
