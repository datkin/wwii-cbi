# 2/10th Field Regiment RAA, war diary, Jan–Feb 1942 (AWM52 4/2/10/7), with Nov–Dec 1941 (AWM52 4/2/10/6)

Source: AWM2019.366.524, 78 pp, `cache/uploads/awm52/2-10FdRegt/AWM2019.366.524.pdf` (git-ignored), cited `awm52-2-10fd:pNN`;
and AWM2019.366.523, 118 pp (Nov–Dec 1941), same folder, cited `awm52-2-10fd:dec-pNN`. The unit is "2/10 Fd. Regt. RAA. AIF.",
the field regiment of 22 Aus Bde. Its batteries were **19, 20 and 60 Btys** (60 Bty was "X Fd Bty" until 20 Dec 41, dec-p53), with troops
A, B (19), C, D (20), E, F (60) and, from 3 Feb, **G Tp (6 x 4.5-in how)**. It had 8 x 18-pr (19 Bty) and 16 x 4.5-in how (20 and 60 Btys)
until **9–12 Jan 42, when it received 24 x 25-pr** (p.2). Page numbers are PDF pages. Times are Malayan (GMT+7:30). Japanese sources in this repo
use Tokyo time, which is Malaya + 1:30.

## Files

| File | Content |
|---|---|
| `page_map.csv` | all 78 pages of the Jan–Feb file and all 118 of the Nov–Dec file (`dec-` prefix): kind, date, note with legibility |
| `transcript.md` | Jan and Feb typescripts in full (pp.2–38); the second account of 8–10 Feb (pp.42–48); the position lists (pp.40, 50, 52, 57, 59, 61); the 60 Bty contemporary Jan log (pp.54–56); the fire-plan papers and barrage traces (pp.63–69) described with all figures; Dec 41 RHQ diary one line per day; the 23 Dec ammunition table; the Nov–Dec weekly returns |
| `fire_tasks.csv` | 88 rows: every fire task the diary records, from the Dec registrations to the last area targets of 15 Feb. Header as briefed |
| `events.csv` | 62 rows: readiness, equipment changes, ammunition states and limits, casualties, guns and vehicles lost, command changes |
| `itinerary.csv` | 40 rows: battery, troop and RHQ moves with grid refs (house header) |
| `strengths.csv` | weekly returns Nov–Dec 41 (officers, ORs) and gun counts by date. **The house header is extended** with `guns_25pdr`, `guns_45how` and `guns_18pdr`; `guns_2pdr` and `guns_75mm` are kept and left empty |
| `STANDS_NOTES.md` | proposals for `analysis/stands/stands.csv` (not applied) |

No `engagements.csv`: the regiment fought no tank or direct-fire engagements. Its fire is in `fire_tasks.csv`.

## What the file contains

- **pp.2–14 (rectos), Jan typescript**, 7 sheets, 1–31 Jan, signed by Maj D.R. Kerr (A/Comd) and Lt S.H.W. Shand (Adjt), **dated 29 Mar 42**:
  a **reconstruction** written at Changi. **pp.16–38, Feb typescript**, "Page 1"–"Page 12", 1–15 Feb, signed by the same two, undated. It has
  pencil queries in the margin ("?", "NO", "where? did what?"). The odd versos are blank Naval Message pads.
- **pp.42–48, a second account of 8–10 Feb**, typed on the backs of Admiralty Telegram forms and marked "4". It is fuller, battery by battery,
  and ends "(Hence as per diary)". It gives the 2/26 and 2/30 company dispositions with grid refs (p.42).
- **pp.40, 57, 59, 61: Capt J.J. Rowell's position tables**, 9–15 Feb, for RHQ, B Ech and each battery: grid refs, times, and whether
  the battery fired. **pp.50/52: dispositions at 0001 1 Feb and 2000 8 Feb.**
- **pp.54–56: the 60 Bty A.F. C.2118 for Jan 42**, in ink, signed Lt R.A. Bate. **This is the only contemporary log of the fighting** in the file.
- **pp.63–69: fire-plan papers** in pencil: DF tasks C, D and Y for the Causeway, and the **barrage traces for Nithsdale** (31-minute programme,
  lines a–i and a–g, yard co-ordinates, rates and ammunition HE 119). **p.71:** 60 Bty gun positions and OPs at Jemaluang (tracing, not plotted).
