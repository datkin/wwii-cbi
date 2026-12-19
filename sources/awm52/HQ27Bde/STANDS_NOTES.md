# Proposed changes to `analysis/stands/stands.csv` from the HQ 27 Aus Inf Bde war diary (AWM52 8/2/27/11-13)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.9); see `analysis/stands/CHANGELOG_awm52_27bde.md` for every change, the options chosen and
the proposals not applied. The text below is the proposal as written.

(Original status: proposals only.) The proposals are checked against
`stands.csv` as it stood on 2026-12-19, *after* the 2/26, 2/29 and 2/30 passes were applied (S24 end 06:00, S33 start 15:00, S36 with C_2_4MG, S54 new).

**Citations.**
- `awm52-27bde:pNN`: RCDIG1025544 (AWM52 8/2/27/13, Jan–Feb 1942).
- `awm52-27bde:dec-pNN`: RCDIG1025542 (AWM52 8/2/27/11, Nov–Dec 1941).
- `awm52-27bde:decapp-pNN`: RCDIG1025543 (AWM52 8/2/27/12, Dec 1941 appendices).
- All are PDF page numbers; see `README.md` and `transcript.md`.

**Times.** Malayan local time. Each item is **`field`: current → proposed**, then the evidence.

**Priority.** **A** = a time, number or unit backed by the Bde's own record. **B** = a note or added evidence. **C** = a new stand candidate.

**Source weight (applies to every item).**
- The January log is a typescript fair copy compiled after the records burnt on 22 Jan (awm52-27bde:p34). It is close to contemporary but not a rough log.
- The February log is an explicit reconstruction "entirely from recollections" (awm52-27bde:p55).
- Draft App "C" (8 Jun 42) and all the sketches were made in captivity.
- For 9–11 Feb the battalion logs remain the better times. The Bde log's value is the **order chain as Bde understood it**.

## Mainland

**S23 Gemas: 2/30 Bn forward position (B)**
- `notes`: add "Bde log:
  - BM's report (14:00) of two medium tanks hull-down engaging the rd block 08:00–09:00; A/Tk guns opened fire and 'tks withdrew' (no kills recorded by Bde);
  - dive-bombing by ~12 aircraft 12:00–14:00, shelling from 13:00;
  - Bde Comd concurred with the CO's/BM's withdrawal to Fort Rose about 14:30;
  - Bde Comd found it complete, 'all demolitions blown', 19:30 (awm52-27bde:p22-23)".
- Supports `end` 15:15: no change.
- `c_losses`: add "Bde 16 Jan 08:00: 2/30 total Gemas killed 1 offr 17 OR, wounded 3 offrs 37 OR, MBW 3, missing 5, incl. Capt Duffy's B Coy party (awm52-27bde:p24)", if not already there from the 2/30 pass.

**S24 Batu Anam / Paya Lang (B)**
- `end` 1942-01-19T06:00: **keep**. Bde has 2/30 out via the rly and embussed at Buloh Kasap by ~23:00 18 Jan, and 2/26 "reached embussing point first light" 19 Jan (awm52-27bde:p29-30). Consistent with 2/26's 04:00–06:00.
- `notes`: add the following:
  - "Bde: 17 Jan 15:00 B Coy 2/30 attacked by about two coys, held, 1 K 3 W, enemy mortar fire 'particularly effective' (awm52-27bde:p27);
  - withdrawal order 17:00 18 Jan in three phases (27 Bde to cover 1/13 FFR, none before 19:00);
  - changed at HQ 8 Ind Bde 19:30 after FFR 'heavily involved ... Bn HQ isolated': 2/30 at once via rly, 2/26 via Jementah rd (awm52-27bde:p28-29)".
- `c_losses`: add "Bde:
  - 2/30 16 Jan 1 K 15 W 1 M in patrols and shelling (awm52-27bde:p26);
  - 17 Jan 1 K 3 W (p27);
  - 2/26 in the night withdrawal 2 K, 1 offr 2 OR W (awm52-27bde:p30)".
  - **Conflict:** the 2/26 log has the withdrawal "without casualties" (awm52-2-26:p136). Record both.

**S46 Ayer Hitam north / Sungei Sembrong (B)**
- `demolition`: add "Bde log: A Coy 2/30 covered the Loyals and blew the S. Sembrong bridge under fire; entry timed 20:00 (awm52-27bde:p41)". This is a third time, beside 20:30 and 21:00. Keep `end` 21:00.
- `notes`: add
  - "Bde: Loyals 'only about two Coys strong, organised into three Coys and men very tired' 10:00;
  - attack est. 2–3 coys, then one Bn with arty, from 15:00;
  - 'Coates' (withdrawal) received 16:00;
  - Gordons under comd 19:00; withdrawal commenced 19:00 with 2/30 in contact;
  - 2/26 in position 44 MP 24:00 (awm52-27bde:p38-41)".
