# Proposed changes to `analysis/stands/stands.csv` from the 5th Division Singapore combat report (JACAR C14110574200-575400)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.29); see `analysis/stands/CHANGELOG_jacar_div5_cr_singapore.md`. Applied with changes: J_SUGIURA used for 21 Bde (no J_21BDE) and J_1TK/J_6TK for the tank group (no J_3TKGP); J_9BDE and J_11INF also added to S40 (the 12 Feb counter-attacks fell partly on the Kawamura front: the ~400 with tanks on the Ichikawa Bn, not on 42 Inf); S34 and S37 `att_units` broken down to regiments and S37 `att_tanks` filled (III/21 'with tanks'); frame corrections (S38 II/3 FHA at 1166-1169, not 1160; S40 Marutani at 1183, Sugiura HQ at the race course 1191-1193); S53 `att_units` deferred for a map check; battle-level 547 vs 542 put in S34/S45 `j_losses` and S34 `alt_ja`, not in every island stand; captures not put into any stand; loss rows written as `annotate` notes on the 1941-12-08 rows; no new stand. The text below is the proposal as written.

These are proposals only: stands.csv has **not** been edited. Citations use `jacar:<ref>@<frame>` (see `README.md`, `transcript.md`).
**Times are Malayan local time, with Tokyo time in brackets** (Malaya = Tokyo − 1:30). Each item says **field: current → proposed**,
then the evidence. Priority: **A** = a fix to a number or time backed by the unit's own account; **B** = adding a unit or a note;
**C** = a new stand candidate. `outcome` is not touched anywhere.

General caveat: this is the division's own combat report, compiled after the battle from the daily records. It is detailed and internally
consistent: orders are quoted in full, times are to the minute, and the loss table sums check. Its claims about the enemy (strengths,
"several hundred prisoners in an instant") are unverified.

## The crossing and the first day

**S34 Sarimbun / NW beaches (A)**
- `start` 1942-02-08T22:30: **keep.** 42i's first wave set off at 22:30 [00:00 9 Feb] and landed at **22:50** [00:20]. Kawamura's
  first wave landed at **23:10** [00:40], 20 min after the fire lifted (jacar:C14110574900@1134). This agrees with the 25A summary and
  the first-written 2/19 times.
- `att_arty_note`: add "**5 Div: registration 13:30-15:30 [15:00-17:00] 8 Feb; preparation 16:30-19:15 [18:00-20:45] after rain and
  fog; covering fire 22:00 [23:30] 10 min; assault-support fire from 22:20 [23:50]: 2 min, pause 5, 3 min, pause 2, 4 min, lift
  (jacar:C14110574900@1130-1131)**". The current "div arty from 12:30-13:30" (no zone stated) needs checking against this. Put the
  difference in `alt_ja`.
- `att_men_lo/hi` (basis): add "5 Div: Kawamura first landing wave about 1,500 men (jacar:C14110574800@1097-1098); two regiments in the
  first waves (42i right, 11i left), each ~2,600 by establishment".
- `j_losses`: add "5 Div: not given by action; Kawamura's first wave, held on sandbars, 'casualties mounting' under fire from the bank
  (jacar:C14110574900@1134); 11i (left wave) has the division's heaviest dead for the operation, 194 (jacar:C14110575400@1257)".
- `notes`: add "feints by a 21i bn at the causeway 22:30 7 Feb and 01:30 8 Feb drew ~1½ h of enemy MG and artillery fire
  (jacar:C14110574900@1130)".
- `alt_ja`: add "enemy opposite estimated at ~3,000 men, ~10 guns, many armoured cars on the 110 m height SW of Sarimbun
  (jacar:C14110574900@1124)".

**S35 Tengah airfield - Bulim (B)**
- `att_units`: J_5DIV;J_18DIV → **add J_21INF;J_42INF;J_11INF** (Harada's 21i took the airfield; Ando's 42i and Ichikawa's III/11i
  fought towards it).
- `notes` / `alt_ja`: add "**Tengah airfield taken by a 21i bn (Sasaki) at sunset 9 Feb, ahead of orders**; 21i with II/42i cleared
  the east end of Namazie Estate 09:30 [11:00]; III/11i met a superior enemy with several mortars and 'several tanks' at ms18 11:30
  [13:00] and drove it south 14:30 [16:00]; swamp turned it south (jacar:C14110574900@1135; jacar:C14110574900@1146)". The 'tanks' were
  probably carriers or armoured cars [?].

