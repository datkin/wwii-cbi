# Stand notes: III/114i Singapore combat report (final)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.35): S34, S37-S41 and S44 changes applied (Pt 140 filed in S34 by its time window; unverified details and the 'Pts 220-100-105' clause dropped; priority C `att_arty_note` items not applied); Gillman Barracks kept in S44 `alt_ja` with no defending unit assigned; S35 unchanged; only the stated 527 and 494 strength rows written (540 and 207 not); see `analysis/stands/CHANGELOG_jacar_singapore_attack_cr.md`.

Source: 戰鬪詳報 of III Bn, 114th Infantry (18th Division), 1-15 Feb 1942 (JACAR C14110616200 to C14110617000; see README).
Proposals against `analysis/stands/stands.csv` in the house format: `field: current -> proposed`, evidence, priority
(A = do now, B = worth doing, C = optional). Times are Malayan civil time with Tokyo time (as written) in brackets.
Japanese figures that conflict with Commonwealth ones go to `alt_ja`. No `outcome` is changed.

All Japanese figures here are for **one battalion group** (III/114i with attachments: regt-gun coy or a platoon of it, 2nd Coy
12th Engineer Regt, 5th Independent AT Coy, part of the regimental signals). They are a lower bound for the 18 Div side of each stand.

## Mapping of the battalion's fights to stands

| date | III/114i action | J estimate of enemy / bodies counted | stand |
|---|---|---|---|
| 9 Feb | crossing (third trip), then Pt 140, ~2 km SE of the landing | ~400 Aus/Ind with mountain guns, armoured car / 82 | **S34** (time 07:50-09:50 falls inside S34; S35 possible, see "For the user") |
| 10 Feb | Jurong Rd 12-mile post: Pts 45, 85, 86, 95 (AA position) | ~1,000 Br/Aus/Ind with several guns / 218 | **S37** |
| night 10/11 | holds Pts 155/186 SW of Bukit Timah; "several counter-attacks" repulsed | - | **S39** (plausible) |
| 11 Feb | Pt 145 / Pt 125, ~1 km SW of Bukit Timah | ~700 Br/Aus with field and mountain guns, mortars / 102 | **S41** (feature 127 of the 2/18 diary); S40 for Bukit Timah village |
| 12 Feb | dusk attack on Pt 200, 500 m SE of the Reformatory; night counter-attacks | ~1,000 Br/Aus, counter-attacks of 300-600 / 214 | **S41** |
| 13-14 Feb | reserve behind II and I Bns towards Pasir Panjang / Alexandra | enemy "firmly holds" Pts 220-100-105 | S44 (lead-in) |
| 15 Feb | Gillman Barracks (Pt 135), Alexandra Rd | ~200 British and Australian / 13 | **S44** |

## S34 Sarimbun / NW beaches

- `notes`: append "J (III/114i, 18 Div Left Wing reserve): began crossing 23:20 8 Feb (00:50 T 9 Feb) in the third trip after
  II Bn; first boat landed 00:00 (01:30 T) under shellfire and illumination; landing complete ~03:20 (04:50[?] T) near Pt 105
  (jacar:C14110616500@0603-0607). J lessons: far-shore cliffs judged climbable were not, which cut the exits; boat breakdowns
  broke the landing order and units landed mixed (jacar:C14110617000@0767)". **B**
- `att_arty_note`: append "J (114i): Army attack-preparation fire planned 10:30-22:30 8 Feb (12:00-24:00 T)
  (jacar:C14110616500@0602; order Ko 45, jacar:C14110616400@0591)". **C** (consistent with the existing field)
- `air`: append "J: 75th Air Regt and 71st Independent Air Coy in direct support of 18 Div (jacar:C14110616400@0587)". **C**
- `alt_ja`: append "J (III/114i): moving SE from the landing via Pts 105-102-140, met at 07:50 (09:20 T) an enemy pushed off the
  5 Div front and rallied on prepared positions on Pts 140 and 120; attack ~08:30 (10:00 T), Pt 140 taken 09:50 (11:20 T),
  enemy fled E and SE; J est. ~400 Aus/Ind with several mountain guns and armoured car(s); 82 bodies counted
  (jacar:C14110616500@0609-0614, 0623; jacar:C14110616400@0560)". **B**
- `j_losses`: append "III/114i (less 11 Coy) at Pt 140, 9 Feb: killed 1 offr, 2 NCOs, 3 men; wounded 1 offr, 6 NCOs, 13 men; one
  Type 92 bn gun destroyed by an enemy aircraft's bomb (jacar:C14110616500@0613, 0623, 0627-0628)". **B**
