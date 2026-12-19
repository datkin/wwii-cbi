# Proposed changes to `analysis/stands/stands.csv` from the 2/20 Bn war diary (AWM52 8/3/20/10 and 8/3/20/11)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.8); see `analysis/stands/CHANGELOG_awm52_2-20.md` for every change, the options chosen and
the proposals not applied. The text below is the proposal as written.

**Citations**
- `awm52-2-20:pNN` = RCDIG1025724 (AWM52 8/3/20/11, Jan–Jun 1942).
- `awm52-2-20:dec-pNN` = RCDIG1025723 (AWM52 8/3/20/10, Oct–Dec 1941).
- Both are PDF page numbers; see `README.md` and `page_map.csv`.

Times are Malayan local. Each item reads **field: current → proposed**, followed by the evidence.

**Priority**
- **A**: a fix to a number, time or unit backed by the unit's own account.
- **B**: adding a note or a unit.
- **C**: a candidate, or nothing to apply.

**Caveat for every Jan–Feb item.** All 2/20 narratives for 1 Jan – 16 Feb are reconstructions written at Changi:
- Version A was signed 17 Mar 42 (awm52-2-20:p5).
- Version B was signed by Merrett as "Admn Comd" in about Apr 42 (awm52-2-20:p19; awm52-2-20:p35).
- The Feb narrative is unsigned (awm52-2-20:p23-27).

Version B keeps grid refs and clock times and reads as if compiled from the message log, so its Mersing times are the better ones. The
Feb narrative has times but no grid refs. The weekly field returns (pp.39–76; dec-pp.20–119) are contemporary.

I read `CHANGELOG_awm52_2-29.md`, `CHANGELOG_awm52_2-30.md` and `CHANGELOG_awm52_2-19.md` first. Following them:
- `start`/`end` changes are proposed only where a value is a coding, not another diary's time.
- JACAR conflicts go to `alt_ja`.

## Mainland

**S47 Mersing (22 Aus Bde, Sungei Mersing line) (A)**
- `def_units`: C_22AUSBDE;C_2_18AIF;C_2_20AIF → **add C_2_10FD;C_2_10FDCOY**.
  - 19 Bty 2/10 Fd Regt shelled the Mayang Estate concentration on 21 Jan, K. Jamari on 24 Jan and Bukit Sawah on 25 Jan
    (awm52-2-20:p13; awm52-2-20:p14).
  - 2/10 Fd Coy cratered the Endau–Mersing road by 0500 on 18 Jan and laid the Mersing Br charges (awm52-2-20:p11;
    awm52-2-20:dec-p127).
- `def_men_basis`: "2/19 sent to west coast 17-18 Jan; 2 bns establishment" → add **"2/20 37 offrs 837 ORs on 15 Jan, 37/829 by return of 24 Jan; C Coy
  (Endau Force) detached until 26 Jan, so ~700 of 2/20 at Mersing (awm52-2-20:p11; awm52-2-20:p61-62; awm52-2-20:p65)"**.
  - "2 bns establishment" is an inferred coding. The 2/20 figure is a field return, but this does not change `def_men_hi` (1,800),
    which includes 2/18.
- `prep`: add **"2/20 position dug and wired 'in accordance with defence plan' from Oct 41 (awm52-2-20:dec-p55)"**.
  - The written war plan (awm52-2-20:dec-p120-143) gives company sub-sectors and an outpost coy N of the river at Lalang Hill and the
    padi area 828479, plus mortar and A/Tk sites and road blocks 845448 and 832473.
  - A/T and A/P minefields were complete by 13 Jan (awm52-2-20:p10).
  - Troops had manned the positions since 1850 on 6 Dec (awm52-2-20:dec-p94).
- `demolition`: add **"Tenglu Br blown 19 Jan; Mersing Br (833471) blown 0400 24 Jan, 150 ft gap; 76, 73, 72 3/4 Mile bridges and culverts
  blown 26 Jan (awm52-2-20:p12; awm52-2-20:p14; awm52-2-20:p15)"**.
  - Kirby's "all bridges and culverts Endau–Mersing destroyed night 17/18" fits the road S to the Tenglu Br (excl), cratered by 0500
    on 18 Jan (awm52-2-20:p11). The Tenglu Br itself went on the 19th.
