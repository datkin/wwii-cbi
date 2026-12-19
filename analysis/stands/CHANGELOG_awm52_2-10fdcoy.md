# Stands table: changes from the 2/10 Fd Coy RAE war diary (2026-12-19)

Applies the proposals in `sources/awm52/2-10FdCoy/STANDS_NOTES.md` (AWM52 5/13/10, 2/10th Field Company RAE, Jan-Feb 1942) to
`stands.csv` (v0.17), and adds the company's strengths to `units/strength_manual.csv`. The Jemaluang - Kota Tinggi - Tebrau
demolition belt, the explosive consumption, the Holland Rd minefield and the demolition results went to
`docs/design/logistics-evidence.md` and `docs/design/rule-ledger.md` (R-BRG-1), not to a stand.

**Conventions.**
- Citation: `awm52-2-10fdcoy:pNN` (PDF pages, as in the unit README; appendices pp.24-57). JACAR is cited `jacar:<item>@<frame>`
  as elsewhere. Every citation used in a changed field was also appended to that stand's `sources`.
- **Reliability.** The diary was reconstructed at Selarang after the surrender and signed by the OC (the Feb log cites the
  armistice rolls, the mine-removal party 'after the Armistice' and the march to Selerang 17 Feb, awm52-2-10fdcoy:p19;
  awm52-2-10fdcoy:p23). Its times are precise, and its appendices give charge weights, circuits and results. Each clause added from
  it says so the first time in that field ("2/10 Fd Coy diary, reconstructed at Selarang after the surrender ..."). All strength rows
  are conf m for that reason.
- Times are Malayan local (the diary uses it).
- "Add" proposals were appended with "; " (`def_units` and `sources` with ";"). One clause was rewritten in place (S47 `demolition`,
  change 1) to consolidate the Mersing bridge time; the 2/18 time and citation stay in the clause as a variant. In the table an
  appended change shows the old text truncated with "(kept)" and the new text as "+ ...".
- **Consolidation.** Facts already in a field from other diaries were not repeated. The new clause names them ("the 22 Bde log's
  05:00", "the 22 Bde log has the same hours", "the 2/18 diary: ~200 under command from 01:30") so that the field reads as one account
  with every source and its disagreement.
- **Times and outcomes.** No `start`, `end`, `duration_h` or `outcome` changed, and no coding was replaced.
- **Diary against JACAR.** No conflict entered and nothing went to `alt_ja`. The diary's times bear on demolitions and on the
  company's own fight, not on a J time already in the table.
- Unit ids: **C_2_10FDCOY** (2/10 Fd Coy RAE) added to `def_units` of S31 (firing parties; `def_men` unchanged). It was already in
  S34, S35 and S47. `C_2_10FD` (2/10 Fd Regt, artillery) was not removed from S31, S36, S47 or S48. `units.csv` not edited.
- ASCII kept in `stands.csv`, which was written with the csv module (QUOTE_MINIMAL, `\n` line ends). A cell-by-cell comparison
  with the v0.16 copy showed that only the 15 intended cells changed.

**Options chosen.**
- S47 `demolition`: the Mersing bridge clause now has the firing unit's 05:00 24 Jan (1 Sec, on Asheton's order). It agrees with the
  22 Bde log; 2/20 has 04:00 and 2/18 23:00 23 Jan, and both are kept. The Kahang bridge and the Kluang road belt (25 Jan) are in S47,
  since they fall inside the stand (to 00:00 26 Jan) and cover its flank. The 76 M bridge is 20:00 25 Jan in 2/10 against 26 Jan in
  2/20 and the 22 Bde log; this is not resolved and both are in the field.
- S31 `demolition` (was empty): the bypass (21:00 26 Jan, before the stand) and the 27 Jan blows behind the withdrawal (11:00-14:00,
  after the 12:00 end, marked as such). C_2_10FDCOY was added for the 2 Sec parties under 2/18 orders, as C_2_12FDCOY was for firing
  parties in v0.16. C_2_10FD is kept, because the field regiment fired the S31 barrage.
- S48 `demolition`: the Eastforce rearguard demolitions (Tampoi 19:00 30 Jan to the 3 M culvert 05:30 31 Jan). C_2_10FDCOY was
  **not** added to S48 (section 3).
- S34: the Ama Keng action went to `notes`, the losses to `c_losses`, and the ~240 to `def_men_basis` only. `def_men_hi` (2,700, an
  establishment of 3 bns) and `def_men_lo` (empty) were not changed.
