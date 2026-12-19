# 馬来攻略作戦経過概要 (8 Dec 1941 – 31 Jan 1942): 25th Army campaign summary

## What it is
- **JACAR C14110756700** (sub-items C14110756800–C14110758300; frames 0780–0869; 101 images). The source is a typeset booklet by 25th Army HQ: 『馬來攻略作戰經過概要（除新嘉坡攻略作戰）自昭和十六年十二月八日至昭和十七年一月卅一日』. The text is dated 30 June 1942. The map sheets say they were printed in Nov 1942 by the 富集團 photo-printing section.
- Contents:
  - Part 1: planning, OOB and task organisation, the voyage and landing, and the pre-war situation.
  - Part 2: the main body (5th Div and Guards), in four sections, to the Johore Strait.
  - Part 3: the 18th Div, Takumi and Koba Detachments.
  - Part 4: the 3rd Air Group.
  - Part 5: lessons.
  - 別冊: the **25th Army operations plan of 16 Nov 1941**. This is the original katakana version of the plan already in `../25army/`.
  - Attached sheets: inset map 1 (British dispositions, Oct 1941); attached map 1 (landing operations, as of 10 Dec 1941); attached table 4 (enemy OOB and reorganisation); two **Singapore Island** sheets (enemy conduct, and the Japanese attack with results and losses).
  - **Attached map 2 (25th Army operations course) and map 3 (enemy dispositions), listed in the contents, are not in this file.**
- The text is written at division and detachment level, and often at battalion level. Most entries give day, place and often a clock time.

## Files
| File | Contents |
|---|---|
| `transcript.md` | Japanese, then English, for every text page 0780–0854. Maps and tables are described in words (0855–0869). |
| `unit_positions.csv` | 168 rows of "unit X at place Y at date/time T". Tokyo and Malaya (−1:30) times. Project `unit_id` where one matches; lat/lon from `map/campaign/places.csv` where the place matches. |
| `events.csv` | 39 events: landings, ship and air losses, bridge demolitions, captures, orders, enemy losses. Same layout as `../slimriver/events.csv`. |
| `orders.csv` | 4 Army orders quoted in the text: 富集作命甲第一號 (23 Nov), 第四九號 (25 Dec), the 6 Jan Ipoh order to the Guards, and 第百一號 (10 Jan). |
| `losses.csv` | Japanese losses. **There is no mainland casualty table.** Only the landing ship losses and the Singapore Island totals (killed 1,490 / wounded 3,329) are given. |

## Legibility and conventions
- The typeset text is clean. `[?]` marks an uncertain reading and 〓 an unreadable character.
- **Times are Tokyo time** (the landing map says 日本時間 explicitly). `time_malaya` = Tokyo − 1:30; `(prev day)` is flagged where the shift crosses midnight. Day numbering: **8 Dec = day 1** (1 Jan = day 25, as the text confirms).
- Misprints are noted in the transcript:
  - 0801 「コタバル」方面 for the Singora main body.
  - 0812 「ワクラランプール」 for Kuala Lumpur.
  - 0821: 28 Jan is printed as day 51 (should be 52).
  - 0826: odd Koba dates. 0827: Mersing "16th", probably the 26th.
  - Attached map 1 dates the sinking of Prince of Wales and Repulse to "8日" (it was the 10th).
- Place names not yet identified: 「バングバル」, 「バトガヂヤ」, 「マチー」, 「ペンラジヤー」, 「パワンタン」, 「デコン」 (Degong?), 「ジエロツク」 rubber estate, 「セルグン」 (Serdang?).
- `gazetteer_match` says "approx: X" where only the town was matched (for example "Jitra (east of road)").
- Gazetteer errors found:
  - **gong_kedah** is placed in west Kedah, so its coords were blanked.
  - **niyor** lon 103.75 looks wrong.
  - **mengkibol** has the same coords as Kluang.
- Unit ids: no project id exists for the Miyamoto railway thrust unit, the Tomono unit (II/41i), or the Oka, Ōgaki (大柿), Yamamoto (I/5 Gds) and Kojima battalions. The Itō Bn is mapped to J_II_4GDS and Yoshida to J_III_4GDS.
  - The text makes **Masaki Det (正木支隊) = 4th Gds Inf** ("近步四"); units.csv says it is based on the 5th Gds. This needs checking.

