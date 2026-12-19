# JACAR C14110755700 to C14110756600: 25th Army, *Summary of the landing and fighting near Kota Bharu* (8-11 Dec 1941)

## What it is

- **Title:** 『馬來作戰「コタバル」附近上陸戰鬪經過概要（自昭和十六年十二月八日 至同十一日）』, 25th Army HQ (第二十五軍司令部), dated **28 June 1942**. The sketch maps are marked printed October 1942.
- **Archive:** 防衛研究所, 南西 マレー・ジャワ 24. JACAR items C14110755700 to 756600, frames 0737 to 0779. Local PDFs are in `cache/uploads/jacar/kotabharu/` (52 PDF pages).
- **Scope:** the **Takumi Detachment** (佗美支隊: 23rd Inf Bde HQ, 56th Inf Regt and attachments) from formation in November 1941, through the passage from Samah (Hainan), the night landing at Sabak on 8 Dec, the night attack on Kota Bharu airfield, and the capture of Kota Bharu town on 9 Dec. It summarises the advance to Tanah Merah, Machang and Kuala Krai (taken 19 Dec). It was written as a staff study with a lessons section. The main text is typeset vertical katakana-kanji.
- **Contents:**
  - Part 1, the situation on both sides (0743-0745).
  - Part 2, weather and terrain (0746-0747).
  - Part 3, strengths, and the enemy's equipment, quality and tactics (0748-0749).
  - Part 4, the course of the battle (0750-0756).
  - Part 5, results (0756-0758).
  - Part 6, observations and lessons (0758-0760).
  - Appendices: **Table 1**, the tide table and the sun and moon table (0761-0762); **Table 2**, killed and wounded (0763); **Fig. 1**, enemy dispositions known before the war (0764-0765); **Fig. 2**, the fight near Kota Bharu and the airfield (0766-0769); **Fig. 3**, the enemy defences at Sabak, 1:12,500 (0770-0773); **Fig. 4**, how units became intermixed on landing (0774[?]); **Fig. 5**, *Awajisan Maru* against enemy aircraft (0775); **Fig. 6**, the pursuit to Kota Bharu town (0776-0779).
- **Item overlaps:** five frames appear twice (0747, 0748, 0750, 0756 and 0758, at the joins between JACAR items). C14110755800 (0738) is an archive provenance sheet and is entirely redacted. Four pages of C14110756600 are archive split-photography slips for the fold-out maps. So the 52 PDF pages hold 43 distinct frames.

## Files

- `transcript.md`: the document page by page, Japanese and then English. Both tables and all six figures are described in full in words.
- `events.csv`: 37 rows, same header as `jitra/events.csv`. Times are **as written (Tokyo time)**. The type `type` is used for decisions, orders, intelligence and weather.
- `forces.csv`: 29 rows.
  - The Japanese rows give the detachment with each unit's strength from Table 2, the Fig. 2 landing groups and their commanders, the transports, the escort and the boats.
  - The British rows give the Japanese pre-war estimate, the force actually met (units, weapons, aircraft and armoured cars), the dispositions, the Sabak beach defences, the airfield garrison, the 9 Dec rearguard and Kuala Krai.
- `results.csv`: 70 rows. It covers:
  - the Part 5 captures in full, plus prisoners;
  - the airfield results box on Fig. 2;
  - enemy aircraft shot down;
  - damage to the three transports, and boat losses;
  - Table 2 in full: totals, and killed and wounded by unit.
- Page references in all files are archive **frame numbers** (0737-0779). The printed page "(n)" equals frame − 742 for 0743-0760.

## Legibility and conventions

- The typeset text is clean, and about 99% reads with confidence. The uncertain points are:
  - The *Ayatosan Maru*'s ready signal, read as 01:10 or 01:20 (0752).
  - The current on Fig. 2, 「約五米」 ("about 5 m"); the unit is not given.
  - The last time in the Fig. 2 title (二四〇〇[?]).
  - 「ムロン」, read as Melor.
  - 「大部分降ス」 on Fig. 6.
  - The scale on Fig. 6, printed 1/5000 but probably 1:50,000.
  - The aircraft type names as printed ("Fokker").
  - The field hospital: 第二 on 0746, 第三 in Table 2.
