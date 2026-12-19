# Stands table: changes from the HQ 8 Div AASC war diary (2026-12-19)

This pass applies the proposals in `sources/awm52/HQ8DivAASC/STANDS_NOTES.md` (AWM52 10/2/23/6, HQ AASC AIF Malaya, 1 Jan - 18 Feb
1942; 10/2/23/7, AASC 8 Aust Div as POW; 10/2/23/5, Oct-Dec 1941) to `stands.csv` (v0.19). It adds no strength rows, because no AASC
unit has an id. Most of the diary is logistic, so most of it went to `docs/design/logistics-evidence.md` (a new section, Dumps,
echelons and reserves) and to three new hypothesis rows in `docs/design/rule-ledger.md` (R-SUP-1, R-LIFT-1, R-AIR-2).

**Conventions.**
- Citations are `awm52-aasc:pNN` (Jan-Feb), `awm52-aasc:pow-pNN` (POW history) and `awm52-aasc:dec-pNN` (Oct-Dec), as in the unit
  README. Every citation used in a changed field was also appended to that stand's `sources`.
- **Reliability.**
  - The Jan-Feb log is a fair copy compiled at Changi about April 1942 (its Appendage B is dated 4 Apr 42; it says 'Details of
    Establishment not now available'; awm52-aasc:p13). Dates are good to a day; times are few and reconstructed.
  - The Oct-Dec file (supply circulars, the supply and petrol diagrams, the Dec log) is contemporary.
  - Each clause added to a stand names the Jan-Feb log as a fair copy and cites p.13 for it.
- Times are Malayan local.
- "Add" proposals were appended with "; ". In the table, an appended change shows the old text truncated with "(kept)" and the new
  text as "+ ...". Nothing was removed or rewritten in place.
- **Times and outcomes.** No `start`, `end`, `duration_h` or `outcome` changed, and no coding was replaced.
- **Diary against JACAR.** No conflict was entered and nothing went to `alt_ja`.
- **Unit ids.** No id was added to `def_units`. The AASC ids are missing from `units/units.csv` (section 3), which was not edited.
- **Format.**
  - `stands.csv` is ASCII, written with the csv module (QUOTE_MINIMAL, `\n` line ends).
  - A cell-by-cell comparison with the v0.18 copy showed that only the 6 intended cells changed, all pure appends.

**Options chosen.**
- **S26, not S25, for the 45 Bde supply note.** The cut was reported on 16 Jan, inside S25, but what the CAASC found on 17 Jan (units
  well supplied, the road open to single vehicles) is the state at the start of S26 (19:00 17 Jan), which is how the proposal put it.
- **S37 for the Jurong Rd jam.** The ditched lorries were lost in the evacuation of the evening of 9 Feb, before the line was
  occupied at 06:00 10 Feb. S37 is the stand on that road; the clause says the jam came the evening before.
- **Logistics file.** The proposal's rule-ledger items were put as facts in `logistics-evidence.md`, merged with the bullets already
  there: the island ration bullets (22 Bde, Div HQ) became one bullet with the AASC's 28-day/7-day policy; the AASC's account of 11-14
  Feb was added to the 2/15 - 2/10 - HQ RAA bullet on the AASC ceasing to deliver; the Bukit Siput checks to the HQ RAA Westforce
  ammunition bullet; the 7,000 rds near the Causeway to the 2/10 bridgehead bullet.

**Totals.**
- 6 field changes in 3 existing stands (S23, S26, S37); 3 of them are `sources` additions.
- No new stand. No time, duration or outcome changed. No field went from empty to filled, so `analyse.py` prints the same output.
- No strength rows.
- Rule ledger: new rows R-SUP-1, R-LIFT-1 and R-AIR-2 (all hypothesis), with a proposed parameter for R-SUP-1 and R-LIFT-1; evidence
  added to R-CUT-1 and R-ARTY-1, no parameter changed there.
- Logistics file: a new section (Dumps, echelons and reserves, 6 bullets); 9 new bullets in other sections; 3 existing bullets
  extended and 2 merged into 1.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S26 | notes | Senshi Sosho: Kokushi unit broke off after hard fighting at … (kept) | + HQ AASC diary (Jan-Feb a fair copy compiled at Changi ~Apr 42, dates good to a day, times sparse; awm52-aasc:p13): 45 Bde reported cut off for supply 16 Jan; supplies for it that night to await an armoured convoy promised for 22:00 16 Jan, then for 10:00 17 Jan, not come by 10:30; meanwhile a supply vehicle of the Jat Bn had come in unescorted and gone back; the CAASC and OC 45 Bde Tpt Coy then went forward to 45 Bde HQ (and Maj Julius, 65 Bty) and found 'All units were well supplied with food and amm', the convoyed supply and ammunition lorries arriving shortly after; 3rd-line perishables to the Socfin area were up to 18 h late on 16 Jan (awm52-aasc:p4-5): on the eve of this stand the road to Bakri was open to single vehicles | awm52-aasc:p13;awm52-aasc:p4-5 | supply state of 45 Bde at the start of the stand; bears on R-CUT-1 |
| 2 | S23 | notes | Senshi Sosho: dusk attack broke into Gemas 20:30 15 Jan (Tok… (kept) | + HQ AASC diary (fair copy compiled at Changi ~Apr 42, awm52-aasc:p13): 'large quantities of gun amm were used during the fighting at GEMAS and the demands for S.A.A. were particularly light. All demands were met' (awm52-aasc:p5); no figures | awm52-aasc:p13;awm52-aasc:p5 | ammunition demand pattern at Gemas; no figures |
| 3 | S37 | notes | Command/control failure case: the line failed with little pr… (kept) | + HQ AASC diary (fair copy compiled at Changi ~Apr 42, awm52-aasc:p13): 'intensive shelling along both Jurong and Choa Chu Kang Roads' reported by all AASC units 8 Feb; at 16:00 9 Feb the AAQMG ordered the Jurong Rd cleared of all technical units, the AASC moving from dusk at 1/2 h intervals with 'no sites ... chosen' at the destination; two ammunition lorries 'hopelessly ditched' and lost in 'the terrific traffic jam on Jurong Rd', the only ammunition the AASC says it abandoned in the campaign (awm52-aasc:p9; awm52-aasc:p10; awm52-aasc:p11): the road behind this line was jammed with rear echelons the evening before it was occupied | awm52-aasc:p13;awm52-aasc:p9;awm52-aasc:p10;awm52-aasc:p11 | rear-area congestion on the Jurong Rd before the stand |
| 4 | S26 | sources | kirby1:5267-5284;kirby1:5322-5347;prasad:5092;wig12:168;jawi… (kept) | + awm52-aasc:p13;awm52-aasc:p4-5 |  | diary citations |
| 5 | S23 | sources | kirby1:5191-5198;wig11:520-651;jm54:953-954;jawiki:J_5DIV@19… (kept) | + awm52-aasc:p13;awm52-aasc:p5 |  | diary citations |
| 6 | S37 | sources | kirby1:6563-6607;kirby1:6944-6949;jacar:C14110761400@0960;aw… (kept) | + awm52-aasc:p13;awm52-aasc:p9;awm52-aasc:p10;awm52-aasc:p11 |  | diary citations |

## 2. `units/strength_manual.csv`

No rows were added. The proposed rows need `C_8DIVAASC`, which is not in `units/units.csv`: HQ AASC 82 all ranks on 6 Dec 1941
(weekly field return, incl. the Ind Workshop Sec of 1 offr and 40 ORs; awm52-aasc:dec-p96) and the AASC 8 Aust Div at the capitulation,
1,907 (awm52-aasc:pow-p2). `strength_timeline.csv` was not rebuilt.

## 3. Proposals not applied or applied differently

| stand | proposal | what was done |
|---|---|---|
| S26 / S25 | 45 Bde cut off 16 Jan, perishables 18 h late, armoured convoy failed, Jat lorry through unescorted, units well supplied 17 Jan | Applied to S26 `notes` (see Options). |
| S23 | gun ammunition large, SAA light | Applied to `notes`. |
| island (Jurong Rd, 9-10 Feb) | evacuation 16:00 9 Feb, 2 ammunition lorries ditched in the jam | Applied to S37 `notes` (see Options). |
| outcome question | the AASC's claim that no ammunition demand went unmet, against 2/10 and 2/15 for 11-15 Feb | No stand change, as proposed. Recorded in the logistics file and in R-SUP-1: from 11 Feb the AASC delivered to dumps and the regiments fetched; both accounts hold. |
| R-SUP-1 | echelon chain, dump sizes, ramp-up, reserves, ration scale, demand pattern, capitulation holdings | New row with a proposed parameter. The demand pattern went to R-ARTY-1 as evidence. |
| R-LIFT-1 | AASC rifle companies, 44 Bde Tpt Coy without vehicles, 3-ton to 30-cwt, a battalion's lift kept empty, 180,000 gal, 500 tons over the Causeway | New row with a proposed parameter. The 180,000 gal and 500 tons went to the logistics file (Fuel; Dumps), not to the row: they are quantities moved, not a lift rate. |
| R-AIR-2 | HQ bombed 11 Feb; rail N of Kluang useless 13 Jan | New row, no parameter (proposed in the 2/3 Res MT Coy pass). The diary gives no cause for the rail failure; the row says so. |
| R-CUT-1 | 45 Bde perishables, single lorry through | Applied as evidence. |
| R-DISP-1 / R-C2-2 | evacuation 9 Feb with 'no sites chosen' | Not applied to those rows: neither is about rear-area staff work (R-DISP-1 is dispersed men, R-C2-2 a change of commander). The jam went to R-LIFT-1 and S37 `notes`. |
| units | missing ids | Not added (no rows in `units.csv`): **C_8DIVAASC**, **C_1AASC**, **C_2AASC**, **C_3AASC**, **C_8DIVAMSP**, **C_2_2RESMT**, **C_2_3RESMT**, **C_2_4RESMT**, **C_4RESMT**, **C_2_2MAC**, **C_2_3MAC**, **C_8SPS**, **C_9SPS**, **C_45BDETPT**, **C_44BDETPT**, **C_53BDETPT**. |
| strength | C_8DIVAASC 82 (6 Dec 41) and 1,907 (15 Feb 42) | Not added: the id does not exist. |