## (a) Summary by phase
1. **Landing (8 Dec).**
   - The 5th Div landed at Singora from 03:30 (Tokyo) through 2 m monsoon waves, unopposed. The Andō Det (42i) landed at Pattani, and the Miyamoto railway unit was away by train at 05:40. The Thai cease-fire came at 14:30.
   - The Takumi Det forced a landing at Kota Bharu (anchored 00:00). The **Awajisan Maru** was sunk and the Ayatosan and Sakura Maru were damaged. The airfield was taken that night.
   - The 12th Air Bde flew from Indochina and landed at Singora.
   - Part 5 explains success by strategic surprise and "meteorological surprise": the British were judged to expect no landing before March.
2. **Frontier to the Perak (10–27 Dec, days 3–20).**
   - The 5th Div crossed the frontier at Sadao at 03:40 on 10 Dec, i.e. **X+2 against the plan's X+5**.
   - It took Changlun on the 11th. **Jitra** fell on the 12th–13th, with a night attack prepared and the enemy fleeing. Alor Star fell 10:30 on the 13th and Gurun on the 15th.
   - The Muda bridges were blown and the division halted to rebridge. It reached Kulim on the 18th and Taiping 08:00 on the 23rd.
   - The Andō Det went Betong (15th) – Lenggong (19th) – Kuala Kangsar (24th), but the bridges there had been blown on the 23rd and the Blanja pontoon on the 24th.
   - The Penang Det took Penang without a fight on 19 Dec.
   - The Perak was crossed on 26 Dec (Guards at Kuala Kangsar, 5th Div at Blanja 20:00).
   - Only the 5th Div fought for the first ~20 days. The Guards came overland from Bangkok: Alor Star 23 Dec, Ipoh 28 Dec.
3. **Perak to Kuala Lumpur (27 Dec – 11 Jan, days 20–35).**
   - Kampar was held until the night of 2 Jan, when it was outflanked by the Watanabe seaborne move (Lumut → Hutan Melintang → Telok Anson, 1–2 Jan).
   - Trolak was taken on the 5th–7th. On 7 Jan the tanks broke a position ~20 km deep and took the **Slim bridge at 13:30**. The 12th Ind Bde was annihilated.
   - The Guards' coastal hops: Kuala Selangor 9 Jan, Morib landing 10 Jan, Klang and Kajang 11 Jan.
   - **KL was entered at 20:00 on 11 Jan (day 35). The plan expected X+15.**
4. **Pursuit to Johore Bahru (12–31 Jan, days 36–55).**
   - Mukaide tanks reached Tampin on the 14th and were stopped west of Gemas that evening. Gemas fell 22:00 on the 16th, Segamat on the 20th, Yong Peng 08:30 on the 24th, Kluang 23:15 on the 25th and Rengam on the 27th. Skudai was reached on the 31st.
   - The Guards took Malacca on the 14th and crossed the Muar on the 16th. The **Bakri–Parit Sulong** encirclement ran 18–22 Jan (Parit Sulong bridge held from 16:00 on the 20th). The Guards took Batu Pahat on the 25th, Benut on the 27th and Pontian on the 30th.
   - On the east coast: Kuantan fell on 31 Dec, the Koba Det reached Endau on 19–20 Jan, Mersing on the 26th and Jemaluang on the 28th.
   - The 18th Div main body landed at Singora in late January and concentrated at Kluang on 31 Jan.
   - The causeway was broken in two places, and the Army advanced its post to Skudai by 3–4 Feb.

## (b) Daily rates of advance (straight-line km between dated captures; road distance is longer)

### West trunk road (5th Div)
| From | To | Dates | Days | km (straight line) | km/day |
|---|---|---|---|---|---|
| singora | alor_star | 12-08–12-13 | 5 | 123 | 24.6 |
| alor_star | gurun | 12-13–12-15 | 2 | 35 | 17.6 |
| gurun | taiping | 12-15–12-23 | 8 | 112 | 14.0 |
| taiping | kampar | 12-23–01-02 | 10 | 75 | 7.5 |
| kampar | slim_river_bridge | 01-02–01-07 | 5 | 63 | 12.6 |
| slim_river_bridge | kuala_lumpur | 01-07–01-11 | 4 | 82 | 20.4 |
| kuala_lumpur | gemas | 01-11–01-16 | 5 | 119 | 23.7 |
| gemas | segamat | 01-16–01-20 | 4 | 25 | 6.2 |
| segamat | yong_peng | 01-20–01-24 | 4 | 62 | 15.5 |
| yong_peng | rengam | 01-24–01-27 | 3 | 39 | 13.1 |
| rengam | skudai | 01-27–01-31 | 4 | 49 | 12.3 |
| **singora → skudai** | | | **54** | **784** | **14.5** |

