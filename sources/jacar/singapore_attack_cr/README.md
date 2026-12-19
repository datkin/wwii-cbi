# JACAR C14110616200 to C14110617000: III/114th Infantry Regiment, *Singapore capture operation combat report* (1-15 Feb 1942)

## What it is

- **Title:** 『新嘉坡攻略作戰戰鬪詳報　自昭和十七年二月一日至昭和十七年二月十五日　歩兵第百十四聯隊第三大隊』
  (*Singapore capture operation combat report, 1-15 Feb 1942, III Battalion, 114th Infantry Regiment*).
- **Issuing unit:** III/114i (歩兵第百十四聯隊第三大隊), commander **Major Kamemoto (亀本少佐)**. The 114th Infantry
  Regiment (game id `J_114INF`) belonged to the **18th Division** (Mutaguchi, code name 菊 Kiku). Its commander is written
  小久大佐 (Colonel Kohisa; the reading of the name is uncertain). The report uses the name 昭南島 (Syonan island) on
  616400@0571, so it was written after 17 Feb 1942. It is undated and unsigned in the pages read so far.
- **Form:** a handwritten fair copy in a neat hand (kaisho/semi-cursive, katakana orthography), on numbered pages (the
  original page numbers run 1-40+ in the lower margin). It has fold-out sketch maps and annex tables at the end of each
  chapter.
- **Archive:** 防衛研修所戦史室 (now NIDS), 南西 マレー・ジャワ (Nansei Malaya-Java) series, "小松史料" (Komatsu papers),
  donated 23 May 1956 (name redacted). Local PDFs: `cache/uploads/jacar/singapore_attack_cr/`.
- **Refs, pages and frames:** 9 JACAR refs, 229 PDF pages, frames 0552-0779.

  | ref | pp | frames | content |
  |---|---|---|---|
  | C14110616200 | 3 | 0552-0554 | archive cover, redacted provenance sheet, donor title sheet |
  | C14110616300 | 1 | 0555 | title page of the report |
  | C14110616400 | 44 | 0556-0599 | Part 1 situation before the fighting; Part 2 forces engaged and enemy quality/tactics; Part 3 weather, terrain, inhabitants; Part 4 the course of events 15 Nov 1941 - 7 Feb 1942 with the orders (114i Ko 35, 41, 45; Kame 15, 16, 21, 23); sketch map of the enemy on the division front (6 Feb); crossing order and signal code; two panorama sketches of the far shore |
  | C14110616500 | 30 | 0600-0629 | chapter: Johore Strait crossing, fight near Pt 140, 9 Feb (map p.26, tables pp.27-30) |
  | C14110616600 | 38 | 0630-0666 | chapter: Bukit Timah area, (1) fight near Pt 85 (Jurong Rd 12-mile post), 10 Feb; p.32 is an unnumbered split-filming target; map pp.33-34 (two halves), tables pp.35-38 |
  | C14110616700 | 26 | 0667-0692 | chapter: (2) fight near Pt 45 (SW of Bukit Timah), 11 Feb (map p.22, tables pp.23-26) |
  | C14110616800 | 32 | 0693-0724 | chapter: attack on the western fortress of Singapore, (1) fight near Pt 200 (500 m SE of the Reformatory School), 12 Feb (map p.28, tables pp.29-32) |
  | C14110616900 | 40 | 0725-0764 | chapter: (2) fight near Pt 135 (NW of Empire Dock), 15 Feb, with a summary of 13-15 Feb (tables pp.10-11, 22-23, 37-40; map p.36) |
  | C14110617000 | 15 | 0765-0779 | situation of both sides after the fighting; lessons / errors and points for the future (tables pp.13-15) |

- **Overlaps:** this is a battalion-level report inside the 18th Division's left wing. The 18th Division summary is in
  `sources/jacar/div18_combat_report/`; the 5th Division's Singapore report (the neighbouring division) is in
  `sources/jacar/div5_cr_singapore/`; the Army-level summary is in `sources/jacar/singapore_summary/` and
  `sources/jacar/cr7_singapore_island/`. No duplicate frames have been found so far. Redaction: provenance sheet 0553 and
  the donor's name on 0552 and 0554.

## Files

