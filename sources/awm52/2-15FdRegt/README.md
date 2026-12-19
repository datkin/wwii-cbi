# 2/15th Field Regiment RAA, war diary, Sep 1941 – Feb 1942 (AWM52 4/2/15/4)

Source: AWM2019.366.625, 215 pp, `cache/uploads/awm52/2-15FdRegt/AWM2019.366.625.pdf` (git-ignored). Citation tag
`awm52-2-15fd:pNN`, where NN is the PDF page. The regiment was the field artillery of 27 Aus Inf Bde. It had three batteries:
29 Bty (A and B Tps), 30 Bty (C and D Tps) and 65 Bty (E and F Tps, formed 30 Dec 41, with G Tp added 3 Feb 42). It was armed with 25-pdrs
from December 1941; before that it had trained on 3-in mortars. Times are Malayan (GMT+7:30). The JACAR sources in this repo use Tokyo
time, which is Malaya + 1:30; the 30 Bty diary itself records the change of clocks on 17 Feb (p.153).

**The Jan–Feb material is a reconstruction.** The regimental narrative (pp.90–98, signed by Lt-Col J.W. Wright) and the 29, 30 and 65 Bty
diaries were all written up in captivity, Feb–Mar 1942. The regimental diary ends with the march to Changi on 17 Feb, and the 30 Bty diary
runs into POW-period entries. Their times are "about" and their round counts are troop totals, many marked "approx.". The 30 Bty diary says
that the exact statistics for 1–9 Feb "were lost" (p.147). Only the Sep–Dec C.2118 sheets and the weekly field returns are contemporary.

## Files

| File | Content |
|---|---|
| `page_map.csv` | all 215 pages: `page,kind,date,note` (kind = log / narrative / return / appx / orders / other); the note ends with legibility |
| `transcript.md` | Sep–Dec one line per day. Regimental narrative pp.90–98 verbatim, with the App B ammunition table p.99. 65 Bty Muar diary pp.208–215 and island diary pp.184–192. 65 Bty casualty lists pp.194–206 (summarised). 29 Bty diary pp.128–137 in full. 30 Bty diary pp.139–158 in full (Apps A–C). Regimental appendices: p.103 (casualty summary), p.105 (medical), pp.107–111 (App D fire plans), p.113 (dispositions), pp.119/121 (DF table, probably 2/10 Fd Regt), p.123 (guns lost and remaining) |
| `fire_tasks.csv` | 77 rows: `date,time_local,battery,troop,guns,target,grid_ref,task_type,rounds,ammo_type,observed_effect,supported_unit,page,conf`. task_type is one of DF/SOS, concentration, harassing, counter-battery, registration, anti-tank or other. `rounds` with `;` gives one figure per troop, in the order of `troop`. The diaries record troop-day totals, not single tasks, so most rows are a troop-day or a named task |
| `ammunition.csv` | 146 rows: `date,battery,troop,rounds,period_note,page,conf`. Every cell of the regimental App B table (p.99), one row per troop-day, then alternative rows from the battery diaries (29 Bty phase totals, 30 Bty App A, 65 Bty carried-forward columns), with the discrepancies noted |
| `engagements.csv` | 15 rows, house header: Gemas 15 Jan, the 65 Bty Muar/Bakri/Parit Sulong actions (ambush, landing craft, Bukit Pasir, CB hit, road blocks, tank kills, final loss), 18 Jan B Tp, 28 Jan counter-battery, 29 Jan, 8/9 Feb (29 Bty, 30 Bty, G Tp) |
| `events.csv` | 43 rows, house header: guns received, lost and re-armed; reorganisations; communications failures; ammunition defects; orders; casualties |
| `itinerary.csv` | 41 rows, house header: battery and RHQ moves, 1 Jan – 17 Feb, with grid refs where given |
| `strengths.csv` | house header **plus three added columns, `guns_25pdr,guns_18pdr,guns_4_5how`**. They are needed because the regiment changed equipment three times: 25-pdr; 18-pdr Mk IV in C Tp from 16 Jan; 4.5-in hows in E and G Tps from 27 Jan and 3 Feb. `guns_2pdr`/`guns_75mm` are left empty. Officers and ORs come from the weekly field returns (Oct–Dec 41); there are no returns after 28 Dec |
| `STANDS_NOTES.md` | proposals for `analysis/stands/stands.csv` and `units/strength_manual.csv`, not applied |

