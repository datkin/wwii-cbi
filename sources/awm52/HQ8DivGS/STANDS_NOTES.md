# Proposed changes to `analysis/stands/stands.csv` from the HQ 8 Aus Div GS war diary (AWM52 1/5/17/4) and notes (AWM52 1/5/17/5)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.12); see `analysis/stands/CHANGELOG_awm52_8divgs.md` for every change, the options chosen and
the proposals not applied (the 2/15 Fd Regt gun losses went to S34, not S35; R-ARTY-1 and R-CA-1 not added; outcome questions S36 and S37 open). The text below is the proposal as written.

These are proposals only: `stands.csv` and `units/*` have **not** been edited.

**Citation prefixes.**
- `awm52-8divgs:pNN`: AWM file 4470536 (the war diary and its appendices), by PDF page.
- `awm52-8divgs:notes-pNN`: AWM file 4470537 ("Notes and reports on the Malayan campaign", Changi Oct–Nov 1942), by PDF page.

Times are Malayan local time. Each item gives **field: current → proposed** and the evidence. Priority:
- **A**: a fix to a number or time.
- **B**: adding a note, unit or alt_ja entry.
- **C**: a new stand candidate.

**Caveat for every item.** The diary is a reconstruction. The original was burnt on 15 Feb (awm52-8divgs:p57). January was "compiled
from memory". February is headed "All times approximate" and was probably written by the GSO1's staff after the capitulation. HQ-level
times are times of *report* at Div HQ, not times of the event. **None of the proposals replaces a unit-diary time with an HQ time.**
`analysis/stands/CHANGELOG_awm52_2-29.md` and `CHANGELOG_awm52_2-30.md` were read first; nothing here reverses a change applied there.

## Gemas and Muar

**S23 Gemas (B)**
- `notes`: add "Div HQ log: 27 Bde reported Gemas bridge demolished 0400 15 Jan; 1100 sitrep, tanks crossed the bridge, 'Six tanks destroyed
  by 2/30 bn', 2/15 Fd Regt ordered to fire on the bridge (awm52-8divgs:p6); times are of report at HQ, Jan log compiled from memory (awm52-8divgs:p57)".

**S22 Gemencheh (B)**
- `notes`: add "Div HQ log has '2/30 bn heavily engaged' at 1130 14 Jan (awm52-8divgs:p5), ~5 h before the ambush; a reconstruction
  artefact. Do not use".

**S26 Bakri / S27 Parit Sulong (B)**
- `notes` (S26): add "Div HQ: GOC verbal orders 0700 17 Jan sending 2/29 by MT to recapture Muar, 2/19 to follow; 1600 19 Jan Muar Force
  ordered to withdraw to Yong Peng (awm52-8divgs:p6; awm52-8divgs:p7)".
- `notes` (S27): add "Div HQ 1000 20 Jan: Muar Force cut off at Parit Sulong bridge; 1000 22 Jan GOC message in clear to destroy equipment
  and scatter; 2200 22 Jan Anderson reached Yong Peng X rds with 80; 1700 23 Jan a further ~100 (awm52-8divgs:p8; awm52-8divgs:p9)".
- `notes` (S27): add "relief attack: 53 Bde under Westforce 1100 21 Jan, ordered to attack Bt Payong 1400, postponed to 1700, then first
  light, then 0800 22 Jan; dive-bombed 0740 (awm52-8divgs:p8; awm52-8divgs:p59)". This is evidence for R-C2-2: a newly attached brigade
  could not attack the same day.

## Johore withdrawal

**S33 Namazie (B)**
- `notes`: add "Div HQ 1830 28 Jan: 2/30 heavily attacked, counter-attacked with the bayonet; enemy 'released what was thought to be a type
  of gas' which halted the counter-attack, later found to be a yellow powder (awm52-8divgs:p11)". This is consistent with the 2/30 16:40
  bayonet counter-attack already in `notes`.
