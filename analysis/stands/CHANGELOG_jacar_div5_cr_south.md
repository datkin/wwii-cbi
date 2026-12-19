# Stands table: changes from the 5th Division combat report, southern Malaya (2026-12-19, stands v0.28)

Applies the proposals in `sources/jacar/div5_cr_south/STANDS_NOTES.md` (JACAR C14110572800 to C14110574000, 5th Division
『南部馬來攻略作戰戰闘詳報』, 13 Jan - 1 Feb 1942, frames 0792-1017) to `stands.csv`, and annotates the report's casualty table in
`units/strength_manual.csv`. Not committed. The pass starts from v0.27 (`CHANGELOG_jacar_div5_cr_central.md`).

**Conventions.**
- **Citation.** `jacar:<ref>@<frame>`. Every JACAR citation used in a changed field was appended to that stand's `sources`, with no
  duplicates. The S22 `alt_ja` clause also cites three `awm52-2-30` pages that were already in the row's `sources`.
- **Times.** Malaya time, with the report's Tokyo time in brackets ("T"). Malaya = Tokyo − 1:30 (`TOKYO_TIME_AUDIT.md`). No `start`,
  `end` or `duration_h` changed.
- **Japanese against Commonwealth.** Where the report differs from Kirby, Condon or the AIF diaries, the existing value stays and the J
  value goes into `alt_ja` (S22 losses, S23 and S24 end, S46 start and end, S48 causeway breaches, S51 demolition, S52 outcome, S54
  counter-attack and withdrawal).
- **Editing.** "Add" proposals were appended with "; ". Nothing was removed or rewritten in place. Three `att_units` values were extended
  (S23, S32, S33) and two empty ones filled (S48, S52). `stands.csv` was edited with the csv module (QUOTE_MINIMAL, `\n`); an
  unchanged file round-trips byte-identically (checked first). The text is ASCII ("Ando", "Omoto", "Miso", "[?]" kept from the transcript).
- **Outcome.** No proposal touched `outcome`, and none changed. One finding argues against an outcome (S52, section 3, item 1).
- **Unit ids.** No unit id was created or renamed. Ids added to stands: J_42INF (S23, S33), J_41INF (S32), J_9BDE and J_11INF (S52),
  J_5DIV, J_SUGIURA and J_21INF (S48); all exist in `units/units.csv`. The proposed **J_21BDE** exists too, but was not used: `units.csv`
  defines J_SUGIURA as "Sugiura Unit (21st Bde ...)", and S33 and S54 already use J_SUGIURA, so adding both would count 21 Bde twice.
- **Evidence.** Every number applied was checked in `transcript.md` at the cited frame: 0828, 0835-0837, 0843 (S22, S23), 0846, 0848,
  0860, 0863-0866, 0883 (S24), 0887, 0892-0893 (S51), 0880, 0889-0891, 0906, 0908, 0911, 0917-0918, 0926, 0932, 0940 (S52, S46),
  0930-0931, 0943-0944 (S46), 0949, 0954-0962, 0963, 0966-0968 (S32, S33), 0967-0985 (S54), 0987-0993, 1003 (S48), 1013, 1016 (strength).
  The Table 1 row and column sums were recomputed (353 dead, 550 wounded, 1 missing; every unit column adds up).

