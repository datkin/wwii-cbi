# JACAR C14110572800 to C14110574000: 5th Division combat report, Southern Malaya (13 Jan - 1 Feb 1942)

## What it is

- **Title:** 『軍事極秘 松馬戦詳第四號 南部馬來攻略作戰戰闘詳報』 (Combat Report No. 4, Southern Malaya operation), 5th Division
  (松井兵團, GOC Lt-Gen Matsui Takurō). The title page gives the period as 18 Jan - 1 Feb 1942, but the narrative starts at Kuala
  Lumpur on 11-13 Jan, and the appendix tables run from 13 Jan to 1 Feb.
- **Ground covered:** the trunk road and railway from Kuala Lumpur through Seremban, Tampin, Gemas, Segamat, Labis, Yong Peng, Ayer
  Hitam, Kluang, Renggam, Simpang Renggam, Layang Layang, Sedenak and Kulai to Johore Bahru. The Guards Division (coast) and 18th
  Division (east coast) appear only as neighbours.
- **Archive:** 防衛研究所 (NIDS) Malaya series 南西-馬來・爪哇-003, frames 0792-1017. 13 JACAR items, C14110572800 to C14110574000:
  227 PDF pages. Local PDFs are in `cache/uploads/jacar/div5_cr_south/` (see `sources/url_registry.csv`).
- **Structure:**
  - Archive cover and title: 572800-572900.
  - Situation before the fighting: 573000.
  - Weather, terrain and inhabited places: 573100 (sunrise table; about 80 road bridges repaired; swamp).
  - Strengths, enemy formations, organisation and tactics: 573200 (two faint fold-out charts of the British and Australian units met).
  - **Course of the fighting, day by day, 13 Jan - 1 Feb, with Division orders in full and a sketch for most days:** 573300-573600.
  - Situation after the fighting: 573700 (with a concentration sketch at Skudai - Johore Bahru).
  - Mistakes and lessons: 573800 (two items).
  - Citation: 573900 (a platoon of 6/II/11 Inf, killed to the last man near Mengkibol, 26 Jan).
  - **Appendix tables: 574000** (killed and wounded by unit; captures; seized supplies; ammunition expended and weapons lost; fuel
    expended).

## Files

- `page_map.csv`: all 227 pages (frame 0997 has a "0997-2" page, so 228 lines with the header).
- `transcript.md`: page by page, Japanese (diplomatic, [?] for doubtful readings) and then English.
  - In full: the narrative 11 Jan - 1 Feb, every Division order, the lessons, the citation and the five appendix tables.
  - Summarised: the two faint fold-out charts of enemy forces (0805-0806) and the day sketches (labels and times transcribed; the
    drawing described).
- `events.csv`: 91 rows (11 Jan - 1 Feb). Times as written (Tokyo); `time_malaya` = Tokyo − 1:30.
- `orders.csv`: 14 rows (all Division orders, plus a 25th Army order summarised in the text).
- `forces.csv`: 29 rows (Japanese task organisation by date; Japanese estimates of the enemy).
- `results.csv`: 83 rows (killed and wounded by unit, captures, seized rice, ammunition and fuel expended, weapons and vehicles lost).
- `strength.csv`: header only. The report gives **no strength return** for 5th Division or its units in this period.
- `STANDS_NOTES.md`, `LEDGER_NOTES.md`: proposals for the coordinator.
- Page references are `ref@frame`.

## Legibility and conventions

- Neat pen handwriting, mostly good. Faint or speckled pages, read with contrast raised: 0805-0806 and 0810 (charts and Indian
  battalion organisation, poor), 0874-0875, 0936, 0938, 0946, 0948, 0950, 0955, 0968, 0974, 0978, 0982, 0984, 0992, 0996, 1004 (right
  edge cut at the fold). Uncertain numerals are marked [?].
