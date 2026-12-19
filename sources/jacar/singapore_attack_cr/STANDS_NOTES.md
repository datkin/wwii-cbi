# Stand notes: III/114i Singapore combat report (PRELIMINARY, chunk 1 of 4)

Status: these notes come from the front matter only (C14110616400: force tables 0560-0564, enemy assessment 0565-0569,
orders 0575-0595). The day-by-day chapters (C14110616500 to C14110616900) have not been read yet. **The last chunk is to
turn these notes into proper proposals** in the house format (`field: current -> proposed`, priority A/B/C), after
reading the current rows and `units/strength_timeline.csv`. Times below are Tokyo time with Malaya (−1:30) in brackets.

## Mapping of the battalion's actions to stands (to be confirmed)

| date | III/114i action (Part 2) | enemy (J estimate) / enemy bodies found | likely stand | note |
|---|---|---|---|---|
| 9 Feb | strait crossing, Pt 140, 2 km SE of the "Karanji" river mouth (jacar:C14110616400@0560) | ~400 with mountain guns / 82 | S34 (NW beaches) or S35 | III Bn was Left Wing **reserve** in order Ko 45 (jacar:C14110616400@0594), but is credited with the Pt 140 fight, the objective of the left first line (1 Coy). |
| 10 Feb | Pt 85, 180[?]/280 m E of the 12-mile post on Jurong Rd (jacar:C14110616400@0561) | ~1,000 with mountain guns, many HMG/LMG / 218 | S37 (Jurong Line) | candidate `alt_ja` on defender strength and losses |
| 11 Feb | Pt 45 [145?], 1 km SW of Bukit Timah (jacar:C14110616400@0562) | ~700 Br/Aus with field/mountain guns and mortars / 102 | S39 (Jurong Rd MS 9 / Pt 138 / Sleepy Valley) | |
| 12 Feb | Pt 200, 500 m SE of the Reformatory School (jacar:C14110616400@0563, 0565) | ~1,000 Br/Aus with tens of guns, heavy guns, AT guns / 214; counter-attack "mostly Australian" | S41 (Holland Rd arc, 22 Aus Bde) | the Australian counter-attack fits 2/18 and 2/29 in the Holland Rd arc |
| 15 Feb | Pt 135, ~3 km NW of Empire Dock (jacar:C14110616400@0563-0564) | ~200 British with mountain and AT guns / 13 | S44 (Depot Rd - Alexandra) | "British ~200" may be 2 Loyals (S44 has ~130) |

## Points for the last chunk to check

- **S34/S35, artillery timing:** order Ko 45 planned the 18 Div artillery opening at 12:00 [10:30] on X day
  (jacar:C14110616400@0591). The 5 Div report has registration 15:00-17:00 [13:30-15:30] and preparation from 18:00 [16:30]. Look in
  C14110616500 for the actual start, and for when III Bn crossed and landed.
- **S34, air:** the 75th Air Regiment and 71st Independent Air Company supported 18 Div directly (jacar:C14110616400@0587). Compare with
  the `air` field.
- **S41:** the J force at Pt 200 was III/114i less 11 Coy, plus the 114i regimental-gun company main body, 2/12 Engr less
  1 pl, and 1 wire section (jacar:C14110616400@0563). The J attacker strength comes from annex 2-4 (in 616800).
- **Attacker strengths:** the personnel annexes 附表第二ノ一 to ノ五 should give III/114i strength per action. Put them in
  `strength.csv` and propose rows for `units/strength_manual.csv` (`J_114INF`; there is no battalion-level id, so
  list it as missing if needed).
- **Missing ids, provisionally:** III/114i, the 12th Engineer Regiment (18 Div), the 5th and 12th Independent Anti-tank
  Companies, the 18th Mountain Artillery Regiment, and the 75th Air Regiment. Check them against `units/units.csv`.

## For the user (preliminary)

- Should Japanese "bodies left" counts per action go into `c_losses` as `alt_ja`? The figures are 82, 218, 102, 214 and
  13. They are battalion-front counts, so only part of a stand's total.

## Chunk 2 additions (C14110616500, C14110616600; 9-10 Feb) — still preliminary

Times Tokyo, Malaya in brackets. Everything below is to be turned into `field: current -> proposed` rows by the last chunk.