- **Table 2 arithmetic.** The wounded column sums exactly to 538. The units' "took part" figures sum to 5,297 against the printed 5,318, and the units' killed figures sum to 316 against 320 (the 2 civilian dead are not placed in any unit). The printed totals are used throughout.
- **Field names.** 「那須川」 "Nasu River" and 「松岡川」 "Matsuoka River" are Japanese names for the creeks behind the beach spit, taken from the regiment and battalion commanders. So are 「櫻村」, 「福田道」 and 「佐賀道」 on Fig. 6.
- **All times are Tokyo time (UTC+9). Malayan civil time = Tokyo − 1:30.** This is not inferred. The remark on Table 1 says 「時刻ハ日本標準時刻トス」 ("times are Japan Standard Time"). The checks against British sources agree:
  1. **Sunrise on 8 Dec is given as 08:19 and sunset as 20:04** (Table 1, 0762). In Malayan time that is 06:49 and 18:34, which is correct for 6° N.
  2. **Landing signal 01:30; first trip beached about 02:00** (map: 02:10 / 02:20) = **00:30-00:50 Malaya**. Percival has 00:25 and Wigmore about 00:30. *Senshi Sōsho*'s "first wave 01:35 from the ships" is this same 01:30 signal in Tokyo time. **JM-54's "first landing 02:15" is almost certainly Tokyo time as well**, so the S01 conflict in STANDS.md disappears.
  3. **Enemy aircraft from 02:50-03:00** = 01:20-01:30 Malaya. The RAAF Hudsons were airborne soon after the landing was reported.
  4. **Airfield rushed about 21:00 and completely taken by 23:00** (map: 22:30 to 24:00) = **19:30-21:30 Malaya**. That fits Kirby: the airfield was evacuated from 16:00 to 18:15 and the Japanese were on it during the evening.
  5. **Kota Bharu town taken 14:00 on 9 Dec** = 12:30 Malaya. JM-54's "by 14:00" is probably Tokyo time.
  6. **Kuala Krai taken 21:00 on 19 Dec** = 19:30 Malaya. The JM-54 "21:00 19th" in S21 is probably Tokyo time.

  The CSVs keep the times as printed. Subtract 1:30 for Malayan time.

## (a) Summary

**Formation and passage.** The detachment was formed in mid-November 1941 under 25th Army, under Maj-Gen **Takumi Hiroshi**, commanding 23rd Infantry Brigade. Its task was to land at Kota Bharu ahead of 18th Division and seize the airfields. It had about **5,310 men** (Table 2: **5,318 took part**). The core was **56th Infantry Regiment (Col Nasu, 2,903)**, with one mountain battery, two independent AT companies, an engineer company, an independent field AA company, the 14th Independent Engineer Regiment (less two companies) as boat crews, and shipping and anchorage units. Air-base units followed to open the airfield.

The plan was first to land at Sabak with part of the force at Tumpat. It was changed on 25-27 Nov to the **whole force at Sabak**. Three new transports of about 10,000 tons each, *Awajisan*, *Ayatosan* and *Sakura Maru*, sailed from Samah at 07:00 on 4 Dec. They were escorted by the cruiser *Sendai* and six other warships. The *Sakura Maru* had missed the combined rehearsal, and none of the ships had been tactically loaded.

**The landing (8 Dec).** The convoy anchored off Kota Bharu at **23:30-24:00** on 7 Dec. A north-east wind of about **10 m/s** was raising **1.5-2 m cross seas**, under a bright moon. The men transferred into the boats from 23:50; the landing signal went up at **01:30**. The current set the boats **west of the intended beach**, so each battalion landed on whatever beach lay in front of it, at about **02:00** (map: 02:10 and 02:20). The first trip was **Matsuoka's battalion (right) and Shikii's battalion (left)**, both of 56th Infantry.

The beach was held by **pillboxes 400-500 m apart, MG posts, a mine line, and up to four belts of wire about 2 m deep**, with guns registered on it. All the following boats steered for **the one guide light**, so units piled up at one point and became mixed (Fig. 4), and losses mounted. More than **ten boats** capsized in the surf, were thrown up on the sand or were smashed by gunfire. The boats came back to the ships only "in ones and twos" at 03:20, so the second trip was badly delayed.