- `page_map.csv`: all 229 pages (rows refined to C14110617000 p.6; pp.7-15 still from the contact sheet). Pages not yet transcribed are typed from 40-dpi contact sheets and marked
  "not yet assessed" for legibility.
- `transcript.md`: C14110616200 to C14110616600 in full (116 pages), Japanese then English, with all map and sketch
  annotations and the annex tables.
- `events.csv`: 57 rows: the move from China to the strait, the orders, one header row per action from the Part 2 force
  tables, and the 9-10 Feb actions timed to the minute. `time` = Tokyo, `time_malaya` = Tokyo − 1:30.
- `forces.csv`: 30 rows (J task organisations; C rows are the Japanese estimates of the enemy they met).
- `results.csv`: 21 rows: enemy bodies per action, and for 9-10 Feb own killed and wounded, ammunition expended, weapons lost,
  prisoners and captures.
- `orders.csv`: 24 orders (114i Ko 35, 41, 45, 48, 52, Ko 53-56; Kame 15, 16, 21, 23-34).
- `strength.csv`: III/114i strength taking part from the annex 2 tables (9 Feb read; 10 Feb illegible).
- `STANDS_NOTES.md`: final stand proposals (S34, S35, S37, S38, S39, S40, S41, S44), strength rows, missing ids, "For the user". `LEDGER_NOTES.md`: final rule-ledger and logistics-evidence proposals (ammunition per battalion-day, counter-attacks, night attacks, artillery, mortars, rubber navigation).

## Legibility and conventions

- C14110616400 is a clean hand and mostly **good**. Fold-out maps and sketches are **fair** (pencil legend faint).
- Unit and place shorthand: 亀作命 = "Kame operation order" (the battalion's orders, after the commander's name);
  歩一一四作命甲 = 114i operation order series Ko; △ = triangulation point; 高地 = spot height in feet (e.g. 一五三高地 =
  Point 153); 聯隊砲 = 75-mm regimental gun; 速射砲 = 37/47-mm anti-tank gun; 五號/六號無線 = Type 5 / Type 6 wireless set;
  X日Y時 = X day, Y hour.
- Place names: 「アエルヒタム」 Ayer Hitam; 「シンパレンガム」/「シンパンレンガム」 Simpang Renggam; 「クライ」 Kulai; 「クルアン」
  Kluang; 「テンガ」 Tengah (airfield); 「サリンブン」/「サリバン」 Sarimbun; 「ブキテマ」 Bukit Timah; 「ジュロン」 Jurong;
  「リホーマトリースクール」 Reformatory School; 「エンパイアドック」 Empire Dock; 「テビングルントウ」 / Latin gloss
  "Tebing Runtoh" (the crossing point on the Johore shore).
- **Uncertain readings** (marked `[?]` in the transcript):
  - the hill number on 0557 (一〇[?]及一〇五高地);
  - the river 「カランジ」 Karanji[?] (0560), probably the "カラン河" of the 0596 sketch, not the Kranji;
  - the distance from the 12-mile post (一八〇 on 0561 vs 二八〇 on the chapter title 0630);
  - 一四五高地 on 0562 vs 四五高地 on the chapter title 0667;
  - the concentration point △三一七 (0586) vs △一五一 in order Ko 41 (0582);
  - 「ツリ[?]アン」, 「ボッテリ」[?] and 「ユリムブン」[?] in the artillery paragraph (0591);
  - "第四搜索隊[?]" (0589);
  - "左第一線中隊" (0589; the task organisation confirms 1st Company);
  - the names 小久 (regimental commander), 須向[?] (3rd echelon commander), 紙岡[?] and 戸津川[?];
  - the legend of the 0596 sketch.
- Item numbering in the original is irregular (e.g. two items numbered 二 in order Ko 35, item 六 for 五 on 0586); it is
  kept as written and noted.

## (a) Summary (pages done)

III/114i had spent 1941 on garrison in Kwangtung. It embarked at Humen on 2 Jan 1942, staged at Cam Ranh, and landed at
Singora on 22 Jan. It then went south by lorry as the 4th echelon of 114i (Alor Star - Taiping - Tapah - Kuala Lumpur -
Gemas). It de-bussed at Ayer Hitam on 31 Jan, marched via Simpang Renggam, and concentrated south of Kulai on 2 Feb. It
moved up to the strait on 5-6 Feb and concentrated east of Point 153, 3 km NE of Tebing Runtoh.

