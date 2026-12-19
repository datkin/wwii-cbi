# Stands table: changes from the III/114th Infantry combat report, Singapore (2026-12-19, stands v0.35)

Applies the proposals in `sources/jacar/singapore_attack_cr/STANDS_NOTES.md` (JACAR C14110616200 to C14110617000, combat report of III Bn,
114th Infantry Regiment (18 Div), capture of Singapore, 1 - 15 Feb 1942, frames 0552-0777, with the 114i (Left/Right Wing) and battalion
(Kame) orders and the daily annex tables) to `stands.csv`, and adds the battalion's stated engaged strengths to `units/strength_manual.csv`.
Not committed. The pass starts from v0.34 (`CHANGELOG_jacar_cr7_singapore_island.md`).

**Conventions.** As in the cr4-cr7 passes: `jacar:<ref>@<frame>` citations, each appended to the stand's `sources` without duplicates;
Malaya time with Tokyo in brackets ("T", Malaya = Tokyo - 1:30); Commonwealth values kept and the J account in `alt_ja`; "add" = append with
"; "; csv module, byte-identical round-trip checked; ASCII only. No `start`, `end`, `duration_h` or `outcome` changed. Unit ids added:
J_114INF (S34), J_114INF and J_18MTNART (S37), J_23BDE and J_55INF (S41); all exist in `units/units.csv`. No id created. All J figures are for
one battalion group (III/114i with attachments) and are a lower bound for the 18 Div side of each stand.

**Evidence.** Every number written was checked in `transcript.md`: 0587 (Ko 45: 75th Air Regt, 71st Indep Air Coy), 0606-0607 (crossing places
23:20 8 Feb, landing complete 03:20 near Pt 105), 0609-0614 (Pt 140: point at Pt 140 07:50, order 08:30, taken 09:50; the bn gun lost to a
bomb, 0613), 0616 (armoured car), 0623 (~400 Aus/Ind, 82 bodies, own 1/2/3 killed, 1/6/13 wounded), 0627-0629 (annexes 2-1, 3-1, 4-1),
0632-0633 (Ko 53, II/18 Mtn Arty), 0637-0650 (Jurong Rd: 12-mile post 12:30, Pt 45 13:25, Pt 85 14:30, Pt 86 15:25, Pt 95 15:55), 0643-0644
(the hollow S of Pt 85, 'shot or disarmed'), 0652-0655 (Kame 33, Ko 56), 0659 (night counter-attacks; 218 bodies; 3/3/7 killed, 9/19
wounded), 0664, 0666 (30 PW, captures), 0674 (Ko 58: under Takumi, 55i bn on the right), 0679-0682, 0687, 0690 (11 Feb), 0703-0724 (12 Feb,
Pt 200), 0726, 0735-0736, 0740, 0747-0764 (13-15 Feb, Gillman Barracks), 0767 (lessons), 0777 (casualty summary).

**Options chosen.**
- **Pt 140 (9 Feb) filed in S34**, by the time window as instructed: the fight ran 07:50-09:50, inside S34 (22:30 8 Feb - 10:00 9 Feb); S35's 07:15 start overlaps it, but Pt 140 is ~2 km SE of the 18 Div landing, far from Tengah. Listed for the user (section 3).
- **Corrections to the proposal text, from the transcript.**
  - S34 `notes`: 'first boat landed 00:00 (01:30 T)' and 'third trip after II Bn' were not found in the frames read; left out. The rest
    (23:20 at the crossing places, landing complete ~03:20 near Pt 105, the two lessons) is in 0606-0607 and 0767.
  - S37: the 19:30 fresh fire is at Pt 155 (0654), cited there; the PW count (1 offr + 29) added from annex 4-2.
  - S37 `j_losses`: the narrative (0659) gives wounded 9 NCOs, 19 men; annex 2-2 (0664) reads 8 (+1) and 17 (+3[?]); both written.
  - S41 11 Feb wounded: narrative 2 offrs, 10 NCOs, 33[?] men vs annex 2-3 1 (+3), 10, 29 (+3); both written.
  - S44 `notes`: 'the enemy firmly holds Pts 220-100-105' (13 Feb) was not found; the 13 Feb order (Ko 64) gives only the battalion
    order of march. Replaced by Ko 66 (enemy on Pts 225/226, 14 Feb) and Ko 67 (enemy escaping by boat through the Keppel channel, issued
    from Pt 226 14:30 14 Feb). 'Took Pt 210' in the Gillman item was not found; left out.
  - Strength: the 13 Feb battalion-group total is 7 offrs + 34 NCOs + ~533 men = ~574, not ~540 (the proposal left out the NCOs).