- **pp.72–78:** an AWM note and the Changi nominal roll (faint pencil; not transcribed).
- **Nov–Dec file:** RHQ C.2118 for Nov (dec-p2–11, page-mapped only) and **Dec (dec-p45–58, one line per day)**; 60 (X) Bty C.2118 Dec (dec-p60–63,
  page-mapped only); weekly returns W.3008/W.3009 (dec-p27–40, 74–86); Op Instr No.1 of 4 Dec, routine orders, messages and DF tables (not transcribed).

Legibility: the Jan typescript is clean. The Feb typescript has a faint ribbon but reads with confidence except for some grid refs. The pencil
marginalia are partly illegible. The manuscript is good. The transcript has **53 `[?]` and 10 `[illeg]` marks**, mostly in grid refs, names
and the pencil margin notes.

## (a) Day-by-day summary

- **Dec 41 (contemporary).** Seaview 1 Dec, Raffles 1810 6 Dec. Guns laid on zero lines by 0010 7 Dec, D Tp ready for CDF at 0140 (dec-p46).
  Walsh took command 7 Dec. Registration shoots 10–22 Dec (19 Bty to sea from 1600 10 Dec, 40 rds on 18 Dec; X Bty 22 rds 19 Dec; D Tp 20 rds 21 Dec).
  On 24 Dec Lt Schwenke's beach post was given **Verey-light DF calls** (red, red+green, red+white; dec-p55-56). 23 Dec stocks: 12,446 rds all natures (dec-p55).
- **1–20 Jan.** Bombing from 12 Jan. **25-pdrs issued 9 Jan (60 Bty), 10–11 Jan (20 Bty), 12 Jan (19 Bty)**, calibrated on issue (p.2).
  2/19 Bn left 60 Bty at Jemaluang on 17 Jan, the Norfolks on 19 Jan; the gunners manned infantry posts (p.54).
- **21–26 Jan, Mersing (S47).** First contact 1100 21 Jan. A Tp covered the 2/20 outpost platoon back at ~1215. B Tp (Lt Schulte, Gibbett Hill)
  claimed 50% casualties on a platoon at 1300. Two MGs and the Lalang Hill OP were also hit (claims). Harassing fire every night (pp.4–6).
  Guns were never spotted from the air; fire paused while aircraft were overhead (p.6). 20 Bty went to Nithsdale on 23 Jan and silenced mortars
  on 24–25 Jan. 19 Bty withdrew to Mawai on 24 Jan (pp.6–8).
- **27 Jan, Nithsdale (S31).** The **prepared barrage was called at 0310** through FOO Lt Hardie (60 Bty log: "Blitz Fire" from Hill 167). About
  **900 rds by 20 and 60 Btys**, and the southern half again after first light (60 Bty "opened fire" 0630). Withdrawal ordered 1100. "All amn. that could
  not be carried on wheels was fired". The regiment was clear of Jemaluang by 2135 with no losses (pp.10, 55).
- **28–31 Jan.** Walsh evacuated sick; Kerr A/CO (p.12). First death on 29 Jan (Gnr Thompson, bombing at Johore Bahru). Kerr ran the Causeway
  bridgehead fire plan with 88 Fd Regt also under command. **No fire was needed**; the Causeway was blown 0800 31 Jan (pp.12–14).
- **1–7 Feb, island.** 20 and 60 Btys supported 27 Aus Bde (2/26 and 2/30). 19 Bty went to the SW sector (44 Ind Bde, under 5 Fd Regt from 6 Feb).
  DF tasks 1–4 were set, with a **call by phone or 4 red Verey lights** (p.16). **2 Feb: Malaya Command ration of 12 rpg (25-pr) and 28 rpg (4.5 how)**,
  "far too low" (p.18). On 3 Feb G Tp formed with 6 x 4.5 how. On 7 Feb a CDF call by B Coy 2/26 was seen and answered at once (p.20).
