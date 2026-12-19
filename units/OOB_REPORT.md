# OOB and unit-normalisation report

Generated 2026-12-19 from 57 landed batches (bpo01, jma01, jma02, jma03, kir01, kir02, kir03, kir04, kir05, kir06, kir07, kir08, per01, per02, per03, per04, per05, per06, pra01, pra02, pra03, pra04, pra05, pra06, pra07, pra08, wgm01, wgm02, wgm03, wgm04, wgm05, wgm06, wgm07, wgm08, wgm09, wgm10, wgm11, wgm12, jmb01, jmb02, supp01, fix01, mal01, mal02, mal03, mal04, mal05, bpp1_01, bpp1_02, bpp3_01, bpp3_02, percp1_01, percp1_02, percp1_03, percp4_01, percp4_02, percp4_03); 11747 records; 326 units (213 Commonwealth, 113 Japanese). Rebuild: `python3 units/rebuild.py`.

## 1. Coverage of unit names

14054 non-empty unit-name occurrences. **Resolved to a unit: 9685 (68.9%)**; generic side-level 850 (6.0%); anaphoric 1065 (7.6%); not a unit 1056 (7.5%); unresolved 1398 (9.9%). Of the names that could in principle resolve (resolved + unresolved), **87.4%** do.

By source (occurrences):

| src | names | resolved | generic | anaphoric | not a unit | unresolved | resolved of resolvable |
|---|---:|---:|---:|---:|---:|---:|---:|
| bp | 202 | 52.5% | 11.9% | 4.5% | 21.3% | 9.9% | 84.1% |
| jm107 | 872 | 67.9% | 0.2% | 1.9% | 29.9% | 0.0% | 100.0% |
| jm54 | 1440 | 73.1% | 6.0% | 9.4% | 2.6% | 9.0% | 89.0% |
| kirby1 | 2907 | 75.4% | 5.2% | 7.0% | 6.5% | 6.0% | 92.6% |
| maltby | 426 | 34.5% | 1.2% | 0.5% | 28.4% | 35.4% | 49.3% |
| perc | 1961 | 63.2% | 7.7% | 9.0% | 7.8% | 12.3% | 83.7% |
| prasad | 3251 | 73.2% | 8.1% | 8.1% | 3.2% | 7.4% | 90.9% |
| wig07 | 172 | 73.3% | 1.2% | 5.2% | 10.5% | 9.9% | 88.1% |
| wig08 | 200 | 66.5% | 3.5% | 9.5% | 12.5% | 8.0% | 89.3% |
| wig09 | 213 | 72.3% | 7.5% | 10.8% | 2.8% | 6.6% | 91.7% |
| wig10 | 202 | 70.3% | 5.0% | 10.9% | 4.0% | 9.9% | 87.7% |
| wig11 | 226 | 73.9% | 4.0% | 3.5% | 2.7% | 15.9% | 82.3% |
| wig12 | 389 | 61.2% | 8.0% | 11.1% | 7.2% | 12.6% | 82.9% |
| wig13 | 478 | 68.0% | 5.6% | 7.7% | 4.2% | 14.4% | 82.5% |
| wig14 | 261 | 70.5% | 1.9% | 5.4% | 5.7% | 16.5% | 81.1% |
| wig15 | 284 | 50.0% | 7.4% | 10.9% | 4.6% | 27.1% | 64.8% |
| wig16 | 480 | 67.1% | 4.8% | 9.8% | 1.2% | 17.1% | 79.7% |
| wig17 | 90 | 50.0% | 18.9% | 6.7% | 3.3% | 21.1% | 70.3% |

By record type (records whose primary unit names all resolve / records with a primary name):

