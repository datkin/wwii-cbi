# Stands table: changes from the HQ 8 Aus Div GS war diary (2026-12-19)

Applies the proposals in `sources/awm52/HQ8DivGS/STANDS_NOTES.md` (AWM52 1/5/17/4, HQ 8th Australian Division General Staff war diary,
Jan-Feb 1942, AWM file 4470536; and AWM52 1/5/17/5, "Notes and reports on the Malayan campaign", file 4470537) to `stands.csv`, and adds
three strengths to `units/strength_manual.csv`, evidence to ten rule-ledger rows and one new row (R-MORT-1), and logistics facts to
`docs/design/logistics-evidence.md`.

**Conventions.**
- Citation: `awm52-8divgs:pNN` (war diary file, PDF page) and `awm52-8divgs:notes-pNN` (notes file, PDF page); see
  `sources/awm52/HQ8DivGS/README.md`. Two cross-references keep their own form (`awm52-22bde:p120` for the 00:01 arrival of the 9 Feb
  order, `awm52-22bde:p140` in a strength note). Every awm52-8divgs citation used in a changed field was also appended to that stand's
  `sources` (including the reliability cites p57 and p14 named in the prefixes).
- **Reliability.** The diary is a **reconstruction**: the original was burnt at Tanglin on 15 Feb (covering minute, awm52-8divgs:p57); the
  January typescript was 'compiled from memory'; the February 'Rough War Diary' is headed 'All times approximate' (p14) and was probably
  written by the GSO1's staff after the capitulation. Its times are times of **report at Div HQ**, not of the event. It is a lower
  authority for times than the brigade and battalion logs already applied, and was used mainly for the **divisional order chain**,
  which no lower formation records. Every added value carries one of the prefixes 'Div HQ log (Jan typescript 'compiled from memory' ...;
  times of report at Div HQ)' or 'Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction ...)'. The notes file
  (Changi lectures and syndicate treatises, Oct-Nov 1942) is opinion written from memory; it went only to the rule ledger and the
  logistics file, never to a stand field.
- **Times.** Malayan local time. **No `start` or `end` changed** and no `duration_h` was recomputed.
- "Add" proposals were appended with "; " (`def_units` and `sources` with ";"). One clause was **rewritten in place**: the consolidated
  S34 `alt_ja` landing-time clause, into which the Div HQ's 21:30 was inserted, in time order, between 2/19's 20:30 and the 22 Bde log's
  21:45, flagged as a reconstruction 'unreliable for times'. Nothing was removed or replaced. In the table, an appended change shows the
  old text truncated with "(kept)" and the new text as "+ ...". The text is ASCII ("1/2", "-", plain quotes; the notes' en dashes and
  "1/2" sign converted).
- **Diary against JACAR.** One conflict: **S34**, the HQ log's 22:40 report of landings 'at approx 2130 hrs' against J crossing 22:30 and
  18 Div ashore 22:40. It went into the one consolidated `alt_ja` clause (now six Australian times: 20:15-21:00 2/4 MG, 20:30 2/19,
  21:30 Div HQ, 21:45 22 Bde, 22:00 2/20, ~22:30 2/18); start kept 22:30. The S38 22:00 'tanks through Bt Panjang going south' agrees
  with J 5 Div's head S of Bt Panjang at 21:30, and the 11 Feb 09:45 air-dropped surrender summons agrees with J's morning drop; neither
  is a conflict. The S22 11:30 14 Jan '2/30 bn heavily engaged' (about 5 h before the ambush) is not a JACAR conflict but a
  reconstruction artefact; it is recorded in `notes` as unreliable and used for nothing.
- **Between sources** (recorded, nothing overwritten): S35 the 9 Feb counter-attack order (Div: GOC by telephone 09:30; 22 Bde: by
  Capt Butler 09:30; 2/29: 08:45) and the Bulim order (Div 14:00; 22 Bde by phone 15:00, the written order at 00:01 10 Feb); S36 Oakes's
  appointment 11:30 7 Feb (Div) against his take-over 08:30 8 Feb (Bde) and 07:45 9 Feb (2/26); S37 the three-brigade counter-attack
  15:00 (Div) against 15:30 (22 Bde); S39 X Bn 600 (Div) against ~450-550 (22 Bde App A) and ~200 (Wigmore); S41 Taylor's relief 10:00
  12 Feb (Div, 'relieved [?]') against his hand-over 07:00 (Bde); S48 last vehicles over the Causeway ~05:30 (App C) against 04:45
  (27 Bde); S33 the Gordons' withdrawal of 26 Jan 'without orders from 27 Bde' (Div), which sides with the Bde log against the Gordons
  diary.
- **Values replaced because they were inferences or codings:** none.
- `outcome`: no proposal touched it; none changed. The two outcome questions in the notes (S36, S37) are listed in section 3.
- Unit ids: one added to `def_units` (C_2_15FD in S35); it exists in `units/units.csv`. Missing ids (not added): see section 3.

