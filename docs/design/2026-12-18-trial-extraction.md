# Trial extraction: 7–14 January 1942 (Slim River → Kuala Lumpur → Gemas)

Status: **phase 0/1 pilot.**
- The gold set was written by hand. It has 468 records, and all of them pass `extract/check.py` with no errors and no warnings.
- Every figure below is either counted from the gold set or cited to a source location.
- Nothing has been resolved across sources yet. Name, unit and place resolution is a later step that will run in code.

Files:
- `extract/seg.py`: segmenter. It turns OCR text or PDFs into globally numbered sentences and chunks.
- `extract/check.py`: validator. It checks closed lists, required keys and cited sentences, and finds names in the cited text.
- `extract/INSTRUCTIONS_v0.md`: prompt for a cheap-model extractor.
- `extract/pilot/gold_{kirby,prasad,percival,wigmore}.jsonl`: the gold set.
- `extract/pilot/seg/*`: the numbered sentences and chunks that the gold set cites. This is derived text from `cache/`.

## 1. Where the passages are

| Source | File | Location | Sentences (seg-v0) | Words |
|---|---|---|---|---|
| Kirby, *War Against Japan* I | `cache/kirby/kirby_vol1_djvu.txt` | lines 16950–18030 = pp. 272–289 (Ch. XVII: Slim River to the loss of KL; 8 Jan strength footnote at lines 17553–17566) | 4715–5021 | 8,148 |
| | | lines 18540–18660 = pp. 301–303 (Ch. XIX: Gemas ambush, Mukaide Detachment) | 5171–5203 | 914 |
| Prasad, *Campaigns in South-East Asia* | `cache/prasad/prasad_sea_1941-42_djvu.txt` | lines 14290–15000 = pp. 214–222 ("The Rout at Trolak and Slim River") | 4207–4347 | 3,263 |
| | | lines 15598–16560 = pp. 233–250 (LoC breakdown → 14/15 Jan dispositions). Pp. 221–232 are about Kuantan. | 4554–4847 | 7,116 |
| Percival, Despatch, *LG* 38215 | `cache/gazette/38215.pdf` | paras 293–316 = pp. 1292–1294 | 2099–2239 | 2,797 |
| Wigmore, *Japanese Thrust*, ch. 11 | `cache/wigmore/ch11.pdf` | Westforce deployment s303–357 (pp. 15–16); ambush s370–455 (pp. 17–20); losses s643 and Mukaide s649–651 (p. 25) | 1–684 (whole chapter) | 13.1k |

Sentence numbers are **global per source file**. `seg.py` always segments the whole file and then selects the slice, so a citation stays valid however the file is later chunked. `SEG_VERSION = "seg-v0"`. If the segmenter changes, the gold set has to be re-pinned.

Known segmentation flaws:
- Chapter-opening pages have no running head.
- Kirby p. 284 is labelled 283.
- Prasad pp. 240–247 are inferred and marked `~`, because the OCR read 2xx as 9xx.
- The strength-table footnotes in Kirby and Prasad come out as a single long "sentence".
- In Wigmore, biography footnotes and map labels split sentences apart.

None of these flaws moves a sentence number.

## 2. The v0 schema

The authoritative definition is in `check.py`, and `INSTRUCTIONS_v0.md` describes it in prose. In brief:

- Each record is one stated fact: `{r, src, s:[sentence nos], d, dq, t, b, c, …}`.
- Twelve record types:
  - `ud`: unit state or strength
  - `pos`: position
  - `eng`: engagement
  - `loss`: casualties
  - `eq`: equipment
  - `mv`: movement
  - `dem`: demolition
  - `air`: air attack
  - `ord`: order
  - `oob`: organisation
  - `cmd`: commander change
  - `x`: other
- Coded fields use closed lists: posture, spatial relation, OOB relation, outcome, tactic, casualty category, number qualifier, equipment item, mode, movement kind, demolition effect, air effect, order action.
- Names and places are copied **exactly as printed**, OCR errors included, and the record is then flagged with `ocr:1`. A garbled number goes in `raw`.
- Nothing is summed. A split such as officers/ORs is kept as stated.
- A date taken from context gets `dq:"ctx"`. A time is kept as written ("about 3.30 a.m.", "0345 hours").
- `eng` records carry an `id`. Each `loss` or `eq` record points back to its engagement with `e`.