| src | cmd | dem | eng | eq | loss | mv | oob | ord | pos | ud | x | all |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bp | 71.4% (7) | 66.7% (3) | 69.2% (13) | 0.0% (1) | 50.0% (6) | 54.0% (50) | 30.0% (10) | 86.7% (15) | 81.5% (27) | 78.3% (23) | 40.0% (10) | 64.2% (165) |
| jm107 | 100.0% (4) | - | 0.0% (8) | 0.0% (9) | 0.0% (1) | 43.9% (82) | 59.3% (258) | 73.4% (128) | 47.8% (67) | 50.0% (4) | 50.0% (20) | 57.0% (581) |
| jm54 | 66.7% (3) | 95.5% (22) | 56.5% (69) | 0.0% (2) | 64.0% (25) | 76.9% (208) | 72.9% (236) | 63.6% (272) | 87.2% (141) | 77.8% (27) | 100.0% (4) | 72.4% (1009) |
| kirby1 | 83.9% (31) | 45.7% (35) | 67.0% (182) | 53.3% (30) | 70.1% (67) | 69.1% (314) | 71.4% (304) | 80.2% (529) | 83.2% (369) | 75.9% (79) | 100.0% (18) | 75.1% (1958) |
| maltby | 28.6% (14) | 33.3% (3) | 0.0% (6) | 35.7% (14) | 0.0% (1) | 48.2% (56) | 0.0% (16) | 50.0% (44) | 40.3% (67) | 45.2% (62) | 36.7% (49) | 39.8% (332) |
| perc | 92.9% (28) | 55.6% (9) | 58.6% (133) | 11.8% (17) | 61.3% (62) | 57.1% (203) | 55.5% (263) | 73.5% (257) | 67.4% (291) | 54.2% (72) | 33.3% (12) | 62.3% (1347) |
| prasad | 73.1% (26) | 59.3% (27) | 62.9% (267) | 57.1% (7) | 70.0% (110) | 81.6% (510) | 80.3% (269) | 82.8% (471) | 88.8% (678) | 71.9% (64) | 57.1% (7) | 80.4% (2436) |
| wig07 | - | - | 50.0% (2) | 0.0% (9) | 0.0% (1) | 30.0% (10) | 86.0% (43) | 72.2% (18) | 87.5% (24) | 60.0% (15) | - | 68.9% (122) |
| wig08 | 100.0% (1) | 60.0% (5) | 35.7% (14) | 21.4% (14) | 50.0% (4) | 58.6% (29) | 60.0% (20) | 65.5% (29) | 85.2% (27) | 100.0% (2) | - | 60.0% (145) |
| wig09 | 80.0% (10) | 100.0% (1) | 62.5% (24) | - | 57.1% (7) | 78.9% (19) | 78.6% (14) | 61.8% (34) | 82.6% (23) | 50.0% (2) | - | 70.9% (134) |
| wig10 | 0.0% (1) | 100.0% (1) | 47.8% (23) | 40.0% (5) | 55.6% (9) | 69.6% (23) | 53.8% (13) | 80.0% (35) | 90.3% (31) | 100.0% (6) | - | 70.7% (147) |
| wig11 | 71.4% (7) | 100.0% (3) | 14.3% (7) | - | 37.5% (8) | 71.4% (14) | 86.8% (38) | 59.4% (32) | 73.3% (30) | 50.0% (2) | 0.0% (1) | 68.3% (142) |
| wig12 | 85.7% (7) | 66.7% (3) | 32.7% (55) | 0.0% (3) | 30.8% (13) | 58.1% (31) | 58.3% (24) | 81.4% (59) | 72.5% (40) | 61.1% (18) | 50.0% (4) | 59.1% (257) |
| wig13 | 57.1% (7) | 100.0% (1) | 46.2% (39) | 0.0% (3) | 38.1% (21) | 57.4% (61) | 80.0% (25) | 83.2% (101) | 75.0% (60) | 54.5% (11) | 0.0% (2) | 66.8% (331) |
| wig14 | 62.5% (8) | 0.0% (1) | 66.7% (3) | - | 0.0% (2) | 50.0% (2) | 63.6% (66) | 39.1% (23) | 71.7% (46) | 47.1% (17) | 100.0% (5) | 60.7% (173) |
| wig15 | 100.0% (3) | 0.0% (1) | 13.8% (29) | 0.0% (5) | 35.7% (28) | 40.7% (27) | 90.0% (10) | 44.7% (47) | 72.9% (48) | 66.7% (12) | 50.0% (8) | 48.2% (218) |
| wig16 | 40.0% (5) | 0.0% (1) | 40.0% (40) | 60.0% (5) | 57.1% (14) | 48.9% (47) | 73.0% (37) | 72.7% (88) | 68.5% (73) | 72.7% (22) | 100.0% (2) | 63.2% (334) |
| wig17 | 0.0% (1) | - | 55.6% (9) | - | 38.5% (13) | 50.0% (10) | 100.0% (3) | 66.7% (15) | 66.7% (12) | - | - | 57.1% (63) |
| **all** | 73.6% (163) | 62.1% (116) | 55.5% (923) | 28.2% (124) | 58.7% (392) | 68.0% (1696) | 68.0% (1649) | 74.7% (2197) | 79.0% (2054) | 64.4% (438) | 52.8% (142) | 69.4% (9894) |