- **Not applied (priority C, not re-checked):** S34 `att_arty_note` (Army preparation fire 10:30-22:30 8 Feb; consistent with the field, the
  frame 0602 text read does not give the times); S41 `att_arty_note` (regt-gun coy 14 rds, bn gun 54 rds on Pt 200; mountain artillery only
  after midnight): not re-checked within the budget. Both can be added in a later pass.
- **S44 `def_men_basis` and `att_arty_note` not changed:** the ~200 'British and Australian' at Gillman Barracks were met after S44's 14:30 end
  and their unit is not identified; writing them into `def_men_basis` would attach them to 1 Malaya Bde. They are in S44 `alt_ja` only. The
  2.5 h of C shellfire is in the same `alt_ja` clause.
- **S35:** unchanged (the Pt 140 alternative, section 3).
- **S39:** `att_units` unchanged (J_18DIV covers 114i; the identification with the X Bn / Merrett parties is not firm).
- **Body counts** (82, 218, 102, 214, 13) in `alt_ja` only, never in `c_losses` (proposal item 5); J captures of equipment and PW in `c_losses`
  as in the S49 precedent (v0.34).
- **Strength:** only stated engaged strengths written, under J_114INF with 'NOT the regiment' in the note (no battalion id exists): 527
  (9 Feb, annex 2-1) and 494 (13 Feb, annex 2-5). The proposal's 540 group row (13 Feb, a sum with an illegible digit, and a second row for
  the same unit and date) and the 207 casualties row (a loss count, not a strength) were not written; the 9-15 Feb casualty summary
  (killed 62, wounded 145) is in the 494 row's note.

**Totals.**
- **Field changes:** 30 in 7 stands: S34 7 (`att_units` extension; appends to `notes`, `air`, `alt_ja`, `j_losses`, `c_losses`; `sources`), S37 6
  (`att_units` extension; `j_losses` fill; appends to `notes`, `alt_ja`, `c_losses`; `sources`), S38 2 (`notes`, `sources`), S39 2 (`alt_ja`
  fill, `sources`), S40 2 (`alt_ja`, `sources`), S41 7 (`att_units` extension; appends to `notes`, `alt_ja` x2, `j_losses`, `c_losses`;
  `sources`), S44 4 (appends to `alt_ja`, `j_losses`, `notes`; `sources`).
- **New stands:** none (Gillman Barracks declined, section 3). Next free id stays S57.
- **Conflicts:** 5 recorded in `alt_ja` (section 2).
- **Strength:** 2 `add` rows (J_114INF 527 on 9 Feb, 494 on 13 Feb); timeline 363 -> 365 rows.
- **analyse.py:** headline statistics unchanged (outcomes, durations, tank/AT splits, night, attacker strength known); field coverage
  `j_losses` 36 -> 37/56 (S37), `alt_ja` 53 -> 54/56 (S39). STANDS.md: version line, v0.35 clause, a v0.35 column ('unchanged') in the
  headline table, one row in 'Conflicts between sources'.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S34 | notes | Odds ~5:1 (kirby1:6891); J had 13 bns in assault + 5 reserve... (kept) | + J (III/114i combat report, 18 Div Left Wing reserve): reached its crossing places 23:20 8 Feb (00:50 T 9 Feb) and crossed under illumination and shellfire; landing complete ~03:20 (04:50[?] T) near Pt 105 (jacar:C14110616500@0606-0607); J lessons: far-shore cliffs judged climbable from the Johore side were not, and boat breakdowns broke the landing order so that units landed mixed (jacar:C14110617000@0767) | jacar:C14110616500@0606-0607;jacar:C14110617000@0767 |
