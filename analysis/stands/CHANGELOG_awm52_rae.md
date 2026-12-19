# Stands table: changes from the HQ RAE 8 Aust Div (CRE) war diary (2026-12-19)

This pass applies the proposals in `sources/awm52/HQRAE/STANDS_NOTES.md` (AWM52 5/5/12/6, HQ RAE 8 Aust Div, Jan-Feb 1942, and
5/5/12/5, Oct-Dec 1941) to `stands.csv` (v0.18). It adds no strength rows, because HQ RAE has no unit id. Two items went to
`docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md` rather than to a stand: the rly bridge at 768146, overrun
before it was fired, and the explosive supply.

**Conventions.**
- Citations are `awm52-rae:pNN` for the Jan-Feb file and `awm52-rae:dec-pNN` for the Oct-Dec file, as in the unit README. Every
  citation used in a changed field was also appended to that stand's `sources`.
- **Reliability.**
  - The Jan-Feb log was written up in Changi from memory. It is signed 31 Mar 42; the CRE had all papers burnt on 10 Feb
    (awm52-rae:p6; awm52-rae:p7; awm52-rae:p8). It is thin on times.
  - The Dec log (dec-pp85-95) is contemporary.
  - Each clause added from either log says which log it comes from.
- Times are Malayan local.
- "Add" proposals were appended with "; ".
  - One insertion was made inside an existing clause (S36 `demolition`, change 1). The CRE's account of the Kranji dump follows
    the pass-1 (2/12) clause on the same failure, so the field reads as one account. Nothing was removed.
  - In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...".
- **Consolidation.**
  - S36: the HQ RAE times (order 14:00 9 Feb, report ~03:00 10 Feb) are stated as the Div HQ log's, which is already in `notes`.
  - S47: the Dec entries are set against the 2/10 App 4 (primers out 10:00 7 Dec, back 03:00 8 Dec).
  - S48: the note names all three engineer diaries.
- **Times and outcomes.** No `start`, `end`, `duration_h` or `outcome` changed, and no coding was replaced.
- **Diary against JACAR.** No conflict was entered and nothing went to `alt_ja`.
- **Unit ids.** No id was added. Several units are missing from `units/units.csv` (section 3), which was not edited.
- **Format.**
  - `stands.csv` is ASCII, written with the csv module (QUOTE_MINIMAL, `\n` line ends).
  - A cell-by-cell comparison with the v0.17 copy showed that only the 9 intended cells changed.
  - The S36 change is a pure insertion.

**Options chosen.**
- **S24 `prep`.** This holds the 36 Coy RE A/Tk blocks, which the proposal had put in S23/S24 `prep`.
  - The CE placed the company at the CRE AIF's disposal on 28 Dec, and the CRE visited Segamat - Muar about the blocks on 28-29 Dec
    (contemporary, dec-p94). The 8 Jan 'first concrete blocks' entry (p.3) does not name the place.
  - 'Demolition programme near BATU ANAM commenced' 14 Jan (p.4) fits S24 (Batu Anam / Paya Lang) better than S23 (the 2/30
    forward position at Gemas). So S23 was not changed.
- **S47.** The pre-war charge history went to `demolition` and the 72 mile A/Tk obstacles to `prep`. A 20 Dec 'test for time of
  fixing A Tk obstacle on MERSING rd' (dec-p92), not in the proposal, was added to `prep` too.
- **S36.** The CRE's line that the towers, the Woodlands oil depot and the Yew Tee tanks were 'successfully carried out' went into
  the same clause; it gives no times.