### 9 Feb: III/114i crossing and Pt 140 (S34 / S35)

- **Crossing timing (S34):** III Bn left E of Pt 153 at 20:30 [19:00] on 8 Feb, reached the crossing points at 23:00 [21:30],
  began crossing at 00:50 [23:20 on 8 Feb] in the **third trip, after II Bn**, and its first boat landed at 01:30 [00:00]
  under shellfire and illumination; landing complete by about 04:50[?] [03:20] near Pt 105 (jacar:C14110616500@0603-0607).
  The Army attack-preparation fire was planned for 12:00-24:00 [10:30-22:30] on 8 Feb (jacar:C14110616500@0602), i.e. the
  same window as order Ko 45. S34 `start` 1942-02-08T22:30 is consistent with the reserve battalion crossing ~1.5 h later.
- **The Pt 140 fight (answers the chunk-1 question):** III Bn did not cross with the first wave. As Left Wing reserve it
  marched SE from the landing area via Pts 105-102-140 to catch up and at 09:20 [07:50] ran into an enemy that the report
  says had been pushed off the **5th Division's front** and had rallied on prepared positions on Pts 140 and 120
  (jacar:C14110616500@0609-0610). Attack ordered ~10:00 [08:30], Pt 140 taken 11:20 [09:50], enemy fled E and SE
  (jacar:C14110616500@0614). This fits **S35** (Tengah - Bulim, start 07:15 Malaya) better than S34: an encounter with
  troops falling back from the beaches toward Tengah. Candidate `alt_ja` note on S35: "J: ~400 Aus/Ind (濠印軍) with several
  mountain guns, armoured car(s); 82 bodies at Pt 140 (jacar:C14110616500@0623)". Priority B.
- **J losses (S35 `j_losses`, partial):** III/114i killed 1 offr, 2 NCOs, 3 men; wounded 1 offr, 6 NCOs, 13 men (26 total)
  (jacar:C14110616500@0623, 0627). One Type 92 battalion gun destroyed **by an enemy aircraft's bomb**
  (jacar:C14110616500@0613, 0628) — check the `air` field of S35 (the J account also mentions enemy light bombers overhead,
  0610). Priority B.
- **Captures at Pt 140:** HMG 1, 2 light armoured vehicles (carriers), 6 motor vehicles, a searchlight with its generator
  truck, a wireless set (jacar:C14110616500@0629); 1 armoured car knocked out by the 3rd MG Coy (0616). Suggests the position
  included a searchlight post (beach-defence searchlight?) and carrier platoon elements.
- **Strength:** III/114i (less 11 Coy) took part with 22 officers, 17 NCOs, ~488[?] men (+ AT pl 1/2/~23)
  (jacar:C14110616500@0627). Proposed `units/strength_manual.csv` row (no battalion id exists; use J_114INF with unit_raw):

  | unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
  |---|---|---|---|---|---|---|---|---|---|
  | J_114INF | 1942-02-09 | jacar:C14110616500@0627 | Pt 140 | 527 | engaged | annex 2-1 (22 offrs + 17 NCOs + ~488 men) | med | III Bn less 11 Coy; men figure cramped | 歩兵第百十四聯隊第三大隊 |

- **Night 9/10 Feb:** PW said ~5,000 enemy 2 km SE of the bivouac SW of Tengah (jacar:C14110616500@0621) — fits 22 Aus Bde +
  44 Ind Bde regrouping on the Jurong Line (S37).

### 10 Feb: Jurong road, Pts 45 / 85 / 86 / 95 (S37, and toward S38/S39)

- **Command change:** 114i Op Order Ko 53 made 114i the Right[?] Wing (with II/18 Mtn Arty less 2nd Bty attached) and 56i the
  Left[?] Wing; III/114i was the regiment's first line on the Jurong road (jacar:C14110616600@0632-0633). Reading of the wing
  names is uncertain.