- `c_losses`: add "Bde (23:00): 2/30 1 OR killed, 9 OR wounded; 2/26 1 OR killed, 1 offr 7 OR wounded (awm52-27bde:p41)". These are lower than Narrative 2's 4 K 12 W.

**S33 Namazie Estate / MS 42–44 (B)**
- `start` 15:00: keep. Bde has the first attack on 2/26 at **14:30** 27 Jan, by enemy "posing as Indians", driven off by 16:00 (1 K 4 W) (awm52-27bde:p43). Add "Bde 14:30" to the start evidence in `notes`, beside D Coy 2/29 14:00 and JACAR 14:30.
- `outcome_note`: add
  - "Bde 28 Jan: 2/26 attacked on the right 14:00 by ~1 coy, rising to 2–3 coys by 15:00;
  - 2/30 B Coy attacked 18:00 by est. 3 coys, pl bayonet counter-attack with 2 armd cars, halted by 'a type of gas';
  - withdrawal 19:00 with 2/30 in contact; fwd bns in position 23:30, 2/30 23:50 (awm52-27bde:p45-46).
  - 2 Gordons diary: Bn HQ back to Namazie Estate Rd 18:30, rearguard there 19:30, perimeter cleared 22:30, to 29½ MP (awm52-27bde:p3)".
  - Note that the 2/30 log has the main attack at 16:00 by ~1 Bn. Bde's 18:00 may be the second phase.
- `c_losses`: add "Bde: 2/26 27 Jan 1 K 4 W; 2/30 27 Jan 1 K 2 W (bombing) (awm52-27bde:p43)".

**S54 30 MP trunk road N of Kulai (B)**
- `notes`: add
  - "Bde 10:00: arty reported that **maps showing the plan for withdrawal onto the island were lost** when a truck was captured forward of 2/26; patrols and armd cars could not reach it (awm52-27bde:p47-48);
  - Bde HQ to 14 MP 17:00; bns in the 23/21 MP position 22:30 (awm52-27bde:p48)".
  - JACAR does not mention the maps. They are a fog/intelligence item (R-FOG-1).
- `c_losses`: add "Bde (reported 06:30 30 Jan): 2/26 one offr missing believed killed, 7 OR killed, 28 OR wounded (awm52-27bde:p48-49)". This sits between the 2/26 log (6 K 25 W) and Narrative 4.

**S48 Johore Bahru Causeway bridgehead (B)**
- `notes`: add
  - "Bde: withdrawal commenced 20:30 30 Jan; past the Kulai rly bridge 2/26 22:00, 2/30 less one coy 23:00 (planned);
  - embussing at 13¾ MP 2/26 00:00, 2/30 01:40, all moving 02:00, jam on the Tebrau loop;
  - rear vehicles across the Causeway 04:45; bns in perimeter 06:00 31 Jan (awm52-27bde:p51-52).
  - 2 Gordons diary: withdrew 19:00 29 Jan by march to Senai, embussed, **reached camp 5 mi from Johore Bahru 09:00 30 Jan 'where Bn formed portion of Bridgehead covering Causeway'** (awm52-27bde:p3)".
  - This confirms C_2GORDON. For C_2_26AIF and C_2_30AIF, the Bde log supports the 2/26 pass: both passed through and did not hold. One coy 2/30 covered the **embussing point** (13¾ MP), not the bridgehead.
- `def_units` (option, B): C_22AUSBDE;C_2GORDON;C_2_26AIF;C_2_30AIF;C_2ASH → **C_22AUSBDE;C_2GORDON;C_2ASH**, with the two AIF bns moved to `notes`. Editors' choice; already flagged as open in `notes`.

## Singapore Island

