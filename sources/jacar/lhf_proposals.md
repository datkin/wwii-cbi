# Low-hanging-fruit pass, 2026-12-19: proposals for units/, analysis/, docs/ (applied 2026-12-19: see docs/review/2026-12-19-oob-check.md)

## OOB (from sa_oob_1941nov/oob_25army.csv; detail in sa_oob_1941nov/proposals_oob.md)
- 25th Army OOB of 16 Nov 1941 (jacar:C14060009300@0478-0481): Gds, 5, 18 Divs (+56 Div by IGHQ order 574, 27 Nov, pencil);
  1 Ind AT Bn + 8 Ind AT coys; 3 Tank Gp (1, 2, 6, 14 Tk Regts); 3 Ind Mtn Arty; 3 and 18 Fd Hvy Arty Regts, 21 Fd Hvy Arty Bn;
  14 Ind Hvy Mortar Bn; 3 and 5 Mortar Bns; 17 Fd Air Defence Unit (AA bns 33, 34, 35, 51; ind AA coys 21, 26, 35); 1 Balloon Coy;
  Ind Eng Regts 4, 15, 23 + 5 Ind Eng Coy (heavy crossing); 6 bridging/crossing materiel coys; 2 Rly Unit (5, 9 Rly Regts);
  25 Army Sig Unit (1 Telegraph Regt); 2 Field MP; L of C incl. 5 Field Transport Unit (8 ind MT bns, 11 ind MT coys, 28 MT Regt).
- Check units.csv: J_MORTAR names "5th, 16th" — OOB has 3rd and 5th; J_14ENG, J_20ENG, J_26ENG, J_21CAV, J_15CAV, J_2HVYART are
  not in this OOB (later attachments or divisional?).

## Strength (from 11inf_3coy_1942/strength_series.csv)
- 3 Coy 11th Inf, present (company commander and below): 127-128 (Wusong, early Nov) → 112 embarked (15 Nov) → **85 present /
  145 roll on 25 Dec** (37 in hospital, coy cdr wounded; HQ 13 + 2 platoons of 36) → 67 landed Melintang 1 Jan → 91 (7 Jan) →
  79-87 through Jan → 82 (8 Feb) → 60 (12 Feb, Hill 130) → 52 (15 Feb) → 66 (28 Feb).
- Proposed for strength_manual.csv: J_III_11 sibling coy anchor (3/I/11): 1941-12-25 present 85, roll 145 (jacar:C14110584100@1289).
  Suggests a 5 Div rifle coy at ~59 % of roll after the northern campaign (Jitra to Perak).

## Logistics (from mt42_1coy_1942jan_feb/transport_daily.csv)
- Fuel norm: **0.26 L per vehicle-km** (26 L/100 km), replacing the 2.6 figure in the rule ledger R-SUP-1 / logistics evidence.
- Lift: **1.5 t per truck per trip** (14 of 14 blocks 1.5 t/truck except 6 Jan at 2.5 t); one round trip a day of ~250-280 km
  (Sungei Patani ↔ Taiping) on paved roads; 193.5 t in 123 truck-days over 14 working days for one platoon (5-12 trucks, ~9 avg).
- Suggested parameter: a rear-area MT company platoon of ~10 trucks moves ~15 t a day over ~140 km one way on good roads.
