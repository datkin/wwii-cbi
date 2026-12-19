# HQ 27th Australian Infantry Brigade, war diary, Nov 1941 – Feb 1942 (AWM52 8/2/27/11, 8/2/27/12, 8/2/27/13)

Source: three AWM digitised items, git-ignored under `cache/uploads/awm52/HQ27Bde/`:

| Item | AWM | Pages | Cite as | Treatment |
|---|---|---|---|---|
| RCDIG1025544 | AWM52 8/2/27/13, Jan–Feb 1942 | 92 | `awm52-27bde:pNN` (plain `N` in the CSVs) | log transcribed in full from 14 Jan; condensed for 1–13 Jan; appendices described, App "C" (8 Jun 42) transcribed |
| RCDIG1025542 | AWM52 8/2/27/11, Nov–Dec 1941 | 109 | `awm52-27bde:dec-pNN` (`dec-pN` in the CSVs) | page-mapped, one line per day/appendix |
| RCDIG1025543 | AWM52 8/2/27/12, Dec 1941 appendices | 148 | `awm52-27bde:decapp-pNN` (`decapp-pN` in the CSVs) | page-mapped only |

Page numbers are PDF pages. The scans are greyscale JPEGs of landscape C.2118 sheets, read from the embedded images
(autocontrast, gamma 1.6, cut into strips). Times are Malayan (GMT+7:30). Japanese sources in this repo use Tokyo time,
which is Malaya + 1:30. Grid references are the six-figure refs of the 1-inch Johore/Singapore sheets as the diary gives them
(December refs on the Malacca sheets 3 H/12, 3 H/14, 3 H/15, 3 L/4).

## Files

| File | Content |
|---|---|
| `page_map.csv` | 349 rows, every page of all three items: main item as plain `N`, then `dec-pN`, then `decapp-pN`. kind, date (ISO or a/b range), note ending "legibility: ..." |
| `transcript.md` | 2 Gordons extracts (pp.2–5) in full; January log pp.10–54 (condensed 1–13 Jan, verbatim 14–31 Jan); February log pp.55–78 verbatim; p.79 message; appendix sketches described; draft App "C" pp.90–91 verbatim |
| `events.csv` | 73 rows: moves, attacks, withdrawal orders and times, demolitions, casualty returns, command changes (Dec 1941 – 15 Feb 1942) |
| `itinerary.csv` | 24 rows: Bde HQ locations and moves (2/30 style; `unit` = "27 Bde HQ") |
| `strengths.csv` | 10 rows. Same header as 2/29 and 2/4 A-Tk; the `battery` column holds the unit (Bde HQ, 2/26, 2/29, 2/30, 2 Loyals, 22 Bde bns, AASC det) |
| `engagements.csv` | 3 rows: Gemas tanks 15 Jan, 2/15 Fd Regt 18-pdrs 16 Jan, Causeway landing and CDF 9 Feb. Same header as `../2-4ATkRegt/engagements.csv` |
| `STANDS_NOTES.md` | proposed changes to `analysis/stands/stands.csv` and rows for `units/strength_manual.csv` (not applied) |

## What the file contains

**RCDIG1025544 (Jan–Feb 1942).**
- **p.1** AWM cover. **pp.2–5** "Extracts from War Diary of 2 Gordons" for 25–29 Jan and 7–14 Feb, while under 27 Bde. A typescript copy, transcribed in full.
- **pp.6–9** sketch maps by Cpl Somerville, drawn in captivity (May–June 1942).
- **pp.10–54** the January log on A.F. C.2118, diary "Page 1"–"44", initialled on each page and signed by Brig D.S. Maxwell and Maj A. Garde (BM).
  - It is a **typescript fair copy, not the daily rough log**. The office lorry and "all records" burnt on 22 Jan (p.34), and Garde, who signs as BM, took over that post only on 25 Jan (p.38).
  - Hours and places are detailed and internally consistent, so it was probably compiled from surviving signals and notes soon after (late Jan/early Feb).
  - ms additions are cross-references to the sketch appendices ("App x 'E'").
