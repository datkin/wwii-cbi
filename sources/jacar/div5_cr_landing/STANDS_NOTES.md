# Proposed changes to `analysis/stands/stands.csv` from the 5th Division landing combat report (JACAR C14110567800 to C14110569500)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.25); see
`analysis/stands/CHANGELOG_jacar_div5_cr_landing.md` for every change, the options chosen and the proposals not applied (the Sadao
candidate is deferred to the div5_cr_north pass). The text below is the proposal as written.

These are proposals only. `stands.csv`, `units/` and `docs/` have **not** been edited.

- **Citations:** `jacar:<ref>@<frame>`.
- **Times:** Malaya time, with Tokyo (as written) in brackets.
- **Format:** each item gives **field: current → proposed** and the evidence.
- **Priority:** **A** = a fix to a number or time; **B** = a note, unit or alternative figure; **C** = a new stand candidate.

**Scope caveat.** The report runs from 25 Nov to **8 Dec 1941, 20:00 Tokyo**. It records **no contact with British troops**. Its value for
the stands is therefore:
- the composition and starting strength of the Japanese units that fought S03-S08;
- the timing of the Andō axis (S05);
- one intelligence report of a British column at Sadao on 8 Dec.

## S05 Krohcol: position short of the Ledge (Patani road)

**`att_tanks` (B)**
- Current: "light tanks (2 coys light tanks per wig08:357)".
- Proposed: add "**J: one company of 1 Tank Regt with the Andō Det, 73 men, 10 light tanks (embarkation table)** (jacar:C14110568700@0089;
  jacar:C14110568800@0109)".
- Put the conflict in `alt_ja`: "J landing tables give 1 coy / 10 light tanks with Andō vs Wigmore 2 coys". A second company may have
  joined later; this report does not say.

**`att_arty_note` (B)**
- Proposed: add "**J: III/5 FA less one battery (258 men, 20 vehicles embarked) + 5th Indep QF (AT) Gun Coy** with Andō Det
  (jacar:C14110568700@0089; jacar:C14110568800@0109)".
- This fits Wigmore's "1 field battery" in action, since a battalion less one battery is two batteries.

**`att_men_lo/hi` (B)**
- Current: 2600 / 2600.
- Keep 2600 as the 42i figure.
- Add to `notes`: "42i embarked **2,703** men and lost 18 killed and 37 wounded at Patani on 8 Dec (jacar:C14110568700@0089;
  jacar:C14110569500@0228), so about 2,650 on 9 Dec."
- Add: "the whole **Andō Det ground element was ~4,000** (5D part 3,539 + attached 474, excluding air units) (jacar:C14110568700@0091)."
- If `att_men_hi` should count the detachment rather than the regiment, raise it to **~3,500-4,000**. Leave this to the coordinator.

**`notes` (B)**
- Add the Andō timeline:
  - "Andō Det landed N of Patani and Tepha **03:00 8 Dec (04:30 Tokyo)**.
  - It fought Thai troops from 05:10 (06:40) and disarmed an infantry regiment and the police.
  - Patani airfield was taken 12:30 (14:00) and Tepha 17:30 (19:00).
  - Barges could beach only at high tide.
  - The **first raiding party left Patani 16:30 (18:00) 8 Dec for the Bannang Sata ferry on the Betong road**, and the main body was to
    leave before dawn 9 Dec (jacar:C14110568300@0062; jacar:C14110568300@0066-0067)."
- This puts the Japanese head on the Betong road about 40 h before the stand's start (10 Dec 09:00). That is consistent with Kirby.
- The plan told Andō to send a party ahead "at once to hold the communications north of Betong" (jacar:C14110568800@0116).

**`alt_ja` (B)**
- Add "J plan: air reconnaissance and bombing targets were 'enemy forces moving north on the Patani-Betong road' (jacar:C14110569000@0145).
  The Japanese expected a British advance on this axis."

**`sources` (B)**
- Add jacar:C14110568300@0062; jacar:C14110568300@0066-0067; jacar:C14110568700@0089; jacar:C14110569500@0228.

## S03 Changlun-Asun / S04 Jitra (B, context only)

**`notes` (S03)**
- Add "Saeki force (5 Recon less 3rd Coy) embarked **354 men, 14 vehicles, 8 armoured cars**; it landed with a mountain-gun platoon and an
  engineer platoon (jacar:C14110568700@0093; jacar:C14110568800@0107)."
- With 3/1 Tk and a field battery attached later, this gives the Jitra figure of 581 (already in S03).
- 5 Recon's losses before contact with the British were 2 wounded (jacar:C14110569500@0228).

**`alt_ja` (S03/S04)**
- Add the report's own lesson: "**Thai resistance on 8 Dec cost time, let the British cross into southern Thailand and frustrated the plan
  to cross the frontier at one bound into Kedah**" (jacar:C14110568500@0078).
