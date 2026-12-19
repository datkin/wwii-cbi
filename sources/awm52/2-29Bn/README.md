# 2/29th Australian Infantry Battalion, war diary, Dec 1941 – Feb 1942 (AWM52 8/3/29/7)

Source: RCDIG1026851, 147 pp, `cache/uploads/awm52/2-29Bn/RCDIG1026851.pdf` (git-ignored), from
<https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1026851/bundled/RCDIG1026851.pdf>.
Greyscale scans, about 2048 × 1330 px (landscape C.2118 sheets) or 1300–1650 × 2082 px (portrait). Page numbers are
PDF pages. Times are Malayan (GMT+7:30). Japanese sources in this repo use Tokyo time, which is Malaya + 1:30.
Pages were read from the embedded JPEGs (`pdfimages -j`), autocontrasted, gamma 1.4–1.8, and cut into strips at full resolution.

## Files

| File | Content |
|---|---|
| `page_map.csv` | all 147 pages: kind (log / note / appx / comments / return / orders / message / map / other), date range, note with legibility |
| `transcript.md` | December C.2118 log verbatim (pp.2–22); Jan–Feb log verbatim (pp.104–130); App A, D Coy account (pp.131–132); CO's comments and substitute entries for 9–10 Feb (pp.133–147); a list of the December appendices not transcribed |
| `events.csv` | 57 rows: deployments, alerts, road blocks, attacks, tank actions, casualties, strengths, withdrawals |
| `engagements.csv` | 5 rows: Bakri tank ambush (18 Jan), Bakri infantry attack (19 Jan), Parit Sulong tank attacks (21 Jan, two rows), Bukit Panjang tanks (10 Feb). Same header as `../2-4ATkRegt/engagements.csv`; `battery`/`troop` hold the unit and companies |
| `strengths.csv` | 11 rows: weekly field returns (officers and ORs, 6–28 Dec), diary strengths 1 and 31 Dec, the Bakri break-up groups (19 Jan), 130 (24 Jan) and 746 (28 Jan) |
| `STANDS_NOTES.md` | proposed changes to `analysis/stands/stands.csv` (not applied) |

## What the file contains

- **p.1** file cover. **pp.2–22: December daily log** on A.F. C.2118, in ink, written and initialled by the I.O., Lt B.H. Wastell.
  It is a true contemporary log, with hours, map references (sheets 3H/11, 3H/15), weather and daily strength changes.
  Segamat (1–6 Dec), Kluang aerodrome (7–8 Dec), Kahang aerodrome and Bukit Langkap (8–22 Dec), Kluang (22–31 Dec).
- **p.23** two sketch maps, "Enlargement Bakri cross-roads area" and "Enlargement Parit Sulong area". The Bakri sketch shows
  companies A–D of **2/19** Bn at the junction, "2/29" to the west, enemy attacks at 0800, 1300 and 1500 on 19 Jan, and a
  "Main road block 20 Jan" towards Parit Sulong. It seems to belong to the 2/19 report.
- **pp.24–103: December appendices** (App 1–36): exercise papers, routine orders 250–257, kit lists, aerodrome and Bukit
  Langkap operation orders with sketches, message forms, field returns (AF W.3008/3009 for 6, 13/14, 20/21 and 27/28 Dec),
  "Main features of enemy tactics", grenade notes, and 27 Bde and Malaya Command training instructions. Listed, not transcribed.
  Part A of each return was read (`strengths.csv`).
- **p.104: preliminary note** by Lt Col S.A.F. Pond, 1 Apr 42. The Jan–Feb diary "has been compiled solely from personal
  recollections", because all written records were destroyed. Dates, times and places were "very carefully checked" with
  other officers and HQs.
- **pp.105–130: Jan–Feb log**, manuscript in the C.2118 layout (hour/date/place column, event column, remarks), signed by Pond.
  It is detailed for Bakri (17–20 Jan) and Parit Sulong (21–22 Jan), and for the island (9–15 Feb) gives map references for
  every company position.
- **pp.131–132: Appendix A**, typescript, the activities of D Coy 17 Jan – 15 Feb. D Coy stayed behind at Kahang/Labis,
  then fought under 2/26 Bn at Batu Anam, Ayer Hitam and Rengam, rejoining on 28 Jan.
- **pp.133–147: "Comments by CO and additions to unit war diary for period subsequent to 25 Jan 42"**, typescript on the backs of
  Army Form C.656 and G.1098 vouchers. It covers the re-forming of the battalion (casualties "over 500", 19 new officers, about
  540 untrained reinforcements who had landed on 24 Jan), and gives **substitute entries for 9 Feb and 10 Feb** with fuller times.
  It ends with final comments.

