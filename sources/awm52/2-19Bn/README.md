# 2/19th Australian Infantry Battalion: war diary, Oct 1941 – Feb 1942 (AWM52 8/3/19/5 and 8/3/19/9)

## Source

- **AWM52 8/3/19/9**, 2/19 Infantry Battalion, January–February 1942. AWM digitised item **RCDIG1021337** (65 pp.).
  It is cited as `awm52-2-19:pNN`, where NN is the PDF page. **This file is transcribed in full**, apart from the repeats noted below.
- **AWM52 8/3/19/5**, October–December 1941. **RCDIG1021334** (189 pp.), cited as `awm52-2-19:dec-pNN`. Every page is in
  page_map, the December log is summarised day by day, and the field returns are entered in strengths.csv. No other part is transcribed.
- The three message-file volumes, RCDIG1025880, RCDIG1021335 and RCDIG1021336, were indexed later (see "Message files" below).
- The scans are greyscale, one embedded JPEG per page (about 2048 px wide). I extracted the images with `pdfimages -j`, applied
  autocontrast and gamma, and read them in 2–3 horizontal strips. Some passages were cropped and enlarged, for example the
  overwritten times on p.24. The PDFs live in `cache/uploads/awm52/2-19Bn/`, which git ignores.
- Malaya local time (GMT+7:30) is used throughout. JACAR times are Tokyo time, which is Malaya + 1:30.

## Files

| File | Contents |
|---|---|
| `page_map.csv` | One row per page of both files: pages `1`–`65` for RCDIG1021337 and `dec-1`–`dec-189` for RCDIG1021334. Header `page,kind,date,note`. |
| `transcript.md` | Verbatim transcription of RCDIG1021337 pp.2–64, with editorial notes; pp.13–15 are a second typing of pp.3–8 and are not repeated. |
| `events.csv` | 61 dated events from Dec 1941 to 15 Feb 1942, with citations. |
| `engagements.csv` | 10 fire actions: Bakri 19–20 Jan, Parit Sulong 21–22 Jan (tanks), the landing 8–9 Feb, and Jurong trig 11 Feb. Same header as 2/29 and 2/4 A-Tk; the `battery`/`troop` columns name the unit or sub-unit. |
| `strengths.csv` | Diary and field-return strengths Oct–Dec 1941, the strength going into action on 18 Jan, casualties, the re-formed battalion 25 Jan, and the remnants on 9 and 13 Feb. |
| `STANDS_NOTES.md` | Proposals for `analysis/stands/stands.csv` and `units/strength_manual.csv`. These are proposals only; neither file has been edited. |
| `messages_page_map.csv` | One row per page of the three message-file volumes (821 pages): `msg1-pNN` = RCDIG1025880, `msg2-pNN` = RCDIG1021335, `msg3-pNN` = RCDIG1021336. Header `file,page,kind,date,time_local,from_to,note`. |

## What the file contains

**RCDIG1021337 (Jan–Feb 1942, 65 pp.)**

| Pages | Content | Nature |
|---|---|---|
| 1 | AWM cover | — |
| 2 | Statement by Capt R.L. Cahill, RMO: Bakri–Parit Sulong from the medical side | Typescript narrative written after the action |
| 3–8 | Summary narrative by the I.O. (S.F. Burt), 18–24 Jan | Typescript written later; it mentions "Later V.C.". **Every date is one day late.** |
| 9–12 | Second summary: re-forming, the causeway, the island sector to 6 Feb | Same series, written later. Dates are +1 to 23/24 Jan and correct from 25 Jan. "Think 2nd Jan" on p.11 is wrong (= 30 Jan). |
| 13–15 | Second typing of pp.3–8, ms heading "WAR DIARY", signed S.F. Burt | Repeat |
| **16–30** | **Army Form C.2118 war diary, manuscript, 1 Jan – 15 Feb**, every page initialled C.G.W.A. Includes "X Bn" pages (25–26) and "A Coy" pages (27–28) | Written up from notes **after 13 Feb** (see below). Dates are correct. |
| 31, 33 | Sketches by the 2/19 "I" Sec: Bakri cross-roads area; Parit Sulong area (1 in to 1 mile) | Drawn later, with event annotations |
| 32 | Tracing of map sheets | — |
| 34–35 | App A: A and B Echelons, 18–20 Jan | Typescript narrative |
| 36–46 | App B: battalion narrative 17–22 Jan, with strength and casualty table | Typescript narrative, the fullest account |
| 47 | App C: re-organisation 24–26 Jan | Typescript |
| 48–49 | App D: A Coy on the west coast, 8–11 Feb | Typescript |
| 50–51 | "The landing" (marked F): battalion, 8–9 Feb | Typescript |
| 52–62 | Award recommendations dated 14–28 Feb 42, signed Anderson. p.58 (Sgt Tate, 25-pdr) and p.62 (MiD list for Bakri–Parit Sulong) are transcribed in full; the rest are summarised. | Contemporary with the write-up |
| 63 | Sketch "Enlargement from Singapore & Johore maps 3L/11–16" (4 in to 1 mile): platoon positions on the west coast | Drawn later |
| 64 | Manuscript note on the new establishment (platoons numbered 1–16) | Later |
| 65 | Back cover | — |