Changes from what the brief assumed:
- `ud` and `pos` are separate types. Strength statements and location statements seldom occur in the same sentence.
- `x` turned out to be necessary for naval, obstacle and supply facts.

## 3. What the gold set contains

| | Prasad | Kirby | Percival | Wigmore (Gemas only) |
|---|---|---|---|---|
| records | 216 | 174 | 54 | 24 |
| records per 1k words of slice | 21 | 19 | 19 | — |
| `eng` | 23 | 17 | 6 | 1 |
| `eng` with any `loss`/`eq` record | 10 | 4 | 1 | 1 |
| `eng` with a **numeric** loss | 3 | 2 | 0 | 1 |
| `ud` with a numeric strength | 4 of 9 | 9 of 20 | 3 of 7 | — |
| eng/mv/dem/pos records with a clock time | 35 of 128 | 23 of 67 | 11 of 21 | — |
| records dated only from context (`dq:ctx`) | 42 | — | — | — |
| records with no date at all | — | 43 | — | — |
| OCR-flagged records | 8 | 21 | 11 | 0 |

Other observations:
- Prasad: 25 `ord`, 59 `pos`, 37 `mv`. By basis: 191 stated, 18 quoted (war diaries), 5 claimed.
- Wigmore has numeric losses for 4 of its 5 loss records.
- About 45 of the 468 records needed an antecedent sentence in `s`, because the actor appears only as a pronoun or as "the battalion".

### Grain
- **Echelon.**
  - The battalion is the usual unit. In Prasad, battalions are 74 of 165 named actors, against 30 company or battery actors and 24 brigade actors.
  - Companies appear only in Slim River and at Gemas.
  - Japanese units are almost never named below "the enemy" or "a column of tanks". Kirby has 23 Japanese-side records, and most of them are anonymous.
- **Time.**
  - Every record can be placed on a day: it is either stated, or recoverable from context in about 20% of cases.
  - A clock time is given for roughly 25–35% of engagements, moves and demolitions. Prasad, which follows the war diaries, gives the most times.
  - Slim River (7 Jan) can be timed to the hour: 0300/0330/0345 start, the Trolak bridge, about 0900 at the Slim River bridge, and the 155 Fd Regt engagement. Most other days resolve only to the day or the night.
- **Space.**
  - Positions are given by village, bridge, river or milestone ("Milestone 20", "3 miles west of …").
  - There are no map references. A milestone gazetteer of the trunk road will resolve most of them.

### How often strengths and losses are stated
- **Commonwealth strengths** appear in bursts, after disasters. The 8 January footnote (Kirby) and the 12 Bde/28 Bde remnants (Prasad, Percival) are examples. They are not given day by day.
- **Losses per engagement** are rare. Only 6 of 47 engagements across the three main sources have any numeric loss figure.
- Loss is usually expressed through outcome words instead: "overrun", "decimated", "only a few got back".
- **Japanese losses** are nearly always estimates or claims.
- **Implication for calibration:** combat-result tables must be fitted mainly to *outcomes* and *rates of advance*, not to casualty ratios. Casualty data will come from a few anchored actions (Slim River, Gemas, Kampar) and from unit strengths observed before and after a battle.

## 4. Reconciliations

Each reconciliation below compares the sources as stated. None of them has been resolved in data yet.

1. **Start of the Slim River attack (7 Jan).**
   - Prasad (4/19 Hyderabad war diary): 0300.
   - Kirby: "about 3.30 a.m.".
   - Percival: 0345.
   - Model: an attack window of 0300–0345, starting with the outpost contact.
2. **Japanese tanks at Slim River.**
   - *Numbers:*
     - Prasad (Hyderabads): 30.
     - Percival: 15 at first, then "some 30" piled up.
     - Kirby: a column of more than 30, with the spearhead being one tank company.
   - *Losses:*
     - Kirby: 3 destroyed, 1 with a smashed track, 1 wrecked on mines, 1 stopped by a 155 Fd Regt howitzer.
     - Percival: 7 destroyed.
     - Prasad: "only four blown up or disabled", plus 1 burnt and 1 damaged by the 155.
   - The order of battle should use about one tank company, roughly 15–20 tanks, reinforced. The tank strength needs JM-54 or the Shimada accounts.
   - The loss figures can be bracketed at 4–7.
