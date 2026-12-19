# Proposed changes to `analysis/stands/stands.csv` from the 2/10 Fd Regt war diary (AWM52 4/2/10/7 and 4/2/10/6)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.13); see `analysis/stands/CHANGELOG_awm52_2-10fd.md` for every change, the options chosen and
the proposals not applied (S36 dive-bombing went to `air`, not `att_arty_note`; S35 C_2_10FDCOY kept; the Nithsdale barrage span is ~2,250 yd, not ~2,600). The text below is the proposal as written.

These are proposals only: stands.csv has **not** been edited. Citations use `awm52-2-10fd:pNN` for AWM2019.366.524 (Jan–Feb 1942) and
`awm52-2-10fd:dec-pNN` for AWM2019.366.523 (Nov–Dec 1941). Both are PDF page numbers; see `README.md` and `transcript.md`. Times are Malayan local time.
Each item says **field: current → proposed**, followed by the evidence.
Priority: **A** = a fix to a number or time backed by the unit's own account; **B** = adding a unit or a note; **C** = a new stand candidate.
**Caveat for every Jan–Feb item:** the regimental narrative is a reconstruction, signed by Kerr and Shand on 29 Mar 42 (awm52-2-10fd:p14). The Feb sheets
are undated, and pencil queries in the margin show they were questioned. The only contemporary log of the fighting is the 60 Bty C.2118 for January
(awm52-2-10fd:p54-56). The barrage traces (awm52-2-10fd:p67-69) are original working papers. Rounds are the diary's "approx." figures.

## Mainland

**S47 Mersing (A)**
- `prep`: add "**2/10 Fd Regt re-equipped with 24 x 25-pdr 9–12 Jan (8 per bty), calibrated on issue, replacing 8 x 18-pr and 16 x 4.5-in how**
  (awm52-2-10fd:p2); zones registered by shooting 10–22 Dec (awm52-2-10fd:dec-p48-54)". The guns at Mersing were 9–12 days old in the unit's hands.
- `notes`: add "**19 Bty under 2/20 Bn from 20:00 23 Jan, withdrawn to Mawai after dark 24 Jan; 20 Bty (from Nithsdale) under 2/20 from 20:00 24 Jan;
  OPs Gibbett Hill, Bukit Sawah, Arty Hill**" (awm52-2-10fd:p6-8).
- `j_losses`: add "2/10 Fd claims, 21 Jan: an enemy pl 'appeared to suffer 50% casualties' (B Tp, observed from Gibbett Hill, 13:00), 2 MGs 'demolished',
  OP on Lalang Hill neutralised; 24–25 Jan mortars silenced (awm52-2-10fd:p4; awm52-2-10fd:p6-8); claims, low confidence". This is consistent with
  HQ 22 Bde's credit to the artillery (awm52-22bde:p72-73).
- `air`: add "**C: guns never spotted from the air; fire stopped while aircraft were overhead (awm52-2-10fd:p6); a British Bofors troop under 2/10 Fd Regt claimed
  4 aircraft for 360 rds (awm52-2-10fd:p8)**".
- `c_losses`: add "2/10 Fd Regt nil on the mainland until 29 Jan (awm52-2-10fd:p10; awm52-2-10fd:p12)".

**S31 Nithsdale (A)**
- `prep`: add "**2/10 Fd Regt barrage traces survive: a 31-min programme, 60 Bty concentration 0–4 min, then 20 Bty lines a–i (0–17 min) and 60 Bty lines
  a–g (17–31 min) lifting N along the road, N 335748 → 338000 (~2,600 yd); HE 119; rates Normal/Slow/V Slow (awm52-2-10fd:p67-69); barrages for three
  tasks completed 24 Jan (awm52-2-10fd:p55)**".