114i was the 18th Division's **Left Wing**. Its attack order Ko 45 (7 Feb, 09:00 Tokyo) put II Bn (with 11 Coy) as the right
first line, crossing from east of Pt 52 against Pts 105/150, and 1st Company as the left first line, crossing from east of
Pt 90 against Pt 140. I Bn was the second line, and **III Bn (less 11 Coy) was the reserve**, crossing after the second
line on the night of 8/9 Feb. Order Ko 45 also gives:
- the 5th/18th Division boundary (Sarimbun river mouth - west end of Tengah airfield - Pt 437, 1 km NW of Bukit Timah);
- the artillery plan (fire planned from 12:00 Tokyo on X day; one Army artillery battalion on counter-battery);
- direct air support by the 75th Air Regiment and the 71st Independent Air Company;
- the password 山/川 and a brevity code.

Part 2 lists the battalion's five actions, with enemy strength, enemy bodies found and the own task organisation:

| date | place | enemy (J estimate) | enemy bodies found |
|---|---|---|---|
| 9 Feb | crossing fight at Pt 140 | ~400 | 82 |
| 10 Feb | Pt 85 near the 12-mile post, Jurong Rd | ~1,000 | 218 |
| 11 Feb | Pt 45 SW of Bukit Timah | ~700 | 102 |
| 12 Feb | Pt 200, SE of the Reformatory School | ~1,000, mostly Australian in the counter-attack | 214 |
| 15 Feb | Pt 135, NW of Empire Dock | ~200 British | 13 |

Parts 2-3 also assess the enemy's quality and tactics, the weather, terrain and inhabitants.

## (b) Findings for the game (from the pages done)

1. **III/114i's path across the island** follows 18 Div's centre-left axis: Pt 140 → Jurong Rd at the 12-mile post (10 Feb)
   → SW of Bukit Timah (11 Feb) → SE of the Reformatory School (12 Feb) → NW of Empire Dock (15 Feb). These map onto the
   stands S34/S35 (9 Feb), S37 (Jurong Line, 10 Feb), S39 (Jurong Rd / Sleepy Valley, 11 Feb), S41 (Holland Rd arc,
   12 Feb) and S44 (Depot Rd - Alexandra, 15 Feb). This is to be confirmed from the chapter narratives (616500-616900).
2. **Enemy tactics as the Japanese saw them** (0567-0568): prepared, registered artillery fire zones; dense barrages on
   units crossing them; no infantry-artillery-air cooperation. Mortar concentrations were effective. The infantry avoided
   bayonet fighting but sniped well. Every lost key point drew an immediate counter-attack, closely supported by
   interdiction and concentration fire. Road bends and junctions were always registered (0572).
3. **Terrain** (0571): the island has no tangled jungle. Rubber limits observation and fire to short range but hides troops
   from the air. The southern ridge (200-400 ft) carries only man-high fern, so it is open for fire and movement. No
   obstructing streams. Only 2-3 paved roads.
4. **Weather** (0570): dry, fine, >90°F; squalls rare; day marches slower than planned; water scarce; glare caused
   range-estimation errors; MG and rifle fire was limited by ammunition.
5. **Motor move** (0575): the battalion went from Singora (landed 22 Jan, concentrated 23 Jan) to Ayer Hitam (31 Jan) by
   lorry as the 4th echelon, over roughly 6 days from the 26th. The lorries returned to their parent unit at once (0579).
   Troops carried a half ration extra for the approach march (0576).
6. **Crossing planning:** order Ko 45 used X day / Y hour; the first wave crossed in two sectors; the crossing-cover unit
   (mountain battery + regimental guns) was on the home shore between Pts 70 and 90. The far-shore panorama sketches
   (0598-0599) grade the shore: "landing suitable", "cliff, unsuitable", "mangrove swamp, unsuitable", "suitable at high
   tide but underwater obstacles", with a strait width of "a little under 1,000 m".