**Legibility.** The catalogue note ("pencil in the Bakri section, fair to poor") is too pessimistic for this scan. The Jan–Feb
manuscript is a clear cursive in dark pencil or ink. With contrast enhancement about 95% reads with confidence. The doubtful
readings are marked `[?]` (21 in all), and there are 6 struck-out or illegible words. The December log is clean ink, about 99%.
The typescripts are clean. Specific doubts: the A/Tk ammunition natures at 0645 on 18 Jan ("H.E."/"A.P." overwritten); "at least
2[?] more tanks" on 21 Jan; which of "192"/"58" fed at Yong Peng on 23 Jan was 2/29 (both are written "2/19"); "6/14 Punjabs"
(10 Feb, the ms is unclear, the typescript is clear).

**The important caveat:** the December log is contemporary. The January–February log is a **reconstruction made 2½ months later**.
Its clock times are recollected. They agree well with the 2/4 A-Tk and JACAR sequences, but they are not log entries.

## (a) Day-by-day summary

- **1–6 Dec, Segamat.** Strength on 1 Dec was 36 offrs and 776 ORs (p.2). 2nd degree of readiness from 1210 on 1 Dec. Battle stations
  ordered 1900 on 6 Dec; 69 reinforcements marched in the same day.
- **7–8 Dec, Kluang aerodrome.** At 0427 on 8 Dec came 27 Bde's message "fighting broken out at KOTA BAHRU" (p.5).
- **8–22 Dec, Kahang aerodrome** (Bn HQ 516244), with one troop each of 2/15 Fd Regt and A/Tk attached. A Coy at Bukit Langkap until
  20 Dec, and B Coy posts on the Sembrong and Lenggor rivers. No contact. False landing alarms on 10 and 15 Dec.
- **22–31 Dec, Kluang** (HQ 182993); D Coy left at Kahang. At **1125 on 29 Dec, 18 type 97 bombers** made a ten-minute raid on Hospital Hill (B Coy):
  1 killed and 2 wounded evacuated. Strength on 31 Dec: 33 offrs and 759 ORs (+3/7 attached).
- **1–16 Jan.** Kluang; then, from 11 Jan, Buloh Kasap on the Segamat–Batu Anam road (Bn less C and D Coys). A platoon covered the Londah Halt
  demolition (blown 16 Jan).
- **17 Jan.** At 0945 the GOC at Labis ordered the battalion less D Coy to Bakri under 45 Ind Bde, with 1 A/Tk troop and 4 armoured cars, to
  "recapture MUAR". It arrived at 1500. At 1800 it was in a perimeter astride the road at the 101 mile peg; a road block 2½ mi W was found.
  Mortared at 1900 (8 wounded). A truck was ambushed at a block at 2130.
- **18 Jan. Tank ambush 0645/0715: 5 + 3 = 8 light tanks destroyed** by the two A/Tk guns. Infiltrators in trees from 0830. A road block
  500x E of Bn HQ by 1000. **Lt Col Robertson** was mortally wounded at the block at about 1100. A 2/19 company and carriers cleared a block
  near the X-rds about 1200–1700. A bayonet attack at 2000 was beaten off.
- **19 Jan.** Bde HQ bombed. Jats broken by shelling (5.9-in) in and around the perimeter. Attack at 1630 repelled. **At 1815 the battalion was ordered to cut its way back
  to 2/19 Bn; Maj Olliff was killed and the battalion broke in two.** About 7 offrs and 190 ORs under Capt Maher reached 2/19;
  7 offrs and 150 ORs under Capt Morgan went across country towards Yong Peng. 2 A/Tk guns and 4 carriers were lost.
- **20 Jan.** Withdrawal with 2/19 down the Parit Sulong road. A strong road block from 1200 was cleared only at 1930–2000, with the bayonet and axes.
- **21 Jan. Parit Sulong:** the bridge was held by the enemy and 2/29 formed the rear guard at the Kankar X-rds. Tank attacks at **1000 (3 tanks: 2 by arty,
  1 by A/Tk rifle), 1930 (3, driven off) and 2030 (5: 1 destroyed by 25-pdr H.E., 2[?] disabled)**. Japanese refusal to pass the
  wounded except on complete surrender. Capt Maher killed at 2200.
- **22 Jan.** Air supply drop at 0800. 5 tanks within 50x at 0830; dispersal ordered at 0930, wounded left. Parties reached Yong Peng from 1700 on 23 Jan.
- **24–28 Jan. 130 all ranks** at the G.B.D. (24 Jan). Pond in command from 25 Jan. Casualties "over 500". The whole of Bn HQ and every company
  commander but one were lost. About 540 reinforcements (only 170 of them Victorian/Tasmanian) and 19 new officers. **746 all ranks** on 28 Jan; to Singapore Island.
- **29 Jan – 8 Feb, Yew Tee** (HQ 726212): reserve battalion for 27 Bde and 8 Div, patrolling the area Bt Mandai – S. Peng Siang. Training "never advanced beyond Pl tng".
- **9 Feb, Tengah.** Under 22 Bde from 0045. In position W of the aerodrome by 0715. An attack by about 200 on C Coy at 1130 was beaten off
  (est. 80–90 dead). The Ama Keng counter-attack was cancelled at 1210, and the battalion withdrew to Bulim 1400–1500.
