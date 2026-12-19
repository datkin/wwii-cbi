# 2/12 Field Company RAE war diary (AWM52 5/13/12/6 and 5/13/12/5), Dec 1941 – Feb 1942: extraction

Source:
- AWM52 5/13/12/6, Jan–Feb 1942: AWM2020.71.2381, 37 pp. Cited `awm52-2-12fdcoy:pNN`.
- AWM52 5/13/12/5, Aug–Dec 1941: AWM2020.71.2380, 162 pp. Cited `awm52-2-12fdcoy:dec-pNN`.

Both PDFs are at `cache/uploads/awm52/2-12FdCoy/` (git-ignored). Page numbers are PDF pages. Times are Malayan local (GMT+7:30). Tokyo = Malaya + 1:30.
Mileposts ("m") on the trunk road are the road milestones counted from Johore Bahru. On the Gemas–Tampin road they are counted from Seremban.

## Files

| File | Content | Header |
|---|---|---|
| `transcript.md` | Jan–Feb 1942 typescript, pp.2–37, verbatim (serials (1)–(161) Jan, (1)–(112) Feb). Dec 1941 log (dec-pp130–132) summarised one line per day, with the Dec field-return totals. | – |
| `page_map.csv` | All 37 + 162 pages. Jan–Feb pages as integers; Aug–Dec pages as `dec-pN`. Aug–Oct logs, routine orders and returns are classified from thumbnails only. | `page,kind,date,note` |
| `events.csv` | 46 typed events, Dec 1941 – Feb 1942. | `date,time_local,place,type,detail,quantities,page,conf` |
| `demolitions.csv` | 51 demolitions: blown, failed, not fired or prepared only. Gemas, Segamat–Labis, Paloh rd, Ayer Hitam–Senai–Tebrau and Singapore Island. | `date,time_local,place,milepost_or_grid,object,object_type,length_or_span,charge,ordered_by,fired_by,result,last_troops_over,notes,page,conf` |
| `strengths.csv` | Dec 1941 field returns (AF W.3008/3009) and the diary strength figures 31 Jan and Feb. `battery` = "Coy". | `date,battery,officers,ors,guns_2pdr,guns_75mm,notes,page` |
| `STANDS_NOTES.md` | Proposals for `analysis/stands/stands.csv` and `units/strength_manual.csv`. Nothing has been applied. | – |

## What the file contains

- **Jan–Feb 1942 (5/13/12/6).** A clean typescript in C.2118 layout with numbered serials, each initialled "JAS". Every sheet is signed by Maj J.A.L. Shaw (OC).
  **Status: a fair copy made in captivity, not the original log.** Serial (67) of 11 Feb records that Coy HQ "destroyed records, books, messages, war diary
  copies" (p.32), and the text runs to 27–28 Feb at Selarang (p.37). The times are given to the minute for each demolition and refer to appendices A–O
  (technical details of each demolition). That suggests it was typed from a surviving notebook or log, so the times are near-contemporary.
  The appendices are **not** in the file.
- **Dec 1941 (in 5/13/12/5).** A contemporary typescript log of three pages (dec-pp130–132), initialled "B" (Capt Bourne, 2 i/c).
  Weekly field returns for officers and other ranks are at dec-pp133–152. An appendix defining SPRING EAST is at dec-p153. Routine Orders Nos 246–252 (1–7 Dec) are at dec-pp154–162.
- **Aug–Nov 1941.** Short monthly logs (dec-pp2–4, 45, 94–95), Routine Orders and field returns. These are page-mapped only, as the brief asked.

Legibility: the Jan–Feb typescript is good throughout and was transcribed in full, with 5 `[?]` and 2 `[illeg]`. The Dec log is good. The manuscript figures on the field returns are good.
The Aug–Oct Routine Orders are faint carbons; they were not read.

## (a) Day-by-day summary

