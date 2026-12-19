# Stands table: changes from the 5th Division combat report, Singapore island (2026-12-19, stands v0.29)

Applies the proposals in `sources/jacar/div5_cr_singapore/STANDS_NOTES.md` (JACAR C14110574200 to C14110575400, 5th Division
『新嘉坡攻略作戰戰鬪詳報』, 2 - 15 Feb 1942, frames 1018-1261) to `stands.csv`, and annotates the report's casualty table in
`units/strength_manual.csv`. Not committed. The pass starts from v0.28 (`CHANGELOG_jacar_div5_cr_south.md`).

**Conventions.**
- **Citation.** `jacar:<ref>@<frame>`. Every citation used in a changed field was appended to that stand's `sources`, with no duplicates
  (`jacar:C14110761700@0973`, the 25th Army loss table, was already in S34's `sources` and was added to S45's). Where the transcript
  groups several frames under one heading with no inner frame marker, the cited range is that group (e.g. `@1135-1139`, `@1166-1169`),
  not a guessed single frame.
- **Times.** Malaya time, with the report's Tokyo time in brackets ("T"). Malaya = Tokyo − 1:30 (`TOKYO_TIME_AUDIT.md`). No `start`,
  `end` or `duration_h` changed.
- **Japanese against Commonwealth.** Where the report differs from Kirby, the diaries or the 25th Army summary, the existing value stays and
  the J value goes into `alt_ja` (S34 artillery opening and losses, S35 'tanks', S37 Pengsiang bridge, S38 start, S40 counter-attacks,
  S45 13-15 Feb).
- **Editing.** "Add" proposals were appended with "; ". Nothing was removed or rewritten in place. Six `att_units` values were extended
  (S34, S35, S37, S38, S40, S45). `stands.csv` was edited with the csv module (QUOTE_MINIMAL, `\n`); an unchanged file round-trips
  byte-identically (checked first). The text is ASCII ("Ando", "Omoto", "Pt 138" for △138, "[?]" kept from the transcript).