- One gap: the end of para. 1 and para. 2 of Order Kō 346 (26 Jan) are on neither 0931 nor 0932; probably a page not filmed.
- **Times are Tokyo time (UTC+9).** Malaya = Tokyo − 1:30. The weather page gives sunrise ~08:20 Tokyo in mid January.
- **Milestones:** in Johore the report uses the road milestones counting down to Johore Bahru (Segamat ~MS 107-112, Labis ~MS 96-100,
  Yong Peng ~MS 63-66, Ayer Hitam bridge MS 60, Simpang Renggam ~MS 46-48, MS 41-31 the Namazie Estate stretch, Sedenak ~MS 27-29,
  Kulai ~MS 19-20). These are the same as the British "MP" numbers in the AWM diaries. Railway miles (鐵道哩標 430-466) run separately.
- **Order numbers:** the late orders are clearly three-digit, 松作命甲第三四六號 (346, 26 Jan), 351, 356, 358, 360. The early ones were
  transcribed as 32, 34, 38, [4?]3, [?]9, [?]0; a zoom suggests they too are three-digit (3x2, 3x9 ...). Treat the early numbers as
  unverified; dates and times are sure.
- **Unit names:** forces are called by commanders: Kawamura force (9 Bde: 11i, 41i), Sugiura force (21 Bde: 21i, 42i), Andō force
  (42i), Harada force (21i), Watanabe force/echelon (11i), Okabe force/echelon (41i), Mukaida detachment/echelon (1 Tank Regt), Saeki
  force (5 Recon Regt), Hanawa Bn (Lt-Col Hanawa; the advance party of 14 Jan, II/42i less a coy). Battalions by commander: Ōmoto[?],
  Sasaki, Kobayashi (II/42i), Miyamoto, Shiba, Ichikawa, Tomono[?], Misō[?], Watanabe (II/11i). 15PS on sketches = 15th Independent
  Engineer Regt (No. 1 Engineer Group); 5P = 5th Engineer Regt (No. 2 Engineer Group).
- Place names as written: 「ゲマス」 Gemas, 「ゼメンタ」 Jementah, 「バツアナム」 Batu Anam, 「ブロカサップ」 Buloh Kasap, 「セガマト」 Segamat,
  「ゲヌアン」 Genuang, 「ラビス」 Labis, 「パロー」 Paloh, 「ニヨル」 Niyor, 「ヨンペン」 Yong Peng, 「アエル、ヒタム」 Ayer Hitam, 「クルアン」
  Kluang, 「メンキボール」 Mengkibol, 「レンガム」 Renggam, 「ラヤンラヤン」 Layang Layang, 「セデナク」 Sedenak, 「クライ」 Kulai,
  「セナイ」 Senai, 「スクダイ」 Skudai, 「テブラウ」 Tebrau, 「ナマジエステート」 Namazie Estate, 「フイ・ジー・ロック・エステート」 (an estate
  ~6 km E of Senai, reading uncertain).

## (a) Summary

- **13-18 Jan, Kuala Lumpur to Gemas.** The Mukaida Detachment (1 Tank Regt + III/41i) pursued ahead while the division moved by
  echelons from Kuala Lumpur (main body left 15 Jan 12:40). The Mukaida Det lost **about 20 killed and 60 wounded and sick** from the
  evening of 14 Jan to the 15th, 14 km W of Gemas (Gemencheh), took Gemas by a dusk attack of infantry, tanks and artillery (entered
  22:00 15 Jan), then was held east of the Gemas river until 18-19 Jan. The 50 m Gemas river bridge was repaired under shellfire,
  finished 20:30 18 Jan.
- **19-21 Jan, Batu Anam and Segamat.** Batu Anam fell 10:30 19 Jan; the Order of that day identifies the defenders as the 8th
  Australian Division's anti-tank regiment. The Andō force's hook via Jementah led the division to shift its main effort to the south
  (19 Jan). Saeki force entered Segamat 12:30 20 Jan; the enemy east of the Segamat river left before dawn 21 Jan. On 20 Jan the
  division reorganised for a leap-frog pursuit by brigades and pulled the tanks back as the **Mukaida Echelon**.
- **22-25 Jan, Labis to Yong Peng and Kluang.** Four bridges Genuang-Labis (140 m in all) done by 21:00 22 Jan. Positions near MS 86
  (about 8 guns) and MS 76 broken 22-23 Jan. Paloh - Yong Peng road: 4 m wide, six blown bridges, neck-deep swamp both sides. Yong
  Peng 24 Jan (Sasaki Bn 08:30). Counter-attack by **12-13 "tanks" [carriers]** near MS 61-63 on 24 Jan beaten off, 2 captured.
  Kawamura went down the railway to Niyor and took Kluang (23:15 25 Jan).
