# Proposed changes to `analysis/stands/stands.csv` from the 2/15 Fd Regt war diary (AWM52 4/2/15/4)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.14); see `analysis/stands/CHANGELOG_awm52_2-15fd.md` for every change, the options chosen and
the proposals not applied (the 14 Jan Gemencheh item went to S22, not S23; the J '8 x 25-pdr' to S26 `def_atk_guns`, not `alt_ja`; C_65BTY added
to S25-S27; the 600 'average' strength row and the S46 friendly-fire note not applied). The text below is the proposal as written.

Citations use `awm52-2-15fd:pNN`, where NN is the PDF page (see `README.md` and `transcript.md`). Times are Malayan local time. Each item
gives **field: current → proposed** and then the evidence.

Priority:
- **A**: a fix to a number, a time or a unit list, backed by the regiment's own account.
- **B**: adding a unit or a note.
- **C**: a new stand candidate.

**Caveat for every Jan–Feb item.** The regimental diary and the 29, 30 and 65 Bty diaries were all written up in captivity, Feb–Mar 1942. Their times are
approximate, and their round counts are troop totals, often marked "approx.". The 29 Bty and regimental daily per-troop figures were reconstructed from phase totals (README (e)).

**Unit ids.** C_2_15FD exists. **There are no battery-level ids** (29, 30 and 65 Fd Btys). In particular, 65 Bty fought under 45 Ind Bde at Muar, Bakri and Parit Sulong,
apart from RHQ. If battery ids are wanted, they would be C_2_15FD_29, C_2_15FD_30 and C_2_15FD_65, with parent C_2_15FD. That is a units/ decision and is not proposed here.
Every other id used below already exists: C_2_10FD, C_122FD, C_45BDE, C_4_9JAT, C_12BDE, C_44BDE, C_22AUSBDE, C_27AUSBDE, C_2_18AIF, C_2_19AIF, C_2_20AIF, C_2_26AIF,
C_2_29AIF, C_2_30AIF and C_2GORDON.

## Segamat front (27 Aus Bde)

**S23 Gemas: 2/30 Bn forward position (A)**
- `def_atk_guns`: "... + 30 Bty troop over open sights (wig11:523, 603)" → **add "C Tp 30 Bty 2/15 Fd: 4 x 25-pdr at 693290 in the 2/30 Bn area,
  slightly forward of A Coy; with the A/Tk guns on the road it engaged ~16 tanks over open sights at ~11:30, 'approx 6 destroyed or seriously
  damaged' (a joint claim)"** (awm52-2-15fd:p91; awm52-2-15fd:p139-140). D Tp (4 x 25-pdr) and BHQ were moved back to Batu Anam (862276) about midday (p.91; p.139).
- `c_losses`: add **"2/15 Fd C Tp: 3 x 25-pdr left bogged in flooded pits (breech blocks and sights removed), 1 gun and 1 trailer saved; a tractor, BS van
  and MC destroyed by dive-bombing, mortar and SA fire; Sgt Munro and Gnr Bertram wounded"** (awm52-2-15fd:p91; awm52-2-15fd:p140; awm52-2-15fd:p156). This agrees with 2/30 ("one 25-pdr saved").
- `notes`: add **"14 Jan: the S. Gemencheh bridge was blown, but the 30 Bty FOO's line had been cut by the enemy advance guard, and the repair parties were ambushed by MGs
  sited at the breaks; the planned CP/HF tasks on the bridge were never fired (awm52-2-15fd:p90-91; awm52-2-15fd:p139). 15 Jan rds: C 150, D 200 (p.99; p.140)"**.
  This is the clearest example in the record for R-C2-1 and R-AMB-1.
- `start` 08:00: keep. 2/15 gives only "morning" for the counter-attack and "1130 approx" for the tank attack (p.91). Compare 2/30's 08:00 medium tank.
  The tank attack was probably a second wave; the 2/15 time is a recollection.