**Options chosen.**
- **Corrections to the proposal text, from the transcript.**
  - S23: the dusk attack, Gemas entered 22:00 T and the wading of the river 09:00 T 16 Jan are all at frame 0843 (0842 is the 15 Jan
    sketch). The Hanawa advance party's composition is in the Order 34 annex (0828), not 0836-0837 (which say only that it arrived and joined).
  - S24: the Batu Anam break-in was 23:30 T 18 Jan = 22:00 Malaya, as proposed; "took a corner of the position" is the transcript's wording.
  - S52: the Paloh envelopment (22:00-22:30 T) is at frame 0908, not 0907. **`att_units` J_9BDE;J_11INF, not J_9BDE;J_41INF**: Order
    [?]0 of 20 Jan made the Watanabe echelon (11 Inf) the Kawamura echelon (0880), and that is the force sent down the railway (0889-0891);
    the Okabe echelon (41 Inf) followed the Mukaida echelon by road and joined Kawamura only at Kluang late on 26 Jan (0932, 0940).
    The proposal's "Kawamura force, Okabe echelon" conflates the two.
  - S46: the MS 60 bridge (~50 m, 3 km N of Ayer Hitam) was bridged at 17:00 T and a *different* bridge 2 km E of Ayer Hitam at 21:30 T
    (0943); the text credits No. 2 Engineer Group, the sketch 15PS (15 Ind Engr), so both are stated. The MS 60 bridge is the Sembrong
    bridge (2/12 Fd Coy's 60.3 m), so the J repair came ~18.5 h after the blow.
  - S33: the Miso[?] Bn's strongpoint (18:30 T) is at frame 0962, not 0959-0960; the sketch (0966) identifies the battalion as II/11.
  - S32: the junction is "2 km NW" of Layang Layang in the narrative (0954) and "3 km NW" in the order (0955); both cited as "2-3 km".
- **Added beyond the proposal, from the same frames.**
  - S22 `demolition`: No. 2 Engineer Group repaired the Gemencheh bridge "before dawn" 15 Jan (0835); this bears directly on the row's
    existing ~6 h vs <17 h repair question.
  - S51 `alt_ja`: the proposal judged 0887 "too vague". Frames 0892-0893 add that a battalion took the enemy position near **MS 102 at
    dusk** on 21 Jan and **cut the demolition fuses in two places** at the bridge E of it. S51 is a dusk ambush ~5 mi N of Labis (Labis ~MS
    96-97) whose culvert demolition failed (Condon), so the two are probably one event; recorded with conf m.
  - S52 `alt_ja`: the 24 Jan J advance through Chamek and Niyor (0911, 0918); see section 3, item 1.
  - S33 `alt_ja`: the J night attack on Hill 172 at 00:00 T 29 Jan (0967), after the 27 Bde withdrawal.
- **S22/S23 losses.** The Mukaida Det figure went into S22 `j_losses` (appended, not "first") and S22 `alt_ja`, with a pointer from S23
  `notes`, as proposed.
- **S24 2/4 A-Tk Regt.** Put in `notes` only; C_4ATKAUS was not added to `def_units` (section 3, item 3).
- **S48 `att_units`.** A zero-contact stand: the field now names the force that followed (Harada/21 Inf under Sugiura on the trunk road).
  Kawamura (J_9BDE) on the railway is in `notes`, not in the field.

**Totals.**
- **Field changes:** 37, in 10 existing stands (S22, S23, S24, S32, S33, S46, S48, S51, S52, S54). 27 are content changes and 10 are
  `sources` additions. Of the content changes, 3 extend a value (`att_units` of S23, S32, S33), 9 fill an empty field (7 `alt_ja`, S48 and
  S52 `att_units`), and 15 append. By field: 5 `att_units`, 10 `alt_ja` (7 new, 3 appended), 7 `notes`, 4 `demolition`, 1 `j_losses`.
- **New stands:** none. Three candidates, all declined (section 3, item 5). Next free id stays S57.
- **Unchanged:** no time, duration or outcome. No unit id missing from `units.csv` was used.
- **Conflicts:** 9 recorded in `alt_ja` (section 2).
- **Strength:** 6 `annotate` rows in `strength_manual.csv`; 0 rows added to the timeline, 6 notes extended.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S22 | j_losses | 'large numbers killed or wounded' (kirby1:5189), unquantifie… (kept) | + J (5 Div southern combat report, entry of 15 Jan): the Mukaida Det, fighting ~14 km W of Gemas since the evening of 14 Jan, had about 20 killed and about 60 wounded and sick; part of 4th Field Hospital rushed forward (jacar:C14110573300@0835); the only J figure; it covers the evening of 14 Jan to 15 Jan, i.e. this stand and the morning of S23 | jacar:C14110573300@0835 |
| 2 | S22 | demolition | bridge blown 20 min after advance guard entered; J repaired … (kept) | + J: No. 2 Engineer Group finished repairing the demolished bridge ~10 km W of Gemas before dawn 15 Jan and the Mukaida Det crossed it (jacar:C14110573300@0835), consistent with the repair before 09:30 15 Jan above | jacar:C14110573300@0835 |
| 3 | S22 | alt_ja | (empty) | j_losses: J ~20 killed + ~60 wounded and sick (Mukaida Det, evening 14 Jan - 15 Jan, incl. the morning of S23; jacar:C14110573300@0835) vs 2/30 claims of 350-400, ~600 and ~800 for the ambush (awm52-2-30:p47; awm52-2-30:p151; awm52-2-30:p77) | jacar:C14110573300@0835 |
| 4 | S23 | att_units | J_MUKAIDE;J_1TK;J_9BDE;J_11INF | J_MUKAIDE;J_1TK;J_9BDE;J_11INF;J_42INF | jacar:C14110573300@0828;jacar:C14110573300@0836-0837 |
| 5 | S23 | notes | Senshi Sosho: dusk attack broke into Gemas 20:30 15 Jan (Tok… (kept) | + J_42INF added: the Hanawa advance party (II/42 less a coy, 8/5 FA, wireless section; annex to Order 34, jacar:C14110573300@0828) reached the field and joined the Mukaida Det's attack on 15 Jan (jacar:C14110573300@0836-0837); J losses: the Mukaida Det's ~20 killed and ~60 wounded and sick from the evening of 14 Jan (jacar:C14110573300@0835) are in S22 j_losses; they are the J total for S22 + early S23 | jacar:C14110573300@0828;jacar:C14110573300@0836-0837;jacar:C14110573300@0835 |
| 6 | S23 | alt_ja | end: J 11 Inf 3 Coy has the enemy ~4 km W of Gemas at 12:55 … (kept) | + end: 5 Div southern combat report: Order 38 of 18:30 (20:00 T) 15 Jan still has the enemy 'about 4 km W of Gemas ... resisting stubbornly' (jacar:C14110573300@0837); the Mukaida Det, with the Hanawa advance party come up, broke through by a dusk attack of infantry, tanks and artillery and entered Gemas 20:30 (22:00 T) 15 Jan, and from 07:30 (09:00 T) 16 Jan waded the river S of the demolished bridge E of Gemas (jacar:C14110573300@0843); end 15:15 kept: the J break-through came after the 2/30 withdrawal (the Senshi Sosho 20:30 in notes) | jacar:C14110573300@0837;jacar:C14110573300@0843 |
| 7 | S24 | alt_ja | end: J has the withdrawal beginning in the afternoon of 18 J… (kept) | + end: 5 Div southern combat report: the Miyake[?] Bn took a corner of the enemy position NW of Batu Anam 22:00 (23:30 T) 18 Jan and attacked again 05:30 (07:00 T) 19 Jan; the Hanawa Bn (Mukaida force) took Batu Anam 09:00 (10:30 T) 19 Jan (jacar:C14110573400@0863): consistent with the withdrawal in the night 18/19 Jan (end 06:00 kept); the Hanawa Bn beat off three counter-attacks on 17 Jan (jacar:C14110573300@0848), as in the 25th Army diary above | jacar:C14110573400@0863;jacar:C14110573300@0848 |
| 8 | S24 | notes | End time approximate; withdrawal decided evening 18 Jan.; D … (kept) | + 5 Div Order of 19 Jan 11:50 (13:20 T) names the enemy at Batu Anam 'the anti-tank regiment of the 8th Australian Division' [2/4 A-Tk Regt] (jacar:C14110573400@0866); C_4ATKAUS (in S23) not added to def_units: no Commonwealth source in this row places it here (CHANGELOG_jacar_div5_cr_south.md section 3) | jacar:C14110573400@0866 |
| 9 | S24 | demolition | S. Muar rly bridge (3-span steel truss) at Londah Halt, 6 m … (kept) | + J: the demolished Gemas river bridge E of Gemas (50 m) repaired by No. 2 Engineer Group under shellfire from 16 Jan, finished 19:00 (20:30 T) 18 Jan (jacar:C14110573300@0846; jacar:C14110573300@0860); the bridge W of Buloh Kasap (~30 m long, 5 m high) found blown 19 Jan (jacar:C14110573400@0864); footbridge finished 05:00 (06:30 T), vehicle bridge 14:30 (16:00 T) 20 Jan (jacar:C14110573400@0883) | jacar:C14110573300@0846;jacar:C14110573300@0860;jacar:C14110573400@0864;jacar:C14110573400@0883 |
| 10 | S51 | alt_ja | (empty) | J (5 Div southern combat report): on 21 Jan the Saeki force (Kawamura) and the Ando force (Sugiura) passed Segamat, crossed six demolished bridges and about 10 km N of Labis met an enemy holding the railway; the Kobayashi Bn (less a coy) attacked from S of the line and the advance resumed 16:30 (18:00 T) (jacar:C14110573400@0887; several numerals uncertain); a [?] Bn (less a coy) took the enemy position near MS 102 at dusk and at the bridge E of it cut the demolition fuses in two places, preventing the blow (jacar:C14110573400@0892-0893): probably this stand's failed demolition (ambush ~5 mi N of Labis at about 17:30), conf m; J states no loss and does not describe an ambush, vs Condon's 'a goodly number' killed | jacar:C14110573400@0887;jacar:C14110573400@0892-0893 |
| 11 | S51 | notes | New in the uk_ind pass (STANDS_NOTES.md, Condon). 'Ambush th… (kept) | + att_units left blank: the J pursuers on the road on 21 Jan were the Saeki force (J_SAEKI) and the Ando force (J_42INF) (jacar:C14110573400@0887), but the battalion that took the MS 102 position is illegible (jacar:C14110573400@0892); see CHANGELOG_jacar_div5_cr_south.md section 3 | jacar:C14110573400@0887;jacar:C14110573400@0892 |
| 12 | S52 | att_units | (empty) | J_9BDE;J_11INF | jacar:C14110573400@0880;jacar:C14110573400@0889-0891;jacar:C14110573500@0926 |
| 13 | S52 | notes | New in the uk_ind pass (STANDS_NOTES.md, Condon; low priorit… (kept) | + att_units J_9BDE;J_11INF from the 5 Div southern combat report: on the railway S of Labis the Kawamura force (9 Bde HQ) had the Kawamura (ex-Watanabe) echelon, 11 Inf (jacar:C14110573400@0880; jacar:C14110573400@0889-0891), and the Omoto[?] Bn that led it was kept on task by the Watanabe force (jacar:C14110573500@0926); the Okabe echelon (41 Inf) joined Kawamura only at Kluang on 26 Jan (jacar:C14110573500@0932; jacar:C14110573500@0940), so J_41INF (proposed) was not used | jacar:C14110573400@0880;jacar:C14110573400@0889-0891;jacar:C14110573500@0926;jacar:C14110573500@0932;jacar:C14110573500@0940 |
| 14 | S52 | alt_ja | (empty) | J (5 Div southern combat report), 23 Jan: from 15:00 (16:30 T) the Kawamura head attacked about a company with mortars N of Paloh (jacar:C14110573400@0906); the Kobayashi column beat ~100 enemy 5 km W of Paloh 15:30 (17:00 T) (jacar:C14110573500@0917); 20:30-21:00 (22:00-22:30 T) a joint attack cut the retreat of the enemy at Paloh, who had armoured cars, and 'destroyed' him (jacar:C14110573400@0908); 24 Jan: the Omoto[?] Bn entered Chamek 09:30 (11:00 T) and took Niyor 15:00 (16:30 T) (jacar:C14110573400@0911; jacar:C14110573500@0918), i.e. J passed S of Paloh on this stand's day and records no check there, vs outcome 'held' (Condon; outcome kept, CHANGELOG_jacar_div5_cr_south.md section 3) | jacar:C14110573400@0906;jacar:C14110573500@0917;jacar:C14110573400@0908;jacar:C14110573400@0911;jacar:C14110573500@0918 |
| 15 | S46 | alt_ja | (empty) | start: J (5 Div southern combat report) 24 Jan: the Sasaki Bn attacked an enemy with 3 mortars on the hills SE of MS 63 at 13:00 (14:30 T) and took Hill 170; at the same time it was counter-attacked by 12-13 'tanks' [probably carriers or armoured cars], beat them off and captured two, then took Hill 233 S of MS 61 at dusk (jacar:C14110573500@0917-0918), the day before this stand's start (08:00 25 Jan, kept); end: the Harada force's night attack from 01:30 (03:00 T) 26 Jan took Ayer Hitam 04:00 (05:30 T) (jacar:C14110573500@0930; Order 346: 04:20, 05:50 T, jacar:C14110573500@0931), about 7 h after the Sembrong bridge was blown (end 21:00 kept): it fell on an empty or rearguard position | jacar:C14110573500@0917-0918;jacar:C14110573500@0930;jacar:C14110573500@0931 |
| 16 | S46 | demolition | Sembrong bridge demolished 21:00 after last troops (wig13:39… (kept) | + J: the demolished bridge 3 km N of Ayer Hitam (MS 60, ~50 m; the Sembrong bridge) bridged by No. 2 Engineer Group 15:30 (17:00 T) 26 Jan (sketch: 15 Ind Engr Regt), ~18.5 h after the blow and ~11.5 h after J took Ayer Hitam; one company bridged the demolished bridge 2 km E of Ayer Hitam 20:00 (21:30 T) (jacar:C14110573500@0943-0944) | jacar:C14110573500@0943-0944 |
| 17 | S33 | att_units | J_5DIV;J_SUGIURA | J_5DIV;J_SUGIURA;J_42INF | jacar:C14110573500@0949;jacar:C14110573500@0958 |
| 18 | S33 | notes | D Coy 2/29 with 2/26 near Rengam, 25-27 Jan; 'strong enemy a… (kept) | + J_42INF added: the Ando force (42 Inf; Hanawa and Kobayashi Bns) led the Sugiura force at Simpang Renggam and MS 42-40 (jacar:C14110573500@0949; jacar:C14110573500@0958); J_21BDE (proposed) not added: J_SUGIURA is 21 Bde HQ + units in units.csv | jacar:C14110573500@0949;jacar:C14110573500@0958 |
| 19 | S33 | alt_ja | start: J Sugiura unit (21 Bde), under attack at milestone 49… (kept) | + 5 Div southern combat report: the Hanawa Bn attacked Simpang Renggam 14:30 (16:00 T) 27 Jan, enemy ~500 with 6 guns and ~10 mortars 'skilfully using the rubber in several lines', all taken by 20:00 (21:30 T) (jacar:C14110573500@0949), as in the 25th Army summary above; 28 Jan: the Ando force attacked three lines between MS 42 and 40 from 09:30 (11:00 T), six heavy mortars on the heights E of MS 40 (jacar:C14110573500@0958-0959); the Kobayashi Bn took Hill 148 NE of MS 42 16:10 (17:40 T) (jacar:C14110573500@0960); the Miso[?] Bn (II/11, under Sugiura) held the enemy's right-flank strongpoint by 17:00 (18:30 T) (jacar:C14110573500@0962; sketch jacar:C14110573600@0966); a Sugiura night attack 'beat the enemy' on Hill 172 NE of MS 41 at 22:30 (00:00 T 29 Jan) (jacar:C14110573600@0967), after the 27 Bde withdrawal of 19:00-19:45 (end 21:00 kept) | jacar:C14110573500@0949;jacar:C14110573500@0958-0959;jacar:C14110573500@0960;jacar:C14110573500@0962;jacar:C14110573600@0966;jacar:C14110573600@0967 |
| 20 | S32 | att_units | J_5DIV;J_9BDE | J_5DIV;J_9BDE;J_41INF | jacar:C14110573500@0940;jacar:C14110573500@0962;jacar:C14110573600@0968 |
| 21 | S32 | notes | Failure of lateral coordination along railway; railway axis … (kept) | + J_41INF added: the Okabe force (41 Inf; Miyamoto and Tomono[?] Bns) was under Kawamura on the railway from 26 Jan (jacar:C14110573500@0940; jacar:C14110573500@0962; jacar:C14110573600@0968); J_11INF not added for the Omoto[?] Bn, whose regiment is not settled (11 Inf in the north report, II/41 in the central report) | jacar:C14110573500@0940;jacar:C14110573500@0962;jacar:C14110573600@0968 |
| 22 | S32 | alt_ja | (empty) | J (5 Div southern combat report): the Kawamura force's Omoto[?] Bn reached the junction 2-3 km NW of Layang Layang 03:30 (05:00 T) 28 Jan (jacar:C14110573500@0954-0955) and faced the enemy across the Sayong near railway MS 439[?] ~10:00 (11:30 T) (jacar:C14110573500@0959); the Miyamoto Bn (Okabe force) with part of the Omoto[?] Bn attacked ~500 enemy with 2 field guns and 4 mortars dug in S of railway MS 43[4?] at 15:30 (17:00 T) and routed them by ~16:30 (18:00 T) 28 Jan (jacar:C14110573500@0962; jacar:C14110573600@0963); 29 Jan the Tomono[?] Bn, head of the Okabe force, before evening struck in flank 400-500 enemy withdrawing along the railway N of Sedenak and scattered them (jacar:C14110573600@0968); the J picture fits 22 Ind Bde at Layang Layang station on the 28th and its withdrawal along the line | jacar:C14110573500@0954-0955;jacar:C14110573500@0959;jacar:C14110573500@0962;jacar:C14110573600@0963;jacar:C14110573600@0968 |
| 23 | S54 | alt_ja | (empty) | J (5 Div southern combat report): the Miyamoto Bn (Harada force) passed MS 31 07:10 (08:40 T) 29 Jan and from 10:30 (12:00 T) attacked enemy dug in in the rubber SE of MS 30; when it took the first line at 11:20 (12:50 T) about 1,000 enemy counter-attacked from S of the road and were beaten off (jacar:C14110573600@0967), vs the 2/26 log's ~1 bn forming up at 15:00 and D Coy's counter-attack at 15:00; the enemy second line ran to MS 29, with guns near MS 26 (4) and ~2 km NW of Sedenak (~4) and mortars near MS 28 (4) (jacar:C14110573600@0971); the J guns opened 22:00-22:10 (23:30-23:40 T) and the enemy artillery 'fell completely silent' (jacar:C14110573600@0973); the enemy at MS 29 withdrew at 22:30 (midnight T) 29/30 Jan under the fire of the field-gun and medium battalions (jacar:C14110573600@0977; jacar:C14110573600@0984), vs the 2/26 withdrawal from 19:15 (end kept) and the 2/15 Fd Regt's covering fire until 22:00 (notes) | jacar:C14110573600@0967;jacar:C14110573600@0971;jacar:C14110573600@0973;jacar:C14110573600@0977;jacar:C14110573600@0984 |
| 24 | S54 | demolition | 2/12 Fd Coy (Jan-Feb a fair copy made in captivity from surv… (kept) | + J: five demolished road bridges between MS 36 and 34 and two between MS 34 and 31 (jacar:C14110573600@0968); road repaired as far as MS 33 by 02:30 (04:00 T) 30 Jan, three road demolitions between MS 31 and 27 (jacar:C14110573600@0978); No. 2 Engineer Group took on six between MS 31 and 25 on 30 Jan (jacar:C14110573600@0985) | jacar:C14110573600@0968;jacar:C14110573600@0978;jacar:C14110573600@0985 |
| 25 | S48 | att_units | (empty) | J_5DIV;J_SUGIURA;J_21INF | jacar:C14110573600@0987;jacar:C14110573600@0993 |
| 26 | S48 | notes | Zero-contact control case (planned withdrawal unmolested). R… (kept) | + att_units J_5DIV;J_SUGIURA;J_21INF from the 5 Div southern combat report: the Harada force (21 Inf) of the Sugiura force led on the trunk road (jacar:C14110573600@0987; jacar:C14110573600@0993); Kawamura (J_9BDE) followed the railway to E of Kulai (jacar:C14110573600@0987) and was not added; J_21BDE (proposed) = J_SUGIURA in units.csv | jacar:C14110573600@0987;jacar:C14110573600@0993 |
| 27 | S48 | alt_ja | (empty) | J (5 Div southern combat report): Harada's front entered Kulai 02:10 (03:40 T) 31 Jan and went on to MS 19, no enemy there (jacar:C14110573600@0987); the division learned at 09:35 (11:05 T) that the causeway was already demolished, aircraft reporting it blown [in two places?] (jacar:C14110573600@0989), 'in two places' in the after-action summary (jacar:C14110573700@1003), vs Kirby's single 60-yard gap; Harada met no resistance and occupied the heights 4 km NW of Johore Bahru 15:25 (16:55 T) (jacar:C14110573600@0993); J agrees there was no contact | jacar:C14110573600@0987;jacar:C14110573600@0989;jacar:C14110573700@1003;jacar:C14110573600@0993 |
| 28 | S22 | sources | kirby1:5179-5190;wig11:370-381;wig11:446-506;wig11:522;jm54:… (kept) | + jacar:C14110573300@0835 |  |
| 29 | S23 | sources | kirby1:5191-5198;wig11:520-651;jm54:953-954;jawiki:J_5DIV@19… (kept) | + jacar:C14110573300@0828;jacar:C14110573300@0836-0837;jacar:C14110573300@0835;jacar:C14110573300@0837;jacar:C14110573300@0843 |  |
| 30 | S24 | sources | kirby1:5194-5196;kirby1:5288-5289;jacar:C14110584700@1440-14… (kept) | + jacar:C14110573400@0863;jacar:C14110573300@0848;jacar:C14110573400@0866;jacar:C14110573300@0846;jacar:C14110573300@0860;jacar:C14110573400@0864;jacar:C14110573400@0883 |  |
| 31 | S51 | sources | condon:p375-376;awm52-2-12fdcoy:p32;awm52-2-12fdcoy:p9-10 (kept) | + jacar:C14110573400@0887;jacar:C14110573400@0892-0893;jacar:C14110573400@0892 |  |
| 32 | S52 | sources | condon:p376-377 (kept) | + jacar:C14110573400@0880;jacar:C14110573400@0889-0891;jacar:C14110573500@0926;jacar:C14110573500@0932;jacar:C14110573500@0940;jacar:C14110573400@0906;jacar:C14110573500@0917;jacar:C14110573400@0908;jacar:C14110573400@0911;jacar:C14110573500@0918 |  |
| 33 | S46 | sources | wig13:322-395;kirby1:5608;prasad:5298;awm52-2-30:p14;awm52-2… (kept) | + jacar:C14110573500@0917-0918;jacar:C14110573500@0930;jacar:C14110573500@0931;jacar:C14110573500@0943-0944 |  |
| 34 | S33 | sources | kirby1:5733-5781;awm52-2-29:p131;awm52-2-30:p17-18;awm52-2-3… (kept) | + jacar:C14110573500@0949;jacar:C14110573500@0958;jacar:C14110573500@0958-0959;jacar:C14110573500@0960;jacar:C14110573500@0962;jacar:C14110573600@0966;jacar:C14110573600@0967 |  |
| 35 | S32 | sources | kirby1:5714-5792;perc:2671;prasad:5531;condon:p377;condon:p3… (kept) | + jacar:C14110573500@0940;jacar:C14110573500@0962;jacar:C14110573600@0968;jacar:C14110573500@0954-0955;jacar:C14110573500@0959;jacar:C14110573600@0963 |  |
| 36 | S54 | sources | awm52-2-26:p141-142;awm52-2-26:p153-155;awm52-2-26:p158;kirb… (kept) | + jacar:C14110573600@0967;jacar:C14110573600@0971;jacar:C14110573600@0973;jacar:C14110573600@0977;jacar:C14110573600@0984;jacar:C14110573600@0968;jacar:C14110573600@0978;jacar:C14110573600@0985 |  |
| 37 | S48 | sources | kirby1:5811-5845;awm52-2-26:p143-144;awm52-2-30:p19-20;awm52… (kept) | + jacar:C14110573600@0987;jacar:C14110573600@0993;jacar:C14110573600@0989;jacar:C14110573700@1003 |  |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes show both values in full.
The full text is in `stands.csv`.

## 2. Conflicts recorded in `alt_ja`

| stand | existing value (kept) | Japanese value | note |
|---|---|---|---|
| S22 | `j_losses`: 2/30 claims 350-400 / ~600 / ~800 for the ambush | Mukaida Det ~20 killed, ~60 wounded and sick, evening 14 Jan to 15 Jan (jacar:C14110573300@0835) | the J figure is for S22 and the morning of S23 together; an order of magnitude below the claims |
| S23 | `end` 15:15 15 Jan (2/30 log: contact broken) | enemy still "4 km W of Gemas, resisting stubbornly" at 20:00 T; dusk attack, Gemas entered 20:30 (22:00 T) (jacar:C14110573300@0837; jacar:C14110573300@0843) | J learns of the withdrawal when it moves in; as in the existing 11 Inf 3 Coy clause |
| S24 | `end` 06:00 19 Jan (2/26 log) | break-in NW of Batu Anam 22:00 18 Jan; Batu Anam taken 09:00 19 Jan (jacar:C14110573400@0863) | consistent: a night withdrawal, J in by morning |
| S46 | `start` 08:00 25 Jan (first patrol contact) | Sasaki Bn fight SE of MS 63 - Hill 233, 13:00 to dusk 24 Jan, 12-13 "tanks" beaten off, 2 captured (jacar:C14110573500@0917-0918) | a covering-force action the day before; the "tanks" are probably 2 Loyals carriers (not checked) |
| S46 | `end` 21:00 25 Jan (Sembrong blown) | Ayer Hitam taken by night attack 04:00 (05:30 T) 26 Jan; order says 04:20 (jacar:C14110573500@0930-0931) | the J attack fell on an empty position, ~7 h later |
| S48 | causeway: "60-yard water gap" (Kirby) | aircraft report two breaches (jacar:C14110573600@0989; jacar:C14110573700@1003) | Kirby's gap and the J "two places" may both be true (two cuts, one wide) |
| S51 | `demolition`: culvert demolition failed (Condon); `j_losses` "a goodly number" | the fuses of the bridge E of the MS 102 position cut in two places at dusk; no J loss stated, no ambush described (jacar:C14110573400@0892-0893) | probably the same demolition; conf m |
| S52 | `outcome` held (Condon: the J contained and withdrew under shelling, 24 Jan) | the Kawamura force passed S of Paloh on 24 Jan: Chamek 09:30, Niyor 15:00 (jacar:C14110573400@0911; jacar:C14110573500@0918) | section 3, item 1 |
| S54 | `end` 19:15 (2/26 withdrawal began); 2/26 log: ~1 bn forming up at 15:00 | ~1,000 counter-attacked at 11:20 (12:50 T); the enemy at MS 29 withdrew at 22:30 (midnight T) (jacar:C14110573600@0967; jacar:C14110573600@0977) | J learns of the withdrawal 3 h late; the 2/15 Fd Regt covering fire went on to 22:00 |

## 3. Not applied / for the user

1. **S52 Paloh: `held` against the Japanese record.**
   - Question: S52 (Condon) has 2/12 FF and three Garhwali coys on the railway S of Paloh on 24 Jan, counter-attacking towards Paloh and
     then containing the J by fire until shelling made them withdraw (`held`). The 5 Div report has the enemy at Paloh cut off and destroyed
     on the night of 23 Jan (20:30-21:00, frame 0908), and its leading Omoto[?] Bn entering Chamek at 09:30 and taking Niyor at 15:00 on the
     24th (0911, 0918), i.e. through and beyond the S52 position on the same day, with no check recorded.
   - Options:
     - (a) keep `held` (Condon) with the J account in `alt_ja` (done);
     - (b) change `outcome` to `withdrew_ordered` and `end` to ~15:00 24 Jan (Niyor), duration 10 → 7 h.
   - Recommendation: (a) until 22 Ind Bde's own account (Kirby, Prasad on 9 Ind Div 23-24 Jan) is checked. Condon's position may lie off the
     railway the J used (the J went partly by a motor road W of the line, 0912), so both accounts can be true. If (b): `held` 5 → 4,
     `withdrew_ordered` 36 → 37.
   - Exact change if (b): S52 `outcome` held → withdrew_ordered; `end` 1942-01-24T18:00 → 1942-01-24T15:00; `duration_h` 10 → 7;
     `outcome_note` + "J (5 Div combat report) passed Chamek 09:30 and Niyor 15:00 (jacar:C14110573400@0911; jacar:C14110573500@0918)".
2. **S51 `att_units`.** The J pursuers on the road on 21 Jan were the Saeki force (5 Recon, with the Miyake[?] Bn, a medium tank coy and a
   mountain battery since 19 Jan; 0862) and the Ando force (42 Inf), and the Kobayashi Bn (Ando force) attacked from S of the railway (0887).
   The battalion that took the MS 102 position is illegible (0892).
   - Options: (a) leave blank (done); (b) `att_units` J_SAEKI;J_42INF.
   - Recommendation: (b) if you accept the MS 102 match (S51 `alt_ja`); with it, `att_tanks` 0 should become "unknown (a medium tank coy
     with the Saeki force, 0862)". Not done because the match is conf m.
3. **S24 `def_units`: C_4ATKAUS.** J Order of 19 Jan names the defenders at Batu Anam "the anti-tank regiment of the 8th Australian Division"
   (0866). C_4ATKAUS is in S23 (No.1 Sec 13 Bty / L Tp 16 Bty), but nothing in S24's Commonwealth sources places 2/4 A-Tk guns at Batu Anam
   (the 2/26, 2/30, 27 Bde and 2/15 Fd entries do not mention them). The J identification may rest on S23 prisoners or equipment.
   Recommendation: do not add until the 2/4 A-Tk Regt diary (`awm52:4/4/4/12`) is read for 16-19 Jan. Exact change if confirmed:
   S24 `def_units` + `;C_4ATKAUS`, and the 2/4 A-Tk page to `sources`.
4. **Ambiguous battalion identities (not applied).**
   - The **Omoto[?] Bn** is 11 Inf in the north report (S06), II/41 in the central report (S10, frame 0557), and here led the Kawamura
     (ex-Watanabe, 11 Inf) echelon and was "kept on task by the Watanabe force" (0926), which points to 11 Inf. J_11INF was therefore used in
     S52 but not added to S32.
   - The **Miyamoto Bn** is "Okabe force" (41 Inf) on 28 Jan (0962) and "Harada force" (21 Inf) on 29 Jan (0967). So J_21INF was not added
     to S54, though the Harada force (21 Inf) made the 29 Jan attack. Exact change if you take the 29 Jan reading: S54 `att_units` +
     `;J_21INF`, citing jacar:C14110573600@0967.
   - **Kobayashi Bn**: II/42 in this item's README, III/42 in the central pass. Not used as a unit id.
5. **New-stand candidates not added.** Next free id stays S57.
   - **Buloh Kasap - Segamat river, 19-21 Jan.** J: rear position with ~2 batteries W of Segamat and several mortars, bridge ~30 m blown,
     held until the pre-dawn withdrawal 21 Jan (0864, 0887). The Commonwealth defender (9 Ind Div / 8 Ind Bde rearguard or 27 Bde's
     covering troops) and its strength are not in the repo's text, and the span overlaps S24's withdrawal. The proposal itself asks for a
     check against the 27 Bde and 2/29 diaries first. If wanted: S57 "Buloh Kasap - Segamat river rearguard", 1942-01-19T10:30 (J at
     Buloh Kasap about noon T) to 1942-01-21T05:00 (before dawn), def unknown, att J_SAEKI;J_42INF;J_9BDE, outcome withdrew_ordered, conf l.
   - **MS 86 - MS 76 N of Labis, 22-23 Jan.** J: first position taken 20:30 T 22 Jan, second before dawn 23 Jan, a line at MS 76 broken by
     the Watanabe Bn's night attack just after sunset 23 Jan; ~8 guns; two bridges blown near MS 81 (0896, 0898, 0903, 0905-0907). The
     defender is not identified in the report or in the repo (9 Ind Div rearguard, probably 8 Ind Bde). Not added: no def_units or strength.
   - **Kluang, 25 Jan.** J: a dozen-odd guns at Kluang (0922); a counter-attack on the Omoto[?] Bn repulsed 12:00 (13:30 T) (0926); the
     Watanabe force took the airfield and then Kluang at 21:45 (23:15 T) (0926, 0937). Defender (9 Ind Div HQ area, 22 Ind Bde's rear,
     5/11 Sikh?) and strength not in the repo. Not added. If wanted later: att J_9BDE;J_11INF, axis kluang.
6. **Captures and tank losses.** Table 2 (1014) lists 14 "tanks/carriers" captured 13 Jan - 1 Feb, probably Bren carriers; Table 4 (1016) 2
   medium and 2 light tanks lost by the division and its attached units. Whole-period figures, not put into any stand; the tank loss is in
   the J_1TK note (section 4). Against S23's 6 tanks claimed (2/30) this is low, but disabled-and-recovered tanks are probably not counted.
7. **S23 / S24 outcome.** Nothing in the report argues for a change; none made.

## 4. `units/strength_manual.csv` and the strength timeline

The report has no strength return for the period (`strength.csv` is header-only). The proposal gave nine rows with `action=add`, blank
`men` and kind `after_loss`. They were **not** written as `add` rows: `build_strength.py` would have put them into `strength_timeline.csv`
as strength rows without a figure, dated 1 Feb, for units whose only figure is a loss. Following the north and central passes, six
`action=annotate` rows were written, dated 1941-12-08, attaching to the existing 8 Dec embarkation rows (src prefix `jacar`); each note
states its own period. All figures were checked against Table 1 (frame 1013) with the row and column sums.

| unit_id | src | appended to the 1941-12-08 row's note |
|---|---|---|
| J_5DIV | jacar:C14110574000@1013 | 13 Jan - 1 Feb: 334 KIA (19 offrs), 17 DOW, 2 disease = 353 dead; 550 wounded (31 offrs); 1 missing; of which 21 Inf 102 dead (5 offrs) / 162 wounded (11 offrs) / 1 missing; 5 FA 7 / 15; 5 Engr 2 / 4; 5 Tpt 4 / 5; Div HQ 2 / 3; 9 Bde HQ 0 / 3; 2 medium + 2 light tanks lost incl. attached (@1016); divisional units only |
| J_11INF | jacar:C14110574000@1013 | 65 dead (2 offrs KIA; 58 KIA, 5 DOW), 117 wounded (6 offrs) |
| J_41INF | jacar:C14110574000@1013 | 125 dead (7 offrs KIA; 112 KIA, 6 DOW), 131 wounded (5 offrs); the heaviest regimental loss |
| J_42INF | jacar:C14110574000@1013 | 40 dead (2 offrs KIA; 34 KIA, 3 DOW, 1 disease), 89 wounded (5 offrs) |
| J_5RECON | jacar:C14110574000@1013 | 6 dead (1 offr KIA), 14 men wounded |
| J_1TK | jacar:C14110574000@1016 | not in the casualty table (attached); 2 medium and 2 light tanks lost (all 5 Div incl. attached); Mukaida Det ~20 k, ~60 wounded and sick W of Gemas, 14-15 Jan (@0835) |

- **Not written as proposed:** J_21INF, J_5FA (no 1941-12-08 `jacar` row to attach to; folded into the J_5DIV note) and J_MUKAIDE (its only
  timeline row is an establishment row with a non-`jacar` src; the figure went to the J_1TK note and to S22 `j_losses`).
- The proposal's "315 men k" and "19 offrs" make 334 KIA; with 17 DOW and 2 of disease, 353 dead, as the table's total.

**Timeline rebuild.**
- `strength_timeline.csv` was rebuilt with the exact `build_strength.py` command from the brief, over the landed batches. It stays at 359 rows.
- `diff` against the copy saved before the rebuild shows exactly 6 changed lines: the `note` of J_11INF, J_1TK, J_41INF, J_42INF, J_5DIV
  and J_5RECON at 1941-12-08 / `jacar:C14110568700@0089|0093|0095`, extended as above. No line was added or removed, and no other column
  changed (checked field by field).
- `strength_unresolved.csv` is unchanged, and the build printed no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.27 | v0.28 |
|---|---|---|
| outcomes, durations, quartiles | held 5, withdrew 36, broken 7, cut off 5, surrendered 3; median 27 h (10.25 / 27 / 49) | unchanged |
| J tanks present (AT recorded / not) | 17 stands, 9 bad outcomes / 3 stands, 1 | unchanged (no `att_tanks` or `def_atk_guns` changed) |
| attacker strength known | 25 of 56 | unchanged |
| fill: `att_units` / `alt_ja` | 52 / 36 of 56 | **54 / 43** of 56 |

- No coded field changed, so no cross-table moved; the only output differences are the two fill rates.
- **`STANDS.md`:** title and version line (v0.27 → v0.28, one clause); a v0.28 column ("unchanged" throughout) in the Headline table; two
  rows in "Conflicts between sources" (S22 losses, S52 outcome). Other paragraphs were not regenerated (no numbers in them moved).
