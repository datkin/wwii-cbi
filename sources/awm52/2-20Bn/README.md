# 2/20th Australian Infantry Battalion, war diary, Oct 1941 – Jun 1942 (AWM52 8/3/20/10 and 8/3/20/11)

Sources (both git-ignored PDFs, in `cache/uploads/awm52/2-20Bn/`):
- **RCDIG1025724**: AWM52 8/3/20/11, Jan–Jun 1942, 76 pp. The main file. Cite it as `awm52-2-20:pNN`. Downloaded from
  <https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1025724/bundled/RCDIG1025724.pdf>.
- **RCDIG1025723**: AWM52 8/3/20/10, Oct–Dec 1941, 153 pp. Cite it as `awm52-2-20:dec-pNN`. Downloaded from
  <https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1025723/bundled/RCDIG1025723.pdf>.

The scans are greyscale: portrait pages are about 1240–1360 × 2082 px and landscape C.2118 sheets about 2048 × 1750–2050 px. Page
numbers are PDF pages; in `page_map.csv` the Dec file's pages are written `dec-N`. Times are Malayan (GMT+7:30). Japanese sources in
this repo use Tokyo time, which is Malaya + 1:30. Pages were read from the embedded JPEGs (`pdfimages -j`), with autocontrast and
gamma 1.4, and cut into strips at full resolution. Contact sheets were used for the page map.

**Contemporary or reconstruction?** The Oct–Dec 1941 log and all the weekly field returns are contemporary. **Every Jan–Feb 1942
narrative is a reconstruction written at Changi:**
- Version A was signed on 17 Mar 42.
- Version B was signed by Merrett as "Admn Comd", a title he also uses in April.
- The Endau Force diary was signed by Robertson as Lt Col, so after 13 Feb.
- The February narrative is unsigned and records 16 Feb.

There is no contemporary log for 1 Jan – 15 Feb 1942.

## Files

| File | Content |
|---|---|
| `page_map.csv` | all 229 pages (76 Jan–Jun, 153 Oct–Dec as `dec-N`): kind, date or range, note with legibility |
| `transcript.md` | Dec 1941 C.2118 log, verbatim for Dec and one line per entry for Oct–Nov; Mersing war plan positions with grid refs (summary); **Jan 1942 Versions A and B, the Endau Force diary and the Feb 1942 narrative, all verbatim**; POW notes 17 Feb – 10 Jun (one line per entry); weekly returns as a table; list of untranscribed papers |
| `events.csv` | 62 rows, Oct 1941 – Apr 1942: deployments, contacts, demolitions, withdrawals, casualties |
| `engagements.csv` | 7 infantry engagements, using the house header; `battery`/`troop` hold the company and platoon, `gun_type` the weapons: Padi Test Stn 21 Jan; Mersing Br 22 Jan; landings 8 Feb; 12 Pl counter-attack and Assheton's party 9 Feb; Merrett's force 10/11 Feb; the Fort 12 Feb |
| `strengths.csv` | 30 rows: 13 weekly returns Oct–Dec, 5 in Jan, diary strengths, 9 Feb parties, and POW strengths Feb–Apr (`battery` = Bn or sub-unit) |
| `STANDS_NOTES.md` | proposals for `analysis/stands/stands.csv` and `units/strength_manual.csv` (not applied) |

## What the file contains

**RCDIG1025724 (Jan–Jun 1942)**
- **p.1:** cover.
- **pp.2–5, Version A.** C.2118 Sheets 58–61. One line a day for 1–31 Jan, with no hours, giving the daily hospital and strength
  movements. Signed by A E Robertson, Lt Col, Comd 2/20 Bn, on 17 Mar 42.