**S24 Batu Anam / Paya Lang (B)**
- `def_units`: add **C_2_15FD**. 29 Bty (A and B, 8 x 25-pdr) was W of Batu Anam from 14/15 Jan and 30 Bty's D Tp was at 862276. C Tp came into the line with 18-pdrs on 17 Jan
  (awm52-2-15fd:p91; awm52-2-15fd:p129-130; awm52-2-15fd:p140).
- `notes`: add **"2/15 Fd, 15–18 Jan: predicted HF and CP on Gemas, its bridges and the river line (29 Bty 3,200 rds; 30 Bty 3,165, D Tp 1,035 on the 16th); first enemy shelling of the
  battery areas ~03:00 16 Jan; D Tp DF in front of 2/30 at first light 18 Jan (1,243 rds); B Tp drove off motor-cyclists on the Gemas road 17:00 18 Jan; OPs lost to infiltration at
  last light 18 Jan; contradictory Bde withdrawal orders that night; 1 tractor, 2 trailers and 1 MC lost bogged"** (awm52-2-15fd:p91-92; awm52-2-15fd:p130; awm52-2-15fd:p140).
- `end` 06:00 19 Jan: keep. 29 Bty reached the Genuang harbour ~02:00 19 Jan; 30 Bty was in its new positions E of Segamat "before daylight" (p.131; p.140).

## Muar, Bakri and Parit Sulong (65 Bty with 45 Ind Bde)

**S25 Muar river line (B)**
- `def_atk_guns`: (empty) → **"65 Bty 2/15 Fd: 8 x 25-pdr (E Tp split, R Sec at Jorak, L Sec at the river mouth; F Tp 2000 yd S of the river); 1 F Tp gun (Sgt Barton) in the A/Tk role at
  the E entrance of the town 16 Jan; guns over open sights against boats and landing craft"** (awm52-2-15fd:p208; awm52-2-15fd:p210).
- `c_losses`: add **"65 Bty: 1 x 25-pdr and 3 of its detachment (Sgt Buckman) lost in an ambush on the Muar–Bakri road ~08:00 16 Jan"** (awm52-2-15fd:p210).
- `notes`: add **"65 Bty first saw the enemy moving S to the Muar ferry at 11:00 15 Jan; F Tp 920 rds, E 100, that day. 16 Jan: F Tp and 2 guns over open sights turned back ~40 power
  landing craft; the battery left Muar at 20:30 16 Jan; E Tp R Sec supported the unsuccessful 4/9 Jats counter-attack from Jorak and fired 64 rds on the position just vacated"** (awm52-2-15fd:p209-211).
  The battery left Muar 3½ h after the coded `end` of 17:00 16 Jan; see the Outcome questions.

**S26 Bakri (A)**
- `def_atk_guns`: add **"65 Bty (7 x 25-pdr after 16 Jan): 3 F Tp guns in an A/Tk position on the road just S of the Bakri road junction 17–18 Jan (Lt Withycombe) until relieved by 2 British
  2-pdrs; Sgt Tate's gun at the junction 18 Jan; on 19–20 Jan one gun in the A/Tk role at each end of the column"** (awm52-2-15fd:p211; awm52-2-15fd:p213).
- `att_arty_note`: (empty) → **"accurate J counter-battery fire on F Tp at Bakri Police Station ~01:00 19 Jan, after a recce aircraft had circled the position for 2 h: 1 gun out of action by a direct hit,
  trailer burnt, 4 casualties; troop withdrew 01:30"** (awm52-2-15fd:p212). 2/19 has "direct hit on a 25-pdr of 65 Bty" in shelling from 24:00 on 19/20 Jan
  (awm52-2-19 events, p.20; p.40). This is either a second hit or a one-day dating difference, so flag it.
- `c_losses`: add **"65 Bty BC Maj W.W. Julius mortally wounded when a dive bomber hit 45 Bde HQ ~11:00 19 Jan; 3 of his escort killed at the 98 MP road block"** (awm52-2-15fd:p212; awm52-2-15fd:p196).
- `notes`: add **"65 Bty rds: 17 Jan E 320, F 496; 18 Jan 305/610; 19 Jan 300/374 (incl. a predicted task from a clearing 400 yd E at 18:30 covering 2/29's withdrawal from W of the X-rds);
  gunners manned 2 borrowed Indian 3-in mortars (~200 rds) at 17:00 19 Jan; a battery of 122 Fd Regt came onto the BHQ padang at 01:00 19 Jan and left before first light for Yong Peng"**
  (awm52-2-15fd:p211-213). C_122FD exists; **do not add it to `def_units`** (no firing recorded).