- `c_losses` (notes): captures at Pt 140: 1 HMG, 2 carriers, 6 motor vehicles, a searchlight with generator truck, a wireless set;
  1 armoured car knocked out (jacar:C14110616500@0616, 0629). **C**
- `att_units`: J_5DIV;J_18DIV;J_42INF;J_11INF -> J_5DIV;J_18DIV;J_42INF;J_11INF;J_114INF. **B**

## S35 Tengah airfield - Bulim

- No change unless the user prefers to file the Pt 140 fight here (see "For the user"). If so, the S34 `alt_ja`, `j_losses` and
  `att_units` items above move to S35 unchanged. S35 already has `air` "dive-bombing ... all day"; the J bn gun lost to an enemy
  bomb (above) would then go to S35 `air` as "C aircraft bombed III/114i, one bn gun destroyed (jacar:C14110616500@0613)".

## S37 Jurong Line

- `att_units`: J_5DIV;J_18DIV;J_SUGIURA;J_21INF;J_42INF;J_9BDE;J_11INF -> append ;J_114INF;J_18MTNART (II/18 Mtn Arty attached
  to 114i by Ko 53, jacar:C14110616600@0632-0633). **A**
- `alt_ja`: append "J (III/114i, the afternoon phase on the Jurong Rd): heads at the 12-mile post 12:30 (14:00 T), enemy unaware
  until 200 m; Pt 45 13:25, Pt 85 main position 14:30, Pt 86 15:25, AA position Pt 95 15:55 (17:25 T); fresh fire from SW of
  Bukit Timah 19:30 (jacar:C14110616600@0637-0643, 0650). J est. ~1,000 British, Australian and Indian inf, arty and AA units with
  several guns; 218 bodies, 30 PW; several hundred enemy trapped in the hollow S of Pt 85 threw away their weapons; stragglers
  'shot or disarmed' (jacar:C14110616600@0643-0644, 0659, 0666)". **A** (J organised resistance on this axis to ~16:00 vs `end`
  15:00; `end` not changed, matching the existing 5 Div `alt_ja` of 14:30.)
- `j_losses`: append "III/114i + attachments, 10 Feb: killed 3 offrs (incl. 9 Coy commander), 3 NCOs, 7 men; wounded 9 NCOs,
  19 men (jacar:C14110616600@0659, 0664)". **A**
- `c_losses`: append "J captures, Jurong Rd 12-mile post: 15 HMG, 12 LMG, 4 AA guns, 2 mortars, 71 rifles, 54 motor vehicles,
  6 carriers, 16 motorcycles, sound locator, searchlight, 600 shells (jacar:C14110616600@0666)". **B**

## S38 Bukit Panjang - Bukit Timah road

- `notes`: append "18 Div did not join the night attack on Bukit Timah: III/114i was ordered 18:40 (20:10 T) to cut the retreat SW
  of Bukit Timah and night-attack the village (Kame 33), changed 22:00 (23:30 T) by 114i Ko 56 to a dawn attack on 11 Feb
  (jacar:C14110616600@0652-0655)". **C**

## S39 Jurong Road / Point 138 / Sleepy Valley

- `alt_ja`: add "J (III/114i): on Pts 155/186 (~1,500 m SW of Bukit Timah) 'repulsing several enemy counter-attacks' under
  shellfire all night 10/11 Feb (jacar:C14110616600@0655-0659; jacar:C14110616700@0668); possibly the X Bn / Merrett parties
  from the other side (not proven)". **B**
- `att_units`: no change (J_18DIV covers 114i; the identification is not firm enough to add J_114INF).

## S40 Racecourse / Bukit Timah Rd

- `alt_ja`: append "J (III/114i): about to break into Bukit Timah village from the SW when a friendly unit that had closed in
  overnight broke in first, ~11:30-13:00 (13:00-14:30 T) 11 Feb; 114i Ko 60, 13:30 (15:00 T): the Bukit Timah enemy 'almost
  entirely surrounded and destroyed', pursuit to Keppel Harbour ordered (jacar:C14110616700@0681-0682)". **C**

## S41 Holland Road arc (22 Aus Bde)

- `att_units`: J_18DIV;J_56INF;J_114INF -> J_18DIV;J_23BDE;J_56INF;J_114INF;J_55INF (from ~09:30 (11:00 T) 11 Feb 114i was the
  left front line under Maj Gen Takumi, 23 Bde, with a bn of 55i on its right; 114i Ko 58, jacar:C14110616700@0674). **B**
- `alt_ja`: append "J (III/114i), 11 Feb: attack from E of Pt 186 10:05 (11:35 T) towards Pt 145, stopped by concentrations and a
  withdrawal barrage from guns near Bukit Timah; Pt 125 NE of Pt 120 taken ~10:50 (12:20 T) (jacar:C14110616700@0679-0680; J
  spot heights = the British 1:25,000 heights, cf. 2/18 feature 127). J est. ~700 Br/Aus with field and mountain guns and mortars;
  102 bodies, 31 PW (jacar:C14110616700@0687, 0692)". **B**
