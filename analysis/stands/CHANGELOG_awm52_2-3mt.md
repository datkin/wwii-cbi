# Stands table: changes from the 2/3 Reserve MT Coy war diary (2026-12-19)

This pass applies the proposals in `sources/awm52/2-3ResMTCoy/STANDS_NOTES.md` (AWM52 10/11/3/4, 2/3 Res MT Coy AASC, Jan 1942;
10/11/3/3, Oct-Dec 1941) to `stands.csv` (v0.20). It adds no strength rows, because the company has no id. Most of the diary is about
lifts, so most of it went to `docs/design/logistics-evidence.md` and to rows R-LIFT-1, R-AIR-2, R-BRG-1, R-C2-1 and R-WEAR-1 of
`docs/design/rule-ledger.md`.

**Conventions.**
- Citations are `awm52-2-3mt:pNN` (Jan 1942) and `awm52-2-3mt:dec-pNN` (Oct-Dec 1941), PDF pages, as in the unit README. Every
  citation used in a changed field was also appended to that stand's `sources`.
- **Reliability.** The logs are contemporary: typed daily and initialled. A transport company sees the fighting from behind, so the
  diary was used for times of moves, road and air conditions, not for the course of a fight.
- Times are Malayan local.
- "Add" proposals were appended with "; ". In the table, an appended change shows the old text truncated with "(kept)" and the new
  text as "+ ...". The one rewrite (S26 `alt_ja`, rows 1-2) is shown in full.
- **Times and outcomes.** No `start`, `end`, `duration_h` or `outcome` changed, and no coding was replaced.
- **Diary against JACAR.** One conflict: the Bakri tank attack, 04:00 18 Jan in the diary against J's night 19/20 Jan, entered in S26
  `alt_ja` (see Options). `start` kept.
- **Unit ids.** No id was added to `def_units` (C_BRITBN was proposed for S16; see section 3). `units/units.csv` was not edited.
- **Format.**
  - `stands.csv` is ASCII, written with the csv module (QUOTE_MINIMAL, `\n` line ends).
  - A cell-by-cell comparison with the v0.19 copy showed that only the 11 intended cells changed: 10 pure appends and the S26
    `alt_ja` rewrite.

**Options chosen.**
- **S26 `alt_ja` consolidated.** The cell held two separate clauses on the Australian evidence for the tank attack (2/29 with 2/4 A-Tk,
  v0.3; 2/19, v0.5). They were folded into one clause that lists the four diaries (2/29, 2/4 A-Tk, 2/19, 2/3 Res MT) with their times
  and tank counts and says once that the J date is very probably an error. No citation or fact was dropped; the clause on the road
  blocks behind 2/29 and the J-vs-Kirby clauses before it are unchanged.
- **S05: `notes`, not `air`.** The bombing at the Ledge was at 13:00 8 Dec, two days before the stand (10-12 Dec), so `air` stays empty
  and the incident is in `notes` with the lift and the cliff accident of 11 Dec.
- **S16 for the Klang-Batu road lift**, not S17: it is the withdrawal of the force from the Klang position, 2 h after the stand's end.
- **22 Jan Yong Peng - Sedenak lift.** Kept out of S26/S27: it is after both stands; recorded in the logistics file with the ~500-man
  ceiling as a check on Bakri survivors.
- **Logistics file.** Merged with existing bullets where they cover the same move: 27 Bde Gp 20/21 Jan (2/30 lift times), Westforce
  30/31 Jan (8 Bde embussing and debussing confusion), and the 2/29 Tengah lift 8-9 Feb, where the HQ AASC diary's 'loaded on to ship
  for transfer to Java' by 5 Feb is now stated as a disagreement.

**Totals.**
- 12 field changes in 5 existing stands (S05, S14, S16, S17, S26); 5 of them are `sources` additions, 2 the S26 `alt_ja` rewrite.
- No new stand. No time, duration or outcome changed. No field went from empty to filled, so `analyse.py` prints the same output.
- No strength rows.
- Rule ledger: evidence and a proposed parameter added to R-LIFT-1 and R-AIR-2 (both hypothesis); evidence only to R-BRG-1, R-C2-1
  and R-WEAR-1.
