# Proposed changes to `analysis/stands/stands.csv` from the 2/3 Reserve MT Coy war diary (AWM52 10/11/3/3, 10/11/3/4)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.20), `docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md`; see `analysis/stands/CHANGELOG_awm52_2-3mt.md` for what was applied, applied differently or not applied.

These are proposals only: stands.csv has **not** been edited. Citations: `awm52-2-3mt:pNN` = 10/11/3/4 (AWM2022.5.1045, Jan 1942);
`awm52-2-3mt:dec-pNN` = 10/11/3/3 (AWM2022.5.1044, Oct-Dec 1941). PDF page numbers. Times are Malayan local. Each item says
**field: current -> proposed**. Priority: **A** = a fix backed by the unit's own account; **B** = adding a unit or a note; **C** = a new stand candidate.
The logs are contemporary (typed daily, initialled). A transport company sees the fighting from behind; use it for times of moves and
for air and road conditions, not for the course of the fight.

## Northern Malaya

**S05 Krohcol (B)**
- `air`: (empty) -> "**J: D Sec 2/3 Res MT bombed and machine-gunned at the Ledge 1300 8 Dec while turning vehicles at the precipice
  after carrying 5/14 Punjab to the 33½ km peg; no casualties**" (awm52-2-3mt:dec-p130).
- `notes`: add "**5/14 Punjab carried Butterworth-Kroh 7 Dec and into Thailand via Betong 8 Dec by D Sec 2/3 Res MT; A Sec 15 vehicles amm and stores to 3/16 Punjab 10 Dec;
  1 lorry lost over a cliff at the 52 km peg 11 Dec through congestion with no traffic control**" (awm52-2-3mt:dec-p130-131). Supports a road-capacity
  note for the Patani road.

**S13/S14 Slim River (B)**
- `notes` (S14): add "**7 Jan: C Sec 2/3 Res MT carried the remnants of 11 Div, and B Sec 12 Bde, from the Tanjong Malim railway crossing to Rasa; A Sec 20 vehicles moved 3/16 Punjab
  Rawang-Tanjong Malim**" (awm52-2-3mt:p4). Shows that the force that escaped was lifted out by Corps transport the same day, which bears on `cut_off_men`.

**S16 Klang / S17 Rawang-Serendah (B)**
- `notes` (S17): add "**10 Jan evening: RASC 11 Div directed B Sec 2/3 Res MT to Sungei Buloh to meet 15 Bde at 1900; it was the wrong Sungei Buloh and in enemy hands**"
  (awm52-2-3mt:p5). Agrees with JACAR 11 Inf 3 Coy (night pursuit S of Serendah 20:00-23:00 10 Jan; jacar:C14110584600) for the timing of the cut.
- `notes` (S16 or S17): add "**11 Jan 0300: B Sec embussed C_BRITBN on the Klang-Batu road; a mine laid between main convoy and rear guard destroyed 1 lorry and 1 carrier
  (4 British ORs killed, 7 wounded, 2 drivers wounded); debussed 0900; convoy cleared Batu cross-roads/KL 5 h after the covering force retired**"
  (awm52-2-3mt:p5-6). Evidence for R-CUT-1 (rear-guard lift late) and a non-combat lift delay.
- `def_units` (S16): consider **adding C_BRITBN** if the Klang-Batu road withdrawal is part of S16; the diary puts the British Bn on that road at 0300 11 Jan.

**Seremban, 12 Jan (B; no stand)**
- If a Seremban demolition is ever modelled: "**Seremban bridge blown prematurely 2359 12 Jan as B Sec 2/3 Res MT went to harbour: 1 vehicle destroyed, 2 drivers killed**"
  (awm52-2-3mt:p7). Evidence for R-BRG-1 (own demolitions costing own transport).

## Bakri

**S26 Bakri (A)**
- `alt_ja`: add "**2/3 Res MT diary: 'A Japanese Tank attack close by D Sec harbour [82 MS]. 9 of these tanks were destroyed', 0400 18 Jan**" (awm52-2-3mt:p8). With 2/29
  (0645-0715, 8 tanks) and 2/4 A-Tk (0745, 9) this is a **third Australian diary** putting the tank attack on the morning of 18 Jan, not JACAR's night 19/20.
  The 0400 time is a transport harbour's and the least exact of the three; do not change `start`.
- `notes`: add "**2/29 Bn lifted from 6 mi N of Segamat to Bakri (99[?] MS) by D Sec 2/3 Res MT, 0930 17 Jan**" (awm52-2-3mt:p8; diary has '2/19' in error).
- `notes`: add "**22 Jan 1100: D Sec 17 vehicles carried 2/29, 2/19 and Norfolks from the Yong Peng area to Sedenak**" (awm52-2-3mt:p10). Use as a check on the number
  of Bakri survivors who came out by road: 17 x 3-ton carry at most c. 500.

## Outcome questions (not to apply)

- None. The diary does not bear on any stand's outcome.

## Unit ids