- **Timing (S37 start/end):** III Bn left its bivouac 13:00[?] [11:30], its heads reached the Jurong Rd 12-mile post at 14:00
  [12:30] and found the enemy unaware (closed to 200 m) (jacar:C14110616600@0637-0638). Pt 45 taken 14:55 [13:25], Pt 85 main
  position 16:00 [14:30], Pt 86 16:55 [15:25], AA position at Pt 95 17:25 [15:55] (0642-0643, 0650, map 0661-0662).
  S37 has `end` 1942-02-10T15:00 Malaya; the J record has organised resistance on this axis until ~15:55 Malaya and fresh
  fire from SW of Bukit Timah / Pt 180 at 21:00 [19:30]. Candidate: `end` 15:00 -> 16:00 (or note in `alt_ja`). Priority B.
  Note that S37's `start` (06:00 Malaya) is earlier than III Bn's arrival; the battalion's fight is the afternoon phase only.
- **Defender (alt_ja):** "~1,000 British, Australian and Indian infantry, artillery and AA units with several guns" (0659);
  enemy with field guns and mortars ~1 km E of Ulu Jurong village on the main road (0639); an AA position (4 AA guns captured)
  at Pt 95 (0650, 0666). **Cut-off:** "several hundred enemy" trapped in the hollow S of Pt 85 by 10 Coy's pursuit, throwing
  away their weapons (0643) — candidate `cut_off_men` note in `alt_ja`. Priority B.
- **C losses (alt_ja):** 218 bodies counted (0659), 30 PW (1 offr, 4 NCOs, 25 men) (0666). Stragglers were "shot or disarmed"
  (射殺シ或ハ武裝解除, 0644): bodies counts may include men killed after surrender; flag in notes.
- **Captures (S37 notes):** 15 HMG, 12 LMG, 4 AA guns, 2 mortars, 71 rifles, 54 motor vehicles, 6 carriers, 16 motorcycles,
  sound locator, searchlight, 600 shells (jacar:C14110616600@0666). The vehicle haul suggests a transport/AA park on the
  Jurong road. Priority B.