- `notes`: add "**2/10 Fd Regt: barrage called 03:10 through FOO Lt Hardie (Hill 167; 60 Bty log 'Blitz Fire'); ~900 rds by 20 and 60 Btys (16 x 25-pdr);
  southern half repeated after first light (60 Bty opened fire 06:30, FOO 'in trouble' and withdrew to Cemetery Hill); all ammunition that could not be
  carried fired before the move (awm52-2-10fd:p10; awm52-2-10fd:p55)**". HQ 22 Bde gives 900 rds 03:00–04:00 and 2,500 rds to 19:00 (awm52-22bde:p80-81),
  and 2/18 gives fire 03:15–04:15 (awm52-2-18:p8). **The three sources agree on ~900 rds.** 03:10 (call) and 03:15 (fire arriving) are consistent.
- `c_losses`: add "2/10 Fd Regt: no casualties to men or equipment; clear of Jemaluang 21:35 (awm52-2-10fd:p10)".
- `j_losses`: add "2/10 Fd: 'heavy casualties to enemy', 'verified by Comd. 2/18 Bn' (awm52-2-10fd:p10); claim".
- `def_units`: keep C_2_10FD. Its sub-units here were 20 and 60 Btys only; 19 Bty was at Mawai under 2/17 Dogras (awm52-2-10fd:p8).

**S48 Johore Bahru Causeway bridgehead (B)**
- `def_units`: add **C_2_10FD** and **C_88FD**. "Major Kerr handled the Artillery plan in support of the withdrawal across the Causeway having under command
  for this purpose 88 Fd. Regt. in addition to 2/10 Fd. Regt."; fire N of line E on call, then a fixed barrage outside line F, dropping to inner line G
  (~200 yd radius from the N end of the Causeway) (awm52-2-10fd:p12). 19 and 60 Btys were on the island from 29 Jan; 20 Bty crossed at 21:05 30 Jan (awm52-2-10fd:p12-14).
- `notes`: add "**no artillery fire required: 'Withdrawal across causeway was effected without incident and without pressure from enemy'; Causeway demolished
  08:00 (awm52-2-10fd:p14)**". This supports the zero-contact coding. The 08:00 time is 15 min earlier than the stand's end (08:15) and 30 min later than the
  2/30 log's 07:30; keep 08:15.

## Singapore Island

**S36 Kranji – Causeway (A)**
- `notes`: add "**2/10 Fd Regt artillery timeline: 2/26 fired its CDF Verey lights but they were not seen by the battery sentries (posted at the guns and at 30 Bn HQ)
  or by the 2/30 FOO; both FOOs had lost their lines and were recalled. First response: G Tp (6 x 4.5-in how, only troop with an intact line, to the 2/30 LO)
  'shortly after 2100' on the LO's order, onto the mouth of S. Mandai and the Causeway; 20 Bty D Tp and 60 Bty E and F Tps on DR orders from RHQ
  (S. Mandai, Kranji Pier, mouth of S. Kranji, N end of Causeway, JB foreshore); 20 Bty C Tp not until ~01:00–02:00 10 Feb (awm52-2-10fd:p24-26;
  awm52-2-10fd:p44-46; awm52-2-10fd:p59)**". This adds to the 2/26 note "SOS fired but no artillery DF": there was DF, but it was late, by runner, and
  mostly from 4.5-in hows. On 7 Feb the same signal was seen and answered at once (awm52-2-10fd:p20).
- `notes`: add "**G Tp fired continuously from 02:00 (100 yd N of Kranji Pier, S. Kranji, JB foreshore, S. Mandai, Mandai Kechil); out of 4.5-in ammunition by
  03:00, 'no How amn could be obtained', withdrawn 04:30 (awm52-2-10fd:p26; awm52-2-10fd:p46)**". 2/30 has 4–5 rpg left at the withdrawal (awm52-2-30:p24-25).
- `notes`: add "**2/10 Fd Regt withdrew 06:00–08:00 to Thomson Rd; 1 x 25-pdr (F Tp) overturned into a gully under shelling and abandoned, made unusable;
  2 trailers lost (awm52-2-10fd:p28; awm52-2-10fd:p48)**". This falls after the stand's end (04:00), so it goes in notes, not `c_losses`.
- `def_units`: add **C_135FD** (B). By arrangement of 4 Feb, Maj Barraclough had 135 Fd Regt fire CDF on the JB foreshore and the Causeway before dawn 10 Feb,
  and the regiment "immediately responded" (awm52-2-10fd:p26; awm52-2-10fd:p48).
