# Cross-check: JACAR 25th Army OOB against units/units.csv and oob_timeline.csv (side J)

**Compared:**
- `oob_25army.csv`: 208 rows from 別表第一 (戦闘序列), 別表第二 (軍隊区分) and the manuscript tables 表第四, 表第一 and 表第六.
- `units/units.csv`: 108 J_ rows, as of this session.

**Nothing in `units/` was edited.** Proposed edits are in `oob_proposed_changes.csv`: 92 rows, with 72 changes to existing ids and 20 new ids.

## 1. Headline agreement
| Item | units.csv | JACAR | Verdict |
|---|---|---|---|
| 25 Army total | 125,408 (Kirby App.15) | 125,408 (表第四 計) | **Exact match.** Kirby's figure evidently comes from this table or the same source |
| 5 Div | 15,342; 1,008 vehicles | 15,342; 991 vehicles (表第六) | Men match. Vehicles differ by 17 |
| Guards Div | 12,649; 914 vehicles | 12,649; 898 vehicles (表第六) | Men match. Vehicles differ by 16 |
| 18 Div | 22,206; 5,707 horses | 22,206; 5,707 horses | Exact match |
| Inf regt strength (5 Div / Guards) | 2,600 | 2,600 | Match |
| Inf regt strength (18 Div) | 3,525 | 3,525 | Match |
| A/B split | 88,689 + 36,719 | 92,403 + 33,005 | **Different split, same total.** Kirby's "B" (36,719) is 3,714 larger than 表第一 (33,005). Kirby probably moved some army troops (e.g. railway or labour units) into B. J_LOCTPS should note both |

## 2. Units present in units.csv that need a note or check
- **J_14TK:** the units.csv note says "with the Guards Division from Feb 1942". In 別表第二 the 14th Tank Regt is **attached to the Guards from the start** (pre-war task organisation), along with the 1st AT Bn.
- **J_1TK, J_6TK, J_2TK:**
  - 1st and 6th: attached to 5 Div, landing echelon 1. The 1st Tank Regt lands at Singora, less a light tank company that lands at Pattani.
  - 2nd: echelon 2 (≈X+8).
- **Tank strength:** the table gives men and vehicles, not tank numbers.
  - Regiments 1, 2 and 6: 649 men and 95 vehicles each. 14th: 443 men and 48 vehicles.
  - So the existing est_tanks (57/57/45) are not contradicted, and the 14th is confirmed as the smaller (light) regiment.
- **J_3TKGP:** est_men is missing; JACAR gives 3,622. The group also had engineer (671), signal (139), maintenance (172) and trains (184) units that units.csv lacks.
- **J_ATKCOY, J_BRIDGE, J_MORTAR, J_ARMYAD:** each is a single placeholder id. JACAR names the members:
  - AT companies 1, 2, 4, 5, 6, 7, 11, 12.
  - Bridging companies 21, 22, 27; river-crossing companies 10, 15 and 6D-21.
  - Mortar: 14th Bn only.
  - AD: 17 AD HQ, AA Bns 51 (甲), 33, 34, 35 (乙), and Ind AA Coys 21, 26, 35.
  - Strengths are proposed for each placeholder. Splitting them is optional, since 20 new ids are already proposed.
- **J_15ENG / J_23ENG / J_4ENG:** types 甲/戊/甲 and their pre-war attachments are given. Echelons:
  - 15th and 23rd: 5 Div, echelon 3.
  - 4th: 18 Div, echelon 3.
  - Two companies of the 23rd are in the 2nd Landing Group.
