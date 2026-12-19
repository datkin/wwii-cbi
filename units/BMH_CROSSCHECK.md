# Cross-check: britishmilitaryhistory.co.uk OOB papers vs our Commonwealth OOB

Papers (text layer, `pdftotext -layout`):
- `cache/uploads/bmh_9_Indian_Division_1940-42.pdf` (11 Jul 2022, 4 pp.), cited as **bmh/9ind** (+ note number)
- `cache/uploads/bmh_Independent_Brigades_Malaya_1939-42.pdf` (7 Jul 2022, 5 pp.), cited as **bmh/indep** (+ note number).
  It covers **12, 44 and 45 Ind Bdes only**. It has no 28 Bde section, so 28 Bde → 11 Div cannot be checked against these papers.

Both papers are secondary compilations from Kirby, Prasad (Bhargava & Sastri), Joslen and Kempton. Where they disagree with Kirby or Prasad, the
disagreement goes in `oob_conflicts.csv` and our tables are not changed. Neither paper gives strengths.

## Summary

| outcome | count |
|---|---:|
| agrees with our tables (unit present, same parent and dates) | **29 units + 6 commander tenures** |
| our table was wrong and the paper agrees with Kirby App.10 / Prasad: fixed | **10** (4 parents at start, 1 identity, 3 dating groups, 2 commander tenures) |
| missing units added (a) | **2** (63/81 Fd Bty, 351 Fd Bty) |
| conflicts logged, not applied | **2** (+1 automatic flag, see below) |
| noted, no action | 9 |

Rebuild: `units.csv` 316→318 lines (+2 units). `oob_timeline.csv` 990→993. `oob_conflicts.csv` 30→33. `commanders.csv` 187→189.
`aliases.csv` row count unchanged (5941), with 2 names re-resolved and 4 person notes updated. `strength_timeline.csv` and `landings.csv` are byte-identical.
Resolved name occurrences went from 9205 to 9207. Every `oob_timeline.csv` diff line belongs to a unit listed below.

## Agreements (counted, no change)

- **9 Ind Div paper:** 9 Div under III Corps; 8 and 22 Bdes; 2/10 Baluch, 1/13 FF Rif, 3/17 Dogra (8 Bde); 5/11 Sikh, 2/12 FF, 2/18 Garhwal (22 Bde).
  2/12 FF temporarily attached to 8 Bde on 8 Dec is the same as Kirby App.10 note 3. Also 19 and 22 Fd Coys, 42 Fd Park Coy, 5 and 88 Fd Regts under 9 Div at 7 Dec, and 352 Bty in 88 Fd Regt.
  That is 15 units.
- **12 Bde:** the HQ plus 2 A&SH, 5/2 Punjab, 4/19 Hyderabad, 122 Fd Regt and 15 Fd Coy (6 units).
- **44 Bde:** the HQ plus 6/1, 7/8 and 6/14 Punjab. **45 Bde:** the HQ plus 7/6 Raj Rif, 4/9 Jat and 5/18 Garhwal. That is 8 units. Composition agrees; for start dates see F6 and F7.
- **Commanders:** Barstow (killed 28 Jan), Key (8 Bde to 14 Jan, then 11 Div), Painter (captured 1 Feb), Paris (12 Bde, to 11 Div 23 Dec), Stewart (12 Bde from 23 Dec), and Trott (identity).

## Differences and action taken