- `outcome_note`: add **"21 Jan: 7 Pl 2/20 ambushed an enemy party at Padi Test Stn 810517, fell back to Lalang Trig 8248; enemy crossing the
  flanks met A/P mines that failed (immersion) and MMG/mortar/arty fire; 22 Jan 0500 a rush on the Mersing Br approaches was routed;
  orders to withdraw 1400 25 Jan, 'in conformity with Westforce'; Bn embussed 2330 (awm52-2-20:p12-15)"**.
- `c_losses`: (empty) → **"2/20: 21 Jan 3 wounded; 22 Jan 1 KIA, 1 missing believed killed, 2 missing, 4 wounded (awm52-2-20:p12-13);
  return 24 Jan: KIA 1, wounded 7 in week (awm52-2-20:p62)"**.
- `j_losses`: "heavy casualties in ambush 21 Jan (perc:2613)" → add **"2/20 claims 10 killed in the ambush and ~45 on 21 Jan, est 220 killed
  at the bridge 22 Jan (awm52-2-20:p12-13); claims, low confidence"**.
- `alt_ja`: (empty) → **"2/20: contact N of S. Mersing from 21 Jan (2/18 diary 1135), bridge approaches rushed 0500 22 Jan
  (awm52-2-20:p12-13) vs J Koba Det 'reaches NW side of Mersing' 24 Jan (JACAR campaign summary 0827, see sources/awm52/2-18Bn)"**.
- `end`: 1942-01-26T00:00. Keep.
  - 2/20 Bn HQ "will close 2120" and the Bn embussed at 2330 on 25 Jan; it was in position at the Jemaluang X-rds by 0200 on 26 Jan
    (awm52-2-20:p15).
  - If `end` means the last troops off the river line, 1942-01-25T23:30 is the diary value. This is optional; the current value is
    within 30 min.
- `start`: 1942-01-18T18:00. Keep. The first contact on the Mersing front was 21 Jan; add it to `notes`.
- `notes`: add **"Endau Force (C Coy 2/20, D Coy 2/19, Maj Robertson) in contact N of S. Endau 14-17 Jan, withdrew by river 18-20 Jan to
  Robertsons Wharf / Kahang Rd (awm52-2-20:p20-22): a forward screen for this stand, not part of it"**.
  - C_ENDAUF exists in `units.csv` if a separate stand is ever wanted. The diary gives no outcome beyond an ordered withdrawal, so
    none is proposed.

**S31 Nithsdale Estate box ambush (B)**
- `notes`: add **"2/20 (covering at Jemaluang X-rds 862265) heard firing at Luo Tye Estate 0330 27 Jan; 2/18 withdrew through 2/20
  0900-1130; 2/20 withdrew 2100, 'a clean break was made with the enemy' (awm52-2-20:p15; awm52-2-20:p17)"**.
  - This fits `end` 12:00. Do not add C_2_20AIF to `def_units`: it was not in the ambush.

## Singapore Island

**S34 Sarimbun / NW beaches (A)**
- `def_units`: add **C_DALFORCE**. One coy of Dalforce held the right of the 2/20 front, from the S. Buloh Besar to the rubber factory in
  Namazie Estate. Landings were reported "in strength in C and D Coys areas and Dalforce Area" at 2200, and 60 Dalforce came into the
  2/20 perimeter at 0345 (awm52-2-20:p23-24).
- `def_men_basis`: add **"2/20 32 offrs 757 ORs on arrival 31 Jan (diary), 32/774 by return of the same date (awm52-2-20:p19;
  awm52-2-20:p69; awm52-2-20:p73)"**.
- `prep`: add **"2/20 arrived Lim Chu Kang Rd 1300 31 Jan; recce and defensive works from 1 Feb, i.e. ~1 week (awm52-2-20:p18-19;
  awm52-2-20:p23)"**.
- `alt_ja`: add **"2/20 (Feb narrative, written at Changi): reports of landings during the evening; 'definite reports of enemy landings in
  strength' in C/D Coy and Dalforce areas 2200 (awm52-2-20:p23) vs J 5 Div first line ashore 22:50 Malaya (jacar:C14110761400@0955)"**.
  - Keep `start` 22:30. The 2/20 sector faced the 5th Division.