- `alt_ja`: add **"J estimate '8 x 25-pdr' (jacar:C14110760100@0896-0897) = 65 Bty establishment of 2 troops x 4; 7 after the 16 Jan ambush (awm52-2-15fd:p210)"**. This agrees with the J estimate and so is a confirmation, not a conflict.

**S27 Parit Sulong (A)**
- `def_atk_guns`: add **"65 Bty: one 25-pdr in the A/Tk role on the road at each end of the perimeter; an E Tp gun (Sgt Maher [?]) sent ~½ mi back to an A/Tk post bogged with its tractor and was
  abandoned when a tank fired on it, after which Sgt Barton's gun destroyed the tank; night 21/22 Sgt Tate's gun destroyed a tank at 40 yd and forced others back"** (awm52-2-15fd:p214).
  The current 2/19 text has Tate at 30 yd; keep both ranges.
- `c_losses`: add **"65 Bty: all 8 x 25-pdr lost 16–22 Jan (1 ambushed, 1 CB hit, 1 bogged 21 Jan, 1 knocked out from the flank by a tank in the rubber 22 Jan, the rest disabled at 10:00 22 Jan);
  65 Bty casualties 30.12.41–25.1.42 7 offrs + 84 ORs, incl. 13 KIA, 8 MBK, 42 missing (4 offrs); ~40 failed to reach Yong Peng by 23:00 23 Jan"** (awm52-2-15fd:p214-215; awm52-2-15fd:p196-198).
  This matches J's "8 field guns" captured (jacar:C14110760300@0911).
- `j_losses`: add **"65 Bty claims 2 tanks destroyed by 25-pdrs 21 Jan (Barton by day, Tate by night)"** (awm52-2-15fd:p214).
- `alt_ja`: add **"J: British artillery silenced evening 21 Jan (jacar bakri/ pocket row) vs 65 Bty firing E 40 and F 150 rds on 22 Jan, incl. against tanks on the road, before the guns were disabled at ~10:00"**
  (awm52-2-15fd:p214-215).
- `end` 09:30 22 Jan: keep. 65 Bty left the perimeter at 10:00 "after ensuring that all possible equipment had been rendered useless" (p.215).

## Withdrawal through Johore (27 Aus Bde)

**S46 Ayer Hitam north approach (B)**
- `def_units`: add **C_2_15FD**. 30 Bty (C 18-pdr at 56 MP from 25 Jan; D 25-pdr at 57 MP) fired HF on the 2/30 Bn front on 24–25 Jan, and one C Tp section stayed at 56 MP to cover the infantry withdrawal
  after dark on 25 Jan (awm52-2-15fd:p141; awm52-2-15fd:p92). 25 Jan rds: C 46, D 30 (p.141; regimental table D 36, p.99).
- `notes`: 2/26 Bn was shelled at 15:00 on 25 Jan by fire that "sounded like 25-pdrs" (awm52-2-26:p139). 30 Bty's D Tp was firing HF that day. This could be friendly fire, but the evidence is low; note it only.

**S33 Namazie Estate (B)**
- `notes`: add **"30 Bty in roadside positions in the jungle defile (C 41 MP, D 40 MP) 26–27 Jan; 30 BHQ and C Tp wagon lines bombed afternoon 27 Jan (Lt Hingst killed, 3 ORs wounded); D Tp stayed
  after dark to fire on the Simpang Rengam junction while 2/26 and the Gordons withdrew, with the battery running traffic control on the road; 29 Bty 26–27 Jan A 750, B 760 rds, claiming 'heavy casualties on advancing enemy
  infantry' 26 Jan; Capt Rabett mortally wounded 26 Jan"** (awm52-2-15fd:p93; awm52-2-15fd:p132; awm52-2-15fd:p141-142).