- S35 `notes`: the Bulim line position, beside the 22 Bde log's 13:00 line already in `def_men_basis`. The two give the company
  different neighbours (A Coy 2/19 on its left vs on the left of 2/29). Both are kept.

**Totals.** 15 field changes in 5 existing stands: S31, S34, S35, S47, S48. These are 16 table rows, because S47 `demolition`
had a clause rewrite and an append; 5 of the changes are `sources` additions. No new stand. No time, duration or outcome changed.
`demolition` was filled for S31 (27 -> 28 of 54). Four strength rows. Rule ledger: R-BRG-1 (evidence and a proposed
failure-probability parameter), R-C2-1, R-DISP-1, R-WEAR-1 (evidence).

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S47 | demolition | clause: Mersing bridge blown by 2/10 Fd Coy 23:00 23 Jan (awm52-2-18:p5) | clause: Mersing bridge blown by 1 Sec 2/10 Fd Coy (Lt Heathcote; firing party L/Cpl Main, Spr Pratt) 05:00 24 Jan on Lt Col Asheton's (2/20) order, gap at least 150 ft clear (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23; awm52-2-10fdcoy:p6; awm52-2-10fdcoy:p27), the 22 Bde log's 05:00; the 2/18 diary has 23:00 23 Jan (awm52-2-18:p5) and 2/20 04:00 (below) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p6;awm52-2-10fdcoy:p27;awm52-2-18:p5 | consolidate: the firing unit gives 05:00 24 Jan, as the 22 Bde log; 2/18 time kept as a variant |
| 2 | S47 | demolition | all bridges and culverts Endau-Mersing destroyed night 17/18… (kept) | + 2/10 Fd Coy (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): Mersing Br 5-span RC, 320 ft between abutments; CRE plan 2 centre piers + a deck cut; 4,000 lb gelignite (pier chambers 200/250 lb, deck cutting charge 1,400 lb), series circuit with an independent duplicate; loaded 23:00 6 Dec - 07:00 7 Dec, primers out 10:00 7 Dec on the CRE's order and back in 03:00 8 Dec, left in until 24 Jan, continuity tested hourly and gelignite sampled twice a week (awm52-2-10fdcoy:p27); Endau - Mersing rd: 5 timber bridges (100.4-96.4 M) and 4 craters (99.3-91.4 M) by 1 Sec, work from 20:00 17 Jan, complete by 07:00 18 Jan, ~2,000 lb in all (awm52-2-10fdcoy:p4); Tenglu Br (789555) 19 Jan, crater charges at the abutments (awm52-2-10fdcoy:p5); Kahang Br (5-span RC, 265 ft) fired 02:30 25 Jan by 3 Sec on the Bde Comd's order of 23:00 24 Jan, charges only 34-83% of the calculated (little guncotton) but the bridge dropped (awm52-2-10fdcoy:p7; awm52-2-10fdcoy:p30-31); Kluang - Jemaluang rd 97.95-110.3 M: 9 timber bridges and 12 road blocks 06:00-21:30 25 Jan, ending with the Lenggor group at 113.2 M 21:30, partial at the first firing (wet guncotton, a faulty No 33 det, charges fired in parallel), refired complete, a 450 ft gap that could not be bypassed (awm52-2-10fdcoy:p7; awm52-2-10fdcoy:p25-26); 76 M bridge and crater 20:00 25 Jan on Asheton's order (awm52-2-10fdcoy:p8), against 26 Jan in the 2/20 diary and the 22 Bde log (above) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p27;awm52-2-10fdcoy:p4;awm52-2-10fdcoy:p5;awm52-2-10fdcoy:p7;awm52-2-10fdcoy:p30-31;awm52-2-10fdcoy:p25-26;awm52-2-10fdcoy:p8 | charge, preparation and the belts fired by the firing unit |
| 3 | S47 | notes | Held without a serious assault; withdrawal for strategic rea… (kept) | + 2/10 Fd Coy (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): a crater charge at the Tenglu Br, connected to the telephone line, went off prematurely 23:00 6 Jan (lightning?), bridge repaired by 11:00 7 Jan (awm52-2-10fdcoy:p3); the 100.4 M bridge blown 16 Jan on a false landing report (2/20 Bn) and repaired 23:00 (awm52-2-10fdcoy:p4); 12:00 21 Jan with enemy fire close to the Mersing Br, Asheton told Maj Lawrence to close the road blocks at the bridge, closed under fire 14:00 (awm52-2-10fdcoy:p5); Mersing bombed and machine-gunned at ~2-hourly intervals 18 Jan (awm52-2-10fdcoy:p5) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p3;awm52-2-10fdcoy:p4;awm52-2-10fdcoy:p5 |  |
| 4 | S31 | demolition | (empty) | 2/10 Fd Coy (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): Jemaluang bypass (853317) small timber bridge + 8 craters blown 21:00 26 Jan by 2 Sec on Lt Col Varley's order (awm52-2-10fdcoy:p8; the 22 Bde log also 21:00, awm52-22bde:p80); 27 Jan, behind the withdrawal from Nithsdale: Kluang rd 122.4 M 2-span timber bridge 11:00 by 3 Sec on Capt Carter's (2/20) order, the party under fire from the N; Mersing rd craters 73.5 M (200 ft) 13:00 (Varley), 72.75 M (60 ft) 13:30 and the Jemaluang Police Stn RC bridge 71.5 M (863292) 14:00, complete, both on Capt Oakie's (2/18) order (awm52-2-10fdcoy:p9) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p8;awm52-22bde:p80;awm52-2-10fdcoy:p9 | field was empty |
| 5 | S31 | def_units | C_22AUSBDE;C_2_18AIF;C_2_10FD (kept) | + C_2_10FDCOY | awm52-2-10fdcoy:p8;awm52-2-10fdcoy:p9 | 2 Sec 2/10 Fd Coy fired the bypass and Jemaluang demolitions on 2/18 Bn orders |
| 6 | S31 | notes | Ambush/delay; J reaction: reinforcements rushed from Kluang.… (kept) | + C_2_10FDCOY added for the 2 Sec 2/10 Fd Coy demolition parties (strength not stated) under 2/18 orders; def_men unchanged; C_2_10FD (the field regiment, which fired the barrage) kept (awm52-2-10fdcoy:p8-9) | awm52-2-10fdcoy:p8-9 |  |
| 7 | S48 | demolition | Causeway blown 08:15 31 Jan, 60-yard water gap (kirby1:5838,… (kept) | + 2/10 Fd Coy, Eastforce rearguard (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): Tampoi rly viaduct over the rd (3 x 28 ft RSJ) 19:00 30 Jan on Lt Col Anderson's order, complete, the rd blocked by the superstructure (awm52-2-10fdcoy:p13; awm52-2-10fdcoy:p35); Tebrau loop rd bridge 23:00 (Maj O'Brien); craters at 18 M 00:50 (1,300 lb) and 15.5 M 01:30 31 Jan (900 lb) by 3 Sec after the rearguard (armoured cars + demolition party), on Lt Col Scott's (2/17 Dogra) instruction, no officer's order at the time; Tebrau Br (9 RC spans of 30 ft) 03:15 31 Jan by 1 Sec on O'Brien's order, partial at the first firing (abutment dets wired in parallel failed, 30% of the guncotton failed), abutments refired complete; crater 4.75 M ~05:00 after the W Force rearguard; 3 M culvert 05:30, 'Final demolition on mainland', the party (Lt Heathcote, Sgt Newman + 8) the extreme rear of E Force with 2 armoured cars, over the Causeway 06:30 (awm52-2-10fdcoy:p13-14; awm52-2-10fdcoy:p37); the 22 Bde log has the same hours (awm52-22bde:p96-97); 2/10 is silent on the Causeway blow | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p13;awm52-2-10fdcoy:p35;awm52-2-10fdcoy:p13-14;awm52-2-10fdcoy:p37;awm52-22bde:p96-97 | the Eastforce rearguard demolitions |
| 8 | S34 | notes | Odds ~5:1 (kirby1:6891); J had 13 bns in assault + 5 reserve… (kept) | + 2/10 Fd Coy RAE at Ama Keng (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): CRE order via Lt Barratt 01:00 9 Feb that the company remain and fight with the infantry; 02:15 by telephone from the Bde Comd: vehicles not to be moved, the company under 2/18 Bn for the night (awm52-2-10fdcoy:p17) (the 2/18 diary: ~200 under command from 01:30, awm52-2-18:p17-18); 05:50 C Coy 2/18 (Capt Oakie) joined; 08:30 Oakie's charge on the hill W of the rd, 2 Sec (Lt Miller) reaching the crest with the infantry, 3 Sec (Lt Dobbie) and a party of HQ and Dalforce charging on the left; hand to hand at the crest; 08:50 the infantry retired E of the rd; 09:25 Capt Dolamore withdrew the engineers to the hill behind Bde HQ (677223) (awm52-2-10fdcoy:p19); the company was about 2/3 of the group; outnumbered 'at least 4 and probably 6 to 1'; only '4 Bren Guns & 4 Tommy Guns for 240 men', no mortar or artillery support, no stretchers (awm52-2-10fdcoy:p20) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p17;awm52-2-18:p17-18;awm52-2-10fdcoy:p19;awm52-2-10fdcoy:p20 |  |
| 9 | S34 | c_losses | 2/18 ~half reached bn perimeter; ~400 by afternoon 9th (kirb… (kept) | + 2/10 Fd Coy (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): by 11:15 9 Feb 11 killed (incl Lt Heathcote), 5 missing, Lt Miller + 20 ORs wounded; ~30 more reported straight to G.B.D.; all transport and equipment lost through the 02:15 order not to move vehicles, except the office truck sent to HQ RAE ~02:00 (awm52-2-10fdcoy:p20) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p20 |  |
| 10 | S34 | def_men_basis | establishment 3 bns x 900; front several miles with widely s… (kept) | + 2/10 Fd Coy ~240 all ranks under 2/18 from 02:15 9 Feb (awm52-2-10fdcoy:p20), part of the ~360 at Ama Keng, not added to def_men_hi (an establishment of 3 bns) | awm52-2-10fdcoy:p20 |  |
| 11 | S35 | notes | start 07:15 9 Feb (was 10:00): 2/29 in position at the Tenga… (kept) | + 2/10 Fd Coy (2/10 Fd Coy diary, reconstructed at Selarang after the surrender, awm52-2-10fdcoy:p23): 12:00 9 Feb ~60 at Bulim and ~90 with the JVE at 688202; Brig Taylor put the company in the Bulim line in front behind the wire S of the rd at ~691192, rd excl, with A Coy 2/19 on its left (awm52-2-10fdcoy:p20) (the 22 Bde log's 13:00 line has 2/10 Fd Coy on the left of 2/29, above: a different neighbour); 14:00 reassembled, 5 offrs 150 ORs; 15:00 Varley ordered it to the Jurong Rd E of Feature 104 (658168) to join 2/29, which was not there (its left flank 1,200 yd further N); 18:45 the CRE ordered it to re-form at Bukit Timah Rd; 10 Feb at Stevens Rd 5 offrs 192 ORs with reinforcements from G.B.D. (awm52-2-10fdcoy:p21) | awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p20;awm52-2-10fdcoy:p21 |  |
| 12 | S47 | sources | kirby1:5263-5266;kirby1:5690;prasad:5230-5236;wig13:29-37;pe… (kept) | + awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p6;awm52-2-10fdcoy:p27;awm52-2-10fdcoy:p4;awm52-2-10fdcoy:p5;awm52-2-10fdcoy:p7;awm52-2-10fdcoy:p30-31;awm52-2-10fdcoy:p25-26;awm52-2-10fdcoy:p8;awm52-2-10fdcoy:p3 |  | diary citations |
| 13 | S31 | sources | kirby1:5690-5699;awm52-2-18:p7;awm52-2-18:p36;awm52-2-18:p7-… (kept) | + awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p8;awm52-2-10fdcoy:p9;awm52-2-10fdcoy:p8-9 |  | diary citations |
| 14 | S48 | sources | kirby1:5811-5845;awm52-2-26:p143-144;awm52-2-30:p19-20;awm52… (kept) | + awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p13;awm52-2-10fdcoy:p35;awm52-2-10fdcoy:p13-14;awm52-2-10fdcoy:p37;awm52-22bde:p96-97 |  | diary citations |
| 15 | S34 | sources | kirby1:6388-6438;kirby1:6455-6458;kirby1:6891;wig15:5-43;wig… (kept) | + awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p17;awm52-2-10fdcoy:p19;awm52-2-10fdcoy:p20 |  | diary citations |
| 16 | S35 | sources | kirby1:6439-6461;kirby1:6554-6562;wig15:454-464;jacar:C14110… (kept) | + awm52-2-10fdcoy:p23;awm52-2-10fdcoy:p20;awm52-2-10fdcoy:p21 |  | diary citations |

## 2. `units/strength_manual.csv` (C_2_10FDCOY)

Four `action=add` rows were added and `strength_timeline.csv` was rebuilt with `build_strength.py` over the landed batches. The
rebuild added exactly these four rows (341 -> 345 lines) and changed nothing else (diff checked). `men` = officers + ORs, with the
split in `note`. All rows are conf m (a reconstruction); the proposal had h for the 9 Feb 14:00 and 10 Feb rows.

| date | men | kind | basis | conf | src | note (short) |
|---|---|---|---|---|---|---|
| 1942-02-09 | 240 | reported | approx | m | awm52-2-10fdcoy:p20 | '4 Bren Guns & 4 Tommy Guns for 240 men' before Ama Keng; all ranks, no split |
| 1942-02-09 | 155 | after_loss | stated | m | awm52-2-10fdcoy:p21 | 5 offrs + 150 ORs at Bulim 14:00; ~30 more went to G.B.D. |
| 1942-02-10 | 197 | reported | stated | m | awm52-2-10fdcoy:p21 | 5 offrs + 192 ORs at Stevens Rd with reinforcements |
| 1942-02-15 | 177 | reported | approx | m | awm52-2-10fdcoy:p51 | armistice roll in the field 6 offrs + ~171 ORs (+-3); 1 offr + 17 ORs in hospital |

The diary has no Dec or Jan strength ("Copies of Field Return not available", p.15), so there is no row before 9 Feb.

## 3. Proposals not applied or applied differently

| stand | proposal | what was done |
|---|---|---|
| (new) | Jemaluang - Kota Tinggi - Tebrau demolition belt, 28-31 Jan, as a **C** candidate stand | Not a stand: it is a demolition belt behind a withdrawal, one bound a night, with almost no contact (Verey lights at Mawai, shouting in Tebrau village). It went to the logistics file (a new bullet, and the Kota Tinggi Rd and Johore Bahru bullets) and to R-BRG-1. The tail of the belt (Tampoi to the 3 M culvert) went into S48 `demolition` as the proposal's fallback. |
| S48 | add `C_2_10FDCOY` "if engineers are meant" | Not added. The `C_2_10FD` in S48 is the field regiment, as the 2/10 Fd Regt pass (v0.13) recorded. The engineers' rearguard parties fired demolitions on the Kota Tinggi - Johore Bahru road and passed through the bridgehead; they did not hold it. C_2_12FDCOY was likewise not added to S48 in v0.16. Doubt: if the table later counts demolition parties in `def_units` for every stand they fired in, both companies belong in S48. |
| S36 | (no 2/10 evidence) | No change. `C_2_10FD` (the regiment, justified in v0.13) is kept. Nothing in the 2/10 Fd Coy diary puts the company in the Kranji - Causeway sector on 9-10 Feb (it was at Bulim and then Stevens Rd). |
| S34 | `def_men_lo/hi`: add ~240 if built without engineers | Not changed. `def_men_hi` 2,700 is an establishment of 3 bns, not a count of men present, and adding a company to it would mix bases. The ~240 went to `def_men_basis`. The 2/18 diary's '~200 under command from 01:30' and the 2/10's 240 from 02:15 are both in the field. |
| S34 / S35 | 'casualties by 11:15: 11 k, 5 m, 21 w; 5/150 at Bulim 14:00' | Applied, but split: the losses went to S34 `c_losses` and the Bulim strength to S35 `notes` and the strength rows. App 6 gives totals for the whole island battle (13 killed or DOW, 4 missing believed killed, 14 missing, 27+ wounded). These were not put in a stand, because they cannot be separated by stand. |
| (none) | Holland Rd / Buona Vista minefield and bridge, 13-14 Feb (**C** note) | No stand covers it. It went to the logistics file "Singapore Island, 14 Feb" bullet. That bullet also notes that the 2/18 diary's 'by 2/12 Fd Coy' is not supported, since 2/10 and the 22 Bde log agree. |
| (none) | Flame trap on the S. Berih, 12 boats (App 1, p.38) | Not added. It was prepared by 7 Feb, but its firing is not recorded. |
| S47 | `notes`: Tenglu premature, road block | Applied, with the 100.4 M false-report blow and the 18 Jan bombing interval. |
| R-BRG-1 | failure evidence | Applied, with the failure-probability parameter that the v0.16 changelog deferred to this pass. It is counted the same way for both companies: route obstacles actually fired, complete at the first firing / partial and refired / premature (2/10: 36 / 33 / 2 / 1; 2/12: 30 / 28 / 1 / 1; pooled ~0.92 / ~0.05 / ~0.03). Tactical non-firing is a separate draw. |
| R-C2-1, R-DISP-1, R-WEAR-1 | rule-ledger evidence | Applied (evidence appended). R-WEAR-1 has the coolies who refused to work in the wet on 14 Jan. |
| outcome | none proposed | None. The diary does not contradict any outcome. |
| units | missing ids | Not added: the Johore Volunteer Engineers (the Kota Tinggi floating bridge, p.13; ~90 of the company with the JVE at Bulim, p.20), 2/6 Fd Park Coy (mines, p.22; transport, p.21) and HQ RAE 8 Aus Div. `C_2_17DOG`, `C_17FDCOY` and `C_DALFORCE` exist and were not needed. |