## (c) Findings from chunk 2 (9-10 Feb, C14110616500 and C14110616600)

1. **9 Feb, crossing:** III Bn (less 11 Coy) left E of Pt 153 at 20:30 Tokyo [19:00 Malaya] on 8 Feb, crossed in the third
   trip after II Bn from 00:50 [23:20], first boat ashore 01:30 [00:00], landing complete ~04:50[?] [03:20]. The Army
   preparation fire was planned 12:00-24:00 [10:30-22:30] on 8 Feb (0602-0607).
2. **9 Feb, Pt 140:** as Left Wing reserve, III Bn followed the regiment SE towards Tengah and at 09:20 [07:50] met ~400
   "Australian and Indian" troops with mountain guns who had been pushed off the 5th Division's front and had rallied on
   prepared positions on Pts 140/120. Pt 140 was taken at 11:20 [09:50]; 82 bodies; own 6 killed, 20 wounded; a battalion gun
   was destroyed by an enemy aircraft's bomb; captures included 2 carriers, 6 vehicles and a searchlight (0609-0629). This
   answers the chunk-1 question: the "Pt 140 fight" was an encounter on the way inland, not the first-wave landing.
3. **9 Feb evening:** the battalion reached the Choa Chu Kang road at the 15-mile post (16:20 [14:50]) and bivouacked SW of
   Tengah; PW said ~5,000 enemy 2 km SE (0619-0622).
4. **10 Feb, Jurong road:** III Bn was 114i's first line (114i now the Right[?] Wing, with II/18 Mtn Arty, 5th Independent AT
   Coy and 2nd Coy 12th Engineers). It reached the Jurong Rd 12-mile post at 14:00 [12:30], surprised the enemy, and took
   Pt 45 (14:55), Pt 85 (16:00), Pt 86 (16:55) and an AA position at Pt 95 (17:25) [13:25-15:55 Malaya]. Several hundred enemy
   were cut off in the hollow S of Pt 85; 218 bodies, 30 PW; captures 15 HMG, 4 AA guns, 54 vehicles, 6 carriers, 16
   motorcycles. Own losses 13 killed (3 officers), 28 wounded (0631-0666).
5. **10 Feb night:** ordered at 20:10 [18:40] to cut the retreat SW of Bukit Timah; the 9th Coy commander was killed by shellfire
   at Pt 155 about 21:00 [19:30]; III Bn held the heights SW of Pt 155 and Pt 186 against several night counter-attacks for a
   dawn attack on 11 Feb (0651-0659).
6. **Ammunition per battalion-day:** 9 Feb: HMG 2,340, LMG 665, rifle 333; 10 Feb: LMG 6,025, HMG 1,860, rifle 1,070, and 25
   regimental-gun rounds (0628, 0665).
7. **Terrain:** swamp belts and rubber N of the Jurong road slowed the attack; the water was unfit to drink. The 1:25,000 map
   (1937 revision) was accurate; the 1:50,000 and 1:100,000 were not (0623-0624, 0660).
8. **Orders:** the full text of Kame Op Orders 24-34 and 114i Op Orders 48, 52, Ko 53-56 is transcribed. 114i appears to change
   from the Left Wing to the Right Wing on 10 Feb (the wing names are hard to read).
9. **Officers:** annexes 1-1 and 1-2 list the company and platoon commanders by name. The Kimura (10 Coy), Mōri (11 Coy) and
   Takani (12 Coy) platoons named in the narrative are identified there.

## (d) Findings from chunk 3 (11-12 Feb, C14110616700 and C14110616800)

1. **11 Feb, Pt 145 (not Pt 45):** the chapter title reads 一四五高地 (0667). After a night of counter-attacks on Pts 155/186,
   114i (Ko 57, 02:30 [01:00]) made III Bn regimental reserve E of Pt 186; at ~11:00 [09:30] 114i passed under Maj Gen Takumi
   (23 Bde) beside a battalion of 55i (Ko 58), and III Bn became the centre front line to cut the retreat S of Bukit Timah
   (0668-0678).
