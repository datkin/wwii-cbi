# Extraction test: Haiku on the 7–14 January gold slice

Status: **phase 1 pilot, scoring round.** This note follows `2026-12-18-trial-extraction.md` and `2026-12-18-jm54-reconciliation.md`. §8 records the round-2 preparation (gold v1, schema and instructions v0.2).
- Run: `extract/runs/haiku-v0/`. Haiku used `INSTRUCTIONS_v0.md` (v0.1) on the pilot chunks. There are six files and 1,642 records. All of them pass `check.py` with no errors; 85 carry soft name-not-in-cited warnings.
- Scorer: `extract/score.py`. Tests: `extract/test_score.py`, all passing. Coverage map: `extract/pilot/coverage.json`.
- Outputs, all in the run directory: `score.md` and `score.json`; `unmatched_pred.jsonl` and `missed_gold.jsonl`, with the cited text attached; `adj_sample_ids.json` and `adjudication.jsonl`, which hold the hand labels behind §4.
- Every figure below comes from `score.json` or from counts of the adjudication labels. Where a figure is extrapolated from the sample, it says so.

## 1. How the scoring works

**Matching.** Each source id is matched separately. Within a source, a predicted record is paired with at most one gold record by Hungarian assignment on a pair score. A pair is allowed only if all of these hold:
- the two records have the same `r`;
- the cited sentences overlap, or lie within ±2 of each other;
- `d` is equal, or missing on one side. A difference of one day is also allowed when the two records share a cited sentence (see §5);
- the actor agrees. The scorer takes the fuzzy similarity of the unit field (`u`, `att`/`def`, `to`/`by`, `par`, `who`, `tgt`) and requires it to be at least 0.35. Generic actors ("the enemy", "our forces", "I") match anything. If neither side names an actor, the place field must agree in the same way instead. `x` records have no name gate.

Before names are compared they are normalised for:
- case and punctuation;
- the transcriber markers;
- ordinal suffixes;
- OCR digit/letter confusions inside numeric tokens (`llth` → 11, `2/tst` → 2/1, `gth` → 4 or 9);
- plural -s.

Two names whose unit numbers are all different are penalised, so "2/10 Baluch" does not match "3/17 Dogras". For `oob`, the scorer also tries the prediction with `u` and `par` swapped and `part_of`/`composed_of` inverted.

The pair score adds up the overlap of the cited sentences, the name similarity, agreement on the identifying closed fields (`cat`, `item`, `act`, `rel`, …), agreement on the numbers within 10%, an equal date, and, for `x`, the similarity of `txt`.

**Coverage.** The trial note does not list complete and light days explicitly. It does say that the Wigmore gold is "Gemas only", and the JM-54 note says which pages were coded. I combined that with where gold citations are dense, and read every uncited run longer than about 6 sentences. The result is `coverage.json`:

| src | complete spans (precision counted here) | light / not coded |
|---|---|---|
| kirby1 | 4715–5021, 5171–5203 (the whole slice) | — |
| prasad | 4230–4333, 4554–4579, 4601–4604, 4635–4847 | 4207–4229 (terrain, 4 Jan), 4334–4347 (analysis), 4580–4600 (Segamat conference), 4605–4634 (Selangor, 1–5 Jan) |
| perc | 2099–2227 | 2228–2239 (paras 315–316) |
| wig11 | 355–357, 428–455, 643–651 | everything else in the chapter. The Gemas gold is selective, and 303–327 and 370–390 are spot facts only. |
| jm54 | 800–973 (pp. 071–087), 1072–1085 (appendix statistics), 401–402 (p. 034 chart), 1352–1353 (p. 120 table) | 749–799, 974–1071, 392–400, 1346–1351 |

- A record counts as inside a span when its **last** cited sentence is in it, because antecedents come earlier.
- **Precision** counts only predictions inside complete spans.
- **Recall** is reported on all gold in the six slices, and separately on gold inside complete spans (`R_cov`).
- `gold_jm54_totals` records count wherever a slice covers them, which is 14 records (p. 034, the p. 095–096 appendix, p. 120).

**Leakage.** All ten worked examples in `INSTRUCTIONS_v0.md` are Kirby gold records. Between them they cite 18 sentences: 4716, 4743–44, 4785–86, 4792–96, 4798, 4822, 4824–25, 4830 and 4894–96. Every headline number drops the 18 gold records and the 26 predictions that cite any of these sentences. `score.md` also reports the numbers with them left in; the overall difference is +0.01 in both P and R, and kirby1 rises from P 0.34/R 0.86 to P 0.36/R 0.88.