| Date | Summary | Cite |
|---|---|---|
| 1–7 Dec 41 | Kota Tinggi, then Kluang. SPRING EAST 1450 on 2 Dec; Kota Tinggi bridge handed to the JVE. RAFFLES 1715 on 6 Dec; move to Kluang. | dec-p130 |
| 8–13 Dec | Bridge demolition canisters loaded. Kahang aerodrome mined 11–13 Dec with 2/29 Bn; the RAF then chose aerial bombs, and the CRE ruled RAE not responsible. | dec-p130–131 |
| 14–31 Dec | Demolition plans for every bridge on the Kahang–Jemaluang road (19 Dec). 20 road blocks on the Kluang–Jemaluang road (22 Dec). Parit Sulong bridge demolition scheme (Lt Watson, 30 Dec). Strength 5 offrs and 228 o.r. | dec-p131–132 |
| 1–10 Jan 42 | Jemaluang corduroy with 2/30. Move under 27 Bde to the Segamat–Gemas area. Concrete-cylinder road blocks with 36 Fortress Coy RE. | 2–3 |
| 11–13 Jan | Gemas–Tampin bridges planned (47.5–56.7 m), cut to one: Gemencheh 56.7, charged and concealed, firing party with B Coy 2/30. Segamat–Muar bridges half-unloaded for 11 Ind Div, then handed to RE. | 4–6 |
| 14–17 Jan | Gemencheh road bridge blown ~1600 on 14 Jan. Gemas road and rail bridges blown on 15 Jan. S. Gemencheh rail bridge blown by Cpl Pedvin on his own initiative, with no covering party. Londah Halt S. Muar rail bridge blown (reported 1600 on 17 Jan). | 7–8 |
| 18–21 Jan | Segamat–Labis programme. Bukit Siput dump blown 1935 on 19 Jan. Rail bridges 114.7 and 103.2 blown on the morning of 20 Jan. Road demolitions 114.7–102.3 fired 2200 on 20 Jan to 0230 on 21 Jan; half the detonators at Genuang failed. South of 101.8 handed to RE 9 Ind Div. | 9–11 |
| 22–24 Jan | Yong Peng–Paloh road: a premature demolition at 81.5 m killed 2 sappers (1620 on 22 Jan). Socfin stores burnt. S. Sedi bridge blown 0400 on 24 Jan. Watson's party ambushed near 84 m. | 11–14 |
| 25–27 Jan | Ayer Hitam: Sembrong bridge blown "in face of the enemy" (reported 2030 on 25 Jan). Craters at 56.3–52.9 m, bridge at 50.2. **49.5 R.C. bridge not blown**: the Gordons withdrew early. Two bridges north of Simpang Rengam blown 0130 on 27 Jan. | 14–17 |
| 28–30 Jan | 34.5–27.7 m: 8 demolitions, the party mortared at 34.4. CRE orders 29 Jan: "loaded but NOT armed". All rail bridges Kulai–Senai unloaded for a train that never ran. 22.8 and 21.7 abandoned. | 18–20 |
| 31 Jan | Senai bridge 13.9 blown 0100, all troops clear. Estate road to Tebrau blown and mined 0200–0500. Causeway crossed 0550. Strength 7 offrs and 206 ORs, plus 32 away. | 21–22 |
| 1–8 Feb | Island tasks: Woodlands rail overbridge (cancelled 3 Feb), Yew Tee bypass, S. Kranji depth charges and flame boom (dropped 7 Feb), Woodlands oil depot, Jurong line liaison. | 24–29 |
| 9–10 Feb | Camp bombed 1230 on 9 Feb (2 killed). Depth charges destroyed by shellfire 1400. **Kranji ammunition store not blown** (the keys were in Singapore, then the road was cut by oil-fire ~1530). W/T towers down by 1930. **Woodlands oil depot blown 0400 on 10 Feb** (Sgt Wilstencroft). | 30–31 |
| 11–15 Feb | Records destroyed 11 Feb. McRitchie, Paya Lebar, then the Tanglin perimeter as infantry from 13 Feb. Cease fire 2030 on 15 Feb. | 32–35 |
| 16–28 Feb | Selarang. Comments on the campaign; awards (Watchorn MC, Wilstencroft DCM, five MMs, Watson MiD). | 36–37 |

## (b) Cross-checks

- **Gemencheh (S22).** 2/12 has the bridge "demolished about 1600 hrs" on 14 Jan, on Maj Ramsay's word (p.7). 2/30 log has 16:10, and its narrative ~16:20 (awm52-2-30:p7, 46). The two agree. 2/12 adds the firing party, Cpl Fittock + 4 (p.5), and that the last 2 sappers were recovered on 16 Jan (p.8).
- **Segamat–Labis vs JACAR 11 Inf 3 Coy.**
  - The 2/12 road demolitions down to 102.3 are road bridge 114.7, level crossing 111.2, causeway 110.7, craters 104.3, road bridge 103.2 and R.C. bridge 102.3. That is **six road obstacles**, fired 2200 on 20 Jan to 0230 on 21 Jan (pp.10–11).
  - Two rail bridges (114.7, 103.2) had been blown that morning. 9 Ind Div RE had the rest to Labis (101.8–96.0) (p.10).
  - JACAR Order 40 (11:40 Tokyo on 22 Jan) has "about six bridges demolished between Segamat and Labis". The bicycle column was held 40 min at one; the motor element reached Labis 03:30 Tokyo on 23 Jan (02:00 local), ~6.5 h behind (jacar 11inf_3coy rows 188–198).
  - The count matches. The interval from the last 2/12 blow (0230 on 21 Jan) to the vehicles reaching Labis is about 47 h. Most of that is the 27 Bde/9 Div rearguard and the Japanese advance itself, so the delay the demolitions caused is the JACAR 6.5 h, not 47 h.
  - 2/30's diary has the 115 MP road and rail bridges blown at 21:30 on 20 Jan (awm52-2-30:p12). 2/12 has 2200–2400 for road bridge 114.7 and says the rail bridge went in the morning.