## What the file contains

- **pp.2–89 (Sep–Dec 41).** C.2118 diary sheets for Sep, Oct, Nov and Dec, all at Tampin, then Kluang/Jemaluang from 7 Dec. There are weekly AF W.3008 (officers)
  and W.3009 (OR) returns from 9 Sep to 28 Dec, plus movement orders (25-pdr collection, 25 Nov) and an ARP scheme. CO Lt-Col O'Neill died after a motor
  accident on 2 Nov (p.29), and Wright took command from 11 Nov.
- **pp.90–99.** The regimental narrative, 1 Jan – 17 Feb, with daily per-troop "AMMN EXPENDITURE" lines and the App B summary table (p.99, 45,110 rds).
- **pp.100–127, regimental appendices.** App C, battle casualties (nominal roll, summary on p.103). The medical report (p.105). App D, the NW-sector fire plans (pp.107–111).
  Dispositions at 0001 1 Feb and 2000 8 Feb (p.113, grid refs). A DF table for 21:00 9 Feb – 07:00 10 Feb (pp.119/121), which was "obtained from Capt Rowell [?] and CPOs
  subsequent to Diary compiled by 2/10 Fd Regt" and is probably **2/10 Fd Regt's** record. The guns lost on 8/9 Feb and the armament left (p.123), and
  movement tables for 9–15 Feb (pp.125–127, page-mapped only).
- **pp.128–137, 29 Bty diary** (Maj K.C. Moulton) with its CDF appendix. **pp.138–158, 30 Bty diary** (Maj A.F. Ball) with App A (ammunition), App B (casualties)
  and App C (DF plan). **pp.159–176:** Ball's manuscript draft of the same diary, spot-checked but not transcribed, and POW-period notes.
- **pp.184–192, 65 Bty island diary. pp.194–206:** 65 Bty casualty lists. **pp.208–215:** 65 Bty Muar diary (App A to the regimental diary).
  pp.177–183 are blank, POW nominal rolls or bearing-picket forms (the 65 Bty diary is typed on their backs).

Legibility: the typescripts are clean apart from the faded carbons of pp.212–214 and the faint App D on pp.107–111, all of which were read with contrast
enhancement. About 98% of the transcribed text reads with confidence. The transcript has **31 `[?]` and 55 `[illeg]` markers**; almost all of the
`[illeg]` are struck-through words in the typescript. The manuscript pages (p.113, pp.119–123) are pencil and ink and read fair to good. The OR figures
in the Oct–Dec returns are in manuscript, and a few are marked [?].

## (a) Day-by-day summary

- **1–9 Jan.** The regiment was at Kluang under 27 Aus Bde, with 24 x 25-pdr. A and F Tps were on aerodrome defence; E Tp was at Mawai with 2/26 Bn.
- **10 Jan.** RHQ, 29 and 30 Btys moved to Segamat. **65 Bty went to Muar under 45 Ind Bde** (p.90; p.208).
- **12–14 Jan.** 30 Bty was in an outpost W of Gemas with 2/30 Bn (C Tp 693290). On 14 Jan the S. Gemencheh bridge was blown, but the FOO's line had been cut
  and the repair parties were ambushed at the breaks, so **no fire was brought down** (pp.90–91, 139).
- **15 Jan, Gemas.** C Tp supported the 2/30 counter-attack and then, with the A/Tk guns, engaged ~16 tanks over open sights. The claim is "approx 6 destroyed or seriously
  damaged", shared with the A/Tk guns. C Tp was then overrun, and **3 of its 4 25-pdrs were lost bogged in flooded pits** (pp.91, 139–140). 29 Bty opened HF on Gemas before midnight.
- **16–18 Jan, Batu Anam.** The batteries fired predicted HF and counter-preparation on Gemas (D Tp 1,035 rds on the 16th). C Tp was re-armed with 4 x 18-pdr; 3 of them failed
  mechanically after 15 rds on the 17th. 29 Bty was shelled for the first time at ~03:00 on the 16th. On 18 Jan D Tp fired DF at first light (1,243 rds), and B Tp drove off
  motor-cyclists at 17:00. That night came contradictory withdrawal orders, and a tractor, 2 trailers and an MC were lost in the mud (pp.91–92, 130).
