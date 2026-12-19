# Stands table: changes from the 5th Division combat report, northern Malaya (2026-12-19, stands v0.26)

Applies the proposals in `sources/jacar/div5_cr_north/STANDS_NOTES.md` (JACAR C14110569700 to C14110571000, 5th Division
『北部馬來攻略作戰戰鬪詳報』, 9-25 Dec 1941, frames 0229-0476) to `stands.csv`, adds two new stands, and annotates the report's
loss table in `units/strength_manual.csv`. Not committed. The pass starts from v0.25 (`CHANGELOG_jacar_div5_cr_landing.md`).

**Conventions.**
- **Citation.** `jacar:<ref>@<frame>`. Every citation used in a changed field was appended to that stand's `sources`, with no
  duplicates (also `kirby1:4156` in S08, cited in its new `alt_ja` clause).
- **Times.** Malaya time, with the report's Tokyo time in brackets ("T"). Malaya = Tokyo − 1:30 (`TOKYO_TIME_AUDIT.md`). No `start`,
  `end` or `duration_h` of an existing stand changed.
- **Japanese against Commonwealth.** Where the report differs from Kirby, Wigmore or Prasad, the existing value stays and the J value
  goes into `alt_ja` (S03 Changlun attack, S04 end, S05 break, S06 bridge time, S07 first contact and break-in, S08 rafts). Where it
  differs from another *Japanese* source, the clearer reading replaced the uncertain one in place, with both in `alt_ja` (S04 II/41).
- **Editing.** "Add" proposals were appended with "; ". Nothing was removed. One clause was rewritten in place (S04 `outcome_note`, the
  II/41 time). `stands.csv` was edited with the csv module (QUOTE_MINIMAL, `\n`); an unchanged file round-trips byte-identically
  (checked first). The text is ASCII ("Omoto", "Sosho", "[?]" kept from the transcript).
- **Outcome.** No proposal touched `outcome` of an existing stand, and none changed.
- **Evidence.** Every number applied was checked in `transcript.md` at the cited frame: 0261-0262, 0283-0301 (S03-S05), 0303-0305,
  0320-0322, 0468 (S06), 0328-0346, 0475 (S07), 0360-0367, 0375, 0395, 0411-0413, 0428, 0462 (S08, S56), 0436, 0456, 0458 (S09,
  S11), 0471 (strength). The British side of the new stands was checked in the repo's extraction records and segment index
  (`extract/runs/sonnet-v0.3-full/{kir01,kir02,pra01,pra02,pra03,wgm01,per02}.jsonl`, `extract/runs/supp-maltby/mal02.jsonl`,
  `map/campaign/sentences.json`); the full Kirby/Prasad text (`cache/`) is not in this checkout, so Kirby sentences were read through
  those records.

**Options chosen.**
- **S04 II/41:** 11:50 Malaya (13:20 T) put into `outcome_note`, replacing the 25th Army study's ~10:50 (12:20[?] T). The transcript notes
  that the 一三二〇 at frame 0295 is clear at 300 dpi. Both readings are kept in `alt_ja`.
- **S05 `att_men_lo`** 2600 → 870 (one battalion), as proposed: frames 0291 and 0296 say the 2nd and 3rd battalions had not caught up and
  the main position fell before the second column arrived. `att_men_hi` stays 2600.
- **S06 `start`** kept at 09:00. The motorcycle platoon's 10:10 T (08:40 Malaya) is a [?] reading in a citation text (frame 0468), so
  it went to `alt_ja` (the proposal offered "or keep it").
- **S07:** the British artillery figures ("ten-odd guns", "several field guns and several mortars each") went to `notes`, not to
  `def_atk_guns` / `att_arty_note` as proposed: the first is for AT weapons and the second for the attacker's artillery. The first-contact and
  break-in times went to `alt_ja`; `start` is kept.
- **S08 `att_men_lo`** 2600 → 1730 (two battalions). The report has III/42 rejoining the Det at 24:00 17 Dec (frame 0364), not "late"
  in the sense of missing the action, so the note says so. It is not named in the Lenggong fighting, and the 19-20 Dec sketch shows
  only I/42 and II/42.
- **S08 `outcome_note`:** the 22 Dec Kota Tampan and Sauk events are marked as after this stand's end (20:00 20 Dec).
- **S04 `att_arty_note` [04:30?]** (priority C): applied, with the transcript's [?] kept.
- **S09 / S11** (priority C, context): one `notes` clause each. S10 not changed.

**Totals.**
- **Field changes:** 38, in 8 existing stands (S03, S04, S05, S06, S07, S08, S09, S11). 30 are content changes and 8 are `sources`
  additions. Of the content changes, 3 change a value (S05 and S08 `att_men_lo`, S06 `att_units`), 1 rewrites a clause in place (S04
  `outcome_note`), and 26 append.
- **New stands:** 2, **S55** Laycol at Ban Sadao (8/9 Dec) and **S56** Titi Karangan (17 Dec). Three candidates were not added (section 3).
- **Unchanged:** no time, duration or outcome of an existing stand. One unit id was added to an existing stand (J_11INF to S06). The
  new stands use C_LAYCOL, C_1_8PJB, C_17FDCOY, C_12BDE, C_2ASH, J_SAEKI, J_5RECON and J_11INF. All exist in `units/units.csv`;
  no ids are missing.