- `att_arty_note`: add **"J field gun located by the 2/26 LO after dark 28 Jan engaged by D Tp at 12,875 yd (super charge, 10 rds); no further fire from it"** (awm52-2-15fd:p142).

**S54 30 MP trunk road N of Kulai (A)**
- `notes`: add **"29 Bty LO Lt Watson's truck overran 2/26 and met a large enemy party at 30¼ MP: Bdr Wall and Gnrs Sexton and Everson missing believed killed; a No.7 director and a map marked with the CP and troop positions
  lost ('the first information our infantry had of the proximity of the enemy'). 29 Bty fired all day on 2/26 requests and claims an attack 'in brigade strength' repulsed in a few minutes; a load of wet AASC charges
  forced +500 yd on all ranges; timed programme on predicted tasks until 22:00 from Lee Pineapple (22 MP) to cover the withdrawal. Rds 29 Jan: A 1,200, B 1,200 (~250 each covering the withdrawal). 30 Bty stayed in harbour at Kulai all day"**
  (awm52-2-15fd:p93; awm52-2-15fd:p132-133; awm52-2-15fd:p141).
- `att_men_basis` (or `notes`): 29 Bty's "brigade strength" supports 2/26 Narrative 4's "at least one Bde" and conflicts with the log's "approx one Bn". It is a gunner's estimate, so do **not** change att_men_lo/hi.
- `end` 19:15: keep. Note that the artillery fired until 22:00 and that the stand ends with the infantry withdrawal.

## Singapore Island

**S34 Sarimbun / NW beaches (A)**
- `c_losses`: "2/15 Fd Regt lost 8 guns (kirby1:6458)" → **"2/15 Fd Regt lost 8 guns: 4 x 25-pdr (D Tp), 3 x 18-pdr Mk IV (C Tp), 1 x 4.5-in how (G Tp), with 3 tractors, 3 BS vans and 2 MC
  (kirby1:6458; awm52-2-15fd:p96; awm52-2-15fd:p123; awm52-2-15fd:p146)"**. Cause: the tractors had been destroyed by the 8 Feb shellfire and the guns were bogged in sodden pits. The D Tp mobile section was overrun before 02:30 9 Feb.
- `att_arty_note`: add **"2/15 Fd: intense bombardment from ~09:00 (30 Bty) / ~12:00 (29 Bty) 8 Feb; by nightfall communications with batteries mostly by DR; J types identified as 75 mm, 105 mm, 5.9-in and a high-velocity
  'Bofors'-type gun firing bursts at C Tp whenever the sight lamps were lit"** (awm52-2-15fd:p96; awm52-2-15fd:p133; awm52-2-15fd:p145-147).
- `notes`: add **"DF: 29 Bty saw a green then a red flare on the 2/19 right flank ~22:00 and fired CDF serial 1 (633237–636234), then all 4 CDF belts 100–200 yd offshore; OPs neutralised, 'BELS did not function', LO line
  intermittent to ~02:00. 30 Bty (for 2/18 and 2/20) 'never received' a general DF call and fired almost continuously 20:00–03:00 on LO requests and RHQ CP/HF tasks. Rds: A 1,624, B 1,560; 30 Bty C/D ~75% of 550/800;
  G Tp ~700 (02:30–05:30 9 Feb, after being cut off by landings down the S. Kranji); F Tp 100. Ammunition was limited to 10 rds per gun per day on 4–7 Feb and many 2/18 and 2/20 requests were refused"**
  (awm52-2-15fd:p95; awm52-2-15fd:p133-134; awm52-2-15fd:p137; awm52-2-15fd:p144; awm52-2-15fd:p158; awm52-2-15fd:p188).
- `end` 10:00 9 Feb: keep. The 2/15 withdrawal order is given as 03:00 (29 Bty appendix), ~04:00 (regimental diary) and 05:00 (29 Bty narrative) (p.96; p.134; p.137). It concerns the guns, not the infantry.