| # | class | unit | ours before | bmh | primary | action |
|---|---|---|---|---|---|---|
| F1 | (b) parent | C_12BDE | part of 11 Div from 7 Dec | Malaya Command reserve (indep n.1) | Kirby App.10: directly under H.Q. Malaya Cmd; kirby1:4116: 11 Div "reorganized to include 12th Brigade" on 18 Dec | `build_units.PARENT_FIX` → C_MALAYA. The timeline now has Malaya Cmd 7–18 Dec, then 11 Div from 18 Dec via kirby1:4116, then Command Reserve 1 Feb. This produces an automatic `oob_conflicts` flag for kirby1:4116, which is expected: it is a real change. |
| F2 | (b) parent | C_21MTN | part of 22 Mtn Regt | detached from 22 Mtn Regt to 8 Bde (9ind n.3) | Kirby App.10: 8 Bde "21st Mtn Bty (less one section)", one section with 22 Bde | `ext_defs` parent → C_8BDE, note added |
| F3 | (b)/(c) parent and identity | C_272ATK | L of C at start | 9 Div troops, detached from 80 A/Tk Regt (9ind n.9) | Kirby App.10 "1st Bty. 80th A/Tk. Regt." under 9 Div; prasad:2950 "less 272 Battery with the 9th Indian Division" | PARENT_FIX → C_9DIV; `oob_reorg.csv`: under_command L of C from 2 Jan (prasad:4618-4619; kirby1:4735) |
| F4 | (b) parent | C_73BTY | L of C at start | a battery of 5 Fd Regt (9ind, divisional troops) | kirby1:4719: moved "from 8th Brigade" to Moir 1 Jan | PARENT_FIX → C_5FD; `oob_reorg.csv`: attached 8 Bde 7 Dec–1 Jan. The 1 Jan L of C row already comes from the records. |
| F5 | (c) identity + (a) | 351 Fd Bty | aliased to 137 Fd Regt ("349/350/351 Btys") | 351 & 352 Btys = 88 Fd Regt (9ind) | prasad:3736/4076 fit 88 Fd Regt, which was with 28 Bde/11 Div in Dec (prasad:3725) | new **C_351BTY** (parent C_88FD); 137 Fd alias narrowed to 349/350 |
| A1 | (a) missing | 63/81 Fd Bty | unresolved (2 mentions) | 5 Fd Regt: H.Q., 63/81 & 73 Btys | prasad:4370, 4387 (with 22 Bde at Kuantan) | new **C_6381BTY** (parent C_5FD) |
| F6 | (b) date | C_45BDE, C_7_6RAJ, C_4_9JAT, C_5_18GARH | part_of from 7 Dec 1941 (the "gold" src convention) | arrived January 1942, diverted from 17 Ind Div (indep n.1) | prasad:4578: arrived 3 Jan 1942 | `build_timeline.ARRIVAL` → start 1942-01-03 |
| F7 | (b) date | C_6_1PJB, C_7_8PJB, C_6_14PJB | part_of from 9 Feb (first dated mention) + 8 Feb snapshot | arrived January 1942 (indep n.1) | 44 Bde arrived 22 Jan (C_44BDE) | ARRIVAL → start 1942-01-22. The redundant snapshot rows drop out because they now match. |
| F8 | (b) date | C_8BDE → 11 Div | 1 Feb, approximate (Kirby gives no day) | 31 Jan, on arrival on the island (9ind n.1) | Kirby 6218: no day | `oob_reorg.csv` date → 1942-01-31, citing bmh |
| F9 | (d) commander | C_8BDE: Lay | 8 Bde 1–31 Jan, conf l ("date not fixed") | replaced Key on 14 Jan; sacked after 27–28 Jan (9ind n.2) | Key → 11 Div 14/15 Jan (prasad:4843) | `build_commanders.SUPPLEMENT` row (assumed 14 Jan); `commanders_seed.PERSONS` tenure 14–28 Jan, conf m. Key's 8 Bde row now closes 14 Jan. |
| F10 | (d) commander | C_8BDE: Trott | from 31 Jan (PERSONS); no dated commanders.csv row | GSO1 9 Div, appointed after 27–28 Jan (9ind n.2) | Percival 3191, undated | SUPPLEMENT row (assumed 28 Jan, approximate); PERSONS from 28 Jan |
| C1 | (b) conflict | C_5FD | attached 22 Bde 24 Jan–6 Feb (prasad:5309), then 44 Bde (kirby1:6338) | left 9 Div 29 Jan for 54 Bde, 18 Div (9ind n.7) | 8 Feb reconstruction has **88** Fd Regt in 54 Bde | **not applied**; row in `oob_conflicts_manual.csv`. bmh has probably mixed up 5 and 88 Fd Regts. |
| C2 | (b) conflict | C_272ATK | 9 Div (east coast) | 9 Div (9ind n.9) | prasad:2972 puts "one section 272 A/Tk Bty" with the 1/8 Punjab column at Jitra; Kirby 3347 says 273rd | **not applied**; logged. Prasad 2972 is read as a slip for 273. |
| N1 | (d) name | C_22BDE: Painter | Brig G. W. A. Painter (Kirby App.10) | "C. W. E. PAINTER" (9ind n.4) | Kirby App.10 | Kirby kept |
| N2 | (d) | C_12BDE: Paris | Paris back to 12 Bde 15 Jan (kirby1:5257) | silent; Stewart "assumed command" | Kirby | no change (bmh omission, not a contradiction) |
| N3 | (b) | 44/45 Bdes | Malaya parents (8 Aus Div / 9 Div / Westforce) | "part of 17th Indian Division" | Kirby 4445 also says 17 Div | admin parent only; 17 Div HQ never reached Malaya. Not modelled. |
| N4 | (a) skipped | 278, 280 Fd Btys (122 Fd) | 278 resolves to C_122FD (prototype alias); 280 never named in the narrative | listed | — | not added |
| N5 | (a) skipped | HQ 9 Div RA (CRA Brig E. W. Goodman), HQ 9 Div S&M (CRE Lt-Col T. H. Lindsay), 9 Div Signals, RIASC sections, 15 & 27 Fd Ambs, hygiene/anti-malaria, 4 IAOC workshops, provost, FPO | — | listed | — | skipped per brief (no game-OOB value). The CRA/CRE names are recorded here only. |
| N6 | outside scope | C_22MTN | part of 11 Div | — | Kirby App.10 shows 22 Mtn Regt (less 21 Bty) under **6 Bde** | not changed; worth a separate fix |
| N7 | outside scope | 464 Fd Bty | not a unit | — | prasad:4445 "F Troop of 464 Battery of 88 Field Regiment" | not added (not in bmh) |
| N8 | outside scope | C_45BDE: Duncan | PERSONS tenure from 1 Jan | — | prasad:4578: arrived with the brigade 3 Jan | left as is |
| N9 | agreement detail | C_2_12FF | Kirby note 3 attachment to 8 Bde exists only as an undated wig07 row | attached 8 Bde 8 Dec, reverted after the invasion (9ind n.5) | Kirby App.10 n.3; prasad:2867 (22 Dec) | not added: a reorg row dated 7 Dec would sit before the records' op rows. The slotting fix below now makes this safe if wanted. |

## Code changes (no generated file was hand-edited)

- `units/build_units.py`: PARENT_FIX for C_12BDE, C_272ATK and C_73BTY.
- `units/ext_defs.py`: C_21MTN parent; the 137 Fd battery alias narrowed to 349/350; new C_6381BTY and C_351BTY in EXTRA_DEFS.
- `units/commanders_seed.py`: Lay and Trott tenures. `units/build_commanders.py`: 2 SUPPLEMENT rows (src `bmh/9ind note 2`).
- `units/oob_reorg.csv`: added 73 Bty attached 8 Bde (7 Dec) and 272 Bty under L of C (2 Jan); the 8 Bde → 11 Div row is redated to 31 Jan.
- `units/build_timeline.py`:
  - `ARRIVAL` start dates for late arrivals.
  - Reads the new hand-kept `units/oob_conflicts_manual.csv` and appends it to `oob_conflicts.csv`.
  - Fix: a reorg op row (under_command/attached) dated earlier than op rows already built from the records is now slotted in and closed by the next op row. It no longer truncates the open row.
- Cosmetic: `OOB_REPORT.md` §5 counts the 2 manual conflicts in its "dated oob record contradicts" bucket (16 = 13 + 1 automatic C_12BDE flag + 2 manual).