**Air attack (8 Dec).** British aircraft attacked from **02:50-03:00**, 2-3 at a time every twenty minutes, then in larger numbers after 05:10, attacking boats as well as ships.
- *Awajisan Maru* took **more than ten direct hits** and caught fire at 05:30.
- *Ayatosan Maru* took six hits.
- *Sakura Maru* took two hits.

The transports sailed at about 07:00. The Japanese claim **8 aircraft**: 4 shot down by ships' AA, 3 by fire from the boats, and 1 wrecked on landing. Japanese aircraft arrived at 10:00, and the British air effort then fell away.

**Ashore (8 Dec).** By **08:00** the battalions had fought through to the creeks behind the spit (the "Matsuoka" and "Nasu" rivers). Fearing what enemy aircraft could do by day, Takumi went for the airfield. After dark (**18:30**) the main body crossed the creek, and was slowed by a **torrential thunderstorm at 20:10**. At about **21:00** the left battalion reached the south-west corner of the airfield. Judging that the enemy was pulling out, it **rushed the airfield on its own initiative** and held it completely by **23:00**. About 300 enemy were engaged, about 80 taken prisoner and about 50 left dead. One intact fighter, four AA guns, mortars and 26 vehicles were captured.

**Pursuit (9-19 Dec).** At **06:30 on 9 Dec** an advance party set off in captured lorries. It brushed aside armoured cars on the road, and at about **11:00** destroyed **about 300 enemy** at the south-east edge of town. Kota Bharu town fell at **14:00**. Tumpat was taken on 10 Dec, then **Tanah Merah airfield** (09:00) and **Machang** (11:00) on 13 Dec. **About 2,000** enemy held Kuala Krai; it was attacked from 16 Dec and taken at **21:00 on 19 Dec**. The detachment was then ordered on to Kuantan.

**Cost.** For 8-11 Dec the detachment lost **320 killed and 538 wounded (858, 16.1%)**, with none missing. 56th Infantry's share was 179 killed and 314 wounded (17%).

## (b) The landing in numbers

| item | figure | page |
|---|---|---|
| Force embarked | 5,310 (text); 5,318 took part (193 officers, 259 NCOs, 4,839 men, 26 civilians) | 0745, 0748, 0763 |
| Ships | 3 transports (~10,000 t each); escort *Sendai* + 6 others; 16 kn; ~1,200 nm in 89 h from Samah | 0749-0751 |
| Anchored | 23:30-24:00 7 Dec (22:00-22:30 Malaya); distance offshore not given | 0751-0752 |
| Boarding | 23:50 to 01:20 (01:10/01:20 *Ayatosan*; 01:28 *Awajisan*); from the second trip on, boats could load from **one side only** | 0752 |
| Waves (trips) | 2 planned. First trip = main bodies of 2 battalions (Matsuoka, Shikii) + regt and bde HQ + engineers, perhaps ~1,300 (jawiki). The second echelon left about **1 h** after the first, not 20 min as planned. Then a second trip; the ships left at 07:00 | 0752-0753 |
| Landing signal / beaching | 01:30 / ~02:00 (map 02:10, 02:20) Tokyo = 00:00 / 00:30-00:50 Malaya; about 1 h before high water (03:15, 1.5 m) | 0752, 0761, 0766 |
| Boats | number not given; **>10 capsized, stranded or destroyed**; the first trip returned at 03:20 "in ones and twos" | 0746, 0753 |
| Air attacks | from 02:50 (map) or 03:00, 2-3 aircraft every ~20 min, heavier after 05:10; *Awajisan*: **9 attack runs 03:00-07:15** (Fig. 5) | 0753, 0775 |
| Ships hit | *Awajisan* >10 hits, fire 05:30 (her loss is not stated in this document); *Ayatosan* 6 hits, fire out in 1 h; *Sakura* 2 hits | 0754 |
| Aircraft claimed | 4 by ships' AA + 3 by boat fire + 1 wrecked on landing = 8 (Fig. 5: *Awajisan* alone 2 shot down, 1 badly damaged) | 0753-0754, 0775 |
| Losses afloat vs ashore | **not separated**. Table 2 covers 8-11 Dec. Units mostly afloat or on the beach lost the following, killed / wounded: 14 Ind Engr (boat crews) 22/53; 49 Anchorage HQ 6/7; 47 Water Duty 9/16; 106 Land Duty 6/2; 58 Constr plt 8/3; Shipping AA 1/4. Those units total **52 killed, 85 wounded**, a lower bound for losses at sea and on the beach | 0763 |
| Total J losses 8-11 Dec | 320 killed, 538 wounded, 0 missing = 858 (16.1%) | 0763 |
| Japanese air cover | from 10:00 8 Dec (08:30 Malaya) | 0767 |