**RCDIG1021334 (Oct–Dec 1941, 189 pp.).** The pages run as follows. p.1 cover. Oct: C.2118 log pp.2–4, orders and
instructions pp.5–26, returns pp.27–54. Nov: log pp.55–57, orders pp.58–83, returns pp.84–118. **Dec: log pp.119–124
(typescript, initialled S.F.B., contemporary)**, orders and appendices pp.125–160, returns (AF W.3008/W.3009) pp.161–189.
Operationally relevant items in it:
- Op Order No 1, Jemaluang (dec-pp.152–155), with a signal plan sketch (dec-p.156);
- Op Order No 2 of 11 Dec (dec-p.148);
- Op Instruction No 3, trial shoot 19 Dec (dec-p.143);
- the paratroop report of 11 Dec (dec-p.149).

**Contemporary or reconstruction?**
- Nothing in the Jan–Feb file is an hour-by-hour log.
- **The C.2118 (pp.16–30) was written up after the event.** It is in one hand and ink, and every page, including 8–15 Feb, carries
  Anderson's initials. Anderson was in 13 A.G.H. from 7 to 13 Feb. On p.24 the first entries for the night of the landing were
  written 2230, 2300, 2300, 2300 and 2330, then corrected in the same ink to 2030, 2100, 2100, 2100 and 2130. The awards (pp.52–62)
  are dated 14–28 Feb, so the C.2118 was most probably compiled between 14 and 28 Feb 1942 in captivity, from notes and the
  appendices. It is still the earliest dated narrative and **its dates are right**.
- The appendices (A–D, F, Cahill) are typescript narratives from the same period.
- **The I.O.'s summaries (pp.3–15) are later still and date every day from 18 to 23 Jan one day late.** The proofs: "Later V.C." on p.9;
  Cahill's "18.1.42 SUNDAY", which is the correct weekday; and the agreement of the C.2118, App B, 2/29 and 2/4 A-Tk.
  Their clock times agree with App B.

**Legibility.** The typescripts are clean, about 99% read with confidence. The manuscript C.2118 is a fluent cursive in ink, about 95%
read with confidence after enhancement. Doubtful names and initials are the commonest problem. The December typescript log and the
returns are clean. In transcript.md there are **69 `[?]`** and **8 `[illeg]`**; about half of the `[?]` are personal names or initials.
Specific doubts:
- the hour of C Coy's assault on 20 Jan (App B "17[?]30"; the C.2118 says 1730);
- the first digit of "Enemy attack [1]500 Jan 19" on the p.31 sketch;
- the date typed over on Tate's citation (21 Jan typed over another figure);
- the "1 [?] 4 [?] British A Tk guns" under command on 30 Jan.

## (a) Day-by-day summary