- `att_arty_note`: add **"2/20: 'intensive shelling in early evening by arty. and mortar'; no start time; arty and aircraft active all day
  (awm52-2-20:p23)"**. 2/18 has 0700 for the start of the bombardment.
- `outcome_note`: add **"2/20: C Coy forced back disorganised onto Bn HQ 2200-2400; perimeter round Bn HQ 0200; D Coy ambushed coming in
  0700; enemy in large numbers across the Lim Chu Kang Rd 0730, a 12 Pl counter-attack drove them back over the Fighter Strip Rd;
  withdrawal to Ama Keng 0915, Ama Keng found held; A Coy held a delaying position till 1000, then broke into small parties
  (awm52-2-20:p23-25)"**.
  - This fits `end` 10:00.
- `c_losses`: "2/20: 7 officers killed (wig15:369)" → add **"2/20 diary names 10 officers killed or believed killed by midday 9 Feb (Read,
  MacIntyre, Lowe, Tipping DOW, Lennon, Cohen, Betteridge, Assheton, Porter and Chave believed), Davies captured, MacLean, Baeyertz,
  Ewart and Brooks wounded (awm52-2-20:p23-25)"**.
  - Assheton (1130), Porter and Chave fall in the S35 window. If the stands are split strictly by time, S34 gets 7: the same as Wigmore.

**S35 Tengah airfield – Bulim (A)**
- `def_units`: add **C_2_20AIF** (C_MERRETT is already there).
  - Capt Ewart and ~40 ORs reported to Brig Taylor S of Tengah at 1300.
  - Maj Merrett with ~50 men was sent from Bulim to the **left** flank of 2/29 NW of the aerodrome, found 2/29 withdrawing and conformed
    (awm52-2-20:p25).
- `def_men_basis`: "2/18 ~400; 2/19, 2/20 ~1 coy each ..." → add **"2/20: Ewart ~40 + Merrett ~50 (awm52-2-20:p25)"**.
- `c_losses`: add **"Lt Col C.F. Assheton (CO 2/20) killed 1130 leading a mixed 2/18-2/20 party near Tengah aerodrome; Lts Porter and Chave
  believed killed; B Ech's Maj Cohen and Capt Betteridge killed falling back to the aerodrome (awm52-2-20:p25)"**.
  - The 2/18 diary (p.21) places the Assheton action at about 1200, on high ground 200 yds SE of Malayan Farms 673213.
- `notes`: add **"Merrett = Maj R.O. Merrett, 2/20 Bn (NX35002), OC A Coy; not a Lt-Col of 2/26 (awm52-2-20:p25; awm52-2-20:p19; officers'
  Part D rolls). 2/20 has his ~50 on the left of 2/29, as Wigmore; 2/19 App D has 'A Coy' right of 2/29"**.

**S37 Jurong Line (B)**
- `notes`: add **"composite 19/20 Bn (Maj Merrett) formed at Bulim on 9 Feb to hold a reserve position in the Bde sector of the line
  S. Kranji – S. Jurong; withdrew 10 Feb to Racecourse Village and at 1700 moved under Merrett to the Reformatory Rd area
  (awm52-2-20:p25)"**.
  - This agrees with 2/19's Bukit Timah 1200 entry. No change to times.

**S41 Holland Road arc (A)**
- `def_units`: add **C_2_20AIF**.
  - Robertson's coy, "now called 2/20 Bn", held "the Fort" (an RA position) and the hill N of it from 11 Feb, with 2/4 MG on the right
    and Punjabis on the left.
  - Gaven's composite coy of 60 (2/19 + 2/20) was under 2/18 on its left flank on 12 Feb (awm52-2-20:p26).
- `def_men_basis`: add **"2/20: Robertson's one coy (wig16:610: ~90) + Gaven's 60 (awm52-2-20:p25-26)"**.
- `outcome_note`: add **"2/20: late afternoon/evening 12 Feb the enemy with mortars took the 2/4 MG positions and the 2/20 right-flank hill;
  force ordered to disengage ~2130 and withdraw through 2/18 to the Buena Vista Rd triangle (awm52-2-20:p26-27)"**.