## 2. Units added this round

11 added to the 315 that existed before (previous round); total now 326. Ids of the prototype are unchanged; 16 prototype parents were corrected to the Dec 1941 charts (units/units_parent_fixes.txt).

**Commonwealth** (6): `C_6381BTY`, `C_351BTY`, `C_8DIVAASC`, `C_8DIVAMSP`, `C_2_3RESMT`, `C_JVE`

**Japanese** (5): `J_14HVYMORT`, `J_BALLOON1`, `J_5RLY`, `J_III_114`, `J_5FTRANS`

## 3. Top 40 unresolved names (by frequency)

| n | name | first seen |
|---:|---|---|
| 50 | A.H.Q. | maltby:309 |
| 42 | the battalion | kirby1:3661 |
| 12 | G.H.Q. | maltby:232 |
| 11 | his headquarters | kirby1:4839 |
| 11 | D Company | prasad:3165 |
| 10 | one company | kirby1:5723 |
| 10 | 11 Indian Div | perc:4287 |
| 9 | The battalion | kirby1:5335 |
| 9 | A I.F. Malaya | perc:4280 |
| 7 | B Company | prasad:3399 |
| 7 | 9 Indian Div. | perc:4287 |
| 6 | this party | kirby1:4825 |
| 6 | the forward troops | perc:1710 |
| 5 | the main force | jm54:218 |
| 5 | The main force | jm54:303 |
| 5 | two companies | kirby1:3347 |
| 5 | the station and squadron maintenance staff | kirby1:3376 |
| 5 | this detachment | kirby1:4838 |
| 5 | a field battery | kirby1:5182 |
| 5 | Matador | bp:440 |
| 5 | MATADOR | perc:303 |
| 5 | 22 Ind. Inf Bde. | perc:4294 |
| 4 | The secondary landing forces | jm54:233 |
| 4 | an anti-tank battery | kirby1:3854 |
| 4 | The column | kirby1:5348 |
| 4 | the column | kirby1:5386 |
| 4 | The 016 | wig07:113 |
| 4 | "C" Company | wig11:374 |
| 4 | "D" Company | wig11:374 |
| 4 | Keegan's company | wig12:361 |
| 4 | Okey's company | wig13:513 |
| 4 | the 6th/15th Indian Brigade | wig14:323 |
| 4 | the 1st Malay a Brigade | wig17:141 |
| 4 | radar station | maltby:420 |
| 4 | C.-in-C. Far East | perc:111 |
| 4 | one Infantry battalion | perc:264 |
| 4 | 2 Malaya Inf Bde. | perc:4270 |
| 4 | 22 A.I F. Bde. | perc:4285 |
| 4 | 27 A I.F. Bde. | perc:4285 |
| 3 | 3 Infantry battalions | jm54:245 |

(1010 distinct unresolved names, 1398 occurrences; the full list: `python3 units/resolve.py <batches> --all`.)

## 4. OOB conflicts

33 conflicts in `units/oob_conflicts.csv`: 17 where a dated `oob` record contradicts the parent in force (a real reorganisation or a mis-coded record), 16 where the 8 Feb 1942 reconstruction disagrees with the state built from the records. Examples:

- C_FMSVF: C_LOC (kirby/app10_oob.md (H.Q. F.M.S.V.F. under L. of C. Area)) vs C_IIICORPS (perc:531) on 1941-12-08: oob record changes the Dec-1941 parent
- C_2_12FF: C_22BDE (kirby/app10_oob.md) vs C_8BDE (perc:4278) on 1941-12-08: oob record changes the Dec-1941 parent
- C_12BDE: C_MALAYA (kirby/app10_oob.md) vs C_11DIV (kirby1:4116) on 1941-12-18: oob record changes the Dec-1941 parent
- J_15ENG: J_25ARMY (kirby/app15.md) vs J_11INF (jm54:779) on 1941-12-26: oob record changes the Dec-1941 parent
- J_5FA: J_5DIV (kirby/app15.md) vs J_11INF (jm54:779) on 1941-12-26: oob record changes the Dec-1941 parent
- J_5RECON: J_5DIV (kirby/app15.md) vs J_11INF (jm54:779) on 1941-12-26: oob record changes the Dec-1941 parent
- J_42INF: J_21BDE (kirby/app15.md; prasad/appH) vs J_TKBN5 (kirby1:4882) on 1942-01-07: oob record's parent ranks below its member (reversed u/par in the extraction, or an attachment)
- C_EASTFORCE: C_MALAYA (gold perc 2174) vs C_IIICORPS (wig11:192) on 1942-01-09: oob record changes the Dec-1941 parent
- C_22AUSBDE: C_8AUSDIV (kirby/app10_oob.md) vs C_IIICORPS (perc:2172) on 1942-01-10: oob record changes the Dec-1941 parent
- C_FMSVF_AC: C_FMSVF (gold prasad 4652) vs C_28BDE (prasad:4932) on 1942-01-14: oob record changes the Dec-1941 parent
- C_53BDE: C_18DIV (gold kirby 4974-4982) vs C_11DIV (perc:2520) on 1942-01-21: oob record changes the Dec-1941 parent; EXPLAINED: kirby1:5385 puts 53 Bde under 11th Div only for the counter-attack ('would revert' to 18th Div): temporary under_command, not a change of parent
- C_3_16PJB: C_15BDE (kirby/app10_oob.md) vs C_53BDE (prasad:5308) on 1942-01-24: oob record changes the Dec-1941 parent