- **J losses (S37 `j_losses`, partial):** killed 3 offrs (incl. 9 Coy commander, and 12 Coy's Takani platoon commander), 3 NCOs,
  7 men; wounded 9 NCOs, 19 men (jacar:C14110616600@0659, 0664). J force: III/114i (all four rifle coys from 10 Feb), regt-gun
  pl, 5th Independent AT Coy, 2nd Coy 12th Engineer Regt (less 3rd pl), regimental signals, supported by II/18 Mtn Arty
  (0633, 0663). The strength rows of annex 2-2 are illegible on the film (0664).
- **Ammunition (10 Feb, III Bn + attached):** LMG 6,025, HMG 1,860, rifle 1,070, discharger 49, grenades 20, Type 98 110, Type
  92 bn gun 16, regimental gun 25, AT 17 (0665). Compare 9 Feb: HMG 2,340, LMG 665 (0628). For LEDGER_NOTES (ammunition
  expenditure per battalion-day of attack) in the last chunk.
- **S38/S39 lead-in:** at 20:10 [18:40] III Bn was ordered to cut the retreat SW of Bukit Timah and night-attack the village
  (Kame 33, 0652); at 23:30 [22:00] 114i Ko 56 changed this to a dawn attack on 11 Feb, with III Bn holding the high ground SW
  of Pt 155 and Pt 186 and repelling several counter-attacks in the night (0655-0659). Pt 186 = "1,500 m SW of Bukit Timah"
  (0632). Check S38 (Bukit Panjang - Bukit Timah, 2/29 and 12 Bde, 19:15-24:00 Malaya) and S39 for these night
  counter-attacks.

### Readings settled / still open

- **Pt 45 vs 145:** both exist. Pt 45 is on the Jurong road just W of Pt 85 (taken 14:55 on 10 Feb); Pt 145 is N of Pt 186
  (0651, 0656). The 11 Feb chapter title (0667) should be re-read with this in mind.
- **180 vs 280 m:** annex tables 3-2 and 4-2 (0665, 0666) write **一八〇米** east of the 12-mile post; the chapter title (0630)
  looks like 二八〇. Prefer 180 m.
- **「カランジ」 river:** the annex titles of 9 Feb say Pt 140 is "2 km SE of the カランジ river mouth" (0626-0629), and the
  narrative puts Pt 140 2 km SE of the landing point; consistent with a stream mouth in the 18 Div landing sector, not Sungei
  Kranji. Still open.
- **Missing ids:** 5th and 7th Independent Anti-tank Companies, 2nd Coy 12th Engineer Regt, II/18th Mountain Artillery, 56i
  (check `units/units.csv`).

## Chunk 3 additions (C14110616700, C14110616800; 11-12 Feb) — still preliminary

Times are Tokyo with Malaya (−1:30) in brackets. Final `field: current -> proposed` wording is left to chunk 4.

### 11 Feb: Pt 145 / Pt 186, SW of Bukit Timah (S39, S40, S41)

- **Chapter title settled:** the 11 Feb fight is at **Pt 145** (一四五高地), not Pt 45 (jacar:C14110616700@0667). Pt 145 is
  ~1 km SW of Bukit Timah village (annex titles, 0690-0692).
- **Night 10/11:** "repulsing several enemy counter-attacks" under shellfire all night on Pts 155/186 (0668). This fits S39
  (X Bn's perimeter N of Jurong trig, attacked 03:00 Malaya; Merrett's force surrounded N of Reformatory Rd 23:00) from the
  other side: III/114i was plausibly one of the forces the X Bn/Merrett parties ran into (not proven). Candidate S39 `notes`/`alt_ja`: "J (III/114i)
  report several counter-attacks on Pts 155/186 SW of Bukit Timah in the night 10/11 Feb, all repulsed"
  (jacar:C14110616700@0668; jacar:C14110616600@0659). Priority B.
- **Command change:** from ~11:00 [09:30] 11 Feb 114i came under Maj Gen Takumi (23 Bde) as the left front line, with a
  battalion of 55i on its right (114i Ko 58, 0674). S41/S40 `att_units` could add J_23BDE / J_55INF (ids exist). Priority B.
- **Attack and artillery (S41 / S40 boundary):** III Bn attacked from the plateau E of Pt 186 at 11:35 [10:05] toward the S side
  of Pt 145; enemy guns near Bukit Timah put down concentrations and then a withdrawal barrage that stopped the main body;
  10 Coy's Kimura platoon took **Pt 125 NE of Pt 120** at ~12:20 [10:50] (0679-0680). The 2/18 diary in S41 has feature 127
  (756130) attacked "shortly after 08:00 and ~13:00" (Malaya) on 11 Feb: the 114i/56i numbering (Pts 120/125/127) matches
  the Commonwealth feature 127, so Japanese spot heights here are the British 1:25,000 heights (feet). Candidate S41 note.
  Priority B.
- **Bukit Timah village:** III Bn was about to break into the village (with 11 Coy, the engineers and heavy weapons) when "a
  friendly unit that had pushed close to Bukit Timah overnight" broke in first (~13:00-14:30 [11:30-13:00]); 114i Ko 60 at
  15:00 [13:30] states the Bukit Timah enemy "almost entirely surrounded and destroyed" and orders pursuit to Keppel Harbour
  (0681-0682). Useful for S40 (Racecourse/Bukit Timah Rd) timing. Priority C.
- **J force (S41 `att_*` or S40):** III/114i less 12 Coy (regimental reserve) + 1 pl regt-gun coy + 2/12 Engr Coy + 5th
  Independent AT Coy + part regt signals; officers (3)25 (annex 2-3, 0690). Men totals illegible.
- **C (alt_ja):** enemy ~700 British/Australian[?] with field and mountain guns and mortars; 102 bodies; PW 1 offr, 3 NCOs,
  27 men (0687, 0692). Captures small (2 LMG, 16 rifles, 2,400 AA shells).
- **J losses:** killed 1 offr (the adjutant), 3 NCOs, 6 men; wounded 2 offrs, 10 NCOs, 33[?] men (narrative 0687; table 2-3:
  (3)1 / 10 / (3)29) (0687, 0690). Mostly to shellfire, including a direct hit on the battalion command group (0680).
- **Ammunition (11 Feb):** rifle 1,743, LMG 1,970, HMG 1,200, grenades 32, discharger 69, bn gun 17 (0691); rifle rounds were
  fed to the LMGs. For LEDGER_NOTES (chunk 4).

### 12 Feb: Pt 200, 500 m SE of the Reformatory School (S41)

- **Place:** 「二〇〇高地」, 500 m SE of the Reformatory School, near the Reformatory Rd 10-mile post fork; the battalion gun was
  sited "left of the 炎[鐵?] line" (probably 鐵線路, the railway), and the bn HQ was 900 m NW of Pt 200 (0693, 0702, 0706-0707).
  S41's `place` ("Holland Road / railway / Point 200") fits. 56i was to take tri. pt 127 (Ko 62, 0699).
- **Timeline for S41 (Tokyo [Malaya]):** III Bn shelled all night 11/12 in its assembly area 500 m W of Pt 158 (24:00-08:30
  [22:30-07:00], peak 04:00 [02:30]) (0694). Dusk attack ordered 16:50 [15:20] (Ko 62); 10 Coy moved 19:00 [17:30], saddle N
  of Pt 200 19:40 [18:10]; the assault went in 19:50 [18:20]; plateau NW of Pt 200 taken with the bayonet ~20:30 [19:00]; Pt
  200 itself ~21:00[?] [19:30] (0703-0706). Counter-attacks from 21:15 [19:45] (Bn report 0715), the main one ~22:35 [21:05],
  hand-to-hand until about midnight; enemy withdrew after 02:00 [00:30] 13 Feb (0717). S41 has the 22 Aus Bde withdrawal ordered
  ~22:00 and 2/18 moving at 23:00 Malaya: the Japanese counter-attacks at 19:45-~22:30 Malaya are then the Australian rearguard
  fight before the withdrawal, and "after 02:00 Tokyo" = 00:30 Malaya is the last contact. Candidate S41 `notes`; consider
  whether `end` 23:00 should note the J last contact at 00:30 13 Feb (Malaya) in `alt_ja`. Priority A.
- **J force (S41 `att_men`):** III/114i less 11 Coy + regt-gun coy (less 1 pl) + 2/12 Engr Coy (less pls) + 5th Independent
  AT Coy + part regt signals; officers (3)22; III Bn officers (3)14 (annex 2-4, 0722). III Bn had been through three days of
  fighting (killed 3+1+2 officers so far) and both its 10 and 12 Coy commanders fell on Pt 200. Men totals faint; a
  reasonable reading of the cells is a few hundred men. Reinforced in the night by 8 Coy (II Bn) under 114i Ko 63 (0716-0717).
  Priority B, with the figures marked faint.
- **C (alt_ja):** at 19:40 [18:10] only snipers and sentries, main body "in barracks to the rear"; at least 200 on Pt 200 when
  the assault went in; counter-attacks put at 300-400 (10 Coy), ~500 (12 Coy) and 500-600 (Bn report); day total "about 1,000
  British and Australian with strong artillery", "the tenacity of their counter-attacks unlike anything seen before" (0704,
  0710, 0714-0715, 0718). Enemy mines on Pt 200 (0712-0713). 214 bodies; PW 4 NCOs, 12 men (0718, 0724). Priority A for the
  `alt_ja` (J view of the Pt 200 counter-attack), B for the mines (`prep`/`notes`).