- **Conflicts:** 9 recorded in `alt_ja` (section 2), 7 in existing stands and 2 in the new ones.
- **Strength:** 5 `annotate` rows in `strength_manual.csv`; 0 rows added to the timeline, 5 notes extended.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S03 | demolition | Asun bridge NOT blown: tanks rushed it, OC 23 Fd Coy killed … (kept) | + J (5 Div combat report): bridge S of Changlun blown (Saeki halted at it about 10:30-12:30), repaired by 17:00 (18:30 T) by 3 engineer platoons, i.e. ~4.5-6.5 h (jacar:C14110570200@0284; jacar:C14110570200@0286; jacar:C14110570200@0291); bridge 2 km W of Changlun on the Kodiang road blown, which cancelled a planned tank-infantry flank column via Kodiang (jacar:C14110570200@0285-0286) | jacar:C14110570200@0284;jacar:C14110570200@0286;jacar:C14110570200@0291;jacar:C14110570200@0285-0286 |
| 2 | S03 | alt_ja | break: J Asun 17:20-17:40 (jacar:C14110762400@1001) vs Kirby… (kept) | + J (5 Div combat report): Okabe (41i) attack on Changlun began ~09:30 Malaya (11:00 T) vs Kirby 08:00; line ~1 km S of Changlun by ~12:30 (14:00 T) (jacar:C14110570200@0283-0284) | jacar:C14110570200@0283-0284 |
| 3 | S04 | att_arty_note | 1 field arty coy, 41 Inf regimental guns; C had 20+ guns fir… (kept) | + 5 Div combat report: Okabe's attached artillery came up and opened fire soon after [04:30?] (06:00[?] T; reading uncertain) (jacar:C14110570200@0294) | jacar:C14110570200@0294 |
| 4 | S04 | outcome_note | … II/41 attack ~10:50 (Tokyo 12:20[?]) … (rest kept) | … II/41 attack 11:50 (Tokyo 13:20; 5 Div combat report, jacar:C14110570200@0295; the 25th Army study's 12:20[?] superseded, see alt_ja) … (rewritten in place) | jacar:C14110570200@0295 |
| 5 | S04 | notes | Senshi Sosho (jawiki) and J give the British withdrawal at 1… (kept) | + 5 Div combat report sketch labels the Jitra defenders 'Indian mechanised division' (11D), British 3/10, Indian 7/10 (jacar:C14110570200@0301); J verdict: a position the enemy had spent six months fortifying with a division 'collapsed completely in only twenty hours under the attack of part of our division' (jacar:C14110570200@0300) | jacar:C14110570200@0301;jacar:C14110570200@0300 |
| 6 | S04 | alt_ja | end: J front gave way / general withdrawal 16:00 12 Dec (Tok… (kept) | + II/41 attack: 13:20 T (11:50 Malaya) in the 5 Div combat report, where the figure is clear (jacar:C14110570200@0295), vs 12:20[?] T in the 25th Army study (jacar:C14110762400@1005); end: 5 Div combat report has enemy shelling slackening from 15:30 Malaya (17:00 T), its sketch the enemy withdrawing ~17:30 (19:00[?] T), the J front N of Jitra 18:30 (20:00 T) and S of Jitra 20:20 (21:50 T) (jacar:C14110570200@0295; jacar:C14110570200@0299; jacar:C14110570200@0301), against 16:00 in the 25th Army study and Senshi Sosho | jacar:C14110570200@0295;jacar:C14110762400@1005;jacar:C14110570200@0299;jacar:C14110570200@0301 |
| 7 | S05 | att_men_lo | 2600 | 870 | jacar:C14110570200@0291;jacar:C14110570200@0296 |
| 8 | S05 | att_tanks | light tanks (2 coys light tanks per wig08:357); J: one coy 1… (kept) | + J (5 Div combat report): tanks with the first column in the infantry-tank-artillery break of 12 Dec (jacar:C14110570200@0296) | jacar:C14110570200@0296 |
| 9 | S05 | c_losses | 3/16 Punjab reduced to about half (kirby1:3341); 350 men pas… (kept) | + J claim (12 Dec): 3 armoured cars destroyed, 1 armoured car, 3 lorries and many MGs/LMGs/rifles captured, ~100 enemy dead counted (jacar:C14110570200@0296; conf m) | jacar:C14110570200@0296 |
| 10 | S05 | notes | Moorhead estimated 3 J battalions (kirby1:3336). lat/lon not… (kept) | + att_men_lo 870 (was 2600): until the morning of 12 Dec the J attack was made by the Ando advanced battalion alone; on 11 Dec 'the 2nd and 3rd battalions had not yet caught up because of bad roads' (jacar:C14110570200@0291) and the main position was broken before the second column arrived (jacar:C14110570200@0296); 870 = one battalion (2600/3); att_men_hi 2600 kept | jacar:C14110570200@0291;jacar:C14110570200@0296 |
| 11 | S05 | alt_ja | tanks: J landing tables 1 coy / 10 light tanks with the Ando… (kept) | + J (5 Div combat report): enemy ~1,000 with mortars and MGs in several lines N of Saoruda hill; first and second lines broken 11 Dec; main position broken 08:30 Malaya 12 Dec (10:00 T) by infantry-tank-artillery cooperation before the second column arrived (jacar:C14110570200@0291; jacar:C14110570200@0296; sketch jacar:C14110570200@0301 '1000/12 main position broken'), about 3.5 h before this stand's end (12:00); J's 08:30 agrees with Wigmore's artillery-supported attack 08:30 | jacar:C14110570200@0291;jacar:C14110570200@0296;jacar:C14110570200@0301 |
| 12 | S06 | att_units | J_9BDE;J_41INF | J_9BDE;J_11INF;J_41INF | jacar:C14110570300@0320;jacar:C14110570200@0305 |
| 13 | S06 | demolition | road bridge blown ~morning 13 Dec; railway bridge damaged bu… (kept) | + J: road bridge blown 'a moment before' the 11i motorcycle platoon reached it ~08:40; railway bridge seized and held under fire into the night, then repaired for motor vehicles 07:30-10:00 14 Dec (09:00-11:30 T) (jacar:C14110570300@0320; jacar:C14110570300@0336; jacar:C14110570900@0468); agrees with Kirby's railway bridge that did not fall | jacar:C14110570300@0320;jacar:C14110570300@0336;jacar:C14110570900@0468 |
| 14 | S06 | j_losses | (empty) | J: 11i motorcycle platoon at the road bridge: Cpl Nakayama killed, Cpl Kaneko wounded[?] (jacar:C14110570900@0468; conf m) | jacar:C14110570900@0468 |
| 15 | S06 | notes | Senshi Sosho: Kawamura reached and occupied Alor Star ~09:30… (kept) | + J_11INF added to att_units: Kawamura reached Alor Star with the main body of the Omoto battalion of 11 Inf (jacar:C14110570300@0320; the lecture list names Lt-Col Omoto, 11 Inf, for Alor Star, jacar:C14110570200@0303-0304); Okabe (41i) was then at Kepala Batas airfield (jacar:C14110570200@0305); start 09:00 kept (see alt_ja for the J motorcycle platoon at 08:40) | jacar:C14110570300@0320;jacar:C14110570200@0303-0304;jacar:C14110570200@0305 |
| 16 | S06 | alt_ja | (empty) | J (5 Div combat report): 11i motorcycle platoon (Lt Asai[?]) reached the road bridge ~08:40 (10:10[?] T) under fire from the S bank, the bridge blew as the platoon commander went for the fuse (jacar:C14110570900@0468); Kawamura main body at Alor Star 09:30 (11:00 T) (jacar:C14110570300@0320); enemy at the bridge about 1 coy with HMG/LMG (jacar:C14110570300@0320); POWs: ~2 brigades (4,800 men) near Alor Star (jacar:C14110570300@0322) | jacar:C14110570900@0468;jacar:C14110570300@0320;jacar:C14110570300@0322 |
| 17 | S07 | att_tanks | 3 at first (kirby1:3854) (kept) | + J: 15 Dec break-in by Okabe 'infantry and tanks fused as one' (jacar:C14110570300@0338) | jacar:C14110570300@0338 |
| 18 | S07 | att_arty_note | heavy accurate mortar bombardment before 01:30 attack (kirby… (kept) | + J: Kawamura main body joined the advanced party's fight with infantry-artillery cooperation; all 1st Echelon artillery attached to Kawamura for the Gurun fight (order A-206, 19:00 T 14 Dec) (jacar:C14110570300@0332-0335) | jacar:C14110570300@0332-0335 |
| 19 | S07 | demolition | (empty) | J: bridge over a stream ~2 km S of Gurun blown (15 Dec); bridge 4 km S of Gurun repaired by Kawamura 16 Dec before it reached N of Bedong 13:00 T (jacar:C14110570300@0342; jacar:C14110570300@0346) | jacar:C14110570300@0342;jacar:C14110570300@0346 |
| 20 | S07 | j_losses | 'suffered considerably from artillery fire' (kirby1:3878) (kept) | + J: bicycle advanced party lost 1/3 (jacar:C14110570300@0328); one Type 90 field-gun section destroyed with its gun, crew killed or wounded (jacar:C14110570300@0336); Table 4 lists exactly one Type 90 field gun lost 9-25 Dec (jacar:C14110571000@0475) | jacar:C14110570300@0328;jacar:C14110570300@0336;jacar:C14110571000@0475 |
| 21 | S07 | notes | 2/1 GR ~250 strong and not engaged (bellers:p91) (kept) | + J on the British artillery: the enemy 'shells us with ten-odd guns' (14 Dec), position held with 'several field guns and several mortars each' (15 Dec) (jacar:C14110570300@0329; jacar:C14110570300@0338) | jacar:C14110570300@0329;jacar:C14110570300@0338 |
| 22 | S07 | alt_ja | break: Bellers, the blitz broke through the defile front at … (kept) | + first contact: J bicycle advanced party attacked enemy with guns at the crossroads NW of Gurun ~14:30 (16:00 T) and lost a third of its strength, 'almost annihilated' in a second report (jacar:C14110570300@0328; jacar:C14110570300@0330), vs Kirby tanks checked 14:00 (start kept); enemy in front of the crossroads driven off 19:30 14 Dec (21:00 T) (jacar:C14110570300@0335); break-in: J Okabe broke into the Gurun position and pierced its centre along the road 09:30 15 Dec (11:00 T; sketch 12:00 T = 10:30) (jacar:C14110570300@0338; jacar:C14110570300@0344), vs Kirby/Prasad night attack 01:30, which J does not describe as such; the J break-in fits the British withdrawal order on the morning of the 15th | jacar:C14110570300@0328;jacar:C14110570300@0330;jacar:C14110570300@0335;jacar:C14110570300@0338;jacar:C14110570300@0344 |
| 23 | S08 | att_men_lo | 2600 | 1730 | jacar:C14110570400@0395;jacar:C14110570500@0411-0412;jacar:C14110570500@0413 |
| 24 | S08 | demolition | causeway S of Kota Tampan demolished evening 20 Dec (kirby1:… (kept) | + J: 25 destroyed bridges N of Grik (17 Dec) (jacar:C14110570400@0363); bridge ~20 km S of Grik heavily demolished (18 Dec) (jacar:C14110570400@0375); Ando advanced repairing bridges throughout | jacar:C14110570400@0363;jacar:C14110570400@0375 |
| 25 | S08 | outcome_note | forward det pushed back 16-17 Dec to Sumpitan; full Argylls … (kept) | + J (5 Div combat report): Hanawa bn attacked the position ~6 km NE of Lenggong from ~10:30 19 Dec (noon T), night attack planned 23:30 (01:00 T) (jacar:C14110570400@0395); 20 Dec the Maruya bn went 'round through the rubber to the enemy rear' and caught the enemy at the N end of the lake (jacar:C14110570500@0411-0412); after this stand's end, Kota Tampan cleared 22 Dec and J attacking near Sauk by 15:30 (17:00 T) (jacar:C14110570500@0428) | jacar:C14110570400@0395;jacar:C14110570500@0411-0412;jacar:C14110570500@0428 |
| 26 | S08 | c_losses | (empty) | J claim (Lenggong, 20 Dec): 110 enemy dead counted, 1 armoured car + 18 cars/lorries + many weapons captured (jacar:C14110570500@0412; conf m) | jacar:C14110570500@0412 |
| 27 | S08 | notes | Water-borne outflanking on the Perak River: a river analogue… (kept) | + att_men_lo 1730 (was 2600) = two battalions in contact: Hanawa bn (II/42) led and attacked the position ~6 km NE of Lenggong from ~10:30 19 Dec; Maruya bn (I/42) made the flank move on 20 Dec (jacar:C14110570400@0395; jacar:C14110570500@0411-0412; sketch jacar:C14110570500@0413 shows I/42 and II/42 only); III/42 (Kobayashi[?]) had been sent down the Kroh - Kuala Ketil road towards Nibong Tebal 16 Dec, was turned back at Kuala Ketil 21:00 17 Dec and rejoined the Det 24:00 17 Dec, 'late' in the division's lessons (jacar:C14110570400@0363-0364; jacar:C14110570800@0462); it is not named in the Lenggong fighting; att_men_hi 2600 kept; POW (22 Dec): the Chenderoh dam was rigged for demolition to flood the Perak below Kuala Kangsar; Ando planned a raid on the 23rd to prevent it (jacar:C14110570500@0428) | jacar:C14110570400@0395;jacar:C14110570500@0411-0412;jacar:C14110570500@0413;jacar:C14110570400@0363-0364;jacar:C14110570800@0462;jacar:C14110570500@0428 |
| 28 | S08 | alt_ja | (empty) | J: enemy ~1,000 infantry with ~30 tanks[?]/armoured cars; J flank move overland through the rubber, not by raft (jacar:C14110570500@0412), vs Kirby's rafts down the Perak to Kota Tampan (kirby1:4156), not mentioned by J | jacar:C14110570500@0412;kirby1:4156 |
| 29 | S09 | notes | end = withdrawal night 27/28 (time approximate). Senshi Sosh… (kept) | + 5 Div combat report: the 25th Army notice of 23 Dec gives the Guards Division the Perak crossing at Kuala Kangsar and the mopping-up near Ipoh (jacar:C14110570500@0436), consistent with att_units J_4GDS; Masaki Det. (Guards 4 Inf per the report) reverted from 5 Div to the Guards on 25 Dec (jacar:C14110570600@0456) | jacar:C14110570500@0436;jacar:C14110570600@0456 |
| 30 | S11 | notes | Key 'held' example: prepared, good obs and artillery; ended … (kept) | + 5 Div combat report (ends 25 Dec): J air estimate on 25 Dec of the enemy moving to Kampar: 40-50 lorries, 10-15[?] towed guns, 30-40 cars, S-bound trains frequent (jacar:C14110570600@0458); 5 Div losses 9-25 Dec 205 dead, 374 wounded, 2 missing, divisional units only (jacar:C14110571000@0471), i.e. the J state before Kampar | jacar:C14110570600@0458;jacar:C14110571000@0471 |
| 31 | S03 | sources | kirby1:3653-3674;kirby1:3658;kirby1:3759;jm54:466-… (kept) | + jacar:C14110570200@0283-0284;jacar:C14110570200@0284;jacar:C14110570200@0286;jacar:C14110570200@0291;jacar:C14110570200@0285-0286 | |
| 32 | S04 | sources | kirby1:3640-3660;kirby1:3685-3760;kirby1:3767;jm54… (kept) | + jacar:C14110570200@0295;jacar:C14110762400@1005;jacar:C14110570200@0299;jacar:C14110570200@0301;jacar:C14110570200@0294;jacar:C14110570200@0300 | |
| 33 | S05 | sources | kirby1:3322-3342;kirby1:3347;wig08:357;prasad:3198… (kept) | + jacar:C14110570200@0291;jacar:C14110570200@0296;jacar:C14110570200@0301 | |
| 34 | S06 | sources | kirby1:3827-3845;prasad:3448;jawiki:J_KAWAMURA@194… (kept) | + jacar:C14110570300@0320;jacar:C14110570200@0305;jacar:C14110570200@0303-0304;jacar:C14110570300@0336;jacar:C14110570900@0468;jacar:C14110570300@0322 | |
| 35 | S07 | sources | kirby1:3845-3878;prasad:3449-3470;prasad:3597;pras… (kept) | + jacar:C14110570300@0328;jacar:C14110570300@0330;jacar:C14110570300@0335;jacar:C14110570300@0338;jacar:C14110570300@0344;jacar:C14110570300@0332-0335;jacar:C14110570300@0336;jacar:C14110571000@0475;jacar:C14110570300@0329;jacar:C14110570300@0342;jacar:C14110570300@0346 | |
| 36 | S08 | sources | kirby1:4080-4086;kirby1:4152-4160;jacar:C141105687… (kept) | + jacar:C14110570400@0395;jacar:C14110570500@0411-0412;jacar:C14110570500@0413;jacar:C14110570400@0363-0364;jacar:C14110570800@0462;jacar:C14110570500@0428;jacar:C14110570400@0363;jacar:C14110570400@0375;jacar:C14110570500@0412;kirby1:4156 | |
| 37 | S09 | sources | kirby1:4260-4278;jawiki:J_4GDS@1941-12-29… (kept) | + jacar:C14110570500@0436;jacar:C14110570600@0456 | |
| 38 | S11 | sources | kirby1:4308-4360;jm54:761-773;wig10:417-461;jawiki… (kept) | + jacar:C14110570600@0458;jacar:C14110571000@0471 | |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes show both values in full.

## 1a. New stands

Both are complete rows (all key fields), built on Kirby, Wigmore and Prasad for the British side and on this report for the Japanese side.
Full text is in `stands.csv`.

| field | S55 Laycol at Ban Sadao | S56 Titi Karangan |
|---|---|---|
| proposal | S03a (also `div5_cr_landing` notes, deferred to this pass) | S07a ("Ke Karangan[?] bridge") |
| axis / place | trunk; Ban Sadao, Thailand, ~10 mi N of the frontier on the Singora road, position N of the village (6.64, 100.42, gazetteer `ban_sadao`) | kroh; Titi Karangan bridge on the Kuala Ketil - Kulim road (5.52, 100.63, gazetteer `titi_karangan`) |
| start / end / h | 1941-12-08T21:00 / 1941-12-09T01:30 / 4 (4.5 rounded half-even) | 1941-12-17T10:00 / 1941-12-17T12:00 / 2 |
| start basis | Kirby and Wigmore ~21:00 (kirby1:3345-3350; wig08:81); Prasad ~21:15, Maltby and J 21:30 in `alt_ja` | J in contact "by 10 a.m." (kirby1:4072) |
| end basis | Laycol back across the frontier through Bt Kayu Hitam 01:30 (prasad:2986-2987); the hour it left the Sadao position is not stated, so the duration is an upper bound (in `notes`) | withdrew 12:00 (prasad:3674); permission at 11:30 (kirby1:4073); orders to hold until noon (prasad:3659) |
| def_units | C_LAYCOL;C_1_8PJB;C_17FDCOY (2 coys + carrier pl 1/8 Punjab, 1 AT section, 2 secs 17 Fd Coy; kirby1:3347, prasad:2972, wig08:76) | C_12BDE;C_2ASH |
| def_men | 300-400, an estimate (no strength stated); J ~200 | 600-800: establishment less the coy detached to the Grik road (kirby1:4152); J ~500 |
| att_units / men | J_SAEKI;J_5RECON, 354 (5 Recon less 3 Coy embarked, jacar:C14110568700@0093) - 581 (Saeki Det 11-12 Dec, jacar:C14110762700@1017) | J_11INF, 870 (one battalion; the text names the I Bn of 11i, jacar:C14110570400@0362) |
| tanks / guns | C: tanks leading, 2-3 knocked out (wig08:82; prasad:2979); J: light armoured car coy leading (jacar:C14110570200@0261); AT section 273 Bty (Kirby) / 272 Bty (Prasad) | none stated |
| prep / state / flank / night | hasty / fresh / infiltration (J infantry dismounted and enveloped) / y | hasty / fresh (not in contact before, kirby1:4068) / none / n |
| demolition | 2 bridges blown and a third partly as Laycol withdrew (wig08:83; prasad:2987); J: bridge 3 km S of Sadao "the first bridge demolition" (jacar:C14110570200@0262) | J: bridge seized 13:15 (14:45 T) and guarded (jacar:C14110570400@0363); Merbau Pulas bridge blown 06:00 (prasad:3662) |
| outcome | `withdrew_ordered`: under orders to delay and "not to become inextricably involved" (prasad:2972), it withdrew when enveloped. End cause: forced | `withdrew_ordered`: permission to withdraw at 11:30, as Stewart was about to counter-attack (kirby1:4073). End cause: by plan |
| losses | C: 2 carriers (prasad:2986), J captured 1 light armoured car; J: 2-3 tanks claimed by C, none recorded by J | not stated on either side |
| conf | m (four sources agree on the main facts, but the end time is not the departure from the position) | h (Kirby and Prasad agree; J agrees on the sequence) |

- **Date of S55.** The Kirby extraction record dates the Sadao fight to the 9th, from an OCR "gth". Prasad has the column across the frontier at 17:30 8 Dec,
  Maltby has contact at 21:30 on the 8th, and J has 23:00 T on the 8th. The row uses 8 Dec and says so in `notes`.
- **Identification of S56.** J 「ケ・カランガン」 [?] is on Watanabe's route Kuala Ketil - Kulim (frame 0360), "pursuing the retreating
  enemy" 1 h 15 min after the Argylls left. That fits Titi Karangan (Kirby's "Titi Karangan—Selama road", kirby1:4062), the only
  Karangan on that road.
- `end_cause` (STANDS.md): S55 is added to "forced" and S56 to "by plan".

## 2. Conflicts recorded in `alt_ja`

| stand | existing value (kept) | Japanese value | note |
|---|---|---|---|
| S03 | Kirby: infantry attack on the Changlun position 08:00 | Okabe (41i) attack began ~09:30 (11:00 T); 1 km S of Changlun ~12:30 (jacar:C14110570200@0283-0284) | Prasad also has ~08:00. The J time may be the main attack after the probe |
| S04 | 25th Army study: II/41 attack 12:20[?] T | 13:20 T = 11:50 Malaya, clear (jacar:C14110570200@0295) | J against J: `outcome_note` now has 11:50 (section 3, item 3) |
| S04 | end: J 16:00 (study, *Senshi Sosho*) vs Kirby midnight | shelling slackened 15:30; sketch withdrawal ~17:30 (19:00[?] T); J S of Jitra 20:20 | a third J version of the end; `end` kept at 00:00 13 Dec |
| S05 | end 12:00 12 Dec (Kirby, disengaged in the afternoon) | main position broken 08:30 (10:00 T); enemy ~1,000 in several lines | agrees with Wigmore's artillery-supported attack at 08:30; the break is ~3.5 h before the end |
| S06 | start 09:00 | motorcycle platoon at the road bridge ~08:40 (10:10[?] T); 1 coy with HMG/LMG; POWs ~2 brigades (4,800) | start kept (the time is a [?] reading) |
| S07 | start 14:00 (tanks checked); break 01:30 15 Dec (Kirby/Prasad) | first contact ~14:30 (16:00 T); break-in 09:30 15 Dec (11:00 T; sketch 10:30) | J does not describe a night break. These may be two phases (section 3, item 4) |
| S08 | rafts down the Perak to Kota Tampan (kirby1:4156) | flank move overland through the rubber; enemy ~1,000 + ~30 tanks[?]/armoured cars | the 27th Bridging Materiel Coy (100 boats) was with Ando (S08 `notes`, v0.25), so rafts are plausible. J records only the overland move |
| S55 (new) | start 21:00 (Kirby, Wigmore) | 21:30 (23:00 T); ~200 men with 5 light armoured cars; armoured cars, not tanks, leading | Maltby also has 21:30 |
| S56 (new) | end 12:00 (Prasad) | bridge taken 13:15 (14:45 T); sketch 19:45 T [?]; enemy ~500 | J arrives after the British left. No conflict on the outcome |

## 3. Not applied / for the user

1. **Unit id: Ichikawa battalion, I/11 or III/11?** Unit ids were not changed, by instruction.
   - Question: which battalion of 11 Inf was the Ichikawa battalion/detachment?
   - Evidence:
     - `units.csv` has J_III_11 = "III/11th Battalion (Ichikawa Detachment)" (gold jm54 845), and the v0.25 landing tables say III Bn
       (less 8, 9 Coys) 472 = Ichikawa Det (jacar:C14110568700@0093).
     - This report's small glosses write "Ichikawa battalion (I/11i)" (jacar:C14110570400@0374; jacar:C14110570500@0416) and "Miyake
       battalion (III/11i)" (jacar:C14110570500@0411; jacar:C14110570500@0415). Major Miyake is CO III/11 in the main text
       (jacar:C14110570200@0283).
     - `div5_cr_central` reads II/11 (frame 0771).
     - The glosses are the transcriber's [?] readings of faint marks. An "Ichikawa Detachment" is also released back to the division
       on 9 Dec (jacar:C14110570200@0265-0266).
   - Options:
     - (a) keep J_III_11 as Ichikawa;
     - (b) re-label J_III_11 as Miyake's battalion and add an Ichikawa id for I/11 (or II/11).
   - Recommendation: **(a) for now**. Then check the 11 Inf battalion commanders in a 5 Div or 11 Inf order of battle; frame 0257-0259
     (division organisation) is the place to look. The report's main text says "III/11 Inf ... under Maj. Miyake (CO III/11)"
     independently of the glosses, which supports Miyake = III/11. That would make Ichikawa I/11 or II/11, so the current id is suspect.
   - Exact change if (b): in `units/ext_defs.py` / `units_proto.csv`, rename J_III_11's name to "III/11th Battalion (Miyake)", add
     J_I_11 (or J_II_11) "Ichikawa battalion", move the alias, and re-run `python3 units/rebuild.py`. No stand uses J_III_11 at present.
     The 8 Dec strength row (472) would need re-assigning to whichever battalion the landing table means.
2. **Masaki Detachment composition.** `units.csv` J_MASAKI says "5th Guards nucleus" (jm54:582). This report has **Guards 4th Inf Regt**, 1 field
   artillery battalion, 1 engineer company and parts of the medical and water units (jacar:C14110570400@0371).
   - Options:
     - (a) keep the note;
     - (b) change the J_MASAKI note to the report's composition.
   - Recommendation: (b), with jm54:582 kept as the alternative. Check the Guards Division records first.
   - Exact change: the J_MASAKI note in `units/ext_defs.py` → "Guards 4 Inf Regt + 1 FA bn + 1 engr coy (jacar:C14110570400@0371);
     JM-54 '5th Guards nucleus' (jm54:582); under GOC 5 Div 15/18-25 Dec". The proposed `strength_manual` annotate row for J_MASAKI was
     not written: `annotate` needs an existing timeline row, and J_MASAKI has none.
3. **S04 II/41 time.** Applied as 11:50 (13:20 T), replacing ~10:50 (12:20[?] T) in `outcome_note`, with both in `alt_ja`. If you prefer
   to keep the 25th Army study's figure in the field, the exact change is to put "~10:50 (Tokyo 12:20[?])" back in `outcome_note`.
4. **Gurun: one break or two?** J has a daylight break-in at 09:30 15 Dec, and Kirby/Prasad a 01:30 night attack (Bellers 03:00-07:00).
   - Options:
     - (a) leave `night` = y and the 01:30 break;
     - (b) treat the night attack as the penetration and the J 09:30 as the final break, with `night` still y.
   - Recommendation: (a). No change, because the "broken at night 6 of 7" headline rests on Kirby's account.
5. **New-stand candidates not added.**
   - **S03b, frontier and blown bridge S of it, 10 Dec (02:10 and 04:00-05:30).**
     - Why not: the British side is a single sentence ("one of the detachments, from 1/14th Punjab, gradually withdrew", wig08:266)
       plus Prasad's order for two 1/14 Punjab companies at Bt Kayu Hitam (prasad:2967-2968). There is no British time, strength,
       loss or end.
     - The J enemy (~200 at a road cut, then ~300 with ~6 armoured cars) does not match a two-company detachment.
     - Two actions an hour apart make it a moving delay, not a position.
     - If wanted: a row S57 "1/14 Punjab covering detachment, Bt Kayu Hitam - frontier", start 1941-12-10T02:10, end 1941-12-10T05:30,
       def C_1_14PJB 200-300 (2 coys), att J_SAEKI, outcome withdrew_ordered, conf l, citing jacar:C14110570200@0269-0270, wig08:266,
       prasad:2967-2968.
   - **S06a, Kepala Batas bridge and airfield, 03:00 13 Dec.**
     - Why not: the British side is not identifiable from the repo text. Two coys of the East Surreys went to Kepala Batas by rail on
       the 12th to guard the Sungei Kedah bridges (kirby1:3721-3722; perc:1350), but nothing places them at the position N of the
       blown bridge at 03:00.
     - It is probably the tail of the Jitra withdrawal: 2/9 GR fought out at MS 10 at 04:30 (S04 `notes`, bellers:p84).
     - Suggestion: if you want it recorded, one clause in S04 `notes`: "J: Okabe took the position N of the blown Kepala Batas bridge
       03:00 13 Dec (04:30 T) (jacar:C14110570200@0305)".
   - **S07b, Selama bridge (Krian), 20-21 Dec.**
     - Why not: the British side is identifiable. 3/16 Punjab (reduced) held the crossing and was given permission to withdraw at
       discretion; it fell back during the night (kirby1:4148-4149; prasad:3731; perc:1491-1492; wig09:297). But the times are weak:
       - J contact at 16:30 rests on an "18:00[?] T" (frame 0410).
       - The British end is "evening" (Prasad) or "during the night" (Kirby).
       - J has the enemy still there into the night and gone by the morning of the 21st, with natives' "rear elements left 05:00" [?].
     - With the end a coding (± 4-8 h) and the start a [?] reading, the duration is not usable.
     - If wanted: S57 "Selama (3/16 Punjab)", 1941-12-20T16:30 to 1941-12-20T22:00 (coding of "during the night"), def C_3_16PJB
       C_KROHCOL ~350-400 (half strength after Krohcol, kirby1:3341), att J_III_11 per units.csv (Miyake bn per the report; see
       item 1) with 4-5 enemy guns, outcome withdrew_ordered, river_or_defile "y: Krian at Selama", conf l.
6. **Strength rows for J_5FA, J_5ENGR, J_PENANGDET and J_MASAKI** (proposed as `annotate` with date 1941-12-25).
   - Why not as proposed: `build_strength.py` applies an `annotate` row only to an existing timeline row with the same unit, date and
     source prefix, and none exists for these units. The proposed 1941-12-25 rows would have printed "no row" and done nothing.
   - What was done: the five units that have a 1941-12-08 `jacar` row were annotated there (section 4). The 5 FA and 5 Engr losses
     were folded into the J_5DIV note.
   - For you: the Penang Det composition ("an infantry battalion less ~2 coys, part of the regimental heavy weapons, a div radio
     section", jacar:C14110570400@0373) conflicts with the units.csv note "III/41 Inf minus 2 coys" (jm54:553) only in the battalion
     number. The report's sketch names the Kobayashi bn (?/41i) (frame 0413). Masaki: see item 2.
7. **Table 2 petrol reading** "2,1160" cans, read as 21,160 but possibly 2,160 (jacar:C14110571000@0472; `LEDGER_NOTES.md`). Not a stands
   field. It matters for a captured-fuel rule.

## 4. `units/strength_manual.csv` and the strength timeline

Five `action=annotate` rows were written, each with src `jacar:C14110571000@0471` and date 1941-12-08. They attach Table 1 (5th Division casualties, 9-25 Dec
1941, divisional units only) to the existing 8 Dec embarkation rows (src prefix `jacar`) written in v0.25. The note in each row states the period
(9-25 Dec), so the 8 Dec date is only the anchor. No strength number changes. All figures were checked against the table in
`transcript.md`, including the column check that makes officers KIA 15, not the 14 the total seems to read.

| unit_id | appended to the 1941-12-08 row's note |
|---|---|
| J_5DIV | 188 KIA (15 offrs), 12 DOW, 5 died of disease = 205 dead; 374 wounded (27 offrs); 2 missing; of which 5 FA 9 dead / 24 wounded, 5 Engr 11 / 28; tank regiment and army troops excluded |
| J_11INF | 44 dead (4 offrs KIA), 75 wounded (5 offrs) |
| J_41INF | 56 dead (5 offrs KIA), 115 wounded (10 offrs), 1 missing |
| J_42INF | 55 dead (3 offrs KIA; incl. 4 of disease), 77 wounded (3 offrs), 1 missing |
| J_5RECON | 29 dead (3 offrs), 49 wounded (8 offrs); the Saeki Det 27 k / 83 w (jacar:C14110762700@1017) includes the attached tank coy |

**Timeline rebuild.**
- `strength_timeline.csv` was rebuilt with the exact `build_strength.py` command from the brief, over the landed batches. It stays at 359 rows.
- `diff` against the copy saved before the rebuild shows exactly 5 changed lines: the `note` of J_11INF, J_41INF, J_42INF, J_5DIV and J_5RECON
  at 1941-12-08 / `jacar:C14110568700@0089|0093|0095`, extended as above. No line was added or removed, and no number changed.
- `strength_unresolved.csv` is unchanged, and the build printed no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.25 (54 stands) | v0.26 (56 stands) |
|---|---|---|
| outcomes | held 5, withdrew 34, broken 7, cut off 5, surrendered 3 | held 5, withdrew **36**, broken 7, cut off 5, surrendered 3 |
| duration median (quartiles) | 28 h (11.75 / 28 / 51.25) | **27 h (10.25 / 27 / 49)**; unchanged without S55-S56 |
| 0-6 h bin | 6 | **8** |
| J tanks present, AT recorded | 16 stands, 9 bad outcomes | **17**, 9 (S55) |
| attacker strength known | 23 of 54 | **25 of 56** |
| `alt_ja` filled | 25/54 | 29/56 (S06, S08, S55, S56) |
| December stands | 14 | 16 |

- The two new stands are short ordered withdrawals, which pull the quartiles down slightly. No existing duration moved.
- The cross-tables move by S55 and S56 in the rows `trunk`/`kroh`, `hasty`, `fresh`, `1941-12`, `infiltration`/`none`, `night` y/n,
  and tanks yes/unknown. No broken, cut-off or surrendered count changed.
- **`STANDS.md`:**
  - version line (v0.25 → v0.26, one clause);
  - stand count 54 → 56;
  - Counts table (`withdrew_ordered` 36);
  - end-cause table (S55 forced, S56 by plan) and the rough totals (33 / 7 / 17);
  - Duration heading, quartiles and the 0-6 h bin;
  - a v0.26 column in the Headline table;
  - the December stand count.
- The fill-rate paragraph in Gaps and the Odds and Defender-state counts were not regenerated. Previous passes left them at older values too.