**December 1941, Jemaluang** (Bn HQ 858274, sheet 3H/12, all month; from the contemporary log dec-pp.119–124):
- 1 Dec: code SEAVIEW 1117.
- 6 Dec: RAFFLES, zero hour 1830. Defences manned 2310 with 16 A/Tk Bty and X Bty 2/10 Fd Regt.
- 7 Dec: 62 ORs over the week-end to G.B.D.; 38 offrs, 840 ORs. Japan declared war at 2400.
- 8–9 Dec: civilians evacuated, houses demolished for fields of fire, A/Tk minefield laid.
- 10 Dec: paratroop report at 2010, false.
- 11 Dec: Op Order No 2. C Coy with carriers and A/Tk guns holds Hill 167 (8438); Coy HQ 852336 at 1833.
- 12 Dec: about 400 civilians still in the village.
- 14 Dec: 40/774.
- 16 and 17 Dec: flares at night.
- 18 Dec: anti-tank ditch begun.
- 19 Dec: trial shoot.
- 22 Dec: 41/767.
- 23 Dec: Army 97 bomber over the area at 1056; 7 ORs to Rose Force.
- 25 Dec: Christmas.
- 26 Dec: 9 ORs from G.B.D.
- 28 Dec: 40/776.
- 29–31 Dec: minefields, B Ech harbour; D Coy exercise on 30 Dec.

**January 1942** (C.2118 pp.16–21; App A–C; summaries with dates corrected by −1):
- **1–17 Jan, Jemaluang.** Defence works and 48-hour platoon patrols "behind enemy lines" (2–4 Jan). D Coy went to Endau under
  Maj Robertson (2/20) on 7 Jan. Carriers were changed to the Australian type (10–13 Jan). A recce for Westforce left on 14 Jan.
  On 15 Jan the battalion was ordered to the west coast; that night the order was changed. On 17 Jan D Coy (less 16 Pl) returned
  and the battalion was ordered to the Muar district.
- **18 Jan.**
  - Carriers left Jemaluang 0200, main body 0400. Ayer Hitam 0730, Yong Peng 0830 (GSO 1 picked up).
  - At the 0945 briefing at 45 Bde HQ (99½ M.P.) the battalion was told of "tanks, 9 of which were destroyed by the 2/29 Bn the
    previous day" (p.36).
  - The battalion took up its position covering Bakri X rds at 1345. B Coy was S of the junction, C Coy N, A Coy about the
    100 M.P. and D Coy N of the road; Varley's platoon of D Coy was left at the Parit Sulong bridge.
  - A road block between Bakri and 2/29 was reported at 1300 and cleared by 1510 (App B); the C.2118 has "C Coy attack on road block
    successful and contact effected 2/29 Bn" at 1600.
- **19 Jan.**
  - A Ech at about 98 M.P. was attacked from 0700; the QM, Capt McDuncan, was killed; the echelon broke out at 1715.
  - Japanese attack on A Coy's ridge at 0800, counter-attack 0845, enemy withdrew 0930. A Coy lost 12 killed and 10 wounded.
  - 1000: an air bomb hit 45 Bde HQ and Anderson assumed command.
  - 1100: wireless failed. 1400: two companies of Jats arrived under Maj White.
  - About 1500: the attack on B Coy was broken by mortar fire (Lt Austin wounded). Westforce ordered withdrawal to Yong Peng.
  - 1600: message to 2/29 to withdraw at 1800 (App B 1830).
  - 2000–2100: three 2/29 parties of about 200 in all joined the perimeter (App B about 50 + 50 + 100 under Maher).
  - 2330: Bakri X rds evacuated. Shelling from 2400.
- **20 Jan.**
  - Conference at 0430. The column moved at 0700 with B Coy as advance guard.
  - An ambush 1 mile out was attacked from 0845 and destroyed at 1100 (Lt Ibbott killed).
  - 1230: strong road blocks of lorries and felled rubber trees at Mile 96½ (App B), or the 97½ M.P. (summary). A Coy was pinned
    and D Coy attacked the left flank. The column was shelled; Brig Duncan was killed in a counter-attack at the rear; at 1600 an
    attack on the rearguard was beaten off by the Jats.
  - **1730: C Coy (Snelling) bayonet assault.** A 25-pdr fired on the first block at 75 yds; three blocks were cleared and the column
    moved at 1930.
  - Halted about Mile 91 at 2230. The Norfolks' detachment reported that the Parit Sulong bridge was lost on the 20th (App A).