- **Captures (S41 notes):** 69 rifles, 1 mortar, 9 automatic rifles/SMGs, 18[?] LMG, 50 telephones, 2 switchboards, 3
  searchlights, a generator, a sound locator, 1,000 [coils] of barbed wire, 500 [cans] of heavy oil (0724): a signals/AA/stores
  area, consistent with the Reformatory/Holland Rd depots.
- **J losses (S41 `j_losses`):** killed 2 offrs, 10 NCOs, 21 men; wounded (3)4 offrs (narrative 5), 12 NCOs, (3)30 men
  (0718, 0722). S41 currently has only "'heavy casualties' admitted (kirby1:6816)". Priority A.
- **Artillery:** III Bn was shelled heavily and accurately on both nights; its own support was the regimental-gun coy (14
  rounds of Type 41 on 12 Feb) and the battalion gun (54 rounds); the "mountain artillery" opened on the enemy guns only after
  midnight (0716-0717, 0723). Consistent with S41 `att_arty_note` (only one mountain artillery bn of 18 Div across). Priority B.
- **Ammunition (12 Feb):** rifle 2,760, LMG 4,430, HMG 3,610, grenades 115, discharger 121, bn gun 54, regt gun 14 (0723).

### Proposed `units/strength_manual.csv` rows (draft; final in chunk 4)

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_114INF | 1942-02-11 | jacar:C14110616700@0690 | Pt 145 SW of Bukit Timah | | engaged | officers (3)25 incl. attachments; men illegible | l | III Bn only; no battalion id | III/114i + attachments |
| J_114INF | 1942-02-12 | jacar:C14110616800@0722 | Pt 200 (Reformatory) | | engaged | officers (3)22 incl. attachments; men faint | l | III Bn only; no battalion id | III/114i + attachments |