- **p.55** title page of the February diary: "compiled entirely from recollections of Bde Comd and Staff, and from information confirmed with diaries of 2/26, 2/29 and 2/30 Bns ... no records actually kept at the time ... being available". **pp.56–78** the February log, 1–15 Feb, a **reconstruction**.
- **p.79** message 074 to HQ AIF, forwarding the Bde HQ diaries, the 2/29 diary and the Gordons extracts.
- **p.80** a sketch of the Causeway sector.
- **pp.81–89** sketch Apps A–I, mainland dispositions 14–29 Jan. **p.92** App B, Tanglin 13 Feb. All of these were drawn in captivity.
- **pp.90–91** **draft Appendix "C"**: the 8 Jun 1942 meeting of Maxwell and Maj-Gen Key (GOC 11 Ind Div) on 9–11 Feb. Transcribed.

**RCDIG1025542 (Nov–Dec 1941).**
- **pp.2–8** November log (Segamat, training).
- **pp.9–66** November appendices: routine orders, weekly HQ field returns, Training Instructions 20/21, PAD scheme with a dispersal sketch (p.59), OO Ex 26 (p.66).
- **pp.67–73** December log:
  - 6 Dec 21:30, Adv HQ to Battle HQ Jemaluang (RAFFLES).
  - 8 Dec 02:05, Kota Bharu; 02:30, COLLAR.
- **p.74** Int summary. **pp.75–77** Op Instn No 2 (3 Dec).
- **pp.78–83, 86** Location Statements 3–7 (10–31 Dec). **p.84** RO 41. **p.85** Christmas Order of the Day.
- **pp.87–109** a manuscript Action Diary, 6–19 Dec.

**RCDIG1025543 (Dec 1941 appendices).**
- **p.1** cover. **pp.2–11** Action Diary 20–31 Dec. **p.22** a fragment sketch.
- **pp.12–79** message log OUT. **pp.80–148** message log IN. Both run in reverse order, 31 Dec back to 7 Dec.
- Code names are used throughout (KILI, VINA, FUBI, POMU ...).
- Nothing in it bears on positions or plans for the January battles beyond the Jemaluang/Mersing dispositions, so it is page-mapped only.
- About 60 of its page dates are interpolated between sampled pages and flagged "[?]" in the note.

**Legibility.**
- The Jan and Feb typescripts are good throughout. The faults are overtyping, struck words and faint ms amendments; struck-over unreadable characters are shown as `~~[xxxx]~~`.
- `transcript.md` has **12 `[?]`** and **4 `[illeg]`**. Two lines are blotted on p.20, there is one ammunition type on p.18, and one name pair on p.37 (2/29 officer list).
- The 8 Jun draft (pp.90–91) has ms corrections that are partly uncertain (the "1[1?] Feb" breakfast date).
- The Dec manuscript action diaries and message logs are fair to poor (pencil, carbon). `page_map.csv` has 95 `[?]`, mostly the interpolated message-log dates.
- Names: officers are given as the diary lists them; for the 2/29 Muar return (pp.37–38) other ranks are counted, not named. Service numbers are omitted.

## (a) Day-by-day summary (Jan–Feb 1942)

- **1–9 Jan, 122 MP Jemaluang–Kluang.**
  - Bde Gp (2/26 Mawai–Jemaluang, 2/29 Kluang–Kahang, 2/30 Jemaluang) on the east-coast role.
  - 2/30 planned an ambush for Malacca state. On 6–8 Jan it was put on short notice for Tampin.
  - 9 Jan: WESTFORCE order: 27 Bde to Segamat (p.15–16).
- **10–13 Jan, Segamat.**
  - Bde HQ: Masonic Hall 14:00 10 Jan, then 115 MP 12:00 11 Jan.
  - 2/30 forward to 61 MP (12 Jan), then to 3 mi W of Gemas (13 Jan 15:00).
  - 2/26 Jementah, relieved by the Garhwalis 13 Jan, then to Batu Anam. 2/29 Buloh Kasap (p.17–21).