2. **11 Feb attack:** from 11:35 [10:05] III Bn attacked past Pt 145; enemy guns near Bukit Timah fired concentrations and a
   covering barrage that stopped the main body; 10 Coy's Kimura platoon alone took Pt 125 NE of Pt 120 (~12:20 [10:50]); shells
   hit the battalion command group and killed the adjutant. A "friendly unit" broke into Bukit Timah village first; at 15:00
   [13:30] 114i Ko 60 ordered pursuit towards Keppel Harbour, naming the Tiger Beer brewery, Ayer Rajah Rd and the Alexandra
   stream; III Bn night-marched through rubber to I Bn's position (~23:00 [21:30]) (0679-0686).
3. **11 Feb results:** enemy ~700 with field/mountain guns and mortars, 102 bodies, PW 31; own killed 1/3/6, wounded 2/10/33[?]
   (0687-0692). The 1:25,000 map matched the ground; the Land Survey 1:50,000-1:100,000 did not (0687).
4. **12 Feb, Pt 200 (Reformatory School):** III Bn was shelled all night 11/12 in its assembly area W of Pt 158 (peak 04:00
   [02:30]). Ordered at 16:50 [15:20] to take Pt 200 by a dusk attack as the jump-off for the division's dawn attack (Ko 62),
   10 Coy and 2/12 Engr Coy crossed the saddle at 19:50 [18:20], took the plateau NW of Pt 200 with the bayonet ~20:30 [19:00]
   and Pt 200 ~21:00 [19:30] (0694-0706).
5. **12 Feb night:** Australian/British counter-attacks of 300-600 from 21:15 [19:45], hand-to-hand and grenade fighting, enemy
   mines; the 10 Coy commander was shot and the 12 Coy commander killed; the wire to the regiment was cut and a runner took
   an hour; 8 Coy (II Bn) and medics were sent (Ko 63); the enemy withdrew after 02:00 [00:30] on 13 Feb (0708-0717).
6. **12 Feb results:** enemy ~1,000 British/Australian with strong artillery, "counter-attacks of unprecedented tenacity",
   214 bodies, PW 16; own killed 2/10/21, wounded (3)4/12/(3)30. Captures included 50 telephones, 3 searchlights, a sound
   locator, 1,000 [coils] of wire and 500 [cans] of heavy oil (0718-0724).
7. **Ammunition per battalion-day:** 11 Feb rifle 1,743, LMG 1,970, HMG 1,200; 12 Feb rifle 2,760, LMG 4,430, HMG 3,610, grenades
   115, discharger 121, bn gun 54, regt gun 14 (0691, 0723). Rifle rounds were fed to the LMGs (0691).
8. **Orders:** full text of 114i Ko 57-63 and Kame 35-41.
9. **Spot heights:** the 114i/56i heights 120/125/127/200 match the Commonwealth feature numbers (S41's feature 127): both sides
   used the British 1:25,000 sheets.

## (e) Findings from chunk 4 (13-15 Feb, C14110616900; lessons C14110617000 pp.1-6)

- **13 Feb: III Bn goes into reserve.** After the night counter-attacks on Pt 200 the regiment (Ko 64, 1200 Tokyo / 1030 Malaya)
  attacks towards the Pasir Panjang heights with II Bn leading, I Bn second and III Bn in reserve; 56i is on the right. The
  Left Wing has two independent AT companies, a battalion of 18th Mountain Artillery and a company of the Independent Mortar
  Unit attached. III Bn leaves Pt 200 at 1400 (1230) and is at the SW foot of Pt 125 by 2000 (1830). Ko 65: the enemy "firmly
  holds" Pts 220-100-105, and the division holds and prepares to attack on the 14th (0726-0734). **The division does not
  advance on the afternoon of 13 Feb.**
- **14 Feb:** the day opens with an artillery duel. Ko 66 (0900 / 0730) orders an attack on Pts 225/226 towards Alexandra Rd at
  1200 (1030). At 1700 (1530) the regiment, now called the **Right Wing** (55i is the Left Wing from that night), reports the
  enemy "escaping by boat through the Keppel channel". III Bn is sent to "Pasir Panjang Battery No. 4" but is held up behind the
  first-line battalions, which have "not yet advanced as planned". It reaches SW of Pt 95 at 2100 (1930). Ko 68 (2200): the
  enemy has been "squeezed into the S tip of the island" (0736-0746).
- **15 Feb: the final attack.** Ko 69 (0200) sets an artillery programme of 0830-1000 (0700-0830 Malaya) against positions and
  houses, then counter-battery. III Bn passes through II Bn to attack Pt 135 (Gillman Barracks) towards Empire Dock, planned
  for 1000. In fact III Bn deploys at the Tiger brewery on Alexandra Rd only at about 15[20?] (13[50?]). **Commonwealth
  artillery fire lasting about 2.5 hours** then pins it in the saddle NE of the brewery until about 1700 (1530). It attacks along
  the main road against about 200 British and Australian troops, reaches the Gillman Barracks hill at 1900 (1730) and takes
  Pt 210 at 1920. At 1920 (1750 Malaya) comes word that "the enemy has surrendered unconditionally" (0748-0754, map 0760).
  This is a clean timing anchor for the cease-fire on this sector.
- **Costs and results, 13-15 Feb:** no killed. Wounded: 2 NCOs and 2 men (13 Feb), 1 man (14 Feb), and 1 officer, 1 NCO and
  (3)7-8 men (15 Feb). The narrative's enemy dead for 15 Feb is left blank. Strength taking part: III Bn **2 officers** (+3 in
  brackets), 17 NCOs and 475 men. With 2/12 Engr (1/3/34) and 5th AT Coy (4/14/24) the total is about 7 officers and 533 men.
  On 15 Feb 12th Coy was led by an acting sergeant-major (table 1-5).