**Totals.**
- 9 field changes in 4 existing stands (S24, S36, S47, S48). 4 of them are `sources` additions.
- No new stand. No time, duration or outcome changed. No field went from empty to filled, so `analyse.py` prints the same output.
- No strength rows.
- Rule ledger evidence was added to R-BRG-1, R-WEAR-1, R-C2-2 and R-DISP-1. No parameter changed.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S36 | demolition | clause: the same failure as the Div HQ log's 14:00 order and 03:00 report in notes; | clause: the same failure as the Div HQ log's 14:00 order and 03:00 report in notes; HQ RAE (HQ RAE 8 Aust Div diary, Jan-Feb log written up at Changi from memory, signed 31 Mar 42, papers burnt 10 Feb, awm52-rae:p6; awm52-rae:p7): the Woodlands oil depot, the Kranji towers and the Yew Tee oil tanks 'successfully carried out' (no times), but 'the order to blow the Kranji Amn dump came too late': 23 concrete magazines, no orders to prepare them before the order of 14:00 9 Feb; the road was blocked by the burning oil tanks and the keys were in Singapore; once the keys were fetched the site could be reached only by a new deviation, not quite finished, and was in enemy hands on arrival; reported to AQ ~03:00 10 Feb (awm52-rae:p16): the CRE gives the Div HQ log's order and report times; | awm52-rae:p6;awm52-rae:p7;awm52-rae:p16 | consolidate the CRE account of the Kranji dump into the 2/12 clause |
| 2 | S47 | demolition | all bridges and culverts Endau-Mersing destroyed night 17/18… (kept) | + HQ RAE (HQ RAE Dec log, contemporary, awm52-rae:dec-p95): 'Charge on MERSING Br removed as situation clears' 7 Dec; Capt Jackson (Adjt) to Mersing 09:00 8 Dec 'to fix about arming of charge on bridge'; Lt Ferguson to Mersing 13 Dec to see Lt Heathcote 're waterproofing bridge charges' (awm52-rae:dec-p87-88; awm52-rae:dec-p88; awm52-rae:dec-p90): the 2/10 App 4 has the primers out 10:00 7 Dec and back 03:00 8 Dec, six hours before Jackson left to 'fix about arming'; 3 Endau bridges ordered prepared 11:15 7 Dec, 2/10 Fd Coy reporting preparation in hand 15:26 (awm52-rae:dec-p87-88) | awm52-rae:dec-p95;awm52-rae:dec-p87-88;awm52-rae:dec-p88;awm52-rae:dec-p90 | the Mersing charge before the stand (contemporary) |
| 3 | S47 | prep | fortified; prepared defensive position (kirby1:5263); bridge… (kept) | + HQ RAE (HQ RAE Dec log, contemporary, awm52-rae:dec-p95): 10 Dec, with the evacuation of Mersing, 'demolition of boats, placing of AT obstacles at 72 mile MERSING rd and demolition of fields of fire in MERSING' (awm52-rae:dec-p89); 20 Dec the CRE arranged a test of the time to fix the A Tk obstacle on the Mersing rd (awm52-rae:dec-p92) | awm52-rae:dec-p95;awm52-rae:dec-p89;awm52-rae:dec-p92 |  |
| 4 | S24 | prep | prepared (kept) | + HQ RAE: the CE put 36 Coy RE at the CRE AIF's disposal for A Tk blocks 28 Dec, and the CRE visited the Segamat - Muar area about them 28-29 Dec (contemporary Dec log, awm52-rae:dec-p94); first concrete blocks placed by 36 Fd Coy RE 8 Jan, place not stated; 'Demolition programme near BATU ANAM commenced' 14 Jan (Jan log written up at Changi from memory, awm52-rae:p3; awm52-rae:p4; awm52-rae:p6); cf. the 36 Fortress Coy cylinders in `demolition` | awm52-rae:dec-p94;awm52-rae:p3;awm52-rae:p4;awm52-rae:p6 | who built the A/Tk blocks, and when the demolition programme began |
| 5 | S48 | notes | Zero-contact control case (planned withdrawal unmolested). R… (kept) | + none of the three AIF engineer diaries records the Causeway demolition: HQ RAE's Jan log has no entry for it, nor for any single bridge (awm52-rae:p5-6), and 2/12 and 2/10 are silent (awm52-2-12fdcoy:p21; awm52-2-10fdcoy:p13-14): not an AIF engineer task | awm52-rae:p5-6;awm52-2-12fdcoy:p21;awm52-2-10fdcoy:p13-14 |  |
| 6 | S36 | sources | kirby1:6505-6546;kirby1:6891;kirby1:6932-6939;jacar:C1411076… (kept) | + awm52-rae:p6;awm52-rae:p7;awm52-rae:p16 |  | diary citations |
| 7 | S47 | sources | kirby1:5263-5266;kirby1:5690;prasad:5230-5236;wig13:29-37;pe… (kept) | + awm52-rae:dec-p95;awm52-rae:dec-p87-88;awm52-rae:dec-p88;awm52-rae:dec-p90;awm52-rae:dec-p89;awm52-rae:dec-p92 |  | diary citations |
| 8 | S24 | sources | kirby1:5194-5196;kirby1:5288-5289;jacar:C14110584700@1440-14… (kept) | + awm52-rae:dec-p94;awm52-rae:p3;awm52-rae:p4;awm52-rae:p6 |  | diary citations |
| 9 | S48 | sources | kirby1:5811-5845;awm52-2-26:p143-144;awm52-2-30:p19-20;awm52… (kept) | + awm52-rae:p5-6 |  | diary citations |

