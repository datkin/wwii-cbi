# Proposed changes to `analysis/stands/stands.csv` from the 2/19 Bn war diary (AWM52 8/3/19/9, 8/3/19/5)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.5); see `analysis/stands/CHANGELOG_awm52_2-19.md` for every change, the options chosen and
the proposals not applied. The text below is the proposal as written.

**How to read this file**
- Citations use `awm52-2-19:pNN` (PDF pages of RCDIG1021337) and `awm52-2-19:dec-pNN` (RCDIG1021334); see `README.md` and
  `transcript.md`.
- Times are Malayan local time. Each item gives **field: current → proposed** and then the evidence.
- Priority: **A** = a fix to a number or time backed by the unit's own account. **B** = adding a unit or a note. **C** = a candidate
  only.
- The CHANGELOGs for 2/29 and 2/30 have been read. Nothing below re-proposes a change already applied from those diaries.

**Caveat for every item.**
- The 2/19 C.2118 for Jan–Feb (pp.16–30) was written up after 13 Feb 1942 from notes. Each page is initialled by Anderson, who was in
  hospital from 7 to 13 Feb, and the times on p.24 are overwritten.
- The typescript appendices (App A–D and F, pp.34–51) are narratives from Feb 1942.
- The I.O.'s summaries (pp.3–15) are later still and **date every day from 18 to 23 Jan one day late**. Nothing below rests on their
  dates.
- The C.2118 and App B give the correct dates.

## Bakri and Parit Sulong

**S26 Bakri (A/B)**
- `alt_ja` (A): add "**2/19 diary: at 45 Bde's 09:45 briefing on 18 Jan the column was told of tanks '9 of which were destroyed by the
  2/29 Bn the previous day' (awm52-2-19:p36); C.2118 '9 previously destroyed by 2/29 Bn' (awm52-2-19:p21). No tank at Bakri on
  19 or 20 Jan in the 2/19 C.2118 or App B.**"
  - This makes a third Australian diary against JACAR's night of 19/20 Jan.
  - "The previous day" is a day out, but the briefing was before 10:00 on the 18th.
  - The figure 9 agrees with 2/4 A-Tk, not with 2/29's 8.
- `def_men_basis` (A): "2/19 ~700 (wig12:168)" → "**2/19 29 offrs 690 ORs on leaving Jemaluang 18 Jan (awm52-2-19:p46)**; ~700
  (wig12:168)". This excludes 16 Pl (Endau), the rear party and B Ech details. One platoon of D Coy (Varley) was left at the
  Parit Sulong bridge (awm52-2-19:p19; awm52-2-19:p3).
- `outcome_note` (B): add "**2/19 diary: in position covering Bakri X rds 13:45 18 Jan.**
  - Block between Bakri and 2/29 reported 13:00, cleared 15:10–16:00 by C Coy / 13–14 Pls with carriers.
  - 19 Jan: A Coy ridge attacked 08:00, retaken 08:45, enemy gone 09:30; A Ech (~98 M.P.) attacked from 07:00, QM killed, broke out 17:15.
  - Bde HQ bombed 10:00, Anderson takes command. 2 coys Jats arrive 14:00. Attack on B Coy ~15:00 broken by mortars by 16:00.
  - Withdrawal message to 2/29 16:00. ~200 of 2/29 joined 20:00–21:00. Bakri X rds evacuated 23:30.
  (awm52-2-19:p19-20; awm52-2-19:p34; awm52-2-19:p36-40)"
- `c_losses` (B): add "2/19 A Coy 12 killed, 10 wounded on 19 Jan; A Ech over-run 19 Jan, QM Capt McDuncan killed (awm52-2-19:p38;
  awm52-2-19:p34)".
- `notes`, the 20 Jan road block (B). The block is already in S26 `notes` from 2/29. Add the 2/19 times:
  - "**ambush ~1 mile E of the perimeter (near A Ech) 08:00–11:00; main blocks of lorries and felled rubber at Mile 96½ met 12:30;
    C Coy bayonet assault with mortar preparation and a 25-pdr firing on the first block at 75 yds, 17:30; 3 blocks cleared; column
    moved 19:30 (awm52-2-19:p20; awm52-2-19:p41-42). 2/19 sketch p.31 'Main Road Blocks 20.1.42' near M.S. 95.**"
  - Mile 96½ is about 5.6 km E of the X rds at the 100 M.P. That matches JACAR's II/5 Gds block "about 5 km east of Bakri".
    The block held ~9½ h on the 20th, against JACAR's "two days".