- `notes`: add "Div HQ 2100 26 Jan: CO 2 Gordons withdrew to ~42½[?] MP without orders from 27 Bde; culvert not demolished (awm52-8divgs:p10)".
  This is the night before the stand starts and bears on R-BRG-1.

**S54 30 MP N of Kulai (B)**
- `notes`: add "Div HQ 0820 29 Jan: all withdrawal times advanced 24 h for pressure on the right and a threat from Pontian Ketchil; 23 MP
  posn to be held one day only (awm52-8divgs:p12)". This explains the 18:00 withdrawal order.

**S48 Causeway bridgehead (B)**
- `notes`: add "Div HQ: G1 (Thyer) and AQ (Broadbent) waited on the Causeway for the last of the AIF, 0500 31 Jan (awm52-8divgs:p12); App C:
  last vehicles over ~0530, culverts nearly failed under Marmon Harringtons; timings advanced so rear elements left the embussing point at
  0100 not 0300 (awm52-8divgs:p60-62)". The current `end` 08:15 is kept: it is the Causeway blow.

## Singapore Island

**S34 Sarimbun (B)**
- `alt_ja` / `notes`: add "Div HQ log 2240 8 Feb: landings on the 2/19 front 'at about 2130'; line comms out, W/T ineffective, 'NOT thought
  to be serious' (awm52-8divgs:p31-32); J first waves 22:40/22:50 Malaya (jacar singapore_summary). The HQ '2130' is earlier than both J
  and the unit diaries; a reconstruction". **Do not change `start`.**
- `notes`: add "44 Bde arty sank one boat at the S. Poyan mouth 630195, 2315 8 Feb; both 6-in guns at Pasir Laba out of action by ~2400
  (awm52-8divgs:p32)".

**S35 Tengah – Bulim (A/B)**
- `c_losses`: add "**2/15 Fd Regt lost 4 x 25-pdr, 3 x 18-pdr, 1 x 4.5-in How by 1100 9 Feb** (awm52-8divgs:p36-38)". (A)
- `notes`: add "Div HQ: GOC ordered Comd 22 Bde by phone at 0930 to counter-attack with 2/29; at 1300 2/29 'had not counter attacked as
  situation too confused'; 1400 GOC ordered 22 Bde to deny Bulim until 0600 10 Feb, then form a line with 12 Bde from 707196 to 705167
  (awm52-8divgs:p36-38). 22 Bde received this order at 0001 10 Feb (awm52-22bde:p120)". This is a 10-h order lag (R-C2-1). (B)
- `def_units`: no change. 2/15 Fd Regt (`C_2_15FD`) is not listed; add it if the stand counts supporting artillery (2/15 was in the
  22 Bde sector: 16×25pr, 4×18pr, 10×4.5H on 8 Feb, awm52-8divgs:p30). (B)

**S36 Kranji – Causeway (B)**
- `notes`: add "**Div HQ log has no record of a 27 Bde withdrawal request or permission on 9/10 Feb.** Its entries are:
  2100 9 Feb landings at the Causeway and Kranji (awm52-8divgs:p42);
  0700 10 Feb 27 Bde 'had withdrawn', 2/30 astride Mandai Rd at 738236 (awm52-8divgs:p44);
  2/26 held until the Causeway petrol dump was blown at 0930, then withdrew to Mandai–Bt Panjang (awm52-8divgs:p44);
  1500 27 Bde ordered back to the Causeway area under 11 Ind Div (awm52-8divgs:p46).
  The Bde's 22:30 'final permission' from 'Force HQ' (awm52-27bde) is therefore neither confirmed nor contradicted. All Div records were
  destroyed or lost at Holland Rd on 10 Feb (awm52-8divgs:p44)".
- `notes`: add "Malaya Comd ordered the Kranji ammunition dump blown at 1400 9 Feb; at 0300 10 Feb it was not blown and the site was in
  enemy hands (awm52-8divgs:p38; awm52-8divgs:p44)". This bears on R-BRG-1 and demolition failure.
