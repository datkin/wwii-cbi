# Stands table: changes from the I/4 Guards combat report No. 4, Sungei Siput - Chemor (2026-12-19, stands v0.30)

Applies the proposals in `sources/jacar/cr4_sungei_siput/STANDS_NOTES.md` (JACAR C14110707000 to C14110708300, I/4th Guards Infantry
『スンゲイスプト附近戰鬪詳報 第四號』, 26 - 27 Dec 1941, frames 1264-1334) to `stands.csv`, and adds the battalion's engaged strength to
`units/strength_manual.csv`. Not committed. The pass starts from v0.29 (`CHANGELOG_jacar_div5_cr_singapore.md`).

**Conventions.**
- **Citation.** `jacar:<ref>@<frame>`. Every citation used in a changed field was appended to S09's `sources`, with no duplicates. Where
  the transcript groups frames (e.g. the regimental orders `@1319-1327`, the 27 Dec narrative `@1285-1292`), the cited range is that group.
- **Times.** Malaya time, with the report's Tokyo time in brackets ("T"). Malaya = Tokyo - 1:30 (`TOKYO_TIME_AUDIT.md`).
- **Japanese against Commonwealth.** Kirby's values stay; the battalion's estimates and its day-by-day account go to `alt_ja`.
- **Editing.** "Add" proposals were appended with "; ". `stands.csv` was edited with the csv module (QUOTE_MINIMAL, `\n`); an unchanged file
  round-trips byte-identically (checked first). ASCII only ("Oka", "Masaki", "[?]" kept from the transcript).
- **Outcome.** Not touched; the proposal did not ask for a change (J saw the British go back twice without being broken: `withdrew_ordered`).
- **Unit ids.** J_I_4GDS added to S09 (exists in `units/units.csv`). No id created. The 15 cm howitzer battery and the regimental AT gun platoon
  have no ids; they are in `att_arty_note`, not `att_units` (support elements, as proposed).
- **Evidence.** Every number was checked in `transcript.md`: 1273 (enemy estimate), 1274-1278 (26 Dec contact, deployment, 15:00 sketch),
  1282 (night attack), 1284-1294 (27 Dec), 1297 (related units), 1306-1308 (tables), 1314 and 1319-1327 (regimental orders). Table 1 was
  re-added: officers 28; killed 1 + 12 = 13, wounded 2 + 32 = 34, so 47 casualties; the men's engaged cells sum to 519 against the printed 520.