- **21 Jan, Parit Sulong.**
  - The column was 4 miles out at 0200 (App B: 3 miles at 0230). C Coy's patrol was fired on from the S bank at 0715, ¾ mile from
    the bridge.
  - 0830: tanks at the rear. British A/Tk guns were over-run; the rear troop of 65 Bty killed one tank and lost a bogged gun.
  - 1030: Pickup's carriers cleared the MG nests and B Coy held the N bank (the C.2118 has 1730).
  - 1200: the artillery had 100 rounds left. 1615: bombing (Lt Gill hit).
  - 1800: ambulances refused passage except on surrender.
  - **About 2200: a tank inside the perimeter was killed by Sgt Tate's 25-pdr at 30 yds, and Tate later killed a second. Westbrook's
    and Smith's tank-hunting parties claimed 6 certain and 1 doubtful.** The C.2118 gives "total for the force 11, plus 9 previously
    destroyed by 2/29 Bn".
- **22 Jan.**
  - Air drop at 0700.
  - 0800: B Coy heavy casualties; CSM Moody and the BM, Maj Anderson, killed; Capt Maher (2/29) wounded. "Eight Tanks were now
    attacking from the WEST flank." A Coy's attack on the bridge found the enemy in strength.
  - 0930: withdrawal on bearing 340° through swamp. Transport and non-walking wounded were abandoned; 68 walking wounded came out.
- **23 Jan.** By nightfall most company groups had reached Yong Peng.
- **24–29 Jan, G.B.D. Johore Bahru.** On 25 Jan a new establishment was approved: 4 rifle companies of 4 platoons, 34 officers + 2, 922 men.
  Intake: about 100 trained men from 22 Bde units and about 530 almost untrained men landed on 24 Jan; 15 officers joined on 26 Jan.
- **30–31 Jan.** Outer bridgehead, with 2/19 right, 2/30 centre and Gordons left. The last Westforce demolition party passed at 0500 on
  31 Jan; the rearguard was ordered back at 0600 and crossed the causeway through the Argylls by about 0730. The same day the
  battalion moved to the west coast between the S. Murai and the S. Berih.

**February 1942** (C.2118 pp.23–30; App D, F; sketch p.63):
- **1–7 Feb, NW coast.**
  - Dispositions: A Coy with 1 Pl 2/4 MG Bn at Choa Chu Kang village (6419/6519). B Coy right forward (Pls 5–8, Tg Murai to
    northing 22). D Coy left forward (Pls 13–16, to the S. Berih). C Coy and Bn HQ at 6421 on the dirt road by Bt Murai.
  - Frontage 3,800 yds, depth up to 9,000 yds. "No preparation whatsoever, no fieldworks"; stores were man-packed up to 1½ to 2 miles.
  - Six OPs. Lt Ottley crossed the strait on the night of 6/7 Feb.
  - 7 Feb: Anderson to hospital. Oakes went to command 2/26; Maj A.E. Robertson (2/20) took command at 1200 on 8 Feb.
- **8 Feb.** Shelling and bombing all day; lines cut. **1830: Bn HQ and C Coy moved to 647212.**
- **Landing.** **2030: B and D Coys reported the enemy crossing.** At least 50 boats landed at Coconut Grove (7 Pl). Five boats were
  driven off at the S. Berih. There was no artillery response.
  - 2100: line to Bde cut. 2130: B Coy's left platoon lost; 8 Pl forced back; penetration between B Coy and 2/18.
  - 2255: C Coy to 641219.
- **9 Feb.**
  - 0400: B Coy remnants withdrew. 0530: enemy on ridge 649213.
  - 0630–0730: counter-attack E along the dirt road gained about 200 yds. Maj Hughes was killed and 4 carriers lost.
  - 0800: withdrawal through the swamps to Jurong Rd and Bulim.
  - A Coy withdrew down the Choa Chu Kang road at 0900, joined Merrett's force at 1000 and held overnight.
- **10–11 Feb.**
  - Merrett force: Bukit Timah at 1200 on 10 Feb, then Reformatory Rd at 1815. It was surrounded by 2300 and withdrew under fire at
    0545 on 11 Feb; Merrett was wounded.
  - About 150 men of 2/19 at G.B.D. became No 2 Coy of **"X" Bn** (Boyes). They marched to Jurong trig on 10 Feb and were attacked
    at **0300 on 11 Feb**. Keegan was wounded, and three subalterns and Maj Bradley went missing.