- **HQ8DivGS lessons (notes-p122).** "Six sixty-foot gaps in 5 miles, blown 2100–0300; the last repaired 6 h after." The window and the count match 2/12's Segamat–Labis night (114.7 to 102.3 is 12 miles, though; the 5-mile stretch may be 110.7–104.3 plus one more). The lessons author drew on the 2/10 and 2/12 diaries. The Ayer Bembam night (34.5–27.7, 28–29 Jan) is the other candidate.
- **Sembrong bridge (S46).** 2/30 log: last troops over 20:30, blown 21:00 (awm52-2-30:p15). 27 Bde: 20:00. 2/12 (p.15): at **2030** the OC "picked up Lieut WATCHORN and men who reported successfully demolishing br over S. SEMBRONG in face of the enemy". This puts the blow **at or before 2030**, earlier than 2/30's 21:00. The 2/12 time is the pick-up time, after the blow; 2/30's is a log entry.
- **49.5 m bridge.** 2/12 (p.15): the R.C. bridge at 49.5 was not blown "owing to early withdrawal of Gordons". R-BRG-1 has "Gordons failed the 49 MP culvert 26 Jan" (27 Bde). These are the same event: the failure was the covering party leaving, not the charge.
- **Woodlands oil depot (S36).** 2/12 has it fired at 0400 on 10 Feb by its own party "drawing and firing" (p.31). 2/30 reported "oil wells demolished" at 04:00 (HQ27Bde p.67). 2/26 has the Shell depot blown 04:30. 27 Bde has the plan for 2300 and an **RAE explosives truck destroyed at 23:15, 2–3 h delay** (HQ27Bde p.67). That explains why the blow came five hours after the planned time.
- **Kranji ammunition dump.** 2/12 (p.30) and HQ RAE (awm52-rae:p16) agree: not blown. The keys had gone to Singapore and the road was cut by the oil-tank fire. HQ RAE adds that the site was in enemy hands by ~0300 on 10 Feb.
- **Causeway.** 2/12 crossed at 0550 on 31 Jan and says nothing about the Causeway demolition. Neither does HQ RAE (see `../HQRAE/README.md`). The Causeway blow was a Fortress/RE task, not an AIF one.

## (c) Demolition calibration facts (R-BRG-1)

- **Results.** Of 51 rows, 37 were blown and 3 failed: the 81.5 premature, the S. Kranji depth charges (shelled in store) and the Kranji ammunition store (keys, then access). 6 were not fired and 5 were prepared only.
  The 6 not fired: the 49.5 bridge (covering party withdrew), 22.8 and 21.7 (abandoned), the Kulai–Senai rail bridges (unloaded for a train), the Woodlands overbridge (cancelled), 732 196 / 710 196 (not worth it or not held), and the flame boom.
- **Misfires.** Half the detonators at Genuang failed and a second firing was needed (p.11).
- **Premature.** One premature killed 2 men (p.12). Its gap was bridged in 5 h with no traffic held up.
- **Covering parties.** None were provided on the Paloh road (p.12) or at the Gemencheh rail bridge (p.7). The sappers fired on their own appreciation.
- **Delays to the firing parties.** The CRE's "load but do not arm" order of 29 Jan and the unloading of rail bridges for a train that never ran (p.19–20) both delayed them.
- **Explosive losses to enemy action.** The company dump at 30.6 was bombed (p.17), and the 27 Bde RAE truck was destroyed on 9 Feb (HQ27Bde).
- **OC's verdict (p.16, (115)).** "No major demolitions possible … series of small delays", i.e. craters and culverts, not big bridges, south of Ayer Hitam.

## (d) Engineers as infantry

- From 13 Feb 2/12 held the Tanglin perimeter in the infantry role (p.33–35). Its technical equipment was lost at Mt Echo (p.36).
- Casualties for the whole campaign are not totalled: "Copies of Cas. returns not available" (p.22).
- Known killed: Sprs Smith and Reid (premature, 22 Jan) and 2 on 9 Feb (bombing).

## Open points

- **Appendices A–O (Jan) and A–H (Feb) are missing.** They held the technical details of each demolition (charges, spans). AWM may hold them separately as 5/13/12 sub-items.
- The firing times for the Yong Peng–Paloh road list (75–88 m) and for 34.5–30.5 are not given individually.
- Watson's party: 17 sappers reached Kluang and were sent to GBD (p.14, (95)). Watson himself is not accounted for in the Jan typescript; check against the AWM roll.
- The Aug–Oct logs (dec-pp2–4, 45, 94–95) were not read. They cover Johore training and works only.