**Options chosen.**
- **`start` 14:00 → 12:00 26 Dec (duration 32 → 34 h).** Kirby gives only "afternoon 26th"; 14:00 was a coding of that. The battalion's
  2 Coy met the enemy holding the S end of Sungei Siput at 12:00 (13:30 T) (frame 1274); the forward position is part of 12 Bde's delaying
  position (Kirby's 'disposed in depth', ~3 miles lost in 2 days). Applied as the earliest stated contact; the old value is in `notes`.
- **`att_men_lo` 2600 → 548**, as in the north pass for S05 and S08 (battalions actually in contact). `att_men_hi` 2600 kept.
- **Corrections to the proposal text.** The "4-5 km N of Chemor" for the unnamed village is not in the transcript (the night order's pursuit
  objective was the rubber 4 km N of Chemor, frame 1281-1282): written "N of Chemor". The village was stormed 07:00 (08:30 T) (frame 1290),
  the attack ordered 06:00 (07:30 T) (frame 1286). The `att_arty_note` text was put into the field (it was empty), with the regimental order 31
  (frames 1325-1327), which names the "6th battery" of a field heavy artillery regiment.
- **Added beyond the proposal.** `demolition` (empty) filled: the stream bridge at the S end of Sungei Siput demolished (1271) and the road
  near "Kuari" [?] demolished before the withdrawal (order 31). The forward line of "about 200" on the 15:00 sketch (1278) in `alt_ja`.
- **Not applied.** `night` n → y (optional in the proposal): the only J night attack (22:30, 24:00 T, 26 Dec) found the position already empty,
  so no fighting happened at night; kept `n` and noted. The candidate S09a was not added (section 3, item 2).
- **`j_losses`** keeps Kirby's 'at heavy cost' and appends the battalion table (13 killed, 34 wounded, 0 missing of 548).

**Totals.**
- **Field changes:** 11 in 1 stand (S09): 10 content changes (incl. the recomputed `duration_h`) and 1 `sources` addition. By kind: 3 `set`
  (`start`, `att_men_lo`, `duration_h`), 1 `att_units` extension, 3 fills of empty fields (`att_arty_note`, `demolition`, `alt_ja`) and
  3 appends (`c_losses`, `j_losses`, `notes`).
- **New stands:** none (S09a declined). Next free id stays S57.
- **Unchanged:** outcome, `end`, `def_*`, `night`. No missing unit id used.
- **Conflicts:** 4 recorded in `alt_ja` (section 2).
- **Strength:** 1 `add` row in `strength_manual.csv` (J_I_4GDS 548 engaged, 26 Dec); the timeline gains that row (359 → 360).

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S09 | start | 1941-12-26T14:00 | 1941-12-26T12:00 | jacar:C14110707600@1274 |
| 2 | S09 | duration_h | 32 | 34 |  |
| 3 | S09 | att_units | J_4GDS | J_4GDS;J_I_4GDS | jacar:C14110707700@1297;jacar:C14110708200@1319-1327 |
| 4 | S09 | att_men_lo | 2600 | 548 | jacar:C14110708000@1306 |
| 5 | S09 | att_arty_note | (empty) | J: I/4 Gds bn-gun pl (Type 92; 18 HE fired 26-27 Dec) (jacar:C14110708000@1307); one pl of the regt 37 mm AT guns from about the middle of the fight on 27 Dec; one 15 cm howitzer battery ('6th battery' of a field heavy artillery regiment, unit id unknown) in the evening of 27 Dec, credited by the battalion with forcing the withdrawal S of Ipoh (jacar:C14110707700@1297; jacar:C14110708200@1325-1327) | jacar:C14110708000@1307;jacar:C14110707700@1297;jacar:C14110708200@1325-1327 |
| 6 | S09 | demolition | (empty) | J: the bridge over the ~4 m stream at the S end of Sungei Siput completely demolished (jacar:C14110707400@1271); road near 'Kuari' [?] demolished before the withdrawal of 27 Dec (regt order 31, jacar:C14110708200@1325-1327) | jacar:C14110707400@1271;jacar:C14110708200@1325-1327 |
| 7 | S09 | c_losses | about 200 casualties incl. a 4/19 Hyderabad company surround… (kept) | + J (I/4 Gds) claims 80 POW (Indian stragglers found behind Bn HQ 12:00, 13:30 T, 27 Dec) and 65 rifles, 8 LMG, 7 SMG captured 26-27 Dec (jacar:C14110707600@1293; jacar:C14110708000@1308) | jacar:C14110707600@1293;jacar:C14110708000@1308 |
| 8 | S09 | j_losses | 'at heavy cost' (kirby1:4267)… (kept) | + I/4 Gds (less 4 Coy) 26-27 Dec: killed 1 offr + 12, wounded 2 offrs + 32, missing 0 = 47 of 548 engaged (combat report No. 4 table, jacar:C14110708000@1306); the rest of 4 Gds not reported | jacar:C14110708000@1306 |
| 9 | S09 | notes | end = withdrawal night 27/28 (time approximate). Senshi Sosh… (kept) | + I/4 Gds combat report No. 4 (Lt-Col Oka): I/4 Gds less 4 Coy fought the 26th 'entirely alone', with a regt AT gun pl from mid-27th and a 15 cm how bty in the evening of the 27th (jacar:C14110707700@1297); the 4 Gds main body followed on the 27th (regt orders 29-31, jacar:C14110708200@1319-1327), so J_4GDS kept beside J_I_4GDS; att_men_lo 548 = I/4 Gds engaged (28 offrs + 520), att_men_hi 2600 kept (regiment, not all engaged) (jacar:C14110708000@1306); start 12:00 (was 14:00): 2 Coy met the enemy at the S end of Sungei Siput 12:00 (13:30 T) 26 Dec and the battalion was deployed by 14:00 (15:30 T) (jacar:C14110707600@1274-1276), Kirby has only 'afternoon 26th'; the J 'tanks' (several on both days, 2 at the village, 3 in the counter-attack of 27 Dec, 1 disabled by grenades and 3 claimed by the regt AT guns) are probably carriers or armoured cars (jacar:C14110707600@1292; jacar:C14110707700@1297); att_tanks left empty (no J tanks); night kept n: the J night attack of 22:30 (24:00 T) 26 Dec found the position empty (jacar:C14110707600@1282); the regt orders of 26-27 Dec are signed Col Masaki, not Kunishi/Kokushi (jacar:C14110708200@1314), see CHANGELOG_jacar_cr4_sungei_siput.md section 3 | jacar:C14110707700@1297;jacar:C14110708200@1319-1327;jacar:C14110708000@1306;jacar:C14110707600@1274-1276;jacar:C14110707600@1292;jacar:C14110707600@1282;jacar:C14110708200@1314 |
| 10 | S09 | alt_ja | (empty) | J (I/4 Gds combat report No. 4): def_men: enemy judged at not less than 1,200-1,300 with 7-8 field guns, many mortars and several 'tanks', mainly Indian, mechanised, its gunnery 'excellent' (jacar:C14110707500@1273); forward line S of Sungei Siput 'about 200' on the 15:00 (16:30 T) sketch (jacar:C14110707600@1278); the 26 Dec attack stalled under artillery and mortar concentrations, and the night attack of 22:30 (24:00 T) found the enemy gone to a second line N of Chemor (jacar:C14110707600@1282); 27 Dec ~1,000 with 2 'tanks' and a 'railway gun' at an unnamed village N of Chemor at 05:00 (06:30 T) (jacar:C14110707600@1284); attack 06:00 (07:30 T), village stormed 07:00 (08:30 T), 3-'tank' counter-attack ~07:30 (09:00 T) beaten off by a grenade party and the regt AT guns (jacar:C14110707600@1285-1292); the turning force (3 Coy less a pl) met ~100 with mortars 13:30 (15:00 T) and ~50 with LMGs 17:00 (18:30 T) (jacar:C14110707600@1293); the battalion was ordered SE of Ipoh 17:00 (18:30 T) and left 18:30 (20:00 T) as the enemy shelling slackened (jacar:C14110707600@1294); regt order 30 (06:00, 07:30 T, 27 Dec): enemy in front ~600 'mixed black and white' with 4 guns and 3 mortars (jacar:C14110708200@1321-1322); def_men_hi 2400 kept (consistent with ~1,200-1,300 forward plus ~1,000 in the second line); end 22:00 27 Dec kept | jacar:C14110707500@1273;jacar:C14110707600@1278;jacar:C14110707600@1282;jacar:C14110707600@1284;jacar:C14110707600@1285-1292;jacar:C14110707600@1293;jacar:C14110707600@1294;jacar:C14110708200@1321-1322 |
| 11 | S09 | sources | (kept) | + jacar:C14110707600@1274;jacar:C14110707700@1297;jacar:C14110708200@1319-1327;jacar:C14110708000@1306;jacar:C14110708000@1307;jacar:C14110708200@1325-1327;jacar:C14110707400@1271;jacar:C14110707600@1293;jacar:C14110708000@1308;jacar:C14110707600@1274-1276;jacar:C14110707600@1292;jacar:C14110707600@1282;jacar:C14110708200@1314;jacar:C14110707500@1273;jacar:C14110707600@1278;jacar:C14110707600@1284;jacar:C14110707600@1285-1292;jacar:C14110707600@1294;jacar:C14110708200@1321-1322 |  |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes (`set`, incl. the
filling of an empty field) show both values in full. The full text is in `stands.csv`.

## 2. Conflicts recorded in `alt_ja`

| stand | field | Commonwealth (kept) | Japanese (I/4 Gds report) |
|---|---|---|---|
| S09 | def_men | `def_men_hi` 2400 (establishment of 3 bns, depleted) | battalion: >=1,200-1,300 forward with 7-8 field guns (1273), ~1,000 at the unnamed village on 27 Dec (1284); regimental order 30: ~600 with 4 guns and 3 mortars (1321). Kept: the battalion figures bracket the coded value, the regimental one is below it |
| S09 | j_losses | Kirby 'at heavy cost' | I/4 Gds 13 killed, 34 wounded of 548 (1306), appended to `j_losses` with Kirby's phrase kept |
| S09 | c_losses | ~200 casualties incl. a 4/19 Hyderabad coy surrounded (kirby1:4268) | J claims 80 POW (Indian stragglers), 65 rifles, 8 LMG, 7 SMG (1293, 1308): consistent with the Hyderabad company; appended to `c_losses` as a claim |
| S09 | att_tanks / C armour | no British tanks | J reports 'tanks' on both days, a 3-tank counter-attack 07:30 27 Dec, 3 'destroyed' by the AT guns and 1 disabled by grenades (1292, 1297); probably carriers or armoured cars; in `notes` and `alt_ja` |

## 3. Not applied / for the user

1. **Who commanded 4 Gds in December? (`units/commanders.csv`, not edited.)** The regimental orders of 26-27 Dec in this report are signed
   正木大佐 Col MASAKI (jacar:C14110708200@1314; also orders 27-31). `commanders.csv` line 177 has "J_4GDS, Col Kunishi (Prasad: Kokushi), from
   1941-12-08" (Kirby App 15). The Klang report (cr5) has 國司大佐 Col Kokushi signing on 9-10 Jan (jacar:C14110709800@1375-1382), and the
   proposal cites jawiki for Masaki to 2 Jan 1942 (not checked here). Related: `units.csv` defines **J_MASAKI** as a "5th Guards nucleus"
   detachment, while S09 `notes` already records the 5 Div report calling the Masaki Det "Guards 4 Inf" (jacar:C14110570600@0456).
   - Options: (a) add a Masaki row for J_4GDS 1941-12-08 to ~1942-01-01 and start Kunishi/Kokushi ~1942-01-02; (b) leave and note the conflict.
   - **Recommendation: (a)**, and check the J_MASAKI definition (5 Gds vs 4 Gds nucleus) at the same time.
   - **Exact change (a):** in `commanders.csv`, add `J_4GDS,Col Masaki,1941-12-08,1942-01-01,in_command,jacar:C14110708200@1314; jawiki,m,...` and set
     the Kunishi row's start to 1942-01-02 (or the first date the user's source gives).