- **12–15 Feb.**
  - 12 Feb: details collected at the Botanical Gardens.
  - 13 Feb: Anderson discharged and re-formed the battalion: 180 + 147 = 327, with 2 platoons and mortars detached to 2/20. In position
    at 795105 by 1800.
  - 14 Feb: one company on Hill 115 (789100).
  - 15 Feb: shelled. Lt Gardner and Sgt Riley killed; warning of the cease-fire.

## (b) Cross-checks

- **Date of the Bakri tank attack.** 2/19 had **no tank action of its own at Bakri**. Two points weigh against JACAR's night of 19/20 Jan
  (jacar/bakri 0899) and in favour of the morning of 18 Jan (2/29 0645–0715, 8 tanks; 2/4 A-Tk 0745, 9 tanks):
  - App B's 0945 briefing of 18 Jan already knew of "9 tanks destroyed by the 2/29 Bn the previous day" (p.36). "Previous day"
    is wrong by one day, but the briefing was before 1000 on the 18th.
  - The C.2118 has "9 previously destroyed by 2/29 Bn" (p.21).
  Neither the 2/19 C.2118 nor App B records any tank at Bakri on 19 or 20 Jan. The figure of 9 matches 2/4 A-Tk, not 2/29's 8.
- **Tanks at Parit Sulong.** The 2/19 papers support Kirby's "a number" lost against JACAR's silence:
  - morning of 21 Jan: 2 tanks hit by A/Tk guns (unconfirmed) and 1 by 65 Bty;
  - night: 2 by Tate, and 6 certain plus 1 doubtful by tank hunters;
  - 22 Jan: 8 tanks attacking from the W at 0800.
  The C.2118's "total for the force 11" is a claim; with 2/29's own count (3 KO, 1 destroyed, ≥2 disabled) it is the same
  events seen twice. 2/29's times for the night attacks (1930, 2030) differ from App B's 2200 (Tate). JACAR mentions no Japanese
  tanks at Parit Sulong (jacar/bakri §(c)) but has British "tanks and armoured cars" rushing the bridge (these were carriers).
- **Road blocks E of Bakri.**
  - 18 Jan: the block behind 2/29 was cleared 1510–1600 by 2/19 (2/29: 1200–1700). This agrees.
  - 20 Jan: the ambush near A Ech at 0800–1100, then the main blocks at Mile 96½ from 1230, carried by C Coy at 1730 and passed at
    1930. 2/29 says "met 1200, cleared 1930–2000", which agrees within the hour; its 1930–2000 is the column moving off, not the
    assault.
  - JACAR's II/5 Guards block about 5 km E of Bakri (set 0830 on the printed 20th, held "two days") is this block. 2/19 places it
    at 96½ M.P., about 3½ miles (5.6 km) E of the 100 M.P. at the X rds, which fits JACAR's distance. It held about 9½ h on the 20th.
  - The p.31 sketch marks the ambush (crossed swords "20.1.42" beside A Ech) and "Main Road Blocks 20.1.42" near M.S. 95.
- **Parit Sulong bridge.** App A: a Norfolks detachment reported the bridge lost on 20 Jan. The C.2118 and App B: fired on from the
  S bank at 0715 on 21 Jan. This agrees with JACAR's III/4 Guards seizing it at 1430 on 20 Jan (Malaya time), and the column
  never forced it.
- **2/29 p.23 sketch.** The 2/19 p.31 sketch, signed "2/19 Bn 'I' Sec", is **the original** (or a twin) of the sketch filed in the
  2/29 diary: same title, scale, legend and company layout, the same attacks of 19 Jan, and "Main Road Blocks 20.1.42". The 2/29
  sketch is therefore a 2/19 product; its 1300 attack corresponds to App B's 1430–1500 or the overwritten "[1]500" here.