**Sanity tests** (`test_score.py`):
- Gold scored against itself gives P = R = 1, with every field agreeing.
- Dropping 10% of the gold gives R ≈ 0.9 with P = 1.
- Changing 20 values of `n` (and 5 others by 5%) leaves P and R unchanged, and the number table shows 20 wrong and 5 within 10%.
- A garbled unit name breaks the match, but OCR and case variants do not.
- A ±2 sentence offset, a missing date, an inverted `oob` and a one-day date offset on a shared sentence all still match.
- A junk prediction in a light span is not counted.

## 2. Headline: precision and recall

The numbers are leak-free. "Adjudicated" applies the sample rates in §4 to the unmatched records, so it is an estimate.

| | P | R (all gold) | R_cov | F1 |
|---|---|---|---|---|
| raw (strict type) | **0.44** (477/1081) | **0.82** (499/607) | 0.82 | 0.57 |
| adjudicated, strict type | **≈ 0.68** (0.59–0.77) | **≈ 0.88** | — | ≈ 0.77 |
| adjudicated, fact-level (right fact, any record type) | ≈ 0.85 | ≈ 0.89 (scorer's loose diagnostic: 0.93) | — | — |

The adjudicated figures were computed as follows:
- **Precision.** 16 of the 38 sampled unmatched predictions that are still unmatched are correct facts: 15 that the gold missed, plus 1 residual matcher miss. The 95% interval on that rate is about ±0.16. Applied to the 604 unmatched predictions inside complete spans, it gives about 254 more true positives.
- **Recall.** I removed the gold errors (about 3) and added the facts the gold missed (about 238) to the denominator. If the gold-missed facts are left out of the denominator, strict recall is 0.83.
- **Fact-level.** This also counts as correct the predictions that state a gold fact under another record type (12 of the 38).

**By record type** (raw):

| type | pred in cov | P | gold | R | note |
|---|---|---|---|---|---|
| loss | 59 | 0.66 | 46 | 0.87 | |
| ud | 44 | 0.66 | 42 | 0.69 | numbers right when found; strengths as `strw` often missed |
| eng | 66 | 0.65 | 56 | 0.79 | |
| eq | 47 | 0.62 | 32 | 0.91 | |
| oob | 108 | 0.56 | 80 | 0.88 | 0.43/0.65 before the inverse-direction fix |
| dem | 40 | 0.55 | 27 | 0.85 | |
| pos | 148 | 0.54 | 109 | 0.78 | |
| ord | 151 | 0.38 | 71 | 0.83 | |
| mv | 231 | 0.36 | 94 | 0.90 | heavy over-extraction; used for orders and positions |
| air | 18 | 0.33 | 11 | 0.55 | |
| cmd | 19 | 0.26 | 6 | 0.83 | |
| x | 150 | **0.15** | 33 | 0.73 | 127 of the unmatched; mostly terrain, plans, assessments |

**By source** (raw, then precision adjudicated with the per-source sample rate where the sample has 10 or more records; otherwise the overall rate):

| slice | pred in cov | P raw | P adj. | gold | R raw |
|---|---|---|---|---|---|
| kirby1 | 397 | 0.34 | ≈ 0.65 (n=17) | 156 | 0.86 |
| prasad | 279 | 0.57 | ≈ 0.66 (n=10) | 216 | **0.74** |
| jm54_a | 251 | 0.44 | ≈ 0.64 (n=11) | 143 | 0.84 |
| perc | 114 | 0.42 | ≈ 0.67 | 54 | 0.89 |
| wig11 | 23 (234 outside coverage) | 0.43 | ≈ 0.67 | 24 | 0.92 |
| jm54_bc | 17 | 0.82 | — | 14 | 1.00 |

Once adjudicated, precision is about the same everywhere, at about 0.65. The raw spread comes from how much finer Haiku's grain is than the gold's. In Kirby, Haiku writes 2.5 records for every gold record. Prasad's unmatched predictions are mostly type disagreements (6 of the 10 sampled), not invented facts.

## 3. Field accuracy on matched pairs (499 pairs)

**Closed lists.** Accuracy = agree / (gold has the field).

| field | acc | main confusion (gold → pred) |
|---|---|---|
| sd | 0.99 | 22 extra (pred sets it where gold left it out) |
| b | 0.97 | stated→claimed 6 |
| obj | 0.96 | |
| how | 0.90 | |
| cat | 0.85 | survivors/destroyed/casualties → dead_or_ineffective |
| eff | 0.83 | |
| act | 0.80 | attack/hold/move → occupy |
| c | 0.79 | h→m 83: Haiku is less confident than the gold author |
| item | 0.79 | gun_field/mmg → weapon |
| kind (mv) | 0.79 | pursue→advance 7, reinforce→advance 3, landing→advance 2 |
| ocr | 0.70 | 12 missed, 15 extra |
| post | 0.60 | mostly left out |
| rel | 0.55 | `at` left out 42 times |
| nq | 0.54 | `exact`/`all` left out 20 times |
| out | 0.50 | halted→held; often left out |
| mode | 0.50 | left out |
| tac | **0.14** (mean Jaccard 0.64) | tags left out: surprise, tank, close, arty |
| dq | 0.10 | 80 missing, 145 extra |

**Numbers.**
- `n` is 35/38 exact, with 1 wrong.
- `tanks`, `off`, `ors` and `guns` are all exact.
- `all` is 0/8: Haiku writes `men` instead (7 extra `men`). The number is right but the key is wrong.

**Names.** These are scored as exact or fuzzy (≥ 0.6):
- `u` 0.89, `pl` 0.83, `to` 0.90, `att` 0.93, `def` 0.82, `par` 0.87, `by` 0.80;
- `pu` 0.62 (13 missing);
- `t` 0.68 (25 missing, mostly "at 0500" against "0500");
- mean Jaccard of cited sentences 0.82;
- the `e` link resolves to the right `eng` in 23 of 29 cases.

**Dates.** `d` is present in only 709 of the 1,642 predictions (43%); the gold has it in 89%. On matched pairs where the gold has `d`, the prediction leaves it out in 204 of 425, has it wrong in 6 and exact in 215. Haiku leaves the date out whenever it comes from context, even though rule 7 asks for `d` plus `dq:"ctx"`. It also sets `dq:"ctx"` in 145 places where the gold does not. This is the largest single field defect.

## 4. Adjudication

The sample was stratified by type: 40 of the 621 unmatched predictions in complete spans, and 40 of the 129 missed gold records, both from the first scoring pass. I read the cited sentences for each one. The labels are in `runs/haiku-v0/adjudication.jsonl`.

**Unmatched predictions (40):**

| label | n | examples |
|---|---|---|
| correct, gold missed it | 15 | Stewart orders the detachment to delay at 9 a.m. (kirby s4839); 2/16 Punjab part_of 15th Bde (s4871); Wavell plan item (d) (prasad s4570); the IWASE fight with about 600 near MACHI on the 15th (jm54 s973); 28 Bde Group into harbours, 4 Jan (perc s2099); Heath's order split into hold + withdraw (s4988–89) |
| wrong: a gold fact coded as a different type | 12 | planned positions coded as `pos` where gold has `ord` (prasad s4235, s4237); "sent to" coded as `mv` where gold has `pos`/`ord` (s4579, s4771, s4829); KL "invaded at 2000" as `mv` where gold has `pos` (jm54 s848); stores destroyed as `eq` where gold has `dem` (kirby s5014); 30 tanks as `x` where gold has `ud` (s4813) |
| wrong, other | 1 | 200 civilian casualties as `loss`; they belong in the gold `air` record (s4978) |
| out of scope | 7 | terrain (kirby s4756); "realised the bridge would be captured intact" (s4867); Bennett's preference (s4898); the 3rd Air Group attacking MEDAN (jm54 s894); a retrospective "withdrawn 176 miles" (s4770) |
| duplicate | 2 | the same list item as both `x` and `eng`; two `ud` records for the 5th Division resting |
| matcher false negative | 3 | `oob` stated the other way round, twice (kirby s4747, jm54 s940); an `x` with a different `u` from the gold `x` (s4833) |

**Missed gold (40):**

| label | n | examples |
|---|---|---|
| genuinely missed | 21 | the anti-tank troop overrun (kirby s4845); tanks at Slim River Bridge, 8.40 a.m. and in the afternoon (s4852, s4861); HQ 5th Div in KL (s5010); the seaborne battalion at Kajang (s5008); the Tamil refugee's tank report (prasad s4250); the minefield (s4252–54); the Japanese "detachment of 30 tanks" (s4259); 5/11 Sikh withdrawn (s4740); the LoC unit moves of 14 Jan (s4835–36); Ichikawa `same_as` III/11th (jm54 s845); 6/15 Bde loss claim (s908) |
| found under another type | 11 | tanks reach the bridge (gold `pos`, pred `mv`); 12th Bde to Singapore (gold `ord`, pred `mv`); Japanese enter KL (gold `pos`, pred `mv`); JM fight-list items (gold `eng`, pred `x`) |
| matcher false negative | 5 | three `oob` inversions (KOUDA composition, 45th Bde/Westforce, 1st Echelon); an order dated the day of issue in the gold and the day of execution in the prediction (jm54 s823); the same for the list's KUALA KUBU entry |
| gold error | 3 | an `oob` with no `par` (kirby s4947); `reinforced_by` in the wrong direction ("5/11th Sikhs reinforced_by 15th Brigade", s4990); a figurative loss coded with `c:"l"` (prasad s4290) |

**Matcher fixes, then a rescore.**
1. `oob` is now matched in either direction, and `part_of`/`composed_of` are inverted when scoring `rel`.
2. A date one day off is accepted when the two records share a cited sentence.
3. `x` is no longer gated on `u`, and its `txt` is used in the pair score.
4. "I" and "we" count as generic actors. In Percival, "I" is Percival.

The fixes matched 7 of the sampled missed gold records and 2 of the sampled predictions. In total they raised R from 0.79 to 0.82 and P from 0.43 to 0.44. The rescored run still has 1 sampled matcher miss: the `x` whose gold partner had already been assigned to another prediction. That gives a residual matcher false-negative rate of about 1 in 38 predictions.

The scorer also runs a diagnostic second pass. It pairs leftover gold with leftover predictions of a different type that share a sentence and an actor. It finds 64 such pairs; the most common are pos→mv (11), ord→mv (5), ord→pos (4) and eng→x (4). A spot check of 10 pairs found about 7 genuine, so treat this pass's R_any_type of 0.93 as an upper bound.

**What this says about the gold.** About 40% of Haiku's unmatched predictions in "complete" spans are true facts that the gold lacks. Extrapolated, that is roughly 240 records against 587 gold records in those spans. Most of them are finer-grained than the gold: split orders, each unit in a list, plans, and sub-unit moves. So the gold is complete at its own grain, not at Haiku's. Gold v1 should either adopt the finer grain or state its grain explicitly in the instructions.

## 5. Main error modes

1. **Over-extraction into `x` and `mv`.** There are 256 `x` predictions against 33 in the gold, and only 23 of the `x` predictions are matched. Their `kind`s are fight_location, terrain, plan, stores, assessment, reporting, conference, no_contact and statistic. There are 352 `mv` predictions against 94 in the gold: Haiku codes "was sent to", "was to go to" and "occupied" as moves.
2. **Record-type choice for plans and occupations.** A planned disposition ("2/1 Gurkha was to hold a position between …") is `ord` in the gold, but Haiku writes `pos` or `mv`. An occupation ("invaded KL at 2000") is `pos` in the gold and `mv` in Haiku. These account for 12 of the 40 sampled false positives and 11 of the 40 sampled misses.
3. **Dates left out when they come from context.** Only 43% of predictions carry `d`, and `dq` is wrong in both directions.
4. **Engagement coding is thin.**
   - `tac` agrees exactly in 14% of cases, and the tags left out are surprise, tank, close and arty.
   - `out` is left out or confused (halted→held).
   - Small engagements implied by the narrative, such as the troop overrun and the tanks driving past 2/9 Gurkhas, are missed or coded as `mv`.
5. **Relational fields.**
   - `oob` direction is inverted. This is now handled by the scorer, but the data still needs one convention.
   - `rel:"at"` is left out 42 times.
   - `all` is written as `men`.
   - `pu` is often left out.
6. **Recall gaps are in descriptive Commonwealth prose**, which is why Prasad's recall is 0.74. The misses are war-diary detail in long sentences: refugee intelligence, minefields, the Japanese tank count quoted from 4/19 Hyderabad, and the unit-by-unit moves of 14 Jan in one list sentence. Haiku also misses the second and later items in list sentences (the 6/15 Bde claim, the moves in s4835–36).
7. **Facts the instructions put out of scope** still appear: terrain, retrospective analysis, and a commander's perceptions. There were 7 in 40 sampled false positives.

## 6. Fixable by instructions, or does it need a stronger model?

**Likely fixable in v0.2 of the instructions:**
- *Dates.* Make `d` mandatory whenever any date is recoverable from the chunk heading or the earlier text, with `dq:"ctx"`. Give one example of each, and add a check rule: a record with no `d` must have no date anywhere in the chunk. Error mode 3.
- *Type decision table.* Add a short table:
  - "was to / ordered to / planned" → `ord`;
  - "occupied / entered / reached X at T" → `pos`, plus `mv` only if a route or origin is given;
  - "sent to" → `ord` when it is an order, `mv` when the move is narrated as done;
  - stores destroyed by own side → `dem obj:stores`;
  - a counted enemy strength → `ud`.

  This addresses error mode 2.
- *`x` budget.* Use `x` only for naval, obstacle, supply and intelligence facts with a date or a number. List the excluded kinds: terrain, assessments, plans, proposals and conference narratives. Error modes 1 and 7.
- *Key glossary.*
  - "all ranks" → `all`, not `men`;
  - `oob` direction: write "X part_of Y" and never "Y composed_of X" for a list, or the reverse, but fix one convention for lists;
  - `rel:"at"` is required when `pl` is a point.

  Error mode 5.
- *List sentences.* Add a worked example of a list sentence with five items giving five records. It should not come from the gold, so as not to leak again. Error mode 6, in part.
- *Grain.* State the grain: split compound orders, yes or no; record a sub-unit move only when it is timed. This also needs a matching decision for gold v1.

**Probably needs a stronger model, or two-pass extraction:**
- `tac` and `out` coding. They need a judgement about the whole action across several sentences, and Haiku's 0.14 and 0.50 are far below its other fields.
- Engagements that are implied rather than labelled ("the leading tanks drove past … the battalion remained steady").
- Recall on dense war-diary prose (Prasad 0.74): long sentences carrying three or four facts.
- Choosing antecedents for `s` (sentence Jaccard 0.82) and `pu` (0.62).

## 7. Recommendation

- **Haiku with instructions v0.2. Not Haiku as-is.**
  - Raw recall is already 0.82 (about 0.88 adjudicated), and recall is the expensive thing to fix.
  - Adjudicated precision is about 0.68 at strict type and about 0.85 at the fact level.
  - Most of the remaining loss comes from type choice, over-extraction into `x`/`mv`, and missing dates. All of these are instruction problems.
  - The resolver can absorb low precision on `x` records by dropping them, but it cannot absorb missing dates.
- **A Sonnet comparison is worth running**, because it is cheap (well under $2 for this slice at the trial note's prices). Run it on:
  - **prasad**: lowest recall, and dense war-diary prose;
  - **kirby1**: the most over-extraction, where the fine engagement coding (`tac`, `out`, implied engagements) matters for Slim River. Score it leak-free;
  - **jm54_a**: list sentences, and the JM rules.

  Percival, Wigmore and jm54_bc are not worth it: they are small, already at recall ≥ 0.89, or barely covered by the gold.
- **Order of work.**
  1. Write v0.2.
  2. Rerun Haiku and Sonnet on those three slices with v0.2.
  3. Score both.
  4. Adopt Sonnet only if it gains more than about 0.1 F1, or fixes `tac`/`out`, on top of Haiku v0.2.
- **Gold v1, alongside.**
  - Fix the 3 gold errors found here: kirby s4947 `oob` with no `par`, kirby s4990 `reinforced_by` direction, prasad s4290.
  - Decide the grain and the type conventions in §6.
  - Add the confirmed gold-missed facts from `unmatched_pred.jsonl`. This lowers the adjudication burden of every later run.
  - Move the worked examples in `INSTRUCTIONS` to sentences outside the gold slice.

## 8. Round-2 preparation: gold v1, schema v0.2, instructions v0.2

Done on 2026-12-18, before round 2. Nothing in §1–7 was rescored: the `runs/haiku-v0/` files are the round-1 record against gold v0.

### 8.1 Gold grain (gold v1)

Gold v1 codes the slice at the grain the v0.2 instructions ask for (`INSTRUCTIONS_v0.2.md` §2), so a correct extractor and the gold should agree record for record:
- Units of company, battery, squadron or troop and above. Smaller parties appear only as an `eng` side, in `loss`/`eq`, or as a commander in `cmd`.
- **Split:** each item of a compound order (e.g. the five stages of Heath's withdrawal programme, Kirby s4904–05); each unit in a disposition or composition list; each line of a captured-equipment list. Joint names that share one noun ("15th and 28th Brigades") stay one record.
- **Type conventions** follow the v0.2 decision table: "was to / ordered / planned / decided" is `ord`; narrated moves are `mv`; reached/occupied/captured is `pos` (plus `mv` only with an origin or route); dispositions are `pos`; own stores destroyed are `dem obj:stores`; a counted enemy force is `ud`; aircraft shot down are `eq`.
- **oob:** member `u` part_of formation `par`; a reinforcement is `u` attached to `par`. Each relation once per file.
- **Not coded:** background, terrain, assessments, perceptions, proposals and contingent plans, conferences as such, restatements and retrospective summaries, no-change order items, captions, biography/citation footnotes.
- **`x`** only for the closed kinds (naval, obstacle, comms, intel, supply, command, method, stats, status, other) with a date, number or place.
- **Dates:** `d` whenever the day is recoverable; `dq` is absent when the day is legible in a cited sentence, `ocr` when it is there but garbled, `ctx` otherwise. Order `d` = issue date.

### 8.2 Migration (`extract/pilot/gold_v1.py`)

The script is idempotent (a second run changes nothing) and rewrites every `gold_*.jsonl` in normalized key order. Steps and counts (gold v0 had 625 records):
1. oob `composed_of` → u/par swapped, `part_of`: 20 records. Three more `composed_of` records had no `par` and were split instead (step 5).
2. oob `reinforced_by` → `attached` (u is already the reinforcement): 6. This fixes the Kirby s4990 direction error from §7.
3. eq items: one `weapon` ("Rifles--about 65,000") → `rifle`; three generic-gun `gun_field` (JM-54 "guns of several types", "Cannons", Percival "a large number of guns") → `gun`.
4. x kinds mapped to the closed list (20 of 34 changed, e.g. mobility/jp_method → method, railway/bottleneck/sickness → supply, campaign_stats → stats); the one terrain record (JM-54 s927) deleted.
5. Fixes:
   - Kirby s4947 oob with no `par` → "15th and 28th Brigades" part_of "11th Indian Division" (§7 error 1).
   - The other three no-`par` Kirby oobs split into members: 15th Brigade (4, footnote s4736), Brigadier Moir's force (11, s4735), 45th Indian Infantry Brigade (3, s5188).
   - Prasad s4290 figurative loss ("followed their leaders into oblivion") deleted (§7 error 3).
   - Kirby air s4971–73 and s4974–78: `lost` now means the attacker's aircraft lost (6 Japanese fighters; none stated for the 13 Jan raid), and `kill` means casualties caused (200 civilians on 13 Jan, none on 12 Jan). The Buffaloes and fighters lost in air combat moved to three new `eq` records.
   - Kirby s4904–05 withdrawal programme: one `ord` split into its five stages.
6. dq recomputed on every dated record with `check.day_status`: `ctx` 108 → 454, `ocr` 0 → 35, no `dq` 432 → 211 (of dated records). Gold v0 often left `dq` out for days taken from context.
7. **Additions:** 214 records, each with `note` "gold v1 addition (round-2 prep)", all with their last cited sentence inside a complete span. They are the facts round 1 found and §4 confirmed as gold misses, plus the rest at the §8.1 grain. By file: kirby 70, prasad 48, jm54 53, jm54_totals 3, percival 32, wigmore 8. By type: ord 61, pos 40, mv 32, oob 32, eng 13, cmd 10, eq 8, dem 5, air 4, ud 3, loss 3, x 3. Notable gaps closed: JM-54 Kuantan (s878–885, previously uncoded), Gemas 15–24 Jan (s954–963), the Prasad Operation Order No. 16 phases (s4770–72), Percival's 10 and 12 Jan orders (s2172–2201).

Gold v1: **846 records**, `check.py` 0 errors, 0 warnings. `coverage.json` carries `"version"`; its spans are unchanged.

Round-1 output rescored against gold v1, as a baseline for round 2 (scratch run, not saved over `runs/haiku-v0/`): P = 0.61 (679/1107), R = 0.83 (702/846). Against gold v0 it was P = 0.44, R = 0.82. Most of the precision gain is gold that round 1 found and gold v0 lacked.

### 8.3 Schema v0.2 (`extract/check.py`)

- `dq` gains `ocr`; `dq` without `d` is an error. New soft check: `dq` against the cited text (`day_status`: a day needs an ordinal suffix, an adjacent month, or a night form, so "11th Division" and "5/14th Punjab" are not days; OCR day tokens such as "roth", "gth", "rath", "i6th", "2oth" are read as garbled days).
- item `gun`, `rifle`, `rolling_stock`; act `reinforce`; x `kind` is a closed list.
- `eng` needs `att` or `def`, not both.
- oob `composed_of`, `reinforced_by` still validate but warn (deprecated). `score.py` still treats `composed_of` as the inverse of `part_of`; `test_score.py` now tests that inverse from the gold's `part_of` side.
- File-level warnings: a repeated `eng` id; an `e` naming no `eng` id in the file.

### 8.4 Segmentation chunk ids

`seg.py` chunk ids were `<src>-NNN`, so the two files of one source (`prasad_a`, `prasad_b`) both had `prasad-001`, and so on. They are now `<file>-NNN` (e.g. `prasad_b-001`); `src` is unchanged. All 10 pilot segmentations were regenerated with the `test_seg.py` commands: every `*.sents.jsonl` is byte-identical to before, and the chunk files differ only in the `chunk` field. The 42 chunk ids are unique, and `test_seg.py` checks this.

### 8.5 Instructions v0.2 and the run brief

- `extract/INSTRUCTIONS_v0.2.md` (v0.1 kept as `INSTRUCTIONS_v0.md`): type decision table with "not this" column, `x` restricted, grain and exclusions, the `dq` rules, and rulings on the 12 recurring ambiguities from round 1 (one-sided `eng`; OCR days and night dates; Percival's "I"; plan/order vs move; ids and fights across chunk boundaries; claims and `e` links; captions; heading date ranges; equipment lists and items; `n` on `ud` and `pl` on `mv`; captured-equipment lists; `src` vs chunk id).
- Its 39 worked-example records come from Kirby s5209–5325 (Muar), Prasad s4409, Percival s2422 and s2530, and JM-54 s520–531 (Jitra). These were segmented with `seg.py`, so they carry real sentence numbers. All pass `check.py` with 0 warnings, and none cites a sentence that any gold record cites or that lies in a slice. `score.py --instructions extract/INSTRUCTIONS_v0.2.md` therefore excludes 0 gold and 0 predictions.
- `extract/runs/BRIEF_v0.2.md`: the template prompt for a run, with placeholders for the model, input files, output file and run name. It covers the blind rules, chunk-at-a-time writing, the `check.py` fix loop and the return format, and it includes the round-2 slice table.

## 9. Round 2: Haiku vs Sonnet on instructions v0.2

**Runs.**
- `runs/haiku-v0.2/`: all six slices.
- `runs/sonnet-v0.2/`: kirby1, prasad and jm54_a.
- `runs/haiku-v0.2-same3/`: Haiku rescored on Sonnet's three slices only.

All scores are against gold v1 (846 records), with no example leaks.
The blind adjudication is in `runs/compare-v0.2/`: 40 unmatched predictions and 25 missed gold records per run, labelled without knowing the run.

### Headline, same three slices

| | Haiku | Sonnet |
|---|---|---|
| raw P / R | 0.64 / 0.82 | 0.65 / 0.82 |
| adjudicated P (±≈0.05) | ≈0.77 | ≈0.81 |
| adjudicated P, counting type-convention disputes as correct | ≈0.85 | ≈0.86 |
| hallucinated facts in sample | 0 / 40 | 0 / 40 |
| unmatched: true facts the gold lacks | 11 / 40 | 17 / 40 |
| unmatched: wrong type | 17 / 40 | 8 / 40 |
| unmatched: duplicates | 6 / 40 | 9 / 40 |
| check.py warnings left (kirby1) | 45 (paraphrased names) | 4 (checker false positives) |
| subagent tokens, 3 slices | ≈0.88 M | ≈0.50 M |
| wall time per slice | 10–16 min | 6–7 min |

Haiku on all six slices: P 0.65, R 0.81.

### Field accuracy on matched pairs (581 pairs each, same slices)

| field | Haiku | Sonnet |
|---|---|---|
| d | 0.76 | 0.84 |
| dq | 0.68 | 0.71 |
| rel | 0.80 | 0.90 |
| act | 0.80 | 0.90 |
| out | 0.47 | 0.66 |
| post | 0.52 | 0.73 |
| tac | 0.26 | 0.38 |
| pu | 0.42 | 0.60 |
| pl | 0.86 | 0.91 |
| c | 0.85 | 0.77 |
| e_link | 0.84 | 0.70 |

The adjudication sample gives the opposite signal. It tags field slips on correct records at 2 of 14 for Haiku and 6 of 19 for Sonnet: unsupported `by` values, and one invented "assumed command" event. That sample is small, while the scorer's comparison covers 581 pairs, so the scorer's comparison is the stronger evidence.

### Reading

- **Fact finding is a tie.** Both models find the same facts at the same rate, and neither invents core facts. True recall is about 0.9 for both: about 40% of "missed" gold turns up under another type.
- **Sonnet types and fills fields better.** It has half as many type errors. It is more accurate on dates, outcomes, order kinds and posture, and it copies names verbatim.
- **Haiku is a little more cautious.** It has fewer duplicates and slightly fewer unsupported slot fills. It sets `c` closer to the gold.
- **Cost.** Sonnet used about 0.57× Haiku's tokens and ran about 2× faster. At a per-token price ratio of about 3×, a Sonnet run costs about 1.7× a Haiku run. For the whole corpus (about 450 chunks), that is about 9–10 M Sonnet tokens against about 16 M Haiku tokens.

### Recommendation

**Use Sonnet with instructions v0.2 for the full-corpus extraction.**

The deciding factor is downstream cost. The game data needs correct dates, outcomes and verbatim unit names: `resolve.py` links facts to units through those names, and the calibration uses the dates and outcomes. Haiku's paraphrased names and its field accuracy, 8–20 points lower, would have to be repaired by hand or by a second pass. Either repair costs more than the price difference.

**Before the full run:**
1. **Gold conventions.** Make gold v1 follow the v0.2 §4 type table for "arrived/reached" (`pos`) and "was to" (`ord`). Fix the 5 gold errors found here: gold 407, 756, 666 and 778, and the Key `cmd` date.
2. **check.py false positives.**
   - Unit-name detection reads "15th Gemas" as a unit.
   - The OCR-day detection fires on "lost" and on the spaced "1 5 January".
3. **Instructions v0.3.**
   - A rule against duplicates: one record per fact, even when a list is restated.
   - Slot rules: `by` must be named in the cited sentences, and no event may be inferred.
   - A list ruling to match the gold: split lists into one record per item.
4. **Spot-check during the full run.** Adjudicate a 40-record sample from every 100 chunks.

### Addendum: round-3 prep (gold v1.1, check.py, instructions v0.3, full segmentation)

Done on 2026-12-18, working through the "Before the full run" list. Items 1–3 are done; item 4 is in `extract/full/PLAN.md` §3.

**Gold v1.1** (`extract/pilot/gold_v1_1.py`, run after `gold_v1.py`; idempotent, and `gold_v1.py && gold_v1_1.py` reproduces the files byte for byte). 846 → **860 records**, `check.py` 0 errors, 0 warnings; `coverage.json` version bumped, spans unchanged.
- §4 type table applied. "Reached / arrived / entered / occupied" with no origin or route on the record: 12 `mv` → `pos` (e.g. 5th Guards at Ipoh, Kirby s4950; 8th Brigade at Batu Anam, s5020; Muar River, JM-54 s972). The same verbs on an `mv` that keeps an origin or route: 11 arrival `pos` added beside the `mv` (e.g. 28th Brigade survivors at Tanjong Malim, Kirby s4880). "Was to / were to / was ordered to": 5 `mv`/`pos` → `ord`, plus the missing L of C troops item of Prasad s4816. "Was sent" narrated as done: 1 `pos` → `mv` (45th Bde, Prasad s4579). "Placed under command", also when decided ("would be placed", "was to come under command"), stays `oob`: that is the v0.3 ruling (§5.11).
- Adjudicated errors: gold 407 (Prasad s4754, `oob` par "Klang") → one `ord` hold Klang bridge per assigned unit (4), replacing the addressee-less s4753 `ord`; gold 756 (`ud` restating a unit name) deleted; gold 666 (`dem` captured_intact for "secured") → `pos` of the tank company at the bridge; gold 778 (Kuantan night assault) dated 31 Dec, not 3 Jan; the Key `cmd` → assumed 15 Jan citing s4843–44 ("took over"), plus Paris relieved 14 Jan (s4843).
- `dq` recomputed with the fixed `check.py` (below): 6 gold records changed (4 `ocr` → `ctx` where only "lost" had read as a day; 2 `ctx` → none for "the 15th Gemas").

**Rescored against gold v1.1** (instructions v0.2, 0 leaks; run directories not overwritten, rerun with `python3 extract/score.py <copy> --instructions extract/INSTRUCTIONS_v0.2.md`):

| run | gold v1 P / R | gold v1.1 P / R | R counting other-type finds |
|---|---|---|---|
| haiku-v0.2 (6 slices) | 0.65 / 0.81 | **0.67 / 0.83** (690/1027, 710/860) | 0.90 |
| sonnet-v0.2 (3 slices) | 0.65 / 0.82 | **0.68 / 0.84** (600/886, 609/726) | 0.91 |
| haiku-v0.2-same3 | 0.64 / 0.82 | **0.66 / 0.83** (594/894, 604/726) | 0.91 |

The gain is the type disputes the adjudication tagged `gold_type_arguable`; Sonnet gains a little more because it followed the §4 table more often. The recommendation stands.

**check.py.** Three false positives in the day check (`day_status`), with tests in `extract/test_check.py`:
- a day before a capitalised word was read as a unit number, so "the 15th Gemas" was not a day. A unit number now needs a unit word after it (Division, Brigade, Indian, Punjab, Guards, …; list `UNIT_WORDS`);
- OCR-day tokens must carry the right ordinal suffix for the day ("aist" = 21st, "roth" = 10th), so "lost" ("lo" + "st") is no longer the 10th and "last" not the 12th; "and" ("a" + "nd") is excluded by name;
- "1 5 January" is now the OCR-garbled 15th (`dq` "ocr") and no longer the 5th.
On the round-2 outputs, all 9 `dq` warnings are gone (all were false positives). New warnings are true ones: 6 on JM-54 "27th RENGITTO" date lists where the runs wrote `ctx`, and records the runs had set to `ocr` to satisfy the old checker ("lost", "and").

**Instructions v0.3** (`extract/INSTRUCTIONS_v0.3.md`, v0.2 kept): §5.11 "placed under command" is `oob` (narrated, decided or ordered; never `ord`; a new placement on a later date is a new record); §5.12 one record per fact; §5.13 `by`, `pu`, `to`, `par` name only what the cited sentences name, and no inferred events (no `cmd` for a commander only named); §5.14 lists split one record per item. New worked examples from Kirby s6618–6629 and Prasad s5124–5126, outside every slice; all 54 example records pass `check.py`, and `score.py --instructions extract/INSTRUCTIONS_v0.3.md` excludes 0 gold and 0 predictions. Run brief: `extract/runs/BRIEF_v0.3.md`.

**Full segmentation** (`extract/full/make_seg.sh`, `PLAN.md`): Kirby XI–XII, XIV–XV, XVII, XIX–XX, XXII–XXIV; Prasad VII–XI; Percival Parts II–III; Brooke-Popham sections XI–XII; Wigmore ch. 7–17 without the Pearl Harbor, Hong Kong, Philippines and escape passages; JM-54 pp. 10–123; JM-107 pp. 8–69. **365 chunks, 433k words, 40 batches.** `seg.py` gained only a `--sents` selection option. All 2,019 pilot sentences are identical in the full segmentation (`extract/test_full_seg.py`), so `extract/full/to_slices.py` + `score.py --seg extract/full/seg` scores the full run against the gold without renumbering.