- `j_losses`: add "'approx 30 M.L.C or sampans were sunk as direct result of arty fire' (Brig Maxwell, reported in awm52-2-10fd:p26); second-hand claim, low".
- `alt_ja`: add "**first artillery response 'shortly after 2100', after the 2/30 LO's report at 21:00 that 26 Bn had called DF (awm52-2-10fd:p26;
  awm52-2-10fd:p46), vs J Guards landing 21:45 Tokyo = 20:15 (jacar:C14110761400@0954)**". If the J time is right, the guns answered 45 min or more after the
  landing began. Start 21:00 kept.
- `att_arty_note`: add "2/10 Fd: shelling 'continuous instead of being spasmodic' on 9 Feb; 20 Bty HQ dive-bombed ~12:00 (BC lost an arm, 4 vehicles);
  forward Sig Centre destroyed in the afternoon; 60 Bty and 30 Bn HQ lines 'cut to ribbons' 18:00 (awm52-2-10fd:p22-24)".

**S34 Sarimbun / NW beaches (B)**
- `notes`: add "**fire from the 27 Bde front into the landing area: 60 Bty 300–400 rds harassing on S. Skudai and the mainland ~01:00 9 Feb; 20 and 60 Btys
  'search and sweep' N of the 26 and W of the 70 grid lines on HQ RAA orders, ~07:00–11:00 9 Feb, ~800 rds each; 19 Bty roving section ~30 rpg opposite
  S. Skudai on the night 8/9 (awm52-2-10fd:p22; awm52-2-10fd:p42; awm52-2-10fd:p44)**". 2/10 Fd Regt heard of the landing from HQ RAA ~23:00 8 Feb
  (awm52-2-10fd:p22).
- **Red flares:** the diary has no first-hand evidence on 22 Bde's flare calls (the regiment was on 27 Bde's front). Its only bearing is indirect: the
  regiment had laid ~8 mi of cable for 2/15 Fd Regt in 22 Bde's area (awm52-2-10fd:p24), and its own Verey-light DF failed the next night (S36).
  `def_units`: keep C_2_10FD out of S34.

**S35 Tengah – Bulim (B)**
- `def_units`: no change. **C_2_10FDCOY (2/10 Fd Coy, engineers) is not C_2_10FD (the field regiment).** S35 and S34 list the Fd Coy, which is correct.
  The regiment's 19 Bty was in the SW sector with 44 Ind Bde under 5 Fd Regt (awm52-2-10fd:p20; awm52-2-10fd:p42).
- `notes`: add "**19 Bty 2/10 Fd Regt (with 44 Ind Bde) withdrew from Jurong Brickworks in daylight 9 Feb with the main road blocked by infiltrating parties;
  2 x 25-pdr and 2 tractors (A Tp) bogged on an alternative road and abandoned, made unserviceable; harboured 8 MP Jurong Rd 24:00 (awm52-2-10fd:p24;
  awm52-2-10fd:p44; awm52-2-10fd:p57)**". This belongs with whichever stand covers 44 Ind Bde's withdrawal on 9 Feb. S37 is the nearest (see below).

**S37 Jurong Line (B)**
- `notes`: add "**2/10 Fd Regt on 10 Feb: 19 Bty with G Tp deployed sq 7714 (775146–782147) from 15:00, 20 Bty Queens Rd, 60 Bty Raffles College; 'battery
  did not fire' (19 Bty) and no fire on the night 10/11 by 20 and 60 Btys (awm52-2-10fd:p28; awm52-2-10fd:p57; awm52-2-10fd:p59; awm52-2-10fd:p61)**".
  The regiment was moving all day 10 Feb, and none of it fired in support of the line.
- `c_losses`: add "19 Bty 2/10 Fd: 2 x 25-pdr and 2 tractors abandoned in the withdrawal from Jurong 9 Feb (awm52-2-10fd:p24; awm52-2-10fd:p44)",
  if 44 Ind Bde's withdrawal is counted with this stand. Otherwise put it in S35 `notes` as above.