Not in `units/units.csv`: **C_2_3RESMT** (2/3 Res MT Coy AASC), **C_47RESMT** (47 Chinese Perak Res MT Coy), **C_LRESMT** ("L" Res MT Coy, Oct-Nov 41),
**C_2_2RESMT**, **C_8DIVAMSP** (8 Div Amm Sub Park). Present and used: C_5_14PJB, C_3_16PJB, C_BRITBN, C_2_29AIF, C_2_19AIF, C_NORFOLKS, C_2_30AIF,
C_2_26AIF, C_2LOYALS, C_2_12FF, C_8BDE, C_28BDE, C_12BDE, C_45BDE, C_7_6RAJ, C_2ASH, C_5_2PJB, C_2_2GR, C_2_9GR, C_2_1GR, C_1_13FFR, C_2GORDON.

## Strength rows for `units/strength_manual.csv`

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_3RESMT,1941-10-04,awm52-2-3mt:dec-p10,add,396,reported,stated,h,"Pro-forma AFW 3009 W/E 4.10.41: ORs posted 396 against war establishment 471 (deficiency 77, surplus 2); officers not on the form",2/3 Res MT Coy
C_2_3RESMT,1941-10-04,awm52-2-3mt:dec-p10,add,471,establishment,stated,h,"War establishment ORs (AFW 3009 pro-forma)",2/3 Res MT Coy
```
(Requires C_2_3RESMT to be added to units.csv first.)

## Rule-ledger evidence

**R-LIFT-1 (new): lorry lift capacity, march rate and turnaround.**
- Planned convoy rate: 4 sections of 41 vehicles + HQ 10 (174 vehicles), 20 MIH, VTM 17 (density: vehicles to the mile), 10 min halt each hour,
  1 h lunch; serials 30 min apart; 199 mi Port Dickson-Ipoh in 11 h 06 min = **c. 18 mph overall** (awm52-2-3mt:dec-p122).
  A 41-vehicle serial at 17 VTM is c. 2.4 mi of road; five serials need 2.5 h to pass a point.
- Actual: 21 new 3-tonners KL-Ipoh (c. 130 mi) 0900-1600 = c. 19 mph (dec-p2).
- Troop lift: 30 vehicles carried **851 men** (c. 28 per 3-tonner, with baggage) Batang Malacca-Jasin (c. 15 mi), first train 0945, move
  complete 1300 = **3¼ h including rail-to-road transfer** (awm52-2-3mt:p2-3). 2/30 Bn 110 MS-Ayer Hitam (c. 25 mi): embus 1900, complete
  0730 next day = 12½ h by night (p9). 8 Bde at 13½ MS: 1900-2359 embussing, debussing confusion to 0300 (p11-12).
- Night moves under III Corps routinely lost hours to staff error: wrong Sungei Buloh (p5), convoy 5 h behind the covering force (p6), 9 Div
  HQ vs 8 Bde area (p12). Suggest a C2 friction term on lifts (link R-C2-1).
- Company scale for a counter: WE 471 ORs (dec-p10); Japanese Independent MT Bn 808 men, 216 vehicles (sources/jacar/25army/oob_25army.csv).

**R-AIR-2 (new): air interdiction of transport.**
- Incidents in the diary (Dec-Jan): 8 Dec the Ledge (bombs 5 yds from convoy, no loss); 12-14 Dec Penang (constant raids, ferries manned
  by drivers, no loss stated); 20 Dec Ipoh aerodrome-station (bombed, no casualties); 22 Dec Grik Rd 37 MS (2 slightly wounded); 25 Dec
  Tanjong Malim; 5 Jan Kajang station (no casualties) and Trolak-Rawang (8[?] vehicles' tyres punctured); 14 Jan Tangkak-Kluang (slight
  damage); 18 Jan Segamat-Socfin (**1 vehicle destroyed, 1 driver killed**); 19 Jan Yong Peng (no loss stated). About **10 attacks on
  convoys in 6 weeks for 1 vehicle destroyed** (plus punctures): air attack delayed and frightened; it seldom destroyed lorries. Calibrate
  R-AIR-2 as a delay and disorganisation effect with a low kill rate per sortie.

**R-BRG-1 (existing): bridges and demolitions.** Seremban bridge blown prematurely on own transport, 1 vehicle and 2 drivers lost (p7).
Japanese side: bridge repair 29 h at Serendah; 6 blown bridges Segamat-Labis cost lorries 6.5 h (jacar 11inf_3coy README).

**R-WEAR-1 (existing, J supply strain / C fatigue).** Driver wear: 82 reinforcements in January on a WE of 471 (p3-12), with 5 killed
(Tucker, Wittaker, 2 at Seremban, plus 2 NCOs in an accident) and the remainder sick or detached; drivers lent as 1st-line drivers to
3/16 Punjab (dec-p132). Vehicle wear not recorded.

**Vehicle losses by cause (for R-LIFT-1 attrition), Dec 1941 - Jan 1942:** accident/terrain 1 (cliff), enemy mine 1 (+1 carrier), own
demolition 1, air 1. Abandoned: none recorded.