- **14–16 Jan, Gemas (S22/S23).**
  - Lines to the ambush coy cut about 16:00 14 Jan.
  - 15 Jan 08:00–09:00, two medium tanks engaged the road block.
  - 12:00–14:00, dive-bombing; heavy shelling from 13:00.
  - Withdrawal to Fort Rose Estate agreed about 14:30. Bde Comd found it complete, "all demolitions blown", at 19:30.
  - 2/30 Gemas losses: 18 killed, 40 wounded, 8 missing (p.22–24).
- **17–19 Jan, Batu Anam (S24).**
  - 17 Jan 15:00, about two coys attacked B Coy 2/30.
  - 18 Jan: 2/26 relieved 2/30 (2/26 in position 09:30, 2/30 12:00).
  - 17:00, three-phase withdrawal order. 19:30, agreed at HQ 8 Bde: 2/30 out via the rly at once, 2/26 via the Jementah rd.
  - 2/30 embussed at Buloh Kasap by about 23:00. 2/26 reached the embussing point at first light 19 Jan (p.27–30).
- **19–21 Jan, 108½ MP / S. Segamat line.**
  - 9 Ind Div handed over the front 06:30 20 Jan.
  - Withdrawal by MT to Labis, then on to Yong Peng; rear past the Yong Peng X-rds 04:30 21 Jan (p.30–32).
- **21–25 Jan, Yong Peng – Ayer Hitam (S46).**
  - 22 Jan: Bde HQ to 49 MP; records burnt.
  - 23–24 Jan: Muar survivors collected. The 2/29 return of 130 all ranks (24 Jan 21:00, p.37–38).
  - 25 Jan: Loyals under 2/30 at the Sembrong. Attacks 15:00 by 2–3 coys, then about one battalion.
  - "Coates" 16:00. Withdrawal 19:00. A Coy 2/30 blew the Sembrong bridge under fire (logged at 20:00). 2/26 at 44 MP 24:00 (p.38–41).
- **26 Jan, 30 MP / 27½ MP.**
  - Bde HQ bombed (7 casualties).
  - HQ AIF plan: hold to 31 Jan, then the island.
  - Gordons withdrew from 49 MP at 19:00 and were halted at 42½ MP (p.41–42; see (b)).
- **27–28 Jan, Namazie (S33).**
  - Attack on 2/26 14:30–16:00 27 Jan.
  - 28 Jan: 2/30 B Coy attacked by about 3 coys 18:00; counter-attack. Withdrawal 19:00.
  - Positions at 30 MP 23:30/23:50; Bde HQ 23 MP (p.43–46).
- **29 Jan, 30/31 MP (S54).**
  - Arty truck with the withdrawal-plan maps captured forward of 2/26 (10:00).
  - D Coy 2/26 bayonet counter-attack 15:00.
  - Bde HQ to 14 MP 17:00. Bns in the 23/21 MP position 22:30.
  - 2/26 losses: 1 officer missing believed killed, 7 OR killed, 28 OR wounded (p.47–49).
- **30–31 Jan, onto the island (S48).**
  - 11:00, Force HQ order; postponed 2 h for 22 Ind Bde.
  - Kulai line: 2/26 22:00, 2/30 23:00.
  - Embussing 00:00/01:40, all moving 02:00. Rear vehicles over the Causeway 04:45. Perimeter 06:00 31 Jan (p.49–52).
  - Sector: S. Kranji to the pipeline; 2/30 right (Causeway), 2/26 left, 2/29 reserve, Bde HQ 725231 (p.50–53).
- **1–8 Feb, Kranji – Causeway sector.**
  - Bde HQ 757182 (Dairy Farm) from 13:00 1 Feb.
  - Patrolling; searchlight plan; shelling from 4 Feb.
  - Lt-Col Oakes took over 2/26 from Boyes at 08:30 **8 Feb** (p.64).
