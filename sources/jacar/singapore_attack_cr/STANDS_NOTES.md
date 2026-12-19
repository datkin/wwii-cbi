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