Reference-vs-reference disagreements, found while seeding (not in the CSV):

- 28th Indian Bde: Kirby App.10 puts it under 'Corps Reserve' (III Corps); Percival App.B and Prasad App.C put it under 11th Indian Div. units.csv follows Percival/Prasad.
- 5/14th Punjab: Penang Fortress (Kirby, Percival) at 7 Dec; 12 Bde in the prototype gold set from January; timeline row from the records.
- 2/12th FF Regt: Percival App.B lists it under 8 Bde; Kirby App.10 note 3 settles it as 22 Bde 'temporarily attached to 8 Bde' (units.csv: 22 Bde).
- Brigade grouping of 41st/42nd Inf Regts: Prasad App.H puts 41i, 42i under 21 Bde, 11i, 21i under 9 Bde; Kirby App.15 has 9 Bde = 11th+41st, 21 Bde = 21st+42nd (used; Kirby is consistent with its own text).
- JM-54 detachment names, VERIFIED against the text in round 2 (conf h; evidence in the alias notes):
  - WAMI/WABIMI Detachment = Takumi Detachment = 23rd Inf Bde (Maj-Gen Takumi/'Wami') built on the 56th Inf Regt (alias now J_23BDE, was J_56INF): jm54 051:10-25 (23 Bde HQ + 56th Inf), 058:32 (landed Kota Bharu), 078:8 (56th Inf main force took Kuantan 31 Dec); prasad appH:30; jm107 018:10.
  - KIBA / KINIWA [sic] Detachment = Koba Detachment = 55th Inf Regt (Col. Koba) (J_55INF): jm54 078:10 (main force of 55th Inf, landed Kota Bharu 28 Dec, overland to Kuantan, under the Wami Det commander in Jan), 093:6-14 (Kuantan, Endau, Mersing 26 Jan); prasad appH:100-103. Kirby app15:116-118 lists both regiments under 23 Bde.
  - KOUDA/KOURA Detachment = Mukaide Detachment (J_MUKAIDE): jm54 083:10, 085:3-23 (1st Tank Regt + 1 bn of 5th Div, Gemas bridge 14 Jan, under 5th Div 15 Jan: 086:10) = kirby1:5183, 5198 and wig11:649-650.
  - SAENI/SAINI (Jitra, 5th Recon Regt nucleus, 581 men: jm54 038:26-32, 040:5-12) and SAHEKI (Kluang/Zeraman: jm54 093:16, 094:4) are the one SAEKI Detachment of the jm54 table of contents (008:10); the Kluang employment had a different make-up (1 inf bn + art/eng coys), so the identity of the two employments is by name only (J_SAEKI, conf m).
- Kokushi (Prasad) / Kunishi (Kirby) and Iwakuro / Iwaguro are one man each; both spellings resolve.

### Round 2: reorganisations found in the text (units/oob_reorg.csv) and what is left

- 8 Bde -> 11th Div: Kirby 6218-6219 (9th Div broken up, 8 Bde absorbed into 11th Div; no day given, dated approx 1 Feb); 12 Bde -> Command Reserve: kirby1:6211; 15 Bde under III Corps (Corps/Command Reserve): kirby1:6471 (9 Feb); 18th Div under III Corps: kirby1:6207-6208; 5th Fd Regt supporting 44 Bde: kirby1:6338-6339. Reorg rows are conf m/l and flagged approximate.
- 53 Bde under 11th Div (21 Jan) is explained as a temporary under_command ('would revert', kirby1:5385). C_IIICORPS part_of C_9DIV (wig11:97) is a reversed record ('made up from'); applied swapped it only restates the Dec-1941 parent. J_42INF part_of J_TKBN5 (kirby1:4882, 'spearhead' column) is left DIRECTION SUSPECT (ambiguous).
- Remaining 8 Feb conflicts have no dated source in the landed facts (the 'what' column says so); several are internal duplicates of the reconstruction (Bahawalpur, 4/19 Hyderabad, ISF units).

