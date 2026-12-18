# JM-54 against the Commonwealth gold set: 7–14 January 1942, and campaign totals

Status: **phase 1 pilot, second round.** This note follows `2026-12-18-trial-extraction.md`.
- The JM-54 gold set was extracted by hand. It passes `extract/check.py` with no errors and no warnings.
- Every figure below is either counted from the gold files or cited to a source location.
- Where a statement comes from my own arithmetic or reasoning, it says so.
- Sentence numbers are `s` numbers in the pilot segmentation (`extract/pilot/seg/`).

Files touched in this round:
- `extract/seg.py`: new `jm` kind. JM sentence numbers are pinned in `seg-jm1`.
- `extract/test_seg.py`: new tests.
- `extract/check.py` and `extract/INSTRUCTIONS_v0.md`: schema v0.1.
- `extract/pilot/gold_jm54.jsonl`: the slice, 131 records.
- `extract/pilot/gold_jm54_totals.jsonl`: campaign tables, 26 records.
- `extract/pilot/seg/jm54_{a,b,c}`: JM-54 pp. 064–096, p. 120 and pp. 033–034.
- `extract/pilot/seg/jm107_a`: JM-107 pp. 052–058.

`extract/pilot/seg/` is git-ignored. `extract/test_seg.py` lists the exact commands, and it rebuilds the jm files from `sources/text/` when they are missing.

## 1. Segmenter: `seg.py jm`

The command is `seg.py jm sources/text/JM-54 --src jm54 [--pages A-B] --out PREFIX`. `--pages` takes page-image numbers.

**Pointer.** Each sentence carries:
- `page`: the image number ("075");
- `line`: the line in that page file;
- `page_end`: present when the sentence runs onto a later image;
- `pp`: the typed or handwritten page number from the header (for example, image 084 is p. 68).

The chunk `line` range has no meaning across pages; use `page`.

**Duplicate scans.** These are dropped through the `JM_DUPLICATES` table:

| Dropped | Kept | Note |
|---|---|---|
| 083 | 084 | |
| 097 | 096 | |
| 113 | 114 | |
| 016 | 015 | Also dropped. 016 is a cropped re-photograph of the lower half of 015, so it would duplicate those sentences. |

`--keep-duplicates` turns the table off. Changing the table renumbers every later sentence.

**Line handling.**
- A line made only of editorial brackets is dropped: `[hw: 69]`, `[map: …]`, `[note: …]`, `[hw: scribble at lower right]`.
- Inline markers are kept: `[illeg]`, `[sic?]`, `(TN-?)`, `[hw: SLIM]`, `[struck: …]`.
- On a map or chart sheet, the title lines above `[map: …]` are kept as one caption sentence. It is flagged `cap:1` and marked `(map)` in chunk text, and it sits outside the running text.
- Text that resumes after a map sheet is rejoined to its paragraph. For example, s830 runs across 072 → 073/074 (map sheets) → 075.
- In jm mode only, a run-in list number such as "discipline. 2. No physical …" opens the item. It does not stand alone as a sentence.

**v0 numbering is unchanged.** All six v0 pilot segmentations regenerate byte for byte. This is tested.

Known flaws:
- The sentence after a rejoined continuation can be numbered after it. For example, the 073 map caption is s834, after s830–833. This is the same behaviour as v0 footnotes.
- Lists without punctuation stay as one sentence. Examples are the Kouda composition (s940) and the casualty tables (s1081, s1353).
- "1800 hours of the 21st. Taking" is not split, because `st` is in the abbreviation list (s963).
- An intro ending in a colon is merged with item 1 (for example s192).

JM-54 has 1,403 sentences and 29.4k words. JM-107 has 680 sentences and 17.2k words.

**Tests.** `python3 extract/test_seg.py` checks four things. All pass.
1. All v0 and jm pilot files regenerate identically.
2. Duplicates are dropped, and the casualty table occurs once rather than twice.
3. Pointers, page joins and map captions behave as described.
4. The sentence numbers that the gold set cites are pinned.

## 2. JM-54 gold set

The JM-54 gold set has 131 records, drawn from about 4.2k words. Most cite pp. 071–087; the order-of-battle context cites pp. 064–066, and the Army headquarters move cites p. 095.

By type:

| `mv` | `oob` | `ord` | `x` | `eng` | `dem` | `pos` | `ud` | `loss` | `eq` | `air` |
|---|---|---|---|---|---|---|---|---|---|---|
| 36 | 27 | 16 | 13 | 12 | 8 | 7 | 5 | 5 | 1 | 1 |

Other counts:
- Side: 81 records are `sd:"J"`.
- Basis: 113 stated, 13 claimed, 4 estimated, 1 reported.
- Clock times: 36 of the 63 `eng`/`mv`/`dem`/`pos` records have a clock time. That is 57%, against 25–35% in the Commonwealth sources.
- Dates: 54 records are `dq:"ctx"` and 11 have no date.
- OCR flags: 6 records are flagged.