- **13–22 Jan, 65 Bty at Muar, Bakri and Parit Sulong.**
  - 13–14 Jan: registration.
  - 15 Jan: the enemy arrived at the Muar ferry. F Tp fired 920 rds.
  - 16 Jan: Sgt Buckman's gun was lost in an ambush. F Tp turned back ~40 landing craft. Muar was evacuated at 20:30.
  - 17 Jan: E Tp's right section engaged the enemy at Bukit Pasir over open sights at 1000 yd.
  - 17–18 Jan: the battery fired for 2/29 Bn at Bakri.
  - 19 Jan, 01:00: enemy counter-battery fire hit F Tp: 1 gun was knocked out and there were 4 casualties. At 11:00 Maj Julius was wounded by the bomb on 45 Bde HQ.
  - 20 Jan: the road blocks; Sgt Tate's gun was at the head of the column.
  - 21 Jan: a gun bogged in an A/Tk post was lost to a tank, and Sgt Barton's gun destroyed that tank. In the night Tate's gun knocked out a tank at 40 yd.
  - 22 Jan: a gun was knocked out from the flank. At 10:00 all guns were disabled and the battery broke out across country.
  - Rounds fired: E 1,879, F 4,640 (pp.208–215).
- **19–21 Jan.** 29 Bty fired on Segamat and its bridge from Genuang (19–20 Jan), then the regiment withdrew via Labis to Yong Peng.
- **22–27 Jan, Ayer Hitam to Namazie.**
  - The batteries fired predicted shoots for 2/26 and 2/30 Bns and the Gordons.
  - 26 Jan: Capt Rabett was mortally wounded, and two A Tp guns were silenced by dirt thrown up by near misses.
  - 27 Jan: Lt Hingst was killed by bombing. That night D Tp covered the 2/26 and Gordons withdrawal from the roadside and ran the traffic control (pp.92–93, 131–132, 141–142).
- **28 Jan.** D Tp engaged an enemy field gun at 12,875 yd (super charge, 10 rds). The gun stopped firing (p.142).
- **29 Jan, 30 MP (S54).** Lt Watson's LO truck overran the infantry. A No.7 director and **a map marked with the gun and CP positions** were lost. 29 Bty fired all day for 2/26 Bn and claimed
  to have broken an attack "in brigade strength". Its wet charges made it add 500 yd to all ranges. 2 of C Tp's 18-pdrs were out of action (pp.93, 132).
- **30 Jan.** There were more wet charges, and D Tp had 2 muzzle prematures (1 man wounded). B Tp crossed to the island at 20:30 and D Tp at 22:30 (pp.93–94, 143).
- **27–31 Jan.** 65 Bty was reformed with 4 x 4.5-in how and 4 x 25-pdr and went to the Jurong road (44 Ind Bde). On the night of 31 Jan/1 Feb F Tp fired 300 rds on Kg Pendas (p.184).
- **1–7 Feb, Ama Keng.** The guns were silently registered. Mobile sections began on 4 Feb, and ammunition was limited to **10 rds per gun per day**, so "many requests from 2/18 and 2/20 Bns had to be
  refused" (pp.95, 144). G Tp was formed (6 x 4.5-in how) and placed well forward near the S. Kranji. The DF plans were reduced to 4 tasks per battalion (pp.107–109, 137, 157–158).
- **8/9 Feb (S34).**
  - Bombardment from 09:00–12:00 cut the lines. A green and then a red flare on the 2/19 right flank at ~22:00 brought 29 Bty's CDF serial 1. 30 Bty "never received" a general DF call
    but fired almost continuously from 20:00 to 03:00 (pp.133–134, 137, 158).
  - Withdrawal was ordered between 03:00 and 05:00.
  - **Lost: 4 x 25-pdr (D Tp), 3 x 18-pdr (C Tp), 1 x 4.5-in how (G Tp)**, together with 3 tractors, 3 BS vans and 2 MCs. The cause was bogging, and the tractors had already been destroyed by shellfire (pp.96, 123, 146).