- **26-28 Jan, Ayer Hitam, Kluang, Renggam.** Harada's 03:00 night attack took Ayer Hitam 05:30 (Order: 05:50) 26 Jan. The main
  effort shifted to the railway (Order 346) because of the swamp defile at Simpang Renggam, then back to the main road (Order 351, 28
  Jan) because there are no vehicle roads south of Layang Layang. Simpang Renggam (about 500 men, 6 guns, 10 mortars) taken 21:30
  27 Jan; enemy lines MS 42-40 with six heavy mortars broken 28 Jan.
- **29-31 Jan, Namazie Estate to Johore Bahru.** A counter-attack by about 1,000 at MS 30 (12:50 29 Jan) repulsed; the enemy at MS 29
  withdrew at midnight 29/30 under fire of the field-gun and medium battalions. Kulai entered 03:40 31 Jan. At 11:05 31 Jan the
  division learned the Causeway was down; Harada occupied the heights NW of Johore Bahru at 16:55. JB cleared 1 Feb; about 1,500
  stragglers met E of Senai, 300 disarmed.
- **Losses, 13 Jan - 1 Feb (5 Div units only):** 353 dead (19 officers and 315 men killed, 17 died of wounds, 2 of disease), 550
  wounded, 1 missing. 41i 125 dead, 21i 102, 11i 65, 42i 40. The table leaves out 1 Tank Regt and other attached units.
- **Captures (with attached units):** 701 prisoners (19 officers, 66 NCOs, 578 men, 38 Malay volunteers), 336 rifles, 47 LMGs, 10 AT
  guns, 13 mortars, 10 field guns, 14 tanks/carriers, 81 lorries, 45 cars; rice 650 t at Seremban and 600 t at Johore Bahru.

## (b) Pace, bridges and engineers

| Stretch | Dates (Tokyo) | Miles (approx.) | Rate |
|---|---|---|---|
| Kuala Lumpur - Gemas (pursuit, no fighting until Gemencheh) | 13-15 Jan | ~130 by road | battle HQ "bounded 60 km in one go" to Seremban 15 Jan |
| Gemas - Segamat (held at Gemas river, Batu Anam, Buloh Kasap) | 15-21 Jan | ~25 | ~4 mi/day |
| Segamat - Yong Peng | 21-24 Jan | ~45 | ~15 mi/day |
| Yong Peng - Simpang Renggam (Ayer Hitam fight) | 24-27 Jan | ~18 | ~5 mi/day |
| Simpang Renggam - Johore Bahru heights | 28-31 Jan | ~45 | ~12 mi/day |

Bridge repair times given in the text (Tokyo times):

| Bridge | Size | Available to repair from | Done | Elapsed |
|---|---|---|---|---|
| Gemas river (E of Gemas) | 50 m | 16 Jan (under shellfire) | 20:30 18 Jan | ~2.5 days |
| Buloh Kasap | ~30 m, 5 m high | night 19/20 Jan | foot 06:30, vehicle 16:00 20 Jan | ~16-20 h |
| 10 km S of Batu Anam | 25 m | 20 Jan, one company | 18:30 20 Jan | same day |
| Segamat | 65 m | enemy gone before dawn 21 Jan; 3 coys | 19:00 21 Jan (Order expected 22:00) | ~15 h |
| 500 m S of Segamat | 20 m river | 12:30 21 Jan | 20:00 21 Jan | 7.5 h |
| Genuang - Labis, 4 bridges | 140 m total | 21-22 Jan | 21:00 22 Jan (Genuang 14:00) | ~1 day for 4 |
| Ayer Hitam, MS 60 | ~50 m, two crossings | 05:30 26 Jan | 17:00 and 21:30 26 Jan | 11.5-16 h |
| MS 41 - 38, 4 bridges (No. 2 Gp) | | night 28/29 Jan | 11:00, 12:30, 13:40, 16:00 29 Jan | ~1-1.5 h apart |
| MS 34, S of MS 33, N of MS 31 (No. 1 Gp) | | evening 29 Jan | 06:30, 12:00, 16:30 30 Jan | ~4-5 h each |
| MS 25 - 21, 7 demolitions (No. 1 Gp) | | before dawn 31 Jan | 6 of 7 by 18:00 31 Jan | ~2-3 h each |