- **J_14ENG and J_26ENG are not in the 25 Army 戦闘序列.** They appear only in 第二揚陸団 (2nd Landing Group), the shipping-engineer force: 「第二揚陸団(独立工兵第十一聯隊及同第十四聯隊の各一中隊欠)」 and 「独立工兵第二十六聯隊(一中隊欠)」. Their parent should be a landing-group id, not J_25ARMY.
- **J_20ENG:** there is no 20th Independent Engineer unit in the 戦闘序列. The Guards had 第二十野戦道路隊 (20th Field Road Unit) attached. units.csv cites Kirby App.25; this may be a later attachment or a confusion. Flagged, low confidence.
- **J_21CAV, J_15CAV, J_2HVYART, J_GUNINF:** none is in the Nov 1941 戦闘序列. They may be later reinforcements (JM-54, Jan 1942). The timeline already dates J_21CAV to 31 Jan, so there is no conflict. These should get a "not in initial OOB" note.
- **J_18RECON:** this is 騎兵第二十二大隊 (22nd Cavalry Battalion), about 452 men and 429 horses (reading uncertain). The plan's Pattani landing list includes "22BK(−車輌)", which would put an 18 Div cavalry battalion with 5 Div on X-day. Treat this with caution; it may be a misprint.
- **J_2RLY ("2 Rly Unit"):** most likely 第二鉄道監部 (2nd Railway Inspectorate, 66 men), the railway HQ for the 5th and 9th Railway Regts, the materiel depot and the two special railway units. The 5th Railway Regiment (2,354) is missing from units.csv.
- **J_9RLY:** listed as 「鉄道第九聯隊(一大及材料廠一部欠)」, less one battalion and part of its materiel depot. Consistent with 別表第二: 「欠如部隊 大隊長の指揮する約七〇〇名及材料廠主力」.
- **J_25SIG:** the JACAR signals group is 2,994 men, of which the 1st Telegraph Regt is 2,365. Consider a J_1TELREGT child id.
- **J_56INF / J_55INF / J_23BDE:** the parents (J_23BDE under J_18DIV) are consistent. JACAR defines the **Takumi Det** as 23 Bde HQ, 56i and supports (no 55i). The 55i followed with the 18 Div main body; units.csv has it landing at Kota Bharu on 28 Dec, which reflects later events, not the plan.
- **J_124INF / J_35BDE (Kawaguchi):** listed as 欠如 (detached) from the 18 Div task organisation, consistent with "not in Malaya".
- **J_3GDS:** 2,600 men (表第六), with no est_men in units.csv.
- **J_21BDE / J_21INF:** planned for landing echelon 3. Historically 21i reached Singora on 8 Jan, consistent with that.

## 3. Units in JACAR not in units.csv (new ids proposed)
- **Railway:** 5th Railway Regt; 1st Railway Materiel Depot; 4th and 5th Special Railway Units (2,760 men each); 102nd and 161st Station HQs.
- **Air defence:** 17th Field AD HQ; AA Bns 51/33/34/35; Ind AA Coys.
- **Artillery:** 14th Ind Mortar Bn; 1st Balloon Coy.
- **Other combat units:** 3rd and 5th Pursuit Bns (追撃大隊; 936 men and 429 horses each). The type is uncertain; likely horsed or mounted mobile infantry.
- **Police:** 2nd Field Kempeitai (416).
- **3rd Tank Group support units.**
- **Task forces and shipping:** Takumi Det (as a task-force id); 2nd Landing Group and Shipping AA Regts. These are not part of the 125,408; the margin note 「船舶 約一万」 suggests about 10,000 shipping troops.
- **Not proposed, too granular:** the 28th Motor Regt, the 8 independent motor battalions, 12 independent motor companies, LoC area units, labour and medical companies, and depots. They are all in `oob_25army.csv`; J_LOCTPS can stay their aggregate.

## 4. Readings needing caution
- **AT companies:** seven read as 145 men and 16 vehicles each. The 6th Coy's column (Takumi Det) is corrected to 241 [?], with its vehicle cell struck; the group's 77 horses probably belong to it, i.e. a horse-drawn company. The subtotals (1,256 / 112) check only with this reading.
- **AA:** the type-乙 battalions (522 men and 28 vehicles each) and the 甲 battalion (667 / 93 [?]) are assigned by column order: HQ, 34, 35, 51, coys 21, 26, 35, then 33. The column headers are partly compressed, so the 甲/乙 assignment is by size: the 甲 battalion should be larger.
- **Railway materiel depot:** written 一五八, read as 1,058 because that makes the group total 15,265 exactly.
- **Radio platoon 80:** read 三七; taken as 32 to fit the signals total.
- **Bridging and river-crossing companies:** the subtotal (2,573) is 20 short of my readings (2,593).
- **The pencilled HQ/division subtotal "(50,277)"** against an arithmetic total of 50,777: either a misreading or a scribal error. The division figures are confirmed independently by 表第六.

## 5. Timeline rows (oob_timeline.csv): suggested additions, not applied
Dated 1941-12-08, rel = attached, source C14110547100 別表第二, conf h:
- J_14TK → J_IGD
- J_1ATKBN → J_IGD
- J_1TK → J_5DIV
- J_6TK → J_5DIV
- J_2TK → J_5DIV (from ≈X+8)
- J_15ENG → J_5DIV
- J_23ENG → J_5DIV
- J_3HFA → J_5DIV
- J_18HFA → J_5DIV
- J_4ENG → J_18DIV
- J_21HFA → J_18DIV

Some of these conflict with JM-54 attachments dated 31 Jan 1942. That is expected: the plan's attachments were reshuffled during the campaign. The timeline should keep both, with dates.