- **9–10 Feb.** The regiment moved to Bulim, then Bukit Panjang and the Dairy Farm. The orders for the 12 Ind Bde attack came minutes before zero, and the attack never happened (pp.97, 148–149).
- **11–12 Feb.** 29 Bty (A, B and F, 12 x 25-pdr) fired **~10,700 rds in ~40 h** on the Reformatory Rd area in front of 22 Aus Bde. The AASC stopped running, so the gunners drew ammunition from the BOD themselves (p.135).
  30 Bty's 4.5-in hows were out of range on 11 Feb (p.149).
- **13–15 Feb.** Observed fire only; many infantry requests were refused. The water supply was cut on 14 Feb. Cease fire was ordered at 19:00 on 15 Feb, to take effect at 20:30 (pp.98, 135, 151–152).

## (b) Cross-checks

- **2/30 Bn and 2/4 A-Tk, Gemas 15 Jan.** All three diaries agree that 1 of the 4 25-pdrs was saved and 3 were left with their breech blocks removed (awm52-2-30:p8; 2-4ATkRegt p.8).
  The 2/15 diary's "approx 16 tanks ... approx 6 destroyed or damaged" is a joint claim with the A/Tk guns. 2/4 A-Tk claims 6 AFVs for its own forward section.
  The 14 Jan failure to fire on the Gemencheh bridge was caused by the cut FOO line. 2/30's smoke-HE-smoke signal to the ambush company on the 15th (2/30 events 09:50) is a different, later shoot.
- **2/19 and 2/29 Bns, Bakri and Parit Sulong.**
  - The 2/19 diary records a 25-pdr firing on the first road block at 75 yd on 20 Jan; 65 Bty records Sgt Tate's gun at the head of the column firing ~50 rds.
  - The rear troop's tank kill and its lost bogged gun on 21 Jan (2/19 events 08:30) match 65 Bty's account of Barton's kill and the loss of the [?]Maher gun.
  - The range of Tate's night kill is 40 yd in 65 Bty and 30 yd in 2/19 and the MM citation.
  - 2/19 dates a direct hit on a 65 Bty 25-pdr to the shelling from 24:00 on 19/20 Jan. 65 Bty dates its CB hit to **01:00 on 19 Jan**, a day earlier. It is not certain that these are the same gun.
  - 2/29 (p.116–117) puts one 25-pdr at the rear road corner from 08:00 on 21 Jan and has a sergeant driving off 3 tanks at 19:30. This matches 65 Bty's guns at each end of the perimeter.
- **JACAR bakri/.**
  - The Japanese estimate of "8 × 25-pdr" with the Muar force is exactly 65 Bty's establishment, and "8 field guns captured" (Table 1) matches the loss of all 8 guns between 16 and 22 Jan.
  - JACAR says there were no A/Tk guns at Parit Sulong and that the 25-pdrs were used in the A/Tk role. 65 Bty confirms this: each end of the perimeter had a gun on the road.
  - JACAR's "British artillery silenced evening 21st" is contradicted by 65 Bty's E 40 / F 150 rds on the morning of 22 Jan.
- **jacar/11inf_3coy_1942/, Hill 130 on 12 Feb.** Hill 130 lay ~1 km W of the racecourse. The company was shelled from 01:30 (Tokyo, = 00:00 Malaya) and all day 12 Feb, and lost 20 men, **18 of them to shell splinters**.
  The diary also describes British tanks counter-attacking "close behind an artillery concentration". Over the same ~40 h, 29 Bty fired ~10,700 rds "in front of 22nd Bde in the Reformatory Rd area", and 30 Bty's
  E and G Tps fired 892 rds at night from Pierce Rd. Reformatory Rd's north end meets the Bukit Timah Rd within a few km of Hill 130, so 2/15 is a possible, but not proven, source of the splinter casualties.
  Other field regiments (2/10 Fd, British units) were also firing on that front. The Japanese company's estimate of "4 guns (12-cm howitzer class)" at the golf course is not 2/15: its hows were E and G Tps, 4.5-in, at Pierce Rd.