The density is about 31 records per 1k words, against about 20 in the Commonwealth sources. JM prose is mostly moves with times.

`gold_jm54_totals.jsonl` holds 26 records outside the slice:
- the p. 095–096 mainland statistics;
- the p. 120 surrender table;
- the p. 034 pre-war strength chart.

**What JM-54 supplies that the Commonwealth slice lacked:**
- **Japanese units per action.**
  - The Ando Unit is the 1st echelon (s773). On 26 Dec that echelon was the 42nd Infantry, 1 company/1st Tank Regiment and the 5th Independent Anti-tank Gun Unit (s754–755).
  - Slim was ordered as one infantry battalion plus one tank battalion at 0500 (s823). The breakthrough to the Slim bridge was made by "the tank company" (s831–832). Two engineer platoons worked with the tanks (s825).
  - The 11th Infantry Regiment relieved the Ando Detachment on the evening of 8 Jan (s839).
  - The Ichikawa Detachment is III/11th (s845).
  - The Kokushi Detachment is the 4th Guards (s863). Its seaborne element was "The22nd Battalion (lacking 2 companies)", later called "The 2nd Battalion" (s867, s872).
  - The Kouda/Koura Detachment, which is Kirby's and Wigmore's Mukaide, had eight listed components headed by the 1st Tank Regiment (s940).
  - The Kokushi and Iwase Pursuit Units are built on the 4th and 5th Guards (s968).
- **Routes and timings.**
  - The 11th Regiment reached Tanjong Malim at 1600 on 8 Jan (s841).
  - A list of fights follows: Kuala Kubu 9th 11:15, Rasa 9th 1400, Batang Kali 9th 1500, "WILLIAM" 9th 1500, Serendah night 9th to evening 10th, and Rawang 11th 0600 (s843–845).
  - Division HQ moved day by day: Trolak on the 7th, then Slim, Tanjong Malim, Rasa, Rawang, and KL on the morning of the 12th (s852).
  - The Kouda Detachment passed Seremban at 1200 on the 13th and Tungpin at 1300 on the 14th, and was 15 km west of Gemas at 1530 on the 14th (s947).
- **Seaborne moves.**
  - The heavy weapons went by boat from Menintam to Selangor on 9 Jan (s865).
  - II/4th Guards left Selangor at 1530 on the 9th, landed at 1730 on the 10th past Port Swettenham, and took Kajang at 2100 on the 11th (s867, s872–873).
  - I/4th Guards went by motor boat from Port Swettenham to Port Dickson on 12–13 Jan (s969–970).
- **Engineers and repair.**
  - The 15th Independent Engineer Regiment repaired "all bridges up to SUNGKEI" between the evening of 4 Jan and 1230 on 6 Jan (s815).
  - In Kuala Lumpur, a bridge was repaired and the pursuit resumed at once (s850).
  - The Kouda Detachment "repaired destroyed bridges" on its way to Gemas (s947).
  - Campaign figure: 250 bridges repaired in 55 days (s1077).
- **Japanese losses.** None are numeric in the slice. At Gemas, "our forces suffered many losses", in part from "the air attacks by the enemy" (s950). The 5th Division "suffered few losses in the landing operation" (s924).
- **Supply and condition.**
  - The 5th Division was "completely exhausted" after 35 days, and the Kouda Detachment was formed to replace it (s924, s928–929). The 5th Division then rested several days (s945).
  - The rear railway passed to the South Area Army railway unit on 10 Jan (s890), and the Kuala Lumpur railway works were taken over (s892).
  - There are no ammunition, fuel or "Churchill supplies" figures for this phase. JM-54 is thin here, and JM-55 remains the logistics source.
- **Air.** The slice has only:
  - Commonwealth air attacks at Gemas (s950);
  - the order for the 5th Division to help the 3rd Air Group repair the Kuala Lumpur airfield (s933);
  - an unattributed destruction of the Kuala Lumpur airfield and station on 10 Jan (s905).

  There are no sortie counts. JM-55 is needed for these.
- **Doctrine.** "Since its arrival on the battle field the Tank Unit had fought with nothing but units smaller than a Company" (s926). This is a direct statement on the grain of tank employment.

## 3. Reconciliation of the slice

Abbreviations: K = Kirby (`kirby1`), P = Prasad, Pc = Percival (`perc`), W = Wigmore (`wig11`), J = JM-54.

**The clock comes first.** Kirby p. 96 (s1799) tabulates the plan in "Local Time" and "Japanese Time": Malayan landing at 12.45 a.m. local = 2.15 a.m. Japanese, a difference of 1h30. Prasad p. 355 (s6730) gives the surrender ceasefire as "2030 hours local time or 2200 hours Japanese time". JM-54 p. 120 has Percival signing "at 1950" (s1346). Kirby p. 414 (s7089) has the signing at 6.10 p.m. local. That is a 1h40 difference. JM-54 Chapter VI therefore uses Japanese (Tokyo) time.