(The `men` cells are left blank because the men's columns are not reliably legible; a re-read at 300 dpi of the III Bn cells
of 0690 and 0722 might recover them.)

### Readings settled / still open (chunk 3)

- **荻野竜馬** belongs to the 5th AT Coy (table 1-4, 0721), not the engineers (0689 reading).
- **「炎[鐵?]線路」** (0702-0703): probably 鐵線路 (railway); compare 「兩[?]兵[?]線路」 at 0616/0647 and 0679.
- **Kame 36 time:** the insertion reads 12[?]3[?]0 but the order sets the advance for 11:40 and the attack began 11:35; the
  insertion is probably 一一[?]〇〇 or similar.
- **Pt 200 timings:** 0708 reads the first counter-attack at 2[?]1[?]:25, which conflicts with Pt 200 being taken ~21:00 and
  Kame 40 at 21[?]5[?]0; the Bn report gives 21:15 for the start of the counter-attacks (0715).
- **Unidentified captured item** 「[コンニテ?]彈」 2,000 rounds (0724).
- **Missing ids (add to chunk-1 list):** none new; J_23BDE, J_55INF, J_56INF exist.

### For the user (chunk 3)

- **S41 end time:** the Japanese record contact on Pt 200 until 00:30 13 Feb (Malaya), after S41's 23:00 end. Options: (a) keep
  23:00 and put the J time in `alt_ja`; (b) extend `end`. Recommendation: (a), since the later contact may be with units other
  than 22 Aus Bde (e.g. the Gordons on its left).
- **Japanese spot heights = British 1:25,000 heights:** 127, 200 etc. match the Commonwealth feature numbers. Should a
  gazetteer of 18 Div "Pt nnn" be built from the 1:25,000 sheet (punch-list item 2)? Recommendation: yes, it would locate
  every 114i order.

## Chunk 4 (13-15 Feb, C14110616900): preliminary evidence (to be turned into proposals in chunk 5)

These are notes, not yet checked against the stands.csv rows.
- **13 Feb (S-day of the Pasir Panjang / Buona Vista front):** 114i attacks with II Bn leading, I Bn second, III Bn in reserve
  (Ko 64, 1200 Tokyo / 1030 Malaya). By 2000 (1830) the regiment reports the enemy "firmly holding" Pts 220-100-105 and the
  division "holds and prepares to attack on the 14th" (jacar:C14110616900@0726-0733). III Bn strength in this phase: 2 officers
  (+3), 17 NCOs and 475 men; with 2/12 Engr and 5 AT Coy about 7 officers and 533 men (@0735). `alt_ja` evidence for a
  stand on the Alexandra / Pasir Panjang ridge.
- **14 Feb:** artillery duel in the morning; attack on Pts 225/226 set for 1200 (1030). By 2100 (1930) the first-line battalions
  have "not yet advanced as planned" (@0736-0743). Japanese report at 1600-1700 Tokyo: the enemy escaping by boat through the
  Keppel channel (@0740).
- **15 Feb (Gillman Barracks, Pt 135):** about 200 British and Australian defenders. Commonwealth artillery fired for about
  2.5 h and held the attack from about 15[20?] to 1700 Tokyo (13[50?]-1530 Malaya). The attack went in at 1700 (1530), reached
  the barracks hill at 1900 (1730), and the surrender was reported at 1920 (1750). III Bn losses: 0 killed; 1 officer, 1 NCO
  and 7-8 men wounded. Captures: ~1,500 prisoners (500 fit combatants), 4 HMG, 6 LMG, 1 AT gun, 35 lorries (@0753-0764).
  Candidate `alt_ja` timing for any 15 Feb stand on the Alexandra sector. Check which C units held Gillman Barracks (possibly
  1st Bn Middlesex or 2nd Loyals with the Malay Bde; not checked).