- **9–10 Feb, Kranji (S36).** The order chain is in (b).
  - 2/29 left for 22 Bde at 02:15 9 Feb.
  - 21:30, CDF; landing at the Causeway repulsed.
  - 22:00, landings at S. Mandai / Mandai Kechil.
  - 04:00 10 Feb, 2/30 reported the oil wells demolished and withdrew. Bde HQ closed 05:45; Battle HQ 771135 09:30.
  - Bde under 11 Ind Div from 19:00 (p.65–69).
- **11 Feb, Mandai / Bt Panjang (S53, S38).**
  - Malaya Comd ordered 27 Bde to retake Bt Panjang (07:30), zero 11:00. 11 Ind Div cancelled the attack at 10:00.
  - The arty had already been reverted to AIF without notice.
  - 2/30 back to the Bde HQ site 18:00. 2/26 about 470 strong at the Swiss Rifle Club 22:00 (p.70–72).
- **12 Feb, Nee Soon / Seletar (S42).**
  - 2/30 in the close perimeter Seletar Rifle Range – Peirce; under 53 Bde from 13:00.
  - Bde HQ 888159 13:15 (p.73–74).
- **13–15 Feb, Tanglin.**
  - 2/30 to Tyersall 13:00. From 18:00 the Bde had 2/26, 2/29, 2/30, 2 Gordons and an SSVR coy.
  - 900 AASC came under command 14 Feb.
  - Gordons repulsed a company attack on Holland Rd 18:35 14 Feb.
  - "Finish" for 20:30 15 Feb (p.75–78).

### Brigade withdrawal times (as recorded by Bde)

| Withdrawal | Order | Movement | In new position | Page |
|---|---|---|---|---|
| Gemas → Fort Rose | ~14:30 15 Jan (Bde concurred with CO/BM) | from ~14:45; complete before 19:30 | close perimeter by 20:30 | 23 |
| Batu Anam → S. Segamat | 17:00 18 Jan (3 phases); 19:30 change | 2/30 via rly ~19:30–23:00; 2/26 to first light | 20:30 19 Jan all in position | 28–30 |
| S. Segamat → Labis → Yong Peng | 09:00/11:00 20 Jan | embussed by 24:00 20 Jan | 04:30 21 Jan | 31–32 |
| Ayer Hitam (49 MP) → 44 MP | "Coates" 16:00 25 Jan | 19:00; bridge ~20:00 | 2/26 24:00; HQ 30 MP 02:00 26 Jan | 39–41 |
| 49 MP → 42½ MP (Gordons) | none (Bde); 18:30 per Gordons diary | 19:00 26 Jan | 21:00 | 42; 2 |
| Namazie → 30 MP | 13:00 28 Jan | 19:00 | 23:30 / 23:50 | 45–46 |
| 30 MP → 23/21 MP | 10:00 29 Jan | Bde HQ 17:00 | 22:30 | 47–48 |
| 21 MP → island | 11:00 30 Jan; 17:00 timings | 20:30; Kulai 22:00/23:00; embus 00:00–02:00 | Causeway 04:45; perimeter 06:00 31 Jan | 49–52 |
| Kranji → Mandai line | 14:00 9 Feb (conditional); 22:30 final permission | 04:00 10 Feb (2/30); 05:45 Bde HQ; 07:00 2/26 still withdrawing | 2/30 Mandai Rd village 12:00; 2/26 13:30 | 66–68 |
| Mandai → Seletar perimeter | 16:45 11 Feb (Key) | 2/30 13:30–18:00 | 18:00; 2/26 Swiss Rifle Club 22:00 | 71–72 |
| Seletar → Tanglin | 2/30 to 53 Bde 13:00 12 Feb | 2/30 embussed ~13:00 13 Feb | Tyersall 13 Feb; Bde perimeter 18:00 | 74–75 |

## (b) Cross-checks

**The 9/10 Feb withdrawal order chain.**