- `notes`: add "Oakes (2/19) appointed to command 2/26 at 1130 7 Feb (awm52-8divgs:p28); Bde has the take-over 08:30 8 Feb, 2/26 07:45 9 Feb".
  This is a relief in the line ≤2 days before the assault (R-C2-2).

**S37 Jurong Line (A/B)**
- `notes`: add "Div HQ: line planned from 3 Feb (Wyett and Frazer recce S. Jurong–S. Kranji, awm52-8divgs:p23; RAA recce 5 Feb 'already
  reconnoitred by the inf', awm52-8divgs:p27). 9 Feb: 1430 GOC refused the BM 22 Bde / 44 Bde concerted plan to occupy it; 1500 GSO1
  warned RAA on his own view that it 'would be necessary'; 1600 GOC, back from Malaya Comd, ordered it occupied (awm52-8divgs:p38-40)".
  This supports the current `prep`. (B)
- `outcome_note`: add "Div HQ 0800 10 Feb: final-perimeter O.O. issued 'NOT to be acted on until further advice'; 1300 22 Bde found withdrawing
  on it and ordered to stop in the Bt Panjang area (awm52-8divgs:p44)". This is the "misread perimeter instruction", from the issuing HQ's
  side. (B)
- `notes`: add "1500 10 Feb GOC's three-brigade counter-attack (Paris right, Coates centre, Taylor left; phase lines to 704167–706195 by 1800
  11 Feb) issued through the GSO II, 'no recces ... Orders were issued piecemeal' (awm52-8divgs:p46)". It links S37 to S38 and S39. (B)
- `end`: 15:00. Keep. The HQ log gives no better time. (A: none.)

**S38 Bukit Panjang (B)**
- `notes`: add "Div HQ 2200 10 Feb: large enemy force with tanks through Bt Panjang village going S; the 12 Bde attack timed for 1800 had
  not taken place; enemy between 12 and 27 Bdes; 2/29 'disintegrated' (3 coys under 12 Bde; Bn HQ, 1 coy and stragglers to Hall Rd)
  (awm52-8divgs:p46-48)". Agrees with J (5 Div head S of Bt Panjang 21:30 Malaya).

**S39 Jurong Rd / X Bn (B)**
- `notes`: add "Div HQ 1600 10 Feb: X Bn **of 600** formed at the Union Jack Club under Boyes; with 2/18 and 2/19 it formed 22 Bde; 22 Bde
  to 733153–732140 (awm52-8divgs:p46)". The 600 is a third figure, against 22 Bde ~550 fit men / 450 in companies and Wigmore ~200. Do
  not change `def_men`.
- `notes`: add "0200 11 Feb HQ RAA surrounded; 0500 22 Bde HQ surrounded, reopened 0930 at 767128 (awm52-8divgs:p50)".

**S41 Holland Road arc (B)**
- `notes`: add "Div HQ 12 Feb 1000: Varley appointed to 22 Bde (Taylor relieved[?]); Wyett GSO II; Callaghan back as CRA (awm52-8divgs:p52).
  1300/1700 11 Feb 22 Bde asked to straighten the line; told a line would be formed astride the Bt Timah Rd behind Holland Rd
  (awm52-8divgs:p51)". A commander change during the stand (R-C2-2).

**S53 Mandai Rd (B)**
- `notes`: add "Div HQ: 27 Bde from Nee Soon to 9 MP Thompson Rd 0600 11 Feb; 2/26 withdrew down the pipeline to the Racecourse 1030
  (awm52-8divgs:p50-51)". These are the brigade moves around the 2/30 fight.

## Outcome questions (not to apply)

- **S36.** The `notes` say "Outcome is a command decision, not defeat". The HQ log's silence on any permission, and its 1500 10 Feb order
  returning 27 Bde to the Causeway area under 11 Div (awm52-8divgs:p46), raise the question whether the Div HQ regarded the withdrawal as
  authorised. `withdrew_ordered` could be questioned but should not be changed on this evidence.