- **23 Jan feeding figures at Yong Peng ("192" and "58", awm52-2-29:p118).** The 2/19 papers give 219 fit 2/19 all ranks after a rest
  (p.8, a later count including stragglers) and 68 wounded who came out (p.46). 2/29 mustered 130 all ranks excluding B Ech on
  24 Jan. The best reading is **192 = 2/19 Bn and 58 = 2/29 Bn** on the evening of 23 Jan. 58 cannot be 2/19 against 219 fit and
  68 wounded; 192 would exceed 2/29's later total of 130. This is an inference: neither diary gives the Yong Peng count directly.
- **Landing time 8/9 Feb.** The battalion's corrected time for the first report of the crossing is **2030** (C.2118 p.24; App F p.50).
  The C.2118's first-written time was **2230**, which matches JACAR's crossing start of 24:00 Tokyo = 22:30 Malaya and 18 Div
  first wave ashore at 22:40 (singapore_summary §(b)). Kirby and Wigmore (stand S34 start 22:30) side with JACAR.
  The battalion corrected 2230 to 2030 deliberately, but 2030 rests on recollection a week or more later. Either the boats were
  seen leaving the far shore well before the assault, or the correction is an error. Record the conflict; do not move S34.
- **Units/strength_timeline.csv.** The only 2/19 row (wig12:168, "700 strong", undated) is confirmed and dated: 29 officers and
  690 ORs on 18 Jan (p.46).
- **2/30 Bn, 30–31 Jan.** 2/19 held the right of the outer bridgehead, 2/30 the centre and the Gordons the left (p.22). The 2/30 diary
  has its battalion lorried to Woodlands, arriving 0330 on 31 Jan, and the causeway blown at 0730. This fits 2/19's last
  demolition party at 0500, its rearguard ordered back at 0600 and all its men over by about 0730 (pp.11, 23).

## (c) Casualties and strength

- Into action on 18 Jan: **29 officers, 690 ORs** (p.46).
- Casualty table (p.46): officers 3 killed, 6 wounded and missing, 4 wounded, 2 missing (15). ORs 60 killed, 17 missing believed
  killed or died of wounds, 67 wounded and missing, 64 wounded, 51 missing: **the rows sum to 259, the typed total is 359**.
  - 690 − 259 = 431 ORs not casualties, which conflicts with "219 fit" (p.8).
  - 690 − 359 = 331, closer to 219 fit plus about 52–68 wounded out plus sick.
  - So the typed total of 359 is probably right and one OR row is short by 100; "missing" at 151 is the likeliest.
- After the action: 219 fit, 72 killed, 76 wounded and missing, 52 wounded who came out, remainder missing (p.8).
- Re-formed 25–26 Jan: 34 officers + 2, 922 men (p.9). "Took in 690 reinforcements" (p.8), against App C's ~100 + ~530 + 15 officers.
- Island remnants: about 150 at G.B.D. on 9 Feb (into X Bn); 327 on 13 Feb (180 + 147 mixed details).

## (d) Japanese landing sector

The p.63 sketch with App F puts B Coy (Pls 5–8) from Tg Murai to about northing 22 and D Coy (Pls 13–16) from there to the
S. Berih mouth. The main landing was at **Coconut Grove in 7 Pl's area** (about 6323, at Tg Murai), with landings also on 8 Pl
and 6 Pl. D Coy repulsed 5 boats at the S. Berih. This is the junction of JACAR's 5 Div (Murai mouth) and 18 Div (south of it).

## Open points

- 2/19's corrected 2030 against the first-written 2230 for the crossing (p.24).
- The OR casualty total, 259 or 359 (p.46).
- Tate's citation date, typed over (p.58); the hour of the night tank attacks (App B 2200 against 2/29's 1930/2030).
- The award citations pp.52–57 and 59–61 were summarised, not transcribed; the names should be checked letter by letter before use.
- The Oct–Nov orders and returns are page-mapped from contact sheets only; the officer figure for 2 Nov (3[?]9) is unclear.
- Answered: the message-file volumes (RCDIG1025880, RCDIG1021335, RCDIG1021336) cover 29 Nov – 29 Dec 1941 only; they hold no
  signals for 19–22 Jan or 8–9 Feb (see "Message files" below).

## Message files (AWM52 8/3/19/6-8)