- This is the Japanese view of why there was a frontier fight at all.

## S06 / S07 (no change)

Nothing in this report. The order of battle confirms only that 9 Bde was 11i (less II Bn) and 41i (less I Bn) at the landing
(jacar:C14110568800@0107).

## S08 Grik road (B)

**`notes`**
- Add "42i was the whole Andō Det infantry: 3 battalions, about 2,700 embarked (jacar:C14110568700@0089)."
- 27th Bridging Materiel Coy (250 men, 100 boats) was with the detachment from the landing (jacar:C14110568700@0089). This is relevant to
  Perak River crossings on this axis.

## New stand candidate (C)

**C-new: Sadao / frontier road, 8-9 Dec 1941**
- Evidence:
  - "Intelligence: an enemy mechanised unit with armoured cars passed Sadao at about noon 8 Dec moving north." The Kawamura force was
    ordered to "drive for Hat Yai and destroy the enemy coming north from Sadao" (jacar:C14110568300@0064; jacar:C14110568400@0073).
  - Saeki's head was 7 km south of Hat Yai at 16:30 (18:00) 8 Dec, aiming to reach 「クアンロン」, 25 km north of Sadao, that night
    (jacar:C14110568300@0065).
- Candidate stand: the first contact between the British forward columns in Thailand and the Saeki/Kawamura advance, about Sadao,
  night 8/9 and 9 Dec.
- Needs Kirby, JM-54 and the 5 Div northern report (`../div5_cr_north/`) for the action itself. **This source has no contact.**
- Time of the British column as reported: ~10:30 Malaya (12:00 Tokyo).

## Strength rows for `units/strength_manual.csv`

All rows are **planned embarkation figures** (Nov 1941), dated to the landing, with `kind` reported and `basis` stated.

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_42INF | 1941-12-08 | jacar:C14110568700@0089 | add | 2703 | reported | stated | m | embarkation table (Andō side), 44 vehicles; less 18 k 37 w at Patani 8 Dec (jacar:C14110569500@0228) | 歩兵第四十二聯隊 |
| J_41INF | 1941-12-08 | jacar:C14110568700@0093 | add | 2621 | reported | stated | m | embarkation table, 50 vehicles; 13 k (3 offrs) at Singora 8 Dec; 3,4 Coys + half 1 MG Coy to Army HQ 8 Dec (jacar:C14110568300@0070) | 歩兵第四十一聯隊 |
| J_11INF | 1941-12-08 | jacar:C14110568700@0093 | add | 2464 | reported | stated | m | embarkation table, 50 vehicles; incl. III Bn (less 1 coy) 472 = Ichikawa Det | 歩兵第十一聯隊 |
| J_III_11 | 1941-12-08 | jacar:C14110568700@0093 | add | 472 | reported | stated | m | III/11 less 8,9 Coys and part MG coy in Atsutasan Maru; Ichikawa Det planned ~1,000[?] with attachments (jacar:C14110568800@0115) | 第三大隊 |
| J_5RECON | 1941-12-08 | jacar:C14110568700@0093 | add | 354 | reported | stated | m | 5 Recon less 3 Coy; 14 vehicles + 8 armoured cars; 3 Coy (33 men) with Andō | 搜索第五聯隊(第三中隊欠) |
| J_1TK | 1941-12-08 | jacar:C14110568700@0093 | add | 450 | reported | stated | m | 1 Tk Regt less 1 coy, 40 tanks (main body); + 1 coy 73 men 10 light tanks with Andō (jacar:C14110568700@0089) | 戰車第一聯隊(一中隊欠) |
| J_5DIV | 1941-12-08 | jacar:C14110568700@0095 | add | 8180 | reported | stated | m | 5D units in main-body first flight, 300 vehicles; plus Andō side 5D part 3,539; 2nd flight 1,070 men + 500 veh (jacar:C14110568700@0083) | 第五師團 |
| J_5DIV | 1941-12-08 | jacar:C14110569500@0228 | add | | after_loss | stated | h | losses 25 Nov-8 Dec: 33 k, 45 w, 14 died of disease, 1 missing (all vs Thai forces or on voyage) | 第五師團 |

## For the user

- **This item ends on the evening of the landing day.** It is the planning and landing record, not a battle report against the British.
  The Krohcol, Changlun, Jitra and Sadao actions are not in it.
- The strongest new data are:
  1. The 5th Division's own casualty table for the landing: 33 killed and 45 wounded, all against Thais.
  2. Complete embarkation strengths by unit and ship.
  3. Landing and unloading times against the plan, in heavy surf.
- The British "mechanised column at Sadao at noon 8 Dec" is a Japanese intelligence report. Check it against Kirby before using it as a
  stand.