**S35 Tengah airfield – Bulim (B)**
- `notes`: add **"2/15 Fd 9 Feb: 29 Bty predicted fire on the Tengah area (A 100, B 80) from off Panjang Rd; G Tp at 13 MP and E Tp on Emergency Rd covering Tengah, and 30/65 Btys S of Jurong Rd covering Bulim, did not fire;
  the 30 Bty harbour was shelled (5.9-in) and bombed (1 killed)"** (awm52-2-15fd:p96; awm52-2-15fd:p134; awm52-2-15fd:p147; awm52-2-15fd:p188). C_2_15FD is already in `def_units`; keep it.

**S36 Kranji – Causeway sector (B, low)**
- `notes`: add **"A pencil DF table filed in the 2/15 Fd diary for 21:00 9 Feb – 07:00 10 Feb ('obtained from Capt Rowell [?] and CPOs subsequent to Diary compiled by 2/10 Fd Regt') has 5 troops (C–G) firing on Kranji pier,
  the mouth of the S. Mandai and the N end of the Causeway, 2,050 rds in all. It cannot be 2/15's (its C/D Tps had no guns after 8/9 Feb, and its E/F/G fired from Bukit Panjang), so it is probably 2/10 Fd Regt's record; check against the 2/10 diary"**
  (awm52-2-15fd:p119; awm52-2-15fd:p121). C_2_10FD is already in `def_units`.

**S38 Bukit Panjang – Bukit Timah road (B)**
- `notes`: add **"2/15 Fd was ordered late on 10 Feb to support a 12 Ind Bde attack W of the main road at 18:00 (with further attacks at 09:00 and 18:00 next day). Orders reached the batteries minutes before zero; 30 Bty's BC found at 12 Ind Bde HQ (mosque near Panjang village)
  that the attack had not taken place and that the brigade was 'far below anticipated strength'; 30 BHQ was driven from its position by SA fire at close range and the battery halted S of Bukit Timah village until ~03:00 11 Feb"**
  (awm52-2-15fd:p97; awm52-2-15fd:p148-149). No fire was recorded, so **do not add C_2_15FD**.

**S41 Holland Road arc (22 Aus Bde) (A)**
- `def_units`: add **C_2_15FD**. 29 Bty (A, B and F Tps, 12 x 25-pdr, from Stevens Rd, Cuscaden Rd and Tanglin Hill) fired on "targets in front of 22nd Bde in the Reformatory Rd area" from the morning of 11 Feb, ~10,700 rds in
  ~40 h on 11–12 Feb. 30 Bty (E and G, 9 x 4.5-in how) moved to Pierce/Holland Rds "to support 22 Aust Inf Bde Group" and fired 892 rds, mainly after dark, on 12 Feb (awm52-2-15fd:p97; awm52-2-15fd:p135; awm52-2-15fd:p150; awm52-2-15fd:p190).
- `notes`: add **"the AASC stopped delivering ammunition 11 Feb and the gunners drew it from the BOD with their own trucks; the remaining 18-pdr in the A/Tk role at the Holland–Pierce Rd corner from 12 Feb; G Tp mortared twice the night 12/13 after a white flare lit the position"**
  (awm52-2-15fd:p97; awm52-2-15fd:p135; awm52-2-15fd:p150).
- Cross-reference, **not to apply** until it is located: JACAR 11 Inf 3 Coy at Hill 130 (~1 km W of the racecourse) lost 20 men on 12 Feb, 18 of them to shell splinters, and saw tanks counter-attack "close behind an artillery concentration" (jacar 11inf_3coy_1942 events 1611-1620).
  If Hill 130 falls in S41's arc, the 2/15 fire is a candidate source. 2/10 Fd and British regiments are other candidates.

**S42 Nee Soon road junction**: no 2/15 evidence; no proposal.

**S53 Mandai Rd – Woodlands Rd junction (B)**
- `notes`: add **"2/15 Fd, 27 Bde's own field regiment on the mainland, had been with 22 Aus Bde since 31 Jan; on 11 Feb its 4.5-in hows were at Hospital Hill and Holland Rd and 'remained out of range' and its 25-pdrs were firing on the Reformatory Rd front, so no 2/15 fire was available to 2/30 here"**
  (awm52-2-15fd:p94; awm52-2-15fd:p97; awm52-2-15fd:p149). This supports the stand's "no artillery".

