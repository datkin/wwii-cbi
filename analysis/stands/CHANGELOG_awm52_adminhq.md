# Stands table: changes from the Adm HQ AIF Malaya war diary (2026-12-19)

This pass applies the proposals in `sources/awm52/AdminHQAIFMalaya/STANDS_NOTES.md` (AWM52 1/5/19/7, Adm HQ AIF Malaya, Dec 1941;
1/5/19/8, Feb 1942 - Feb 1943) for v0.21. No stand falls in the diary's period and area, so `stands.csv` is unchanged. Two `conf l`
strength rows were added to `units/strength_manual.csv`. The evidence went to `docs/design/logistics-evidence.md` and to rows R-SUP-1,
R-LIFT-1, R-AIR-2 and R-WEAR-1 of `docs/design/rule-ledger.md`.

**Conventions.**
- Citations are `awm52-adminhq:dec-pNN` (Dec 1941) and `awm52-adminhq:feb-pNN` (Feb 1942 on), PDF pages, as in the unit README.
- **Reliability.** The December log is contemporary. It has no entries for 1-15 Feb 1942; the Feb file starts at the capitulation.
- Times are Malayan local.
- **Times and outcomes.** No stand field changed.
- **Diary against JACAR.** No conflict.
- **Unit ids.** None added. `units/units.csv` was not edited.
- **Format.** `strength_manual.csv` is ASCII, written with the csv module (QUOTE_MINIMAL, `\n` line ends), same header; a round
  trip of the file before editing was byte-identical.

**Options chosen.**
- **Ration strengths.** Only figures stated in the appendix were used. The proposal's 936 for 2/29 Bn is a sum (850 at Kluang + 86 at
  Segamat), so the stated 850 went in, with `unit_raw` saying it excludes the rear company. The 2/15 Fd Regt 647 is a sum of five
  entries and was not added.
- **Logistics file.** The 156-ton dump went into the existing 3rd-line ammunition bullet (with the AASC's 500 t over the Causeway, not
  reconciled); the rest is new bullets: area reserves (Dumps), rail and labour and 42 Res MT Coy (Lift), ration strengths and POW
  rations (Tonnages), petrol forward (Fuel), air and the rear area (Losses).

**Totals.**
- No field change in `stands.csv`. No new stand. `analyse.py` prints the same output.
- 2 strength rows (C_2_29AIF, C_2_30AIF, 10 Dec 1941, `conf l`).
- Rule ledger: evidence added to R-SUP-1, R-LIFT-1, R-AIR-2 and R-WEAR-1; proposed parameter refined for R-SUP-1 (reserves before
  contact) and added for R-LIFT-1 (railhead labour, local drivers).
- Logistics file: 7 new bullets, 1 existing bullet extended.

## 1. Changes

No change to `analysis/stands/stands.csv`.

## 2. `units/strength_manual.csv`

| unit_id | date | men | kind | basis | conf | src | note (short) |
|---|---|---|---|---|---|---|---|
| C_2_29AIF | 1941-12-10 | 850 | reported | approx | l | awm52-adminhq:dec-p33 | ration strength fed at Kluang, incl. attached, less the rear coy at Segamat (86); offrs/ORs not split; `unit_raw` "2/29 Bn (at Kluang, less R Coy)" |
| C_2_30AIF | 1941-12-10 | 991 | reported | approx | l | awm52-adminhq:dec-p33 | ration strength fed at Kluang, incl. attached; offrs/ORs not split; above the 6 Dec (853) and 13 Dec (806) field returns |

`units/strength_timeline.csv` was rebuilt with the brief's command (backup
`/tmp/claude-0/s/475346595614/scratchpad/st_before_AdminHQAIFMalaya.csv`). The diff shows only the two added rows.

## 3. Proposals not applied or applied differently

| item | proposal | what was done |
|---|---|---|
| stands | none proposed | None. |
| strength | C_2_29AIF 936 (850 + 86) | 850 added (stated); 936 is a sum. |
| strength | C_2_15FD 647 (five entries) | Not added: a sum, not a stated figure. |
| R-SUP-1 | area reserves, L of C camps, petrol, 156-ton dump, tarpaulins | Evidence; tarpaulins to the logistics file only. |
| R-LIFT-1 | 42 Res MT Coy, Senai runs, 1st-line draws, rail and labour | Evidence and proposed parameter. The rail and labour items were proposed under R-SUP-1; they are about lift, so they went here. |
| R-AIR-2 | trains cancelled, Segamat 6 h, torpedo, nightly raids, dispersal | Evidence. The 6 h delay is recorded with "cause not stated": the log puts it beside the Segamat bombing but does not link them. |
| R-WEAR-1 | POW rations | Evidence. |
| outcome questions | none proposed | None. |
| units | missing ids | Not added: **C_ADMHQAIF**, **C_GBDAIF**, **C_42RESMT**, **C_8DIVAMSP**, **C_2_2RESMT**, **C_4RESMT**, **C_2_3MAC**, **C_8SPS**, **C_9SPS**, **C_RLYOPDET**. |