- **S37.** The HQ log shows the line was ordered at 1600 9 Feb and partly abandoned by 1300 10 Feb on a misread O.O. (awm52-8divgs:p44).
  Is this `withdrew_ordered` or a C2 failure outcome? Keep the outcome and use it as the R-C2-1 example.

## Strength rows for `units/strength_manual.csv` (proposed, action=add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_XBN,1942-02-10,awm52-8divgs:p46,add,600,reported,approx,l,"'X' Bn of 600 formed at Union Jack Club under Boyes, 1600 10 Feb; Div HQ log, reconstruction ('All times approximate'); probably the planned figure (cf. 22 Bde 450-550, Wigmore ~200)",X Bn
C_DALFORCE,1942-02-01,awm52-8divgs:p14,add,3000,reported,approx,l,"Dalforce Chinese irregulars about 3000; companies of about 200 to 22 and 44 Bdes; Div HQ Feb log (reconstruction)",DALFORCE
C_MUARFORCE,1942-01-22,awm52-8divgs:p9,add,80,after_loss,stated,m,"Lt-Col Anderson (comd Muar Force) picked up with 80 personnel immediately N of Yong Peng X rds, 2200 22 Jan; a further ~100 reached Yong Peng 1700 23 Jan (awm52-8divgs:p9); Jan log compiled from memory",MUAR force
```

Gun states for a guns column, if `strength_timeline` takes them (the `guns` column exists there): C_2_10FD 3 Feb 24×25pr + 6×4.5H;
C_2_15FD 3 Feb 16×25pr + 4×18pr + 10×4.5H, 9 Feb less 4×25pr, 3×18pr, 1×4.5H; C_4ATKAUS 3 Feb 30×2pr, 12[?]×75 mm, 4 Breda (estab
36×2pr) (awm52-8divgs:p23; awm52-8divgs:p36-38). C_5FD SW sector 16×4.5H; C_350BTY 8×25pr (awm52-8divgs:p28; awm52-8divgs:p30).

**Unit ids not in `units/units.csv`:**
- Pasir Laba fort battery (2×6-in, 2×3.7-in How, 2×18-pdr Mk II; awm52-8divgs:p19);
- No 2 Coy AASC (HQ defence, 180 men; awm52-8divgs:p53);
- 2/3 Reserve MT Coy (awm52-8divgs:p32).

## Rule-ledger evidence

- **R-C2-1** (orders by line or runner fail):
  - 8 Feb 2240 "line comms out, W/T ineffective" (awm52-8divgs:p32);
  - Div order of 1400 9 Feb reached 22 Bde at 0001 10 Feb (awm52-8divgs:p38; awm52-22bde:p120);
  - perimeter O.O. misread as executive (awm52-8divgs:p44);
  - "Orders were issued piecemeal" (awm52-8divgs:p46);
  - Muar Force told in clear after the ciphers were lost (awm52-8divgs:p8).
  - Notes: V/S useless over ~200 yd, and the 101/108 sets are range-limited (notes-p7; notes-p99); "infn from the rear ... sketchy ...
    because of time lag" (notes-p5).
- **R-C2-2** (a change of commander or relief costs a day):
  - 53 Bde could not attack on the day it came under command (awm52-8divgs:p8; awm52-8divgs:p59);
  - 7 Feb changes of three battalion commanders, 2 days before the landing (awm52-8divgs:p28);
  - 12 Feb Varley for Taylor (awm52-8divgs:p52).
- **R-BRG-1** (demolition vs repair race):
  - six 60-ft gaps blown 2100–0300; Japanese repair parties at work on the last one at 0900 (notes-p122);
  - "an amazing ability to quickly repair demolitions" (notes-p102);
  - unlimited green timber (notes-p3; notes-p97);
  - Kranji dump not blown before capture (awm52-8divgs:p44);
  - Gordons' culvert not blown (awm52-8divgs:p10);
  - Scudai bridge blown but a false report of the Tebrau loop bridges (awm52-8divgs:p60-62).
- **R-CBT-2** (tank vs A/T): the 2-pdr "more than a match for med tks and lt tks"; the 25-pdr AP/HE destroys both "with practical certainty"
  (notes-p101); 18-pdr "Very good in a tk role" (notes-p7); tanks road-bound (notes-p6; notes-p99).
- **R-CUT-1 / R-AMB-1** (envelopment, road blocks): "Main attack never frontal. Locate enemy and try to outflank" (notes-p94); the
  two Japanese "set pieces" (notes-p103); road block behind a bend with MGs set back on both sides (notes-p78).
- **R-DISP-1** (losses mostly dispersed): paybooks of 819 killed against 2,215 missing (notes-p23); Muar Force came out in parties of 80 and
  ~100 over 24 h (awm52-8divgs:p9).
- **R-WEAR-1** (C fatigue, J supply): Japanese with no B Echelon, living off the country for 40 days (notes-p95); man-load and skin disease
  (notes-p100); 7 days' emergency rations ordered 2 Feb (awm52-8divgs:p21); water cut 13 Feb (awm52-8divgs:p53); ammunition limits of
  25pr 13[?] rpg/day from 2 Feb (awm52-8divgs:p17-19).
- **R-AIR-1** (air): air–ground co-operation, spotting and smoke marking (notes-p78; notes-p95); repeated fighter-cover requests refused or
  "unlikely" (awm52-8divgs:p10-11).
- **R-FOG-1** (envelopments hidden): patrols at least 1000 yd forward; "absence of continuous patrols ... particularly on the Island"
  (notes-p4).

**Proposed new rules** (detail in `lessons.md`):
- **R-MORT-1**: the Japanese 4" mortar out-ranges the British 3" (~5,000 vs 1,600 yd), so C units cannot counter-mortar; the British bomb
  is the more lethal (notes-p115).
- **R-ARTY-1**: Japanese artillery shoots and moves before C counter-battery fire arrives, but is weak per gun, and Japanese troops fear
  C artillery (notes-p77; notes-p79; notes-p8).
- **R-CA-1**: an immediate counter-attack on a freshly taken position is favoured (notes-p103, paras 49, 55).

## New stand candidates

None. The HQ log gives no stand with start, end, units and outcome all stated that is not already in the table.

## Addendum: syndicate reports (APPLIED)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md`
(stands v0.23); see `analysis/stands/CHANGELOG_awm52_8divgs.md`, section "Addendum (v0.23): syndicate reports", for every change and the
proposals not applied (Buloh Kasap not added as a stand; lorry lift went to R-LIFT-1, not R-TIME-1; S34 and S27 each got one appended
clause). The text below is the proposal as written.

