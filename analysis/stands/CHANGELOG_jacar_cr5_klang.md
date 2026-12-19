# Stands table: changes from the I/4 Guards combat report No. 5, Klang (2026-12-19, stands v0.31)

Applies the proposals in `sources/jacar/cr5_klang/STANDS_NOTES.md` (JACAR C14110708500 to C14110709900, I/4th Guards Infantry combat
report No. 5, Klang, 10 - 11 Jan 1942, frames 1336-1402) to `stands.csv`, and adds the battalion's engaged strength to
`units/strength_manual.csv`. Not committed. The pass starts from v0.30 (`CHANGELOG_jacar_cr4_sungei_siput.md`).

**Conventions.** As in the cr4 pass: `jacar:<ref>@<frame>` citations, each appended to the stand's `sources` without duplicates; Malaya
time with Tokyo in brackets ("T", Malaya = Tokyo - 1:30); Commonwealth values kept and the J account in `alt_ja`; "add" = append with "; ";
csv module, byte-identical round-trip checked; ASCII only. No `start`, `end`, `duration_h` or `outcome` changed. Unit id added: J_I_4GDS
(S16; exists in `units/units.csv`). No id created.

**Evidence.** Every number was checked in `transcript.md`: 1341 (situation, demolitions, start from Selangor 23:20 T), 1346 (enemy), 1347-1349
(order 167 as quoted, crossing, road repair to Kapar), 1351 (contact 16:30 T), 1355 (3-tank counter-attack 18:00 T), 1356 (Hill 104 at dusk),
1357 (railway bridge 04:00 T), 1358-1359 and 1365-1366 (Yamaki patrol), 1360 (claims, lessons), 1368 (Table: 22 + 382 = 404; killed 1 + 7,
wounded 18; the men's cells sum to 381 against the printed 382), 1370 (captures: 4 POW, 1 tank), 1373 (commendation), 1375-1390 (detachment
orders 261-268, signed Col Kokushi), 1392-1398 (battalion orders 167, 167-2, 168).

**Options chosen.**
- **S16 `start` 12:00 kept**, as the proposal recommends. Order 167-2 puts the right pursuit unit N of Klang 'about noon' (10:30 Malaya if the
  noon is Tokyo time), but the battalion's lessons say this report misled it; the left pursuit unit met the enemy at 15:00 (16:30 T). Both in
  `alt_ja`.
- **S16 `att_units`:** J_I_4GDS added. **J_II_4GDS not added:** only 6 Coy fought on land, and the seaborne force (II/4 less 6, 7 Coys) is
  the landing already in `notes`, which did not reach this fight; the series does not add a regiment's battalion for one company (as with
  J_41INF in S37, v0.29).
- **S16 `att_men_lo/hi`** (empty) filled 404 / 2600: lo = I/4 Gds less 4 Coy engaged (Table), hi = the regiment's establishment, as for S09
  and S15. 4 Coy and 6 Coy are not in the 404.
- **S16 `demolition`** (empty) filled from the report, with the railway bridge's state marked [?] (held at 02:30, then 'repaired enough for
  bicycle units' at 11:00 T: damaged, extent not stated).
- **Correction to the proposal text.** The 4 Coy "about noon" is in battalion order 167-2 (frame 1395), and frame 1360 does not call it
  exaggerated: it says the report made the battalion push on expecting no enemy N of Klang (the rest of the lesson is on frame 1361, not held).
  Order 167 has the Selangor withdrawal at 22:00 T (20:30 Malaya) in the appendix copy (1392) and 23:00 T (21:30) in the narrative's copy (1347);
  both are in S15 `alt_ja`.
- **S15 `att_units` + J_I_4GDS: not applied.** The battalion crossed at 21:50 9 Jan without contact, after the British had left; the stand's
  attacker was the Ichikawa Det. J_4GDS (the regiment) is already listed.