## 2. `units/strength_manual.csv`

No rows were added. HQ RAE (5 offrs + 26 ORs on 6 Dec, 5 + 27 on 20 Dec 1941; awm52-rae:dec-p146; awm52-rae:dec-p134) has no unit
id, and `units.csv` was not edited, so `strength_timeline.csv` was not rebuilt.

## 3. Proposals not applied or applied differently

| stand | proposal | what was done |
|---|---|---|
| (new) | Holland Road - Bukit Timah rly line, 11-12 Feb: the rly bridge at 768146 as a **C** candidate stand, or a `demolition` note in S38-S41 | **Not a stand.** It is one demolition with no start, end, unit strength or outcome, and the diary gives no date. **Not put into S38-S41.** The grid ref is not tied to any of those stands' positions. It went to R-BRG-1 (tactical non-firing) and to a new bullet in the logistics file. |
| S23 | `prep`: 36 Fd Coy RE concrete blocks from 8 Jan | Put in S24 `prep` instead (see Options). The place of the 8 Jan blocks is not stated. |
| S47 | `prep`: A/T obstacles at 72 mile, fields of fire cleared 10 Dec | Applied, with the 20 Dec test. |
| S36 | Kranji dump | Applied as an insertion into the pass-1 clause. It already had the failure from 2/12 and the times from the Div HQ log; the HQ RAE adds the 23 magazines, the absence of prior orders and the unfinished deviation. |
| S34 | (not proposed) a 2/10 Fd Coy party cut off at Ama Keng reported to HQ RAE at 11:00 9 Feb | Went to R-DISP-1 only. It is a straggler route, not a strength or loss figure. |
| (none) | CRE conference bombed 11 Feb | Went to R-C2-2. The 2/10 diary has it at 11:00 (conference 10:30); HQ RAE has the conference called for 13:00 and the bomb 'as offrs assemble'. The conflict is not resolved. |
| (none) | 13 Feb: RAE as infantry in the Tanglin perimeter, transport and technical equipment abandoned | Not a stand (no contact recorded: 'no enemy seen' 14 Feb, p.10). The equipment loss went to the logistics file (Losses). |
| R-BRG-1 | explosive allocation cut to 1/10; F.I.D. unreliable; Kranji; 768146 | Applied as evidence. No parameter change: the two non-firings fit the non-firing draw proposed in the 2/10 pass. |
| R-WEAR-1 | labour 10-15% efficient | Applied, with the 13 Aux Pioneers running away on 8 Feb and the Dec coolie troubles. |
| R-C2-2 | lost touch with the companies 11 Feb | Applied, with the time taken to restore control (~22 h). |
| outcome | none proposed | None. |
| units | missing ids | Not added (no rows in `units.csv`): **HQ RAE 8 Aust Div (CRE)**, **2/6 Fd Park Coy RAE**, **Johore Volunteer Engineers (JVE)**, **45 Army Troops Coy RE**, **13 Aux Pioneer Bn**. The diary's '36 Coy RE' / '36 Fd Coy RE' may or may not be `C_36FORT` ('36th Fortress Company', listed under `C_PENANG`); this is not resolved, and the company is named in text only. |