Second pass over 4470537 (notes-p9–12, 24–93, 107–121, 125–127; extracts in `lessons.md` sections 3, 6a, 10–23). These are Changi
syndicate treatises written from memory in Oct 1942; none gives a stand's start, end, units and outcome together.

**New stand candidates.** One, weak:
- Buloh Kasap bridge (27 Aus Bde withdrawal S of Segamat, c. 21 Jan 42 [date not in source]): "the ground on the S. side of the river
  was ideally suited to defence but the troops moved further back when the bridge was blown and the Japs repaired it as they wanted
  to" (notes-p62). No times, units or losses given; only add as a stand if Wigmore or the 27 Bde/2/26–2/30 diaries supply them.
  Otherwise use it as R-BRG-1 evidence (uncovered demolition).

**Evidence for existing stands** (no field changes proposed):
- S34 Sarimbun / NW beaches: "two platoons of M.M.G.s, in section posts, were in action from 2130 hrs to 0230 hrs on the following
  morning at ranges down to 20 yds"; not overrun (notes-p111). The 2130 start is an hour before the S34 start of 22:30; treat as
  memory, not a correction. Infiltration at the landing "to previously selected R.V.s in rear" (notes-p43). Two days later "one
  platoon was in action in daylight for two hours covering the withdrawal of 20th[?] Bn" (notes-p111): probably 2/20 Bn, 10–11 Feb.
