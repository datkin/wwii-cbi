# Proposed changes to `analysis/stands/stands.csv` from the 5th Division Southern Malaya combat report (JACAR C14110572800 to C14110574000)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.28); see `analysis/stands/CHANGELOG_jacar_div5_cr_south.md`. Applied with changes: S52 `att_units` J_9BDE;J_11INF (the railway force was the Kawamura/ex-Watanabe echelon, 11 Inf; Okabe/41 Inf joined only at Kluang), J_SUGIURA used for 21 Bde (no J_21BDE added), C_4ATKAUS not added to S24, several frame and time corrections (S23 0843, S33 0962, S46 bridges, S52 0908); loss rows written as `annotate` notes on the 1941-12-08 rows; S51 gains the MS 102 fuse-cutting match; no new stand. The text below is the proposal as written.

These are proposals only. `stands.csv`, `units/` and `docs/` have **not** been edited.

- **Citations:** `jacar:<ref>@<frame>`.
- **Times:** Malaya time, with Tokyo (as written) in brackets. Malaya = Tokyo − 1:30.
- **Format:** each item gives **field: current → proposed** and the evidence.
- **Priority:** **A** = a fix to a number or time; **B** = a note, unit or alternative figure; **C** = a new stand candidate.
- `outcome` is never touched. Japanese figures that conflict with the current row go to `alt_ja`.

**Scope.** The report covers the trunk road and railway from Kuala Lumpur to Johore Bahru, 13 Jan - 1 Feb 1942 (S22-S24, S32, S33,
S46, S48, S51, S52, S54). It does not cover the coast (S25-S30, Guards Div) or Mersing/Nithsdale (S31, S47; 18 Div), except that the
Saeki Det met the Koba Det north of Jemaluang at 17:30 (19:00) 28 Jan (jacar:C14110573600@0969). The Japanese loss table is for the
whole period and **not by action**; the only action-level loss figures are for Gemencheh/Gemas and one platoon at Mengkibol.

## S22 Gemencheh bridge ambush / S23 Gemas forward position

**`j_losses` (A, both stands)**
- Current S22: "'large numbers killed or wounded' (kirby1:5189), unquantified; 2/30 claims ... 350-400 ... ~600 ... ~800".
- Proposed: add first "**J: Mukaida Det, from the evening of 14 Jan, fighting ~14 km W of Gemas: about 20 killed and about 60 wounded
  and sick; part of 4th Field Hospital rushed forward** (jacar:C14110573300@0835)".
- The figure covers 14 Jan evening to 15 Jan (written on 15 Jan), so it spans S22 and the morning of S23. Put it on S22 and cite it in
  S23 `notes` as "J total for S22 + early S23". Put the conflict in S22 `alt_ja`: "J ~20 k + ~60 w/sick (Mukaida Det, 14-15 Jan) vs
  2/30 claims 350-800".

**`end` (B, S23)**
- Current: 1942-01-15T15:15.
- No change. Add to `alt_ja`: "J: the Mukaida Det, joined by the Hanawa advance party, broke through by a dusk attack of infantry,
  tanks and artillery and **entered Gemas 20:30 (22:00) 15 Jan**; at 07:30 (09:00) 16 Jan it waded the river S of the blown bridge E of
  Gemas (jacar:C14110573300@0842-0843)".

**`att_units` (B, S23)**
- Add J_5DIV advance party: "Hanawa advance party (II/42i less a coy, 8/5 FA) arrived and joined the attack on 15 Jan
  (jacar:C14110573300@0836-0837)". Unit id J_42INF exists.

## S24 Batu Anam / Paya Lang

**`end` (B)**
- Current: 1942-01-19T06:00.
- Add to `alt_ja`: "J: the Miyake[?] Bn broke into the position NW of Batu Anam 22:00 (23:30) 18 Jan and attacked at 05:30 (07:00)
  19 Jan; **Hanawa Bn took Batu Anam 09:00 (10:30) 19 Jan** (jacar:C14110573400@0863)". Fits a withdrawal during the night.

**`def_units` (B)**
- Add to `notes`: "J Order of 19 Jan names the defenders at Batu Anam as 'the anti-tank regiment of the 8th Australian Division' [2/4
  A-Tk Regt] (jacar:C14110573400@0866)." C_4ATKAUS is already on S23; check whether it belongs on S24.

**`demolition` (B)**
- Add: "J: Gemas river bridge E of Gemas (50 m) repaired by No. 2 Engr Gp under shellfire, finished 19:00 (20:30) 18 Jan
  (jacar:C14110573300@0860); Buloh Kasap bridge (~30 m, 5 m high) blown, footbridge 05:00 (06:30) 20 Jan, vehicle bridge 14:30 (16:00)
  20 Jan (jacar:C14110573400@0864; jacar:C14110573400@0883)".