### Ando Det (Pattani–Betong–Perak)
| From | To | Dates | Days | km (straight line) | km/day |
|---|---|---|---|---|---|
| patani | betong | 12-08–12-15 | 7 | 124 | 17.7 |
| betong | lenggong | 12-15–12-19 | 4 | 79 | 19.8 |
| lenggong | kuala_kangsar | 12-19–12-24 | 5 | 34 | 6.8 |
| **patani → kuala_kangsar** | | | **16** | **237** | **14.8** |

### West coast (Guards)
| From | To | Dates | Days | km (straight line) | km/day |
|---|---|---|---|---|---|
| ipoh | telok_anson | 12-28–01-02 | 5 | 64 | 12.8 |
| telok_anson | kuala_selangor | 01-02–01-09 | 7 | 80 | 11.5 |
| kuala_selangor | klang | 01-09–01-11 | 2 | 39 | 19.7 |
| klang | malacca | 01-11–01-14 | 3 | 130 | 43.2 |
| malacca | muar | 01-14–01-16 | 2 | 39 | 19.7 |
| muar | parit_sulong | 01-16–01-20 | 4 | 36 | 9.0 |
| parit_sulong | batu_pahat | 01-20–01-25 | 5 | 17 | 3.5 |
| batu_pahat | benut | 01-25–01-27 | 2 | 41 | 20.7 |
| benut | pontian_kechil | 01-27–01-30 | 3 | 22 | 7.4 |
| pontian_kechil | skudai | 01-30–01-31 | 1 | 31 | 31.2 |
| **ipoh → skudai** | | | **34** | **501** | **14.7** |

### East coast (Takumi / Koba)
| From | To | Dates | Days | km (straight line) | km/day |
|---|---|---|---|---|---|
| kota_bharu | kuala_trengganu | 12-09–12-18 | 9 | 133 | 14.8 |
| kuala_trengganu | kuantan | 12-18–12-31 | 13 | 170 | 13.1 |
| kuantan | endau | 12-31–01-19 | 19 | 133 | 7.0 |
| endau | mersing | 01-19–01-26 | 7 | 35 | 4.9 |
| mersing | jemaluang | 01-26–01-28 | 2 | 17 | 8.3 |
| **kota_bharu → jemaluang** | | | **50** | **488** | **9.8** |

Overall, the west trunk road averaged **~14.5 km/day straight-line** over 54 days, ranging from 6 km/day (Gemas–Segamat, Taiping–Kampar) to 20–25 km/day (pursuits after Jitra, Slim and KL). The Guards' coast axis also averaged ~15 km/day; its fastest legs were seaborne (Klang–Malacca 43 km/day). The east coast averaged ~10 km/day.

## (c) Plan vs actual (plan = 別冊 of 16 Nov 1941 = `../25army/plan_summary.md`)
| Milestone | Plan | Actual (this document) | Slip |
|---|---|---|---|
| 5th Div leaves Sanya | X−4 10:00 | 4 Dec 07:00 | on time |
| Landing | X 01:00 | 8 Dec 03:30–04:30 (Singora); KB 00:00–02:15 | ~3 h at Singora |
| Border crossed | X+5 | 10 Dec 03:40 (X+2) | **3 days early** |
| Kota Bharu airfield | X, at latest X+1 | night 8 Dec | on time |
| Perak crossings | X+8–10 (implied) | 26 Dec (X+18) | ~9 days late (bridges blown 23–24 Dec) |
| 2nd echelon lands | X+8 | not dated in text | — |
| Guards c.3 bns behind 5 Div | X+15 | Guards at Alor Star 23 Dec (X+15); main body ~X+25 | on time / main body late |
| Kuala Lumpur | X+15 | 11 Jan (X+34) | **19 days late** |
| Army main body (18 Div) lands | X+25 | late Jan; at Kluang 31 Jan (X+54) | ~25–30 days late |
| 56th Div lands Kuantan–Mersing | as needed | not used | — |
| Johore Strait | not timed | 31 Jan (X+54) | — |