- `alt_ja`: append "J (III/114i), 12 Feb, Pt 200 (500 m SE of the Reformatory): shelled all night 11/12 (peak 02:30); dusk attack
  ordered 15:20 (16:50 T); assault 18:20 (19:50 T); plateau NW of Pt 200 with the bayonet ~19:00, Pt 200 ~19:30[?]; counter-attacks
  from 19:45 (21:15 T), the main one ~21:05, hand-to-hand till ~22:30; enemy gone after 00:30 13 Feb (02:00 T)
  (jacar:C14110616800@0703-0706, 0715, 0717). J est. at least 200 on Pt 200, counter-attacks 300-600 'mostly Australian', day
  total ~1,000 with strong artillery, 'tenacity of their counter-attacks unlike anything seen before'; mines on Pt 200; 214
  bodies, 16 PW (jacar:C14110616800@0704, 0710-0718, 0724; jacar:C14110616400@0565)". **A**
- `j_losses`: "'heavy casualties' admitted (kirby1:6816)" -> append "; III/114i + attachments: 11 Feb (Pt 145) killed 1 offr,
  3 NCOs, 6 men, wounded 2 offrs, 10 NCOs, 33[?] men, mostly to shellfire (jacar:C14110616700@0687, 0690); 12 Feb (Pt 200) killed
  2 offrs (both 10 and 12 Coy commanders fell), 10 NCOs, 21 men, wounded (3)4 offrs, 12 NCOs, (3)30 men
  (jacar:C14110616800@0718, 0722)". **A**
- `att_arty_note`: append "J (114i): on Pt 200 only the regt-gun coy (14 rds) and bn gun (54 rds); 18 Div mountain artillery
  engaged the enemy guns only after midnight 12/13 (jacar:C14110616800@0716-0717, 0723)". **B**
- `c_losses` (J captures): append "69 rifles, 1 mortar, 9 SMG/automatic rifles, 18[?] LMG, 50 telephones, 2 switchboards,
  3 searchlights, a generator, a sound locator, barbed wire, heavy oil (jacar:C14110616800@0724)". **C**
- `end`: keep 23:00 (see "For the user"); the J last contact at 00:30 13 Feb is in the `alt_ja` item above.

## S44 Depot Road - Alexandra (1 Malaya Bde)

- `alt_ja`: append "J (III/114i), 15 Feb, Gillman Barracks (Pt 135): 18 Div artillery programme 07:00-08:30 (08:30-10:00 T) on
  positions and houses, then counter-battery (Ko 69, jacar:C14110616900@0748); III Bn deployed at the Tiger brewery, Alexandra Rd,
  ~13:50[?] (15:20[?] T), pinned ~2.5 h by C artillery until ~15:30 (17:00 T); attacked along the main road against ~200 British
  and Australian troops, reached the Gillman Barracks hill 17:30 (19:00 T), took Pt 210 and received word of the unconditional
  surrender 17:50 (19:20 T) (jacar:C14110616900@0748-0754, 0760). ~1,500 PW at Gillman Barracks (50 offrs, 200 NCOs, 1,250
  men), 'of whom ~500 fit combatants' (jacar:C14110616900@0764)". **A** (the J time 17:50 agrees with 5 Div's cease-fire order at
  18:30, jacar:C14110575100 via div5_cr_singapore README)
- `j_losses`: "18 Div outline ... no figure" -> append "; III/114i + attachments 13-15 Feb: no killed; wounded 2 NCOs + 2 men
  (13 Feb), 1 man (14 Feb), 1 offr, 1 NCO, 7-8 men (15 Feb) (jacar:C14110616900@0735, 0747, 0762)". **A**
- `def_men_basis`: append "; J: ~200 British [and Australian] at Pt 135 on 15 Feb (jacar:C14110616400@0563-0564;
  jacar:C14110616900@0753)". **B**
- `att_arty_note`: append "; J: 14 Feb opened with an artillery duel; 15 Feb C artillery held III/114i ~2.5 h
  (jacar:C14110616900@0736, 0753)". **B**
- `notes`: append "J (114i), 13 Feb: II Bn leading, I Bn second, III Bn reserve from 10:30 (12:00 T); enemy 'firmly holds' Pts
  220-100-105, no advance in the afternoon; 14 Feb: attack on Pts 225/226 from 10:30, first-line bns 'not yet advanced as planned'
  by 19:30; enemy seen escaping by boat through the Keppel channel 14:30-15:30 (16:00-17:00 T) (jacar:C14110616900@0726-0743)". **B**