Two times in the slice fit Tokyo time exactly, by my arithmetic:
- J's 0500 Slim start would be 0330 local, which is K's "about 3.30 a.m.";
- J's "By 0800 they advanced to TROLAK" would be 0630 local, which is K's and P's 0630 at Trolak.

Against this, J's own "(Sunrise is at 0730)" (s819) fits neither clock. My calculation of sunrise at Slim on 7 Jan gives about 0652 at GMT+7½ and about 0822 at GMT+9. This is unresolved. **Working assumption: JM-54 times are Tokyo time (local + 1h30), with confidence `m`.**

| Event | JM-54 | Commonwealth gold | Agreement / disagreement |
|---|---|---|---|
| Slim River attack start, 7 Jan | ordered for 0500 (s819, s823); penetration 0500–0800, 7 lines, ~6 km (s828–829) | P 0300 (s4259, war diary); K "about 3.30 a.m." (s4792); Pc 0345 (s2110) | **Time agrees** if J is Tokyo time (0330 local). Depth: J ~6 km by 0800 vs Pc "15 miles from their starting point" by the 155 Fd Regt stop (s2118). These measure different points. |
| Japanese force at Slim | 1 inf bn + 1 tank bn ordered (s823); "the tank company" made the breakthrough (s831); 2 engineer platoons (s825); attackers were the Ando Unit = 1st echelon, 42nd Inf + 1 coy/1st Tank Regt on 26 Dec (s754–755, s773) | K: 42nd Inf ("gend", OCR) with "the tank battalion" (s4728); spearhead "one tank company, one infantry battalion … in motor transport, and some engineers" (s4882); rest of tank bn and two inf bns in reserve (s4883). Tank counts: Pc 15, then "some 30" (s2111–2112); K ≥30 counted (s4813); P 30 (s4259) | **Units agree** with K. K's spearhead sentence matches J almost word for word, so K probably drew on Japanese records. Treat them as **one** source on Japanese composition, not two. The tank regiment at Slim is not named in the J slice (an inference from 26 Dec only). J gives no tank count and no tank losses. |
| Trolak bridge | J does not mention it. Reached "TROLAK" by 0800 (s829); flank battalions there "almost simultaneously" (s830) | K: demolition failed (s4822); tanks at Trolak about 6.30–7 a.m. (`k4`) | Time agrees (Tokyo). J has nothing on the bridge, which is a Commonwealth-only fact. |
| Slim River road bridge | tank company "secured the bridge at the SLIM RIVER" at **1330** (s832) | K: tanks reached it at "about 8.40 a.m.", bridge intact, one tank left on it (s4852, s4857); P: intact (s4318) | **Time disagrees.** 1330 Tokyo is 1200 local, more than 3 h after K's 0840. Possible readings: J times the securing of the bridge after mopping up, not the first crossing; or J's time is wrong. Keep both values. Place and outcome agree (intact). |
| Losses at Slim | none for J; claims 12th Bde "completely annihilated"; 28th Bde, "6/15 Brigade" and 11th Div "great loss" (s908); "many war prizes" (s835) | K strengths 8 Jan footnote; P 12 Bde 425 men (s4640), 28 Bde "one battalion" (s4639); tank losses 4–7 (previous note §4.2) | J's identification of 6/15 Bde at Slim is **wrong**: no Commonwealth source puts 15th Bde in the Slim battle. J's enemy identifications should never override Commonwealth OOB. Japanese losses at Slim remain unknown. |
| 11th Regt pursuit, 8–9 Jan | relieved Ando evening 8th (s839); Tanjong Malim 1600 8th (s841); southern Tanjong Malim bridge destroyed (s840) | P: all bridges up to Tanjong Malim blown (s4330–4331); 28 Bde at Rasa 8th (s4639); K: 11th Regt to follow, "less [I [11th Battalion" (s4728) | Agree. K's "less III/11th" is explained by J: III/11th was the detached Ichikawa Detachment (s845). |
| Kuala Kubu, Rasa, Batang Kali, 9 Jan | fights at 11:15, 1400, 1500, 1500 on the 9th (s843) | P: 28 Bde at Rasa on the 8th; withdrawal night 9/10 (s4705); no fights recorded at these places | **J-only.** Read them as contacts with rearguards. They give rates: Tanjong Malim to Batang Kali, about 20 km in under a day (my estimate, gazetteer needed). |
| Serendah, 9–10 Jan | "SEREMDAN [sic?] Vicinity: From the night of the 9th until the evening of 10th" (s843–844) | P: patrol skirmish afternoon 9th (s4692); main fight 0800–1300 10th (`e13`, `e14`); Pc: soon after dawn 10th, both flanks enveloped; Sungei Choh "already in possession of an enemy force which had come from the West" (s2202–2203); K: losses of 3/17 Dogra HQ + 2 coys and all 1/14 Punjab (s5005) | **Dates agree.** The "force from the West" matches J's Ichikawa Detachment (III/11th), which was "7km. south of RAWANG" on the 10th and crossed the Rawang River that evening (s847). This is a **candidate match** on time and place only. J's "south" needs checking against the gazetteer, because Sungei Choh lies between Serendah and Rawang. |
| Batang Berjuntai / Selangor River | Ichikawa spearhead at "BANTANG BERJUNTAI" 5 Jan; crossed Selangor River evening 7 Jan (s846) | Pc: 1/14 Punjab "suddenly attacked" 0600 9 Jan at Batang Berjuntai (s2191); P: overrun "very early in the morning" 9th (`e12`); P: British Bn at Batang Berjuntai 8th (s4643) | **Same attacker, dates disagree** by about 1½ days. J has the river crossed on the evening of the 7th; the Commonwealth sources hold the south bank until the 9th. Keep both. A possibility is that J's crossing was a partial or advance-guard crossing. |
| Klang, 9–11 Jan | Kokushi (4th Guards) main force by coast road; "crushed the enemy which was equipped with guns and tanks and occupied KLANG on the 11th at 1200" (s868–869) | P: 2/9 Jat at Klang attacked from 1000, 10th (`e15`); 120 cyclists (s4765); Klang bridge blown 1930 (P) / 2030 (Pc); K: advanced guard engaged noon–4.30 p.m. (`k10`) | **Agree** on unit (K s4995: "gth Guards Regiment", OCR for 4th). **Date**: fight 10th (C) vs occupation 11th 1200 (J). These are consistent as fight then occupation. **Equipment**: J's "tanks" — Commonwealth had no tanks there, only 3rd Cavalry armoured cars (P s4698). Code as `armoured_car` in resolution. |
| Seaborne hook to Port Swettenham / Kajang | "22nd" (= 2nd) Bn, 4th Guards, less 2 coys, sailed 1530 9th; landed 1730 10th "by passing the front of PORT SWETTENHAM", "earlier than scheduled"; Kajang 2100 11th (s867, s872–873) | K: battalion arrived off the river "considerably in advance"; ordered to land near Port Swettenham afternoon of 10th, inland to Kajang (s5003–5004); reached Kajang the following evening, a few hours after the last of 11th Div (s5008); K's unit "///4th Guards Battalion" (s4995, OCR); P: Japanese at Morib 11th (s4789); ambush at Milestone 20 at 2000 10th (`e17`) | **Strong agreement** on unit, date, landing and Kajang. J's 1730 Tokyo (1600 local) fits K's "afternoon". J resolves K's OCR'd battalion number as **II/4th Guards**. The Milestone 20 ambush (P) is a **candidate** action of this battalion; it is not stated by either source. |
| Kuala Lumpur occupied, 11 Jan | "invaded by our army on the 11th at 2000 without encountering any enemy resistance" (s848); div HQ entered morning 12th (s852); Army HQ arrived afternoon 12th (s1068) | K: Japanese entered at 8 p.m. on the 11th (s5009); HQ 5th Div established the following day (s5010); JM-107: main body "reached Kuala Lumpur on 12 January" (jm107 s511) | **Agree to the hour**, but K is probably not independent here. Its 8 p.m. equals J's 2000, which on the Tokyo hypothesis would be 1830 local. Keep the raw time with its clock tag. JM-107's 12 Jan dates the arrival of the main body or HQ, not the entry. |
| Kuala Lumpur demolitions | Klang River bridges in the city "totally destroyed by bombs" (s849); bridges on "the other river" undamaged, one repaired, pursuit at once (s850); "our forces destroyed the airfield and railway station" 10 Jan (s905) | P: aerodrome demolished 1745 9th (s4670–4672); main road bridge in the town blown after 0430 11th (s4749–4750, Pc s2206); K: stores partly destroyed, runways cratered (s5013–5016) | **Disagree on agent** for the airfield: C demolition vs J "our forces destroyed". Prefer C for own demolitions. The KL bridge repair is J-only and gives a repair-delay datum of under one night. |
| Army orders 10 Jan, Kouda Detachment | orders at Ipoh 10 Jan; Kouda to pursue via Kajang–Seremban–"FUNGPIN" (Tampin) to Gemas under Army command (s930, s937–938); composition 1st Tank Regt, 3rd Tank Group engineers, 1 inf bn, 1 FA coy, 1 rapid-fire gun coy, 1 coy 15th Indep Eng Regt, medical (s940) | K: "Mukaide Detachment … a battalion of infantry mounted on bicycles, supported by a tank regiment and some artillery and engineer units" (s5174); W: 1st Tank Regt + an infantry battalion + MG and artillery support (s649–650) | **Agree**: 1st Tank Regt + one battalion + artillery + engineers. J adds a rapid-fire (anti-tank) gun company and medical units, and gives no MG unit. **Name**: J "KOUDA"/"KOURA [sic]"; TOC "MUKAIDA [hw: KOUDO?]" (p. 007). This is an alias-table entry. J says "mechanized power"; K and W say bicycles. These are compatible, because the infantry are on bicycles. |
| 12 Jan south of KL | part of 5th Div at "KUALAPAR and CHERAS" noon 12th; Kouda overtook at Cheras 1300 (s942–943); 5th Div main body rests near KL (s944–945) | P: Japanese at Kajang with three tanks and twelve lorries, 12th (s4812); K: 5th Div main body rested (s5174) | Agree. P's three tanks are probably Kouda's leading element. This is an inference. |
| Guards along the coast, 12–14 Jan | Kokushi Pursuit Unit: I Bn by motor boat Port Swettenham → Port Dickson, main body on foot, both there 13th; Malacca night 14th (s969–970); Iwase Pursuit Unit passed "RANSU" 0800 14th (s973) | K: Imperial Guards occupied Malacca 14th; 4th Guards right, 5th Guards left (s5200) | **Agree** on the date and the two-column structure. The motor-boat leg is J-only. |
| Gemas ambush, 14 Jan | Kouda arrived 15 km west of Gemas 1530 (s947); "2 Infantry Companies" crossed the bridge over the "THEKA BESAR River at a point 10 kilo west of GEMAS", then it was destroyed; fire from the jungle; they and the Tank Unit attacked; enemy = 8th Australian Div, "skilled fighters"; enemy air attacks; "many losses" (s948–950) | K: bridge 3 miles west of the 2/30th, forward troops 7 miles west of Gemas; ambush about 4 p.m., blown about 4.20 p.m. (`k12`); W: Gemencheh bridge about 7 miles west; 200–300 cyclists passed, then several hundred more; 20 minutes (s434–435, `w1`); P: "some four miles ahead"; Japanese losses "large numbers" (K, estimated), "300 yards of road covered with dead and dying" (W, quoted) | **Agree** on geometry (10 km vs 7 miles = 11.3 km; P's 4 miles is the outlier) and on the size of the party cut off (2 companies vs 200–300 men). Time is consistent under either clock. **River name**: "THEKA BESAR" vs Gemencheh, a gazetteer alias (unresolved). **J-only**: the Commonwealth air attacks. **Losses**: no numbers on either side. |
| Gemas, 15 Jan | Kouda attacked "into the following day without making any progress"; Army ordered 5th Div to aid; Kouda and Kawamura Unit put under 5th Div (s951–954) | K: Australians about 80 casualties 14–15 (s5193); W: 81 (s643); W: Mukaide brought "under command of the 9th Brigade" which threw in "evidently the 11th Infantry Regiment" (s651) | **Units agree**: J's Kawamura Unit is the 9th Infantry Brigade with the 41st and 11th Regiments (s753–754). **Command relation disagrees**: W has Mukaide under the 9th Brigade; J has both under the 5th Division. |
| Reinforcements by sea | (JM-107) 43 transports with 25th Army troops arrived Singora 2100 8 Jan (jm107 s493); Meiko Maru fire 3 Jan, carrying 15th Army paratroops (s489) | K: 21st Inf Regt and admin units reached Singora on the 8th "with the loss of only one transport, which caught fire" (s4949) | Date agrees. K's burnt transport may be the Meiko Maru, which JM-107 places with **15th** Army troops. Unresolved. |
| Army HQ to KL | **J conflicts with itself**: 12 Jan (p. 095, s1068) vs "on the 22nd" (p. 081, s902) | — | Keep both values. 12 Jan is corroborated by K's 5th Div HQ on the 12th and by JM-107's 12 Jan. |

**Facts on one side only.**
- *JM only:*
  - all the Japanese unit names below division in the slice;
  - the 9 Jan fight list;
  - the timings of the Ichikawa Detachment, the Kokushi Detachment and the seaborne battalions;
  - the engineer repair rates;
  - 5th Division exhaustion and rest;
  - "fought with nothing but units smaller than a Company";
  - roads south of KL "wide enough for 2 Divisions";
  - Commonwealth air at Gemas.
- *Commonwealth only:*
  - every Commonwealth battalion identity, position and strength;
  - all demolition outcomes (Trolak failed; Slim intact; Klang partial; KL);
  - tank counts and tank losses;
  - Commonwealth losses;
  - Japanese losses (estimates);
  - the Klang–Batu Tiga withdrawal detail.

### Proposed rules for combining sources

1. **Keep every value.** Cluster records into events by side, day ±1, gazetteer distance and compatible units. Each fused field holds `{src: value}` for every source plus a `chosen` value and the `rule` that chose it. Nothing is overwritten. A disagreement becomes an interval or a set, not a vote.
2. **A side is authoritative on itself.**
   - J wins for Japanese unit identity, composition, command relation, route and own timing.
   - The Commonwealth sources win for Commonwealth identity, positions, strengths and their own demolitions.
   - Neither side's identification of the *other* side overrides that side's record. Examples: J's "6/15 Brigade" at Slim and J's "tanks" at Klang lose; K's anonymous "the enemy" is filled from J by cluster match.
3. **Losses.**
   - Own-side figures win: Commonwealth for Commonwealth losses, J for Japanese losses.
   - The other side's figures stay as `claimed`. They are used only as bounds, never as calibration targets.
   - Where J gives only "many losses" (Gemas), the Commonwealth estimate is kept as `estimated` with low weight.
4. **Times.**
   - Store `t` raw and add a per-source clock tag: J = Tokyo (UTC+9, confidence m); Commonwealth = Malayan local (UTC+7½).
   - Derive a UTC field with a ±30 min tolerance. Never rewrite `t`.
   - If two sources give the same clock figure, as K's "8 p.m." and J's "2000" do for KL, flag possible dependence before treating the agreement as corroboration.
5. **Dependence.** Kirby's Japanese-side detail (s4728, s4882–4883, s4995, s5003–5004, s5009) matches JM-54 closely. My inference, not checked against Kirby's source notes, is that Kirby drew on Japanese records. Mark such Kirby records `derived_from: jm` (proposed, not yet in the schema). They count as one vote with J, not two.
6. **Places.** Commonwealth milestones and names win for geometry. J romanisations go to the alias table: SEREMDAN, KAJIAN, TUNGPIN, FUNGPIN, KLUNG, KUALAPAR, BATANIKARI, "WILLIAM", THEKA BESAR, SURIMU/LURIMU, GUBUROPE, RANSU, SEPAN.
7. **Unit names.** These also go to the alias table:
   - Ando Unit = 1st echelon (= 42nd Infantry and attachments);
   - Ichikawa = III/11th;
   - Kokushi = 4th Guards;
   - Iwase = 5th Guards;
   - Kouda = Koura = Mukaida = Mukaide;
   - Kawamura Unit = 9th Infantry Brigade.
8. **Dates.** When sources differ by one day and one of them is the acting side, prefer the acting side but keep the other value. An example is Batang Berjuntai: J's crossing on the 7th vs the Commonwealth attack on the 9th.

## 4. Campaign casualties and strength

### 4.1 Japanese losses

| Figure | Where (read this session) | What it counts | Period / area |
|---|---|---|---|
| **1,793 killed, 2,772 wounded** | JM-54 image 096 (typed p. 80), s1083, in "(Appendix) Review of the MALAY Peninsula operation" (s1072–1083) | "Our Casualities death … wounded". No sick figure; "very few cases of sickness caused by Malaria and heat" (s1084) | The appendix covers Chapters I–V: "55 days … to advance to the strait of JOHORE after landing … at dawn of 8 December" (s1074). So 8 Dec – about 31 Jan, **mainland only**. |
| **1,714 killed, 3,378 wounded** | JM-54 image 120 (typed p. 101), s1352–1353, Ch. VI §D "Surrender of the enemy forces", "d. The successes and casualties of the battle" | "Killed in action", "Wounded in action" | Ch. VI is "The occupation of SINGAPORE" (TOC p. 008). "The battle" most plausibly means the **Singapore phase only** (about 1–15 Feb). The text does not say so explicitly. |
| **9,824** | Kirby p. 473 (s8154; file line 28928) | "the final figure of Japanese battle casualties as given in their official records". This is battle casualties only, with no split between killed and wounded. | "the Malayan Campaign", set against 138,708 British Commonwealth casualties for the same campaign, so it **includes Singapore**. |
| about 15,000 | Kirby p. 473, same paragraph | "comparable Japanese casualties during the period, killed and wounded" | All Japanese forces against all British Commonwealth losses (Malaya, Hong Kong, naval, air, NEI), 8 Dec 1941 – 8 Mar 1942. **Not Malaya.** |
| "more than 3,500 … fell" | Tsuji preface (survey-japanese.md, from the survey; **I did not read Tsuji**) | dead | the Malayan campaign |

My arithmetic:
- Killed: 1,793 + 1,714 = 3,507.
- Wounded: 2,772 + 3,378 = 6,150.
- Total: **9,657**.

This is 167 (1.7 %) below Kirby's 9,824. The 3,507 killed fits Tsuji's "more than 3,500", which supports reading p. 120 as Singapore only and the two JM tables as additive. The survey's "3,507 killed and 6,150 wounded (total 9,657)" (survey-japanese.md, Known numbers) is this same sum. It is not a separate source.

The 167 difference is unexplained. Possible causes, none of them evidenced:
- later corrections in the "final" official figure;
- missing men;
- units outside the two tables, such as the Kawaguchi or Andaman operations.

### 4.2 Japanese strength

| Figure | Where | What it plausibly measures |
|---|---|---|
| **about 35,000** "No. of men that participated in the operation. Our forces" | JM-54 image 096, s1080–1081 | Mainland phase, 8 Dec – 31 Jan. Given its size, most likely the combat formations actually engaged in the advance. By my arithmetic, 5th Div 15,342 + Guards 12,649 establishment = 27,991, plus Takumi/18th Div elements, tanks and army artillery ≈ 35k. That excludes the 18th Division main body, which landed only at the end of January (JM-54 s1058–1063), plus the L of C and air units. This is an interpretation. |
| 125,408 men (88,689 combat and army troops + 36,719 L of C) | Kirby App. 15, p. 522 (file lines 32103–32105); repeated by Prasad p. 405~ (s7472) | **Establishment** of everything allotted to the 25th Army. Kirby: "The numbers landed in Malaya however fell far short of these figures." |
| 5th Div 15,342; Guards 12,649; 18th Div 22,206; inf regt 2,600 / 2,600 / 3,525 | Kirby App. 15, p. 523 (lines 32184–32236) | Divisional establishments. The 18th Division figure includes the absent 124th Regiment, per the survey. |
| 26,640 (17,230 combat) | Kirby App. 18 note 2, p. 527 | Landed in the first flights on 8 Dec |
| 110,660 = combat 67,660 + service 33,000 + air 10,000; 168 guns; 150 tanks | Kirby App. 18 note 3, p. 527 (s8979) | Approximate Japanese strength **in Malaya on 8 Feb 1942**, all arms and services |
| about 60,000 | Tsuji p. 37 (via survey; not read by me) | "officers and men" committed. The survey reads this as combat troops of the three divisions plus army troops. |
| minimum 150,000; minimum 100,000 on Singapore Island or in South Malaya at the end | Percival paras 601, 603 (s3789, s3798; LG 38215 p. 1328) | Percival's **estimates**, built on 20,000 per division. Too high, judged against Kirby App. 15/18. |

These figures are compatible if read as different measures. In rising order:
1. engaged combat troops on the mainland: about 35k (JM);
2. combat troops committed across the campaign: about 60k (Tsuji), or 67.7k combat in Malaya on 8 Feb (Kirby);
3. everything in Malaya: 110.7k (Kirby);
4. full establishment: 125.4k (Kirby).

### 4.3 Commonwealth strength and losses

| Figure | Where | What it plausibly measures |
|---|---|---|
| about 88,600 (19,600 British, 15,200 Australian, 37,000 Indian, about 16,800 local Asians) | Kirby p. 163, s2953–2954 | Regular and volunteer forces **in Malaya at the outbreak**, including base and L of C administrative units |
| "a little over 125,000" | Percival para 602, s3792 (p. 1328) | All officers and men **who took part** in the campaign, including reinforcements. "the strength in Malaya at any one time was considerably less". Includes many non-combatant base and L of C troops. |
| about 85,000, of whom some 15,000 base, administrative and non-combatant | Kirby p. 362, s6177 | Garrison of **Singapore Island** after the withdrawal (31 Jan) |
| "in the neighbourhood of 85,000"; "Probably about 70,000 … armed and equipped" | Percival para 603, s3801–3803 | British forces in the Singapore Fortress area at the cessation of hostilities, including sick and wounded |
| "only 70,000 men on hand" | Prasad p. 307, s5841 | Men available to man the Singapore Island perimeter |
| **138,708** battle casualties (British 38,496, Australian 18,490, Indian 67,340, Volunteers 14,382), "of which more than 130,000 were prisoners of war" | Kirby p. 473, s8153 (line 28923); Prasad p. 357, s6745, quoting Kirby | Total battle casualties, all ranks, **Malayan Campaign including Singapore**. Killed + wounded + missing + PoW. Per Kirby, at most 8,708 are non-PoW (my arithmetic). |
| "approximately 80,000" enemy forces | JM-54 image 096, s1081 | Japanese estimate of the Commonwealth forces engaged on the **mainland**, 8 Dec – 31 Jan. Close to Kirby's 88,600 at outbreak. |
| "approximately 25,000 or 5 Brigades" enemy casualties | JM-54 image 096, s1081 | Japanese **claim**, mainland. Probably includes prisoners. No split. |
| "About 100,000 men (including about 50,000 white soldiers)" captured | JM-54 image 120, s1353 | Japanese count of prisoners at the Singapore surrender. This is above Kirby's and Percival's 85,000 on the island. It may include volunteers, labour, non-combatants and later round-ups. The difference is unexplained. |
| regular army "80,000 TO 70,000 [?]" + volunteers about 20,000 | JM-54 image 034 chart, s401–402 | Japanese **pre-war** intelligence estimate (chart dated "AUTUMN 1946 [sic]", i.e. 1941) |

Kirby's 138,708 (casualties plus PoW, whole campaign) sits close to Percival's "a little over 125,000" (all who took part). The comparison is meaningful only if Kirby's total counts some men twice, or counts men whom Percival excluded. That is not established.

### 4.4 Recommendation for calibration

1. **Japanese battle casualties: calibrate by phase to JM-54's own tables.**
   - Mainland, 8 Dec – 31 Jan: **1,793 killed and 2,772 wounded** (p. 096).
   - Singapore: **1,714 killed and 3,378 wounded** (p. 120).

   Reasons: these are the Japanese side's own figures, consistent with the rule that a side is authoritative on its own losses. They are split by phase, and the game's mainland and Singapore phases differ in kind. They sum to within 1.7 % of Kirby's official 9,824. Use Kirby's 9,824 as the campaign check, and do not use the 15,000 figure at all. The tables do not include sickness, and JM says it was negligible, so model no separate Japanese sick attrition beyond a small allowance. Note the low wounded:killed ratios (1.55 on the mainland, 1.97 at Singapore). They suggest that "wounded" means evacuated wounded, so lightly wounded men who stayed in the line are probably not counted.
2. **Japanese strength.** Build the order of battle from units: the JM-54 unit lists plus Kirby App. 15 establishments, scaled to what landed (App. 18). Calibrate three things:
   - the mainland front-line pool to about **35,000** engaged (JM);
   - total Japanese in Malaya on 8 Feb to about **110,700**, of which 67,700 combat (Kirby App. 18);
   - tanks on 8 Feb to about 150 (Kirby App. 18).

   Keep Tsuji's 60,000 as a cross-check on committed combat troops. Do not use Percival's 150,000: it is an estimate built on wrong divisional sizes.
3. **Commonwealth strength.** Use Kirby p. 163 (**88,600** at outbreak, all units) as the initial state, and add reinforcements as dated arrivals. The end state is Kirby p. 362 / Percival para 603: **about 85,000 on the island, about 70,000 armed**. Percival's 125,000 is the total throughput, not a strength at any one time.
4. **Commonwealth losses.** The campaign end-state target is **138,708, of which more than 130,000 PoW** (Kirby p. 473). For the mainland phase, do not calibrate to JM's 25,000 claim. Use observed unit strengths before and after battles (previous note §3–4). If a mainland total is needed, JM's 25,000 is an upper-side bound and should be tested against the battalion remnant series.
5. **Per-engagement rates.** Japanese per-engagement losses in this slice are unavailable in any source read. If a prior is needed, JM's campaign table gives 95 engagements and 4,565 battle casualties in 55 days, about 48 per engagement on average (my arithmetic). That average hides Kampar, Slim and Gemas, so use it only as a weak prior.

## 5. Schema and instruction changes (v0.1)

Recorded in `extract/INSTRUCTIONS_v0.md` (header now v0.1) and `extract/check.py`:
- `oob.rel` gains `same_as`, needed for "the Ichikawa Detachment, the 3rd Battalion of the 11th Infantry Regiment" and "ANDO Unit (1st echelon)".
- `ord.act` gains:
  - `occupy` (Army orders to "occupy KUALA LUMPUR");
  - `relieve` ("overtake and replace");
  - `repair` (airfield repair order);
  - `support` (artillery and engineers "will cooperate", "aid the Detachment").
- New JM rules:
  - copy names without the transcriber markers;
  - set `ocr:1` for `[sic?]`, `[?]`, `(TN-?)` and `[illeg]`;
  - JM claims against the enemy are `claimed`;
  - keep clock times raw;
  - write one record per item in tabulated lists and per numbered order;
  - repairs are `dem` with `eff:"repaired"`;
  - do not extract from map captions.

**Proposed for v1, not implemented:**
- a per-source `clock` attribute (a source table, not a per-record key);
- `derived_from` for Kirby records that relay Japanese records;
- `eng.dist` (J's "a point 10 kilo west of GEMAS" currently sits in `note`);
- an `item` for locomotives and rolling stock.

## 6. Next steps

1. Gazetteer check of J's "7km. south of RAWANG" against Sungei Choh, and of THEKA BESAR against the Gemencheh.
2. Find a third source for the Slim bridge time and the Army command post date. The scans confirm that the typescript really reads "At 1330" (image 075) and "on the 22nd" (image 081), so the conflicts are in the original, not in the transcription. Image 077 types "The22nd Battalion", and the text later says "The 2nd Battalion".
3. Test the Tokyo-clock hypothesis on the Kampar and Jitra chapters, where Commonwealth war diaries give times.
4. Extract JM-55 for 3rd Air Group sorties in 7–15 Jan, and for supply.
5. Add `resolve.py` alias entries from §3, rules 6–7.