- **pp.6–8:** carbon copy of the Endau Force diary.
- **pp.9–19, Version B.** "War Diary from 1-31 Jan. 42", ten typed pages, one of them numbered 7a.
  - It has times and 6-figure map references: Bn HQ at Mersing 835466, from 22 Jan at 838457, and at Jemaluang 862265 from 26 Jan.
  - Every page is initialled by D.D. Thompson, Capt, Adjt. p.19 also carries "R.O. Merrett, Maj, Admn. Comd. 2/20 Bn. AIF".
  - It is the best source for the Mersing fighting. It reads as if compiled from the message log and operation orders.
- **pp.20–22:** Endau Force diary, 1–26 Jan, one paragraph a day: HMS Kelana and Shunan, C Coy 2/20 and D Coy 2/19, and the
  withdrawal by river to Bt. Langkap and Robertsons Wharf.
- **pp.23–27:** February 1942 narrative, 1–16 Feb, marked "ORIGINAL".
  - It has clock times but **no grid references**.
  - Company positions are given only as sectors: A Coy NE on the W bank of the S. Kranji; D Coy centre; C Coy west; B Coy in reserve
    in Namazie Estate.
- **pp.28–38:** POW notes from Changi, 17 Feb – 10 Jun. They include strengths for 17 Feb, 28 Feb, 2 Mar and 30 Apr, the battle
  casualty list of 28 Mar and the "Full Casualty List" of 4 Apr.
- **pp.39–76:** weekly field returns for 3, 10, 17, 24 and 31 Jan, with officers' Part D nominal rolls. They are contemporary.

**RCDIG1025723 (Oct–Dec 1941)**
- **ROs and training papers:** Routine Orders 224–251 (dec-pp.2–19, 59–69, 147–149) and training syllabi (dec-pp.50–53, 150–153).
- **Weekly returns:** 13 weeks, dec-pp.20–49, 70–93 and 96–119.
- **C.2118 log, Sheets 51–57** (dec-pp.54–58, 94–95). The log is contemporary and mostly personnel entries. It also records:
  - the "RAFFLES" manning of the defences, 1630–1850 on 6 Dec;
  - stand-to at 0430 from 8 Dec;
  - Mersing township demolished and civilians evacuated in December;
  - no bombing before 31 Dec.
- **"War Plan for Defence of Left Sector Mersing"** (dec-pp.120–143). Copy 15, with appendices A–C, Amendment No.1 and the Force 'B'
  (Endau) plan. It holds every planned position, mortar and A/Tk gun site and road block, with grid refs, and the Mersing Bridge
  demolition orders (code word RAFFLES).

**Legibility.** The typescript is generally clean, and the C.2118s and returns have clear manuscript figures. The problems are:
- the sideways-bound p.3;
- overtyped figures on pp.3, 32 and 35;
- tape over part of the date column on p.28;
- the POW notes pp.36–38, which were read only from reduced images.

`transcript.md` has **12 `[?]` and 2 `[illeg]`**. A further ~10 values in `strengths.csv`/`events.csv` are flagged `[?]` (Nov
officer counts, the 21 Jan strength, the 28 Mar casualty figures).

## (a) Day-by-day summary

**Oct–Dec 1941.** The Bn is at Mersing. Its strength under WE 854 runs 800–824 ORs.
- 15 Oct: digging and wiring "in accordance with defence plan" is well advanced.
- 3 Nov – 1 Dec: an MMG exchange with 1st Manchesters.
- Exercises: Bde manning 7–8 Nov; Div exercise 18–19 Nov.
- 2 Dec: 5 offrs and 122 ORs arrive from G.B.D., taking the Bn to 912 ORs. From 13 Dec it is ~135 over the new WE of 776.
- 6 Dec: warning order RAFFLES at 1630; troops in their defensive positions by 1850.
- From 8 Dec: stand-to at 0430.
- Accidents: Sgt Robinson killed by an A/T mine on 16 Dec; Pte Horne killed by a grenade on 23 Dec.
- By the end of December civilians had been evacuated, Mersing town demolished, and there had been no bombing (dec-p95).