- **What they are.** Three volumes of signals: 8/3/19/6 "Messages 1" (RCDIG1025880, 370 pp), 8/3/19/7 "Messages 2"
  (RCDIG1021335, 299 pp) and 8/3/19/8 "Messages 3" (RCDIG1021336, 152 pp).
  - The first two are almost all Army Form C.2128 message forms and V/E (verbal) slips.
  - Messages 3 is mostly "G and I Messages Log" sheets, IN and OUT (87 pp). It also has battalion Op, Adm and Routine Orders
    for 30 Nov–23 Dec, an Intelligence Summary for 9 Dec, an abbreviations list and a few loose forms.
- **How they were mapped.** Each page was read once from contact sheets; nothing was transcribed. Dates come from each form's
  date box or each log sheet's header, one page at a time, not by batch. `[?]` marks an uncertain reading (293 rows).
- **Dates.** All three volumes run from 29 Nov to 29 Dec 1941 and are not in strict order:
  - Messages 1: 6–29 Dec, mostly 10–17 Dec.
  - Messages 2: 29 Nov–27 Dec.
  - Messages 3: 29 Nov–28 Dec. One D Coy report is dated "13 Oct. 41" as written (msg3-p48–50).
- **Nothing bears on Jan–Feb 1942.** There is no page for 17–22 Jan (Bakri, Parit Sulong) or 8–9 Feb, so I wrote no events file.
  The open point below about these volumes is answered in the negative.
- **Call-signs.**
  - To 6/7 Dec: LIXA = 2/19 Bn; BOBU, PAPA and FANI are brigade and higher.
  - 7–17 Dec: LINU = 2/19 Bn, MUBO = 22 Bde, KILI then SOXA/DUFI = higher HQ, GELU = X Bty 2/10 Fd Regt, DELA = A/Tk.
  - c.17–28 Dec: HOFI = 2/19 Bn, LAMA = 22 Bde, WEFO = higher HQ, DUSO = artillery.
  - About 29 Dec: MURA = 2/19 Bn, JIBU = 22 Bde.
- **December items of interest:**
  - 29 Nov–1 Dec: ARMOUR and AWAKE ordered, then SEAVIEW (msg2-p151–167, msg3-p106).
  - 6 Dec:
    - BOBU warning order RAFFLES, "zero hour not before 1800 hrs" (msg2-p124).
    - PAPA's 1300 air report: two groups of vessels 290 miles NE of Kota Bharu, sailing west (msg2-p131, msg3-p103).
    - The companies in position at Mersing by 2205–2315 (msg3-p101).
  - 8 Dec:
    - 0225, MUBO: "Fighting started KOTA BAHRU … attack may be expected anywhere … stand to" (msg2-p95, msg3-p105).
    - 0515: distant gunfire NE and SE of Mersing, "NO enemy landing reported yet", 100 rounds a rifle, grenades fused
      (msg2-p78, msg3-p124).
    - Two A/Tk guns go with convoy FUBI to Endau (msg2-p58).
    - The civilian population north of Mersing is evacuated to Jemaluang (msg3-p125).
  - 10–11 Dec:
    - The paratroop alarm, 2020–2200 (msg1-p115–124, msg3-p90).
    - In the event of a landing, one coy goes to Unnamed Estate 8533 (msg3-p90, p115).
    - Mine allotment of 1000 A/Tk and 360 shrapnel by company (msg3-p115, p138).
    - C Coy in position at Hill 167 by 1833 on 11 Dec (msg1-p103).
    - "NO LANDING at KUANTAN" (msg3-p47).
  - 14 Dec:
    - Six cruisers 255 miles NE of Kuantan, "could arrive ENDAU 0430 MERSING 0530".
    - 2240: "One hundred enemy vessels moving general direction MERSING". Unconfirmed at 2345 (msg1-p75–76, p370; msg3-p75).
  - 15 Dec: shoot on sight armed Japanese in civilian clothes (msg1-p35, msg3-p71).
  - 19/20 Dec: false report of fighting near Kota Tinggi at the harbour gate (msg3-p148–149).
  - 21 Dec: a Dutch submarine survivor brought in from Tenggaroh (msg3-p68, p70, p152).
