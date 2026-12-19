# Stands table: changes from the 8 Div Ammunition Sub Park war diary (2026-12-19)

This pass applies the proposals in `sources/awm52/8DivAmmSubPark/STANDS_NOTES.md` (AWM52 10/32/28/4, Jan-Feb 1942; 10/32/28/3,
Oct-Dec 1941; the main Sub Park in Malaya, filed with C Section's papers) to `stands.csv` (v0.22). It adds no strength rows, because
the unit has no id. Most of the diary is logistic, so most of it went to `docs/design/logistics-evidence.md` and to rows R-LIFT-1,
R-SUP-1, R-AIR-2 and R-WEAR-1 of `docs/design/rule-ledger.md`. This pass also wrote the "Summary for the supply model" at the head of
`logistics-evidence.md` (13 candidate parameters, all hypotheses), which closes the four logistics passes (v0.19-v0.22).

**Conventions.**
- Citations are `awm52-asp:pNN` (10/32/28/4) and `awm52-asp:dec-pNN` (10/32/28/3), PDF pages, as in the unit README. Every citation
  used in a changed field was also appended to that stand's `sources`.
- **Reliability.**
  - The January log was lost and survives as two reconstructions: a C.2118 typescript (p41-47) and App II (p108-110). They differ by
    1-4 days on several moves (awm52-asp:p96). Each clause added to a stand says so or names the source as written at Changi.
  - The February diary is three manuscript pages written at Changi (p263, p70, p72). The App I resume (p98-99) is signed by the OC.
  - The Oct-Dec file is contemporary.
- Times are Malayan local.
- "Add" proposals were appended with "; ". In the table, an appended change shows the old text truncated with "(kept)" and the new
  text as "+ ...". The S37 edits (rows 1-2) insert text inside the existing HQ AASC clause and are shown in full.
- **Times and outcomes.** No `start`, `end`, `duration_h` or `outcome` changed, and no coding was replaced.
- **Diary against JACAR.** No conflict; nothing went to `alt_ja`.
- **Unit ids.** No id was added to `def_units`. `units/units.csv` was not edited.
- **Format.**
  - `stands.csv` is ASCII, written with the csv module (QUOTE_MINIMAL, `\n` line ends).
  - A cell-by-cell comparison with the v0.21 copy showed that only the 4 intended cells changed: 3 pure appends and the S37 `notes`
    insertions.

**Options chosen.**
- **S37: consolidated, not appended.** The HQ AASC pass (v0.19) had put a clause in S37 `notes` on the shelling of the Jurong Rd on 8 Feb
  and the jam of 9 Feb. The Sub Park's shelling of 8 Feb went into that clause, as the instance of 'intensive shelling', and the 10
  vehicles abandoned on 9 Feb at its end, so the cell has one account of the rear of the Jurong Line, not two.
- **S25, not S26, for Kassulke.** The delivery at Muar was on 15 Jan, the first day of S25.
- **R-LOG-1, R-LOG-2, R-LOG-3.** The proposed new rows were merged into the existing hypothesis rows: lift and turnaround and the driver
  limit into R-LIFT-1 (with a proposed parameter), the collapse into R-SUP-1. No new ledger row.
- **R-AIR-1 / R-ARTY-1.** Strafing of convoys went to R-AIR-2 (transport interdiction), not R-AIR-1 (the air-superiority track). The 6 h
  of shelling in a rear harbour went to R-LIFT-1 as vehicle attrition, not R-ARTY-1 (which is about the output of own field artillery).
- **Logistics file.** Merged with existing bullets: the AASC's end (the 2/15 - 2/10 - HQ RAA - HQ AASC bullet), the Bukit Siput
  backload (Westforce forward dumps), the Kluang aerodrome petrol (a day later than the AASC's date), the HQ AASC losses on the island,
  and the air-attack bullet. New: the Sedenak ammunition point (Dumps) and the Sub Park's lift and driver limit (Lift).
- **Summary for the supply model.** 13 bullets after the file's conventions, each a candidate parameter with a range and citations,
  each marked hypothesis; they repeat the proposed parameters now in R-SUP-1, R-LIFT-1 and R-AIR-2.

**Totals.**
- 5 field changes in 2 existing stands (S25, S37); 2 of them are `sources` additions.
- No new stand. No time, duration or outcome changed. No field went from empty to filled, so `analyse.py` prints the same output.
- No strength rows.
- Rule ledger: evidence added to R-LIFT-1 (with the driver-limit parameter), R-SUP-1, R-AIR-2 and R-WEAR-1.
- Logistics file: the new summary section (13 bullets); 2 new bullets; 5 existing bullets extended.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S37 | notes | 'intensive shelling along both Jurong and Choa Chu Kang Roads' reported by all AASC units 8 Feb; | 'intensive shelling along both Jurong and Choa Chu Kang Roads' reported by all AASC units 8 Feb (8 Div Amm Sub Park, Feb pages written at Changi and App I resume: its A Sec, with No.3 Coy AASC 'located with 44th Indian Bde' on the Jurong Rd from 7 Feb, was shelled for 6 h on 8 Feb, losing 3 lorries and 1 van, 2 men wounded, an officer hit and an attached Indian killed; awm52-asp:p263; awm52-asp:p99; awm52-asp:p90); | awm52-asp:p263;awm52-asp:p99;awm52-asp:p90 | consolidate the Amm Sub Park's 8 Feb shelling into the existing AASC clause on the Jurong Rd |
| 2 | S37 | notes | the road behind this line was jammed with rear echelons the evening before it was occupied | the road behind this line was jammed with rear echelons the evening before it was occupied; the Amm Sub Park moved off the Jurong Rd at 19:00 9 Feb and left 10 vehicles there, 'sabotaged by Engineers' (awm52-asp:p70; awm52-asp:p99): the 44 Ind Bde rear area was under observed shellfire two days before this stand | awm52-asp:p70;awm52-asp:p99 | vehicles abandoned in the 9 Feb evacuation, same clause |
| 3 | S25 | notes | III/5 Gds Bn led the crossing; no separate unit id.; 2/15 Fd… (kept) | + 8 Div Amm Sub Park (Jan log, two reconstructions written after the original was lost, differing by 1-4 days; awm52-asp:p96): A Sec at Yong Peng delivered 1st- and 2nd-line ammunition to 45 Ind Bde; on 15 Jan a sub-section under Sgt Kassulke delivered ammunition at Muar and salvaged aircraft petrol under rifle and MG fire, and B Sec lost a 3-ton lorry near Ayer Hitam (awm52-asp:p43; awm52-asp:p109; awm52-asp:p98): ammunition reached the Muar front by Corps transport on the first day of this stand | awm52-asp:p96;awm52-asp:p43;awm52-asp:p109;awm52-asp:p98 | ammunition supply to the stand; reconstructed diary |
| 4 | S37 | sources | kirby1:6563-6607;kirby1:6944-6949;jacar:C14110761400@0960;aw… (kept) | + awm52-asp:p263;awm52-asp:p99;awm52-asp:p90;awm52-asp:p70 |  | diary citations |
| 5 | S25 | sources | kirby1:5215-5240;jawiki:J_IGD@1942-01-17;jacar:C14110760100@… (kept) | + awm52-asp:p96;awm52-asp:p43;awm52-asp:p109;awm52-asp:p98 |  | diary citations |

## 2. `units/strength_manual.csv`

No rows were added. The proposed rows (189 on 29 Nov 1941, awm52-asp:dec-p76; 201 on 31 Jan 1942, awm52-asp:dec-p188-245) need an id
for the Sub Park (`C_8DIVAMSP` in the other notes, `C_8DIV_AMNSUBPARK` in this one), which is not in `units/units.csv`.
`strength_timeline.csv` was not rebuilt.

## 3. Proposals not applied or applied differently

| item | proposal | what was done |
|---|---|---|
| S37 | A Sec shelled 6 h with 44 Ind Bde 8 Feb; 10 vehicles sabotaged 9 Feb | Applied to `notes`, consolidated with the HQ AASC clause (see Options). |
| S25/S26 | A Sec 1st- and 2nd-line ammunition to 45 Ind Bde; Kassulke at Muar 15 Jan | Applied to S25 `notes` only. |
| R-LOG-1 | 3rd-line lift and turnaround (section sizes, battalion lifts, ~12.5 h night move, Bukit Siput backload, AP 22-24 mi forward) | Merged into R-LIFT-1 and R-SUP-1 evidence; no new row. The "~45 mi" of the proposal's night move is not in the diary (Segamat - Kluang is ~45 mi by road, editorial); the logistics file gives the times only. |
| R-LOG-2 | driver and fatigue limit | Merged into R-LIFT-1 with a proposed parameter; fatigue also to R-WEAR-1. |
| R-LOG-3 | AASC collapse | Merged into R-SUP-1 evidence and the logistics bullet on the AASC's end. |
| R-AIR-1 | convoys strafed, lightly damaged | Applied to R-AIR-2 instead (see Options). |
| R-WEAR-1 | blackout driving, rest at Kahang | Applied. |
| R-ARTY-1 | 6 h shelling cost 4 vehicles | Applied to R-LIFT-1 instead (see Options). |
| outcome questions | none proposed | None. |
| units | missing ids | Not added: **C_8DIVAMSP** (8 Div Amm Sub Park / 1 Aust Corps Amn Park), **C_8DIVAASC**, **C_1AASC**, **C_2AASC**, **C_3AASC**, **C_2_2RESMT**, **C_2_3RESMT**. |