- `end`: 1942-02-12T20:00 → **1942-02-12T21:30**. **Flag: this replaces an inferred coding** of Kirby's "till dusk".
  - The 2/20 withdrawal order was at ~2130 (awm52-2-20:p27).
  - 2/18's diary has Bde ordering the general withdrawal at ~2200.
  - Alternatively keep 20:00 and put the 2/20 time in `notes`.
- `c_losses`: add **"2/20 at the Fort: own arty caused 'many casualties'; Lts O'Keefe (DOW) and Cowden wounded night 11/12 Feb
  (awm52-2-20:p26)"**.

**S38 / S39 area (C, no change proposed)**
- Night 10/11 Feb, Reformatory Rd: the composite 19/20 Bn under Merrett was surrounded, fought its way out, and Merrett was wounded
  and Homer mortally wounded. X Bn (Boyes) was dispersed the same night (awm52-2-20:p26).
- There is no start or end time and no location finer than "Reformatory Rd area", so this is **not proposed as a new stand**. It
  supports whatever stand already covers X Bn and the Merrett force on 10/11 Feb.

## New stands

None. The diary gives no stand with all of start, end, units and outcome that is not already in the table.

## Outcome questions (not to apply)

- None. S47 `withdrew_ordered` (orders 1400 25 Jan, "in conformity with Westforce"), S34 `broken` and S35 `withdrew_ordered` all fit
  the 2/20 account.

## Unit ids

All the ids used above exist in `units/units.csv`: C_2_20AIF, C_2_10FD, C_2_10FDCOY, C_DALFORCE, C_MERRETT, C_ENDAUF, C_XBN.

**Missing:**
- **"Y" Bn** (Maj Robertson, 10–11 Feb; one coy of 2/20). It is the same body that became "2/20 Bn" on 11 Feb, so it can be coded as
  C_2_20AIF.
- The **composite 19/20 Bn** of 9–10 Feb = C_MERRETT. No new id is needed.

**Fix suggested for `units.csv` (not edited):** C_MERRETT's note "Lt-Col Merrett (2/26 Bn)" → **"Maj R.O. Merrett (2/20 Bn, OC A Coy),
composite 2/19–2/20 force, 9–11 Feb"** (awm52-2-20:p25-26).