- `sources`: add awm52-2-19:p19-21; awm52-2-19:p34; awm52-2-19:p36-42; awm52-2-19:p46.

**S27 Parit Sulong (A/B)**
- `att_tanks` (A): add the 2/19 diary's tank actions:
  - "**08:30 21 Jan tanks at the rear: British A/Tk guns over-run after hitting 2 (unconfirmed), rear troop 65 Bty destroyed 1 by
    direct hit (awm52-2-19:p43).**
  - **~22:00 a tank penetrated the perimeter and was destroyed by Sgt Tate's 25-pdr with H.E. at 30 yds; Tate destroyed a second later
    that night (awm52-2-19:p44; awm52-2-19:p58).**
  - **Tank-hunting parties (Westbrook, Smith) claimed 6 certain + 1 doubtful; C.2118 'total for the force to 11' (awm52-2-19:p21;
    awm52-2-19:p62).**
  - **08:00 22 Jan 'Eight Tanks were now attacking from the WEST flank' (awm52-2-19:p45).**"
  - The times differ from 2/29's 19:30/20:30 (awm52-2-29:p117). Treat this as the same night's attacks seen from another part of
    the perimeter, not additional tanks.
- `j_losses` (A): add "tanks: 2/19 C.2118 claims 11 for the force at Parit Sulong (6 certain + 1 doubtful by tank hunters, 2 by one
  25-pdr, others by A/Tk guns and 65 Bty) (awm52-2-19:p21; awm52-2-19:p43-44; awm52-2-19:p58; low confidence: claims, overlap
  2/29's)".
- `alt_ja` (B): add "tanks: 2/19 diary supports Kirby: tanks at the rear 08:30 21 Jan, a tank inside the perimeter ~22:00, 8 tanks on
  the W flank 08:00 22 Jan (awm52-2-19:p43-45)". This is against JACAR, which mentions no Japanese tanks at Parit Sulong.
- `def_atk_guns` (B): add "**2/19 diary: British A/Tk guns at the rear of the column over-run 08:30 21 Jan; 65 Bty 2/15 Fd Regt
  25-pdrs in the A/Tk role, Tate's gun at the end of the transport column (awm52-2-19:p43; awm52-2-19:p58)**".
- `def_units` (B): add **C_2_15FD** (65 Bty with the column; awm52-2-19:p43; awm52-2-19:p58). It is already in S26.
- `c_losses` (A): add the 2/19 figures:
  - "**2/19, 18–22 Jan: 15 offrs + 359 ORs (table rows sum to 259; the typed total is probably right) of 29 offrs 690 ORs; 68
    wounded came out with the Bn; later 219 fit (awm52-2-19:p46; awm52-2-19:p8).**
  - **BM Maj Anderson (3 Ind Corps) killed 08:00 22 Jan. ~400+ wounded in the perimeter on the night of 21 Jan (Cahill,
    awm52-2-19:p2; awm52-2-19:p45).**"
- `air` (B): add "2/19 diary: two large bombs 16:15 21 Jan, heavy casualties (awm52-2-19:p44); air drop 07:00 22 Jan, 3 containers
  (2 medical, 1 food) (awm52-2-19:p2; awm52-2-19:p21)". 2/29 has the drop at 08:00.
- `notes` (B): add the following.
  - "**Capt Maher (2/29) is 'wounded' at 08:00 22 Jan in 2/19 App B (awm52-2-19:p45), against 2/29's 'killed 22:00 21 Jan'
    (awm52-2-29:p117-118).**"
  - "**2/19 App A: a Norfolk detachment reported the Parit Sulong bridge lost to the enemy on 20 Jan (awm52-2-19:p35); one pl
    D Coy 2/19 (Varley) had been left to cover the bridge on 18 Jan (awm52-2-19:p19).**" This supports `demolition` "seized intact"
    and JACAR's 14:30 20 Jan.
- `start` / `end`: **keep 07:30 and 09:30.** The 2/19 C.2118 has first contact at 07:15, ¾ mile out (awm52-2-19:p21), and the
  withdrawal beginning at 09:30 (awm52-2-19:p21; awm52-2-19:p45). Note 07:15 as the 2/19 time. Both values are diary-based, not
  coded, so there is no case to overwrite.
- `sources`: add awm52-2-19:p2; awm52-2-19:p21; awm52-2-19:p35; awm52-2-19:p43-46; awm52-2-19:p58; awm52-2-19:p62.

**S28 Bukit Pelandok (C).** The 2/19 papers add nothing beyond App A's report of the Norfolks at the bridge. No change.

## Singapore

**S34 Sarimbun / NW beaches (A/B)**
- `alt_ja` (A): add "**time: 2/19 C.2118 B and D Coys report the enemy crossing 20:30, line to Bde cut 21:00, B Coy's left pl lost
  21:30, corrected in the same ink from 22:30, 23:00, 23:30 (awm52-2-19:p24); App F also 20:30 (awm52-2-19:p50).**"
  - J: crossing 22:30, 18 Div ashore 22:40 (jacar:C14110761400@0953; jacar:C14110761400@0955). This agrees with the first-written
    22:30.
  - **Keep `start` 22:30**: it is not an inferred coding, and the 2/19 corrected time rests on recollection.
- `notes` (B): add "**2/19 sector S. Murai (excl) – S. Berih (incl), frontage 3,800 yds, depth to 9,000 yds; on arrival 31 Jan 'no
  preparation whatsoever, no fieldworks – even weapon pits, wire or communications'; stores man-packed up to 1½–2 mi; 6 OP/LPs
  (awm52-2-19:p11-12; awm52-2-19:p23).**
  - **Platoon layout: B Coy Pls 5–8 Tg Murai – northing 22, D Coy Pls 13–16 to the S. Berih mouth, A Coy Choa Chu Kang 6419/6519,
    Bn HQ and C Coy 6421 → 647212 at 18:30 8 Feb (awm52-2-19:p63; awm52-2-19:p50).**
  - **≥50 boats landed at Coconut Grove (7 Pl); 5 boats driven off at the S. Berih; flares for DF went up but no artillery fire came
    (awm52-2-19:p50).**"
  - This qualifies `prep` "prepared": in the 2/19 sector the works were a week old. It is a note, not a change of coding.
- `outcome_note` (B): add "2/19: C Coy to 641219 22:55; B Coy remnants back 04:00; counter-attack E along the dirt rd 07:00 gained
  ~200 yds; withdrawal across the S. Berih swamps 08:00 to Jurong Rd / Bulim (awm52-2-19:p24; awm52-2-19:p50-51)".
- `c_losses` (B): add "2/19 officers: Maj Hughes, Lt McGee missing believed killed; Lts Buderus, Ottley wounded and missing; Maj Vincent
  missing; 6 carriers lost; ~150 of 2/19 assembled at G.B.D. by midnight 9/10 Feb (awm52-2-19:p51; awm52-2-19:p25)".
- `def_men_basis` (B): add "2/19 re-formed 25 Jan on 34 offrs + 922 ORs, ~530 of them almost untrained reinforcements landed 24 Jan
  (awm52-2-19:p9; awm52-2-19:p47)". The current coding is 3 × 900, which this supports for 2/19.
- `sources`: add awm52-2-19:p11-12; awm52-2-19:p23-24; awm52-2-19:p50-51; awm52-2-19:p63.

**S35 Tengah – Bulim (B)**
- `notes`: add "**2/19 A Coy withdrew down the Choa Chu Kang rd 09:00 9 Feb; with other 2/19 elements and ~1 pl 2/20 formed Maj
  Merritt's force in rear of 2/4 MG Bn at 10:00; ordered by Bde to withdraw 05:00 10 Feb to Bukit Timah (awm52-2-19:p27;
  awm52-2-19:p48)**". The 05:00 order fits the current `end` 05:35.