**1–20 Jan (Mersing).**
- Wiring and mines are thickened. On 4 Jan the dispositions are recast for a threat from the N and NW.
- 7 Jan: **Endau Force** formed under Maj A.E. Robertson (2i/c), with C Coy 2/20 (Carter), D Coy 2/19 (Vincent) and river craft
  (p9; the Endau diary has 8 Jan, p20).
- 14 Jan: ~30 Japanese seen at Rompin at 1100, and ~50 met at Pontian.
- 15 Jan: Endau Force in contact 8 mi N of the S. Endau. Bn strength 37/837.
- 16 Jan: Mersing bombed at 0907; 8 Pl sent to Bukit Sawah.
- 17/18 Jan: C Coy leaves Endau by about 0200 on 18 Jan and goes upriver to Bt. Langkap and Robertsons Wharf.
- 18 Jan 0500: the Endau–Mersing road is cratered as far as the Tenglu Br, which is blown on 19 Jan.

**21–25 Jan (the Mersing fight).**
- 21 Jan: 7 Pl (Ramsbotham) ambushes an enemy party at the **Padi Test Stn 810517**, killing 10 with 3 of its own wounded, and falls
  back to Lalang Trig 8248. Enemy moving round the flanks cross A/P minefields that do not explode (immersion) and are caught by MMG,
  mortar and artillery fire; the enemy dead are put at ~45. 1400: road block N of the bridge. 1900: No.5 Sec back S of the river
  (pp.12–13).
- **22 Jan 0500:** a rush on the Mersing Br approaches is routed; enemy dead estimated at 220. Own losses that day: 1 KIA, 1 missing
  believed killed, 2 missing, 4 wounded. Bn HQ moves to 838457 at 2000 (p13).
- 23–24 Jan: patrols and artillery. **The Mersing Br is blown at 0400 on 24 Jan (150 ft gap).**
- 25 Jan: enemy concentrating at Bukit Sawah. 1400: Bde orders withdrawal "in conformity with Westforce". 2330: the Bn embusses at
  847415.

**26–31 Jan.**
- 26 Jan 0200: Bn at the Jemaluang X-rds, 862265, in the old 2/19 positions. Bridges are blown at the 76, 73 and 72¾ Mile. C Coy
  rejoins at the 67 Mile. 1000: Bde conference on the 2/18 Nithsdale ambush.
- 27 Jan: firing from 0330 at Luo Tye Estate. 2/18 withdraws through 2/20 from 0900 to 1130. The artillery fires from 1630. At 2100
  2/20 marches to the 67 Mile and embusses: "a clean break was made".
- 28 Jan 0245: at the 29½ Mile Harbour; strength 36/781.
- 29 Jan 0830: to the outer bridgehead at Johore Bahru as the centre Bn.
- 31 Jan: orders to the island at 0500; the Causeway is crossed 0630–0800 (Version A: "0530 Bn withdrew"). By 1300 the Bn is on the
  Lim Chu Kang Rd as the right Bn of 22 Bde. Boundaries: right, the S. Kranji; with 2/18, the S. Sarimbun (excl) – 673248 – S. Kanghor
  688241. Strength **32 offrs 757 ORs** in the diary (pp.5, 19) against **32/774** in the return of the same date (p.69).

**1–8 Feb.**
- Positions as above; support from 1 bty 2/15 Fd, 1 tp "15 A/Tk", 1 pl 2/4 MG and 1 coy Dalforce. Dalforce's frontage runs from the
  S. Buloh Besar to the rubber factory in Namazie Estate.