**S36 Kranji – Causeway sector (A)**
- `outcome_note`: add the Bde's own order chain:
  - "Bde log:
    - 11:00 9 Feb Bde asked Force HQ to withdraw the Bde to Kranji Rd/Woodlands Rd junc–12 MP; authorised only 'on subsequent authority being given for actual move';
    - 14:00 orders to COs: on command, to FDLs on the rly incl Mandai X-rds–733222, 2/30 right, not before the Causeway oil tanks are demolished;
    - 16:00 Force HQ sanctioned withdrawal on any threat to the left flank once the tanks were demolished;
    - 22:30 'final permission' granted subject to demolition of the oil wells, Force HQ to tell 11 Ind Div (23:00 'notified');
    - 23:15 RAE explosives truck destroyed, 2–3 h delay; 2/10 Fd Regt lines all cut, no DF (01:00);
    - 04:00 10 Feb 2/30 reported the oil wells demolished and was ordered back 'according to previous instns' (awm52-27bde:p66-67).
  - No 24:00 order and no Oakes 03:00 change appear in the Bde log."
- `notes`: add
  - "Bde: 2/29 (Bde reserve) left for 22 Bde 02:15 9 Feb, leaving two bns on the sector (awm52-27bde:p65);
  - Bde HQ closed 05:45 10 Feb; 2/26 still withdrawing 07:00, 'Our casualties slight' (awm52-27bde:p67);
  - Bde Battle HQ 771135 09:30".
  - The withdrawal end is 04:00 (Bde order) to 07:00 (2/26 still moving). **Keep `end` 04:00**.
- `alt_ja` (start): add "Bde log: first entry 21:30 (CDF; 2/30 repulsed a landing at the Causeway, '25–30 craft sunk'), 22:00 landing just W of the Causeway (awm52-27bde:p66)". JACAR 20:15 is 75 min earlier. Keep `start` 21:00.
- `demolition`: add "Bde: Kranji W/T station demolished 19:15; Yew Tee tanks on fire 19:30 9 Feb; Causeway oil wells reported demolished 04:00 10 Feb (awm52-27bde:p66-67)". This is a third time for the oil demolition (2/26 04:30, 2/30 ~05:30).
- `notes` (C2): add "Draft App 'C' (8 Jun 42, captivity): Key said 11 Ind Div got no word of the withdrawal until 06:00 10 Feb via the Gurkhas; Bde: HQ Western Area twice asked to inform 11 Div, GSO1 AIF said passed to 3 Corps; Key 'expressed regret at having misjudged the Bde' (awm52-27bde:p90-91)".

**S38 Bukit Panjang – Bukit Timah road (B)**
- `notes`: add
  - "Bde: 11:30 10 Feb 2/29 (under 22 Bde) reported driven back from Bulim to Keat Hong, 'only about two Coys strong', LO sent to make it hold the Bt Panjang rd junc (awm52-27bde:p68);
  - LO3 'forced to remain with 4/19 HYDERABADS vicinity BT PANJANG where that unit was in contact, throughout night' (awm52-27bde:p72);
  - B Coy 2/26 remnants: enemy took Bt Panjang with tks and considerable inf; tks entered 2/26 HQ area (awm52-27bde:p71)".
  - This corroborates C_4_19HYD and the tank break. 2/26: still do not add to `def_units`, as the 2/26 pass decided.

**S53 Mandai Rd – Woodlands Rd junction (A)**
- `outcome_note`: add
  - "Bde: Malaya Comd (via 11 Ind Div 07:30) ordered 27 Bde to retake Bt Panjang, zero 11:00 (Bde: not before 10:30), assembly 766208, SL pipeline, 2/30 right 2/26 left, arty Z+15–Z+60;
  - cancelled by 11 Ind Div 10:00;
  - at 12:00 Bde found the field regt had been reverted to HQ AIF without notice, so 'had attack NOT been countermanded ... it would have gone in without Arty support';
  - 2/30 at 774197 13:30, Bde HQ site 18:00 (awm52-27bde:p70-72)".
- `flank_threat`: infiltration → **"infiltration; right flank open: Garhwalis/Baluchs never moved forward of rd junc 779233 (RMO 2/30, awm52-27bde:p71; Adjt 2/30 22:00 10 Feb, p69)"**.
  - Key's admission is in App "C" (awm52-27bde:p90-91).

**S42 Nee Soon road junction (B)**
- `notes`: add
  - "Bde: 2/30 close perimeter 06:45 12 Feb at 813209 / 807199 / 811197, 'particular attention to depth';
  - enemy patrols on 2/30 front 09:00–11:30, 'position not disclosed';
  - 2/30 under 53 Bde from 13:00, Brig Dukes took over 13:15;
  - Malaya Comd refused to release 2/30 12:30 13 Feb, but the Bn had already embussed for Tyersall (awm52-27bde:p73-75)".
  - Agrees with the 2/30 pass (53 Bde from 13:00).

## New stand candidate (C)