- `def_units`: add **C_2_19AIF** (remnants) and **C_MERRETT** (both exist in units.csv).

**S37 Jurong Line (C).** The Merrett force was at Bukit Timah by 12:00 on 10 Feb as protection for 22 Bde HQ (awm52-2-19:p27).
Add a note only.

**S39 Jurong Rd / Point 138 (X Bn) (A/B)**
- `notes` (A): add "**2/19 diary ('X' Bn pages): No 2 Coy of X Bn was ~150 men of 2/19 (Maj Keegan), with Nos 1 and 3 Coys from 2/18
  and 2/20; left Reformatory Hill 20:00 10 Feb via burning Bukit Timah village, in perimeter N of Jurong trig 24:00; attacked
  frontally and on both flanks 03:00 11 Feb, area lit by a burning petrol dump (awm52-2-19:p25-26).**" This confirms `start` 03:00.
  It also gives the arrival as 24:00, against Kirby's 02:30, so `prep` "none" stands.
- `def_men_basis` (B): "X Bn ~200 (wig16:258)" → add "**2/19 diary: one of X Bn's three coys was ~150 (awm52-2-19:p25)**". This
  suggests X Bn was above 200, perhaps ~400. **Flag:** the 200 is Wigmore's estimate and should be noted, not replaced, until 2/18 and
  2/20 are read.