- Demolition density: 7 bridges between MS 36 and 31, 7 between MS 25 and 21, 6 on the Paloh - Yong Peng road, 3 between Ayer Hitam
  and Kluang, about 80 road bridges in the whole operation (0803).
- The two engineer groups leap-frogged; from 24 Jan the engineers were centralised under the division, because the demolitions kept
  separating the infantry from its artillery.
- Infantry bypassed blown bridges on foot or bicycle at once; the artillery and lorries waited (artillery held at MS 82 by the MS 81
  bridge on 23 Jan; mountain guns manhandled forward 19/20 Jan; the field-gun battalion sent round by Bekok - Paloh - Niyor to Kluang).

## (c) Tanks, air, supply and command

- **Tanks.** 1 Tank Regt led to Gemas (Mukaida Det), was beaten at Gemencheh/Gemas, and from 20 Jan was kept back as the Mukaida
  Echelon, bounding forward behind the infantry (MS 41 on 30 Jan, MS 27 on 31 Jan). It fired 25,110 MG and 254 gun rounds in the
  period; 2 medium and 2 light tanks were lost (table, attached units included).
- **Air.** British air attacks near Gemas on 16 Jan "made traffic control good at once" (lessons). From 22 Jan the division asked for AA
  cover at demolition sites. 3rd Air Group moved to Kluang 29-30 Jan; a wireless link was set up from battle HQ to the Kluang base.
- **Supply.** No ration or ammunition shortage is reported. Expended in 20 days: 100,454 rifle and 39,563 MG rounds and about 5,371
  field and medium artillery rounds. Fuel: 4,230 containers of petrol (if 18-litre cans, ~76,000 L, ~3,800 L a day). Seized rice at
  Seremban and Johore Bahru far exceeded the division's needs. 100 lorries under Maj Tokoro were sent back to Singora on 21 Jan to lift
  18th Division. Vehicles not needed for fighting were left behind at Kuala Lumpur (14 Jan) and near MS 31 (31 Jan).
- **Command.** Orders were given orally to recipients who wrote them down, then printed; the gist went by telephone or telegraph
  first. A mix-up over which road junction the Andō force had reached (19 Jan) sent the artillery into an enemy position; the lessons
  call for exact place references.

## (d) Comparison with other sources in the repo

- `sources/jacar/campaign_summary_to_31jan/` (25th Army summary): Simpang Renggam broken into 16:00 and taken 21:30 Tokyo 27 Jan; this
  report agrees (Hanawa Bn attacked 16:00, took it by 21:30; 0949).
- `sources/jacar/11inf_3coy_1942/`: the Hanawa Bn's three repulsed counter-attacks east of Gemas 16-17 Jan also appear here (0848).
- AWM 2/30 Bn: blew the Gemencheh bridge 14 Jan; this report's ~20 killed and ~60 wounded and sick for the Mukaida Det (0835) is the
  first Japanese casualty figure for S22-S23. 2/30 left Ayer Hitam 20:30-21:00 25 Jan; the Japanese night attack went in at 03:00
  Tokyo 26 Jan (01:30 Malaya), on a rearguard or an empty position.
- AWM 2/26 Bn, 30 MP 29 Jan (S54): the Japanese record a counter-attack by about 1,000 at MS 30 (12:50 Tokyo, 11:20 Malaya) and the
  enemy at MS 29 withdrawing at midnight Tokyo (22:30 Malaya) under concentrated artillery fire; 2/26 withdrew 19:15.
- 22 Ind Bde (S32): the Tomono[?] Bn caught 400-500 enemy withdrawing along the railway north of Sedenak on 29 Jan and scattered them
  (0968); probably part of 22 Ind Bde.

## Coverage

All 227 pages were read. The narrative, orders, lessons, citation and tables are transcribed in full. The two fold-out charts of enemy
units (0805-0806) are poor and only partly read. The day sketches are described, with their times and labels transcribed.
