# HQ 8th Australian Division, General Staff branch (HQ AIF Malaya / Westforce / Western Area), war diary Jan–Feb 1942 (AWM52 1/5/17/4) and notes and reports on the campaign (AWM52 1/5/17/5)

Source:
- **AWM52 1/5/17/4**, AWM file 4470536, 79 pp: the Jan–Feb 1942 war diary and its appendices. It is at
  `cache/uploads/awm52/HQ8DivGS/4470536.PDF` (git-ignored). Cite as `awm52-8divgs:pNN`.
- **AWM52 1/5/17/5**, AWM file 4470537, 127 pp: "Notes and reports on the Malayan campaign". It is at
  `cache/uploads/awm52/HQ8DivGS/4470537.PDF` (git-ignored). Cite as `awm52-8divgs:notes-pNN`.

Both files are bitonal or greyscale photocopy scans. The pages were rendered with `pdftoppm` at 200 dpi greyscale and given a light
Gaussian blur (0.7 px) to close the gaps in the dithered type. They were then read visually from half-page strips. No OCR was used.
Page numbers are PDF pages. Times are Malayan local time (GMT+7:30), 24 h. Japanese sources in this repo use Tokyo time, which is
Malaya + 1:30.

## Files

| File | Content |
|---|---|
| `page_map.csv` | all 79 + 127 pages (the second file's rows are `notes-pNN`): kind, date range, note ending with legibility |
| `transcript.md` | 1–13 Jan one line per day (pp.2–5), including the Westforce O.O. No 1 gist; 14–31 Jan verbatim (pp.5–13); 1–15 Feb "Rough War Diary" verbatim (pp.14–56); App A Westforce composition; App B (53 Bde, 20–22 Jan) and App C (withdrawal to the island) verbatim; App D and the Jessup statement summarised; covering minute (p.57) |
| `events.csv` | 73 rows: orders, HQ moves, landings, withdrawals, demolitions, losses, command changes (date, time, place, type, detail, quantities, page, conf) |
| `strengths.csv` | 12 rows: RAA gun states 3 and 6 Feb, Pasir Laba armament, 2/15 Fd Regt gun losses 9 Feb, Dalforce, X Bn, AASC HQ-defence party, Anderson's Muar party. The house header is kept: `battery` holds the unit; guns other than 2-pdr and 75 mm are in `notes` |
| `itinerary.csv` | 11 rows: Div / Westforce HQ moves, 10 Jan – 11 Feb |
| `lessons.md` | file 4470537: one section per report, with author, date, subject, verbatim quantified extracts, page cites, and rule-ledger links |
| `STANDS_NOTES.md` | proposed changes to `analysis/stands/stands.csv` and `units/strength_manual.csv` (not applied) |

There is no `engagements.csv`. A divisional GS log records no gun-level engagements of its own, and the tank and A/T actions it mentions
(Gemas 15 Jan, Bt Panjang 10 Feb) are second-hand reports. Those belong to the unit files.

## What the file contains

**4470536 (war diary).**
- p.1: cover.
- pp.2–13: January typescript on C.2118 ("HQ AIF MALAYA, WAR DIARY").
- pp.14–56: February "Rough War Diary - Feb 1-15", "All times approximate".
  - Manuscript in two hands, plus a faded typescript for 4–8 Feb.
  - It is interleaved with 15 leaves of an unrelated Gordon Highlanders name register.
- p.57: covering minute of 7 Jun 42 by the Col GS AIF.
- pp.58–68: appendices A–D and a statement by Capt Jessup.
- pp.69–74: illegible or duplicate pages.
- pp.75–79: maps and miscellany. See `page_map.csv`.

**The diary is a reconstruction, not a contemporary log.** The covering minute (p.57) says the original was burnt at Tanglin Barracks
on 15 Feb. The January log was "compiled from memory", and the wording of orders differs from the originals. The February log is headed
"All times approximate". Its 10 Feb 1500 entry has a struck-out criticism of the GOC ("~~without consultation of G.S.O. I~~"). Together
with the third-person GSO1 viewpoint of App B and C, this points to the GSO1 (Col J.H. Thyer) or his staff writing it after the
capitulation. **Times are reconstructions.** One example: the 14 Jan 1130 "2/30 bn heavily engaged" entry is about five hours before
the Gemencheh ambush (2/30 diary ~16:20).

**4470537 (notes and reports).**
- Changi lectures and syndicate treatises, Oct–Nov 1942, from the HQ 22/27 Mixed Bde Gp officers' course (instructions notes-p105–106).
  - Galleghan's lessons lecture (notes-p3–5) and Hunt's artillery notes (notes-p6–8).
  - Directing-staff comments (notes-p9–12; the first form is dated 24 Feb 43 and may belong to a later course).
  - Kappe's "Notes on operations in Malaya" (notes-p96–104; carbon notes-p15–22).
  - Syndicate treatises on infantry (notes-p24–31, 43–75), mortars (notes-p32–42, 114–116), artillery troop (notes-p76–81),
    signals (notes-p82–84), carriers (notes-p85–89), suggestions (notes-p91–93), MMG (notes-p108–113), battalion transport
    (notes-p117–121), RAE (notes-p122–124) and pioneers (notes-p125–127, 107). All were read in full and extracted in `lessons.md`
    (sections 3, 6a and 10–23 were added in a second pass).
  - "Japanese Army" notes (notes-p94–95).
- Pay Office note (notes-p23); POW diet list (notes-p90).
- AA&QMG covering letter, 5 Mar 1946 (notes-p2).

**Legibility.**
- January typescript: fair; about 95% read.
- February manuscript: good.
- 4–8 Feb typescript: poor to fair, very faded.
- Appendices: fair. pp.69–70 are illegible.
- `transcript.md` has **93 `[?]` and 46 `[illeg]`**, excluding the conventions line. The `[illeg]` cluster in the 21 Jan remarks
  (5 lines) and the faded 4–8 Feb pages.
- In 4470537, the typescripts and clear manuscripts read well. The DS comments (notes-p9–12), the "Lessons learned" syndicate
  (notes-p43–50) and the pioneer report (notes-p125–127) are poor; the signals typescript p.1 (notes-p82) is a near-blank carbon.
  Most syndicate signatures and name strips are only partly legible.
- `lessons.md` has 67 `[?]` and 19 `[illeg]`, most of them in author names.

## (a) Day-by-day summary

- **1–9 Jan** (p.2–4): HQ AIF at Johore Bahru, with 22 and 27 Bdes on the east coast.
  - 6 Jan: 2/30 on 1½ h notice for Tampin.
  - 8 Jan 1430: 27 Bde Gp warned for Segamat.
  - 9 Jan: Malaya Comd orders AIF to hold Gemas–Muar with 9 Ind Div and 45 Ind Bde.
- **10–13 Jan**: Adv HQ at Yong Peng (1300 10 Jan).
  - Westforce O.O. No 1 (2350 10 Jan): deny Gemas–S. Muar–Muar. Dalforce (30 European police) formed 11 Jan.
  - Adv HQ at Labis 1150 13 Jan.
- **14–15 Jan** (Gemas):
  - 1130 14 Jan: 2/30 "heavily engaged" (time doubtful).
  - 0400 15 Jan: Gemas bridge blown. 1100: tanks over the bridge, "six tanks destroyed by 2/30".
- **16–19 Jan** (Muar):
  - 0600 17 Jan: Muar lost. 0700: GOC sends 2/29 to retake it and 2/19 to follow.
  - 1745 18 Jan: 9 Div and 27 Bde withdraw to the S. Segamat.
  - 1500 19 Jan: 45 Bde staff casualties; Anderson commanding; "MUAR force". 1600: ordered back to Yong Peng.
- **20–22 Jan**:
  - 1000 20 Jan: Muar Force cut off at the Parit Sulong bridge.
  - 1100 21 Jan: 53 Bde under Westforce. Its Bt Payong attack ran 1400 → 1700 → first light → 0800 22 Jan, and was dive-bombed
    at 0740 (App B).
  - 1000 22 Jan: GOC orders Muar Force in clear to destroy equipment and scatter. 2200: Anderson arrives with 80 men.
- **23–29 Jan**:
  - Rengam 22 Jan, then 22 MP Kulai 25 Jan.
  - 2000 25 Jan: S. Sembrong bridge blown under fire.
  - 2100 26 Jan: the Gordons withdrew without orders.
  - 28 Jan: 22 Ind Bde lost and Barstow missing. 1830: 2/30 bayonet counter-attack and the "gas" (yellow powder).
  - 0820 29 Jan: all withdrawal times advanced 24 h.
- **30–31 Jan**: HQ at Jurong Rd 753158 (1800 30 Jan). The last AIF crossed the Causeway at about 0500–0530 31 Jan. HQ Western Area
  formed (8 Aus Div + 44 Ind Bde).
- **1–7 Feb**: island defence.
  - Dalforce ~3000.
  - "Aggressive defence"; ammunition limits of 25pr 13[?] rpg/day.
  - RAA states 3 Feb (2/10 Fd 24×25pr + 6×4.5H; 2/15 16×25pr + 4×18pr + 10×4.5H; 4 A/Tk 30×2pr, 12[?]×75 mm, 4 Breda).
  - Res Bn formed 3 Feb. Tengah evacuated by the RAF 4 Feb. Oakes appointed to 2/26 on 7 Feb.
- **8–9 Feb**:
  - Landings reported 2240 on the 2/19 front ("NOT thought to be serious").
  - 2350: 2/29 to Tengah. 0930 9 Feb: GOC orders a 2/29 counter-attack; by 1300 it "had not counter attacked".
  - 1100: 2/15 Fd lost 4×25pr, 3×18pr, 1×4.5H.
  - 1400: 22 Bde to deny Bulim to 0600, then a line 707196–705167.
  - 1430: GOC refuses the 44/22 Bde Jurong-line plan. 1500: GSO1 tells RAA to plan for it anyway. 1600: GOC, back from Malaya
    Comd, orders the Jurong–Kranji line occupied.
  - 1900: HQ to Holland Rd. 2100: landings at the Causeway and Kranji.
- **10 Feb**:
  - 0700: 27 Bde "had withdrawn". 0800: final-perimeter O.O. "NOT to be acted on".
  - 1300: 22 Bde found executing it and halted.
  - 1500: GOC's three-brigade counter-attack through the GSO II, "no recces ... Orders were issued piecemeal". 27 Bde and
    2/10 Fd go to 11 Div.
  - 1600: X Bn (600) formed.
  - 2200: tanks through Bt Panjang going south; 12 Bde attack not made; 2/29 "disintegrated".
- **11 Feb**:
  - HQ RAA and 22 Bde HQ surrounded. HQ to Tanglin Bks 0900.
  - 0945: Dawkins (GSO2) killed; surrender ultimatum dropped. 1030: 2/26 down the pipeline to the Racecourse.
- **12–15 Feb**:
  - 12 Feb: the Tanglin perimeter; Varley to 22 Bde.
  - 13 Feb: 180 AASC for HQ defence; water cut. Varley's withdrawal to Bueno Vista approved over Percival's objection.
  - 14 Feb: fire restricted to the AIF front.
  - 15 Feb: truce 1100, cease fire 2030.

## (b) Cross-checks

**Kranji withdrawal, 9/10 Feb (S36).**
- HQ27Bde log (`../HQ27Bde/README.md`):
  - 11:00: request.
  - 14:00: conditional authority.
  - 16:00: sanctioned "in event of any threat to left flank".
  - 22:30: "final permission" from "Force HQ", with Force HQ to notify 11 Ind Div. 23:00: "11 Ind Div notified".
- 2/26 Bn: an order at 24:00. Oakes changed the line at ~03:00.
- **This HQ log records none of it.** Its only 27 Bde entries on 9/10 Feb are:
  - 2100 9 Feb: landings at the Causeway and Kranji (p.42);
  - 0700 10 Feb: 27 Bde "had withdrawn", with 2/30 astride the Mandai Rd at 738236 and the 2/26 line struck through (p.44);
  - 0800/0930: 2/26 held until the Causeway petrol dump was blown at 0930 (p.44);
  - 1500: 27 Bde ordered back to the Causeway area under 11 Div (p.46).
- So the Div log neither confirms nor contradicts the Bde's 22:30 permission. Its silence fits a log reconstructed after the
  10 Feb 0730 loss of "All records".
- The 1400 9 Feb blowing of the Kranji ammunition dump was ordered by Malaya Comd. At 0300 it had not been blown and the site was in
  enemy hands (p.38; p.44). This fits the Bde's "subject to demolition" conditions.
- Oakes: appointed to 2/26 at 1130 7 Feb (p.28). Compare Bde (took over 08:30 8 Feb) and 2/26 (07:45 9 Feb). 7 Feb is the
  appointment, and the take-over followed.

**Jurong line, 9–10 Feb (S35/S37).**
- HQ log:
  - 1400 9 Feb: the order to deny Bulim to 0600 then form a line with 12 Bde 707196–705167.
  - 1430: GOC refused the BM 22 Bde / 44 Bde concerted plan.
  - 1500: the GSO1 on his own initiative warned RAA.
  - 1600: the order (p.38–40).
- The HQ22Bde log (`../HQ22Bde/README.md`) has the Div order **arriving at 0001 10 Feb**, about 10 h after issue (R-C2-1).
  - Its Reformatory Rd perimeter order at ~0900 was "not for immediate execution" per Div at 1030. HQ log: final-perimeter O.O.
    0800 "NOT to be acted on"; 22 Bde halted 1300.
  - The three-phase counter-attack is 1530 in 22 Bde against 1500 in this log. Its cancellation and replacement by the Jurong Trig
    line at 1600 matches the HQ log's 1600 "22 Bde to 733153–732140".
- The HQ log also shows the line was planned from 3 Feb (Wyett and Frazer recce p.23; RAA recce 5 Feb, "already reconnoitred by the
  inf", p.27). That supports the stands' "prepared; partly reconnoitred".
- The phase-line wording is inconsistent. "22 Bde left, 6/15 centre, (27) Bde right" with "See note III ?" (p.46) conflicts with
  "Right Paris" in the same entry.

**Other diaries.**
- 2/29 Bn: 2/29 to Tengah 2350 8 Feb (here p.32; 2/29 in position 07:15 9 Feb). The 0930 counter-attack order (here, by phone to
  Taylor) against 2/29's "ordered 08:45, cancelled 12:10". The HQ log's 1300 "had not counter attacked" fits.
- 2/29 "disintegrated" 10 Feb 2200 (p.48). 2/29 diary: withdrew 22:30 with 12 Bde consent; B Coy lost.
- 2/30 Bn: Gemas tanks "six destroyed" (here p.6) fits the 2/30 and 2/4 A/Tk accounts; this is second-hand.
- X Bn: **600** here (p.46) against 22 Bde "approx 550" fit men and 450 in the companies (strength_manual) and Wigmore ~200. It is
  probably the planned figure.
- Dalforce: **~3000** (p.14) against `units.csv` "initial 2,000 planned".
- HQ22Bde: Taylor's 2 Feb request for Fd Regts "under comd" was refused by the GOC (p.19). Compare Galleghan's lesson that attached
  arms must be "under comd and NOT in support" (notes-p5) and Hunt's complaint about infantry commanders who "comd guns down to the
  last wheel" (notes-p7).

**JACAR** (`sources/jacar/singapore_summary/events.csv`; Tokyo − 1:30).
- 8 Feb: J landings 22:40/22:50 Malaya. The HQ log's 2240 report says "at about 2130", earlier than J, which is probably a
  reconstruction error. Use J or 2/19 times.
- 9 Feb: Guards landing W of the Causeway 20:15 against the HQ log's 2100 report.
- 10 Feb: 5 Div head south of Bukit Panjang at 21:30 against the HQ log's 2200 "tanks through Bt Panjang going south". These agree.
- 11 Feb: the surrender summons by air in the morning against the HQ log's 0945. These agree.
- 18 Div (10 Feb 11:30) claims ~2,000 enemy defeated E of Tesiga[?]. The HQ log has no attack on the Jurong line that morning, only
  withdrawals (S37 alt_ja already records this).
- 25army/: no entries conflict with the HQ moves. Not used further.

**Strength timeline.**
- C_ASRB 440 (Kirby); this log has Saggers commanding from 7 Feb.
- C_XBN 450/200; this log has 600.
- No 2/15 or 2/10 Fd gun states were in `units/` before this file. See STANDS_NOTES.

## (c) Command-and-control evidence (for R-C2-1 / R-C2-2)

- Orders by phone and liaison officer failed as lines were cut. 8 Feb 2240: "line comms out, W/T ineffective".
- The Div order of 1400 9 Feb reached 22 Bde at 0001 10 Feb.
- The final-perimeter O.O. was misread as executive within 5 h.
- On 10 Feb the counter-attack orders "were issued piecemeal" with "no recces".
- Five commanders changed in 7 days:
  - CRA to hospital, 6 Feb;
  - 2/19, 2/26 and the Res Bn, 7 Feb;
  - Taylor relieved[?] and Wyett made GSO II, 12 Feb.
- GSO2 Dawkins was killed on 11 Feb.

## (d) Notes and reports (4470537)

See `lessons.md`. The most model-relevant claims are:
- Japanese repair of six 60-ft road gaps within 6 h (notes-p122; R-BRG-1).
- The 2-pdr and the 25-pdr AP/HE "practical certainty" against Japanese tanks (notes-p101; R-CBT-2).
- The Japanese 4" mortar out-ranges the 3" (about 4,000 vs 1,500–1,600 yd; notes-p32, notes-p46, notes-p114; Gordon's "5[?],000" at
  notes-p115 is an overtyped digit).
- Japanese 3-ton lorries carried up to 60 men with bicycles (notes-p57), or 80 on short hauls by report (notes-p118); the Japanese
  cut the road 1–2 mi behind the point of contact (notes-p43).
- Two MMG platoons held section posts at the Singapore landing from 2130 to 0230 without being overrun (notes-p111; R-MG-1).
- Japanese artillery weak but mobile and air-spotted (notes-p77–79).
- Pay records of 819 killed and 2,215 missing (notes-p23; R-DISP-1).

## Open points

1. Who wrote the February log, and when? The GSO1 is the likely author. The hand could be compared with Thyer's 1942 report (AWM 54).
2. Why do the 27 Bde exchanges of 9 Feb (11:00–23:00) have no trace here? Either they were lost with the records at Holland Rd, or the
   "Force HQ" the Bde spoke to was not this staff. Check the 2/26 24:00 order against 11 Ind Div records.
3. The 14 Jan 1130 and 8 Feb 2240/"2130" times are early against unit and Japanese sources. Do not use the HQ log for start times.
4. The p.46 phase-line wording (Paris right / "(27) Bde right", "See note III ?") is unresolved.
5. The 2 Feb ammunition limits for 25pr and 4.5 How (13[?], 39[?] rpg) need a re-read at higher resolution.
6. **Resolved (Dec 2026).** The syndicate treatises (notes-p24–93, 107–121, 125–127) are now read and extracted in `lessons.md`.
   Truck lift: 60 men with bicycles per 3-ton truck (notes-p57) and 80 men per 3-ton GS for short hauls, "from reports only"
   (notes-p118); the first pass's "30-cwt 80" was a misreading. Mortar ranges: J 2" ~700 yd, J 4" ~4000 yd, British 2" 475 yd,
   British 3" 1500 yd (notes-p32); 3" max 1600 yd (notes-p114). The Gordon 4" figure (notes-p115) stays "[3, 5 or 8],000": the digit
   is overtyped. Still open: the DS comments (notes-p9–12) are dated 24 Feb 43, so their link to the Oct 42 syndicates is unproven.
7. Unit ids not in `units/units.csv`: Pasir Laba fort battery; No 2 Coy AASC; 2/3 Reserve MT Coy. 6/15 Ind Bde = `C_6_15BDE`;
   Res Bn = `C_ASRB`; Tomforce = `C_TOM`.