- **Outcome.** No proposal touched `outcome`, and none changed. One finding sits badly with an `outcome_note` (S45 'still held at
  surrender', section 3, item 4).
- **Unit ids.** No unit id was created or renamed. Ids added to stands: S34 J_42INF, J_11INF; S35 J_21INF, J_42INF, J_11INF; S37
  J_SUGIURA, J_21INF, J_42INF, J_9BDE, J_11INF; S38 J_SUGIURA, J_21INF, J_42INF, J_1TK; S40 J_SUGIURA, J_42INF, J_21INF, J_1TK, J_9BDE,
  J_11INF; S45 J_9BDE, J_11INF, J_41INF, J_SUGIURA, J_42INF, J_21INF, J_1TK, J_6TK, J_5FA, J_3HFA; all exist in `units/units.csv`. Not used: **J_21BDE** (exists; `units.csv` defines J_SUGIURA as "21st Bde ... HQ + units", and
  S33, S48, S54 already use J_SUGIURA, so both would count 21 Bde twice) and **J_3TKGP** (exists; it is the parent of J_1TK and J_6TK,
  which are listed where the report places them, so adding the group too would count the tanks twice).
- **Evidence.** Every number applied was checked in `transcript.md` at the cited frame: 1091-1099 (task organisation, first-wave sketch,
  Y-hour), 1124 (enemy estimate), 1130-1134 (feints, fire plan, landings), 1135-1139, 1145-1146 (9 Feb, Tengah), 1149-1151 (10 Feb
  Pengsiang), 1152-1159, 1166-1170 (Order 376, Bukit Panjang), 1170-1174, 1176-1181 (11 Feb), 1183-1193 (12 Feb, Order 381), 1198-1201,
  1210-1221 (13-15 Feb, Orders 384 and 386), 1227-1229 (envoys, cease-fire), 1257 and 1260 (Tables 1 and 4). The Table 1 row and column
  sums were recomputed (547 KIA = 29 + 518; 564 dead; 1,272 wounded = 66 + 1,206; 6 missing; every unit column adds up).

**Options chosen.**
- **Corrections to the proposal text, from the transcript.**
  - S40: the ~400 counter-attack with tanks was on the **Ichikawa Bn (III/11, Kawamura) front**, repelled by 07:30 (09:00 T), not on
    42 Inf; the ~700 with tanks came near the golf course after Hill 130 and Hill 120 were taken in the night (front not stated, probably
    Kawamura, as in the 11 Inf 3 Coy diary already in `outcome_note`) (frame 1185). So **J_9BDE;J_11INF were added to S40** with the
    Sugiura units.
  - S40: Marutani on the heights S of the race course is at frame 1183 (not 1185); Sugiura HQ at the race course ~10:30 (12:00 T) is in the
    12 Feb narrative, frames 1191-1193; the 11 Feb artillery and mortar fire that stalled 42 Inf begins at 1172-1173 and "night fell" is 1174.
  - S38: "only one coy of II/3 FHA across by 16:30 (18:00 T)" is item 11 of the night 10/11 Feb narrative (frames 1166-1169), not 1160.
  - S45: the assault-support fire and the dusk attack run to frame 1219 (Order 386 at 1213-1216, posture 1218, fire and Hills 130/160 after
    it); cited 1213-1219. The 14 Feb "no unreasonable attack" exchange is at 1212.
  - S34: the 1,500 men are "Kawamura first landing wave" (11 Inf) on the Order 369 sketch (1097-1098); the task organisation (1091-1096)
    shows Kawamura force = 9 Bde less 41 Inf, i.e. 11 Inf; 41 Inf was the division reserve.
- **Added beyond the proposal, from the same frames.**
  - S34 and S37 `att_units` broken down to regiments (S34: 42 Inf and 11 Inf in the first waves; S37: Sugiura with III/21 and I/42, Kawamura
    with III/11), as the proposal did for S35, S38, S40 and S45.
  - **S37 `att_tanks`** filled: III/21 advanced "with tanks" and a medium tank coy (less 2 pls) reconnoitred the Pengsiang crossing
    (1149-1150). This is a coded field (section 5).
  - S38 `alt_ja` and `notes`: Kawamura's attack on Hills 65/75/80 from 16:30 (18:00 T); S35 `alt_ja`: 5 Div's sunset positions on 9 Feb
    (1145); S45 `notes`: the Army's "no unreasonable attack" instruction (1212); S45 `alt_ja`: the failed night and dawn attacks of 14 Feb
    (1210-1212) and I/42's break-in at the barracks W of Hill 80 (1220-1221).
- **`att_men` basis (S34).** There is no `att_men_basis` column; the basis text went to `notes`. `att_men_lo/hi` (5600 / 10400) not changed:
  the report gives one wave (~1,500), not the force in contact.
- **Battle-level losses.** The proposal asked for the 547 vs 542 clause in `alt_ja` of every island stand (S34-S45). It went into S34
  `alt_ja` and `j_losses` (which already hold the battle-level J loss text) and S45 `j_losses` only, plus the regimental figures in S40
  `j_losses`; repeating it in eight more stands would add nothing a reader of S34 does not have.
- **Captures** (3,375 prisoners, 21,450 rifles, 36 AT guns, 40 field guns, 600 lorries, 84 "tanks (armoured vehicles)", 28 armoured cars;
  frame 1258) are whole-operation figures for 5 Div incl. attached units: not put into any stand (as in the south pass), listed in section 3.

**Totals.**
- **Field changes:** 33, in 6 existing stands (S34, S35, S37, S38, S40, S45). 27 are content changes and 6 are `sources` additions. Of the
  content changes, 6 extend a value (`att_units` of all six stands), 7 fill an empty field (3 `alt_ja`: S35, S38, S40; 2 `att_arty_note`:
  S38, S40; S37 `att_tanks`; S45 `j_losses`), and 14 append. By field: 6 `att_units`, 6 `alt_ja` (3 new, 3 appended), 6 `notes`,
  4 `att_arty_note`, 3 `j_losses`, 2 `att_tanks`.
- **New stands:** none. Two candidates, both declined (section 3, item 6). Next free id stays S57.
- **Unchanged:** no time, duration or outcome. No unit id missing from `units.csv` was used. S53 not changed (section 3, item 2).
- **Conflicts:** 9 recorded in `alt_ja` (section 2).
- **Strength:** 5 `annotate` rows in `strength_manual.csv`; 0 rows added to the timeline, 5 notes extended.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S34 | att_units | J_5DIV;J_18DIV | J_5DIV;J_18DIV;J_42INF;J_11INF |  |
| 2 | S34 | att_arty_note | full artillery of 5 and 18 Divs concentrated; mortars from P… (kept) | + 5 Div combat report (Singapore): registration fire for effect 13:30-15:30 (15:00-17:00 T) 8 Feb; then heavy rain and fog; attack-preparation fire 16:30-19:15 (18:00-20:45 T) on enemy guns, bank obstacles and key points; covering fire from 22:00 (23:30 T) for 10 min (II/5 FA on the Sugiura front, I/5 FA on the Kawamura front and the guns interfering from the 18 Div front); assault-support fire from 22:20 (23:50 T) in three bursts: 2 min, pause 5, 3 min, pause 2, 4 min, then lift (jacar:C14110574900@1130-1131) | jacar:C14110574900@1130-1131 |
| 3 | S34 | j_losses | not separable: J light losses on the 5 Div front, 'fairly he… (kept) | + 5 Div combat report (Singapore): not given by action; Kawamura's first wave, delayed by sandbars, was under heavy fire from the bank with 'casualties mounting' before it landed (jacar:C14110574900@1134); 5 Div whole operation 2-15 Feb, divisional units only: 564 dead (547 KIA), 1,272 wounded, 6 missing; 11 Inf (Kawamura's first wave) 194 dead and 375 wounded, 42 Inf (Ando, Sugiura's first wave) 137 and 355, not split by action (jacar:C14110575400@1257) | jacar:C14110574900@1134;jacar:C14110575400@1257 |
| 4 | S34 | notes | Odds ~5:1 (kirby1:6891); J had 13 bns in assault + 5 reserve… (kept) | + 5 Div combat report (Singapore): feints by the Sasaki Bn (21 Inf) at the causeway 22:30 7 Feb and 01:30 8 Feb (24:00 and 03:00 T) drew about 1 1/2 h of MG and artillery fire on the water, the J gun positions and Bn HQ (jacar:C14110574900@1130); Y-hour 22:30 8 Feb (24:00 T) was the time of casting off from the north shore (jacar:C14110574800@1099); the Ando (42 Inf) first wave cast off 22:30 (00:00 T) and landed 22:50 (00:20 T), right bn then left bn; second wave ~23:30 (01:00 T), then shuttle running; Kawamura's (11 Inf) first wave left the Tanga mouth when the assault-support fire began and landed ~23:10 (00:40 T), 20 min after the fire lifted (jacar:C14110574900@1134); att_men basis: Kawamura's first landing wave about 1,500 men (jacar:C14110574800@1097-1098); 5 Div crossed with two regiments in the first waves, 42 Inf right and 11 Inf left, 41 Inf in reserve (task organisation, jacar:C14110574800@1091-1096); J_42INF and J_11INF added to att_units on this basis; att_men_lo/hi not changed | jacar:C14110574900@1130;jacar:C14110574800@1099;jacar:C14110574900@1134;jacar:C14110574800@1097-1098;jacar:C14110574800@1091-1096 |
| 5 | S34 | alt_ja | time: 2/19 C.2118 has B and D Coys reporting the enemy cross… (kept) | + att_arty_note: 5 Div report has its own artillery opening fire for effect at 13:30 (15:00 T) 8 Feb (jacar:C14110574900@1130-1131) vs the 25th Army summary's 'div arty from 12:30-13:30' (14:00-15:00 T) above; def_men: J estimate (from MPs and civilians, 6 Feb) of ~3,000 men, ~10 guns and many armoured cars on the 110 m height ~1 km SW of Sarimbun island (jacar:C14110574900@1124); j_losses: 5 Div own table 547 KIA, 564 dead, 1,272 wounded, divisional units only (jacar:C14110575400@1257) vs the 25th Army summary's 542 killed, 1,166 wounded for 5 Div incl. attached units (jacar:C14110761700@0973); the summary figure kept for comparison between divisions | jacar:C14110574900@1130-1131;jacar:C14110574900@1124;jacar:C14110575400@1257;jacar:C14110761700@0973 |
| 6 | S35 | att_units | J_5DIV;J_18DIV | J_5DIV;J_18DIV;J_21INF;J_42INF;J_11INF |  |
| 7 | S35 | notes | start 07:15 9 Feb (was 10:00): 2/29 in position at the Tenga… (kept) | + J_21INF, J_42INF and J_11INF added from the 5 Div combat report (Singapore): the Harada force (21 Inf) with the Hanawa Bn (II/42) destroyed the enemy at the E end of Namazie Estate ~09:30 (11:00 T) 9 Feb; the Kobayashi Bn (III/42) took Hill 55 N of Ama Keng 11:00 (12:30 T) and I/42 Hill 193 ~2 km SW of Ama Keng ~13:30 (15:00 T); the Ichikawa Bn (III/11) fought at MS 18 from 11:30 (13:00 T) (jacar:C14110574900@1135-1139); the Sasaki Bn (III/21) of the Harada force took Tengah airfield at sunset 9 Feb, ahead of its orders to advance at 06:30 (08:00 T) 10 Feb (jacar:C14110574900@1146) | jacar:C14110574900@1135-1139;jacar:C14110574900@1146 |
| 8 | S35 | alt_ja | (empty) | J (5 Div combat report, Singapore): the Ichikawa Bn (III/11) attacked a superior enemy with several mortars and 'several tanks' [probably carriers or armoured cars] at MS 18 from 11:30 (13:00 T) and drove it S by 14:30 (16:00 T) 9 Feb; swamp NE of Tengah turned it S to Hills 80 and 90 (jacar:C14110574900@1135-1139); Tengah airfield taken by the Sasaki Bn (III/21) at sunset 9 Feb (jacar:C14110574900@1146), agreeing with the 25th Army summary (outcome_note) and Taylor's withdrawal to Bulim by 15:00; 5 Div at sunset 9 Feb held Hill 135 (800 m E of MS 16) and the height 500 m SW of MS 16, judging the enemy W of Tengah strong (jacar:C14110574900@1145) | jacar:C14110574900@1135-1139;jacar:C14110574900@1146;jacar:C14110574900@1145 |
| 9 | S37 | att_units | J_5DIV;J_18DIV | J_5DIV;J_18DIV;J_SUGIURA;J_21INF;J_42INF;J_9BDE;J_11INF |  |
| 10 | S37 | att_tanks | (empty) | J: the Sasaki Bn (III/21) advanced 'with tanks' along the main road and secured the Pengsiang bridge 10:00 (11:30 T) 10 Feb; a medium tank coy (less 2 pls) reconnoitred the Pengsiang crossing; number not stated (jacar:C14110574900@1149-1150) | jacar:C14110574900@1149-1150 |
| 11 | S37 | notes | Command/control failure case: the line failed with little pr… (kept) | + att_units from the 5 Div combat report (Singapore): Sugiura force (21 Bde) with the Sasaki Bn (III/21) and the Marutani Bn (I/42) in the first line (jacar:C14110574900@1150); Kawamura force (9 Bde) with the Ichikawa Bn (III/11), which took Hill 60 and the height 500 m NE of it 08:00 (09:30 T) and Hill 156 [?] 10:45 (12:15 T) 10 Feb, and part of the Misawa Bn (II/41) on Hill 153 (jacar:C14110574900@1151); J_21BDE not used (J_SUGIURA = 21 Bde HQ + units in units.csv); J_41INF not added (one company-sized part only) | jacar:C14110574900@1150;jacar:C14110574900@1151 |
| 12 | S37 | alt_ja | end: J 5 Div reached the Pengsin[?] river line 14:30 (Tokyo … (kept) | + end/pressure: 5 Div combat report: the Sasaki Bn (III/21) with tanks broke the enemy on both sides of the main road, took the heights ~1 km E of MS 13 and secured the Pengsiang bridge 10:00 (11:30 T), and took Hill 156 (700 m NE of MS 13) ~11:30 (13:00 T) 10 Feb; the Marutani Bn (I/42) took Hill 145 (1 km SE of MS 13) (jacar:C14110574900@1150): earlier than the 25th Army summary's 14:30 for the river line above, and consistent with the 2/29 fall-back at 09:00-09:20 under attack along the road (outcome_note); supports 'abandoned without a major attack' rather than the 18 Div claim | jacar:C14110574900@1150 |
| 13 | S38 | att_units | J_5DIV | J_5DIV;J_SUGIURA;J_21INF;J_42INF;J_1TK |  |
| 14 | S38 | notes | Night tank breakthrough as at Slim River.; start 19:15 (was … (kept) | + att_units from 5 Div Order 376 (14:30, 13:00 T, 10 Feb): main effort on the Sugiura front along the Tengah - Bukit Panjang road, 1 Tk Regt main body under Sugiura (jacar:C14110574900@1152-1157); J_21BDE not used (J_SUGIURA = 21 Bde); Kawamura force attacked Hills 65, 75 and 80 W of Bukit Panjang from 16:30 (18:00 T) and broke the line of heights by a night attack (jacar:C14110574900@1166-1169), not added (W of the stand's road axis); after this stand's end: the Hanawa Bn (II/42) advance guard passed Bukit Panjang 23:00 (00:30 T) and with tanks broke three enemy posts of 50-60 men with Brens near MS 8.9 and 8.7 [?]; its point reached ~200 m E of the Bukit Timah junction ~03:00 (04:30 T) 11 Feb and was attacked there by enemy with AT guns (jacar:C14110575000@1170) | jacar:C14110574900@1152-1157;jacar:C14110574900@1166-1169;jacar:C14110575000@1170 |
| 15 | S38 | att_arty_note | (empty) | J: only one coy of II/3 Heavy Field Arty across by ~16:30 (18:00 T) 10 Feb; from ~17:30 (19:00 T) 5 FA neutralised enemy guns, fired on the heights W of Bukit Panjang village and fired interdiction on Bukit Panjang and Bukit Timah (jacar:C14110574900@1166-1169); Order 376: artillery to support the first line for about 1 h from dusk (jacar:C14110574900@1152-1157) | jacar:C14110574900@1166-1169;jacar:C14110574900@1152-1157 |
| 16 | S38 | alt_ja | (empty) | start: J (5 Div combat report): judging from reports received from 17:10 (18:40 T) that the enemy was wavering (the Marutani Bn (I/42) already on Pt 185), the division attacked without waiting for the dusk set by Order 376 (jacar:C14110574900@1159); the Sasaki Bn (III/21) reached the crossroads ~1 km E of Hill 80 (S of MS 12) ~19:00 (20:30 T); the Harada force (21 Inf) took Hill 155 at 20:40 (22:10 T) and Bukit Panjang at 21:00 (22:30 T) 10 Feb (jacar:C14110574900@1166-1167); start 19:15 kept (the J attack began before it on the Kawamura front, 16:30) | jacar:C14110574900@1159;jacar:C14110574900@1166-1167 |
| 17 | S40 | att_units | J_5DIV | J_5DIV;J_SUGIURA;J_42INF;J_21INF;J_1TK;J_9BDE;J_11INF |  |
| 18 | S40 | notes | 5/11 Sikh + 2/12 FF composite bn under Parkin, in Massy Forc… (kept) | + att_units from the 5 Div combat report (Singapore): Sugiura force with the Ando force (42 Inf: Hanawa II/42, Kobayashi III/42, Marutani I/42) on the Bukit Timah road and the Harada force (21 Inf) S of it on 11 Feb, two tank coys ordered to cooperate (regiment not stated; the 1 Tk Regt main body under Sugiura by Order 376) (jacar:C14110575000@1170-1173); Kawamura force (9 Bde, 11 Inf: Ichikawa III/11, Omoto I/11) directed on 11 Feb to N of the race course, night attack on Hills 131 and 110 night 11/12 Feb (jacar:C14110575000@1176-1181; jacar:C14110575000@1183-1185); J_21BDE not used (J_SUGIURA); J_3TKGP not added (the 3rd Tank Group with 6 Tk Regt was attached on 11 Feb and held ready behind Sugiura, jacar:C14110575000@1176-1181) | jacar:C14110575000@1170-1173;jacar:C14110575000@1176-1181;jacar:C14110575000@1183-1185 |
| 19 | S40 | alt_ja | (empty) | J (5 Div combat report, Singapore): 11 Feb: the Ando force's point, ~200 m E of the Bukit Timah junction from ~03:00 (04:30 T), was attacked from front and rear from ~03:30 (05:00 T) by an enemy that kept reinforcing (jacar:C14110575000@1170); from ~08:30 (10:00 T) enemy artillery and mortar fire grew violent, especially at the Bukit Timah junction, and the 42 Inf attack made no progress until night (jacar:C14110575000@1172-1174); 12 Feb: the Marutani Bn (I/42) reached the heights S of the race course 07:00 (08:30 T) by a dawn attack (jacar:C14110575000@1183); near the golf course Hill 130 taken 00:30 (02:00 T) and Hill 120 01:30 (03:00 T) (probably the Kawamura front); counter-attacks by ~700 with tanks repelled (front not stated), and on the Ichikawa Bn (III/11) front ~400 with tanks repelled by 07:30 (09:00 T) (jacar:C14110575000@1185), as in the 11 Inf 3 Coy diary (outcome_note); Sugiura HQ at the race course ~10:30 (12:00 T) (jacar:C14110575000@1191-1193); Kirby dates the Tomforce counter-attack to the 11th: the J 11 Feb dawn attacks on the Bukit Timah junction may be it, the 12 Feb tank-led counter-attacks the Massy Force ones (not checked) | jacar:C14110575000@1170;jacar:C14110575000@1172-1174;jacar:C14110575000@1183;jacar:C14110575000@1185;jacar:C14110575000@1191-1193 |
| 20 | S40 | att_arty_note | (empty) | J: 5 Div artillery: II/3 Heavy Field Arty bn deployed near Bukit Panjang 07:00 (08:30 T) 11 Feb against enemy guns N of the northern reservoir; I/5 FA ~2 km S of Bukit Panjang; the mountain-gun bn and 14 Ind Mortar Bn in support of Sugiura (jacar:C14110575000@1172-1173; jacar:C14110575000@1176-1181); 12 Feb II/5 FA near Bukit Timah, I/5 FA to the race course (jacar:C14110575000@1191-1193) | jacar:C14110575000@1172-1173;jacar:C14110575000@1176-1181;jacar:C14110575000@1191-1193 |
| 21 | S40 | j_losses | 'severe casualties' admitted (kirby1:6762); 11 Inf 3 Coy alo… (kept) | + 5 Div whole operation 2-15 Feb (not this stand): 42 Inf 137 dead (9 offrs), 355 wounded, 2 missing; 21 Inf 116 dead (7 offrs), 253 wounded, 1 missing; 11 Inf 194 dead, 375 wounded (jacar:C14110575400@1257) | jacar:C14110575400@1257 |
| 22 | S45 | att_units | J_5DIV | J_5DIV;J_9BDE;J_11INF;J_41INF;J_SUGIURA;J_42INF;J_21INF;J_1TK;J_6TK;J_5FA;J_3HFA |  |
| 23 | S45 | att_tanks | medium tanks led Sime Rd attack 14 Feb (kirby1:7038) (kept) | + J: 5 Div Order 381 (08:10, 09:40 T, 12 Feb) put 41 Inf (less II Bn) and the main body of the 3rd Tank Group (6 Tk Regt less a coy, attached 11 Feb) under Kawamura for the main effort; 1 Tk Regt (less its medium coy) stayed with Sugiura; the Mukaida[?] medium-tank force came under the 3rd Tank Group (jacar:C14110575000@1187; jacar:C14110575000@1176-1181); 13 Feb the 3rd Tank Group supported the Watanabe force with its main body and the Okabe force with a part; engineers gathered timber for tanks to cross the stream out of the southern reservoir (jacar:C14110575000@1198-1201); 5 Div incl. attached units lost 2 medium tanks in the whole operation (jacar:C14110575400@1260) | jacar:C14110575000@1187;jacar:C14110575000@1176-1181;jacar:C14110575000@1198-1201;jacar:C14110575400@1260 |
| 24 | S45 | att_arty_note | heavy bombardment through morning 14th (kept) | + J: 5 FA (3 bns) and II/3 Heavy Field Arty; 13 Feb a field-heavy and a field bn destroyed the coast gun near Pt 312 that had enfiladed the division since the 12th (jacar:C14110575000@1200-1201); 14 Feb Army and Guards artillery fired on the enemy and his guns facing 5 Div (Order 386); preparation fire from 17:30 (19:00 T), assault-support fire by ~2 bns 18:20-18:30 (19:50-20:00 T): 3 min, pause 4, 3 min, then lifted to the Pt 138 - Hill 160 line (jacar:C14110575000@1213-1219) | jacar:C14110575000@1200-1201;jacar:C14110575000@1213-1219 |
| 25 | S45 | notes | Ends by capitulation, not tactical defeat; exclude from dura… (kept) | + att_units from the 5 Div combat report (Singapore): main effort shifted to Kawamura (9 Bde: 11 Inf, 41 Inf less II Bn, main body of the 3rd Tank Group) by Order 381, 12 Feb (jacar:C14110575000@1187); Sugiura (21 Bde: 42 Inf, 21 Inf, 1 Tk Regt) on the main road and Hill 80 (jacar:C14110575100@1220-1225); J_21BDE not used (J_SUGIURA) and J_3TKGP not added (its regiments J_1TK and J_6TK are listed); 14 Feb: the Army refused 5 Div's request to work round the enemy's right through the Guards' zone and told it not to make an 'unreasonable attack'; the division attacked at dusk on its own initiative (jacar:C14110575000@1212); 15 Feb: first enemy envoy on the Sugiura front reported 12:30 (14:00 T); 21 Inf took Hill 80 at 18:00 (19:30 T); white flag on Hill 125 (Kawamura front) seen 16:30 (18:00 T), then on the Sugiura front; second envoy 17:00 (18:30 T); the 25th Army cease-fire received shortly before 18:30 (20:00 T) and 5 Div Order 389 issued 18:30 (20:00 T) (jacar:C14110575100@1227-1229); end 20:30 kept | jacar:C14110575000@1187;jacar:C14110575100@1220-1225;jacar:C14110575000@1212;jacar:C14110575100@1227-1229 |
| 26 | S45 | alt_ja | 13 Feb: J (11 Inf 3 Coy diary) II/11 held up on the N-S line… (kept) | + 13 Feb: 5 Div combat report: since the night enemy artillery and mortars 'ever more violent', positions ever stronger, the fighting 'reached a stalemate'; Kawamura took the Club House 06:30 (08:00 T) and Hill 105 10:00 (11:30 T), the Tomono Bn (II/41) Watten Park heights 01:00 (02:30 T) (jacar:C14110575000@1198-1199) vs 'quiet 13th'; 14 Feb: Kawamura's night attack 13/14 and dawn attack both failed (jacar:C14110575000@1210-1212); the dusk attack from 18:30 (20:00 T) took Hill 130 at 20:15 (21:45 T) and Hill 160 at 22:30 (24:00 T) (jacar:C14110575000@1219); 15 Feb: Hill 125 00:00 (01:30 T), Pt 138 03:50 (05:20 T), Hill 85 05:30 (07:00 T); I/42 broke into the barracks position W of Hill 80 00:30 (02:00 T) against three belts of wire (jacar:C14110575100@1220-1221); J has the cemetery heights (Pt 138, Hill 160) taken before dawn 15 Feb vs 'still held at surrender' (outcome_note; outcome kept) | jacar:C14110575000@1198-1199;jacar:C14110575000@1210-1212;jacar:C14110575000@1219;jacar:C14110575100@1220-1221 |
| 27 | S45 | j_losses | (empty) | 5 Div own units 2-15 Feb, whole operation, not by day or stand: 547 KIA (29 offrs), 16 DOW, 1 disease, 1,272 wounded (66 offrs), 6 missing; 11 Inf 194 dead / 375 wounded, 41 Inf 51 / 138, 42 Inf 137 / 355, 21 Inf 116 / 253 (jacar:C14110575400@1257); the 25th Army summary has 542 killed and 1,166 wounded for 5 Div incl. attached units (jacar:C14110761700@0973); 5 Div's own table kept for 5 Div, the summary's for comparison between divisions | jacar:C14110575400@1257;jacar:C14110761700@0973 |
| 28 | S34 | sources | (kept) | + jacar:C14110574900@1130-1131;jacar:C14110574900@1134;jacar:C14110575400@1257;jacar:C14110574900@1130;jacar:C14110574800@1099;jacar:C14110574800@1097-1098;jacar:C14110574800@1091-1096;jacar:C14110574900@1124 |  |
| 29 | S35 | sources | (kept) | + jacar:C14110574900@1135-1139;jacar:C14110574900@1146;jacar:C14110574900@1145 |  |
| 30 | S37 | sources | (kept) | + jacar:C14110574900@1149-1150;jacar:C14110574900@1150;jacar:C14110574900@1151 |  |
| 31 | S38 | sources | (kept) | + jacar:C14110574900@1152-1157;jacar:C14110574900@1166-1169;jacar:C14110575000@1170;jacar:C14110574900@1159;jacar:C14110574900@1166-1167 |  |
| 32 | S40 | sources | (kept) | + jacar:C14110575000@1170-1173;jacar:C14110575000@1176-1181;jacar:C14110575000@1183-1185;jacar:C14110575000@1170;jacar:C14110575000@1172-1174;jacar:C14110575000@1183;jacar:C14110575000@1185;jacar:C14110575000@1191-1193;jacar:C14110575000@1172-1173;jacar:C14110575400@1257 |  |
| 33 | S45 | sources | (kept) | + jacar:C14110575000@1187;jacar:C14110575000@1176-1181;jacar:C14110575000@1198-1201;jacar:C14110575400@1260;jacar:C14110575000@1200-1201;jacar:C14110575000@1213-1219;jacar:C14110575100@1220-1225;jacar:C14110575000@1212;jacar:C14110575100@1227-1229;jacar:C14110575000@1198-1199;jacar:C14110575000@1210-1212;jacar:C14110575000@1219;jacar:C14110575100@1220-1221;jacar:C14110575400@1257;jacar:C14110761700@0973 |  |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes (`set`, incl. the
filling of an empty field) show both values in full. The full text is in `stands.csv`.

## 2. Conflicts recorded in `alt_ja`

| stand | existing value (kept) | Japanese value | note |
|---|---|---|---|
| S34 | `att_arty_note`: 25th Army summary "div arty from 12:30-13:30" (14:00-15:00 T) | 5 Div's own artillery opened fire for effect 13:30 (15:00 T), registration to 15:30, preparation 16:30-19:15 (jacar:C14110574900@1130-1131) | J against J; an hour apart. Order 370 also says "from X 15:00" |
| S34 | `j_losses` / 25th Army table: 5 Div 542 killed, 1,166 wounded (incl. attached units) | 5 Div Table 1: 547 KIA (564 dead), 1,272 wounded, 6 missing (divisional units only) (jacar:C14110575400@1257) | J against J; the larger figure excludes the attached units. Section 3, item 5 |
| S34 | `def_men_hi` 2700 (22 Bde, 3 bns) | J estimate ~3,000 men, ~10 guns, many armoured cars on the 110 m height SW of Sarimbun (jacar:C14110574900@1124) | MP and civilian information, 6 Feb |
| S35 | `alt_ja` empty; no British tanks in S35's `def_units` | "superior enemy with several mortars and several tanks" driven S 14:30 (16:00 T) 9 Feb (jacar:C14110574900@1135-1139) | the "tanks" are probably carriers or armoured cars |
| S37 | 25th Army summary: 5 Div reached the river line 14:30 (16:00 T), broke in at dusk | III/21 with tanks secured the Pengsiang bridge 10:00 (11:30 T), Hill 156 ~11:30 (13:00 T) 10 Feb (jacar:C14110574900@1150) | J against J; the 5 Div time fits the 2/29 fall-back at 09:00-09:20 and Kirby's "abandoned without a major attack" |
| S38 | `start` 19:15 10 Feb | division attacked "without waiting for dusk" after reports from 17:10 (18:40 T); Kawamura from 16:30 (18:00 T); Bukit Panjang taken 21:00 (22:30 T) (jacar:C14110574900@1159; jacar:C14110574900@1166-1167) | start kept; the earlier J moves (Pt 185, Kawamura's hills) may lie off the 12 Bde / 2/29 position (not checked) |
| S40 | Kirby: Tomforce counter-attack on the 11th | J: attacks from front and rear on the Bukit Timah junction from 03:30 (05:00 T) 11 Feb; tank-led counter-attacks of ~700 and ~400 on the morning of the 12th (jacar:C14110575000@1170; jacar:C14110575000@1185) | which J episode is Tomforce is not settled (section 3, item 3) |
| S45 | `outcome_note`: "quiet 13th" | 13 Feb "stalemate" (交綏) under ever more violent artillery and mortar fire; Club House 06:30, Hill 105 10:00, Watten Park 01:00 (jacar:C14110575000@1198-1199) | as the 11 Inf 3 Coy clause already in `alt_ja` |
| S45 | `outcome_note`: line "still held at surrender" | Hill 130 20:15 and Hill 160 22:30 14 Feb, Hill 125 00:00, Pt 138 03:50, Hill 85 05:30 15 Feb (jacar:C14110575000@1219; jacar:C14110575100@1220-1221) | section 3, item 4 |

## 3. Not applied / for the user

1. **"戰車(裝甲車)" 84 in the capture table.** The 5 Div capture table (frame 1258) lists 84 "tanks (armoured vehicles)" besides 28 armoured
   cars. British tank strength on the island was one light squadron (100 Lt Sqn in S40), so 84 must be mostly Bren/universal carriers.
   - Recommendation: read it as carriers; it is not in any stand. Like the central pass's 54[?] and the south pass's 14, it should be
     reconciled with the 25th Army capture totals if captured AFVs are ever used for calibration.
2. **S53 `att_units` (proposal priority B, low confidence): deferred.**
   - Question: is the Ichikawa Bn's sweep on 11 Feb the J force that met the 2/30 at the Mandai Rd - Woodlands Rd junction? It left the
     junction at the NW foot of Hill 581 (Bukit Timah) at 08:50 (10:20 T); its 10th Coy took Hill 275[?] from ~100 with Brens at 09:10
     (10:40 T); the bn reached N of Hill 273[?] at 12:30 (14:00 T) and its 11th Coy took Hill 300 from ~100 at 14:30 (16:00 T)
     (jacar:C14110575000@1175). S53 runs 08:00-11:30, the 2/30 broke contact 11:00-11:30 and D Coy was pursued down the pipeline.
   - The hill numbers are spot heights on the J 1:25,000[?] map, and 273/275 are uncertain readings. Without a map check they could be
     N or E of Bukit Timah hill, i.e. on either side of the 2/30.
   - Options: (a) leave blank (done); (b) `att_units` J_III_11 (the Ichikawa Bn, III/11 in this report, which matches `units.csv`);
     (c) J_IGD, if the Guards came down the Woodlands Rd.
   - Recommendation: (a) until hills 273/275/300 are placed on the mosaic. Exact change if (b): S53 `att_units` (empty) → J_III_11;
     `alt_ja` + "J (5 Div combat report): the Ichikawa Bn (III/11) left the junction at the NW foot of Hill 581 08:50 (10:20 T) 11 Feb; its
     10th Coy took Hill 275[?] from ~100 enemy with Brens 09:10 (10:40 T) (jacar:C14110575000@1175)"; jacar:C14110575000@1175 to `sources`.
3. **S40: which J episode is the Tomforce counter-attack?** Kirby dates it to the 11th. The J report has the enemy attacking the Ando force's
   point at the Bukit Timah junction from front and rear from 03:30 (05:00 T) 11 Feb (1170), and the two tank-led counter-attacks (~700,
   ~400) on the morning of the 12th (1185), the latter matching the 11 Inf 3 Coy diary's British tank-led counter-attacks at 08:30-09:00
   12 Feb (already in `outcome_note`). Recommendation: no change; the 12 Feb attacks are probably Massy Force with 100 Lt Sqn. To check in
   Kirby's Tomforce and Massy Force passage (kirby1:6754-6837).
4. **S45: cemetery heights taken before the surrender.** The J report has the Kawamura force on Hill 160 at 22:30 14 Feb and Pt 138 at 03:50
   15 Feb, "the most important land line north of Singapore city ... at last fell into our hands before dawn" (1221), and 21 Inf on Hill 80
   at 18:00 15 Feb. `outcome_note` (Kirby) has the line re-formed after the Sime Rd break-in and "still held at surrender".
   - Options: (a) keep `surrendered` and the note (done; outcome is not in question: the stand ended by capitulation); (b) append to
     `outcome_note` "J: the cemetery heights (Hill 160, Pt 138) taken 22:30 14 Feb - 03:50 15 Feb (jacar:C14110575000@1219;
     jacar:C14110575100@1221); the line held at the surrender was behind them".
   - Recommendation: (b) once 18 Div's own account (53 or 55 Bde, Kirby 7035-7053) is checked for the loss of the cemetery ridge. Not done:
     `outcome_note` is the stand's outcome text and the brief leaves outcome matters to the user.
5. **Canonical 5 Div loss figure for the island.** 547 KIA / 564 dead / 1,272 wounded (5 Div Table 1, divisional units only, frame 1257)
   against 542 killed / 1,166 wounded (25th Army summary, 5 Div incl. attached units, frame 0973).
   - Recommendation: use the 5 Div table for 5 Div and its regiments, the 25th Army table for comparison between divisions (both carry the
     same date range and the 25th Army table is the only one with all three divisions). The two cannot be reconciled from these documents:
     the summary figure is lower although it includes attached units, so it was probably compiled from an earlier return. Both are now cited
     in S34 and S45 `j_losses`.
6. **New-stand candidates not added.** Next free id stays S57.
   - **Kawamura landing, Sungei Kranji - "Chi" river mouth, 23:10 8 Feb.** The 11 Inf first wave (~1,500) landed E of the "Chi"[?] mouth,
     opposite the 2/20 front, and is the left half of S34's attack (S34 `notes` and `alt_ja` already place 5 Div opposite 2/20). A separate
     stand would need the 2/20 as a separate defender with its own end, which S34 does not split. Not added; now in S34 `notes`.
   - **Hills 130 / 160 / Pt 138 night attack, 18:30 14 Feb - 03:50 15 Feb.** A set-piece dusk attack behind a 10-min assault-support fire,
     the one J deliberate night assault of the island battle. It lies inside S45 (13 Feb 08:00 - 15 Feb 20:30) against the same defenders
     (53/55 Bde, 1 Cambs); splitting it would need a Commonwealth end time for the cemetery ridge, which the repo's text does not give
     (item 4). Not added; the J times are in S45 `alt_ja`. If wanted later: S57 "Cemetery heights (Hills 130/160, Pt 138)", 1942-02-14T18:30
     to 1942-02-15T03:50 (9.33 → 9 h), def C_18DIV;C_53BDE;C_55BDE (to check), att J_9BDE;J_11INF;J_41INF;J_5FA;J_3HFA, night y, outcome
     broken, conf l; S45's start would then need to stay and its note mark the overlap.
7. **Battalion identities (for the open Ichikawa question, `CHANGELOG_jacar_div5_cr_central.md` section 3, item 1).** This report labels the
   Ichikawa Bn **III/11** throughout (9-15 Feb; also "Ichikawa force (III/11i)" on 13 Feb), which matches `units.csv` J_III_11 and the
   landing report, against the central report's II/11 sketch label. It also has the **Omoto Bn = I/11** (south pass: 11 Inf or II/41),
   **Kobayashi = III/42**, **Hanawa = II/42**, **Marutani = I/42**, **Miyamoto = I/41**, and both **Tomono and Misawa as II/41** (one of
   the two must be wrong). The Sasaki Bn is II/21 on 8 Feb and III/21 from 9 Feb. Recommendation: on this evidence keep J_III_11 =
   Ichikawa (option (a) of the central item) and read the central sketch's "II/11i" as a slip. Nothing changed here.
8. **No outcome or time change** is argued by the report for S34-S40; none made.

## 4. `units/strength_manual.csv` and the strength timeline

The report has **no strength return** (`strength.csv` has one row, the loss totals). The proposal gave seven rows with `action=add`,
`kind=loss`. They were **not** written as `add` rows: `build_strength.py` would have put them into `strength_timeline.csv` as strength
rows (e.g. J_5DIV "1842 men" on 15 Feb), and the series rule is that loss-only figures are not written as strengths. Following the north,
central and south passes, five `action=annotate` rows were written, dated 1941-12-08, attaching to the existing 8 Dec embarkation rows
(src prefix `jacar`); each note states its own period. All figures were checked against Table 1 (frame 1257) with the row and column sums.

| unit_id | src | appended to the 1941-12-08 row's note |
|---|---|---|
| J_5DIV | jacar:C14110575400@1257 | 2 - 15 Feb 1942 (divisional units only): 547 KIA (29 offrs), 16 DOW, 1 disease = 564 dead; 1,272 wounded (66 offrs); 6 missing; of which 21 Inf 116 dead (7 offrs KIA) / 253 wounded (12 offrs) / 1 missing; 5 FA 10 / 24 / 1; 5 Engr 25 / 63 / 1; Signals 7 / 8; Medical unit 11 / 28; 2 Fd Hosp 6 / 4; Div HQ 2 / 6; 9 Bde HQ 2 / 3; 21 Bde HQ 0 / 2; 5 Tpt 0 / 1; 2 Water Purif 1 / 2; 25th Army summary 542 / 1,166 incl. attached (@0973); 2 medium tanks lost incl. attached (@1260) |
| J_11INF | jacar:C14110575400@1257 | 194 dead (8 offrs KIA; 181 KIA, 5 DOW), 375 wounded (17 offrs), 1 missing; the heaviest regimental loss of the island battle |
| J_41INF | jacar:C14110575400@1257 | 51 dead (4 offrs KIA; 45 KIA, 1 DOW, 1 disease), 138 wounded (8 offrs) |
| J_42INF | jacar:C14110575400@1257 | 137 dead (9 offrs KIA; 124 KIA, 4 DOW), 355 wounded (18 offrs), 2 missing |
| J_5RECON | jacar:C14110575400@1257 | 2 dead, 10 wounded (1 offr) |

- **Not written as proposed:** J_21INF, J_5ENGR and J_5FA (no 1941-12-08 `jacar` row to attach to; their figures are in the J_5DIV note, as
  in the south pass). No J_1TK / J_6TK row: Table 4's 2 medium tanks are for 5 Div incl. all attached units and the regiment is not stated;
  the figure is in the J_5DIV note and S45 `att_tanks`.
- The proposal's J_5DIV total 1,842 (564 + 1,272 + 6) checks; the J_5ENGR (89) and J_5FA (35) totals check too.

**Timeline rebuild.**
- `strength_timeline.csv` was rebuilt with the exact `build_strength.py` command from the brief, over the landed batches. It stays at 359 rows.
- `diff` against the copy saved before the rebuild shows exactly 5 changed lines: the `note` of J_11INF, J_41INF, J_42INF, J_5DIV and J_5RECON
  at 1941-12-08 / `jacar:C14110568700@0089|0093|0095`, extended as above. No line was added or removed, and no other column changed
  (checked field by field; each new note starts with the old one).
- `strength_unresolved.csv` is unchanged, and the build printed no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.28 | v0.29 |
|---|---|---|
| outcomes, durations, quartiles | held 5, withdrew 36, broken 7, cut off 5, surrendered 3; median 27 h (10.25 / 27 / 49) | unchanged |
| J tanks present, AT recorded | 17 stands, 9 bad outcomes | unchanged |
| J tanks present, no AT recorded | 3 stands, 1 | **4 stands, 1** (S37, withdrew) |
| J tanks: yes / unknown rows of the cross-table | 20 / 21 (median 28 / 30 h, mean 31 / 39 h) | 21 / 20 (median 28 / 31 h, mean 30 / 40 h) |
| attacker strength known | 25 of 56 | unchanged |
| fill: `att_tanks` / `att_arty_note` / `j_losses` / `alt_ja` | 35 / 24 / 31 / 43 of 56 | 36 / 26 / 32 / **46** of 56 |

- The only coded move is S37's `att_tanks` going from empty to filled (J text), so S37 counts as "J tanks present"; it has no
  `def_atk_guns`, so it joins the "no AT recorded" group with a `withdrew_ordered` outcome. No bad-outcome count changed. `att_units` was
  already filled in all six stands, so its fill rate (54 of 56) is unchanged.
- **`STANDS.md`:** title and version line (v0.28 → v0.29, one clause); a v0.29 column in the Headline table ("4 stands, 1" for tanks
  without AT, "unchanged" elsewhere); one row in "Conflicts between sources" (S34/S37/S40/S45). Other paragraphs were not regenerated (the
  Tanks paragraph was already behind in earlier passes; no other quoted number moved).