| 2 | S34 | air | J: bombing and MG attacks on forward defences 8 Feb (kirby1:... (kept) | + J: 75th Air Regt and 71st Independent Air Coy in direct cooperation with 18 Div (114i order Ko 45, jacar:C14110616400@0587) | jacar:C14110616400@0587 |
| 3 | S34 | alt_ja | time: 2/19 C.2118 has B and D Coys reporting the enemy cross... (kept) | + J (III/114i): moving SE from the landing via Pt 105, its point reached Pt 140 (~2 km SE of the landing) at 07:50 (09:20 T) 9 Feb and met an enemy pushed back from the 5 Div front rallying on Pts 140 and 120; bn order for the attack 08:30 (10:00 T); Pt 140 taken 09:50 (11:20 T) (jacar:C14110616500@0609-0614); J est. ~400 Australian and Indian troops with several mountain guns, 'unexpectedly stubborn', 82 bodies counted (35 in front of the regt guns) (jacar:C14110616500@0623); filed here, not in S35, by time (inside 22:30-10:00) and place (near the landing) | jacar:C14110616500@0609-0614;jacar:C14110616500@0623 |
| 4 | S34 | j_losses | not separable: J light losses on the 5 Div front, 'fairly he... (kept) | + III/114i (less 11 Coy, with 1 pl 12 Indep AT Coy) at Pt 140, 9 Feb: killed 1 offr, 2 NCOs, 3 men; wounded 1 offr, 6 NCOs, 13 men; one Type 92 bn gun destroyed by an enemy aircraft's bomb (jacar:C14110616500@0613; jacar:C14110616500@0623; jacar:C14110616500@0627-0628) | jacar:C14110616500@0613;jacar:C14110616500@0623;jacar:C14110616500@0627-0628 |
| 5 | S34 | c_losses | 2/18 ~half reached bn perimeter; ~400 by afternoon 9th (kirb... (kept) | + J (III/114i) captures at Pt 140, 9 Feb: 1 HMG, 2 carriers, 6 motor vehicles, a searchlight with generator truck, a wireless set, no prisoners; 1 armoured car knocked out (jacar:C14110616500@0616; jacar:C14110616500@0629) | jacar:C14110616500@0616;jacar:C14110616500@0629 |
| 6 | S34 | att_units | J_5DIV;J_18DIV;J_42INF;J_11INF | J_5DIV;J_18DIV;J_42INF;J_11INF;J_114INF |  |
| 7 | S37 | att_units | J_5DIV;J_18DIV;J_SUGIURA;J_21INF;J_42INF;J_9BDE;J_11INF | J_5DIV;J_18DIV;J_SUGIURA;J_21INF;J_42INF;J_9BDE;J_11INF;J_114INF;J_18MTNART |  |
| 8 | S37 | notes | Command/control failure case: the line failed with little pr... (kept) | + J_114INF and J_18MTNART added: 114i (III Bn leading) attacked on the Jurong Rd axis 10 Feb with II/18 Mtn Arty attached (114i order Ko 53, jacar:C14110616600@0632-0633) | jacar:C14110616600@0632-0633 |
| 9 | S37 | alt_ja | end: J 5 Div reached the Pengsin[?] river line 14:30 (Tokyo ... (kept) | + J (III/114i, the afternoon phase on the Jurong Rd): heads at the 12-mile post 12:30 (14:00 T), the enemy unaware until 200 m; Pt 45 13:25, Pt 85 main position 14:30, Pt 86 15:25, AA position on Pt 95 15:55 (17:25 T); fresh shellfire as 9 Coy reached Pt 155 ~19:30 (jacar:C14110616600@0637-0643; jacar:C14110616600@0650; jacar:C14110616600@0654); J est. British, Australian and Indian inf, arty and AA units with several guns, ~1,000; 218 bodies, 30 PW; several hundred enemy cut off in the hollow S of Pt 85, the beaten stragglers 'shot or disarmed' (jacar:C14110616600@0643-0644; jacar:C14110616600@0659; jacar:C14110616600@0666); J organised resistance on this axis to ~16:00 vs end 15:00 (end kept, as for the 5 Div 14:30 above) | jacar:C14110616600@0637-0643;jacar:C14110616600@0650;jacar:C14110616600@0654;jacar:C14110616600@0643-0644;jacar:C14110616600@0659;jacar:C14110616600@0666 |
| 10 | S37 | j_losses |  | + III/114i + attachments, 10 Feb: killed 3 offrs (incl. the 9 Coy commander), 3 NCOs, 7 men; wounded 9 NCOs, 19 men (narrative; annex 2-2 has wounded 8 (+1) NCOs, 17 (+3[?]) men) (jacar:C14110616600@0659; jacar:C14110616600@0664) | jacar:C14110616600@0659;jacar:C14110616600@0664 |
| 11 | S37 | c_losses | 2/4 MG diary (reconstructed 'from personal diaries and from ... (kept) | + J (III/114i) captures, Jurong Rd 12-mile post, 10 Feb: 1 offr + 29 PW, 15 HMG, 12 LMG, 4 AA guns, 2 mortars, 71 rifles, 54 motor vehicles, 6 carriers, 16 motorcycles, a sound locator, a searchlight, 600 shells (jacar:C14110616600@0666) | jacar:C14110616600@0666 |
| 12 | S38 | notes | Night tank breakthrough as at Slim River.; start 19:15 (was ... (kept) | + 18 Div did not join the night attack on Bukit Timah: III/114i was ordered 18:40 (20:10 T) 10 Feb to cut the retreat SW of Bukit Timah (Kame 33), changed at 22:00 (23:30 T) by 114i Ko 56 to a dawn attack on 11 Feb (jacar:C14110616600@0652-0655) | jacar:C14110616600@0652-0655 |
| 13 | S39 | alt_ja |  | + J (III/114i): on Pts 155/186 (~1,500 m SW of Bukit Timah) 'repulsing several enemy counter-attacks' under shellfire all night 10/11 Feb (jacar:C14110616600@0659); possibly the X Bn / Merrett parties from the other side (not proven; J_114INF not added) | jacar:C14110616600@0659 |
| 14 | S40 | alt_ja | J (5 Div combat report, Singapore): 11 Feb: the Ando force's... (kept) | + J (III/114i): about to break into Bukit Timah village from the SW when a friendly unit that had closed in overnight broke in first, the enemy withdrawing by stages from ~11:30 (13:00 T) 11 Feb; 114i order received 13:30 (15:00 T): the Bukit Timah enemy 'almost entirely surrounded and destroyed', pursuit towards Keppel Harbour (jacar:C14110616700@0681-0682) | jacar:C14110616700@0681-0682 |
| 15 | S41 | att_units | J_18DIV;J_56INF;J_114INF | J_18DIV;J_56INF;J_114INF;J_23BDE;J_55INF |  |
| 16 | S41 | notes | D Coy 2/29 attached to 2/18 Bn in the Holland Rd area 11-15 ... (kept) | + J_23BDE and J_55INF added: from 11 Feb 114i (Right Wing) came under Maj Gen Takumi (23 Bde) as the left front line, with a bn of 55 Inf as the right front line (114i order Ko 58, jacar:C14110616700@0674) | jacar:C14110616700@0674 |
| 17 | S41 | alt_ja | arty: J one mountain arty bn of 18 Div ashore (jacar:C141107... (kept) | + J (III/114i), 11 Feb: attack from E of Pt 186 towards Pt 145, stopped by concentrations and a withdrawal barrage from guns near Bukit Timah; Pt 125 NE of Pt 120 taken ~10:50 (12:20 T) (jacar:C14110616700@0679-0680; J spot heights are the British 1:25,000 heights, cf. 2/18 feature 127); J est. ~700 British and Australian with field and mountain guns and mortars; 102 bodies (jacar:C14110616700@0687) | jacar:C14110616700@0679-0680;jacar:C14110616700@0687 |
| 18 | S41 | alt_ja | arty: J one mountain arty bn of 18 Div ashore (jacar:C141107... (kept) | + J (III/114i), 12 Feb, Pt 200 (500 m SE of the Reformatory): shelled all night 11/12; dusk attack; Pt 200 taken ~19:30 (21:00[?] T); night counter-attacks, hand-to-hand; enemy gone after 00:30 13 Feb (02:00 T) (jacar:C14110616800@0703-0706; jacar:C14110616800@0715; jacar:C14110616800@0717); J est. ~1,000 British and Australian with strong artillery, counter-attacks of 300-600 'mostly Australian', 'tenacity of their counter-attacks' unlike anything met before; 214 bodies, 16 PW (jacar:C14110616800@0718; jacar:C14110616800@0724; jacar:C14110616400@0565); end 23:00 kept | jacar:C14110616800@0703-0706;jacar:C14110616800@0715;jacar:C14110616800@0717;jacar:C14110616800@0718;jacar:C14110616800@0724;jacar:C14110616400@0565 |
| 19 | S41 | j_losses | 'heavy casualties' admitted (kirby1:6816); 18:30 12 Feb a tr... (kept) | + III/114i + attachments: 11 Feb (Pt 145) killed 1 offr, 3 NCOs, 6 men, wounded 2 offrs, 10 NCOs, 33[?] men, mostly to shellfire (narrative; annex 2-3: wounded 1 (+3), 10, 29 (+3)) (jacar:C14110616700@0687; jacar:C14110616700@0690); 12 Feb (Pt 200) killed 2 offrs (the 10 and 12 Coy commanders), 10 NCOs, 21 men, wounded 4 (+3) offrs, 12 NCOs, 30 (+3) men (jacar:C14110616800@0718; jacar:C14110616800@0722) | jacar:C14110616700@0687;jacar:C14110616700@0690;jacar:C14110616800@0718;jacar:C14110616800@0722 |
| 20 | S41 | c_losses | 2/20 at the Fort (Feb narrative, unsigned, written at Changi... (kept) | + J (III/114i) captures, Pt 200, 12 Feb: 4 NCOs + 12 men PW, 69 rifles, 9 SMG/automatic rifles, 18[?] LMG, 50 telephones, 3 searchlights, a sound locator (jacar:C14110616800@0724) | jacar:C14110616800@0724 |
| 21 | S44 | alt_ja | 18 Div outline: 14 Feb the right wing (114 Inf base) broke a... (kept) | + J (III/114i), 15 Feb, Gillman Barracks (Pt 135): 18 Div artillery programme on positions and houses from 07:00 (08:30 T), then counter-battery (Ko 69, jacar:C14110616900@0748); III Bn reached the 'Tiger Beer' works on the Alexandra Rd ~13:50[?] (15:20[?] T) and was held ~2.5 h by C shellfire; then attacked along the main road against ~200 enemy on the hills near Gillman Barracks, reached the barracks hill 17:30 (19:00 T), word of the unconditional surrender 17:50 (19:20 T) (jacar:C14110616900@0753-0754; sketch 5, jacar:C14110616900@0760); ~1,500 PW at Gillman Barracks, 'of whom ~500 fit combatants' (jacar:C14110616900@0764); after the coded end 14:30, against the 1 Malaya Bde fall-back line; the defending unit not identified (J: 'British and Australian') and not assigned | jacar:C14110616900@0748;jacar:C14110616900@0753-0754;jacar:C14110616900@0760;jacar:C14110616900@0764 |
| 22 | S44 | j_losses | 18 Div outline: under accurate enemy artillery 14-15 Feb 'ou... (kept) | + III/114i + attachments 13-15 Feb: no killed; wounded 2 NCOs + 2 men (13 Feb), 1 man (14 Feb), 1 offr, 1 NCO, 7 (+3) men (15 Feb) (jacar:C14110616900@0735; jacar:C14110616900@0747; jacar:C14110616900@0762) | jacar:C14110616900@0735;jacar:C14110616900@0747;jacar:C14110616900@0762 |
| 23 | S44 | notes | J_114INF added from the 18 Div outline: the right wing on 14... (kept) | + J (114i), 13 Feb: II Bn first line, I Bn second, III Bn reserve (Ko 64, jacar:C14110616900@0726); 14 Feb: Ko 66 (09:00 T): the enemy firmly holds Pts 225/226, II Bn right and I Bn left first line, III Bn reserve (jacar:C14110616900@0736); Ko 67, issued from Pt 226 at 14:30 (16:00[?] T) 14 Feb: the enemy appears to be escaping by boat through the Keppel channel (jacar:C14110616900@0740) | jacar:C14110616900@0726;jacar:C14110616900@0736;jacar:C14110616900@0740 |
| 24 | S34 | sources | (kept) | + jacar:C14110616500@0606-0607;jacar:C14110617000@0767;jacar:C14110616400@0587;jacar:C14110616500@0609-0614;jacar:C14110616500@0623;jacar:C14110616500@0613;jacar:C14110616500@0627-0628;jacar:C14110616500@0616;jacar:C14110616500@0629 |  |
| 25 | S37 | sources | (kept) | + jacar:C14110616600@0632-0633;jacar:C14110616600@0637-0643;jacar:C14110616600@0650;jacar:C14110616600@0654;jacar:C14110616600@0643-0644;jacar:C14110616600@0659;jacar:C14110616600@0666;jacar:C14110616600@0664 |  |
| 26 | S38 | sources | (kept) | + jacar:C14110616600@0652-0655 |  |
| 27 | S39 | sources | (kept) | + jacar:C14110616600@0659 |  |
| 28 | S40 | sources | (kept) | + jacar:C14110616700@0681-0682 |  |
| 29 | S41 | sources | (kept) | + jacar:C14110616700@0674;jacar:C14110616700@0679-0680;jacar:C14110616700@0687;jacar:C14110616800@0703-0706;jacar:C14110616800@0715;jacar:C14110616800@0717;jacar:C14110616800@0718;jacar:C14110616800@0724;jacar:C14110616400@0565;jacar:C14110616700@0690;jacar:C14110616800@0722 |  |
| 30 | S44 | sources | (kept) | + jacar:C14110616900@0748;jacar:C14110616900@0753-0754;jacar:C14110616900@0760;jacar:C14110616900@0764;jacar:C14110616900@0735;jacar:C14110616900@0747;jacar:C14110616900@0762;jacar:C14110616900@0726;jacar:C14110616900@0736;jacar:C14110616900@0740 |  |

## 2. Conflicts recorded in `alt_ja`

| stand | Commonwealth / coded value (kept) | J value (III/114i) | where |
|---|---|---|---|
| S34 | 22 Aus Bde beach bns withdrawing to the Tengah perimeter; end 10:00 9 Feb | ~400 Australian and Indian 'with several mountain guns' rallied on Pts 140/120, 'unexpectedly stubborn', 82 bodies; Pt 140 taken 09:50 | `alt_ja` |
| S37 | line abandoned with little pressure; end 15:00 10 Feb | ~1,000 British, Australian and Indian inf, arty and AA; resistance on the Jurong Rd to ~16:00; 218 bodies, 30 PW | `alt_ja` |
| S39 | X Bn / 15 Bde night stand | 'several counter-attacks' on Pts 155/186 repulsed all night 10/11 Feb (perhaps the same fight, not proven) | `alt_ja` |
| S41 | end 23:00 12 Feb; 22 Aus Bde ~800-1,100 | ~700 (11 Feb), ~1,000 (12 Feb), counter-attacks of 300-600 'mostly Australian', contact on Pt 200 to 00:30 13 Feb | `alt_ja` |
| S44 | end 14:30 15 Feb; 2 Loyals ~130 fighting men | ~200 'British and Australian' at Gillman Barracks 15:30-17:50; ~1,500 PW, ~500 fit | `alt_ja` |

## 3. Not applied / for the user

1. **Pt 140 (9 Feb): S34 or S35?** Filed in S34 by the time window (07:50-09:50, inside S34's 22:30-10:00). Options: (a) keep in S34;
   (b) move to S35 (starts 07:15, Tengah regrouping). Recommendation: (a): Pt 140 is ~2 km SE of the 18 Div landing, far from Tengah, and
   the J say the enemy had fallen back from the 5 Div front, i.e. beach battalions withdrawing. Exact change for (b): move the S34 `alt_ja`,
   `j_losses` and `c_losses` clauses citing `jacar:C14110616500@0609-0614`, `@0623`, `@0613`, `@0627-0628`, `@0616`, `@0629` to the same S35
   fields with their `sources`, take J_114INF out of S34 `att_units` and add it to S35; the bomb that destroyed the bn gun would then go to S35
   `air` as "C aircraft bombed III/114i, one bn gun destroyed (jacar:C14110616500@0613)".
2. **Who held Gillman Barracks on 15 Feb?** Not established; no unit assigned. The J say ~200 'British and Australian'; the ~1,500 PW, only
   ~500 fit, point to the barracks hospital. Options: (a) leave unassigned in S44 `alt_ja` (done); (b) after a check of Kirby/Percival on
   1 Malaya Bde dispositions on 15 Feb, name the unit (2 Loyals is the likely British one; the Australian element is unexplained).
   Recommendation: (a) until that check.
3. **A Gillman Barracks stand (candidate, priority C)?** Not added: no defending unit identified, short, ends in the surrender after S44's
   coded end. Options: (a) keep in S44 `alt_ja` (done); (b) new stand S57 "Gillman Barracks", 1942-02-15T13:50 to 17:50, def_units (to be
   identified), def_men ~200 (J est.), att_units J_18DIV;J_114INF, att_men ~574 (battalion group, 13 Feb), outcome by the user (cease-fire).
   Recommendation: (a).
4. **S41 end time.** J contact on Pt 200 to 00:30 13 Feb vs end 23:00. Options: (a) keep 23:00 (done); (b) end 1942-02-13T00:30 (duration
   42 -> 43.5, rounded 44). Recommendation: (a): the later contact may be with units other than 22 Aus Bde.
5. **Battalion-level id.** No id exists for III/114i (nor the 5th/12th Indep AT Coys, nor the 75th Air Regt / 71st Indep Air Coy); the strength
   rows use J_114INF with 'NOT the regiment'. Options: (a) leave (done); (b) add J_III_114INF etc. to `units.csv` and re-point the rows.
6. **Body counts.** The J counts (82, 218, 102, 214, 13) may include men shot after surrender (0643-0644); kept out of `c_losses`.
7. **Spot heights.** 'Pt nnn' in 114i orders are the British 1:25,000 heights; a gazetteer from that sheet (punch-list item 2) would place them.
8. **Priority C not applied:** S34 and S41 `att_arty_note` items (section 'Options chosen').

## 4. Strength rows (`units/strength_manual.csv`)

| unit_id | date | src | action | men | kind | basis | conf | note (short) |
|---|---|---|---|---|---|---|---|---|
| J_114INF | 1942-02-09 | jacar:C14110616500@0627 | add | 527 | reported | approx | m | NOT the regiment: III/114i less 11 Coy at Pt 140, 22 + 17 + ~488[?] |
| J_114INF | 1942-02-13 | jacar:C14110616900@0735 | add | 494 | reported | stated | m | NOT the regiment: III/114i alone 13-15 Feb, 2 + 17 + 475; group ~574; summary 9-15 Feb killed 62, wounded 145 |

Rebuilt with the prescribed `build_strength.py $(... rebuild.landed() ...)` command: "strength_timeline.csv: 365 rows (ud 373, survivors 28,
establishment 70); 204 more with unresolved unit". Diff against the v0.34 timeline: two lines added after the J_114INF establishment row,
none changed or removed:

```
> J_114INF,1942-02-09,527,,,,,,,,,reported,approx,jacar:C14110616500@0627,m,"NOT the regiment: III/114i (less 11 Coy) engaged at Pt 140 ..."
> J_114INF,1942-02-13,494,,,,,,,,,reported,stated,jacar:C14110616900@0735,m,"NOT the regiment: III/114i alone taking part 13-15 Feb ..."
```
