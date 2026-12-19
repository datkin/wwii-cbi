# Proposed changes to `analysis/stands/stands.csv` from the 5th Division combat report, central Malaya (JACAR C14110571200–572600)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.27); see `analysis/stands/CHANGELOG_jacar_div5_cr_central.md`. Applied with changes: unit ids unchanged (no J_II_11; J_III_11 not added to S12/S17), loss rows written as `annotate` notes on the 1941-12-08 rows, S11 `j_losses` appended not replaced, flank and artillery items in `notes`; no new stand. The text below is the proposal as written.

These are proposals only: stands.csv and units/ have **not** been edited. Citations use `jacar:<ref>@<frame>`. Times are Malayan local time with the report's Tokyo time in brackets. Each item gives **field: current → proposed**, then the evidence. Priority: **A** = a time or number fixed by the division's own account; **B** = a note or added unit; **C** = new stand candidate.
Caveat: this is the divisional report, written after 12 Jan from unit reports; its times for its own HQ moves and orders are exact, times at the front are as reported to division (the lessons section itself warns that front-line reports were over-optimistic, jacar:C14110572400@0779-0780).

## S10 Gopeng – Dipang (B)
- `att_units`: J_5DIV;J_TKBN5 → **J_5DIV;J_9BDE;J_41INF;J_TKBN5** — Kawamura Force (9 Bde, 41 Inf: Miyamoto, Tomono, Ōmoto Bns) led; Tomono Bn on bicycles beat 2 armoured cars S of Gopeng before dawn 29 Dec (jacar:C14110571800@0584).
- `alt_ja`: add "J: Gopeng taken before dawn 29 Dec; attack on hill 3 km S of Gopeng from 03:30 (05:00 Tokyo); front broke through at Kg Tunggal/MS 73 ~19:00 (20:30) 29 Dec; Div arty 2nd and 8th Btys fired 17:30–18:45 (19:00–20:15) (jacar:C14110571800@0584-0586)".
- `demolition`: add "J: Kuala Dipang bridge repaired 18:30 30 Dec – 12:00 31 Dec (20:00–13:30 Tokyo), 17.5 h; second blown bridge 2 km S by one engineer coy in 8 h (jacar:C14110571800@0616; C14110571900@0626)".

## S11 Kampar (A)
- `end`: 1942-01-02T21:00 — keep. **J confirms**: enemy withdrew after dark 2 Jan; Marudai Bn with the tank coy occupied Kampar ~22:30 2 Jan (midnight Tokyo) (jacar:C14110571900@0656-0657).
- `att_tanks`: "used from 1 Jan (jm54:767), number not stated" → add "**one medium-tank coy put under Kawamura 09:30 (11:00 Tokyo) 1 Jan** (jacar:C14110571900@0630)".
- `def_atk_guns` / notes: add "J estimate: 4 batteries (apparently 3 guns each) with good OPs; several lines with 'countless' wire belts (jacar:C14110571900@0629; C14110572400@0780)".
- `flank_threat`: add "J: Hanawa Det (II/42) ordered 08:30 (10:00) 30 Dec by Op Order 263[?] to go by 40 folding boats down the Sungei Kinta from Tanjong Tualang to cut the road S of Kampar; Watanabe Det (11 Inf) landed Hutan Melintang night 1/2 Jan; Yoshida Bn (Guards) in Telok Anson 09:10 (10:40) 2 Jan (jacar:C14110571800@0598-0608; C14110571900@0634, 0641)".
- `j_losses`: "'heavy losses at Kampar' (jawiki…, low conf)" → **"5 Div total 26 Dec–12 Jan: 143 dead (130 KIA/DOW), ~351 WIA; of which 41 Inf 47 dead/121+ WIA, most at Kampar; engineers 10+ cas at the bridge 2 km N of Kampar 1 Jan (jacar:C14110572600@0786; C14110571900)"**. Note that the annex is the whole period, not Kampar alone; 41 Inf fought little else after Gopeng.
- `alt_ja`: add "J lessons: at 11:00 (12:30) 2 Jan a report that the leading bn had taken the first line made Div think it was at the NW edge of Kampar; in fact it had not moved since morning, only one company held the high ground S of the railway 1 km N of Kampar (jacar:C14110572400@0779)". Supports the stand's 'held' character until the ordered withdrawal.