## 5. Units with weak data (Japanese first)

Criteria: fewer than 5 mentions, no establishment strength, no commander row, no reported strength; listed when 3+ apply or fewer than 3 mentions. 70 of 113 Japanese units.

| unit | name | flags |
|---|---|---|
| `J_124INF` | 124th Infantry Regiment (Borneo) | 0 mentions; no strength; no reported strength |
| `J_12TRANS` | 12th Transport Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_14ENG` | 14th Independent Engineer Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_14TK` | 14th Tank Regiment (light) | 0 mentions; no commander |
| `J_15CAV` | 15th Cavalry Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_18RECON` | 18th Division 22nd Cavalry / Reconnaissance Battalion | 0 mentions; no strength; no commander; no reported strength |
| `J_20ENG` | 20th Independent Engineer Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_2HVYART` | 2nd Independent Heavy Artillery | 0 mentions; no strength; no commander; no reported strength |
| `J_2TK` | 2nd Tank Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_3GDS` | 3rd Guards Infantry Regiment | 0 mentions; no strength; no reported strength |
| `J_4ENG` | 4th Independent Engineer Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_5FTRANS` | 5th Field Transport Unit (8 ind MT bns 35, 42, 45, 55, 57, 5 | 0 mentions; no strength; no commander; no reported strength |
| `J_5INDENG` | 5th Independent Engineer Company/Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_5RLY` | 5th Railway Regiment (less one bn) | 0 mentions; no strength; no commander; no reported strength |
| `J_5TRANS` | 5th Transport Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_9RLY` | 9th Railway Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_ARMYHQ` | 25th Army Headquarters (staff) | 0 mentions; no strength; no commander; no reported strength |
| `J_GDSART` | Guards Artillery (Field Artillery) Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_GDSINFGP` | Guards Infantry Group Headquarters | 0 mentions; no strength; no reported strength |
| `J_GDSRECON` | Guards Reconnaissance Regiment | 0 mentions; no strength; no commander; no reported strength |
| `J_III_114` | III/114th Battalion | 0 mentions; no commander |
| `J_STRAITSBOAT` | Strait of Malacca Boat Column | 0 mentions; no strength; no commander; no reported strength |
| `J_YOK2SNLF` | Yokosuka 2nd Special Naval Landing Force (naval infantry) | 0 mentions; no strength; no commander; no reported strength |
| `J_12ENG` | 12th Engineer Regiment | 1 mentions; no strength; no commander; no reported strength |
| `J_14HVYMORT` | 14th Independent Heavy Mortar Battalion (獨立臼砲第十四大隊) | 1 mentions; no commander |
| `J_16ARMY` | Japanese 16th Army | 1 mentions; no strength; no commander; no reported strength |
| `J_18MTNART` | 18th Mountain Artillery Regiment | 1 mentions; no strength; no commander; no reported strength |
| `J_1AIRBDE` | 1st Air Brigade | 1 mentions; no strength; no commander; no reported strength |
| `J_33DIV` | Japanese 33rd Division | 1 mentions; no strength; no commander; no reported strength |
| `J_38DIV` | Japanese 38th Division | 1 mentions; no strength; no commander; no reported strength |
| `J_3HFA` | 3rd Heavy Field Artillery Regiment | 1 mentions; no strength; no commander; no reported strength |
| `J_ATKCOY` | Independent anti-tank companies/units (numbered) | 1 mentions; no strength; no commander; no reported strength |
| `J_BALLOON1` | 1st Balloon Company (気球第一中隊), artillery observation | 1 mentions; no strength; no commander; no reported strength |
| `J_18HFA` | 18th Heavy Field Artillery Regiment | 2 mentions; no strength; no commander; no reported strength |
| `J_21HFA` | 21st Heavy Field Artillery Battalion | 2 mentions; no strength; no commander; no reported strength |
| `J_26ENG` | 26th Independent Engineer Regiment | 2 mentions; no strength; no commander; no reported strength |
| `J_3MTNART` | 3rd Independent Mountain Artillery Regiment | 2 mentions; no strength; no commander; no reported strength |
| `J_GDSENG` | Guards Engineer Regiment | 2 mentions; no strength; no commander; no reported strength |
| `J_GDSTRANS` | Guards Transport Regiment | 2 mentions; no strength; no commander; no reported strength |
| `J_I_4GDS` | I/4th Guards Battalion | 2 mentions; no commander |
| `J_21CAV` | 21st Cavalry Regiment (6th Division) | 3 mentions; no strength; no commander; no reported strength |
| `J_23ENG` | 23rd Independent Engineer Regiment | 3 mentions; no strength; no commander; no reported strength |
| `J_55DIV` | Japanese 55th Division | 3 mentions; no strength; no commander; no reported strength |
| `J_5FA` | 5th Field Artillery Regiment | 3 mentions; no strength; no commander; no reported strength |
| `J_GUNINF` | Infantry gun battalion / unit (regimental gun units) | 3 mentions; no strength; no commander; no reported strength |

Commonwealth battalion/regiment-level units never named in the landed batches (7): `C_2SSVFBDE`, `C_NORFOLKS`, `C_9NF`, `C_118FD`, `C_148FD`, `C_2HAA`, `C_1AAIA`

Known data gaps: Japanese battalions below regiment are not separate units (only the III/11, III/4 Gds, I/II/III 4 Gds ids of the prototype); Japanese tank-regiment company numbers, Guards Division regiment commanders other than Kirby's names, and all brigade/regiment strengths after 8 Dec are not in the sources read; Japanese engineer, bridging, mortar, anti-tank and L-of-C units are lumped (J_BRIDGE, J_MORTAR, J_ATKCOY, J_LOCTPS) because JM-54 numbers them only in tabulations.


## 7. Japanese side (round 3: JM-107, the Navy's account)

113 Japanese units: 92 Army/Air, 21 naval (type `naval`: Southern Force, Malay Force = Southern Expeditionary Fleet, Escort Group and its 1st/2nd Escort Units and Main Force, 22nd Air Flotilla and its Genzan/Mihoro/Kanoya air groups, 12th Seaplane Tender Div, 4th Carrier Div, 9th/11th Base Forces, Submarine Force, Minelaying Unit, Borneo Base Force + Yokosuka 2nd SNLF). Destroyer, submarine, minesweeper and subchaser divisions are folded into the naval formation they served under in the first chart that names them (conf l: they moved between formations over the charts); individual ships and anonymous transports are `nonunit`. Naval units carry commanders from the charts (commanders_seed.py) but no strengths.

JM-107 name coverage: 67.9% resolved, 29.9% not a unit (ships), 0.0% unresolved (was 7.7% / 28.9% / 58.5% before the naval ids).

Army/Air units with: a commander row 23/92; an establishment or reported strength 29/92; landing data in `landings.csv` 9 units (14 rows: `J_15ARMY`, `J_18DIV`, `J_23BDE`, `J_25ARMY`, `J_35BDE`, `J_3AIR`, `J_42INF`, `J_5DIV`, `J_UNODET`). `landings.csv` columns: unit_id, convoy, embark_date, land_date, landing_place, src (jm107 sentence numbers), conf, embark_place, escort, note. JM-107 itemises the convoy loads only for 8 Dec (5th Div at Singora and Patani/Thepha, Takumi Det/23 Bde at Kota Bharu, Uno Det in Thailand) and the 18th Div follow-ups (2 bns for the suspended Kuantan landing, Operation S aborted, main body at Singora 22 Jan, Endau 26 Jan only air units/supplies); the Phase II and the 43-transport 8 Jan convoys are recorded at 25th Army level (contents not itemised), and the Guards Division landing is not in jmb01/jmb02.

Still weak (Army/Air; 62 units, list in section 5): most have no JM-107 mention at all (engineer, transport, artillery, tank regiments, 55th/56th/38th Div, Guards support units); commanders are known only for the units in Kirby/Prasad App.15 and JM-54 detachments; no Japanese unit has a reported strength after 8 Dec except the JM-54 detachment figures. Landing places for 55th/56th Inf, Guards regiments and the 21st/41st/11th Inf come from JM-54/Kirby (timeline notes), not from landings.csv.

## 6. Files

units.csv (extended), aliases.csv, oob_timeline.csv, commanders.csv, strength_timeline.csv, landings.csv (round 3); side files: oob_conflicts.csv, oob_unresolved.csv (dated `oob` records whose u or par does not resolve), strength_unresolved.csv, commanders_skipped.txt, units_parent_fixes.txt, round_log.csv.