What the Brigade recorded (p.66–67):
- **11:00 9 Feb.** Bde asked Force HQ (HQ AIF / Western Area) to withdraw the brigade to the line Kranji Rd–Woodlands Rd junction–12 MP. A ms correction makes it "Bde not 2/26 only".
  - Force HQ: no troops available. Withdrawal authorised "on subsequent authority being given for actual move".
- **14:00.** Orders to COs. On command, withdraw to FDLs on the railway from Mandai X-rds (incl) to 733222, 2/30 right, boundary 732231–Bt Mandai. Not before the oil tanks at the Causeway are demolished.
  - Galleghan was sent to hospital; Maj G.E. Ramsay commanded 2/30.
- **16:00.** Force HQ sanctioned the withdrawal "in event of any threat to left flank", as soon as the tanks were demolished.
- **22:30.** "Final permission" was asked and granted, subject to demolition of the oil wells. Force HQ undertook to tell 11 Ind Div, because Bde had no communication with it.
- **23:00.** Force HQ: "11 Ind Div notified".
- **23:15.** The RAE explosives truck was destroyed (2–3 h delay). 2/10 Fd Regt lines were all cut.
- **01:00 10 Feb.** No response to DF calls.
- **04:00 10 Feb.** 2/30 reported the oil wells demolished and was "ordered to withdraw according to previous instns" (the 14:00 line).
- **05:45.** Bde HQ closed for Adam Rd.

What the Brigade did not record:
- No Bennett or Div HQ order by name. Every authority is "Force H Q".
- **Nothing between 23:15 and 04:00.**
  - There is no 2400 order for a new line Causeway–S. Peng Sua (2/26 diary).
  - There is no entry for Oakes's ~03:00 change to Bt Panjang–Bt Mandai–Nee Soon rd (2/26), nor his ~04:15 call (2/30).
  - The demolition is at 04:00 here, against 04:30 (2/26) and ~05:30 (2/30, Woodlands Rd tanks).
- The Bde log's line (rly Mandai X-rds–733222) is well north of the line 2/26 actually took. That supports the 2/26 README: the line taken was set by Oakes, not by Bde.
- The reconstruction smooths this over: "Fwd Bns reported withdrawal under way" at 05:45, and 2/26 "withdrawal under way ... casualties slight" at 07:00.

Draft App "C", 8 Jun 42 (pp.90–91):
- Key said he heard nothing until 06:00 10 Feb, through the Gurkhas.
- Maxwell replied with the following points:
  - permission was "NOT at first granted";
  - the authorising message said "All informed";
  - the LO's cycle had been bomb-damaged;
  - the 2/30–Gurkha line was cut, though 2/30 patrols reached the Gurkha left forward platoon early on the evening of 9 Feb;
  - HQ Western Area was twice asked to inform 11 Div, and GSO1 AIF said it had been passed to 3 Corps.
- Key "expressed regret at having misjudged the Bde".
- Key admitted that his orders to 2/30 on 10 Feb were advice only. He also admitted that his own battalions had reported themselves on objectives they never reached, and that on 1[1?] Feb his battalion "was having breakfast" when it should have been on them.
- So the brigade's case is that Western Area (Bennett's HQ) approved and undertook liaison, and the failure lay there and in 11 Ind Div. That is the brigade's case in captivity, not a contemporary record.

**Oakes.** Bde: took command 08:30 **8 Feb** (p.64; 1400 conference "to meet Lt-Col Oakes"). 2/26 log: 07:45 **9 Feb** (narrative 07:30).
- Bde also records on 7 Feb 09:00 that Oakes was "unable to report for duty for further 24 hrs" (p.64).
- Either date fits that entry. Unresolved; it bears on R-C2-2.

**2 Gordons, 26 Jan.**
- Bde (p.42): at 19:00 the CO reported the battalion "withdrawing to the 42 mile peg ... On being ordered to remain 49 mile peg he stated the move was already under way". Halted at 42½ MP 21:00. D Coy 2/30 was left without orders and made its own way out (p.43).
- Gordons diary extract (p.2): "**At 1830 hrs, order for withdrawal to 41½ mile peg was received from Bde HQ**".
- A direct conflict. The Gordons' order may be the HQ AIF outline plan of 17:30 (42 MP line on 28 Jan), misapplied a day early.