**Options chosen** (where the notes offered a choice or the review asked for one): S34 `alt_ja` - the '2130' into the consolidated
clause as the Div HQ variant, flagged unreliable, start not changed; S35 `c_losses` (2/15 Fd Regt's 4 x 25-pdr, 3 x 18-pdr, 1 x 4.5-in)
**put in S34 `c_losses` instead**, beside Kirby's 8 guns, which it breaks down (4 + 3 + 1 = 8): the guns were lost 'during withdrawal'
from the 22 Bde sector overnight and reported at 11:00, so entering them in S35 as well would count one loss in two stands; S35
`def_units` + C_2_15FD (the notes' condition is met: the table lists supporting artillery in S26, S27, S33 and S34, and the diary has
'A' and 'B' tps of 2/15 in support of 2/29 at 733195/732195, p36); S37 the 15:00 10 Feb counter-attack in `notes` (it is the order that
ended the line) and the 08:00 O.O. / 13:00 halt in `outcome_note` (the 'misread perimeter instruction' already named there); S41 the
22:30 12 Feb withdrawal added to `notes` as a check on end 23:00 (it agrees).

**Totals.** 34 field changes (34 distinct fields) in 15 existing stands (S22, S23, S26, S27, S33, S34, S35, S36, S37, S38, S39, S41,
S48, S53, S54; 15 of them are the `sources` additions). No new stands. No time, duration, outcome or numeric field changed; one unit id
added (C_2_15FD to S35 `def_units`). Three strength rows. `analyse.py` output unchanged.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S22 | notes | Not a defensive stand in the strict sense; useful for ambush... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 27 Bde advised Force HQ 11:30 14 Jan that '2/30 bn heavily engaged' (awm52-8divgs:p5), about 5 h before the ambush (16:20); a reconstruction artefact, not used for any time | awm52-8divgs:p57;awm52-8divgs:p5 | Div HQ time flagged as unreliable; start kept |
| 2 | S23 | notes | Senshi Sosho: dusk attack broke into Gemas 20:30 15 Jan (Tok... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 04:30 15 Jan 27 Bde reported the bridge over R. Gemas demolished at 04:00; 11:00 sitrep: enemy tanks had crossed the Gemas bridge, 'Six tanks destroyed by 2/30 bn', 2/15 Fd Regt ordered to fire on the bridge (awm52-8divgs:p6); second-hand, agrees with the 6 tanks in outcome_note | awm52-8divgs:p57;awm52-8divgs:p6 | Div HQ report of the action |
| 3 | S26 | notes | Senshi Sosho: Kokushi unit broke off after hard fighting at ... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 07:00 17 Jan the GOC gave CO 2/29 verbal orders to move at once by troop-carrying MT to recapture Muar, 2/19 to follow and stabilise that front (awm52-8divgs:p6); 08:00 18 Jan the GSO1 at Bakri: 45 Bde 'badly cut up', 2/29 holding fwd of Bakri X rds (awm52-8divgs:p6); 15:00 19 Jan most of 45 Bde staff casualties, Lt-Col Anderson (2/19) commanding, the remnants henceforth 'MUAR force'; 16:00 19 Jan message ordering Muar Force to withdraw to Yong Peng (awm52-8divgs:p7) | awm52-8divgs:p57;awm52-8divgs:p6;awm52-8divgs:p6;awm52-8divgs:p7 | divisional order chain |
| 4 | S27 | notes | Senshi Sosho: 'almost destroyed' 22nd. Sustained cut-off wit... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 10:00 20 Jan advice that Muar Force was cut off by the enemy holding Parit Sulong br (awm52-8divgs:p8); 10:00 22 Jan, W/T contact lost and the Muar Force ciphers destroyed, the GOC ordered a message in clear every half hour to destroy equipment and scatter, 'not received, but comd MUAR force had made same decision earlier' (awm52-8divgs:p8); 22:00 22 Jan Anderson picked up with 80 men immediately N of Yong Peng X rds; 17:00 23 Jan a further party (approx 100) reached Yong Peng (awm52-8divgs:p9); relief attack: 53 Bde under Westforce 10:30[?]-11:00 21 Jan and ordered to take the Bt Payong defile at 14:00; put back to 17:00, then first light, then 08:00 22 Jan 'owing to insufficient arty preparation'; dive-bombed from 07:40 and postponed indefinitely (awm52-8divgs:p8; App B, awm52-8divgs:p59): the relieving brigade could not attack on the day it came under command | awm52-8divgs:p57;awm52-8divgs:p8;awm52-8divgs:p8;awm52-8divgs:p9;awm52-8divgs:p8;awm52-8divgs:p59 | divisional order chain; relief attempt |
| 5 | S33 | notes | D Coy 2/29 with 2/26 near Rengam, 25-27 Jan; 'strong enemy a... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 21:00 26 Jan 27 Bde reported that the CO Gordons had withdrawn the Bn to approx 42 1/2[?] MP 'without orders from 27 Bde', culvert at 4?[?] MP not demolished (awm52-8divgs:p10): a second-hand reading on the Bde log's side of the Gordons dispute above; 18:30 28 Jan 27 Bde reported 2/30's bayonet counter-attack halted by 'what was thought to be a type of gas', later found to be an innocuous yellow powder; Malaya Comd notified 19:00 (awm52-8divgs:p11) | awm52-8divgs:p57;awm52-8divgs:p10;awm52-8divgs:p11 | Div HQ reports; the 'without orders' reading bears on the Gordons dispute |
| 6 | S54 | notes | New in the 2/26 Bn diary pass (STANDS_NOTES 'NEW (C)'); Kirb... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 08:20 29 Jan units told that, for pressure on the right flank and a possible threat from Pontian Ketchil, all withdrawal times were advanced 24 h and the 23 MP position was to be held one day only (awm52-8divgs:p12): the context of the 18:00 withdrawal order | awm52-8divgs:p57;awm52-8divgs:p12 | explains the withdrawal order |
| 7 | S48 | notes | Zero-contact control case (planned withdrawal unmolested). R... (kept) | + Div HQ log (Jan typescript 'compiled from memory' after the original was burnt 15 Feb, awm52-8divgs:p57; times of report at Div HQ): 05:00 31 Jan the G1 (Thyer) and AQ (Broadbent) waited on the Causeway for the last of the AIF (awm52-8divgs:p12); App C (unsigned, the GSO1's view in the third person): after an 18:00 30 Jan report of Japanese in Kulai village (a small party with light mortars, pushed out) the G1 advanced the withdrawal so that the rear elements left the embussing point near the 14 MP at 01:00 instead of 03:00; a false D.R. report that the Tebrau loop bridges were blown, while the Scudai Br had been blown by 11 Ind Div; two culverts on the loop nearly failed under Marmon-Harringtons (troops debussed, vehicles manhandled over), one carrier lost; last vehicles over the Causeway about 05:30 (awm52-8divgs:p60-62); end 08:15 kept (the Causeway blow) | awm52-8divgs:p57;awm52-8divgs:p12;awm52-8divgs:p60-62 | Div HQ view of the withdrawal |
| 8 | S34 | alt_ja | time: 2/19 C.2118 has B and D Coys reporting the enemy cross... (rest kept) | inserted after the 2/19 time: 21:30 (Div HQ log, 22 Bde's report at 22:40 of landings 'at approx 2130 hrs' on the 2/19 front; Feb log 'All times approximate', a reconstruction, unreliable for times (awm52-8divgs:p31-32)), 21:45 (22 Bde log | awm52-8divgs:p31-32 | HQ '2130' inserted into the consolidated landing-time clause as the Div HQ variant, flagged unreliable; start kept |
| 9 | S34 | notes | Odds ~5:1 (kirby1:6891); J had 13 bns in assault + 5 reserve... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 22:40 8 Feb 22 Bde reported landings on the 2/19 front 'at approx 2130 hrs'; 'line comms with fwd posts were out, and wireless was not effective'; the situation 'NOT thought to be serious'; 2/29 warned (awm52-8divgs:p31-32); 23:00 one 6-in gun at Pasir Laba fort out of action, both by ~24:00 (awm52-8divgs:p32); 23:15 44 Bde arty engaged boats in the mouth of the S. Poyan 630195, one sunk (awm52-8divgs:p32); 23:50 2/29 ordered to Tengah under 22 Bde; 01:00 9 Feb its transport had not arrived; 04:30 22 Bde HQ withdrawing to Bulim, 'unknown where actual front of Bde was situated' (awm52-8divgs:p32; awm52-8divgs:p34) | awm52-8divgs:p14;awm52-8divgs:p31-32;awm52-8divgs:p32;awm52-8divgs:p32;awm52-8divgs:p32;awm52-8divgs:p34 | Div HQ view of the landing night |
| 10 | S34 | c_losses | 2/18 ~half reached bn perimeter; ~400 by afternoon 9th (kirb... (kept) | + 2/15 Fd Regt's guns (Kirby's 8, above): 4 x 25-pdr, 3 x 18-pdr and 1 x 4.5-in How, with some wireless sets and line cable, lost 'during withdrawal', reported by HQ RAA 11:00 9 Feb (Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ), awm52-8divgs:p36-38) | awm52-8divgs:p14;awm52-8divgs:p36-38 | proposed for S35 c_losses; put here beside Kirby's 8 guns (same loss, sum 8) to avoid counting it in two stands |
| 11 | S35 | def_units | C_22AUSBDE;C_2_29AIF;C_JINDISF;C_ASRB;C_2_18AIF;C_2_19AIF;C_MERRETT;C_2_20AIF;C_2_4MG;C_4ATKAUS;C_2_10FDCOY | C_22AUSBDE;C_2_29AIF;C_JINDISF;C_ASRB;C_2_18AIF;C_2_19AIF;C_MERRETT;C_2_20AIF;C_2_4MG;C_4ATKAUS;C_2_10FDCOY;C_2_15FD | awm52-8divgs:p36-38 | 2/15 Fd Regt RHQ 722193, 'A' and 'B' tps in action 733195/732195 in support of 2/29 (awm52-8divgs:p36-38); supporting artillery is listed in S26, S27, S33, S34 |
| 12 | S35 | notes | start 07:15 9 Feb (was 10:00): 2/29 in position at the Tenga... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 09:30 9 Feb the GOC ordered Comd 22 Bde by telephone to counter-attack with 2/29 (Bde log: the order brought by Capt Butler, Div LO, 09:30); 13:00 22 Bde reported it was re-forming near Bulim and 2/29 'had not counter attacked as situation too confused'; 14:00 the GOC ordered 22 Bde to deny Bulim until 06:00 10 Feb and then form a line with 12 Bde from rd junc 707196 to rd junc 705167 (awm52-8divgs:p36-38) (Bde log: by phone 15:00; the BM brought the written order at 00:01 10 Feb, S37 notes, about 10 h after issue); 11:00 2/15 Fd Regt E of Bulim, RHQ 722193, 'A' and 'B' tps (733195, 732195) in support of 2/29 (awm52-8divgs:p36-38); 12:00 the Reserve Bn (Maj Saggers) ordered W of Tengah aerodrome (awm52-8divgs:p38) | awm52-8divgs:p14;awm52-8divgs:p36-38;awm52-8divgs:p36-38;awm52-8divgs:p38 | divisional order chain |
| 13 | S36 | notes | Yamashita was considering diverting the Guards; withdrawal u... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): no entry records a 27 Bde request to withdraw or any permission given on 9/10 Feb; its entries are 21:00 9 Feb 27 Bde reported landings in the Causeway area and Kranji (awm52-8divgs:p42); 07:00 10 Feb 27 Bde 'had withdrawn', 2/30 astride the Mandai Rd at rd junc 738236 (awm52-8divgs:p44); 08:00 2/26 ordered to hold until the petrol dump near the Causeway was blown, blown 09:30, 2/26 to the line Mandai - Bt Panjang (awm52-8divgs:p44); 15:00 27 Bde ordered back to the Causeway area under 11 Ind Div (awm52-8divgs:p46); Rear HQ AIF left Holland Rd 07:30 10 Feb, 'All records, war diaries etc left behind and eventually destroyed or lost' (awm52-8divgs:p44): the Bde's 22:30 'final permission' from 'Force HQ' is neither confirmed nor contradicted; Malaya Comd ordered the Kranji ammunition dump blown 14:00 9 Feb; 03:00 10 Feb the CRE reported it could not be blown, the site being in enemy hands (awm52-8divgs:p38; awm52-8divgs:p44); Maj Oakes (2/19) appointed to command 2/26 11:30 7 Feb (awm52-8divgs:p28), beside the take-over 08:30 8 Feb (Bde) and 07:45 9 Feb (2/26) | awm52-8divgs:p14;awm52-8divgs:p42;awm52-8divgs:p44;awm52-8divgs:p44;awm52-8divgs:p46;awm52-8divgs:p44;awm52-8divgs:p38;awm52-8divgs:p44;awm52-8divgs:p28 | Div HQ silence on the withdrawal permission; demolition failure; commander change |
| 14 | S37 | notes | Command/control failure case: the line failed with little pr... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): the line was planned from 3 Feb, when Capt Wyett and Maj Frazer were ordered to recce S. Jurong - S. Kranji and site weapon pits, dug by the JVE (awm52-8divgs:p23); 11:00 5 Feb HQ RAA to recce it, 'already ... reconnoitred by the inf' (awm52-8divgs:p27): supports prep; 9 Feb: 14:30 the GOC refused the concerted 22/44 Bde plan (BM 22 Bde with HQ 44 Bde) to occupy the Jurong - Kranji line; 15:00 the GSO1 told HQ RAA to prepare fire support for it, 'No decision had yet been made by GOC'; 16:00 the GOC, back from Malaya Comd, ordered it occupied (awm52-8divgs:p38-40); 15:00 10 Feb the GOC's three-brigade, three-phase counter-attack (right Paris, centre Coates, left Taylor; phase lines by 18:00 10 Feb, 09:00 11 Feb, 18:00 11 Feb to 704167 - 706195) issued through the GSO II: 'There were no recces made and the Orders were issued piecemeal' (awm52-8divgs:p46) (Bde log 15:30, above); 16:00 cancelled for 22 Bde by the order to occupy 733153 - 732140 (awm52-8divgs:p46) | awm52-8divgs:p14;awm52-8divgs:p23;awm52-8divgs:p27;awm52-8divgs:p38-40;awm52-8divgs:p46;awm52-8divgs:p46 | planning, order chain; supports prep |
| 15 | S37 | outcome_note | abandoned piecemeal through misread perimeter instruction, b... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 07:15 10 Feb Malaya Comd memo on the final perimeter; 08:00 Western Area O.O. for its occupation issued, to be recced but 'NOT to be acted on until further advice'; 13:00 HQ RAA reported 22 Bde withdrawing to the final perimeter 'in accordance with O.O. previously issued. This O.O. was a Warning Order only'; 22 Bde ordered to stop and remain in the Bt Panjang area (awm52-8divgs:p44): the misread perimeter instruction seen from the issuing HQ | awm52-8divgs:p14;awm52-8divgs:p44 | the misread O.O. from the Div side |
| 16 | S38 | notes | Night tank breakthrough as at Slim River.; start 19:15 (was ... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 22:00 10 Feb a large enemy force with tanks came from the N through Bt Panjang village and went S; the 12 Bde attack timed for 18:00 had not taken place and its troops were withdrawing in confusion; the enemy were between 12 and 27 Bdes; 'During the night 2/29 Bn became disintegrated': 3 coys under 12 Bde, Bn HQ, one coy and stragglers back to Hall Rd (awm52-8divgs:p46-48); agrees with J 5 Div's head S of Bt Panjang at 21:30 | awm52-8divgs:p14;awm52-8divgs:p46-48 | Div HQ report; agrees with J |
| 17 | S39 | notes | Ordered counter-attack converted into a defensive stand at n... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 16:00 10 Feb 'a Bn of 600 was formed at the Union Jack Club', called X Bn, under Lt-Col Boyes, which with 2/18 and 2/19 formed 22 Bde; 22 Bde ordered to 733153 - 732140 (awm52-8divgs:p46): a third X Bn figure beside 22 Bde App A's ~450 in three coys of 'approx 550' fit men and Wigmore's ~200, probably the planned figure; def_men kept; 02:00 11 Feb HQ RAA surrounded; 05:00 22 Bde HQ surrounded, fought its way out and reopened 09:30 at 767128 (awm52-8divgs:p50) | awm52-8divgs:p14;awm52-8divgs:p46;awm52-8divgs:p50 | X Bn 600 recorded as a variant; def_men not changed |
| 18 | S41 | notes | D Coy 2/29 attached to 2/18 Bn in the Holland Rd area 11-15 ... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 13:00 11 Feb Comd 22 Bde asked the GOC to straighten the line; 17:00 22 Bde told that a line would be formed astride the Bt Timah Rd in rear of Holland Rd (awm52-8divgs:p51); 10:00 12 Feb Capt Wyett promoted and made GSO II, Brig Taylor 'relieved [?]' of command of 22 Bde and Col Varley appointed, Brig Callaghan back from hospital as CRA (awm52-8divgs:p52; Bde log: Taylor handed over 07:00); 16:00 Punjabis withdrawing on 22 Bde's left; 22:30 12 Feb 22 Bde withdrew to the Holland Rd - Bt Timah Rd junctions (awm52-8divgs:p52): consistent with end 23:00 | awm52-8divgs:p14;awm52-8divgs:p51;awm52-8divgs:p52;awm52-8divgs:p52 | commander change during the stand; end corroborated |
| 19 | S53 | notes | New in the 2/30 Bn diary pass (README (d), 'consider a separ... (kept) | + Div HQ log (Feb 'Rough War Diary', 'All times approximate', a reconstruction, awm52-8divgs:p14; times of report at Div HQ): 06:00 11 Feb 27 Bde moved from Nee Soon and set up HQ at 9 MP Thompson Rd for the day; 10:30 2/26 Bn ordered to withdraw down the pipeline to an RV at the Racecourse, met ambushes in the Catchment area and ended at the S end of the golf links (awm52-8divgs:p50-51) | awm52-8divgs:p14;awm52-8divgs:p50-51 | brigade moves around the 2/30 fight |
| 20 | S22 | sources | kirby1:5179-5190;wig11:370-381;wig11:446-506;wig11:522;jm54:... (kept) | + awm52-8divgs:p57;awm52-8divgs:p5 |  | diary citations |
| 21 | S23 | sources | kirby1:5191-5198;wig11:520-651;jm54:953-954;jawiki:J_5DIV@19... (kept) | + awm52-8divgs:p57;awm52-8divgs:p6 |  | diary citations |
| 22 | S26 | sources | kirby1:5267-5284;kirby1:5322-5347;prasad:5092;wig12:168;jawi... (kept) | + awm52-8divgs:p57;awm52-8divgs:p6;awm52-8divgs:p7 |  | diary citations |
| 23 | S27 | sources | kirby1:5344-5403;wig12:884;jawiki:J_IGD@1942-01-22;jacar:C14... (kept) | + awm52-8divgs:p57;awm52-8divgs:p8;awm52-8divgs:p9;awm52-8divgs:p59 |  | diary citations |
| 24 | S33 | sources | kirby1:5733-5781;awm52-2-29:p131;awm52-2-30:p17-18;awm52-2-3... (kept) | + awm52-8divgs:p57;awm52-8divgs:p10;awm52-8divgs:p11 |  | diary citations |
| 25 | S54 | sources | awm52-2-26:p141-142;awm52-2-26:p153-155;awm52-2-26:p158;kirb... (kept) | + awm52-8divgs:p57;awm52-8divgs:p12 |  | diary citations |
| 26 | S48 | sources | kirby1:5811-5845;awm52-2-26:p143-144;awm52-2-30:p19-20;awm52... (kept) | + awm52-8divgs:p57;awm52-8divgs:p12;awm52-8divgs:p60-62 |  | diary citations |
| 27 | S34 | sources | kirby1:6388-6438;kirby1:6455-6458;kirby1:6891;wig15:5-43;wig... (kept) | + awm52-8divgs:p31-32;awm52-8divgs:p14;awm52-8divgs:p32;awm52-8divgs:p34;awm52-8divgs:p36-38 |  | diary citations |
| 28 | S35 | sources | kirby1:6439-6461;kirby1:6554-6562;wig15:454-464;jacar:C14110... (kept) | + awm52-8divgs:p36-38;awm52-8divgs:p14;awm52-8divgs:p38 |  | diary citations |
| 29 | S36 | sources | kirby1:6505-6546;kirby1:6891;kirby1:6932-6939;jacar:C1411076... (kept) | + awm52-8divgs:p14;awm52-8divgs:p42;awm52-8divgs:p44;awm52-8divgs:p46;awm52-8divgs:p38;awm52-8divgs:p28 |  | diary citations |
| 30 | S37 | sources | kirby1:6563-6607;kirby1:6944-6949;jacar:C14110761400@0960;aw... (kept) | + awm52-8divgs:p14;awm52-8divgs:p23;awm52-8divgs:p27;awm52-8divgs:p38-40;awm52-8divgs:p46;awm52-8divgs:p44 |  | diary citations |
| 31 | S38 | sources | kirby1:6585-6588;kirby1:6683;kirby1:6696-6711;awm52-2-29:p12... (kept) | + awm52-8divgs:p14;awm52-8divgs:p46-48 |  | diary citations |
| 32 | S39 | sources | kirby1:6687-6740;wig16:258;kirby1:6869;awm52-2-19:p25;awm52-... (kept) | + awm52-8divgs:p14;awm52-8divgs:p46;awm52-8divgs:p50 |  | diary citations |
| 33 | S41 | sources | kirby1:6814-6816;kirby1:6857-6858;kirby1:6892;jacar:C1411076... (kept) | + awm52-8divgs:p14;awm52-8divgs:p51;awm52-8divgs:p52 |  | diary citations |
| 34 | S53 | sources | awm52-2-30:p26;awm52-2-30:p140;awm52-2-30:p135;awm52-2-30:p1... (kept) | + awm52-8divgs:p14;awm52-8divgs:p50-51 |  | diary citations |

## 2. `units/strength_manual.csv`

Three `action=add` rows; `strength_timeline.csv` rebuilt with `build_strength.py` over the landed batches (the command in the brief). The
rebuild added exactly these three rows (327 -> 330 lines) and changed nothing else (diff checked against the backup
`st_before_HQ8DivGS.csv`). All three ids exist in `units/units.csv`. None of the figures has an officer/OR split; each note says so. All
three are stated in the diary, not inferred; all are `conf l` or `m` because the diary is a reconstruction.

| unit | date | men | kind | basis | conf | src | note (short) |
|---|---|---|---|---|---|---|---|
| C_XBN | 1942-02-10 | 600 | reported | approx | l | awm52-8divgs:p46 | 'a Bn of 600 was formed at the Union Jack Club' 16:00; probably the planned figure; a variant beside 22 Bde App A 450 (row kept) and Wigmore 200 (row kept); S39 `def_men` (1950-2250, X Bn 450-550) not changed |
| C_DALFORCE | 1942-02-01 | 3000 | reported | approx | l | awm52-8divgs:p14 | 'approx 3000 strong, being formed', coys 'approx 200' to 22 and 44 Bdes; a figure for the force being formed; against units.csv 'initial 2,000 planned' (kept) |
| C_MUARFORCE | 1942-01-22 | 80 | after_loss | stated | m | awm52-8divgs:p9 | Anderson's party only (80, 22:00 22 Jan); a further ~100 on 23 Jan; not the force's total survivors; Prasad's 4,000 total row kept |

Not added: the RAA gun states of 3, 6 and 8 Feb and the 2/15 Fd Regt gun losses of 9 Feb (the notes offered them for a `guns` column;
`strength_manual.csv` has no guns column and the brief allows strength rows only; they went to `logistics-evidence.md`, Losses, and the
2/15 loss to S34 `c_losses`); the 180 men of No 2 Coy AASC for HQ defence 13 Feb (no unit id).

## 3. Proposals not applied, applied differently, and decisions for the user

| stand / item | proposal | what was done |
|---|---|---|
| S35 `c_losses` | 2/15 Fd Regt lost 4 x 25-pdr, 3 x 18-pdr, 1 x 4.5-in How by 11:00 9 Feb | **applied differently**: to S34 `c_losses`, as the breakdown of Kirby's 8 guns already there (see Options) |
| S34 `start` | do not change (HQ '2130') | kept 22:30; the 21:30 is in the consolidated `alt_ja` clause, flagged unreliable |
| S37 `end` | keep 15:00 | kept |
| S48 `end` | keep 08:15 (Causeway blow) | kept |
| S39 `def_men` | do not change for the X Bn 600 | kept; 600 recorded as a variant in `notes` and as a `conf l` strength row |
| S22 | 'a reconstruction artefact. Do not use' | applied as a `notes` warning, so that the 11:30 is not picked up later; no field used it |
| **Outcome question S36** (`withdrew_ordered`) | the HQ log records no request or permission on 9/10 Feb, and orders 27 Bde back to the Causeway area under 11 Div at 15:00 10 Feb: did Div HQ regard the withdrawal as authorised? | **for the user; not changed.** The HQ log's silence is weak evidence: all its records were lost at Holland Rd 07:30 10 Feb and the log was rebuilt afterwards; the 27 Bde log's 22:30 'final permission' from 'Force HQ' stands, neither confirmed nor contradicted (in `notes`) |
| **Outcome question S37** (`withdrew_ordered`) | the line was ordered 16:00 9 Feb and partly abandoned by 13:00 10 Feb on a misread O.O.: `withdrew_ordered` or a C2-failure outcome? | **for the user; not changed.** The notes recommend keeping it and using S37 as the R-C2-1 example; the Div side of the misread O.O. is now in `outcome_note`. Same stand as the 22 Bde pass's S37 `def_units` question |
| New stand candidates | none proposed | none added |
| Missing unit ids | Pasir Laba fort battery; No 2 Coy AASC; 2/3 Reserve MT Coy | not added to `units/units.csv` (not in it; checked); none was proposed for a stand field |
| Rule-ledger items | R-C2-1, R-C2-2, R-BRG-1, R-CBT-2, R-CUT-1, R-AMB-1, R-DISP-1, R-WEAR-1, R-AIR-1, R-FOG-1 | evidence appended to all ten. Two proposed parameters in Notes: **R-C2-1** a Div order to a brigade in contact with lines cut takes ~10 h (14:00 -> 00:01); **R-BRG-1** a chain of demolitions in one road bound is repaired in parallel, so it delays wheels about as long as one gap (notes-p122: six 60-ft gaps blown 21:00-03:00, repair parties on the last at 09:00, 6 h after the last blow). R-CBT-2: the notes-p101 claim (2-pdr 'more than a match', 25-pdr AP/HE 'practical certainty') appended as opinion; no parameter change (consistent with the 2/19 pass's 'partial cover from 25-pdrs'). R-DISP-1: the pay-office 819 killed against 2,215 missing (notes-p23) and the Muar Force parties of 80 and ~100 |
| New rule R-MORT-1 | J 4-in mortar out-ranges the C 3-in (~5,000 vs 1,600 yd), no counter-mortar; C bomb more lethal | **added** as a hypothesis row (no existing mortar rule). Only the 1,600 yd is firm: the author says the J range 'is not known' and the first digit of '5[?],000' is an uncertain reading; flagged in the row |
| New rule R-ARTY-1 | J artillery shoots and moves before C counter-battery fire arrives, but is weak per gun; J troops fear C artillery | **not added**: no figures, only opinions (notes-p77-79; notes-p8 'Many examples'; notes-p102-103); left in `lessons.md` |
| New rule R-CA-1 | an immediate counter-attack on a freshly taken position is favoured | **not added**: no figures, one opinion (Kappe paras 49, 55, notes-p103); left in `lessons.md` |
| R-CBT-2 extension | a 25-pdr or 18-pdr in direct fire counts as A/T cover | no new row; evidence appended to R-CBT-2 (see above) |
| `lessons.md` lorry lift and short mortar ranges | 3-ton lorry 60 men with bicycles, 30-cwt 80 [v0.23: a misreading; both figures are 3-ton, see the Addendum below]; J 2-in ~700 yd, 4-in ~4000 yd; British 2-in 475 yd, 3-in 1500/1600 yd | **neither used**: `lessons.md` marks them 'page not re-verified, do not cite until checked' and the transcript does not hold the notes pages; the page could not be resolved from the text, so no figure was taken (the J 4-in ~4000 also conflicts with notes-p115's '5[?],000'). Named in R-MORT-1 Notes and the logistics file as not used |
| Logistics | quantitative facts from the diary and `lessons.md` | added to `docs/design/logistics-evidence.md` (Lift and vehicles 5, Tonnages 3, Ammunition 3, Distances 2, Losses 5, Demolitions 4 bullets); the 25-pdr '13[?]' and 4.5-in '39[?]' rpg limits are flagged as uncertain readings |

## Addendum (v0.23): syndicate reports

Applies the section "Addendum: syndicate reports" of `sources/awm52/HQ8DivGS/STANDS_NOTES.md`: the second pass over the notes file (AWM file
4470537, notes-p9-12, 24-93, 107-121, 125-127; extracts in `sources/awm52/HQ8DivGS/lessons.md` sections 3, 6a and 10-23).

**Conventions.** As above. Citations `awm52-8divgs:notes-pNN` (notes file, PDF page), taken from `lessons.md`, which transcribes the notes
pages (`transcript.md` holds the war diary only). These are Changi syndicate treatises of October 1942, written from memory: lessons and
generalisations, not logs. They went to the rule ledger and the logistics file, and to a stand field **only where a report gives a
specific fact about a specific stand** (two cases), appended with "; " and prefixed with the report and its reliability. This relaxes
the v0.12 rule "never to a stand field" for those two facts only. No time, duration, outcome or numeric field changed; no value was
replaced; no JACAR conflict (the S34 21:30 is against the 2/4 MG diary, not against J, and is recorded in the same field as that diary's
times; start 22:30 kept). No unit id added.

**Options chosen.** S34: the MMG platoons' 21:30-02:30 put in `outcome_note`, beside the 2/4 MG diary clause it repeats (same platoons,
same ~5 h), not in `alt_ja` (it is not a landing time) and not as a start change (memory). S27: the 'approx 120' massacred wounded put
in `c_losses` as a memory figure next to Kirby's 'wounded left and massacred'. **Lorry lift** to R-LIFT-1 (not R-TIME-1 as the notes
proposed), as the review asked: it is a lift rate. The **'30-cwt 80'** reading of notes-p118 (section 3 above) was a misreading: both the
60 (notes-p57) and the 80 (notes-p118) are for 3-ton lorries. A grep of `docs/` and `analysis/` found it only in the section 3 row above
(now annotated); it had not been entered in `rule-ledger.md` or `logistics-evidence.md` (the 'M.T. about 30 cwt' in logistics-evidence,
Lift, is a separate and correct reading of notes-p94, kept). **Mortar ranges**: the R-MORT-1 Notes flag (J 4-in range 'not known', first
digit uncertain, syndicate figures not used until verified) replaced by the resolved reading, J 4-in ~4,000 yd (notes-p32 'about 4000x';
notes-p46 '4000[?]x'), J 2-in ~700, C 3-in 1,500-1,600, C 2-in 475; Gordon's '[3, 5 or 8],000' (notes-p115) kept in the evidence quote,
marked as overtyped and not used; the author's initials corrected from 'S.H.' to 'B.H.[?]' (signature, notes-p116).

**Totals.** 4 field changes in 2 existing stands (S27 `c_losses`, `sources`; S34 `outcome_note`, `sources`; 2 of them `sources`). No new
stands. No strength rows. Rule ledger: evidence appended to 7 rows (R-LIFT-1, R-MORT-1, R-CUT-1, R-BRG-1, R-WEAR-1, R-C2-1, R-MG-1);
proposed parameters in Notes for R-LIFT-1, R-CUT-1, R-WEAR-1, R-C2-1, and the R-MORT-1 note rewritten as above; all stay `hypothesis`.
`logistics-evidence.md`: 4 bullets in Lift and vehicles, 3 in Demolitions and route denial, one sentence in the summary's Lorry load
item. `analyse.py` output unchanged.

### 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S34 | outcome_note | MGs took heavy toll of first flight; landings succeeded alon... (kept) | + 2/4 MG syndicate report (Changi Oct 1942, a treatise written from memory, awm52-8divgs:notes-p111): 'two platoons of M.M.G.s, in section posts, were in action from 2130 hrs to 0230 hrs on the following morning at ranges down to 20 yds', and the guns were not overrun 'in spite of overwhelming numbers'; the same two pls (13 and 15) and the same ~5 h as the 2/4 MG diary above, each end about an hour later (diary 20:15/21:00 - 01:00/01:15); 'not overrun' fits 15 Pl fighting its way out; start 22:30 not changed | awm52-8divgs:notes-p111 | a specific fact about this stand; consolidates with the 2/4 MG diary clause already in the field |
| 2 | S27 | c_losses | heavy; wounded left and massacred (kirby1:5402); 2/29 muster... (kept) | + Rifle Coys syndicate report (Changi Oct 1942, a treatise written from memory, awm52-8divgs:notes-p44): at Parit Sulong the J 'captured approx 120 A.I.F. and [?] Indian wounded. These men were shot & the bodies burnt'; a memory figure, not a count | awm52-8divgs:notes-p44 | a specific figure for this stand; memory, so not a count |
| 3 | S34 | sources | kirby1:6388-6438;kirby1:6455-6458;kirby1:6891;wig15:5-43;wig... (kept) | + awm52-8divgs:notes-p111 |  | citation |
| 4 | S27 | sources | kirby1:5344-5403;wig12:884;jawiki:J_IGD@1942-01-22;jacar:C14... (kept) | + awm52-8divgs:notes-p44 |  | citation |

### 2. `units/strength_manual.csv`

No rows: the reports give no unit strength at a date (the 'approx 120' wounded at Parit Sulong are a loss, not a strength).
`strength_timeline.csv` not rebuilt.

### 3. Proposals not applied, applied differently, and rule-ledger items

| stand / item | proposal | what was done |
|---|---|---|
| New stand: Buloh Kasap bridge (27 Bde, c. 21 Jan) | add only if other sources give times and units | **not added**: weak (no date, times, units or losses in the source, notes-p62); used as R-BRG-1 evidence and a logistics bullet (uncovered demolition) |
| S34 second MMG action | one pl two hours in daylight covering the withdrawal of '20th[?] Bn', ~10-11 Feb (notes-p111) | **not applied to a stand**: the stand is not identified (2/20 Bn is probable, the date is 'two days later'); R-MG-1 evidence only |
| S34 infiltration to R.V.s | 'previously selected R.V.s in rear' (notes-p43) | not applied to S34: a general description of the J method, with no time, place or unit; R-CUT-1 evidence |
| S26 Bakri | Guards 'received far more than they gave'; casualties from rifle and LMG nests in trees (notes-p46; notes-p43) | not applied: opinion, no figure |
| S22/S23 Gemas | J planes overhead after the ambush (notes-p43) | not applied: S23 `air` already 'J' with Kirby, Wigmore and the 2/30 diary times |
| S36 Kranji | ~1 coy filtered through the 2/20 area of the 'Kranji front' past a 2/15 Fd Regt battery (notes-p71) | not applied: which stand is meant is unclear [?] (the 2/20 sector ran to the Sungei Kranji, so S34 or S36), and no date or time is given |
| S31 Nithsdale / Jemaluang | prams, rickshaws and bicycles roped together carried MMGs and mountain-gun parts (notes-p71) | not applied to S31 (not a fact about the stand's fighting); logistics-evidence, Lift and vehicles |
| Lorry lift (notes-p57; notes-p118; notes-p44) | R-TIME-1 | **applied to R-LIFT-1** (review) with a proposed parameter (J ~60, up to ~80, per 3-ton vs C 15-28); logistics-evidence Lift (3 bullets) and the Lorry load summary |
| Mortar ranges (notes-p32; p114; p46; p39; p66) | R-MORT-1 | evidence appended; Notes flag replaced by the resolved reading (see Options) |
| Cut-off depth (notes-p43) | R-CUT-1 | evidence appended; proposed parameter: block 1-2 mi behind first contact |
| Bridges (notes-p45; p27; p126; p57; p62) | R-BRG-1 | evidence appended; no parameter change (fits the v0.12 parallel-repair parameter: five gaps overcome in one night); logistics-evidence Demolitions (3 bullets) |
| J relief and C endurance (notes-p58; p59) | R-WEAR-1 | evidence appended; proposed parameter: J front line relieved daily at dusk (no accumulated fatigue while a second echelon exists); C in continuous contact one fatigue step a day, spent after ~7 days |
| Wireless and line (notes-p84; p92; p93) | R-C2-1 | evidence appended; proposed parameter: for C bn and below W/T is no fallback for a cut line; a line through ground infiltrated at night counts as cut |
| MMG at the landing; MG pl transport (notes-p111) | R-MG-1 | evidence appended; no parameter change (the ~5 h is within the 2/4 MG pass's 3-5 h first-night bonus) |
| R-TIME-1 other items | J foot speed 2-3 mi at the run (notes-p57); companies by bicycle (notes-p52; p65); halts of 'some hours' after a success (notes-p72) | not applied in this small pass (not in the review's list); left in `lessons.md` |
| R-WEAR-1 other items | two drivers on trips over 100 miles (notes-p119); Bn tpt pl 1 Sgt, 1 Cpl, 55 drivers (notes-p120); grenades 36/24 a pl (notes-p29) | not applied (establishment and training detail, not wear); left in `lessons.md` |
| R-FOG-1 | visibility in rubber a few hundred yards, jungle nil (notes-p51); target distance 100-150 yd (notes-p73) | not applied in this pass (not in the review's list); left in `lessons.md` |
| R-ARTY-1, R-C2-2, R-AIR-1, R-CBT-2, R-AMB-1 | no quantitative items (the notes' own judgement) | nothing appended |
| Outcome questions | none raised | none |
| Missing unit ids | none proposed | none |