- 3 Feb: Robertson to HQ AIF. 8 Feb: he takes command of 2/19.
- 6–7 Feb: Homer's patrol crosses the Strait and returns at about 2300 on 7 Feb.
- 8 Feb: "Intensive shelling in early evening by arty. and mortar". **No start time is given**, and the narrative does not mention
  the morning bombardment that 2/18 dates to 0700. During the evening landings are reported at Pulau Buloh, the S. Buloh Besar
  mouth, Namazie House and the W sector. **At 2200, "definite reports of enemy landings in strength in C and D Coys. areas and
  Dalforce Area".** From 2200 to 2400 C Coy is forced back, disorganised, onto Bn HQ. Lt Read is killed and Lt MacLean wounded.
  12 Pl and carriers go to the fighter-strip road (p23).

**9 Feb.**
- Overnight:
  - 0200: perimeter round Bn HQ.
  - 0315: 7 Pl comes in with Dalforce. 0345: 60 more Dalforce arrive.
  - The Chave/MacIntyre patrol finds heavy infiltration on the W flank; MacIntyre is killed.
  - 0500: D Coy recalled. 0545: heavy fire on a 2–300 yd front.
- **0700: D Coy ambushed** on its way in, with heavy casualties; it goes towards the aerodrome.
- **0730: the enemy crosses the Lim Chu Kang Rd in large numbers.** A counter-attack by 12 Pl and HQ Coy drives them back over the
  Fighter Strip Rd. Capt Lowe is killed and Lt Tipping dies of wounds (p24).
- **0915: withdrawal to Ama Keng ordered.** The IO, Lennon, is killed in an ambush, and Ama Keng is found occupied. The Bn falls back
  to Tengah aerodrome, where B Ech loses Maj Cohen and Capt Betteridge, both killed.
- A Coy holds until 1000 and then breaks up.
- **1130: Lt Col C.F. Assheton killed** leading a mixed 2/18–2/20 party near Tengah aerodrome.
- **1300: Capt Ewart and ~40 ORs report to Brig Taylor** S of Tengah.
- **Maj Merrett** (OC A Coy) reaches Bulim with A Coy remnants. He is sent with ~50 men to the left flank of 2/29 NW of the aerodrome,
  finds 2/29 withdrawing, conforms, and returns to Bulim.
- A composite 2/19–2/20 force is formed for the reserve line from the S. Kranji to the S. Jurong (p25).

**10–16 Feb.**
- 10 Feb: the **composite 19/20 Bn under Merrett** moves from Racecourse Village to the Reformatory Rd at 1700. X Bn (Boyes) has
  seven 2/20 officers. Y Bn (Robertson) raises one coy, which goes to the Holland–Ulu Pandan junction.
- Night 10/11: Merrett's force is surrounded and fights its way out. Homer is mortally wounded and **Merrett wounded**. X Bn is
  dispersed (p26).
- 11 Feb: Robertson's coy (now "2/20 Bn") is at "the Fort" with 2/4 MG on its right and Punjabis on its left. Own artillery causes
  casualties.
- 12 Feb: Gaven's coy of 60 is under 2/18. The enemy takes the 2/4 MG hill and the right-flank hill. At ~2130 the coy withdraws
  through 2/18 to the Buena Vista triangle.
- 13 Feb: Hill 90, Holland Hill Rd, with a 2/19 half coy, 100 men of the Ord Fd Park and B Coy 2 Gordons. Robertson is promoted Lt Col.
- 14 Feb: a cyclist patrol is destroyed.
- 15 Feb: two barrages; cease fire 2030.
- 16 Feb: Carter becomes 2i/c (p27).

**17 Feb – Jun (Changi).**
- 17 Feb: 24 offrs 465 ORs. 28 Feb: 30/676, with "approx Bn casualties 25 offrs 484 ORs". 2 Mar: roll of 722.
- 28 Mar casualty list: 15 offrs, 315 ORs, of whom 245 missing.
- 4 Apr "Full Casualty List": killed and missing 336, wounded 176, **total 512**.
- From March: working parties to Singapore.

## (b) Cross-checks

