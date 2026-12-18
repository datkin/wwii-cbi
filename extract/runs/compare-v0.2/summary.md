# Blind adjudication: haiku-v0.2-same3 (A) vs sonnet-v0.2 (B)

Slices kirby1, prasad, jm54_a; gold v1; INSTRUCTIONS_v0.2 rules. Sample seed 42, stratified by type, 40 unmatched predictions per run (all in gold-complete spans, which is all the files contain) and 25 missed gold per run. Items were pooled, shuffled and given new ids; the run mapping was not opened until all 130 labels were written. Per-item labels are in `adjudication.jsonl`. Scripts are in `/tmp/claude-0/s/117239895164/scratchpad/adj/`.

Items shown for judging included the cited text, the record, nearby predictions or gold, and for the missed gold every prediction of the same run sharing a cited sentence. Predictions were also cross-checked against all gold sharing a cited sentence.

## 1. Unmatched predictions (n = 40 per run)

| label | A haiku | B sonnet |
|---|---|---|
| correct_gold_missed | 11 | 17 |
| matcher_fn | 3 | 2 |
| duplicate | 6 | 9 |
| wrong_type | 17 | 8 |
| wrong_other | 1 | 3 |
| out_of_scope | 2 | 1 |
| hallucinated | 0 | 0 |

wrong_type by gold type. A: mv 6, pos 4, x 2, oob 2, loss 1, air 1, cmd 1. B: mv 3, ud 2, x 2, pos 1.

`gold_type_arguable` (secondary tag): the pred type is the one INSTRUCTIONS_v0.2 section 4 prescribes, but gold v1 has the same fact under another type. Examples are "reached/occupied X" coded pos against a gold mv, and "was to move" coded ord against a gold mv. It applies to 9 of A's 17 wrong_type and 5 of B's 8.

Unmatched count and raw P come from score.md: A 322 unmatched, P 0.64 (572/894); B 314 unmatched, P 0.65 (572/886).

## 2. Adjudicated precision

Adjusted P = (572 + unmatched x share) / total predictions in complete spans, where share is the fraction of the sample labelled correct_gold_missed or matcher_fn. The ± is a 95% binomial interval on the share (n = 40), carried through the unmatched count. It is rough, and ignores uncertainty in my judgments.

| | raw P | share correct + matcher_fn | adjudicated P | with gold_type_arguable counted correct |
|---|---|---|---|---|
| A haiku | 0.64 | 14/40 = 0.35 (±0.15) | 0.77 ± 0.05 | 23/40 -> 0.85 |
| B sonnet | 0.65 | 19/40 = 0.475 (±0.15) | 0.81 ± 0.06 | 24/40 -> 0.86 |

The strict A-to-B gap (0.77 vs 0.81) is inside the combined interval (about ±0.08), so it is not significant. Counting the rule-conformant type choices as correct erases the gap.

Matcher false-negative share alone: A 3/40 (7.5%), B 2/40 (5%). Matcher misses seen were act labels differing on the same order (move vs withdraw, hold vs delay), a one-day date difference, and an eng whose gold `def` is empty.

## 3. Hallucination and field errors

- Hallucinated (core fact not in the cited sentences): 0/40 in each run.
- Unsupported field or event on otherwise real facts: A 2 (P030 `by` unit not in the cited sentence; P074 wrong detachment as `pu`). B 3 (P012 and P052 `by` Bennett/Stewart not in the cited sentence; P032 an "assumed command" event for a parenthetical commander).
- Field errors of any kind, as tagged: A 4/40 (10%), B 11/40 (28%).
- Field errors among the 14 (A) and 19 (B) correct or matcher_fn items: A 2 (14%: `by`, `pl`). B 6 (32%: `post`, missing date, `par`, `to` is a unit, `to` is a direction, `rel`).
- The B rate is higher, but n is small. B's extra field errors are mostly `to`/`par`/`by` slots filled with something that is not the right kind of thing.

## 4. Missed gold (n = 25 per run)