## (c) Weather and terrain, for game rules

- **Sea state.** The weather was calm to 7 Dec, then the NE monsoon set in: **wind 10 m/s, waves 1.5-2 m, cross seas** (Sendai at 20:00 had reported 7 m/s and 1 m). The surf capsized boats, and loading from one side only roughly halved the rate. Rule: a monsoon-surf modifier on boat turnaround and losses (more than ten boats lost from a 3-ship lift), and a delayed second wave.
- **Light.** The moon was 19 days old and rose at 23:45 on the 8th (22:57 on the 7th), so the landing was in **bright moonlight**. Sunrise 08:19 / sunset 20:04 Tokyo (06:49 / 18:34 Malaya).
- **Current.** A strong westward current (Fig. 2) carried the whole first trip off its beach. Rule: risk of drifting off the intended beach on a night landing.
- **Tide.** High water 03:15 JST, 1.5 m; range about 1.2 m (0761).
- **Beach.** Sand backed by coconut groves, with a long shallow approach, but **deep hollows right at the water's edge** that slowed men jumping out. The wire can be dug under in sand (lesson).
- **Behind the beach.** The spit is cut by **branches of the Kelantan River and tidal creeks** into islands. These were crossable only with the few dugouts left behind or with folding boats. Rule: each creek is a water obstacle that needs boats; the attack across it waited for dark (18:30).
- **Vegetation.** Coconut groves on the coast and dense forest inland; rubber is not mentioned. A **thunderstorm at 20:10** turned forest tracks into "streams of mud" and badly slowed the night approach. Rule: tropical-storm movement penalty at night.
- **After the airfield.** A road and lorry pursuit: captured British lorries and 236 cans of petrol carried the advance (570 cans of Japanese petrol went back unused).

## (d) Enemy strength, quality and tactics as the Japanese saw them (0743, 0748-0749, Figs 1-3)

- **Pre-war estimate:** 9,000 in Kelantan (70% Indian, 30% white), about 12,000 with Trengganu and the frontier; HQ at Tanah Merah. Fig. 1 adds an "Australian mechanised unit" and 27 heavy bombers, and says the coast guns were mostly **coconut-trunk dummies, only 1/10 real**.
- **Force met:** 8th Inf Bde of 9th Indian Division plus 2/12 FF of 22 Bde, **about 5,000-6,000**. Its weapons:
  - 4 × 15 cm howitzers;
  - 20-odd field and mountain guns;
  - 4 AA guns, 14 mortars, 12 machine-cannon;
  - **30-40 aircraft**;
  - **about 30 light armoured cars**, held within the battalions.
- **Dispositions:** 8 Bde HQ was south of the airfield and 1st Hyderabad on the airfield. 3/17 Dogra and part of 2/12 FF held the coast from Tumpat to Bachok. The rest of 2/12 FF was in reserve.
- **Quality:** officers "very poor"; low will to fight; friction from British arrogance toward the Indians. But some Indians were stubborn: one was found **chained inside a pillbox, still firing after 20-plus hours**. Ammunition was plentiful.
- **Tactics:**
  - Concrete pillboxes 400-500 m apart along the shore, with timber MG posts in the gaps, a mine line a few metres apart, and 2 m wire.
  - Guns sited near the water's edge, with airfield guns registered on the beach.
  - **Wide, sudden artillery concentrations, but no shifting of fire onto new targets.**
  - **Only three counter-attacks, of about 20 men each.**
  - After the airfield fell, armoured cars were used as **mobile pillboxes**.
  - Aircraft persistent, but shy of the AA-armed ships.
  - Withdrawals covered by **bridge demolitions and artillery barrages**.
  - In woods the enemy fired at any sound, even in rain and darkness.
