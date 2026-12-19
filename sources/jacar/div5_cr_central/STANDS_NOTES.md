# Proposed changes to `analysis/stands/stands.csv` from the 5th Division combat report, central Malaya (JACAR C14110571200–572600)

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

## S15 Batang Berjuntai / Sungei Selangor (B)
- `att_units`: J_III_11;J_4GDS — the 5 Div report calls the force the **Ichikawa Det** (市川支隊) [unit id: check whether Ichikawa = I/11 or III/11; Shiba Bn is III/11 at Tanjong Malim on 8 Jan (jacar:C14110572000@0719), so J_III_11 here may be wrong].
- `alt_ja`: add "J: Ichikawa Det surprised ~60 resting enemy 03:00 (04:30) 5 Jan; Batang Berjuntai bridges already blown (jacar:C14110572000@0680-0681); 03:00 (04:30) 7 Jan enemy crossed near Kuala Selangor with ~10 AFV[?] and ~200 with 6 guns attacked from Batang Berjuntai; J counter-attack at noon; own crossing postponed to night 8/9 Jan for lack of materials (jacar:C14110572000@0710-0711)". The S15 `demolition` (bridges destroyed morning 6 Jan, Kirby) conflicts with J 'already blown' on 5 Jan.

## S17 Rawang / Serendah (B)
- `alt_ja`: add "5 Div: Watanabe Force night attack on Serendah 04:30 (06:00) 10 Jan; British left KL on 10 Jan per locals (engr patrol 14:30 (16:00) 11 Jan); Andō Force crossed the broken bridge 3 km NW of Rawang 19:30 (21:00) 11 Jan; KL occupied ~22:30 (midnight) 11 Jan (jacar:C14110572100@0737, 0747, 0773; C14110572300@0777)".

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

## For the user
- `outcome` of S11 and S14 is unaffected; nothing here argues for a change.
- The annex "戦車(装甲車) 54[?]" captured is probably Bren/universal carriers, not tanks; worth reconciling with the 25 Army Slim River summary (68 AT guns, 6 AA guns captured at S13+S14).
- 市川支隊 (Ichikawa) vs 柴大隊 (Shiba, III/11): which battalion of 11 Inf went to Kuala Selangor needs checking against JM-54 before S15's `att_units` is touched.
