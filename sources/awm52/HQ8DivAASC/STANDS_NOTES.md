# Proposed changes from the HQ 8 Div AASC war diary (AWM52 10/2/23/5-7)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.19), `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md`; see `analysis/stands/CHANGELOG_awm52_aasc.md` for every change, the options chosen and the
proposals not applied. The text below is the proposal as written.

Proposals only: `analysis/stands/stands.csv` and `units/*` have **not** been edited. Citations: `awm52-aasc:pNN` = 10/2/23/6 (AWM2021.62.434,
Jan-Feb 1942); `awm52-aasc:pow-pNN` = 10/2/23/7 (AWM2021.62.435); `awm52-aasc:dec-pNN` = 10/2/23/5 (AWM2021.62.433, Oct-Dec 1941). PDF page
numbers. Each item says **field: current -> proposed**. Priority A/B/C as in `../2-29Bn/STANDS_NOTES.md`.
**Caveat:** the Jan-Feb diary is a fair copy written at Changi about April 1942 (awm52-aasc:p13); dates are reliable to a day, times are not.

## Stands

**S26 Bakri / S25 Muar (B)**
- `notes` (S26): add "**45 Bde cut off 16 Jan for supply: 3rd-line perishables up to 18 h late; supplies held for an armoured convoy promised 2200 16 Jan, then 1000 17 Jan, which
  did not come; a Jat Bn supply vehicle got through unescorted; CAASC and OC 45 Bde Tpt Coy went forward to Muar 17 Jan and found units well supplied**" (awm52-aasc:p4-5).
  Bears on R-CUT-1: the road was open to single vehicles on 17 Jan.

**S23 Gemas (B)**
- `notes`: add "**AASC: large quantities of gun ammunition used at Gemas, SAA demand light (18 Jan)**" (awm52-aasc:p5).

**Island stands (Jurong Rd, 9-10 Feb) (B)**
- For the Jurong line stand (whichever id holds 9-10 Feb on the Jurong Rd): `notes` add "**AASC evacuation ordered 1600 9 Feb; 2 ammunition lorries ditched and lost in the Jurong Rd
  traffic jam, the only ammunition the AASC abandoned in the campaign**" (awm52-aasc:p9; p11).

## Outcome questions (not to apply)

- The AASC's claim that no demand for ammunition went unmet (awm52-aasc:p11) is contradicted for 11-15 Feb by the 2/10 and 2/15 Fd Regt
  diaries (batteries drew from the BOD in their own trucks). It does not change an outcome but should not be used to rule out an
  ammunition shortage on the island.

## Unit ids

Not in `units/units.csv`: **C_8DIVAASC** (HQ AASC 8 Div / CASC Westforce), **C_1AASC**, **C_2AASC**, **C_3AASC** (formed 7 Feb 42, dissolved 11 Feb),
**C_8DIVAMSP** (8 Div Amm Sub Park), **C_2_2RESMT**, **C_2_3RESMT**, **C_2_4RESMT**, **C_4RESMT**, **C_2_2MAC**, **C_2_3MAC**, **C_8SPS**, **C_9SPS**,
**C_45BDETPT** (45 Ind Bde Tpt Coy), **C_44BDETPT**, **C_53BDETPT**. Present: C_45BDE, C_WESTFORCE, C_8AUSDIV.

## Strength rows for `units/strength_manual.csv`

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_8DIVAASC,1942-02-15,awm52-aasc:pow-p2,add,1907,reported,stated,m,"Strength of the AASC 8 Aust Div at capitulation (HQ, 1 and 2 Coys, Amm Sub Park, Sec 2/2 Res MT, 2/4 Res MT, Sec 2/2 MAC, 2/3 MAC, 8 and 9 SPS, bakery sub-sec); written Changi 1942-43",AASC 8 Aust Div
C_8DIVAASC,1941-12-06,awm52-aasc:dec-p96,add,82,reported,stated,m,"HQ AASC only: weekly field return incl. Ind Workshop Sec 1/40 formed 2 Dec",HQ AASC
```
(Requires C_8DIVAASC; if the id is meant for HQ only, put the 1907 row on a new aggregate id.)

## Rule-ledger evidence

**R-SUP-1 (new): supply echelons and dump holdings.**
- Echelon chain, Nov 41: Base Supply Depot Bukit Timah -> Main Supply Depot Alexandra -> DIDs / Supply Personnel Sections -> AASC companies
  (2nd line) -> unit 1st line (dec-p59). Petrol: 1 Coy dump 5,000 gal; 2 Coy dump 50,000 gal (dec-p60).
- Forward holdings in a mobile battle: ordered 2 echelons amm + 5 days' supplies + 50,000 gal at one forward site (Bukit Siput, 11 Jan),
  cut to **1 echelon + 2-3 days + 20,000-30,000 gal per site, split across two sites** (15 Jan) because the CAASC judged the first "too great
  to be kept so far forward" (p3-4). A rule could cap a forward dump at 1 echelon + 3 days and require two sites.
- Dump opened late cannot issue: Mengkibol "had only commenced operations a couple of days earlier, demands could not be met" (19 Jan, p5).
  Suggest a 2-3 day ramp-up before a new dump issues at full rate.
- Reserves in depth: 90 days for 18,000 AIF at Jerom Choh (p6); island depots 28 days, units 7 (p6); 9 SPS 300 tons + 100,000 gal (p7).
- Consumption scale: AIF field ration c. 80 oz = **5 lb per man per day** gross (dec-p12-14); 300 tons = 28 days for c. 4,800 men at
  5 lb, consistent with a brigade-group SPS. POW ration 0.75 kg (pow-p3).
- Ammunition demand pattern (p11): artillery heavy throughout; revolver, SMG and grenade heavy; mortar heavy late; SAA normal or
  sub-normal. Gemas: gun ammunition large, SAA light (p5). Use for R-ARTY-1 ammunition draw relative to infantry.
- Holdings at capitulation: c. 170 tons of rations in one dump 13/14 Feb (pow-p2).

**R-LIFT-1 (new): lift capacity.**
- AASC companies became infantry from 2 Feb (1 rifle coy each; Amm Sub Park 3 pls) while still carrying (p7-8): lift capacity falls when
  drivers are taken for the line. 44 Bde Tpt Coy had no vehicles on arrival (p7). Vehicle scale fell as 3-ton Fords were returned and 30-cwt
  CVT substituted (p8): a 3-ton to 30-cwt swap halves the lift per vehicle.
- The Amm Sub Park was told to keep enough vehicles empty, by dumping ammunition, to carry a battalion (p8): a standing troop-lift reserve.
- 180,000 gal of aviation spirit cleared from Kluang by road to rail (p6); 500 tons of ammunition across the Causeway on 8 Dec (dec-p90).

**R-AIR-2 (new): air interdiction of transport.** HQ area bombed 11 Feb, 7 bombs, 3 cars damaged (p10). Rail N of Kluang "useless" for
2-3 days 13 Jan (p4), which put perishables on the road.

**R-CUT-1 (existing).** 45 Bde: perishables up to 18 h late; a single unescorted lorry got through on 17 Jan when the armoured convoy did not (p4-5).

**R-DISP-1 / R-C2-2 (existing).** Evacuation 9 Feb 1600 with "no sites chosen"; units at ½ h intervals into a road jam that cost 2 lorries (p9).