## Strength rows for `units/strength_manual.csv` (action = add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_20AIF,1941-12-06,awm52-2-20:dec-p100,add,949,reported,stated,h,"AF W.3008/3009 field return: 37 offrs, 912 ORs; WE 854; incl 5 offrs 122 ORs ex G.B.D. 2 Dec (awm52-2-20:dec-p96; awm52-2-20:dec-p94)",2/20 Bn
C_2_20AIF,1941-12-27,awm52-2-20:dec-p116,add,948,reported,stated,h,"field return: 37 offrs, 911 ORs; '135 surplus to Establishment' on WE 776 (awm52-2-20:dec-p114)",2/20 Bn
C_2_20AIF,1942-01-03,awm52-2-20:p41,add,941,reported,stated,h,"field return: 38 offrs, 903 ORs (+9 att) (awm52-2-20:p39)",2/20 Bn
C_2_20AIF,1942-01-15,awm52-2-20:p11,add,874,reported,stated,m,"diary: 37 offrs 837 ORs, incl C Coy with Endau Force; Jan diary written up at Changi (awm52-2-20:p19)",2/20 Bn
C_2_20AIF,1942-01-24,awm52-2-20:p61,add,866,reported,stated,h,"field return: 37 offrs, 829 ORs; KIA 1, wounded 7 in week (awm52-2-20:p62; awm52-2-20:p65)",2/20 Bn
C_2_20AIF,1942-01-31,awm52-2-20:p69,add,806,reported,stated,h,"field return: 32 offrs, 774 ORs; diary of same date has 32/757 = 789 (awm52-2-20:p19; awm52-2-20:p73)",2/20 Bn
C_2_20AIF,1942-02-09,awm52-2-20:p25,add,90,after_loss,approx,m,"Capt Ewart and about 40 ORs reported to Brig Taylor 1300 + Maj Merrett with about 50 men at Bulim; rest in small groups; narrative written at Changi",2/20 Bn
C_MERRETT,1942-02-09,awm52-2-20:p25,add,50,reported,approx,m,"'Maj. Merrett with about 50 men of the Bn.' (2/20 only); the 2/18 diary has about 25 of 2/20 with him near Malayan Farms ~1130",Merrett's party
C_2_20AIF,1942-02-12,awm52-2-20:p26,add,60,reported,stated,m,"Gaven's composite coy of 60 from 2/19 and 2/20, under 2/18; excludes Robertson's coy at the Fort (wig16:610 ~90)",Gaven's coy (2/19 + 2/20)
C_2_20AIF,1942-02-17,awm52-2-20:p28,add,489,after_loss,stated,m,"POW notes, Changi: 24 offrs (1 Lt Col, 1 Maj, 6 Capt, 16 Lt) + 465 ORs; includes men rejoined after the ceasefire",2/20 Bn
C_2_20AIF,1942-02-28,awm52-2-20:p28,add,706,after_loss,stated,m,"POW notes: 30 offrs 676 ORs; 'approx Bn casualties 25 offrs 484 ORs'",2/20 Bn
```

`kind`/`basis` values (`reported`/`after_loss`, `stated`/`approx`) are the ones already used in `strength_manual.csv`.

## Rule-ledger evidence

- **R-AMB-1** (prepared ambush, one short heavy fire event, ambushing coy disperses): on 21 Jan, 7 Pl ambushed the leading enemy party at the
  Padi Test Stn (10 killed, 3 own wounded). It then fell back to a prepared post (Lalang Trig) and, on the CO's phone order, across the
  river; the outpost section followed at 1900 (awm52-2-20:p12-13). The platoon did not disperse: it was a planned outpost withdrawal by
  a route set in the war plan (awm52-2-20:dec-p141).
- **R-BRG-1** (bridge demolition vs repair race):
  - The Mersing Br was held under fire for 2 days after the first contact, rushed at 0500 on 22 Jan and blown at 0400 on 24 Jan
    (150 ft gap).
  - The Japanese did not force the river in the 4 days before the ordered withdrawal.
  - Road demolitions ran ahead of the enemy: the Tenglu Br on 19 Jan, the road cratered by 18 Jan, and three bridges and culverts on
    the Jemaluang road on 26 Jan (awm52-2-20:p11-15).
- **R-C2-1** (orders by line or runner fail when the line is cut):
  - Orders to 7 Pl on 21 Jan went "by phone" (awm52-2-20:p13).
  - On 9 Feb D Coy's recall at 0500 did not bring it in before it was ambushed at 0700.
  - Merrett's party, sent at Bde's order to 2/29's left, arrived to find 2/29 already withdrawing (awm52-2-20:p24-25).
- **R-DISP-1** (most losses in a break are dispersed men who rejoin):
  - From 806 all ranks (31 Jan return) to ~90 under command at Bulim on 9 Feb, then 489 at Changi on 17 Feb and 706 on 28 Feb
    (awm52-2-20:p25; awm52-2-20:p28; awm52-2-20:p69).
  - The 4 Apr "Full Casualty List" has killed and missing 336 and wounded 176 (awm52-2-20:p33); 245 ORs were still "missing" on 28 Mar
    (awm52-2-20:p32).
  - ~210 men came back between 17 and 28 Feb, after the ceasefire, so after the ~48 h window.
- **R-CUT-1** (cut-off by a blocking force behind the unit):
  - On 9 Feb D Coy was ambushed while withdrawing to the Bn perimeter, and the Bn found Ama Keng, its withdrawal point, already held
    (awm52-2-20:p24).
  - On the night of 10/11 Feb Merrett's composite Bn was surrounded and fought its way out in groups (awm52-2-20:p26).
- **R-WEAR-1** (C cohesion and fatigue): the static January at Mersing cost 30–59 ORs a week to hospital against 5–36 taken on strength a
  week (returns, awm52-2-20:p39-70). That is a sickness drain of ~5% a week before any fighting.
- **R-FOG-1:** two landing reports proved false: Endau–Penyabong on 16 Jan and Wireless Point on 16 Jan (awm52-2-20:p11; awm52-2-20:p20).
- R-CBT-2: no tanks met by 2/20.