**NEW (C): 49 MP Ayer Hitam – Johore Bahru rd (2 Gordons), 26 Jan 1942**

| field | value |
|---|---|
| name | 49 MP trunk road (2 Gordons, 27 Aus Bde) |
| axis | trunk |
| place | trunk rd at 49 MP S of the Sembrong, Gordons astride the rd, 2/26 behind at 44 MP |
| start | 1942-01-26T11:00 (Gordons: ~30 Japanese halted near the blown bridge, mortared; awm52-27bde:p2) |
| end | 1942-01-26T19:00 (Bde: Gordons withdrawing 19:00; awm52-27bde:p42) |
| duration_h | 8 |
| def_units | C_2GORDON;C_2_15FD;C_4ATKAUS (one bty 25-pr 2/15 Fd Regt, one tp 4 A/Tk; one coy 2/30 and one pl 2/26 under comd, p.2) |
| att_units | J_5DIV |
| att_men_lo/hi | blank ("large enemy column", p.2) |
| att_tanks | 0 |
| air | J aircraft active from ~14:00 (p.2); Bde HQ bombed 10:00 (p.41) |
| flank_threat | infiltration ("Enemy tried to by-pass position until 1800", p.2; "considerable fire on left flank", p.41) |
| demolition | culvert 49 MP: Gordons "failure to carry out demolition" (awm52-27bde:p42) |
| outcome | withdrew_ordered (Gordons diary) — but see Outcome questions |
| c_losses | not stated; Gordons "ran out of amn ... not fed, no water" (Bde 17:30, p.42) |
| j_losses | Gordons claim est. 100 (p.2), conf low |
| night | n |
| sources | awm52-27bde:p2;awm52-27bde:p41-43 |
| conf | m |
| notes | Halted by Bde at 42½ MP 21:00; D Coy 2/30 left without orders and made its own way back 07:00 27 Jan (p.43). If not a separate stand, fold into S33 `notes` as the opening of the Namazie position. |

## Outcome questions (not to apply)

- **NEW 49 MP (Gordons) 26 Jan**:
  - The Bde log says the Gordons withdrew **without orders**: ordered to remain, the CO "stated the move was already under way" (awm52-27bde:p42).
  - The Gordons' own diary has "order for withdrawal to 41½ mile peg was received from Bde HQ" at 18:30 (awm52-27bde:p2).
  - If the Bde version is right, the outcome is a unit-initiated withdrawal (no such value exists now). Coded withdrew_ordered pending a decision.
- **S36**: the outcome withdrew_ordered stands on the Bde log: the withdrawal was authorised by Force HQ at 22:30 and triggered by the demolition (awm52-27bde:p67). The question is only *which line* was ordered. Bde: rly Mandai X-rds–733222. 2/26: Causeway–S. Peng Sua at 24:00, then Oakes's Bt Panjang–Bt Mandai at 03:00.
- **S53**: withdrew_ordered is consistent with Bde (the move to the RV was the Bde attack order, then cancelled), not a forced break.

## Unit ids

All the ids used above exist in `units/units.csv`: C_27AUSBDE, C_2_26AIF, C_2_29AIF, C_2_30AIF, C_2GORDON, C_2LOYALS, C_2_15FD, C_2_10FD, C_4ATKAUS, C_2_4MG, C_4_19HYD, C_1_13FFR, C_2_10BAL, C_2_18GARH, C_2_2GR, C_53BDE, C_11DIV, C_8BDE, C_22AUSBDE, C_2_18AIF, C_2_19AIF, C_2_20AIF, C_2_12FDCOY, J_5DIV.

**Missing** (named in the Bde diary, not in units.csv):
- 2/10 Fd Amb AIF;
- No 2 Coy AASC (8 Div) and the ~900 AASC used as infantry 14 Feb;
- 2/2 Reserve MT Coy;
- 8 Div Amn Sub Park;
- 45 Army Tps Coy RE;
- 87 LAD;
- L Sec 8 Div Sigs;
- the SSVR (Straits Settlements Volunteer) coy under Bde 13 Feb. C_SSVF exists at force level, with no coy id.

None is needed for a stand row.