## No new stands

The diaries give no further action with a start, an end, units and an outcome that is not already a stand. One possible candidate (**C**) is **Bukit Pasir, 17 Jan**: 65 Bty's E Tp right section and the 4/9 Jats, with the enemy engaged over open sights at 1000 yd at 15:00 and a withdrawal ordered at 16:00 (awm52-2-15fd:p211).
It has no end time and the outcome is unclear, so I do not propose it.

## Outcome questions (not to apply)

- **S25** (`broken`, end 17:00 16 Jan). 65 Bty held Muar town, turned back ~40 landing craft and left only at 20:30 on 16 Jan in good order (awm52-2-15fd:p210). Did the river line "break", or was it given up by order after the
  battalions forward were overrun? The battery's experience is of an orderly evacuation.
- **S23** (`withdrew_ordered`). 2/15 says the tank attack "was beaten off" before the withdrawal (p.91). This is consistent with the current outcome.
- **S54** (`withdrew_ordered`). 29 Bty claims an attack "in brigade strength" was repulsed in a few minutes (p.132). This is consistent with the current outcome.

## Strength rows for `units/strength_manual.csv` (action=add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_15FD,1941-11-30,awm52-2-15fd:p38;awm52-2-15fd:p40,add,579,reported,stated,h,"AF W.3008/W.3009: 30 offrs + 549 ORs effective (est 33 + 560); 28 ORs detached",2/15 Fd Regt
C_2_15FD,1941-12-07,awm52-2-15fd:p86;awm52-2-15fd:p89,add,585,reported,stated,h,"35 offrs + 550 ORs; first return at war stations (Jemaluang/Kluang)",2/15 Fd Regt
C_2_15FD,1941-12-07,awm52-2-15fd:p86;awm52-2-15fd:p89,add,593,establishment,stated,h,"establishment 33 offrs + 560 ORs (3 btys from 30 Dec 41)",2/15 Fd Regt
C_2_15FD,1941-12-28,awm52-2-15fd:p74;awm52-2-15fd:p75,add,592,reported,stated,m,"35 offrs + 557 [?] ORs; last return in the file; +3 offrs +64 ORs reinforcements 6/7 Jan (p.90)",2/15 Fd Regt
C_2_15FD,1942-02-14,awm52-2-15fd:p105,add,600,reported,approx,m,"RMO: weekly wastage expressed against 'an average of 600 personnel in the Regt' 8 Dec 41 - 14 Feb 42 (a base for percentages, not a count)",2/15 Fd Regt
```

Losses that the strength timeline can use (all battle, to 15 Feb): KIA 19, DOW 4, MBK 11, missing 100, WIA 57, plus 1 died of illness, total 193, 15 of them officers (awm52-2-15fd:p103). 75% of the battle casualties were in 65 Bty (p.105).
Weekly battle and missing wastage on a base of 600: week to 24 Jan 9.7% + 6.7%; week to 14 Feb 2.5% + 7.2% (p.105). I propose no after-loss row, because no count was taken after 28 Dec.

## Rule-ledger evidence

- **R-C2-1 (communications and fire support).**
  - 14 Jan: no fire on the S. Gemencheh bridge because the FOO line was cut (p.90-91; p.139).
  - Mainland: W/T and R/T "never successfully employed", owing to jamming and range (p.91).
  - Island: wireless worked by day only (p.95).
  - 8/9 Feb: 30 Bty "never received" a general DF call (p.158). 29 Bty's LO line was intermittent to ~02:00, after which fire stayed on the 4 pre-registered CDF tasks (p.137). By nightfall all communication with the batteries was by DR (p.96).
  - Verey relay planned but "not resorted to in any instance" (p.109).
  - Suggested parameter: if the line to an FOO is cut, the battery can fire only on pre-registered tasks, on a timed programme or on a runner's request, with a delay of hours.
- **R-AMB-1.** MGs were sited at the line breaks to ambush the repair parties (p.91). Buckman's gun was ambushed on the move (p.210). The LO truck drove into the enemy at 30¼ MP (p.132).
- **R-CBT-2 (anti-tank).** 25-pdrs and 18-pdrs used against tanks:
  - Gemas: "approx 6 of ~16" tanks, shared with the 2-pdrs, over open sights (p.91).
  - Parit Sulong: 2 tanks, one at 40 yd; but 2 guns were lost to tanks, one to a tank on the flank in the rubber (p.214).
  - 18-pdr in the A/Tk role on Pierce Rd (p.150).
  - Muar: 25-pdrs over open sights against ~40 landing craft (p.210).
- **R-WEAR-1.**
  - Mechanical: 3 of 4 C Tp 18-pdrs out of action after 15 rds (17 Jan) and 2 again after the 28 Jan firing (pp.91, 93, 140-141).
  - Ammunition defects: wet AASC charges (+500 yd, 29 Jan), D Tp muzzle prematures (30 Jan, 1 wounded) (pp.93, 143).
  - Near misses put 2 guns out of action with dirt (26 Jan, p.132).
  - Sick evacuations rose from 0.3%/week before 8 Dec to 2.2–4.3%/week in Jan–Feb: 133 in all, 52 of them malaria (p.105).
- **R-DISP-1.**
  - 65 Bty broke up into groups at 10:00 22 Jan; ~40 had not arrived by 23:00 23 Jan (p.215). Of 20 "wounded and returned to unit", 17 are dated 23 Jan, the day they reached the ADS, and several returned to duty by 11–23 Feb (p.198).
  - 30 Bty: 19 men missing on 14 Feb, all of them gunless C and D Tp men used as perimeter guards (p.156).
- **R-FOG-1.**
  - 18/19 Jan: three changes of order in one night, with equipment lost in the mud (p.92).
  - 10 Feb: the RHQ map showed 12 Ind Bde holding Bukit Panjang and 27 Bde holding to the Causeway, "far from the true facts" (pp.97, 148-149).
- **R-AIR-1.**
  - Bombing killed Lt Hingst (27 Jan) and mortally wounded Maj Julius (19 Jan).
  - But guns in open positions with natural camouflage were "not discovered" on 28 Jan despite considerable firing (p.142).
  - Mobile sections were used from 4 Feb so that the main positions would not be given away (p.95, 144).
  - At Bakri a recce aircraft over F Tp was followed by accurate CB fire (p.212).
- **R-TIME-1.** For the 8/9 Feb withdrawal order the same diary gives 03:00, ~04:00 and 05:00 (pp.96, 134, 137). The 12 Ind Bde orders came "a few minutes before" zero (p.97).
- **New: R-ARTY-1 (artillery mobility and expenditure), proposed again.** The 8divgs pass left it unadded for lack of figures (CHANGELOG_awm52_8divgs.md). This diary supplies them:
  - **(i) Gun loss when a position is attacked after rain.** Gemas: 3 of 4 guns lost (the fourth tractor had been destroyed). Ama Keng: C Tp lost 3 of 4 and D Tp 4 of 4, after shellfire had destroyed 3 tractors. G Tp lost 1 of 6 by running fast down a track.
    In all, 12 of the regiment's 19 guns lost in action were lost through immobility (README (e)).
    Suggested test: P(gun lost | position attacked or forced back, ground sodden, tractor lost) ≈ 0.75–1.0, against ≈ 0.15 with tractors and a track.
  - **(ii) Expenditure rates.**
    - 10 rds/gun/day ration (4–7 Feb).
    - DF night: ~400 rds per gun in ~7 h (29 Bty, 8/9 Feb).
    - Sustained: ~22 rds per gun per hour for ~40 h, 12 guns (11–12 Feb).
    - Predicted HF day: ~260 per gun (D Tp, 16 Jan).
    - Observed fire only from 13 Feb: 48–168 rds per troop per day.
  - **(iii) Counter-battery.** One recorded J CB hit (1 gun, after air observation). One 2/15 CB shoot at 12,875 yd silenced a gun.