3. **11th Division strengths after Slim River (8 Jan).**
   - Kirby's footnote:
     - 4/19 Hyd: 3 officers + 110.
     - 5/2 Punjab: 1 + 80.
     - Argylls: "go" (90?) men.
     - 5/14 Punjab: "é officers and 129".
     - 2/1 GR: illegible.
     - 2/2 GR: 400 all ranks.
     - 2/9 GR: 350 all ranks.
   - Prasad:
     - 5/14 Punjab: 135 survivors.
     - 12 Bde: 425 men in reserve.
     - 28 Bde: "strength of only one battalion".
   - Percival:
     - 12 Bde battalions: about a company each.
     - 28 Bde: one battalion obliterated, and the other two together less than one battalion.
     - 12 Bde: 600–700 on 11 Jan.
   - Kirby: 28 Bde reduced to a third.
   - These figures agree to within the OCR damage. **The 2/1 GR figure must come from the PDF scan.**
4. **The Klang and Batu Tiga withdrawal (10/11 Jan).**
   - Kirby: Tester's force disengaged at 4.30 p.m., and about 200 all ranks reached Batu Tiga at 1 a.m.
   - Prasad: Klang cleared at 1830; an ambush at Milestone 20 at about 2000; parties reached Batu Tiga at about 0200; the Klang bridge blown at 1930 by 3 Negri Sembilan.
   - Percival: the bridge was "rather ineffectively blown" at 2030.
   - **Naming:** Kirby's "Jat/Punjab Battalion" is the same unit as Prasad's "2/9 Jat". This is a resolution-table entry.
5. **The reinforcing battalion sent to Segamat (10 Jan).**
   - Prasad: "2 Garhwal attached to Ist Malaya Inf Bde, less one company".
   - Kirby, Percival and Wigmore all say **2nd Loyals**.
   - The OCR was checked and the error is in Prasad's text. Resolution should prefer a majority of independent sources and record the conflict.
6. **Gemas ambush geometry and losses (14 Jan).**
   - *Distances:*
     - Kirby: the bridge was 3 miles west of the 2/30th position, with the forward troops 7 miles west of Gemas.
     - Wigmore: the same, 7 miles west of Gemas and 3 miles ahead.
     - Prasad: "some four miles ahead at the Gemencheh river".
     - Kirby, 15 Jan: the battalion 4 miles west.
   - *2/30th losses:*
     - Kirby: about 80 casualties.
     - Wigmore: 17 killed, 9 missing and 55 wounded (81).
   - These are consistent. Wigmore's figures should be the anchor.
7. **Serendah (10 Jan): the sources differ in emphasis.**
   - Kirby's text says the break-through attempts were frustrated and the brigades withdrew as planned. Kirby's own footnote, however, records the loss of 3/17 Dogra HQ with 2 companies, and of all of 1/14 Punjab.
   - Percival: "severe losses".
   - Prasad: 3/17 Dogra D Coy decimated and B Coy gone.
   - Extraction must keep footnotes, because main text alone understates the losses.

Smaller points:
- The Hyderabad contact on 5 Jan: Kirby says about 60 Japanese dead; Prasad gives an estimated 150 casualties.
- Prasad puts 3/17 Dogra in 28 Bde, while Wigmore has 3/17 Dogras at Segamat on 14 Jan. This needs dated OOB resolution.
- Prasad's "38 Field Regiment … Tampia" is OCR for 88 Fd Regt at Tampin.

## 5. Japanese facts we cannot get without JM-54

The Commonwealth sources give the following only in outline or not at all:
- **Which Japanese units fought each action, and their strengths.**
  - Slim River is "a column of tanks with infantry in lorries". Kirby alone gives the 5th Division's plan for the pursuit (s4728): the 42nd Infantry Regiment with "the tank battalion", the 11th Regiment to follow, and the 41st in reserve. The OCR prints these as "gend", "11th" and "gist".
  - The Shimada tank company/battalion is not named in these slices.