**Merrett ("Merritt").** The diary settles who he was.
- **Maj R.O. Merrett, NX35002**, a Major on the 2/20 officer rolls (Part D, pp.42 ff.).
- He was OC A Coy on 9 Feb (p25).
- He commanded the composite 19/20 Bn on 10 Feb and was wounded on the night of 10/11 Feb (pp.25–26).
- He was 2i/c again at Changi (p28) and signed Version B and the April notes as "Admn Comd" (pp.19, 35).
- The other diaries describe the same man and force:
  - 2/19: "Maj Merritt with ~1 pl 2/20", taking command of A Coy 2/19 and other elements on the right of 2/29 (awm52-2-19:p27, p48).
  - 2/18: "Maj Merritt with about 25 men of 2/20" joining Varley near Malayan Farms at ~1130 (awm52-2-18 transcript p.20).
- The 2/20 diary's "about 50 men" to "the left flank of 2/29" agrees with Wigmore's placing (left) and not with 2/19 App D (right).
- **`units.csv` C_MERRETT "Lt-Col Merrett (2/26 Bn)" is wrong:** he was a Major of 2/20 Bn. Boyes, not Merrett, was the 2/26 officer
  in this story; he was attached to 2/20 for the November TEWT (dec-p58) and commanded X Bn (p25).

**Assheton.** 2/20 has him KIA at 1130 near Tengah aerodrome, "leading a mixed party of 2/18 and 2/20". The 2/18 diary (pp.20–21)
gives the detail:
- At about 1200, after Japanese platoons had worked round Mosher's party at Malayan Farms 673213, Assheton with ~50 men of 2/18 and 2/20
  (Lts Simmons, 2/18, and Cornforth, 2/20) organised one coy on the high ground 200 yds SE.
- He found the force too weak to attack, sited the LMGs himself, and was killed by an LMG burst.
- The party then went ESE to Bukit Panjang.
- The two diaries agree on the place and the mixed party. 2/18's ~1200 is consistent with 2/20's 1130.

**Bombardment and landing times, 8 Feb.**
- 2/20: shelling "in early evening", with no start time; landings reported during the evening; **definite at 2200** in C/D Coy and
  Dalforce areas; C Coy back 2200–2400.
- 2/18 (p.18): intense mortar and artillery bombardment **from 0700 on 8 Feb**; first landing report reached Bn HQ ~2400; B Coy ordered
  into a perimeter at 2330.
- 2/19: enemy crossing 2030, corrected from 2230 (awm52-2-19:p24).
- JACAR (`jacar/singapore_summary`): crossing at 24:00 Tokyo = **22:30 Malaya**; 18 Div ashore 22:40, **5 Div ashore 22:50**. Army
  artillery fire for effect from 07:30 Malaya, divisional artillery 12:30–13:30.
- 2/20's sector (W of the S. Kranji, E of the S. Sarimbun) faced **the 5th Division's landing**, "both sides of the Malai[?]
  (Kranji-side) river mouth".
- 2/20's 2200 for "definite" landings is therefore 50 min **earlier** than JACAR's 5 Div touchdown. It is a recollected time, and
  "during evening reports received" precedes it. Treat 2200–2250 as the bracket. 2/20 gives no per-company landing times or places
  beyond "C and D Coy areas and Dalforce Area".
- JACAR 11 Inf 3 Coy (5 Div, Kawamura Bde) was ashore at 02:05 Tokyo = 00:35 Malaya, with no losses, in a following wave
  (`jacar/11inf_3coy_1942`). This fits 2/20's account of continued infiltration on the W flank after 0200.
- The 2/20 narrative also omits the all-day bombardment that 2/18 and JACAR record. "Intensive shelling in early evening" probably
  describes the final preparation, not its start.

**Tengah / Bulim.**
- 2/29 (awm52-2-29:p139) had "2/19 and 2/20 men passing back out of control; one party of ~50 with an officer would not hold a line".
  2/20's own account has Merrett's ~50 conforming to 2/29's withdrawal.