- **10 Feb.** To the Bukit Panjang road line at 0535–0630, attacked along the road. Left alone, back to Keat Hong (0920). To the
  Bukit Panjang X-rds under 12 Ind Bde (1215–1530). Heavy fighting from 1915. **At 2015 tanks came into the centre of the position and 2 were destroyed.** The companies withdrew at 2230.
- **11 Feb.** Moved with 18 Div Recce Bn N up the Bukit Timah road to hill 768142, then withdrew at 2000. **12 Feb** reassembled at Tanglin.
- **13–15 Feb.** Bukit Besar 796112, then Pierce Rd hill 798107 (under 27 Bde). Cease fire ordered "from 1500 hrs"; "all firing ceased" at 1830.
  The CO says 40–50 men left the unit in the final days.

## (b) Cross-checks

**Bakri tank ambush (2/4 A-Tk App C, `../2-4ATkRegt/`; JACAR `../../jacar/bakri/`).** Both Australian diaries put the tank attack
in the **morning of 18 Jan**. 2/29 has **0645 (5 tanks) and 0715 (3 more, at 400x)**, 8 in all, which is Kirby's figure. 2/4 A-Tk has **0745** and **9**.
They agree on the sequence: the forward gun hit the first group without stopping it, and the forward and rear guns together then destroyed it.
The diaries differ by 1 h on the time and by 1 on the count. The 2/29 time comes from recollection, the 2/4 A-Tk time from a fair copy;
both diaries were written up afterwards. **Neither diary has a tank attack on 19/20 Jan**, so JACAR's printed "night of the 19th" is very probably a
dating error. 2/29 names the ammunition: A.P. "without effect", H.E. effective. The same thing happened again at Parit Sulong with the 25-pdr ("A.P. failed to halt the
first tank but when H.E. used tank blown to pieces", p.117).

**Road blocks.** 2/29 had a road block **behind it (E of Bn HQ, 500x) by 1000 on 18 Jan**, and the CO was killed at it about 1100. A block near the X-rds was
cleared that afternoon by 2/19. JACAR dates II/5's block E of Bakri to 08:30 Malaya, 20 Jan (printed), and Kirby to dawn 19 Jan. The 2/29 diary shows
infiltration blocks between 2/29 and the X-rds a day earlier. The **main block on the Bakri – Parit Sulong road** was met at **1200 on 20 Jan** and cleared at **2000**
(p.115–116; the p.23 sketch: "Main road block 20 Jan"). This fits JACAR's 20th for the II/5 block and its "held two days" only loosely: it held about 8 h against the column.

**Parit Sulong tanks.** JACAR mentions no Japanese tanks at Parit Sulong. 2/29 records **three tank attacks on 21 Jan (3, 3 and 5 tanks) and 5 tanks on 22 Jan**.
It claims 3 destroyed or disabled at 1000 (2 by arty, 1 by A/Tk rifle) and 1 destroyed plus "at least 2[?]" disabled at 2030. This supports Kirby's "a number" lost
against JACAR's silence. JACAR's Map 3 has 25-pdrs used as AT guns, including one at the rear enfilading the road. That matches 2/29's "1-25 pdr placed in position at
rd corner" (0800 on 21 Jan) and the "gun on the road at rear of position" (1930).

**Strength (units/strength_timeline.csv, C_2_29AIF).** The timeline has establishment 900, 7 off/190 OR at 19 Jan (wig12:392) and 130 mustered (wig12:884). This diary
**confirms both figures as the unit's own** (p.114: 4/100 + 3/45 + 45 = 7 offrs 190 ORs; p.119: 130 all ranks on 24 Jan). It adds the Morgan party of 7 offrs 150 ORs,
the pre-battle returns (37/841 on 6 Dec, 35/758 on 27–28 Dec, 33/759 on 31 Dec), D Coy at 5/71 (not at Bakri), and 746 on 28 Jan. At Bakri the battalion less D Coy
was therefore about **28–30 offrs and 680 ORs** (759 less D Coy, about 76, and less B Ech). 130 + D Coy 76 + the 23 Jan B Ech feeding figures implies about 500
lost, matching the CO's "over 500".

**Singapore (stands S35, S37, S38).** The 2/29 times fit S35 (Tengah 0715–1500, then Bulim to 0535 on 10 Feb) and S38. In S38 2/29 claims **2 tanks destroyed at
2015**, with the Bukit Panjang position held from about 1530 and abandoned at 2230. Kirby has the Australians stopping infantry, then "3 destroyed" from the tank column.

## Open points

- p.23 sketch: check against the 2/19 Bn diary (`../2-19Bn/`, not yet transcribed) to confirm its origin.
- The 23 Jan feeding figures ("192 2/19[?]", "58 2/19[?]") need the 2/19 diary to separate them.
- The December appendices (pp.24–103) were only page-mapped. App 24 "Main features of enemy tactics" (p.79, filed with 21 Dec) may be worth
  transcribing as an early AIF assessment of Japanese methods.
- The OR return fell from 841 (6 Dec) to 760 (14 Dec), but the diary records only about 25 departures that week. Not resolved.