- **jacar/singapore_summary/.** It has no gun-by-gun claims against 2/15. For 12 Feb its table has the 18th Div "waits; shelled heavily", and the 5th Div halting S of Bukit Timah on 11 Feb for artillery and ammunition.
  This fits 29 Bty's ~10,700 rds on 11–12 Feb. It says crossing losses were "fairly heavy" on the 18th Div front, which had only mountain guns in support. Which 22 Bde battalion fronts that was has not been checked here, so it cannot yet be set against 29 and 30 Bty's 8/9 Feb DF. 25army/ was not checked for this unit.
- **HQ27Bde and 2/26 Bn.** 2/26 recorded being shelled at 15:00 on 25 Jan by fire that "sounded like 25-pdrs" (2/26 events). If this was not enemy fire, 30 Bty's D Tp, which fired HF on 25 Jan, is a candidate (low confidence).
- **units/strength_timeline.csv.** It has no 2/15 Fd rows. The OR returns (549–570, est 560) and officers (30–35, est 33) given in STANDS_NOTES are the only counted strengths.
  Battle and missing wastage per week is on p.105, on a base of 600.

## (c) Communications

The diaries give a consistent picture:
- W/T and R/T never worked on the mainland because of jamming and short range (p.91). On the island they worked only by day (p.95).
- The line was the only means. It was cut by infiltrators (14 Jan) and by shellfire (8 Feb, when "maintenance parties were unable to keep up with the breaks", p.95).
- Verey relay of DF calls failed because of the timber and the high ground. Verey pistols were too few, and relay "was not resorted to in any instance" (p.109).
- 30 Bty received **no general DF call** on 8/9 Feb and fired on LO requests and RHQ orders (p.158).

## (d) Casualties

Regimental summary (p.103): KIA 19, DOW 4, died of illness 1, missing believed killed 11, wounded and missing 1, missing 100, WIA 57. The total is 193; its last digit is overtyped and the categories sum to 193. Officers: 15.
The RMO puts **75% of the battle casualties in 65 Bty** (Muar). 65 Bty lost 7 officers and 84 ORs from 30 Dec to 25 Jan, including Maj Julius killed and 4 officers missing (pp.196–198),
and 26 more from 26 Jan to 15 Feb (p.194). 29 Bty lost 15 (p.136). 30 Bty (BHQ, C and D) lost 2 KIA, 1 DOW, 11 wounded and 29 missing (p.156); **19 of the missing are dated 14 Feb**, when the
gunless C and D men were serving as perimeter guards. Sick evacuations from 8 Dec to 14 Feb were 133: malaria 52, dengue 24, injury 17, dysentery 9, tinea 3, others 28 (p.105).

## (e) Ammunition and gun losses by phase

| Phase | Rounds (troops) | Guns lost (cause) | Pages |
|---|---|---|---|
| Gemas – Batu Anam, 15–18 Jan | 29 Bty 3,200; 30 Bty 3,165 (C 221, D 2,944) | C Tp 3 x 25-pdr, 15 Jan (bogged in flooded pits, tractor destroyed, overrun); 3 x 18-pdr temporarily u/s 17 Jan (mechanical) | 91–92, 130–131, 140 |
| Segamat – Genuang, 19–20 Jan | 29 Bty 2,000; 30 Bty 960 | none (tractor and 2 trailers bogged 18/19 Jan) | 92, 131, 140 |
| Muar – Bakri – Parit Sulong, 13–22 Jan (65 Bty) | E 1,879; F 4,640 = 6,519 | **all 8 x 25-pdr**: 1 ambushed 16 Jan; 1 hit by CB fire 19 Jan; 1 bogged and lost to a tank 21 Jan; 1 knocked out by a flanking tank 22 Jan; rest disabled at the break-out, 22 Jan | 208–215 |
| Ayer Hitam – Simpang Rengam – Namazie, 22–28 Jan | 29 Bty 3,300; 30 Bty 1,551 (C 213, D 1,338) | none lost; 2 A Tp guns temporarily u/s 26 Jan (near misses) | 92–93, 132, 141–142 |
| Kulai – Senai, 29–30 Jan | 29 Bty 3,320 (incl B Tp 920); 30 Bty 533 | none; 2 x 18-pdr u/s (mechanical); wet charges (+500 yd) and 2 prematures | 93–94, 133, 143 |
| Island, preparation, 31 Jan – 7 Feb | 29 Bty 388; F 300; E 19 (C/D/G figures derived) | none; limit 10 rds/gun/day | 95, 133, 144, 184–186 |
| NW sector, 8/9 Feb | 29 Bty 3,184; 30 Bty ~1,350 (C 550, D 800 for 1–9 Feb, ~75% on 8/9); F 100; G 700 | **D Tp 4 x 25-pdr, C Tp 3 x 18-pdr, G Tp 1 x 4.5**: bogging after tractors were destroyed by shellfire; D Tp mobile section overrun | 96, 123, 134, 146–147, 186–188 |
| Bulim – Bukit Panjang, 9–10 Feb | 29 Bty 420; E 448, F 160, G 400 | none | 96, 134, 149 |
| Tanglin – Bukit Timah front, 11–12 Feb | 29 Bty (A, B, F) ~10,700; 30 Bty (E, G) 892 | none | 97, 135, 150, 190 |
| Perimeter, 13–15 Feb | 29 Bty ~1,420; 30 Bty ~144 | none (guns handed over at the capitulation) | 98, 135, 151–152 |
| **Total** | **45,110** (25-pdr 41,302; 18-pdr 1,224; 4.5-in 2,584) | **19 guns lost in action**: 15 x 25-pdr, 3 x 18-pdr, 1 x 4.5-in | 99, 123, 155 |