## S12 Telok Anson – Changkat Jong (B)
- `att_units`: add **J_III_11** only if Ichikawa was not III/11 [check: in this report Ichikawa Det goes to Kuala Selangor and Shiba Bn is III/11, jacar:C14110572000@0719]. Watanabe Det main body left Hutan Melintang 20:30 (22:00) 2 Jan for the Telok Anson–Sungkai road; enemy facing Yoshida Bn withdrew 06:40 (08:10) 3 Jan (jacar:C14110571900@0643, 0661-0662).
- `alt_ja`: add "J: Watanabe Det sailed from Lumut in 2 daihatsu, 3 shohatsu, ~60[?] native craft; attacked at the Bernam mouth by patrol boats and 3 aircraft 19:30 (21:00) 1 Jan, 2 lightly wounded (jacar:C14110571900@0633)".

## S50 Tapah rearguard (B)
- `att_units`: (blank) → **J_42INF;J_6TK** (Marudai Bn I/42 with the tank coy) — 12:50 (14:20 Tokyo) 3 Jan beat armoured vehicles in the defile 4 km NW of Tapah, then guns/mortars on the high ground; 14:10 (15:40) at 2 km NW of Tapah; enemy ~4 btys + mortars on the Tapah R. left bank (jacar:C14110571900@0658).
- `demolition`: add "J: Tapah bridge — foot crossing made in ~1 h from 05:30 (07:00) 4 Jan; full bridge 11:30 4 Jan – 15:10 5 Jan (13:00–16:40 Tokyo), ~27.5 h (jacar:C14110571900; C14110572000@0674-0676)". [frames for the full-bridge time: see events.csv]

## S13 Trolak (A, confirmation)
- `alt_ja`: add "5 Div report: 10 medium tanks + 1 rifle coy + engr pl broke 7 lines over 6 km (5 with wire) in 3 h from 03:30 (05:00); Trolak ~06:40 (08:10) (jacar:C14110572000@0699)" — agrees with the 25 Army summary already cited (C14110759300@0882). `att_tanks`: no change (the report says 10 medium tanks, consistent).
- `j_losses`: "J gives none" → add "5 Div annex: **1 medium tank lost** 26 Dec–12 Jan (jacar:C14110572600@0790)" — conflicts with Kirby's 3+ tanks destroyed/disabled; disabled-and-recovered tanks may not count as 損耗.

## S14 Slim River (B)
- `alt_ja`: add "5 Div report: medium tanks alone at Slim bridge, held from 12:00 (13:30); claim 2 inf bdes, 3 arty regts (46 guns), ~100 vehicles[?] destroyed; 28 Bde identified as the second line (jacar:C14110572000@0699-0701); citation section credits Andō Force with 'destroying two brigades' (jacar:C14110572500@0783)". Same 12:00 'held since' time as the 25 Army summary.