- **Ammunition, 15 Feb (a 3-4 h attack against ~200 men):** LMG 1,430, HMG 1,150, grenades 18, battalion gun 13, pistol 80.
  No rifle row.
- **Captures at Gillman Barracks:** about 1,500 prisoners (50 officers, 200 NCOs, 1,250 men), "of whom about 500 are fit
  combatants" (the rest presumably patients of the Gillman hospital, which III Bn was ordered to guard). Also 4 HMG, 6 LMG,
  29 rifles, 3 SMG, 1 AT gun, 35 lorries, 8 horses and many medical stores (0764).
- **After the surrender:** one company (~60 men) goes to Empire Dock under the 46th Anchorage HQ (Ko 71). The regiment later
  concentrates at Batu Anam (Johore) to mop up (0766).
- **Lessons (617000 pp.3-6):** the far-shore cliffs judged climbable were not, which restricted exits and cut crossing capacity.
  Boat breakdowns broke the landing order, so units landed mixed and dispersed. Liaison from regimental HQ was lost until the
  evening of 9 Feb. In rubber, enemy SMG hip fire caused "considerable losses", and fast-firing automatic weapons are essential
  in ferny jungle. Artillery positions are hard to find on the island, so the infantry often fights alone. Enemy mortars were
  "most effective", so mortars are essential for the Japanese too. Keeping direction in rubber is hard even by day. On 10 Feb
  9th and 12th Coys mistook Pt 85 for Pt 8[6?] and went to the wrong objective line. The enemy "tends to fight a
  counter-attacking defence": after the dusk capture of Pt 200 (12 Feb) he massed S of it. (The passage continues on 0771.)
- **Uncertain readings in this chunk:** the distance of Pt 135 from Empire Dock (map 0760 "西北二粁" 2 km NW; annex tables
  "西南[?]約三粁"); "△一[三?]五" in Ko 66 (0737); time of Kame 47 and of III Bn's departure (0751); deployment time
  "一五[?]二〇[?]" (0753); the place 「ダイビ[?]ビ[?]ン」 (0766); the men cells of tables 2-6 and 2-7.

## (f) Findings from chunk 5 (lessons and summary annexes, C14110617000 pp.7-15)

- **The enemy and the counter-attack (0770-0771):** after the dusk capture of Pt 200 the enemy massed S of it, enveloped the captors
  and concentrated dense fire on them. The battalion's remedy: have fire ready to stop counter-attacks before the point is taken.
- **Shellfire (0771, 0774):** digging in was in the manuals but was not done until the men had been under fire; a standing-depth
  individual pit kept losses "extremely light" even under annihilating fire, so every man needs a light entrenching tool.