## Strength rows for `units/strength_manual.csv`

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_26AIF,1942-02-11,awm52-27bde:p72,add,470,after_loss,approx,m,"I O 2/26 to Bde 22:00: Bn withdrawn down the pipeline, at Swiss Rifle Club, 'about 470 men strong'; C Coy ~70 at Thompson Village 18:15 (awm52-27bde:p71); Feb log a reconstruction (awm52-27bde:p55)",2/26 Bn
C_2_29AIF,1942-01-30,awm52-27bde:p51,add,750,reported,approx,m,"'Bn now strength 750 all ranks', rebuilt after Muar; corroborates 746 on 28 Jan (awm52-2-29:p120)",2/29 Bn
C_2_29AIF,1942-02-10,awm52-27bde:p68,add,,after_loss,approx,m,"2 i/c (wounded) to Bde 11:30: Bn driven back from Bulim to Keat Hong 9 Feb, 'only about two Coys strong'; no figure (Feb log a reconstruction)",2/29 Bn
C_2_18AIF,1942-02-12,awm52-27bde:p74,add,300,after_loss,approx,m,"Bde 21:00 12 Feb: 22 Aust Inf Bde Bns 'about 300 strong' (each); hearsay at HQ AIF; reconstruction",2/18 Bn
C_2_19AIF,1942-02-12,awm52-27bde:p74,add,300,after_loss,approx,m,"as C_2_18AIF same date (awm52-27bde:p74)",2/19 Bn
C_2_20AIF,1942-02-12,awm52-27bde:p74,add,300,after_loss,approx,m,"as C_2_18AIF same date (awm52-27bde:p74)",2/20 Bn
```

Notes on these rows:
- The 2/29 10 Feb row has no `men`. Drop it if empty values are not wanted.
- The 2/29 130 (24 Jan) is already in the file from the 2/29 pass. Bde agrees (awm52-27bde:p37), so no row is needed.
- 2 Loyals 25 Jan "about two Coys" has no figure. The existing 240 (24 Jan) stands.

## Rule-ledger evidence

- **R-C2-1** (orders travel by line/runner and fail when cut):
  - 9/10 Feb: Bde could not reach 11 Ind Div at all and relied on Force HQ to pass the withdrawal; 11 Div says it heard at 06:00 via the Gurkhas (awm52-27bde:p67; p90-91).
  - 2/10 Fd Regt lines all cut 23:15, no DF answered 01:00 (p67).
  - 11 Feb: the arty was reverted without notice, so the Bt Panjang attack would have gone in unsupported (p71).
  - 11 Feb 06:00: "No contact with Bns by W/T. LO has not yet returned" (p70).
- **R-C2-2** (change of commander costs ~a day):
  - Oakes took over 2/26 on 8 Feb (Bde p64) or 9 Feb (2/26), 12–36 h before the landing.
  - Galleghan was evacuated and Ramsay took 2/30 on 9 Feb 14:00 (p66), hours before the landing.
  - 24–25 Jan: the BM went to command 2/29 and the SC became BM on the eve of Ayer Hitam (p37-38).
- **R-WEAR-1**:
  - 2/29 rebuilt to 750 in 6 days with untrained reinforcements: "about 200 have not used bayonet" (p44), "standard of tng very low" (p51), ~250 originals (p39-40).
  - Loyals "about two Coys ... very tired" (p38).
  - 22 Bde bns ~300 by 12 Feb (p74).
- **R-DISP-1**:
  - 2/29 Muar return 24 Jan: 130 back, 166 missing + 68 MBW against 31 KIA/DOW (p37-38).
  - Stragglers kept arriving at Yong Peng (100 on 23 Jan, 30 more, 20 more) while the line held there (p35-36).
- **R-AMB-1**: Gemencheh as seen from Bde. Lines to the ambush coy were cut ~16:00 14 Jan; the first news came through the Adjt at 09:30 15 Jan; Capt Duffy with ~35 back 08:00 16 Jan (p21-22; p24).
- **R-BRG-1**: Bde's demolitions are on time (Sembrong blown under fire ~20:00 25 Jan, p41; Gemas "all demolitions blown", p23). But the Gordons failed to blow the 49 MP culvert (p42), and on 30 Jan the CRE forbade arming the rly demolitions, leaving the line open (p49).
- **R-CBT-2**: Gemas: two medium tanks stood off and withdrew under A/Tk fire (Bde, p22); the 6 kills are in the 2/4 A-Tk diary, not here. No tanks met the Bde again until Bt Panjang 10/11 Feb (p71).
- **R-FOG-1**: the withdrawal-plan maps were captured forward of 2/26 on 29 Jan (p47). JACAR has no trace of it being used.
- **R-CUT-1**: no Bde cut-off. Each night withdrawal broke contact (25, 28, 29, 30 Jan). Supports the "planned night withdrawal escapes" pattern; S48 is the control.