## Jurong Line and Bukit Panjang

**S37 Jurong Line (A)**
- `alt_ja`: add "5 Div: III/21i with tanks secured the Pengsiang bridge 1 km E of ms13 at **10:00 [11:30]** and took hill 156 at 11:30
  [13:00] 10 Feb; I/42i took hill 145 (jacar:C14110574900@1150)". This is earlier than the 25A summary's 14:30 for the river line and
  supports Kirby's "abandoned without a major attack".

**S38 Bukit Panjang - Bukit Timah road (A)**
- `att_units`: J_5DIV → **J_5DIV;J_21BDE;J_21INF;J_42INF;J_1TK** (Order 376: main effort Sugiura along the Tengah-Bukit Panjang road,
  1TK main body to Sugiura, jacar:C14110574900@1152-1157).
- `start` 19:15: keep. Add to `alt_ja`: "J attack begun **without waiting for dusk** after reports at 17:10 [18:40] of the enemy
  wavering; III/21i at the crossroads 1 km E of hill 80 at 19:00 [20:30]; 21i took hill 155 at 20:40 [22:10] and **Bukit Panjang at
  21:00 [22:30]** (jacar:C14110574900@1159; jacar:C14110574900@1166-1167)".
- `notes`: add "II/42i advance guard passed Bukit Panjang 23:00 [00:30] and with tanks broke three Bren posts of 50-60 men near ms 8.9 and
  8.7; point at the Bukit Timah junction ~03:00 [04:30] 11 Feb (jacar:C14110575000@1170)".
- `att_arty_note`: add "only one coy of II/3 FHA across by 16:30 [18:00] 10 Feb (jacar:C14110574900@1160)".

## Bukit Timah and the race course

**S40 Racecourse / Bukit Timah Rd (B)**
- `att_units`: add **J_21BDE;J_42INF;J_21INF;J_3TKGP**.
- `alt_ja`: add "5 Div: counter-attacks from 03:30 [05:00] 11 Feb; from 08:30 [10:00] violent artillery and mortar fire stalled 42i
  until night (jacar:C14110575000@1174); 12 Feb: I/42i on the heights S of the race course 07:00 [08:30], counter-attacks of **~700 with
  tanks** and **~400 with tanks** repelled (jacar:C14110575000@1185); Sugiura HQ at the race course 10:30 [12:00]". Kirby dates the
  Tomforce counter-attack to the 11th: is it the same attack the J report dates to the morning of the 12th?
- `j_losses`: add "5 Div whole operation: 564 dead, 1,272 wounded (jacar:C14110575400@1257); 42i 137 dead / 355 wounded, 21i 116 / 253".

**S45 Adam Rd - Sime Rd - Thomson Rd perimeter (A)**
- `att_units`: J_5DIV → **J_5DIV;J_9BDE;J_11INF;J_41INF;J_21BDE;J_42INF;J_21INF;J_3TKGP;J_1TK;J_6TK;J_5FA;J_3HFA**. Order 381 (12 Feb
  08:10 [09:40]) put 41i and the 3rd Tank Group under Kawamura for the main effort (jacar:C14110575000@1187).
- `att_tanks`: add "3TKGP (1TK, 6TK, Mukaida medium tanks) attached; 5 Div lost **2 medium tanks** in the whole operation
  (jacar:C14110575400@1260)".
- `att_arty_note`: add "5 FA (3 bns) + II/3 FHA; on 14 Feb Army and Guards artillery also fired for 5 Div; assault-support 18:20-18:30
  [19:50-20:00] 14 Feb, 2 bns (jacar:C14110575000@1213-1218); coast gun near △312 enfilading the division destroyed 13 Feb
  (jacar:C14110575000@1200-1201)".
- `alt_ja`: add "13 Feb: 5 Div calls it stalemate (交綏) under ever more violent enemy artillery and mortars; Club House 06:30 [08:00]
  (jacar:C14110575000@1198-1199) vs Kirby 'quiet 13th'. 14 Feb dusk attack 18:30 [20:00]; hill 130 20:15 [21:45], 160 22:30 [24:00];
  15 Feb 125 00:00 [01:30], △138 03:50 [05:20], 85 05:30 [07:00] (jacar:C14110575000@1219; jacar:C14110575100@1221)".