- **Japanese losses.** There are only estimates, plus one Japanese claim quoted by Kirby ("Enemy Publication No. 278": 1,500 PoW, 50 armoured cars, 500 vehicles).
- **Japanese timings and routes** of regiments between contacts, the pace of the pursuit, and when units were relieved.
- **The Mukaide Detachment's composition.** Kirby has a bicycle battalion plus a tank regiment. Wigmore has the 1st Tank Regiment plus a battalion.
- **The seaborne battalion (III/4th Guards) moving down the coast**: its timing and its lift.
- **Engineers.** There is one datum on bridge repair: Wigmore says the Gemencheh bridge was ready for traffic within 6 hours. We have nothing on repair rates generally, and engineering is key to modelling the Commonwealth demolition-for-time trade.
- **Supply.** We have nothing on Japanese ammunition, fuel or captured-stocks ("Churchill supplies") use in this phase.
- **Air.** The sources give only Commonwealth-side impressions ("small formations, 3 or 4 aircraft; considerable demoralising effect"). There are no sortie counts.

JM-54 (and the 5th Division and Guards histories, if they can be obtained) are therefore **required** for a Japanese OOB, Japanese movement rates, and loss calibration. This is not optional.

## 6. Recommendation: unit of observation and schema

1. **Keep records at the level of the stated fact.** Do not extract a pre-aggregated "battle". The `eng` + `loss`/`eq` + `e` link is enough, and multi-source battles get assembled in code.
2. **Analyse at the battalion-day on a named road or rail axis.** This is the finest level that every source supports. Use the brigade-day where battalions are not named. Hourly resolution should be kept where it is stated, but only Slim River-type set pieces need it.
3. **Treat positions (`pos`/`ud`) and events (`eng`/`mv`/`dem`) as separate streams.** The game state is a dated position track per unit, rebuilt from `pos`+`mv`. Engagements are observations against that track.
4. **Resolution after extraction (`resolve.py`).** It needs:
   - a unit alias table (Jat/Punjab = 2/9 Jat; "the Highlanders" = 2 A&SH; OCR forms);
   - a gazetteer keyed to milestones and the period 1:63,360 / 1:253,440 sheets;
   - date resolution for `dq:ctx` records;
   - cross-source clustering of `eng` records by place, day and units.
5. **Schema v1 changes to consider:**
   - an `eng.side_init` (who started the fight);
   - a `ud.of` attribute for "fighting strength" vs "ration strength";
   - an explicit footnote flag on records (seg already records `fn`).

## 7. Corpus size and the cost of the cheap-model pass

Word counts of the Malaya operational text, from the segmenter and from earlier counts:

| Source | Words |
|---|---|
| Kirby I, Malaya chapters | ≈ 88k |
| Prasad, Malaya chapters V–XI | ≈ 120k |
| Wigmore, 11 chapters | ≈ 157k |
| Percival despatch | ≈ 101k |
| Maltby despatch (air) | ≈ 66k |
| **Total** | **≈ 530k** |

At 1.2k words per chunk this is about **450 chunks**.

Token estimate per chunk:
- Text, with sentence markers, is about 1.8k tokens.
- Instructions are about 2.3k tokens and should be cached.
- That gives about **1.9M input tokens** in total.

Output estimate:
- The gold density is about 20 records per 1k words, at about 55 tokens per record.
- That gives about 10k records ≈ **0.6M output tokens**, plus any thinking.

Cost at Anthropic first-party list prices (skill cache dated 2026-11-03; re-check before running):

| Model | $/M in | $/M out | Estimate |
|---|---|---|---|
| Claude Haiku 5.5 | 0.10 | 0.50 | ≈ $0.50 |
| Claude Sonnet 5.5 | 2 | 10 | ≈ $8–10 (cached instructions ≈ –$2; Batch API halves it) |
| Claude Opus 5.5 | 4 | 20 | ≈ $20 |

Cost is not the constraint. **Accuracy against the gold set is.** The proposal:
- Run all three models on the 468-record gold slice and score recall and precision per record type with a matcher keyed on `(r, s ∩, u/pl fuzzy, numbers)`.
- Then choose a model.
- Running two models and adjudicating their disagreements is affordable even with Sonnet.

## 8. Next steps

1. Write `extract/score.py`, which matches extractor output against the gold set. Then run the extractor on the gold slice.
2. Write `resolve.py`, with the alias table and a milestone gazetteer.
3. Obtain JM-54, and the user's PDFs to check the OCR-damaged strength footnote (Kirby p. 281).
4. Extend the gold set to one Japanese-source chunk once JM-54 is in hand.