- JACAR: 5 Div took Tengah airfield on the evening of 9 Feb. This agrees with 2/20's loss of Ama Keng in the morning and its fall-back
  through the aerodrome.

**Mersing (S47).**
- 2/18 has the 21 Jan contact at **1135**, enemy about one coy (2/18 p.4). 2/20 gives no hour for the ambush.
- JACAR `campaign_summary_to_31jan` (0827, as cited in `../2-18Bn/README.md`): Koba Det (55 Inf) "reaches NW side of Mersing" 24 Jan. 2/20 has contact N of the river from
  21 Jan and the bridge rushed at 0500 on 22 Jan, so the Japanese arrival is 2–3 days earlier than JACAR's date. The bridge was blown at 0400 on 24 Jan (p14), not 23 Jan as the 2/18 README has it.
- Kirby's "heavy casualties in ambush 21 Jan" (perc:2613) are the enemy's (2/20: 10 + ~45; 220 on 22 Jan, both estimates).

**Strength timeline.**
- `units/strength_timeline.csv` has C_2_20AIF only at 90 on 11 Feb (wig16:610, Robertson's party). The diary agrees: Y Bn was "not more
  than one Coy".
- C_MERRETT: 200 (wig16:315) and 500 with 2/18 (wig16:68) on 10 Feb. The diary gives no total for the composite 19/20 Bn.

## (c) Casualties

| source | figures | page |
|---|---|---|
| 28 Feb notes | ~25 offrs, 484 ORs | p28 |
| 28 Mar list | 15 offrs, 315 ORs | p32 |
| 4 Apr list | killed and missing 336, wounded 176, total 512 | p33 |

- The diary names **officers killed on 8–15 Feb** as Read, MacIntyre, Lowe, Tipping (DOW), Lennon, Cohen, Betteridge, Assheton, Porter
  (believed), Chave (believed), Homer (DOW) and O'Keefe (DOW): 12, against Wigmore's 7 for 9 Feb (wig15:369).
- From 31 Jan (32/774 by return) to 17 Feb (24/465), the drop is 8 offrs and ~309 ORs. Men who rejoined later (28 Feb: 30/676) show
  that ~210 of the "missing" came back within two weeks. This bears on R-DISP-1.

## (d) Endau Force

- C Coy 2/20 with D Coy 2/19, and RN/customs craft. First contact at Pontian on 14 Jan.
- 15 Jan: 16 Pl delaying action. 16 Jan: a flank landing at the S. Anak Endau; enemy dead estimated at 20.
- 16–17 Jan: heavy air attack. HMS Kelana was "heavily attacked".
- Withdrawal:
  - Endau evacuated by road by 0030 on 18 Jan; the last troops left at 0200.
  - To Bt. Langkap by river on 18 Jan.
  - To Robertsons Wharf on 19–20 Jan.
  - Along the Kahang Rd (110–123 M.P.) on 20–25 Jan.
  - Rejoined the Bn on 26 Jan.

## Open points

- 8 Feb **company-by-company landing times and places are not in the diary**. It gives only 2200 "C and D Coys and Dalforce"; there
  are no grid refs for the island positions. A ~1:25,000 overlay of 1 Feb dispositions would need the 22 Bde file or Wigmore's map.
- "15 A/Tk Regt" (p23) is not an Australian unit. It is probably a typing error for a troop of 2/4 A-Tk (its batteries were 13–16), or
  the British 85 A/Tk; unresolved.
- The Endau diary's "87 M.P." on 26 Jan is probably 67 (main diary p15).
- POW-note pages 36–38 were read only from reduced images. The 30 Apr in-camp figures are overtyped and unread.
- The war plan (dec-pp.120–143) has not been transcribed verbatim. It gives grid refs for every planned post, and the page attribution
  of rows within dec-pp.120–126 is approximate.
- The Oct–Dec Routine Orders, the training syllabi and App 'C' ammunition scales were page-mapped only.
