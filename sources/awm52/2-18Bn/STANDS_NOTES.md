# Proposed changes to `analysis/stands/stands.csv` from the 2/18 Bn war diaries (AWM52 8/3/18/12, /13, /14)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.6); see `analysis/stands/CHANGELOG_awm52_2-18.md` for every change, the options chosen and
the proposals not applied. The text below is the proposal as written.

These are proposals only: stands.csv, units/* and docs/design/* have **not** been edited. Times are Malayan local time.

**Citation prefixes:**
- `awm52-2-18:pNN`: RCDIG1021328 (Jan–Feb 1942), PDF page.
- `awm52-2-18:dec-pNN`: RCDIG1021327 (Nov–Dec 1941).
- `awm52-2-18:map-pNN`: RCDIG1021329 (map).
- Others as in stands.csv: `jacar:<item>@<frame>`, `awm52-2-29:pNN`, `kirby1:NNNN`, `wig15:NNN`, `wig16:NNN`.

Each item says **field: current → proposed**, with the evidence. **Priority:** A = a fix to a number or time backed by the unit's own account;
B = adding a unit or a note; C = a new stand candidate.

**Caveat for every Jan–Feb item:** the Jan–Feb diary was compiled by Varley after the records were destroyed before the capitulation.
"times given cannot be guaranteed but are believed to be correct" (awm52-2-18:p36). Treat times as ±30 min, and as worse for 9 Feb.

## S31 Nithsdale Estate box ambush

- **(A) `start`: 1942-01-27T00:00 → 1942-01-27T00:15.** First fire on 9 Pl A Coy at 0015 (awm52-2-18:p7). The main event is the
  artillery/mortar concentration at **0315–0415**, followed by D Coy's attack at **~0515** (awm52-2-18:p7-8). If a single "contact" time is
  wanted, 0015 is the diary's.
- **(A) `end`: 1942-01-27T12:00 → keep.** "Shortly after midday" back at ~67 m.p. (awm52-2-18:p8-9). Bde stopped further commitment at
  0800 (Maj Fraser; awm52-2-18:p8). Note in `outcome_note`: "fighting effectively over ~0800; withdrawal by midday".
- **(A) `c_losses`: "92 casualties, mainly forward company (kirby1:5696)" → "92 (kirby1:5696) / 98 (awm52-2-18:p8); D Coy lost (Capt Edgley,
  Lts Gregg, Roberts missing; Lt Warden KIA; Lts Sulman, Schwenke missing) (awm52-2-18:p34); D Coy reformed from 16 Pl, the P&E pl and the
  Pnr/AA pl (awm52-2-18:p9)".**
- **(B) `j_losses`:** add "**2/18 claims 600 enemy casualties (awm52-2-18:p8)**; low confidence, no basis given".
- **(B) `att_men_lo/hi` 867–3525:** add to the basis "diary: about one enemy bn seen marching S by pls after dark 26 Jan; Bde reported 1000
  Japanese bombed on the Endau – Mersing rd (awm52-2-18:p7)". This is consistent with the lower bound.
- **(B) `att_arty_note` / `def_units`:** C_2_10FD is already there. Add "fire plan approved by Maj Kerr, A/CO 2/10 Fd Regt, two btys asked for;
  7-min concentration then barrage lifting 100 yds / 2 min as the signal for the attack; ~0745 tasks on J MG/mortar posns, 'excellent results'"
  (awm52-2-18:p7-8). Also add **C_2_10FDCOY** (Mersing bridge blown 2300 23 Jan; awm52-2-18:p5). Optional, since that belongs to S47.
- **(B) `alt_ja`:** add "J: Koba Det (55 Inf) 'breaks stubborn enemy 6 km N of Jemaluang' on the night of the 27th (jacar campaign_summary_to_31jan
  @0827) vs diary claim of 600 J casualties and Kirby 'so mauled'".
- **(B) `notes`:** "Box failed partly by C2: phones to B and D Coys were out until the barrage; D Coy (N end) last heard ~0345 and lost; the
  attack went in at ~0515, not on the plan" (awm52-2-18:p7-8). → R-C2-1, R-AMB-1.

## S34 Sarimbun / NW beaches

- **(A) `start` 1942-02-08T22:30: keep.** It now has diary support: "approx 2230" 14 Pl C Coy attacked on the left at the inlet 635238; runner
  at Bn HQ ~2400 (awm52-2-18:p16). This exactly matches the J crossing start 22:30 and 18 Div first wave 22:40.
- **(B) `att_arty_note`:** add "**2/18 diary: bombardment 0700–2330 8 Feb; C Coy average 55 shells/min, D Coy max 80/min, 8 Pl 67 in 10 min,
  Bn HQ 45 in 10 min; casualties light (slit trenches)** (awm52-2-18:p15)". The start conflicts with J fire for effect from 07:30
  (jacar:C14110761300@0948): put it in **`alt_ja`**: "C diary bombardment from 07:00 (awm52-2-18:p15) vs J fire for effect 07:30".
- **(B) `def_state`:** add "2/18: all lines to coys and arty cut 2130, line to Bde 2200; red-flare DF call unanswered; BELs not working; 30 Bty
  (2/15 Fd) night harassing fire not provided (awm52-2-18:p15-16)". → R-C2-1.
- **(A) `c_losses`:** "2/18 ~half reached bn perimeter; ~400 by afternoon 9th" → add "**2/18 diary: 37 offrs 826 ORs morning 8 Feb; 17/318
  at first light 9 Feb (Ama Keng); 20/357 night 9/10 incl. 14 attached** (awm52-2-18:p35)". This is a loss of ~530 of 863 in about 8 h, mostly
  dispersed or cut off; many returned later via Bde/Div HQ and GBD (awm52-2-18:p19-20, p36). → R-DISP-1.
- **(B) `outcome_note`:** add "2/18 details: 2 MLC × ~40 on the 8 Pl island 643257 driven off, then 8 Pl 15 cas to mortars and swam the
  R. Hantu; ~1 bn landed on 15 Pl (Hill 105) in parties of ~50 in close formation; 7 Pl (island 650260) and 10 Pl (Lt Cohen KIA) overrun;
  0130 A/B/C ordered back to Bn HQ; 2/10 Fd Coy (~200) under 2/18 (awm52-2-18:p16-18)".
- **(B) `def_units`:** add **C_2_10FDCOY** (~200 men under 2/18 command from 0130 9 Feb; awm52-2-18:p17).
- **(B) `notes`:** "J reported strength: 15 Pl faced 'at least one Bn'; 14 Pl met ~300 J at the original Bn HQ ~0500 (awm52-2-18:p17, p20)".

## S35 Tengah airfield – Bulim

- **(B) `outcome_note`:**
  - add "2/18: by a misunderstanding of a Bde order, Bn HQ under Maj Davis moved on to the NW corner of Tengah aerodrome ~0300, leaving the CO
    at Ama Keng with ~25 (awm52-2-18:p19)";
  - add "first-light counter-attack by A and C Coys and 2/10 Fd Coy LMGs at Hill 75 (669231), then forced SSE over ~4 h (awm52-2-18:p20)";
  - add "Lt-Col Assheton (CO 2/20) killed by LMG fire near Malayan Farms ~673213 about midday (awm52-2-18:p21)";
  - add "midday order to Bulim; 2/29 counter-attack on Ama Keng with a 2/18 jumping-off line at 672208 cancelled because J already held it
    (awm52-2-18:p21)".
- **(B) `j_losses`:** add "2/18 carriers caught an enemy coy in close formation on the aerodrome, 'few escaped' (awm52-2-18:p21); dawn 10 Feb,
  carriers + Bde armoured car ambushed 2 J coys within 100 yds at the road block 691192, 'very heavy casualties' (awm52-2-18:p22)". Low
  confidence on numbers.
- **(B) `def_units`:** add C_MERRETT? Merrett's 25 of 2/20 joined the 2/18 CO ~1130 (awm52-2-18:p20). Optional. Also C_FMSVF (FMSVR detachment
  at Bulim, awm52-2-18:p21) and C_2_19AIF (Maj Cousens' 90 men, awm52-2-18:p21).
- **(B) `notes`:** the "2/18 carriers ambushing 2 J coys" text now has its cite: awm52-2-18:p22. The diary's own-artillery shelling of the 2/18
  area "0535 [?]" for 30 min (awm52-2-18:p22) coincides with 2/29's 0535 move off (awm52-2-29:p143); this supports the current `end`.
- **Do not change `start`/`end`.** The diary's Bulim arrival "1300 [?]" (awm52-2-18:p20) fits the existing Bulim timing.

## S37 Jurong Line

- **(B) `outcome_note`:** add "2/18 withdrew from Bulim before first light (conference with Pond 0300), to 12 m.p. 717193 then 11 m.p. 733195
  inside 12 Ind Bde; Argylls and 2/29 reported forced back to 12 m.p.; 1100 CO with Brig Paris moved Bn to Bukit Panjang 736188 to meet the
  threat on 2/29's S flank; then Reformatory ~1500 (awm52-2-18:p21-22)". This supports the "abandoned piecemeal, brigadiers' own initiative"
  coding.
- **(B) `def_units`:** add **C_2_18AIF** (it was in the Jurong-line area on 10 Feb).

## S41 Holland Road arc

- **(A) `def_men_lo/hi` 1100:** add to the basis "2/18: 20/311 night 10/11; **9 offrs 158 ORs during 11 Feb**; 19/255 night 11/12; 29/462 incl.
  11/201 attached night 12/13 (awm52-2-18:p35)". 1100 for the arc is plausible only with 2/29 and 2/4 MG counted.
- **(B) `outcome_note`:** add:
  - "11 Feb: feature 127 (756130), two attacks (~0800 and ~1300[?]); of 71 with Capt Griffin only 22 came out (awm52-2-18:p23-24)";
  - "12 Feb: Hill 130 (761126) occupied 1400, mortared 1450, lost 1520 (Lt Gibson wounded) (awm52-2-18:p25-26)";
  - "1810 J on left flank; A+D under 60 men; artillery refused as too close to Robertson's force; 2/10 Fd barrage (Schulte) 'several hundred
    shells'; general withdrawal ordered 2200, moved 2300 (awm52-2-18:p27-28)".
- **(A) `end`:** 1942-02-12T20:00 → **1942-02-12T23:00** (or note it). The withdrawal was ordered 2200 and the Bn moved 2300 (awm52-2-18:p28).
- **(B) `def_units`:** add C_2_10FD (barrage 12 Feb) and C_2_12FDCOY (A/T mines on Holland Rd 13 Feb, awm52-2-18:p29). Optional.
- **(B) `alt_ja`:** none new. J 18 Div waiting for artillery on 12 Feb (already coded) fits the diary's "quietness ... during the morning and
  early afternoon" of 12 Feb (awm52-2-18:p25).

## S47 Mersing

- **(B) `demolition`:** add "Mersing bridge blown by 2/10 Fd Coy 2300 23 Jan (awm52-2-18:p5)". Add **C_2_10FDCOY** to `def_units`.
- **(B) `outcome_note`:** add "21 Jan 1135 2/20 pl in contact N of the Mersing R.; mines failed to explode because of the wet (awm52-2-18:p4)".
  → R-BRG-1 / obstacles.
- **(B) `def_men_basis`:** 2/18 strength before contact: 39 offrs / 905 ORs effective, w.e. 27 Dec 41 (awm52-2-18:dec-p104; dec-p101); 968 all
  ranks incl attached on 2 Dec (dec-p70).
- **(B) `notes`:** 2/18 was not at Mersing town. Its Op Order No.1 (6 Dec) put it in the **Palm Beach area**, K. Jemaluang to 86 Cove 865450,
  with "a perimeter defence of vital ground from which there will be no withdrawal" (dec-p142). 2/20 held Mersing. The Bn's map of 31 Dec
  (map-p2) is of this position. On 21–22 Jan A Coy went to the Anglo-Johore estate 8244 and the Bn to Nithsdale, so for S47 2/18 is a depth unit.
- **(B) `alt_ja`:** add "J: Koba Det reaches NW side of Mersing 24 Jan (jacar campaign_summary_to_31jan@0827) vs first contact N of the river
  1135 21 Jan (awm52-2-18:p4)".

## New stand candidate (C)

**AIF perimeter, Holland Rd – Buona Vista Rd (22 Aus Bde), 13–15 Feb.** Proposed fields:
- `stand_id`: S5x; `name`: "Buona Vista – Holland Rd perimeter (22 Aus Bde)"; `axis`: singapore; `place`: "Holland Rd / Buona Vista Rd,
  2/18 Bn HQ 786114".
- `start`: 1942-02-13T00:30; `end`: 1942-02-15T20:30.
- `def_units`: C_22AUSBDE;C_2_18AIF;C_2_20AIF;C_2_29AIF;C_2_4MG;C_2_12FDCOY. `def_men_lo/hi`: 2/18 with attached 490–495 (awm52-2-18:p35);
  brigade total unknown.
- `def_state`: exhausted. `att_units`: J_18DIV [? or J_5DIV; check the boundary]. `outcome`: surrendered.
- `outcome_note`:
  - 13 Feb 1700 attack on the right; 2/26 and Gordons lost and regained ground;
  - 14 Feb heavy mortaring; a J patrol with a captured map of 2/18 dispositions shot;
  - 15 Feb 1230 two field guns over open sights (5 k, 13 w);
  - cease fire 2030 (awm52-2-18:p29-34).
- `c_losses`: "2/18 island total 415 battle cas (awm52-2-18:p35)". `night`: mixed. `conf`: med. `notes`: "ends by capitulation; censor".

Only propose adding it if the stand set needs an AIF-sector censored stand beside S45.

## Outcome questions (not to apply)

- S31 `outcome` withdrew_ordered: the diary confirms the withdrawal was by Bde order at 0800 (awm52-2-18:p8), but D Coy was destroyed. J
  says it broke the enemy (jacar campaign_summary_to_31jan@0827). The question is whether to call it a partial ambush success with heavy own
  loss, not whether the coding is wrong.
- S34 `outcome` broken: the diary fits this (coys ordered back 0130, HQ displaced). No change.

## Strength rows for `units/strength_manual.csv`

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_18AIF,1941-12-02,awm52-2-18:dec-p70,add,968,reported,stated,h,"unit strength incl attached personnel after 5 offrs 116 ORs from GBD",2/18 Bn
C_2_18AIF,1941-12-27,awm52-2-18:dec-p104;awm52-2-18:dec-p101,add,944,reported,stated,h,"W.3008/3009 effective strength w.e. 27 Dec: 39 offrs + 905 ORs",2/18 Bn
C_2_18AIF,1942-01-27,awm52-2-18:p8,add,98,after_loss,stated,m,"Nithsdale: loss of 98 from the Bn (casualties, not strength); Kirby 92",2/18 Bn
C_2_18AIF,1942-02-08,awm52-2-18:p35,add,863,reported,approx,h,"morning 8 Feb, NW coast posns: 37 offrs 826 ORs",2/18 Bn
C_2_18AIF,1942-02-09,awm52-2-18:p35,add,335,after_loss,approx,m,"first light 9 Feb, Ama Keng: 17 offrs 318 ORs",2/18 Bn
C_2_18AIF,1942-02-09,awm52-2-18:p35,add,377,reported,approx,m,"night 9/10 Bulim: 20 offrs 357 ORs incl 14 ORs attached",2/18 Bn
C_2_18AIF,1942-02-10,awm52-2-18:p35,add,331,reported,approx,m,"night 10/11 Reformatory Rd: 20 offrs 311 ORs incl 14 attached",2/18 Bn
C_2_18AIF,1942-02-11,awm52-2-18:p35,add,167,after_loss,approx,m,"day 11 Feb Reformatory Rd: 9 offrs 158 ORs incl 14 attached (A, B and part of HQ out of touch)",2/18 Bn
C_2_18AIF,1942-02-11,awm52-2-18:p35,add,274,reported,approx,m,"night 11/12 astride Holland Rd: 19 offrs 255 ORs incl 11 attached",2/18 Bn
C_2_18AIF,1942-02-12,awm52-2-18:p35,add,491,reported,approx,m,"night 12/13 Buona Vista Rd: 29 offrs 462 ORs incl 11/201 attached (2/20 composite coy, AASC pl etc.)",2/18 Bn
C_2_18AIF,1942-02-14,awm52-2-18:p35,add,494,reported,approx,m,"night 14/15: 30 offrs 464 ORs incl 9/203 attached",2/18 Bn
C_2_18AIF,1942-02-15,awm52-2-18:p34,add,359,reported,stated,h,"at cease fire: 2/18 22 offrs 227 ORs + attached 7 offrs 103 ORs (p.35 has 339 ORs, a discrepancy)",2/18 Bn
```

## Rule-ledger evidence

- **R-AMB-1:** Nithsdale is a planned box ambush of a marching column (one bn let through, then blocked, artillery concentration as signal).
  It became a night fight once the J found A Coy at 0015. The concentration came at 0315 and the attack at 0515. Claim 600 J for 98 own; the
  attacking coy was lost. Bde forbade reinforcement and withdrawal was on timetable (awm52-2-18:p6-9). Carrier ambushes 9 and 10 Feb: J coys
  in close order on roads, fire held to <100 yds (awm52-2-18:p21-22).
- **R-C2-1:**
  - Nithsdale: phones to B and D Coys out until the barrage, D Coy lost after 0345 (p.7-8).
  - Sarimbun: all lines cut 2130–2200, the red-flare DF signal unanswered, BELs out (p.15-16).
  - The Bn HQ move misread from a Bde order (p.19).
  - 12 Feb artillery refused for proximity (p.27).
  - 15 Feb HQ RAA permission delays (p.33).
  - Dec: the DF procedure was **one red Very light plus telephone** (dec-p145): the island failure is the failure of exactly this procedure.
- **R-DISP-1:** 863 → 335 → 377 → 331 → 167 → 274 → 491 in a week (p.35). Varley: troops cut off "were invariably collected by Bde.HQ. and
  Div.HQ., sent forward to rejoin unit or ... re-organised into composite forces" (p.36). O'Brien's party to Rear Bde HQ and GBD with ~40 2/18
  (p.19-20).
- **R-WEAR-1:** C cohesion: A + D combined under 60 men by 12 Feb (p.27); final 2/18 strength 249 of 863 (p.34-35); 415 battle casualties, 193
  of them missing (p.35).
- **R-BRG-1:** Mersing bridge blown 2300 23 Jan (p.5); rail bridge 781112 blown 0600 14 Feb (p.30). Mines failed in the wet on 21 Jan (p.4)
  and were set off by animals in Dec (dec-p74-75): obstacle decay.
- **R-TIME-1:** the island break-in came at night (2230). The Nithsdale fight was at night (0015–0800).
- **R-FOG-1:** Op Order No.1 expected 3+ bns and AFVs astride the Jemaluang river (dec-p142); the blow fell elsewhere (Endau – Mersing road,
  then the west coast).
