# 25th Army OOB (16 Nov 1941, 別冊第四) → units.csv mapping and proposals

Source: `oob_25army.csv` (jacar:C14060009300@0476-0494). Bracketed names in the source are the mobilising
authority (編成担任, note at frame 477), not the parent in the field. No separate "25th Army OOB proposals" backlog was
found under units/ or docs/ (grep for "OOB proposal"/"proposals" hit only the rule ledger); this list is standalone.
Applied 2026-12-19 (user accepted): see docs/review/2026-12-19-oob-check.md for what changed and what stays open.

## Maps to existing ids
| OOB row | id | note |
|---|---|---|
| 第二十五軍司令官 / 司令部 | J_25ARMY / J_ARMYHQ | cdr Lt-Gen Yamashita (frame 478) |
| 近衛師団 / 第五師団 / 第十八師団 | J_IGD / J_5DIV / J_18DIV | |
| 第五十六師団 (pencil, 大陸命574, 27 Nov) | J_56DIV | confirms 56 Div in 25 Army OOB from 27 Nov 1941 |
| 獨立速射砲第一大隊 | J_1ATKBN | |
| 獨立速射砲 1,2,4,5,6,7,11,12 中隊 | J_ATKCOY | 8 independent AT coys (excl. the bn); propose est. note "8 coys" |
| 第三戦車団 + 戦車1/2/6/14聯隊 | J_3TKGP, J_1TK, J_2TK, J_6TK, J_14TK | 14 Tk Regt mobilised by 23rd Army (S. China) |
| 獨立山砲兵第三聯隊 | J_3MTNART | |
| 野戦重砲兵第三聯隊 / 第十八聯隊 / 第二十一大隊 | J_3HFA / J_18HFA / J_21HFA | 21 is a bn: matches echelon |
| 迫撃第三・第五大隊 | J_MORTAR | units.csv note names 5th and 16th; OOB has **3rd and 5th** → check the note |
| 獨立臼砲第十四大隊 | — | propose J_14HVYMORT (bn, parent J_ARMYART) |
| 第十七野戦防空隊 (+ 野高33,34,35,51大隊; 獨野高21,26,35中隊) | J_ARMYAD | propose J_17FAD as id (or alias of J_ARMYAD) |
| 獨立工兵第四・第十五・第二十三聯隊 | J_4ENG, J_15ENG, J_23ENG | |
| 獨立工兵第五中隊(重渡河) | J_5INDENG | |
| 架橋材料21,22,27中隊; 渡河材料10,15中隊; 6師団21渡河材料中隊 | J_BRIDGE / J_ARMYXING | 6 coys |
| 第二十五軍鐵道隊 → 第二鐵道隊 (鉄道5,9聯隊, 1鉄道材料廠, 停車場司令部102,161, 特設鉄道隊4,5) | J_2RLY, J_9RLY | propose J_5RLY (regt less 1 bn) under J_2RLY; re-parent J_9RLY to J_2RLY |
| 第二十五軍通信隊 (電信第一聯隊 etc.) | J_25SIG | |
| 直属兵站部隊 | J_LOCTPS | see below |

## Not in units.csv — proposed new ids
- J_BALLOON1 (1st Balloon Coy, coy, J_ARMYART) — artillery observation.
- J_2KEMPEI (2nd Field MP Unit, det, J_25ARMY).
- J_5FTRANS (5th Field Transport Unit, grp, J_LOCTPS): 8 indep MT bns (35,42,45,55,57,59,60,61), 11 indep MT coys, 28 MT Regt. Key for the supply model: ~8 bns + 11 coys + 1 regt of trucks.
- J_15FDUTY (15th Field Duty Unit, grp, J_LOCTPS): land duty 73-75, 77-79 coys; water duty 38, 59 coys.
- J_LOC_SECTORS (L of C sector units 41, 47, 58, 78, grp, J_LOCTPS).
- J_16LOCMED (16 L of C Medical Unit + hospitals 68, 93, 94, 104, 106, 107; 15 Patient Transport Unit) — 6 hospitals.
- J_ROADS (20, 33, 34 Field Road Units; 1-2 hand-push light railway units; 11 Field Survey Unit; well-boring 7, 10, 15 coys).
- Depots: 23 Field Ordnance, 23 Field MT, 23 Field Freight depots; 12 L of C Vet Hospital; 18 Horse Epidemic Depot; 12 and 24 Epidemic Prevention and Water Supply units — aliases under J_LOCTPS rather than ids.
- J_21CAV / J_15CAV / J_GUNINF / J_2HVYART / J_14ENG / J_20ENG / J_26ENG are **not** in this OOB (independent engineer regiments here are only 4, 15, 23). They may have come later or be divisional; flag for check.

## Uncertain
- 18th Div row: the pencil note (27 Nov, 大陸命574) may govern the 56th Div insertion rather than the 18th; both are in 25 Army by 27 Nov.
- 野戦高射砲第三十三大隊 appears in the main list and again in 附表第二, where 高射砲第三十三聯隊 is struck out and replaced by 野高51大隊; the bracket alignment there is uncertain.
- Air units are not in this volume: Southern Army air is 別冊第五 (C14060009400, frame 496 on), not read.