- **Prisoners:** "Lt-Col Hendrick", CO 1st Hyderabad, and 90 others (0758). *British accounts say the Hyderabad CO was killed; treat the name and rank as a Japanese misidentification [?].*

## (e) Lessons (Part 6, 0758-0760), one line each

1. The late move to Canton meant *Sakura Maru* missed the combined rehearsal; rehearse every ship.
2. Stores were taken on at the port of embarkation, so there was no tactical loading; load tactically.
3. Large ships could not enter Whampoa and loaded slowly from lighters at Bocca Tigris; plan ports to suit the ships.
4. *Awajisan Maru*'s 30-minute engine stop endangered the timetable; allow a margin.
5. This was a night-only landing over two nights against an expected stubborn defence, aimed at taking the airfield before dawn: speed was everything.
6. Folding boats and crossing equipment are essential behind a delta beach.
7. Success came from fighting spirit, close work with the independent engineers, and night-attack training.
8. Train boat crews for high seas; the cross seas nearly stopped the landing.
9. Rope-ladder rungs broke and men fell into the sea; strengthen the ladders.
10. Reporting by wireless alone failed (sets smashed or soaked); flares were confused with the enemy's. Use redundant signals.
11. Plan casualty evacuation from the beach to the ships.
12. Waterproof gas masks, binoculars and watches.
13. Troops tend to stick on the beach under registered fire; break through fast.
14. The enemy sweeps woods with fire and fires at sound, even in rain and darkness; keep noise discipline.
15. Air-ground signals in forest are hard, and smoke candles give the intention away.
16. On sand, dig under the wire rather than cut it.

## (f) Stand calibration: proposals for `analysis/stands/stands.csv`

These are proposals only; stands.csv has not been edited. Times are converted to Malayan time (Tokyo − 1:30) to match the table. "J" below means this document.

### S01, Kota Bharu beaches and airfield

| field | current | proposed | basis |
|---|---|---|---|
| start | 1941-12-08T00:25 | **keep 00:25** (J: beaching ~02:00 JST = 00:30 Malaya) | 0752-0753, 0766. Resolves the conflict: JM-54's 02:15 and *Senshi Sōsho*'s 01:35 are Tokyo time. |
| end / duration_h | 1941-12-08T23:00 / 23 | **end 21:30 Malaya** (J: airfield "completely" taken 23:00 JST; rushed from 21:00 JST = 19:30 Malaya); **duration ≈ 21 h**. If "23:00" in the current row was itself read from a Japanese source, it is Tokyo time | 0755, 0768-0769 |
| time of break | notes "two strong points lost by 03:45" | beach crust: the battalions were through to the creek line by 08:00 JST (06:30 Malaya, about dawn). **Airfield broken at night, 19:30-21:30 Malaya**, in a thunderstorm, by one battalion acting on its own initiative | 0754-0755 |
| att_men_lo / hi | 1300 / 5500 | **lo 1,300** (first trip, 2 bn main bodies) / **hi 5,318** (Table 2, took part 8-11 Dec; text 5,310). The rifle strength was 56 Inf, 2,903 | 0745, 0763 |
| att_tanks | 0 | **keep 0.** Note: **6th and 7th Ind AT Coys (181 + 130 men) landed**, but no tanks | 0763 |
| att_arty_note | naval gunfire; mtn arty bn; most heavy weapons not landed | **one mountain battery only (2/18 Mtn Arty, 100 men)**, not a battalion; plus naval gunfire | 0745, 0763 |
| def_men_lo / hi | 2400 / 4000 | **keep**; note that J's "5,000-6,000" covers all of 8 Bde + 2/12 FF across Kelantan. Airfield garrison engaged: **about 300** | 0748, 0769 |
| def_atk_guns | (empty) | **AT cover: n/a** (no tanks landed). Beach defence: pillboxes 400-500 m apart, 2 m wire, a mine line, guns registered from the airfield; 4 AA guns on the airfield | 0749, 0770-0773 |
| prep | fortified | **keep fortified**; but J's 400-500 m pillbox spacing is closer than Wigmore's "~1,000 yd" | 0749 |
| air | RAAF Hudsons; 1 transport burnt | **J: 2-3 aircraft every ~20 min from 01:20 Malaya, heavier after 03:40 Malaya; *Awajisan* >10 hits (fire), *Ayatosan* 6, *Sakura* 2; 8 aircraft claimed; Japanese air from 08:30 Malaya** | 0753-0754, 0775 |
| c_losses | – | **airfield: ~80 POW, ~50 dead; 91 POW in all (incl. "Hendrick")**; aircraft destroyed or captured: 8 claimed shot down + 7 captured | 0756, 0758, 0769 |
| j_losses | 800+ k&w (Senshi Sōsho); 1 transport burnt, 2 damaged | **320 killed + 538 wounded = 858 (16.1%), 8-11 Dec**; 56 Inf 179 + 314. At least 52 killed and 85 wounded were in boat, anchorage and shipping units. >10 boats lost | 0763, 0746 |
| outcome | withdrew_ordered | **keep**; `end_cause` forced for the beach, plan for the airfield (see Calibration points) | J 0755: "judged the enemy meant to withdraw" |
| night | y | **keep y** (both the landing and the airfield were at night) | |