- Logistics file: 8 new bullets (Lift 4, Distances 1, Losses 2, Demolitions 1); 3 existing bullets extended.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S26 | alt_ja | tank attack: 2/29 diary 06:45-07:15 18 Jan, 8 tanks, no tank attack recorded 19/20 Jan (awm52-2-29:p111): with the 2/4 A-Tk diary (07:45 18 Jan, awm52:4/4/4/12@p.24) two Australian unit diaries support Kirby's 18 Jan, J date very probably an error | tank attack: four Australian unit diaries put it on the morning of 18 Jan, against J's night 19/20 Jan, so the J date is very probably an error: 2/29 diary 06:45-07:15 18 Jan, 8 tanks, no tank attack recorded 19/20 Jan (awm52-2-29:p111); 2/4 A-Tk diary 07:45 18 Jan, 9 tanks (awm52:4/4/4/12@p.24); 2/19 diary: at 45 Bde's 09:45 briefing on 18 Jan the column was told of tanks '9 of which were destroyed by the 2/29 Bn the previous day' ('previous day' a day out, the briefing being before 10:00 on the 18th; awm52-2-19:p36), C.2118 '9 previously destroyed by 2/29 Bn' (awm52-2-19:p21), and no tank at Bakri on 19 or 20 Jan in the 2/19 C.2118 or App B; 2/3 Res MT diary (contemporary daily log): 'A Japanese Tank attack close by D Sec harbour [82 MS]. 9 of these tanks were destroyed', 04:00 18 Jan (awm52-2-3mt:p8; a transport harbour's time, the least exact of the four); three diaries give 9 tanks, 2/29 gives 8 | awm52-2-29:p111;awm52:4/4/4/12@p.24;awm52-2-19:p36;awm52-2-19:p21;awm52-2-3mt:p8 | consolidate the 18 Jan tank-attack evidence into one clause and add the 2/3 Res MT diary as the fourth Australian diary; start not changed |
| 2 | S26 | alt_ja | ; tank attack: 2/19 diary: at 45 Bde's 09:45 briefing on 18 Jan the column was told of tanks '9 of which were destroyed by the 2/29 Bn the previous day' (awm52-2-19:p36; 'previous day' is a day out, the briefing being before 10:00 on the 18th); C.2118 '9 previously destroyed by 2/29 Bn' (awm52-2-19:p21); no tank at Bakri on 19 or 20 Jan in the 2/19 C.2118 or App B: a third Australian unit diary against J's night 19/20 Jan; its 9 agrees with 2/4 A-Tk, not with 2/29's 8 |  |  | 2/19 clause folded into the consolidated clause above (no evidence dropped) |
| 3 | S26 | notes | Senshi Sosho: Kokushi unit broke off after hard fighting at … (kept) | + 2/3 Res MT Coy diary (contemporary daily log): D Sec lifted 2/29 Bn ('2/19' in the diary, in error) from 6 mi N of Segamat to Bakri (99[?] MS) at 09:30 17 Jan, harbouring at 82 MS (awm52-2-3mt:p8): consistent with 2/29's perimeter at the 101 mile peg by 18:00 17 Jan | awm52-2-3mt:p8 | time of the troop lift into the stand |
| 4 | S05 | notes | Moorhead estimated 3 J battalions (kirby1:3336). lat/lon not… (kept) | + 2/3 Res MT Coy diary (contemporary daily log): D Sec carried 5/14 Punjab Butterworth-Kroh 7 Dec and into Thailand via Betong 8 Dec, and was bombed and machine-gunned at the Ledge 13:00 8 Dec while turning vehicles at the precipice, no casualties (before this stand; air left empty); A Sec 15 vehicles carried ammunition and stores to 3/16 Punjab 10 Dec; 1 lorry went over a cliff at the 52 km peg 11 Dec in road congestion with no traffic control (awm52-2-3mt:dec-p130-131): the Patani road was a one-lorry-wide defile behind Krohcol | awm52-2-3mt:dec-p130-131 | lift and road capacity behind Krohcol; bears on R-LIFT-1 |
| 5 | S14 | notes | Spearhead: 1 tank coy + 1 bn 42 Inf in MT + engineers (kirby… (kept) | + 2/3 Res MT Coy diary: 7 Jan C Sec carried the remnants of 11 Div from the Tanjong Malim railway crossing to Rasa and B Sec lifted 12 Bde; A Sec 20 vehicles moved 3/16 Punjab Rawang-Tanjong Malim (awm52-2-3mt:p4): the troops who got out were lifted back by Corps transport the same day | awm52-2-3mt:p4 | bears on cut_off_men and R-CUT-1; no change to cut_off_men |
| 6 | S17 | notes | Thinly sourced in Kirby; Prasad/Wigmore detail not read. Can… (kept) | + 2/3 Res MT Coy diary: 10 Jan, RASC 11 Div ordered B Sec to Sungei Buloh to meet 15 Bde at 19:00; it was the wrong Sungei Buloh and in enemy hands, and the order was corrected (awm52-2-3mt:p5): agrees with the J night pursuit S of Serendah 20:00-23:00 10 Jan (jacar:C14110584600@1382-1392) for the timing of the cut | awm52-2-3mt:p5 | time the area was lost; staff friction on lifts (R-C2-1) |
| 7 | S16 | notes | II/4 Gds landed near Port Swettenham afternoon 10 Jan to cut… (kept) | + 2/3 Res MT Coy diary: 03:00 11 Jan B Sec embussed a British battalion (the combined British Bn) on the Klang-Batu road; a mine laid between the main convoy and the rear guard destroyed 1 lorry and 1 carrier (4 British ORs killed, 7 wounded, 2 drivers wounded); debussed 09:00; the convoy cleared Batu cross-roads/KL 5 h after the covering force had retired (awm52-2-3mt:p5-6): the withdrawal from this stand ran late by road; C_BRITBN not added to def_units (the diary shows the lift, not the battalion holding at Klang) | awm52-2-3mt:p5-6 | rear-guard lift late (R-CUT-1); C_BRITBN proposal not applied |
| 8 | S26 | sources | kirby1:5267-5284;kirby1:5322-5347;prasad:5092;wig12:168;jawi… (kept) | + awm52-2-3mt:p8 |  | diary citations |
| 9 | S05 | sources | kirby1:3322-3342;kirby1:3347;wig08:357;prasad:3198;perc:1394 (kept) | + awm52-2-3mt:dec-p130-131 |  | diary citations |
| 10 | S14 | sources | kirby1:4835-4881;wig10:599-621;jacar:C14110759300@0881-0882;… (kept) | + awm52-2-3mt:p4 |  | diary citations |
| 11 | S17 | sources | kirby1:4990-4994;kirby1:5005;prasad:4639;jacar:C14110584600@… (kept) | + awm52-2-3mt:p5 |  | diary citations |
| 12 | S16 | sources | kirby1:4995-5004 (kept) | + awm52-2-3mt:p5-6 |  | diary citations |

## 2. `units/strength_manual.csv`

No rows were added. The proposed rows (396 ORs posted and 471 war establishment, 4 Oct 1941; awm52-2-3mt:dec-p10) need
`C_2_3RESMT`, which is not in `units/units.csv`. `strength_timeline.csv` was not rebuilt.

## 3. Proposals not applied or applied differently

| stand | proposal | what was done |
|---|---|---|
| S05 | `air`: D Sec bombed at the Ledge 13:00 8 Dec | Put in `notes`, not `air`: two days before the stand (see Options). |
| S05 | 5/14 Punjab lift, A Sec ammunition 10 Dec, lorry over a cliff 11 Dec | Applied to `notes`. |
| S14 | 7 Jan lifts of 11 Div remnants, 12 Bde, 3/16 Punjab | Applied to `notes`; `cut_off_men` not changed. |
| S17 | wrong Sungei Buloh 10 Jan | Applied to `notes`. |
| S16 | British Bn lift and mine 11 Jan | Applied to `notes`. |
| S16 | add C_BRITBN to `def_units` | Not applied: the diary shows the battalion being lifted on the Klang-Batu road at 03:00 11 Jan, after the stand's end (01:00), not holding at Klang. |
| S26 | `alt_ja`: 2/3 Res MT 04:00 18 Jan, 9 tanks | Applied, consolidated with the 2/29, 2/4 A-Tk and 2/19 clauses (see Options); `start` kept. |
| S26 | 2/29 lifted to Bakri 09:30 17 Jan | Applied to `notes`. |
| S26 | 22 Jan Yong Peng - Sedenak lift (17 vehicles) | Not applied to a stand (after S26 and S27); logistics file. |
| Seremban 12 Jan | premature demolition (no stand) | Logistics file (Demolitions) and R-BRG-1 evidence. No stand: the diary gives no fight. |
| R-LIFT-1 | convoy rates, 851-man lift, night lifts, staff friction, WE and J Independent MT Bn | Evidence and proposed parameter. The J Independent MT Bn (808 men, 216 vehicles) is from the JACAR OOB, not the diary, and was not added. Staff friction also went to R-C2-1. |
| R-AIR-2 | ~10 attacks in 6 weeks, 1 vehicle destroyed | Evidence and proposed parameter. |
| R-BRG-1 | Seremban premature; J bridge repair 29 h and 6 blown bridges (JACAR README) | Seremban applied; the JACAR figures were not, being from another source and already the subject of R-BRG-1's existing evidence. |
| R-WEAR-1 | 82 reinforcements, 5 killed, drivers lent | Applied as evidence; drivers lent to 3/16 Punjab went to the logistics file. |
| outcome questions | none proposed | None. |
| units | missing ids | Not added: **C_2_3RESMT**, **C_47RESMT**, **C_LRESMT**, **C_2_2RESMT**, **C_8DIVAMSP**. |