**S41 Holland Road arc (A)**
- `notes`: add "**standing DF in front of 22 Bde from ~22:00 11 Feb, 8 bursts of 3 rds gun fire per hour, troops alternating, 3 regiments on the task
  ('8 r.p.g. per hour during night'); early on 12 Feb 'some rounds were falling too close to our own infantry so elevation was increased by 600 yards
  in all Regts' (awm52-2-10fd:p32; awm52-2-10fd:p57; awm52-2-10fd:p59; awm52-2-10fd:p61)**". This independently confirms the 2/20 note that own artillery
  'caused many casualties in our positions' on the night 11/12 (awm52-2-20:p26).
- `notes`: add "**09:00 12 Feb, on HQ RAA orders, 'at least 100 rounds per 25 pr. (2100 rds)' into Bukit Timah village and the roads N, E and W
  (awm52-2-10fd:p32)**". Implies 21 x 25-pdr in action.
- `att_arty_note`: add "2/10 Fd: long-range shelling of the regiment's area 12 Feb, casualties light (awm52-2-10fd:p32)". This fits JACAR's single mountain
  artillery bn ashore (jacar:C14110761400@0961).

**S45 Adam Rd – Sime Rd – Thomson Rd (C, note only)**
- `notes`: add to the AIF perimeter note "**2/10 Fd Regt in the AIF perimeter from 13 Feb (Tanglin Golf Course, Chatsworth/Rochalie Dr, Grange Rd, Tanglin Hill);
  fire restricted to identified targets; no firing after 11:30 15 Feb; cease fire 20:30; ammunition at cease fire ~9,000 rds 25-pdr, 1,500 rds 4.5-in how,
  250,000 .303 (awm52-2-10fd:p34-36)**". The perimeter was not short of field ammunition at the end.

## New stands

None. The diary gives no stand with all of start, end, units and outcome that is not already in the table.

## Outcome questions (not to apply)

- **S36 `withdrew_ordered`:** the diary fits. At 02:00 10 Feb "30 Bn had been able to maintain their positions but infiltration had occured on 26 Bn front".
  27 Bde intended to withdraw at 04:30 "after blowing of petrol dumps" (awm52-2-10fd:p26). Nothing here argues for `broken`.
- **S31 `withdrew_ordered`:** the diary fits. The order came from a BGS of 3 Ind Corps at 11:00 (awm52-2-10fd:p10).

## Unit ids

All the ids used above exist in `units/units.csv`: C_2_10FD, C_2_10FDCOY, C_88FD, C_135FD, C_5FD, C_2_15FD, C_65BTY, C_2_17DOG, C_44BDE, C_11DIV,
C_22AUSBDE, C_27AUSBDE, C_2_18AIF, C_2_20AIF, C_2_26AIF, C_2_30AIF.

**Missing (no new ids proposed):** the batteries **19, 20 and 60 Btys** and **G Tp** of 2/10 Fd Regt, and the British Bofors troop at Mersing. The stands
use regiments, so C_2_10FD covers them.
**Note for `units.csv` (not edited):** C_65BTY is described as "Australian anti-tank/field battery with the 2/29th at Bakri". This diary has 65 Bty in the SW artillery
sector with 19 Bty until relieved by 5 Fd Regt on 6 Feb (awm52-2-10fd:p16; awm52-2-10fd:p20). This is consistent with 65 Bty being a battery of 2/15 Fd Regt. Its parent
could be C_2_15FD rather than C_8AUSDIV.