## S51 Labis cutting ambush / S52 Paloh railway

**S51 `alt_ja` (B)**
- Add: "J 21 Jan: Saeki and Andō forces crossed **six demolished bridges** after Segamat and met an enemy holding about 10 km N of
  Labis (jacar:C14110573400@0887); no Japanese loss stated". Too vague to change any field.

**S52 `att_units`, `notes` (B)**
- Current: att_units blank; "Japanese moving down the railway, unit not identified".
- Proposed `att_units`: **J_9BDE;J_41INF** (Kawamura force, Okabe echelon) — the Order of 21 Jan sends the Kawamura echelon down the
  railway from Labis on foot, with a mountain-gun company and an engineer company (jacar:C14110573400@0889-0891).
- Add to `notes`: "J: an enemy at Paloh with armoured cars was cut off 21:00 (22:30) 23 Jan (jacar:C14110573400@0907); the Kobayashi
  column beat ~100 enemy 5 km W of Paloh 15:30 (17:00) 23 Jan (jacar:C14110573500@0917)". Conf m.

## S46 Ayer Hitam north approach / Sungei Sembrong

**`start` (B)**
- Current: 1942-01-25T08:00.
- Add to `alt_ja`: "J: on 24 Jan the Sasaki Bn attacked an enemy with 3 mortars on the hills SE of MS 63 at 13:00 (14:30) and took
  Hill 170; **at the same time it was counter-attacked by 12-13 'tanks' [probably carriers; 2 Loyals had 5], beat them off and captured
  two**, then took Hill 233 S of MS 61 at dusk (jacar:C14110573500@0917-0918)." The 2/30 and 2/26 logs record only bombing on 24 Jan.

**`end`, `alt_ja` (B)**
- Current: 1942-01-25T21:00 (Sembrong bridge blown).
- Add: "J: Harada force night attack from 01:30 (03:00) 26 Jan; **Ayer Hitam taken 04:00 (05:30)**, Order says 04:20 (05:50)
  (jacar:C14110573500@0930-0931)". The attack fell on an empty or rearguard position.

**`demolition` (B)**
- Add: "J: Ayer Hitam bridges (MS 60, ~50 m) repaired by 15th Indep Engr 15:30 (17:00) and 20:00 (21:30) 26 Jan, ~11.5-16 h after
  capture (jacar:C14110573500@0943-0944)".

## S33 Namazie Estate / MS 42-44

**`alt_ja` (B)** — the current entry (campaign summary 0820) is confirmed. Add:
- "J 5 Div: Hanawa Bn attacked Simpang Renggam 14:30 (16:00) 27 Jan, **enemy ~500 with 6 guns and ~10 mortars**, taken by 20:00
  (21:30) (jacar:C14110573500@0949)."
- "28 Jan: Andō force attacked three lines between MS 42 and 40 at 09:30 (11:00); **six heavy mortars on the heights E of MS 40**;
  Misō[?] Bn held the right-flank strongpoint 17:00 (18:30); Hill 148 taken 16:10 (17:40) (jacar:C14110573500@0959-0960)."

**`att_units` (B)**
- Add J_21BDE;J_42INF (Andō force) — the Sugiura force is 21 Bde with 42i leading here (jacar:C14110573500@0958). Keep J_SUGIURA.

## S32 Layang Layang (22 Ind Bde isolated)

**`alt_ja` (B)**
- Add: "J: Kawamura force (Ōmoto[?] Bn) reached the junction 3 km NW of Layang Layang 03:30 (05:00) 28 Jan (jacar:C14110573500@0954);
  ~500 enemy with 2 field guns and 4 mortars S of the railway routed by 16:30 (18:00) 28 Jan (jacar:C14110573600@0963); on 29 Jan
  the Tomono[?] Bn (Okabe force, 41i) struck in flank 400-500 enemy withdrawing along the railway N of Sedenak and scattered them
  (jacar:C14110573600@0968)."
- Add `att_units`: J_41INF (Okabe force) alongside J_9BDE.

## S54 30 MP trunk road N of Kulai

**`alt_ja` (B)**
- Add: "J: Miyamoto Bn passed MS 31 07:10 (08:40) 29 Jan; **counter-attack by ~1,000 at MS 30, 11:20 (12:50), repulsed**
  (jacar:C14110573600@0967); enemy second line to MS 29 with guns at MS 26 (4), near Sedenak (4) and mortars at MS 28 (4); our artillery
  silenced them 22:00 (23:30) (jacar:C14110573600@0971; jacar:C14110573600@0973); **the enemy at MS 29 withdrew at 22:30 (midnight) 29/30 Jan under the fire of the
  field-gun and medium battalions** (jacar:C14110573600@0977; jacar:C14110573600@0984)" vs 2/26 withdrawal 19:15.