The plan's "IGHQ" variant had the advance force waiting ~40 days north of the frontier. 25th Army replaced it with an immediate dash to the Perak (Part 5, 0833–0834).

## (d) Bridges, demolitions and supply
- **Demolitions** (the main brake):
  - railway bridges south of the frontier (13 Dec);
  - the **Muda** bridges at Gurun/Kuala Ketil and south of Sungei Patani (14–17 Dec), causing a several-day halt for rebridging;
  - the Selama area (Krian crossed in folding boats on 21 Dec);
  - Kurau bridge (stopped the tank group, 25 Dec);
  - **Kuala Kangsar rail and road bridges (blown morning 23 Dec)**;
  - the **Blanja pontoon (24 Dec)**;
  - "every bridge" Kampar–Sungkai (3–4 Jan);
  - KL airfield and station (10 Jan);
  - roads and bridges throughout Johore;
  - the **causeway, broken in two places** (31 Jan).
- **Captured intact:** the Slim road bridge (13:30, 7 Jan) and Parit Sulong bridge (16:00, 20 Jan).
- **Repair:** the 2nd Railway Unit was to make the Kuala Kangsar bridge passable for motor transport (order of 25 Dec). Ground airfield units repaired airfields close behind the front; Kluang airfield in particular.
- **Supply:** Penang yielded large stocks (19 Dec). Captured rolling stock was used from Singora on 8 Dec. The 25 Dec order sent railway-unit craft to Lumut for seaborne moves at 16:00 on 30 Dec. The plan's logistics (0850) relied on rail and sea and on local resources, with Thai procurement of rations.
- **Air interdiction:**
  - 50 lorries destroyed Kampar–Degong[?] on 1 Jan;
  - 4 tanks, 1 armoured car and 40 lorries at Paloh on 24 Jan;
  - 1 armoured car and 3 lorries at Ayer Hitam on 26 Jan.
- **RAF strength:** ~150 first-line aircraft early in January, ~100 by KL, ~40 after Gemas, then 40 lost over Endau.

## (e) Units placed here that the campaign map probably lacks
The 1:1 campaign map shows ~7 Japanese positions per day, mostly divisions and detachments. This document also places the following, which should be checked against the map:
- Miyamoto railway thrust unit (8–13 Dec);
- Tomono unit II/41i (Changlun, 11 Dec);
- Saeki Det (5 Recce);
- Penang Det (III/41i);
- Masaki Det (Yala–Betong–Kroh–Kuala Ketil–Ipoh, 14–28 Dec);
- the Watanabe seaborne force (11i);
- Yoshida (III/4 Gds) at Telok Anson and Sungkai;
- the Kunishi pursuit unit and its Itō and Oka battalions (Morib, Kajang, Port Dickson);
- the Iwaguro pursuit unit and its Ōgaki and Yamamoto battalions;
- Mukaide Det (1 Tk Regt);
- the Naganuma column (14 Tk Regt) and Kitayama unit;
- 6 Tk Regt (北部隊) at Bakri;
- Nasu unit (56i) at Kuantan;
- Koba Det (55i);
- the Guards engineers at Hat Yai;
- the Army battle HQ moves: Alor Star 16 Dec, Taiping 25 Dec, Ipoh 5 Jan, KL 12 Jan, Gemas 19 Jan, Kluang 28 Jan, Kulai 2 Feb, Skudai 3–4 Feb.

## (f) Coverage: positions per day (vs map's ~7)
168 positions fall on 56 of 59 days (8 Dec – 4 Feb). Only one day reaches 7 rows. The document **adds** detail (battalion moves, times) on its busy days, but it is **sparser** than the map on most days (median about 3). Use it to anchor and time the map's positions, not to replace them.