- **S16 `night`** y kept (no change proposed). **Yamaki patrol** times: the citation's night 9/10 times kept, as the proposal recommends.
- **The S29/S30 note** (the commendation's seaborne block near Batu Pahat) is applied in the cr6 pass (v0.32), where the battalion's own Batu
  Pahat report gives it in full.

**Totals.**
- **Field changes:** 10 in 2 stands: S16 8 (1 `att_units` extension; 2 fills by `set`: `att_men_lo`, `att_men_hi`; 2 fills of empty text
  fields: `j_losses`, `demolition`; 2 appends: `notes`, `alt_ja`; 1 `sources`), S15 2 (`alt_ja` append, `sources`).
- **New stands:** none (the Kapar patrol action, ~40 enemy and one vehicle, too small, as the proposal says). Next free id stays S57.
- **Conflicts:** 3 recorded in `alt_ja` (section 2).
- **Strength:** 1 `add` row (J_I_4GDS 404 engaged, 10 Jan); timeline 360 → 361 rows.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S16 | att_units | J_4GDS | J_4GDS;J_I_4GDS | jacar:C14110709800@1375-1377;jacar:C14110709800@1381-1382 |
| 2 | S16 | att_men_lo | (empty) | 404 | jacar:C14110709500@1368 |
| 3 | S16 | att_men_hi | (empty) | 2600 |  |
| 4 | S16 | j_losses | (empty) | I/4 Gds (less 4 Coy) 10-11 Jan: killed 1 offr + 7, wounded 18, missing 0 = 26 of 404 engaged (combat report No. 5 table, jacar:C14110709500@1368); 4 Coy (right pursuit unit) and 6 Coy (II/4) not included | jacar:C14110709500@1368 |
| 5 | S16 | demolition | (empty) | J: bridges on the Kuala Selangor - Kapar road 'thoroughly demolished' and repaired by J engineers during the advance, 21:50 (23:20 T) 9 Jan to 13:30 (15:00 T) 10 Jan (jacar:C14110708800@1341; jacar:C14110709100@1349); the bridges from N of Kapar to Klang escaped demolition thanks to the Yamaki bicycle patrol (jacar:C14110709100@1359; jacar:C14110709400@1365-1366); the railway bridge E of Klang was held by I/4 Gds from 02:30 (04:00 T) 11 Jan and ordered repaired 'enough for bicycle units to cross' at 11:00 (12:30 T), so probably damaged [?] (jacar:C14110709100@1357; jacar:C14110709800@1388-1390); J appreciation: the enemy meant to blow the Klang River bridge on withdrawal (jacar:C14110708800@1341) | jacar:C14110708800@1341;jacar:C14110709100@1349;jacar:C14110709100@1359;jacar:C14110709400@1365-1366;jacar:C14110709100@1357;jacar:C14110709800@1388-1390 |
| 6 | S16 | notes | II/4 Gds landed near Port Swettenham afternoon 10 Jan to cut… (kept) | + att_units and att_men from the I/4 Gds combat report No. 5 (Lt-Col Oka): the Kokushi Det (4 Gds) attacked N of Klang with I/4 Gds less 4 Coy as left pursuit unit (404 engaged, jacar:C14110709500@1368), 4 Coy (MG pl attached) as right pursuit unit on the coast road and 6 Coy (II/4) in a second envelopment, while II/4 less 6 and 7 Coys was the seaborne force (detachment orders 261 and 264, jacar:C14110709800@1375-1377; jacar:C14110709800@1381-1382); J_II_4GDS not added (one company on land; the seaborne force is in the note above, not in this fight); att_men_hi 2600 = the regiment (establishment); C armour: J reports 'tanks' at its point 15:00 (16:30 T), a 3-'tank' counter-attack 16:30 (18:00 T) and, on the night of 9/10 Jan, a 'tank' blown up with grenades by the Yamaki patrol ~300 m N of Kapar (the patrol citation's night times kept; the narrative's 11:30/13:00 do not fit the patrol's start) (jacar:C14110709100@1351; jacar:C14110709100@1355; jacar:C14110709100@1358; jacar:C14110709400@1365-1366); presumably 3 Cav armoured cars or carriers; the battalion's captures table lists 1 tank (jacar:C14110709500@1370); att_tanks 0 kept (no J tanks); the detachment orders of 9-11 Jan are signed Col Kokushi (jacar:C14110709800@1375-1377) | jacar:C14110709500@1368;jacar:C14110709800@1375-1377;jacar:C14110709800@1381-1382;jacar:C14110709100@1351;jacar:C14110709100@1355;jacar:C14110709100@1358;jacar:C14110709400@1365-1366;jacar:C14110709500@1370 |
| 7 | S16 | alt_ja | 5 Div combat report (second-hand): part of the Guards reache… (kept) | + J (I/4 Gds combat report No. 5): enemy ~1,000, mainly Indian, with several field guns, mortars and 'many tanks' (jacar:C14110709000@1346), holding a line Kampong Sungei Pinang - Hill 104 N of the Klang River with its guns S of the river (jacar:C14110709900@1397-1398; jacar:C14110708800@1341); start: I Bn order 167-2 (13:30, 15:00 T, 10 Jan) has the right pursuit unit (4 Coy) apparently N of Klang 'about noon' (jacar:C14110709900@1395-1396), a report the lessons section says misled the battalion into expecting no enemy N of Klang (jacar:C14110709200@1360); the left pursuit unit's point met 'tanks' 4 km N of Klang 15:00 (16:30 T) (jacar:C14110709100@1351); a 3-'tank' counter-attack at 16:30 (18:00 T) was beaten off (jacar:C14110709100@1355); 2 Coy stormed Hill 104 at dusk, then broke the rear positions by night attacks (jacar:C14110709100@1356); the main body, through rubber and swamp, reached and held the railway bridge E of Klang 02:30 (04:00 T) 11 Jan (jacar:C14110709100@1357); detachment order 266, 01:00 (02:30 T) 11 Jan: the enemy 'seems to have withdrawn' S of the river (jacar:C14110709800@1385-1386); start 12:00 kept; the J counter-attack time 16:30 is Kirby's time for Tester's planned disengagement, and the J block at the railway bridge came ~1.5 h after Tester's ~200 reached Batu Tiga (01:00); c_losses: the report claims 'several hundred' enemy killed and wounded and many surrendered (jacar:C14110709200@1360), but the battalion's table has 4 POW (jacar:C14110709500@1370), and the division commendation of 22 Feb claims ~1,000 destroyed (jacar:C14110709700@1373); none put in c_losses | jacar:C14110709000@1346;jacar:C14110709900@1397-1398;jacar:C14110708800@1341;jacar:C14110709900@1395-1396;jacar:C14110709200@1360;jacar:C14110709100@1351;jacar:C14110709100@1355;jacar:C14110709100@1356;jacar:C14110709100@1357;jacar:C14110709800@1385-1386;jacar:C14110709500@1370;jacar:C14110709700@1373 |
| 8 | S15 | alt_ja | J (5 Div combat report): Ichikawa Det surprised ~60 resting … (kept) | + end: I/4 Gds combat report No. 5: I Bn order 167 (15:00, 16:30 T, 9 Jan) has the enemy near Selangor withdrawing toward Klang at 20:30 (22:00 T) 8 Jan (jacar:C14110709900@1392-1394; the narrative's copy of the order has 21:30, 23:00 T, jacar:C14110709100@1347); I/4 Gds crossed at the Selangor crossing and left at 21:50 (23:20 T) 9 Jan without contact (jacar:C14110709100@1347; jacar:C14110708800@1341): a second J source with the river line left on the night of 8/9 Jan, a day before Kirby's 'J crossed unopposed night 9/10'; end 00:00 10 Jan kept | jacar:C14110709900@1392-1394;jacar:C14110709100@1347;jacar:C14110708800@1341 |
| 9 | S16 | sources | (kept) | + jacar:C14110709800@1375-1377;jacar:C14110709800@1381-1382;jacar:C14110709500@1368;jacar:C14110708800@1341;jacar:C14110709100@1349;jacar:C14110709100@1359;jacar:C14110709400@1365-1366;jacar:C14110709100@1357;jacar:C14110709800@1388-1390;jacar:C14110709100@1351;jacar:C14110709100@1355;jacar:C14110709100@1358;jacar:C14110709500@1370;jacar:C14110709000@1346;jacar:C14110709900@1397-1398;jacar:C14110709900@1395-1396;jacar:C14110709200@1360;jacar:C14110709100@1356;jacar:C14110709800@1385-1386;jacar:C14110709700@1373 |  |
| 10 | S15 | sources | (kept) | + jacar:C14110709900@1392-1394;jacar:C14110709100@1347;jacar:C14110708800@1341 |  |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes (`set`, incl. the
filling of an empty field) show both values in full. The full text is in `stands.csv`.

## 2. Conflicts recorded in `alt_ja`

| stand | field | Commonwealth (kept) | Japanese (I/4 Gds report) |
|---|---|---|---|
| S16 | start | 12:00 10 Jan | right pursuit unit N of Klang 'about noon' (order 167-2, 1395); left pursuit unit's contact 15:00 (16:30 T) (1351) |
| S16 | c_losses | force reduced to ~200 all ranks (kirby1:5001) | 'several hundred' killed and wounded, many surrendered (1360); ~1,000 destroyed (commendation, 1373); the battalion's own table: 4 POW (1370). Not put in `c_losses` |
| S15 | end | J crossed unopposed night 9/10 (Kirby, `outcome_note`); end 00:00 10 Jan | enemy at Selangor withdrew 20:30 or 21:30 8 Jan (order 167, 1392; 1347); I/4 Gds crossed 21:50 9 Jan. Agrees with the 5 Div report already in S15 `alt_ja` (crossing night 8/9) |

The J time of the 3-'tank' counter-attack (16:30, 18:00 T, 1355) is the time Kirby gives for Tester's planned disengagement; it is a match, not a
conflict, and is in S16 `alt_ja`.

## 3. Not applied / for the user

1. **Commander of 4 Gds** (with cr4, `CHANGELOG_jacar_cr4_sungei_siput.md` section 3, item 1): this report's detachment orders of 9-11 Jan are
   signed 國司大佐 Col Kokushi (jacar:C14110709800@1375-1377), so the change from Masaki to Kokushi falls between 27 Dec and 9 Jan.
   `commanders.csv` not edited. **Recommendation:** as in cr4, option (a).
2. **Lt Kiyomiya in orders after his death.** Detachment orders 265 (20:00 T 10 Jan) and 266 (02:30 T 11 Jan) give forces to Lt Kiyomiya after
   the battalion records him killed on the evening of 10 Jan. Options: (a) the regiment's news lagged (evidence for a command-delay rule, R-C2-1);
   (b) a second Kiyomiya. **Recommendation: (a)**; no stand change.
3. **S15 `att_units` + J_I_4GDS** not applied (no contact; see Options). If the user counts unopposed crossings as part of a stand, add it.
4. **J_II_4GDS in S16** not added (one company on land). If the seaborne landing is to count as part of S16 (`flank_threat` is already
   `coastal_landing`), add J_II_4GDS to `att_units`.

## 4. `units/strength_manual.csv` and the strength timeline

One `action=add` row (`kind=reported`, `basis=stated`; "engaged" in the note), from Table 1 (frame 1368):

| unit_id | date | src | men | note (short) |
|---|---|---|---|---|
| J_I_4GDS | 1942-01-10 | jacar:C14110709500@1368 | 404 | engaged at Klang: 22 offrs + 382, less 4 Coy and part of the MG Coy; incl. bn gun pl, 8 regt signals, 23 attached medical, 3 interpreters; rifle coys 75-80 men (97-106 on 26 Dec); losses 8 killed, 18 wounded, 0 missing (not deducted) |

- **Not written:** the proposed `after_loss` row (1942-01-11, 378 = 404 - 26, `basis=derived`): derived, and a loss is not written as a strength.
- The fall from 548 (26 Dec) to 404 (10 Jan) for the same companies is partly detachments (4 Coy, an MG platoon) and partly wastage; the
  timeline holds the two stated figures and no difference.

**Timeline rebuild.** Rebuilt with the exact `build_strength.py` command from the brief: 360 → 361 rows. `diff` against the copy saved before:
one line added (`354a355 > J_I_4GDS,1942-01-10,404,...,reported,stated,jacar:C14110709500@1368,h,...`), none changed or removed.
`strength_unresolved.csv` unchanged; no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.30 | v0.31 |
|---|---|---|
| outcomes, durations, quartiles, tank and flank cross-tables | as v0.29 (median 27 h, 10.25 / 27 / 49) | unchanged |
| attacker strength known | 25 of 56 | **26 of 56** (S16) |
| fill: `att_men_lo` / `att_men_hi` / `demolition` / `j_losses` | 22 / 23 / 33 / 32 of 56 | 23 / 24 / 34 / 33 of 56 |

- **`STANDS.md`:** title and version line (v0.30 → v0.31, one clause); a v0.31 column in the Headline table ("26 of 56" for attacker strength
  known, "unchanged" elsewhere); one row in "Conflicts between sources" (S16).