- S26 Bakri: "At BAKRI when the Japanese Imperial Guard attacked 2/29 Bn their men received far more than they gave, & were forced to
  flee"; 2/29 casualties "from rifle & LMG nests in trees" (notes-p46; notes-p43).
- S27 Parit Sulong: "approx 120 A.I.F. and [?] Indian wounded" captured and killed (notes-p44). Fits the c_losses/notes field only
  as a memory figure.
- S22/S23 Gemas: "after the ambush by 2/30 Bn, enemy planes were quickly overhead & rendered close support to their own fwd tps"
  (notes-p43); supports `air` = J for S23.
- S36 Kranji / 22 Bde front: "Approx 1 Coy of enemy who filtered through 2/20 Bn area of Kranji front, passing by a battery of 2/15 Fd
  Regt without molesting it" (notes-p71); the stand the "Kranji front" means is unclear [?].
- S31 Nithsdale / Jemaluang: "Prams, rickshaws, and bicycles roped together were used to carry M.M.G. and portions of mountain guns"
  at Jemaluang (notes-p71).

**Rule-ledger evidence** (quantitative items only):
- **R-MORT-1**: J 2" ~700 yd, J 4" ~4000 yd, British 2" 475 yd, British 3" 1500 yd (notes-p32); British 3" max 1600 yd (notes-p114);
  J 4" "4000[?]x" (notes-p46); Gordon's "[3/5/8],000" overtyped (notes-p115); mortars as batteries need ~4000 yd range (notes-p39);
  two detachments' mortars in one truck by divisional order (notes-p34); J mountain gun ~3000 yd, crew 12 (notes-p66).
- **R-TIME-1**: up to 60 men with bicycles per 3-ton truck (notes-p57); up to 80 per 3-ton GS on short hauls, from reports (notes-p118);
  British load 15–20 men per 3-ton (notes-p44); fully equipped Japanese run 2–3 mi (notes-p57); whole companies moved by bicycle or
  collected transport (notes-p52; notes-p65); 100 men to haul a mountain gun (notes-p118); halts of "some hours" after a success, on
  at least 2 occasions (notes-p72).
- **R-CUT-1**: road cut "one or two mls beyond the point where first contact had been made" (notes-p43).
- **R-BRG-1**: five bridges blown by night and overcome by next morning (notes-p45); roads and bridges usable "within a mere matter of
  hours" (notes-p27); one span blown in most bridges Johore Bahru[?]–K.L., jacked and pig-styed (notes-p126).
- **R-WEAR-1**: Japanese front line relieved every 24 h at dusk (notes-p58); British fighting 15–18 h a day, some units a week in action
  (notes-p59); light-automatic gunners had fired ~10 rds per gun before action (notes-p59); "two drivers ... on any trip of over 100
  miles" (notes-p119); Bn tpt pl 1 Sgt, 1 Cpl, 55 drivers (notes-p120); 36 grenades 24 per platoon (notes-p29).
- **R-MG-1**: MMG platoons in section posts 2130–0230 at the landing, ranges to 20 yd, not overrun (notes-p111); one platoon two hours
  covering a withdrawal (notes-p111); MG pl transport 6 × 1-ton trucks, 3 + 1 M/C proposed, 2 + 1 minimum (notes-p111); 2/4 MG Bn 13
  months' training without infantry exercises (notes-p112).
- **R-C2-1**: 109 set with dipole "good for 20-hour service up to 100 miles"; 108 set inadequate in Bns (notes-p93; notes-p92); 6-line
  switchboards for Bns (notes-p84).
- **R-FOG-1**: visibility in rubber "never more than a few hundred yards", jungle "almost nil" (notes-p51); average target distance
  "100x-150x or less" (notes-p73).
- **R-ARTY-1** and **R-C2-2**: no new quantitative items (qualitative only: artillery under Bn command worked, centralised control lost
  time on the Island, notes-p92; a new officer affects discipline, notes-p64).
- **R-AIR-1**, **R-CBT-2**, **R-AMB-1**: no new quantitative items.