- `end` 1942-02-15T20:30: keep. Add to `notes`: "first enemy envoy on Sugiura's front 12:30 [14:00]; white flag on hill 125 16:30
  [18:00]; second envoy 17:00 [18:30]; 25A cease-fire received just before 18:30 [20:00]; 5 Div Order 389 at 18:30 [20:00]; 21i took
  hill 80 at 18:00 [19:30] (jacar:C14110575100@1227-1229)".
- `j_losses`: add "5 Div own units 2-15 Feb: 547 KIA + 16 DOW + 1 disease, 1,272 WIA, 6 missing (jacar:C14110575400@1257); by day not
  given".

**S53 Mandai Rd - Woodlands Rd junction (B, low confidence)**
- `att_units`: blank → candidate "**J_III_11 (or J_IGD)**". III/11i left the junction at the NW foot of hill 581 at 08:50 [10:20] on 11 Feb.
  Its 10th coy took hill 275 [?] at 09:10 [10:40] from about 100 enemy with Brens, and the bn reached north of hill 273 [?] at 12:30
  [14:00] (jacar:C14110575000@1175). This needs a map check of hills 273/275 against the 2/30 position before it is used.

## Battle-level (all island stands)

- `alt_ja` (S34-S45): 5 Div's own table gives KIA 547 against 542 in the 25A summary (frame 0973). Keep the summary figure for
  cross-division comparison and cite this one for 5 Div.
- Captures by 5 Div alone: 3,375 prisoners (112 officers), 21,450 rifles, 36 AT guns, 40 field guns, 600 lorries
  (jacar:C14110575400@1258).

## Rows for `units/strength_manual.csv`

The report has **no strength return**. Loss rows are offered in the same columns (`kind` = loss) for the coordinator to use or drop:

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
J_11INF,1942-02-15,jacar:C14110575400@1257,add,570,loss,stated,h,"2-15 Feb: 194 dead (8 off), 375 wounded (17 off), 1 missing",步一一
J_41INF,1942-02-15,jacar:C14110575400@1257,add,189,loss,stated,h,"2-15 Feb: 51 dead (4 off), 138 wounded (8 off)",步四一
J_21INF,1942-02-15,jacar:C14110575400@1257,add,370,loss,stated,h,"2-15 Feb: 116 dead (7 off), 253 wounded (12 off), 1 missing",步二一
J_42INF,1942-02-15,jacar:C14110575400@1257,add,494,loss,stated,h,"2-15 Feb: 137 dead (9 off), 355 wounded (18 off), 2 missing",步四二
J_5ENGR,1942-02-15,jacar:C14110575400@1257,add,89,loss,stated,h,"2-15 Feb: 25 dead, 63 wounded, 1 missing",工兵五
J_5FA,1942-02-15,jacar:C14110575400@1257,add,35,loss,stated,h,"2-15 Feb: 10 dead, 24 wounded, 1 missing",野砲五
J_5DIV,1942-02-15,jacar:C14110575400@1257,add,1842,loss,stated,h,"2-15 Feb own units: 564 dead, 1,272 wounded, 6 missing; excludes attached units",第五師團
```

## New stand candidates (C)

- **C: Kawamura landing, Sungei Kranji - Sungei Chi[?] mouth, 23:10 8 Feb.** A brigade landing delayed by sandbars and under enfilade
  fire. It is part of S34 unless the left landing faced a different Australian battalion (2/20?); check against the 2/20 diary.
- **C: Hills 130 / 160 / △138 (Bidadari - cemetery heights), 18:30 14 Feb - 05:20 15 Feb.** A set-piece night attack behind a 10-min
  assault-support fire. It could be split from S45 as the one J deliberate night assault of the island battle.

## For the user

- Is "戰車(裝甲車)" 84 in the capture table tanks, or carriers counted as tanks? Kirby's British tank strength on the island was small, so
  84 is probably carriers.
- The 25A summary and this report differ by 5 KIA. Which should be the canonical 5 Div figure?