| Date | Day | Rows | Distinct units |
|---|---|---|---|
| 1941-12-08 | 1 | 9 | 5 |
| 1941-12-09 | 2 | 1 | 1 |
| 1941-12-10 | 3 | 1 | 1 |
| 1941-12-11 | 4 | 4 | 3 |
| 1941-12-12 | 5 | 3 | 3 |
| 1941-12-13 | 6 | 3 | 3 |
| 1941-12-14 | 7 | 2 | 2 |
| 1941-12-15 | 8 | 3 | 3 |
| 1941-12-16 | 9 | 1 | 1 |
| 1941-12-17 | 10 | 3 | 3 |
| 1941-12-18 | 11 | 3 | 3 |
| 1941-12-19 | 12 | 6 | 5 |
| 1941-12-20 | 13 | 1 | 1 |
| 1941-12-21 | 14 | 1 | 1 |
| 1941-12-22 | 15 | 0 | 0 |
| 1941-12-23 | 16 | 3 | 3 |
| 1941-12-24 | 17 | 4 | 2 |
| 1941-12-25 | 18 | 3 | 3 |
| 1941-12-26 | 19 | 3 | 3 |
| 1941-12-27 | 20 | 2 | 2 |
| 1941-12-28 | 21 | 4 | 4 |
| 1941-12-29 | 22 | 1 | 1 |
| 1941-12-30 | 23 | 0 | 0 |
| 1941-12-31 | 24 | 3 | 3 |
| 1942-01-01 | 25 | 5 | 4 |
| 1942-01-02 | 26 | 4 | 3 |
| 1942-01-03 | 27 | 2 | 2 |
| 1942-01-04 | 28 | 2 | 2 |
| 1942-01-05 | 29 | 3 | 3 |
| 1942-01-06 | 30 | 2 | 2 |
| 1942-01-07 | 31 | 4 | 2 |
| 1942-01-08 | 32 | 1 | 1 |
| 1942-01-09 | 33 | 2 | 2 |
| 1942-01-10 | 34 | 2 | 2 |
| 1942-01-11 | 35 | 5 | 4 |
| 1942-01-12 | 36 | 3 | 3 |
| 1942-01-13 | 37 | 2 | 2 |
| 1942-01-14 | 38 | 4 | 3 |
| 1942-01-15 | 39 | 3 | 3 |
| 1942-01-16 | 40 | 3 | 3 |
| 1942-01-17 | 41 | 1 | 1 |
| 1942-01-18 | 42 | 3 | 3 |
| 1942-01-19 | 43 | 5 | 5 |
| 1942-01-20 | 44 | 4 | 4 |
| 1942-01-21 | 45 | 1 | 1 |
| 1942-01-22 | 46 | 4 | 4 |
| 1942-01-23 | 47 | 2 | 2 |
| 1942-01-24 | 48 | 4 | 4 |
| 1942-01-25 | 49 | 6 | 4 |
| 1942-01-26 | 50 | 4 | 4 |
| 1942-01-27 | 51 | 5 | 4 |
| 1942-01-28 | 52 | 3 | 2 |
| 1942-01-29 | 53 | 3 | 3 |
| 1942-01-30 | 54 | 3 | 3 |
| 1942-01-31 | 55 | 3 | 3 |
| 1942-02-01 | 56 | 3 | 2 |
| 1942-02-02 | 57 | 2 | 2 |
| 1942-02-03 | 58 | 0 | 0 |
| 1942-02-04 | 59 | 1 | 1 |
## (g) Other useful content
- **Inset map 1 (0855):** British strength by area in Oct 1941:
  - North ~30,000 (Murray-Lyon);
  - North-east ~12,000;
  - Central west ~10,000;
  - Kuantan ~2,000;
  - South ~18,000, including Singapore 13,000.
  - Totals: regulars ~60,000 plus volunteers ~20,000; aircraft ~260.
- **Attached map 1 (0856–0861):** convoy track with times. 3rd Air Group 460 aircraft; navy 158.
- **Attached table 4 (0862–0863):** British/Indian/Australian brigade fates, e.g. 6/15 Bde formed after Jitra–Gurun, 12 Bde annihilated at Slim, 45 Bde annihilated at Muar–Bakri, 22 Ind Bde destroyed.
- **Singapore sheets (0864–0869):** outside the date range. Japanese losses on Singapore Island were killed 1,490 and wounded 3,329; ~100,000 prisoners.