**`demolition` (B)**
- Add: "J: 5 demolished road bridges MS 36-34 and 2 MS 34-31 (jacar:C14110573600@0968); road repaired to MS 33 by 02:30 (04:00) 30 Jan,
  three demolitions MS 31-27 (jacar:C14110573600@0978)".

## S48 Johore Bahru Causeway bridgehead

**`alt_ja` (B)**
- Add: "J: Kulai entered 02:10 (03:40) 31 Jan, no enemy at MS 19 (jacar:C14110573600@0987); the division learned at 09:35 (11:05) that
  the Causeway was down, aircraft reporting **two breaches** (jacar:C14110573600@0989); Harada force occupied the heights 4 km NW of
  Johore Bahru without resistance 15:25 (16:55) (jacar:C14110573600@0993)."
- `att_units` current blank → proposed **J_5DIV;J_21BDE;J_21INF** (Harada force = 21i), with J_9BDE on the railway.

## New stand candidates (C)

1. **Buloh Kasap - Segamat river, 19-21 Jan** (trunk): enemy rear position at Buloh Kasap with ~2 batteries W of Segamat and several
   mortars; Buloh Kasap bridge blown; held until before dawn 21 Jan (jacar:C14110573400@0864; jacar:C14110573400@0887). Attackers
   J_9BDE, J_SAEKI, J_42INF (Andō, from Jementah). Check against 27 Bde and 2/29 diaries before adding.
2. **MS 86 - MS 76 north of Labis, 22-23 Jan** (trunk): two positions with ~8 guns; first taken 19:00 (20:30) 22 Jan, second before dawn
   23 Jan, a third at MS 76 broken by night attack; two bridges blown at MS 81 (jacar:C14110573400@0897; jacar:C14110573400@0903).
   Attacker J_21INF (Harada). Defender probably 9 Ind Div rearguard; not identified in the report.
3. **Kluang, 25 Jan** (kluang axis): enemy estimated a dozen-odd guns; counter-attack on the Ōmoto[?] Bn repulsed 12:00 (13:30); Kluang
   taken 21:45 (23:15) 25 Jan by the Watanabe force (jacar:C14110573500@0922; jacar:C14110573500@0926; jacar:C14110573500@0937).
   Attacker J_9BDE, J_11INF.

## Strength rows for `units/strength_manual.csv`

The report has **no strength figures** for this period. Only loss annotations can be given; men left blank.

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_5DIV | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | losses 13 Jan-1 Feb, 5 Div units only: 353 dead (19 offrs + 315 men k, 17 dow, 2 disease), 550 w (31 offrs), 1 missing | 第五師團 |
| J_41INF | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | 13 Jan-1 Feb: 125 dead (7 offrs), 131 w | 歩兵第四十一聯隊 |
| J_21INF | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | 13 Jan-1 Feb: 102 dead (5 offrs), 162 w, 1 missing | 歩兵第二十一聯隊 |
| J_11INF | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | 13 Jan-1 Feb: 65 dead (2 offrs), 117 w | 歩兵第十一聯隊 |
| J_42INF | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | 13 Jan-1 Feb: 40 dead (2 offrs), 89 w | 歩兵第四十二聯隊 |
| J_5RECON | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | 13 Jan-1 Feb: 6 dead, 14 w | 搜索第五聯隊 |
| J_5FA | 1942-02-01 | jacar:C14110574000@1013 | add | | after_loss | stated | h | 13 Jan-1 Feb: 7 dead, 15 w | 野砲兵第五聯隊 |
| J_MUKAIDE | 1942-01-15 | jacar:C14110573300@0835 | add | | after_loss | stated | m | ~20 k, ~60 w and sick, evening 14 Jan to 15 Jan W of Gemas | 向田支隊 |
| J_1TK | 1942-02-01 | jacar:C14110574000@1016 | add | | after_loss | stated | m | tanks lost 13 Jan-1 Feb (all 5 Div incl. attached): 2 medium, 2 light | 戰車 |

## For the user

- The loss table is for 20 days and the whole division, so it cannot be split by stand. Per day it averages ~18 dead and ~28 wounded.
  The heaviest regimental losses are 41i (Gemas, Kluang, railway) and 21i (Ayer Hitam to Kulai).
- The 1 Tank Regt and other attached units are **not** in the casualty table but **are** in the captures, expenditure and vehicle-loss
  tables.
- The "12-13 tanks" of 24 Jan near MS 61-63 must be carriers or armoured cars; worth checking the 2 Loyals and 2/30 accounts.
- The Japanese times of withdrawal (MS 29 at midnight Tokyo, Segamat before dawn) are mostly later than the Australian logs by 1-3 h;
  the Japanese learn of a withdrawal when they move in.