## Proposed rows for `units/strength_manual.csv`

No battalion-level id exists for III/114i; rows use J_114INF with `unit_raw`.

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_114INF | 1942-02-09 | jacar:C14110616500@0627 | Pt 140 | 527 | engaged | annex 2-1: 22 offrs + 17 NCOs + ~488 men | m | III Bn less 11 Coy; men cramped | 歩兵第百十四聯隊第三大隊 |
| J_114INF | 1942-02-13 | jacar:C14110616900@0735 | Pasir Panjang approach (reserve) | 494 | engaged | annex: 2 offrs (+3), 17 NCOs, 475 men | m | III Bn only, after four days' fighting | 歩兵第百十四聯隊第三大隊 |
| J_114INF | 1942-02-13 | jacar:C14110616900@0735 | Pasir Panjang approach (reserve) | 540 | engaged | ~7 offrs + 533 men incl. 2/12 Engr and 5 AT Coy | m | battalion group | III/114i + attachments |
| J_114INF | 1942-02-15 | jacar:C14110617000@0777 | campaign 9-15 Feb, losses | 207 | casualties | annex 2 summary: killed 62, wounded 145 (+11 bracketed) | h | III Bn group; III Bn alone killed 55, wounded 116 | III/114i + attachments |

The 11 and 12 Feb strength cells (annexes 2-3, 2-4) and the men cells of the summary (annex 2, 0777) are not reliably legible
and are not proposed.

## Missing unit ids

- III/114i (battalion level) — not in `units/units.csv`; all rows above use J_114INF.
- 5th and 12th Independent AT Companies — only the generic J_ATKCOY exists.
- 75th Air Regiment and 71st Independent Air Company — only J_3AIR / J_1AIRBDE exist.
- Exist and used: J_114INF, J_18DIV, J_23BDE, J_55INF, J_56INF, J_18MTNART, J_12ENG.

## For the user

1. **Pt 140 (9 Feb): S34 or S35?** The fight ran 07:50-09:50 Malaya on 9 Feb, ~2 km SE of the 18 Div landing, against troops the
   J report says had fallen back from the 5 Div front. Options: (a) S34 (inside its time window, 22 Aus Bde beach battalions
   withdrawing); (b) S35 (Tengah regrouping, starts 07:15). Recommendation: (a), since Pt 140 is near the landing area, far from
   Tengah, and S34 runs to 10:00.
2. **S41 end time.** The J record contact on Pt 200 until 00:30 13 Feb, after S41's 23:00 end. Options: (a) keep 23:00 with the J
   time in `alt_ja`; (b) extend `end`. Recommendation: (a): the later contact may be with units other than 22 Aus Bde.
3. **S44 and the Gillman Barracks fight.** S44 ends 14:30 15 Feb with 1 Malaya Bde withdrawing to the line Alexandra - Gillman
   Barracks - Keppel Golf Course (Percival and Prasad, as extracted in `units/_runs/per06.jsonl`, `pra08.jsonl`). III/114i's
   attack on Gillman Barracks (15:30-17:50) is therefore against that fall-back line. Options: (a) keep S44 as is and record the
   fight in `alt_ja`; (b) a new stand "Gillman Barracks" (priority C) with: axis singapore; place Gillman Barracks / Pt 135,
   Alexandra Rd; start 1942-02-15T13:50, end 1942-02-15T17:50; def_units C_1MALAYABDE (battalion not identified, see 4);
   def_men ~200 (J est.); att_units J_18DIV;J_114INF; att_men ~540; night n; outcome: cease-fire (the user decides);
   j_losses 0 killed, ~10 wounded; c_losses ~1,500 PW (most non-combatants). Recommendation: (a), the fight is short and ends in
   the surrender.
4. **Who held Gillman Barracks?** Not established in the repo. The J say "British and Australian, ~200"; 2 Loyals (S44, ~130
   fighting men) is the likely British unit, and the ~1,500 prisoners, only ~500 fit, point to the barracks hospital. The
   Australian element is unexplained (stragglers or 2/4 MG detachment?). Recommendation: check Kirby/Percival on 1 Malaya Bde
   dispositions on 15 Feb before naming a unit.
5. **Bodies counted into `c_losses`?** The J counts (82, 218, 102, 214, 13) are battalion-front counts and may include men shot
   after surrender (0644). Recommendation: `alt_ja` only, never `c_losses`.
6. **18 Div spot heights.** "Pt nnn" in 114i orders are the British 1:25,000 heights (127, 200 ...). Recommendation: build a
   gazetteer of them from the 1:25,000 sheet (punch-list item 2); it would place every 114i order.