- **Night fighting (0772):** C fire-reliance "was displayed to the full at night too"; SMG sweeping fire at close quarters caused
  great losses to the closing J units. C interdiction fire on key points was "timely and apt", which the J put down to hostile
  inhabitants signalling.
- **Equipment wanted (0773-0776):** 2-4 mortars per battalion (the bn gun convertible to a mortar); SMGs or automatic rifles in the
  discharger squads and for snipers; better grenades (British and Chinese ones "far superior"); rubber-insulated field wire like
  the British; cotton instead of leather; a pack like the British one (the J pack "a relic of a past era"); a folding sun helmet;
  a processed ration (rice cake or bread) between carried rations A and B.
- **Summary annex 2, casualties 9-15 Feb (0777):** battalion group killed 62 (7 offrs, 18 NCOs, 37 men), wounded 145 (+11
  bracketed) ((3)7 offrs, (3)39 NCOs, (5)99 men); III Bn alone killed 55, wounded 116. No missing. The killed and wounded columns
  add up; the strength cells are crowded with bracketed figures and do not add up (officers (14)50 in all, III Bn (14)22).
- **Summary annex 3, ammunition and weapons lost 9-15 Feb (0778):** rifle 5,906, LMG 14,520, HMG 10,190, grenades 228, pistol 156,
  discharger 324, bn gun 117, regt gun 39, AT 5 HE + 12 AP, smoke 8. The LMG, rifle and bn-gun totals equal the sums of the daily
  tables. Weapons lost: 1 bn gun, 24 rifles, 3 LMG, 1 discharger and fittings, all to shells and air bombs.
- **Summary annex 4, captures 9-15 Feb (0779):** 1,577 PW (52 offrs, 211 NCOs, 1,314 men); 38 LMG, 2[2?] HMG, 185 rifles, 14 SMG,
  4 AA guns, 3 mortars, 1 AT gun; 95 motor vehicles, 8 carriers, 17 motorcycles, 5 searchlights, 2 sound locators, 50 telephones;
  27,500 rifle, 5,000 automatic-rifle and 2,400 AA rounds.
- **Uncertain readings in this chunk:** 「作[戰?]要」 (= 作戰要務令, 0771); 「[猛烈?]」 (0772); the item numbers (二)/(三) of
  被服 and 糧秣 (0775, the original repeats (二)); the 12th[?] Independent AT Coy platoon and all the men's strength cells of
  annex 2 (0777); the HMG figure 2[2?] and the 「[テ?]コ[?]エ[?]」 rounds of annex 4 (0779, the unidentified item of 0724); the
  last lost-weapon item 「[九三?]式[眼鏡?]」 (0778).
- **Gillman Barracks defender:** not identified in the repo; see STANDS_NOTES "For the user" 3-4.

## Coverage

- **Transcribed in full: the whole item.** C14110616200 pp.1-3, C14110616300 p.1, C14110616400 pp.1-44 (frames 0552-0599);
  C14110616500 pp.1-30 (0600-0629); C14110616600 pp.1-38 (0630-0666, plus the unnumbered target sheet p.32); C14110616700
  pp.1-26 (0667-0692); C14110616800 pp.1-32 (0693-0724); C14110616900 pp.1-40 (0725-0764); C14110617000 pp.1-15 (0765-0779).
  229 pages. Page 0553 is a blank redacted sheet (one line). Pages 0777-0779 are landscape sheets with the table on the left half
  and the right half blank.
- **Partly legible:** annex table 2-2 (0664), where a dark gutter band hides most of the strength rows. The men's strength cells
  of tables 2-3 (0690), 2-4 (0722), 2-6 (0747), 2-7 (0762) and the summary table 2 (0777) are faint or crowded and marked `[?]`.
  In 617000 pp.3-8 (0767-0772) the hand is smaller and fainter; a few words are marked `[?]` or `[illeg]`.
- **Not reached:** nothing.
- **Outputs:** page_map.csv (all 229 pages), transcript.md, events/forces/orders/results/strength CSVs, STANDS_NOTES.md (final
  proposals for S34, S35, S37, S38, S39, S40, S41, S44), LEDGER_NOTES.md (final). The lessons (0767-0776) have no CSV rows; they
  are in LEDGER_NOTES and section (f).