- `def_units` (B): add **C_2_19AIF** (No 2 Coy X Bn; A Coy in Merrett's force).
- `outcome_note` (B): add "**Merrett's force (A Coy 2/19, ~1 pl 2/20) at Reformatory Rd from 18:15 10 Feb, surrounded by 23:00,
  withdrew under fire 05:45 11 Feb, Merritt wounded (awm52-2-19:p27-28; awm52-2-19:p49)**".
- `c_losses` (B): add "2/19 in X Bn: Maj Keegan wounded and missing, Lts Wilson, Ritchie, Yeild[?] and Maj Bradley (ex 2/19, X Bn 2 i/c)
  missing (awm52-2-19:p26)".

**S41 Holland Road arc (C).** 2/19 was not in the arc on 11–12 Feb: its details went to the Botanical Gardens on 12 Feb. Re-formed
at 327 men on 13 Feb, it held a southern flank at 795105 by 18:00 on 13 Feb and Hill 115 (789100) on 14 Feb. It was heavily
shelled but there was no infantry attack up to the cease-fire (awm52-2-19:p29-30). There is no change to S41. 2/19 fits no
existing stand for 13–15 Feb, and those days give no outcome, so I propose no new stand.

**S44 Depot Rd – Alexandra (C).** No 2/19 evidence. No change.

## Outcome questions (not to apply)

- S27 `outcome` cut_off. The 2/19 papers describe an ordered break-out "as a force" (p.8), with 68 walking wounded brought out
  (p.46) and most company groups at Yong Peng by nightfall on 23 Jan (p.21). This is consistent with cut_off followed by dispersal
  (R-DISP-1). No change.
- S34 `outcome` broken. In the 2/19 sector the battalion held at Bn HQ until 08:00 on 9 Feb and then withdrew on orders through the
  swamps. It was broken in effect (two companies lost), so broken stands.

## Strength timeline: proposed rows for `units/strength_manual.csv`

Header: `unit_id,date,src,action,men,kind,basis,conf,note,unit_raw`

```
C_2_19AIF,1941-12-06,awm52-2-19:dec-p161,add,878,reported,stated,h,"AF W.3008/3009 field return: 38 offrs (dec-p164), 840 ORs (estab 846); diary 7 Dec 38/840 (awm52-2-19:dec-p119)",2/19 Bn
C_2_19AIF,1941-12-13,awm52-2-19:dec-p170,add,814,reported,stated,h,"AF W.3008/3009: 40 offrs (dec-p173), 774 ORs (estab 776)",2/19 Bn
C_2_19AIF,1941-12-20,awm52-2-19:dec-p182,add,807,reported,stated,h,"AF W.3008/3009: 40 offrs (dec-p184), 767 ORs",2/19 Bn
C_2_19AIF,1941-12-28,awm52-2-19:dec-p123,add,816,reported,stated,h,"diary 40 offrs, 776 ORs; AF W.3009 27 Dec 776 ORs (awm52-2-19:dec-p189)",2/19 Bn
C_2_19AIF,1942-01-18,awm52-2-19:p46,add,719,reported,stated,h,"'strength of the Bn going into action on leaving Jemaluang 29 Officers and 690 ORs'; dates wig12:168 '700'; written Feb 42",2/19 Bn
C_2_19AIF,1942-01-24,awm52-2-19:p8,add,219,after_loss,stated,m,"'219 Officer and men fit for duty after a rest'; 72 k, 76 w&m, 52 w came out; casualty table 15 offrs + 359 ORs (rows sum 259) (awm52-2-19:p46); summary written later, its dates +1 day",2/19 Bn
C_2_19AIF,1942-01-25,awm52-2-19:p9,add,958,reported,approx,m,"new establishment approved 25 Jan: 34 offrs + DMO + padre, 922 men; ~100 from 22 Bde + ~530 untrained landed 24 Jan + 15 offrs 26 Jan (awm52-2-19:p47); 'basis rather flexible'",2/19 Bn
C_2_19AIF,1942-02-09,awm52-2-19:p25,add,150,after_loss,approx,m,"approx 150 of 2/19 assembled at G.B.D. by midnight 9/10 Feb, formed No 2 Coy 'X' Bn; excludes A Coy with Merritt and others",2/19 Bn (GBD party)
C_2_19AIF,1942-02-13,awm52-2-19:p29,add,327,reported,stated,m,"re-formed under Anderson: 180 in one coy (Capt Cousins) + 147 mixed details (Capt Luscott[?]); 2 pls + mortar det detached to 2/20 Bn",2/19 Bn
```

The `kind` and `basis` values are taken from the existing file (reported/after_loss; stated/approx). The 1942-01-25 figure is an
approved establishment, not a parade state, so its conf is m.

## Rule-ledger evidence

- **R-CBT-2 (tanks vs AT capability).** At Bakri on 18 Jan a light tank company was destroyed by a 2-pdr troop with H.E. and road
  obstacles (2/29, 2/4 A-Tk; 2/19 p.36). At Parit Sulong the column had no working 2-pdrs after 08:30 on 21 Jan (p.43): 25-pdrs over
  open sights (Tate, 30 yds) and night infantry tank-hunting parties still claimed many tanks (pp.21, 44, 58, 62). The 2/19 papers
  record no tank breaking the perimeter for good. That supports a threshold for "AT cover" that counts 25-pdrs in the AT role and
  close-quarter infantry at night, not only A/Tk guns.
- **R-CUT-1 (cut-off).** On 20 Jan the column was blocked twice in 5½ miles (an ambush at ~99 M.P., then 3 blocks at 96½ M.P.). The
  first cost 3 h and the second about 5 h plus a battalion assault. The bridge block at Parit Sulong was never broken (pp.20–21,
  41–45). This is evidence that a road-bound column with a ~1-bn assault capacity can force infantry road blocks on the road, but
  not a held bridge.
- **R-BRG-1 / R-C2-1.** The Parit Sulong bridge was lost on 20 Jan after the Norfolks' detachment left and before the column arrived
  (App A p.35). On 8 Feb the lines to Bde and to the artillery were cut by shelling before the landing; the flares for DF went up
  and no fire came (p.50). Also 19 Jan: wireless broke down 11:00–17:00 at Bakri (p.19). This is a clear R-C2-1 case: **no line, no
  planned fire**.
- **R-DISP-1.** After Parit Sulong, about 219 of 719 were fit, with 51–151 ORs "missing" (p.46, p.8). On 9 Feb about 150 men had
  regrouped at G.B.D. within ~16 h of the break, A Coy had joined Merrett, and 327 were collected by 13 Feb (pp.25, 27, 29). Both
  fit "dispersed men rejoin within ~48 h".
- **R-WEAR-1.** The battalion re-formed in 4 days (24–27 Jan) on ~530 untrained reinforcements (p.47, p.22). A week later it faced
  the main landing on an unprepared 3,800-yd front with "original members very footsore" (p.22).
- **R-AMB-1.** The 08:00 20 Jan ambush, 1 mile out of the perimeter, fits the rule: a short heavy fire event, 3 h of delay, then the
  ambush party destroyed (p.20, p.41).
- **Proposed new rule R-TIME-2 (diary reliability).** Written-up diaries mis-date by whole days (the I.O.'s summary is +1 day for all
  of 18–23 Jan) and mis-time by hours (p.24, 2230 → 2030). Calibration should weight the earliest dated document and cross-diary
  agreement over any single narrative.

## Unit ids

All the ids proposed above exist in `units/units.csv`: C_2_19AIF, C_2_15FD, C_MERRETT, C_XBN, C_65BTY (not used).
Discrepancies to flag for the units file, without editing it:
- **C_65BTY** is described as an "anti-tank/field battery with the 2/29th". The 2/19 diary has **65 Bty, 2/15 Fd Regt (25-pdrs)**,
  with the column to Parit Sulong (p.58, p.43).
- **C_MERRETT** is noted as "Lt-Col Merrett (2/26 Bn)". The 2/19 diary has **Major Merritt with ~1 pl of 2/20 Bn** (p.27).
- The **16 A/Tk Bty** at Jemaluang in Dec 1941 (dec-p.119, dec-p.148) is probably the Australian 16 Bty of 2/4 A-Tk Regt.
  `C_16ATK` in units.csv has parent C_11DIV. It may be a different battery. It is not used in any stand.

No unit id is missing.