## Strength rows for `units/strength_manual.csv` (action = add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_10FD,1941-12-06,awm52-2-10fd:dec-p74,add,665,reported,stated,h,"AF W.3008/3009 field return: 37 offrs, 628 ORs; 3 Lts and 22 ORs short of establishment (awm52-2-10fd:dec-p79-80)",2/10 Fd Regt
C_2_10FD,1941-12-13,awm52-2-10fd:dec-p75,add,649,reported,stated,h,"field return: 37 offrs, 612 ORs; 38 ORs short (awm52-2-10fd:dec-p81-82)",2/10 Fd Regt
C_2_10FD,1941-12-20,awm52-2-10fd:dec-p76,add,649,reported,stated,h,"field return: 38 offrs, 611 ORs (awm52-2-10fd:dec-p83-84)",2/10 Fd Regt
C_2_10FD,1941-12-27,awm52-2-10fd:dec-p77,add,656,reported,stated,h,"field return: 38 offrs, 618 ORs; last return in the files (awm52-2-10fd:dec-p85-86)",2/10 Fd Regt
```

Guns are not men and are not proposed for `strength_manual.csv`. For a units module: **24 x 25-pdr from 12 Jan, 21 from 10 Feb; G Tp 6 x 4.5-in how from 3 Feb**
(awm52-2-10fd:p2; awm52-2-10fd:p18; awm52-2-10fd:p24; awm52-2-10fd:p28; awm52-2-10fd:p32). Campaign losses: 6 killed or DOW, 2 missing, 18 wounded
(awm52-2-10fd:p36-38).

## Rule-ledger evidence

- **R-C2-1** (fire support by line or runner fails when the line is cut): the strongest item in this file.
  - 7 Feb: the CDF signal was seen and both batteries answered at once (awm52-2-10fd:p20).
  - 9 Feb: lines broke "an average of one break every 10 yards". W/T was forbidden by the battalions, then tried and failed. No cable came from Malaya Command.
    Orders went by 6 motor cycles (awm52-2-10fd:p20-24).
  - The 2/26 Verey lights were not seen. Only the one troop with an intact line (G Tp, to the 2/30 LO) fired promptly. The 25-pdrs fired on DR orders, and one troop
    not until 4–5 hours later (awm52-2-10fd:p24-26; awm52-2-10fd:p46; awm52-2-10fd:p59).
  - Mersing: communications to 20 Bty went partly through the civil telephone line (awm52-2-10fd:p6).
  - Suggestion for the rule: planned DF should need a working link (line, or LO with line) from the supported battalion; the visual signal is not a substitute at night under shelling.
- **R-C2-2** (a change of command costs control):
  - Lt-Col Walsh came back from hospital and resumed command at 18:00 9 Feb, three hours before the Kranji landing; Kerr reverted to 2 i/c (awm52-2-10fd:p24).
  - 10–11 Feb: placed under 11 Ind Div for a dawn attack at a 22:30 conference 10 miles from the gun lines. The battalion HQs were never found, the attack did
    not involve 27 Bde, and the regiment was released (awm52-2-10fd:p28-30).
  - 11 Feb: 3 guns of B Tp were taken over by a British officer for some hours (awm52-2-10fd:p32).
- **R-AMB-1** (prepared ambush: one short, heavy fire event): the Nithsdale barrage was a planned 31-minute programme fired on call at 03:10, ~900 rds, with one
  repeat after first light (awm52-2-10fd:p10; awm52-2-10fd:p67-69). The artillery's part of the ambush matches the rule's "one short, heavy fire event".
- **R-WEAR-1** (C supply strain):
  - 2–7 Feb ration of 12 rpg (25-pdr) and 28 rpg (4.5-in how) (awm52-2-10fd:p18).
  - 4.5-in ammunition ran out on 10 Feb (awm52-2-10fd:p26).
  - From 14 Feb ammunition was drawn in the regiment's own vehicles (awm52-2-10fd:p34).
  - Yet 9,000 rds of 25-pdr were on hand at the cease fire (awm52-2-10fd:p36). The strain was in distribution and in the 4.5-in nature, not in total stocks.
- **R-AIR-1** (air superiority): no RAF or RAAF opposition and "A/A fire particularly ineffective". Low-flying aircraft were used as artillery observers (awm52-2-10fd:p18;
  awm52-2-10fd:p34). Camouflaged gun positions were not found from the air, but HQs and vehicles were bombed: 20 Bty HQ on 9 Feb, and 20 lorries and tractors lost
  in all (awm52-2-10fd:p22; awm52-2-10fd:p38).
- **R-TIME-1** (day and night phases): the decisive fire events were at night (barrage 03:10 27 Jan; CDF ~21:00 9 Feb; standing DF 22:00 11 Feb), and so were
  all battery moves under air threat (awm52-2-10fd:p10; awm52-2-10fd:p26; awm52-2-10fd:p32).