2. **S09a Sungei Siput forward position, 26 Dec (candidate new stand): not added.** All fields were proposed, but the British side is not
   identifiable: the report has 'Indian mechanised', no unit, and Kirby does not name the battalion at the forward position. The proposal itself
   recommends keeping S09 whole. It would also split one brigade delaying position into a 10.5-h and a 24-h stand, which changes the duration
   statistic the model uses. Kept as the first phase of S09 (start moved to 12:00 instead).
   - Options: (a) keep S09 whole (done); (b) split once a British source names the battalion at the S end of Sungei Siput.
   - **Recommendation: (a).**
3. **`night` n → y (optional proposal): not applied.** The J night attack hit an empty position; no night fighting. If the user wants `night`
   to mean 'the defender withdrew under cover of night', S09 would become `y` (as would many stands); recommendation: keep `n`.
4. **The 15 cm battery's unit id.** "6th battery" of a field heavy artillery regiment; possibly II/3 Heavy Field Arty (J_3HFA) but not stated.
   Not added to `att_units`.

## 4. `units/strength_manual.csv` and the strength timeline

The report has a stated engaged strength (Table 1, frame 1306), so one `action=add` row was written (`kind=reported`, `basis=stated`; the
proposal's `kind=engaged` is not one of the kinds `build_strength.py` documents, so "engaged" is in the note):

| unit_id | date | src | men | note (short) |
|---|---|---|---|---|
| J_I_4GDS | 1941-12-26 | jacar:C14110708000@1306 | 548 | engaged 26-27 Dec: 28 offrs + 520, less 4 Coy; incl. bn gun pl, 10 regt signals, 2 interpreters; losses 13 killed, 34 wounded, 0 missing (not deducted) |

- **Not written:** the proposed `after_loss` row (J_I_4GDS 1941-12-27, 501 = 548 - 47, `basis=derived`). The timeline holds only what a source
  states ("nothing is summed or converted", `build_strength.py`), and a loss figure is not written as a strength; the losses are in the note.

**Timeline rebuild.** `strength_timeline.csv` was rebuilt with the exact `build_strength.py` command from the brief. 359 → 360 rows. `diff`
against the copy saved before: exactly one line added and none changed or removed:

```
353a354
> J_I_4GDS,1941-12-26,548,,,,,,,,,reported,stated,jacar:C14110708000@1306,h,"engaged at Sungei Siput - Chemor 26-27 Dec 1941 (combat report No. 4 table): ...",Konoe hohei dai-4 rentai dai-1 daitai
```

`strength_unresolved.csv` is unchanged, and the build printed no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.29 | v0.30 |
|---|---|---|
| outcomes, durations, quartiles | held 5, withdrew 36, broken 7, cut off 5, surrendered 3; median 27 h (10.25 / 27 / 49) | unchanged (S09 32 → 34 h, same 24-48 h bin) |
| J tanks: unknown row of the cross-table (median / mean h) | 31 / 40 | 32 / 40 (S09 is in it: `att_tanks` empty) |
| attacker strength known | 25 of 56 | unchanged (S09 already had `att_men_lo/hi`) |
| fill: `att_arty_note` / `demolition` / `alt_ja` | 26 / 32 / 46 of 56 | 27 / 33 / 47 of 56 |

- **`STANDS.md`:** title and version line (v0.29 → v0.30, one clause); a v0.30 column in the Headline table ("unchanged" throughout); the S09
  duration move in the Duration paragraph; one row in "Conflicts between sources" (S09). No other quoted number moved.