## S15 Batang Berjuntai / Sungei Selangor (A for the crossing time, B otherwise)
- `att_units`: J_III_11;J_4GDS → **J_II_11 (missing id);J_4GDS** — the 5 Div report calls the force the **Ichikawa Det** (市川支隊), and the 11 Jan sketch labels it "1500/11 到着 (Ⅱ/11i)" at Rawang (jacar:C14110572100@0771), while Shiba Bn, which went straight down the trunk road, is Ⅲ/11 (jacar:C14110572000@0719; C14110572100@0750, 0771 "1800/11 通過 (Ⅲ/11i)"). `units/units.csv` has no J_II_11; J_III_11 is labelled "III/11 (Ichikawa)". Missing id: **J_II_11** (II/11th Bn, Ichikawa Det).
- `alt_ja`: add "J: Ichikawa Det surprised ~60 resting enemy 03:00 (04:30) 5 Jan; bridges already blown (jacar:C14110572000@0680-0681); 03:00 (04:30) 7 Jan enemy ~200 with 6 guns and ~10 AFV[?] attacked from Batang Berjuntai (jacar:C14110572000@0710-0711); **J crossing night 8/9 Jan** (prepared for about midnight 8 Jan Tokyo, jacar:C14110572000@0719) upstream of the bridge 4 km NE of Batang Berjuntai, by the morning of 9 Jan ~2 km SW of the bridge; enemy ~200 with mortars, artillery silent; the cut-off enemy at the crossing resisted, then fell back toward Batang Berjuntai, ~50 mopped up (jacar:C14110572100@0729-0730); the detachment's bicycles were ferried on 10 Jan and it left for Rawang 11:30 (13:00) 10 Jan (jacar:C14110572100@0738)".
- `end`: 1942-01-10T00:00 — keep (Kirby's "J crossed unopposed night 9/10"); the J crossing a day earlier goes into `alt_ja` above as a conflict. If the user prefers J: end → **1942-01-09T06:00** (≈ 07:30 Tokyo, "this morning").
- `demolition`: add "J: 9 Jan, 10 folding boats of the 21st River-Crossing Material Coy were sent to Rasa, not to the Selangor; Ichikawa's crossing used local means (jacar:C14110572100@0731-0732)" [low value; optional].

## S16 Klang bridge / Batu Tiga (B)
- `alt_ja`: add "5 Div (as known to it): part of the Guards reached the area N of Klang ~14:30 (16:00) 10 Jan and part of its seaborne force was landing near Morib at about the same time (Op Order 305, jacar:C14110572100@0741); 11 Jan air report: Kokushi Det main body moving E on foot and bicycle from ~4 km NE of Klang, its boat force landing near Port Swettenham 09:30 (11:00) (jacar:C14110572100@0748); ~12:30 (14:00) 11 Jan pursuing E through 'Kampong Dengkil'[?] ~30 km SE of Klang (Op Order 308, jacar:C14110572100@0751)". Fits the stand's end (01:00 11 Jan) and Kirby's II/4 Gds landing on the afternoon of 10 Jan; "Morib" on 10 Jan vs Port Swettenham on 11 Jan may be two landings or one place misreported — second-hand in this report (conf m).
- `att_units`: J_4GDS — keep (5 Div calls it 國司支隊, the Kokushi Det = 4 Gds).

## S17 Rawang / Serendah (A)
- `att_units`: J_5DIV;J_11INF → **J_5DIV;J_11INF;J_III_11;J_6TK** — Watanabe Force led with a 6 Tk medium-tank coy sent forward from early 10 Jan (jacar:C14110572100@0731-0732); Shiba Bn (III/11) took the direct road to KL on 11 Jan (jacar:C14110572100@0750). Add J_II_11 (Ichikawa) once the id exists: it fought W of Rawang on 10 Jan (below).
- `alt_ja` (replace the earlier draft): "5 Div: Watanabe Force entered Sungei Tempayan by night attack 21:30 (23:00) 9 Jan; night attack on Serendah 04:30 (06:00) 10 Jan; at 11:50 (13:20) held at the S end of Serendah and a line ~700 m S by crossfire from an enemy with guns and tanks; then drove it off and pursued on Rawang (jacar:C14110572100@0733, 0737-0738); evening 10 Jan near Simpang Sungei Choh: **27 enemy dead counted, 5 POW, 6 tanks [AFV], 6 guns, 10 MG, 59 automatic rifles captured** (jacar:C14110572100@0749-0750); Rawang occupied 04:30 (06:00) 11 Jan; Shiba Bn past the demolition 6 km SE of Rawang 08:30 (10:00) (jacar:C14110572100@0750); Ichikawa Det (II/11) fought an enemy of unknown strength with 5 mortars and 5 tanks at the fork 7 km W of Rawang from 16:00 (17:30) 10 Jan until it withdrew ~22:30 (midnight) (jacar:C14110572100@0738); Watanabe Force into KL ~18:30 (~20:00) 11 Jan (jacar:C14110572100@0758, 0771)". The Simpang Sungei Choh haul is larger than the 11 Inf 3 Coy diary's "3 AFVs, 3 AT guns, 4 lorries" (jacar:C14110584600@1392) and is the regiment-level count for the same night pursuit.
- `demolition`: add "J: Serendah bridge repaired by 15 Ind Engr Regt, complete 07:00 (08:30) 11 Jan, ~24 h after it was blown (11 Inf diary) (jacar:C14110572100@0760); bridge 7 km SE of Rawang thoroughly demolished: 1 coy of 5 Engr Regt sent ahead by bicycle repaired it 11:00–20:00 (12:30–21:30) 11 Jan, troops went round by a bypass to the N; all demolitions to KL repaired by 21:30 (23:00) 11 Jan (jacar:C14110572100@0759-0760, 0771)".
- `c_losses`: no change (J figures above are captures and counted dead, not a C loss figure).
- **KL time correction** to the earlier draft of this file: KL was entered ~18:30 Malaya (~20:00 Tokyo) 11 Jan per the day narrative and sketch, not "~22:30 (midnight)"; the 夜半 of the summary page (jacar:C14110572300@0777) means "in the night".

## Strength rows for `units/strength_manual.csv`
The report has no unit strengths; it has losses only. Proposed `loss` rows (kind = casualties, period total):
```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
J_41INF,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,47,dead,annex table 1 (KIA 2 off + 37 men; DOW 6; illness 2),med,period total; mostly Kampar,歩兵第四十一聯隊
J_41INF,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,121,wounded_men,annex table 1 (officers illegible),med,period total,歩兵第四十一聯隊
J_42INF,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,37,dead,annex table 1 [total cell ?],med,Kampar+Trolak/Slim,歩兵第四十二聯隊
J_42INF,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,111,wounded,annex table 1 (3[?] off + 108 men),med,,歩兵第四十二聯隊
J_11INF,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,27,dead,annex table 1,med,,歩兵第十一聯隊
J_11INF,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,42,wounded_men,annex table 1 [?],low,,歩兵第十一聯隊
J_5ENGR,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,19,dead,annex table 1 [?],med,bridge work under fire,工兵第五聯隊
J_5DIV,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,143,dead,annex table 1 total (KIA 120; DOW 16; illness 7),med,incl. attached units,第五師團
J_5DIV,1942-01-12,jacar:C14110572600@0786,central Malaya 26 Dec-12 Jan,351,wounded,annex table 1 (14[?] off + 337[?] men),med,incl. attached units,第五師團
```

## Candidate new stands (C)
- **C: Kampong Pulai counter-attack, 28 Dec** — enemy with 3 AFVs and 4[?] guns counter-attacked from the south and was repulsed; 1 AC burned by an AT gun (jacar:C14110571800@0577). Small; could be folded into S10.
- **C: Tanjong Malim, 8 Jan** — enemy with 4 mortars 1 km N of Tanjong Malim beaten in the afternoon; town entered 16:00 (17:30) (jacar:C14110572000@0719). A delaying action between S14 and S17.

- **C: Kuala Kubu – Ulu Yam rearguards, 9 Jan** — enemy ~150 withdrawing, blowing bridges and laying mines; Watanabe Force at Kerling 07:30 (09:00), Kuala Kubu 09:55 (11:25), Ulu Yam 15:30 (17:00), then held N of Sungei Tempayan by an enemy with guns until the night attack 21:30 (23:00) (jacar:C14110572100@0728-0729, 0733). Fields: axis trunk; def_units unknown (11 Ind Div rearguards); att_units J_11INF;J_6TK; start 1942-01-09T07:30; end 1942-01-09T21:30; demolition "bridges N and S of Kerling repaired in 5–6 h by one engineer coy each" (jacar:C14110572100@0733-0734); outcome withdrew_ordered [to be checked against Kirby/Prasad].
- **C: fork 7 km W of Rawang, 10 Jan (Ichikawa Det)** — enemy with 5 mortars and 5 tanks [carriers/AFV] held the Ichikawa Det (II/11) 16:00–22:30 (17:30–24:00 Tokyo), then withdrew; broken bridge crossed by raft next morning (jacar:C14110572100@0738, 0750). Probably the Kuala Selangor force's withdrawal route to Rawang; def_units unknown. Could be folded into S15 or S17.
- **C (not a fight): Left Flank Det jungle hook, 11 Jan** — a 41 Inf bn less 2 coys with jungle-clearing tools left Ulu Yam early, cut through jungle 10 km S of Ulu Yam Bharu by 14:30 (16:00) and reached the state boundary 16:00 (17:30), then was recalled (jacar:C14110572100@0748-0749, 0758). A calibration point for off-road movement in primary jungle (see LEDGER_NOTES), not a stand.

## For the user
- `outcome` of S11 and S14 is unaffected; nothing here argues for a change.
- The annex "戦車(装甲車) 54[?]" captured is probably Bren/universal carriers, not tanks; worth reconciling with the 25 Army Slim River summary (68 AT guns, 6 AA guns captured at S13+S14).
- 市川支隊 (Ichikawa) vs 柴大隊 (Shiba, III/11): answered by the 11 Jan sketch — Ichikawa = II/11 (see the last items below).
- **Ichikawa Det = II/11 (not III/11).** Question: re-label J_III_11 or add J_II_11? Options: (a) add J_II_11 "II/11 (Ichikawa)" and relabel J_III_11 "III/11 (Shiba)"; (b) leave units.csv until JM-54 is checked. Recommendation: (a) — the 5 Div sketch is explicit (jacar:C14110572100@0771) and consistent with Shiba Bn = III/11 on 8 and 11 Jan.
- **向田支隊.** The detachment that units.csv calls J_MUKAIDE is written 向田 (Mukōda/Mukaida) throughout Army Op Order 102 and 5 Div Op Order 307 (jacar:C14110572100@0762-0764, 0768); JM-54's "Kouda" is another reading of the same characters. Recommendation: keep the id, change the label to "Mukōda (向田) Det".
- S15 end: J says the Selangor was crossed on the night of 8/9 Jan, Kirby night 9/10. Recommendation: keep Kirby in `end`, J in `alt_ja`, until Prasad/Moir's force is read.