**Other diaries.**
- *2/30*:
  - Gemas withdrawal 14:15 (Bde ~14:30), clean break 15:15.
  - Sembrong bridge 21:00 (Bde ~20:00).
  - 10 Feb withdrawal 04:30–06:00 (Bde 04:00 order).
  - 13 Feb withdrawal 02:00, Tyersall by 15:00 (Bde 13:00).
  - Bde and 2/30 agree on the 11 Feb sequence: RV 759208/766208, cancellation, D Coy's fight, back by 18:00.
- *2/26*:
  - 11 Feb, 27 Bde message 08:44 (Garde): attack 11:00. Bde log has the order at 07:30 and the cancellation 10:00.
  - 2/26 withdrew down the pipeline 10:15, before the cancellation reached it. Consistent.
  - 2/26 470 (Bde) can be checked against 2/26's own figures.
- *2/29*:
  - Muar return 130 all ranks (Bde 24 Jan 21:00 = 2/29 p.119 "excluding B Ech").
  - Strength 750 on 30 Jan (Bde) against 746 on 28 Jan (2/29). Agree.
  - Bde gives about 250 originals on 25 Jan (p.39–40).
- *2/4 A-Tk*: Gemas 07:30, 6 AFVs destroyed. Bde has only the BM's second-hand report of two medium tanks hull-down 08:00–09:00 that "withdrew". Bde does not record the 6 kills.

**JACAR** (Tokyo − 1:30 = Malaya):
- *singapore_summary*:
  - Guards landed W of the Causeway 21:45 Tokyo = **20:15 Malaya**: 75 min before Bde's first entry (21:30 CDF).
  - The J side says the oil on the water was lit and the boats had not arrived. That fits Bde's "25–30 craft sunk" and "enemy pressure considerably slackened" (23:00).
  - Heights N of Mandai along the pipeline 09:45 Tokyo = **08:15 Malaya 10 Feb**. 2/30 was in position at Mandai Rd village with a coy at pipeline crossing 758235 by 12:00 with "no contact" (p.68), so the J "heights" are W/N of 2/30.
  - 5 Div head S of Bt Panjang 23:00 Tokyo = **21:30 10 Feb**. Matches 2/26's 22:00 break-through (Bde has it only via B Coy remnants, 15:00 11 Feb).
  - Mandai hill secured night 11 Feb. 2/30 left 11:00–13:30 11 Feb.
  - Guards and tanks W of Nee Soon 12 Feb; Nee Soon taken afternoon 13 Feb. 2/30 handed to 53 Bde 13:00 12 Feb.
- *11inf_3coy_1942*:
  - 16 Jan, enemy holding ~4 km W of Gemas (order received 14:25).
  - Officer of "B Coy 2nd Bn 26th Regt" captured at Gemas. Bde has no missing 2/26 officer at Gemas.
  - Rly bridge E of Gemas repaired ~14:00 17 Jan under artillery fire. Bde: own arty concentrated on the S. Gemas crossings through the night 16/17 (p.27).
- *25army*: the plan (Guards to follow 5 Div then strike from the Mandai direction) is consistent with the Bde's experience of landings only at the Causeway/Mandai on 9 Feb.
- *bakri*: not relevant to the Bde HQ log beyond the 2/29 return.

**units/strength_timeline.csv**: new figures for 2/26 (470, 11 Feb) and 2/29 (750, 30 Jan; 250 originals) are proposed in STANDS_NOTES.

## (c) Brigade HQ itinerary