### S02, Kota Bharu covering line / Kubang Krian

| field | current | proposed | basis |
|---|---|---|---|
| start | 1941-12-09T06:30 | **05:00 Malaya** (J: advance party leaves the airfield at 06:30 JST). If Kirby's 06:30 is local, keep it; the Japanese move began 1.5 h earlier | 0755, 0776 |
| end | 1941-12-09T20:00 | **town taken 12:30 Malaya** (14:00 JST); ~300 enemy destroyed at 09:30 Malaya; armoured cars on the road at 09:50 Malaya. Fig. 6 runs 06:30-12:00 JST. **duration to break ≈ 7.5 h**; keep 20:00 only if S02 is the ordered withdrawal | 0755, 0776-0779 |
| att_units / men | J_56INF | **56 Inf main body (II and III Bns) in captured lorries**; size not given, ≤ 2,900 less losses | 0776-0779 |
| att_tanks | 0 | keep 0 (lorried infantry; British armoured cars opposed) | |
| def | 3,200 hi | J met **~300 at the town edge**, plus armoured-car rearguards | 0755 |
| c_losses | – | ~300 "destroyed" (killed or captured; 「大部分降ス」[?]) | 0755, 0779 |
| night | n | keep n | |

### S20 / S21, Machang and Kuala Krai

- **S20 Machang** (12-14 Dec, "held"): J says **Tanah Merah airfield was taken at 09:00 JST on 13 Dec (07:30 Malaya) and Machang at 11:00 JST (09:30 Malaya)**. This **conflicts with "held" to 14 Dec 00:00**. Either S20 should end at 1941-12-13T09:30 with outcome withdrew, or J's "Machang" means the village and not the covering position. Flag it as a conflict (0755).
- **S21 Kuala Krai**: J puts the enemy at **about 2,000**. The attack began 16 Dec (from 10 km south of Machang) and the town was "completely taken" at **21:00 JST on 19 Dec = 19:30 Malaya**. If S21's end (21:00, from JM-54) is Tokyo time, change it to **19:30**, giving duration ≈ 83.5 h. Keep def_men ≈ 2,000 (0755-0756).

### Calibration points

- **The Tokyo-time offset explains every time conflict at Kota Bharu.** Japanese "02:15", "01:35", "23:00", "14:00" and "21:00" are all Tokyo time.
- **Losses:** 858 Japanese killed and wounded against roughly 2,400-4,000 defenders over about 21 h, for a fortified beach at night with no Japanese tanks and a single mountain battery. This is the model's anchor for **opposed amphibious assault**: about 16% attacker losses over three days, the heaviest of the campaign so far. Compare Jitra (Saeki Detachment), which broke a prepared position for far smaller loss with tanks.
- **The deciding factors were night, initiative and the defender's will to withdraw.** The beach was not broken by fire. The battalions infiltrated the creeks by day, and the airfield went in a night rush when the garrison was seen to be leaving. Suggest `end_cause = flank/plan` for the airfield rather than forced.
- **The air-sea phase:** 3 transports took 18+ hits in about 4 h from about 30-40 aircraft. One transport caught fire, and the other two kept working. A game rule should let defending air delay the second wave (the turnaround was "badly hampered") rather than stop the landing.