- **8 Feb (S34 is on 22 Bde's front).** Lines broke "every 10 yards"; W/T failed (pp.20–22). 60 Bty did CB on Johore Bahru. 19 Bty's roving section
  fired ~30 rpg opposite S. Skudai. ~500 rds in the day and night (p.42). The landing on 22 Bde was reported ~2300.
- **9 Feb.** 0100: 60 Bty fired 300–400 rds on S. Skudai. **Morning: 20 and 60 Btys "search and sweep" N of the 26 and W of the 70 grid
  lines, ~800 rds each** (pp.22, 44). 1200: 20 Bty HQ dive-bombed; Maj Bucknell lost an arm (p.22). **19 Bty abandoned 2 A Tp guns and 2 tractors**,
  bogged in a daylight withdrawal (p.24). 1600: E and F Tps fired ~400 rds on MLCs from S. Skudai (p.46).
  **~2100, Kranji (S36): the 2/26 CDF Verey lights were not seen** by the gun sentries or by either FOO. The first response was G Tp just after 2100,
  ordered by the LO with 2/30. DRs carried the CDF orders to 20 and 60 Btys (pp.24–26, 46).
- **10 Feb.** G Tp fired continuously from 0200 and was **out of 4.5-in ammunition by 0300, none obtainable**; it withdrew at 0430 (pp.26, 46).
  Withdrawal 0600–0800 to Thomson Rd; **one F Tp gun overturned and was abandoned** (pp.28, 48). By afternoon the regiment was redeployed astride Bukit Timah Rd.
  The 2230 counter-attack conference at Nee Soon was 10 miles away (p.28).
- **11–12 Feb (S41).** The 11 Ind Div attack did not involve 27 Bde (the battalion HQs were never found), and the regiment was released (p.30).
  ~2200 11 Feb: a standing DF in front of 22 Bde (8 bursts of 3 rds per hour). **0900 12 Feb: "at least 100 rounds per 25 pr. (2100 rds)" on Bukit Timah village** (p.32).
- **13–15 Feb.** AIF perimeter at Tanglin. Fire was restricted to identified targets. From 14 Feb ammunition was drawn from BOD in the regiment's own
  vehicles. No firing after 1130 15 Feb. Cease fire 2030 (pp.34–36).

## (b) Cross-checks

- **Nithsdale (S31).** HQ 22 Bde: box ambush sprung 0300, "900 rds 0300–0400; 2500 rds in the operation to 1900" (`../HQ22Bde`, pp.80–81). 2/18: arty
  and mortar fire 0315–0415 (`../2-18Bn`, p.8). This diary: called 0310, ~900 rds, southern half repeated after first light. **All three agree on ~900
  rds for the barrage.** The traces (pp.67–69) give a 31-minute programme. At the drill rates (Normal 3, Slow 2, V Slow 1 rpm; my assumption, the traces give no rpm)
  that is roughly 200–260 rds a battery per run. Two batteries firing it once, plus the repeat, is consistent with ~900.
- **Mersing (S47).** HQ 22 Bde credits the artillery with knocking out the Lalang Hill OP and a mountain battery on 22 Jan (`../HQ22Bde` pp.72-73).
  This diary has the Lalang Hill OP on 21 Jan (19 Bty) and mortars silenced 24–25 Jan (20 Bty). It does not mention a mountain battery.
- **Kranji (S36).** 2/26: "SOS fired but no artillery DF ... 2/30's battery fired a few rounds" (`../2-26Bn`, pp.160, 176). 2/30: 25-pdr troops out of
  communication; 4.5-in hows ~40 rpg at 2300 and 4–5 rpg left at the withdrawal (`../2-30Bn`, pp.24–25). **This diary agrees: the 25-pdrs got
  their orders by DR, and only G Tp (4.5 how, linked by line to the 2/30 LO) fired at once.** It disagrees with 2/30 on G Tp's ammunition (all gone by
  0300 here, 4–5 rpg left at the withdrawal in 2/30's account). The claim of "approx 30 M.L.C or sampans ... sunk" comes from Brig Maxwell, second-hand (p.26).
- **JACAR.** The Guards landed 21:45 Tokyo = **20:15 Malaya** on 9 Feb (jacar:C14110761400@0954). The diary's first DF ("shortly after 2100", from the
  LO's report "at 2100" that 26 Bn had called) is **45 min or more after the J landing time**. JACAR also records the oil fire and "boats allotted had not
  arrived" (@0955), and that 18 Div had only one mountain artillery bn ashore on 11 Feb (@0961). The latter fits the diary's light casualties on 11–12 Feb.
- **2/15 Fd Regt (S34).** The diary says 2/10 laid ~8 mi of cable for 2/15 Fd Regt in 22 Bde's area (p.24), and that 2/15 took over Dairy Farm on 9 Feb.
  It has nothing first-hand on 22 Bde's red-flare calls: the regiment was not on that front.
- **88 and 135 Fd Regts.** 88 Fd Regt was under Kerr for the Causeway plan (30 Jan, p.12). 135 Fd Regt (on the right at Nee Soon) agreed mutual support
  on 4 Feb and fired on the Causeway at 2/10's request before dawn 10 Feb (pp.18, 26, 48).

## (c) Fire control and the red-flare question

- **The DF call system (p.16):** phone, or **4 red Verey lights** fired by a company commander. On 7 Feb it worked: the signal was seen by the FOO at the
  Causeway OP, both batteries responded at once, and fire was stopped when no landing followed (p.20). The Japanese used that night to "test strength of defences".
- **On 9 Feb it failed.** "Special sentries were posted by 20 and 60 Btys both at gun positions and on HQ of 30 Bn" but the 2/26 lights "could not be seen by
  them". The FOO with 2/30 "had NOT seen any verey lights fired" (pp.24–26). The FOOs had lost their lines and were recalled. Fire came from: (1) G Tp
  on the LO's order, ~2100 (the only troop with an intact line, p.46); (2) 20 Bty D Tp and 60 Bty E and F Tps on DR orders from RHQ; (3) 20 Bty C Tp only
  at ~0100–0200 10 Feb (pp.46, 59).
- **Why the lines failed:** breaks "an average of one break every 10 yards" (p.20); the forward Sig Centre destroyed; no cable from Malaya Command or
  8 Div Sigs (p.24); RHQ 4–5 miles from the battalion HQs; W/T forbidden by the battalions, then tried and failed (p.22). Orders went by 6 motor cycles.
- This is direct evidence for **R-C2-1**: with the lines cut the planned DF came late, by runner, and only one troop with a surviving line answered promptly.

## (d) Stand-table implications

See `STANDS_NOTES.md` (proposals only; `analysis/stands/stands.csv` was not edited). In short: S31 gets the barrage figures and call time.
S36 gets the artillery response timeline, G Tp's ammunition failure, and the 3 guns lost. S47 gets the 25-pdr arrival and the Mersing fire tasks.
S41 gets the 2,100-round shoot. S34 gets only the 9 Feb search-and-sweep (~1,600 rds) into its area. S35 and S37 get the 19 Bty gun losses.

## (e) Ammunition, gun losses and wear

| Phase | Expenditure recorded | Ammunition state / supply | Guns lost |
|---|---|---|---|
| Dec 41 (registration) | 40 + 22 + 20 + 7 rds registration, 22 shrapnel open sights, "a few" others (dec-p48-57) | 23 Dec: 12,446 rds all natures (19 Bty 6,338; 20 Bty 3,922; 60 Bty 2,186); 26 Dec 1,104 rds moved from 60 to 20 Bty (dec-p55-57) | 0 (1 x 18-pr recuperator u/s 10 Dec) |
| 9–12 Jan re-equipment | calibration shoots | 18-pr and 4.5 how ammunition returned to VRP with the guns (p.2) | exchange: 24 x 25-pr in |
| Mersing 21–26 Jan | not stated; observed fire and nightly harassing | – | 0 |
| Nithsdale 27 Jan | **~900 rds barrage** + repeat + "all amn. that could not be carried on wheels" (p.10); HQ 22 Bde: 2,500 rds to 1900 | – | 0 ("no casualties ... to men or equipment", p.10) |
| Causeway 30–31 Jan | nil ("Artillery fire was not required") | large dumps at each troop, removed 2 Feb (pp.12, 16) | 0 |
| Island, static, 1–7 Feb | ~600 rds (to 1 Feb), ~500 (2 Feb) | **first-line scale only; 12 rpg 25-pr, 28 rpg 4.5 how** (p.18) | 0 |
| 8 Feb | ~500 rds (20 + 60 Btys); 19 Bty roving sec 30 rpg (p.42) | – | 0 |
| 9 Feb | 300–400 (0100) + ~800 + ~800 (search and sweep) + ~400 (1600) + 19 Bty sec 20 rpg + CDF at night: **~2,400+ rds** | 3-ton amn lorry bogged and destroyed (p.44) | **2 x 25-pr (A Tp), bogged in withdrawal, made unserviceable** (pp.24, 44) |
| 10 Feb | G Tp fired out: **all 4.5-in ammunition gone by 0300**, "no How amn could be obtained" (p.26) | none | **1 x 25-pr (F Tp), overturned in gully under shelling, made unusable** (pp.28, 48) |
| 11–12 Feb | standing DF 8 x 3 rds/hr overnight; **2,100 rds at 0900 12 Feb** (p.32) | – | 0 (3 B Tp guns commandeered for some hours, p.32) |
| 13–15 Feb | tasks and harassing; nothing after 1130 15 Feb | from 14 Feb drawn direct from BOD in own vehicles (p.34); **at cease fire ~9,000 rds 25-pr, 1,500 rds 4.5 how, 250,000 .303** (p.36) | 0 |

- **Guns:** 24 x 25-pr from 12 Jan; G Tp's 6 x 4.5 how added 3 Feb. **Lost: 3 x 25-pr** (2 on 9 Feb, 1 on 10 Feb), all to movement (bog, overturn) and
  not to enemy fire. That leaves 21, which matches "100 rounds per 25 pr. (2100 rds)" on 12 Feb. 19 Bty had "6 guns" on 11 Feb (p.57).
  G Tp kept its 6 hows to the end (two sections of 3 on 13 Feb).
- **Vehicles:** "Van Lorrys and Tractors 20; Motor Cycles 4" lost, 1 lorry and 2 m/c by accident, the rest to bombing, shelling or mortar fire (p.38).
  The diary names 4 vehicles bombed at 20 Bty HQ and 1 ammunition lorry (9 Feb), 4 tractors bogged or lost (9 Feb), 2 + 2 trailers (9–10 Feb) and 1 vehicle (12 Feb).
- **Casualties:** 6 killed or died of wounds, 2 missing (one after the surrender), Sgt Sparkes wounded then missing believed killed, 18 wounded listed.
  The narrative calls this "surprisingly light" and credits camouflage (p.38). Officers wounded or sick: Bucknell (wounded), Picone (RMO), Hoare, McLean (accident).
- **The binding limit was not ammunition stocks.** The regiment ended with ~9,000 rds of 25-pr, about 430 rpg. The limits were the 12 rpg ration of 2–7 Feb,
  G Tp's 4.5-in supply on the night of 9/10 Feb, and above all communications. In the game, artillery support should depend on a line or LO link to the
  supported battalion (R-C2-1), not on a stock that runs down.

## Open points

- The Nov RHQ diary (dec-p2–11) and the 60 (X) Bty Dec diary (dec-p60–63) are page-mapped only. The Dec DF tables (dec-p106–118) give gun positions, zero
  lines and DF tasks at Mersing and could be plotted with the p.71 tracing and the dec-p59 sketch.
- The Nov return dates were not read off the forms. The officer returns on dec-p75–77 are assigned to 13, 20 and 27 Dec by order.
- The 20 and 60 Bty search-and-sweep of 9 Feb: p.22 has 7/800 rds by both at 0700/0800; p.44 has ~800 each, 20 Bty at ~0700 and 60 Bty at ~1100.
  The CSV keeps both rows (~1,600 total).
- G Tp's ammunition: out by 0300 (p.26) or "began to run low" and withdrawn 0430 (p.46); 2/30 has 4–5 rpg left at its withdrawal.
- The Changi nominal roll (pp.73–78) was not transcribed. It would give the battery strengths at the capitulation.
- HQ RAA 8 Div's diary should have daily ammunition returns; it has not been downloaded.