See `itinerary.csv`.
- Jan: 122 MP → Segamat Masonic Hall (10 Jan) → 115 MP (11 Jan) → 108½ MP (18/19 Jan) → Labis (20/21) → 7 MP Paloh–Yong Peng (21 Jan 04:30) → 49 MP (22 Jan) → 30 MP (26 Jan 02:00) → 27½ MP (26 Jan) → 23 MP (28 Jan 23:30) → 14 MP (29 Jan 17:00) → 725231 (31 Jan).
- Feb: 757182 (1 Feb 13:00) → Adam Rd (rear) / Battle HQ 771135 (10 Feb) → 811207 (11 Feb 06:00) → 888159 (12 Feb 13:15) → Seton Close 823109 / comd post HQ AIF (13 Feb).

## (d) Strengths and casualties

See `strengths.csv` and `events.csv` (type casualty/strength).

| Date | Unit | Strength / casualties | Page |
|---|---|---|---|
| 15–16 Jan | 2/30 | Gemas: killed 1 off 17 OR; wounded 3 off 37 OR; MBW 3; missing 5. 16 Jan: 1 K 15 W 1 M. Reinforcements 89 (16th), 40 (17th) | 24; 26; 27 |
| 17 Jan | 2/30 | B Coy 1 K 3 W | 27 |
| 19 Jan | 2/26 | withdrawal from Batu Anam: 2 K, 1 off 2 OR W | 30 |
| 21 Jan | 2/30, 2/26 | reinforcements 45 and 60 | 33 |
| 24 Jan | 2/29 | 130 all ranks back from Muar; OR: 29 KIA, 2 DOW, 59 W, 166 M, 68 MBW, 1 MBK; 21 officer casualties listed | 37–38 |
| 25 Jan | 2/29; 2 Loyals | ~250 originals left; Loyals "about two Coys" | 38–40 |
| 25 Jan | 2/26; 2/30 | 1 K, 1 off 7 OR W; 1 K, 9 W | 41 |
| 26 Jan | 2/26; 2/30; Bde HQ | 1 K 3 W; 3 K 4 W; HQ 7 casualties (bombing) | 41; 43 |
| 27 Jan | 2/26; 2/30 | 1 K 4 W; 1 K 2 W (bombing) | 43 |
| 29 Jan | 2/26 | 1 off missing believed killed, 7 OR K, 28 OR W | 48–49 |
| 30 Jan | 2/29 | 750 all ranks | 51 |
| 11 Feb | 2/30; 2/26 | ~20 wounded; ~470, C Coy ~70 | 71–72 |
| 12 Feb | 22 Bde bns | ~300 each | 74 |
| 14 Feb | AASC | ~900 in dets of ~200, as infantry | 76 |

## (e) Contemporaneity and reliability

- Jan: compiled after 22 Jan. Times are plausibly from signals, and agree with 2/26 and 2/30 to within 15–60 min.
- Feb: a reconstruction by the Bde staff, cross-checked against the battalion diaries. It is weakest exactly where it matters most, 23:15 9 Feb – 05:45 10 Feb.
- App "C" and the sketches: captivity.

## Open points

1. Oakes's take-over: 8 Feb 08:30 (Bde) or 9 Feb 07:45 (2/26)?
2. 9/10 Feb: is the Bde 14:00 line (rly Mandai X-rds–733222) the same as the 2/26 "2400 Causeway–S. Peng Sua" order, or a different one? Neither the Bde log nor App "C" mentions a midnight order.
3. Demolition time: 04:00 (Bde), 04:30 (2/26), ~05:30 (2/30). Several separate demolitions are likely (Causeway oil tanks / Shell depot / Woodlands Rd tanks; Yew Tee wells already burning 19:30).
4. Gordons 26 Jan: ordered (Gordons 18:30) or unauthorised (Bde 19:00)?
5. 2/26 strength on 11 Feb (470) against 2/26's own returns.
6. Location of 109 MP/108½ MP HQ and of the 23/21 MP position: to be put on the mosaic.
7. The App A–I sketches could give coy-level positions for the gazetteer. Not yet digitised.
8. Dec message logs (decapp): IN/OUT pages with interpolated dates could be dated exactly if ever needed. Low priority.