| label | A haiku | B sonnet |
|---|---|---|
| genuinely_missed | 11 | 10 |
| found_under_other_type | 11 | 12 |
| matcher_fn | 1 | 2 |
| gold_error | 2 | 1 |

About 40-44% of the missed gold is genuinely missed, so the true recall of both runs is above the reported 0.82. Taking the sample as representative of the 131 misses (±0.2), the share found under another type or matcher_fn is A 12/25, B 14/25. That would put recall near 0.9 for both. 7 of the 23 `found_under_other_type` items (A 4, B 3) carry `gold_type_arguable`. They are gold mv for "arrived/reached" and gold mv for "were to move", where the preds follow the v0.2 table.

## 5. Gold errors found

- G006 (A sample, gold id 407, prasad s4754): `oob` 2/9 Jat `part_of` "Klang". The par is a place and the sentence is an assignment of a task. Both runs have `ord` for it.
- G026 (A, gold 756, jm54 s948): `ud` with `strw` = "2 Infantry Companies". It restates the unit name and is not a strength fact.
- G042 (B, gold 666, jm54 s832): `dem` bridge `eff: captured_intact`. The gold's own note says the bridge condition is not stated.
- Date doubt, G012 (B, gold 778, jm54 s881): gold eng dated 1942-01-03, the annihilation date. The night assault was on the 31st. The pred has 31 Dec and was not matched on the date.
- Date doubt, P036: gold cmd Key dated 14 Jan (s4843, "replaced"). s4844 says he took over on 15 Jan. Both are defensible.
- Type consistency: gold v1 types several "arrived/reached", "had been deployed" and "was to move" facts against the v0.2 table (see `gold_type_arguable`). The section 4 table and the gold disagree on these.
- Gold is lumped in places: `oob` with `u:""` and the list in the note (s4735); list members only in notes (85th AT Regt, FMSVF battery, airfield buildings). Preds that split these (section 2) show as unmatched and are correct.
- G030 and G048 are the same gold record (Japanese at Morib, prasad s4789) drawn from both runs. G011 and G021 are likewise one gold record (Moir's coastal sector, kirby s4990).

## 6. Five examples that separate the runs

1. A over-uses the wrong type for dispositions and civilian casualties (A has 17 wrong_type, B 8). P050 (A): 200 civilian casualties coded `loss`, where they belong in the gold `air` record (`kill`). P058 (A): "command of the forward area passed to Gordon Bennett" as `x`, where gold has `cmd`. P046 (A): "had been deployed" coded `ord` where gold has `pos`.
2. B recovers list items that gold lacks. P043, P045 and P031 (all B): a troop of 215 AT Bty at Rasa, the 15th Bde in Selangor and the FMSVF battery at Malacca, each a single item of a disposition list. The gold has only some items of those lists. B has 17 correct_gold_missed against A's 11.
3. B fills slots with the wrong kind of thing. P029 (B): `to` is the 155th Field Regiment, a unit, not a place. P012 (B): `by` Bennett, who is not in the cited sentence. P032 (B): "assumed" command, for a parenthetical "(Brigadier Selby)". A's slips are fewer and smaller (P030 `by`, P060 `pl`).
4. A attributes to the wrong actor or place. P074 (A): the spearhead at Bantang Berjuntai is credited to the Watanabe Detachment, but s845 says Ichikawa was separated from it. P034 (A): the whole 22nd Bde placed at Jementah, when only its forward troops were there.
5. B splits compound orders into extra items that duplicate the gold item. P033 (B) and P055 (B) take "after delaying ..." and "prepare to fight ..." clauses of a gold ord as separate holds. Duplicates: B 9, A 6. A does it too (P009, P079), so this is a difference of degree.

## 7. Caveats

- n = 40 per run, one judge, no second pass. The intervals above are a lower bound on the uncertainty.
- The two runs share most of the same facts, so their errors are correlated.
- The choice to credit `gold_type_arguable` items as correct or as wrong_type moves each adjudicated P by about 0.08.