Notes:
- **Gun loss by cause.** Of the 19 guns, **12 were lost through bogging or immobility**: 3 at Gemas, 7 of C and D Tps on 8/9 Feb, the G Tp how "by bogging or ditching" on 8/9 Feb (p.188), and 1 at Parit Sulong. The pits were flooded, the ground was sodden after rain,
  and in most cases the tractors had been destroyed by fire first. **6 were disabled** when the Parit Sulong force dispersed; at least 1 of these had been knocked out by a tank and 1 by counter-battery fire. **1 was lost in an ambush** on the move.
  MT movement was "practically impossible" after rain on the mainland (13 Jan) and on the island (8 Feb).
- **The daily troop figures are reconstructions.** 29 Bty gave only round phase totals divided equally between its two troops, and the regimental table splits those totals into days. The one
  mismatch (Ayer Hitam phase B Tp, 1,650 vs a daily sum of 1,600) is the 50-rd difference in the B grand total. The regimental 8/9 Feb figures for C, D and G (415, 600, 525) are exactly 75% of the 30 Bty 1–9 Feb
  totals. The 1–7 Feb figures (135, 200, 175) are the remaining 25%, which the 30 Bty diary entered only in pencil. 65 Bty's E island total of 1,053 differs from the regimental 1,034 by its two registration shoots (8 + 11 rds).
- **Peak rates.** 29 Bty fired ~10,700 rds in ~40 h on 11–12 Feb, about **22 rds per gun per hour** for 12 guns. On 16 Jan D Tp fired 1,035 rds (~260 per gun). On the night of 8/9 Feb A and B Tps fired 1,624 and 1,560, about 400 per gun in ~7 h.
  Compare the **10 rds/gun/day** ration of 4–7 Feb, and the observed-fire-only rule from 13 Feb.

## Open points

- pp.125–127, the 9–15 Feb movement tables with grid refs and times, are page-mapped only. `itinerary.csv` takes those days from the battery narratives.
- pp.160–175, the manuscript draft of the 30 Bty diary, were spot-checked only. The draft may hold the lost 8/9 Feb troop figures in a fuller form.
- The 65 Bty Muar diary's "Sgt Maher [?]" (p.214) should be checked against the casualty roll. 2/29's diary has a **Capt** Maher (2/29) at the rear of the Parit Sulong column, and the two may have been confused.
- The DF table on pp.119/121 has 5 troops (C–G) firing on the Kranji – Causeway front on the night of 9/10 Feb. It is coded as probably 2/10 Fd Regt and should be checked against the 2/10 diary (sources/awm52/2-10FdRegt, if done).
- The p.103 total (192 overtyped 193) and the nominal roll pp.100–103 are not transcribed name by name.
- The 2/19 date of the 65 Bty CB hit (night 19/20) and the 65 Bty date (01:00 19 Jan) need reconciling.
