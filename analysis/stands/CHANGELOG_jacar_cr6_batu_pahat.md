# Stands table: changes from the I/4 Guards combat report No. 6, Batu Pahat (2026-12-19, stands v0.32)

Applies the proposals in `sources/jacar/cr6_batu_pahat/STANDS_NOTES.md` (JACAR C14110710100 to C14110711600, I/4th Guards Infantry
『南部馬來攻略作戰「バツパハット」附近戰鬪詳報 第六號』, 15 - 27 Jan 1942, frames 1403-1495) to `stands.csv`, and adds the seaborne block's
engaged strength to `units/strength_manual.csv`. Not committed. The pass starts from v0.31 (`CHANGELOG_jacar_cr5_klang.md`).

**Conventions.** As in the cr4 and cr5 passes: `jacar:<ref>@<frame>` citations, each appended to the stand's `sources` without duplicates;
Malaya time with Tokyo in brackets ("T", Malaya = Tokyo - 1:30); Commonwealth values kept and the J account in `alt_ja`; "add" = append with
"; "; csv module, byte-identical round-trip checked; ASCII only. No `start`, `end`, `duration_h` or `outcome` changed. Unit ids added:
J_I_4GDS and J_III_4GDS (S29), J_II_4GDS (S30); all exist in `units/units.csv`. No id created.

**Evidence.** Every number was checked in `transcript.md`: 1409 (sailing, Rengit, Cape Siar), 1410 (Cape Siar ~7 km SW of Batu Pahat),
1413 (enemy), 1414-1417 (16 Jan: landing, ~100 on the road 09:20-10:00, results, Sungei Ayam Kechil 14:00), 1419-1421 and 1428-1429 (telegrams),
1432 (air drop 19 Jan), 1438-1447 (22 Jan, Hill 160; losses 3 + 13), 1448 (23-27 Jan), 1449 (AT platoon), 1461-1463 (tables: 20 + 334 = 354;
killed 1 + 5, wounded 1 + 16, missing 2; captures 2 + 78 POW), 1471-1472 (4 Gds order 304), 1488-1492 (I Bn orders 187-189).

**Options chosen.**
- **Corrections to the proposal text, from the transcript.**
  - Landing: the leading boats reached the Rengit shore at 06:30 (08:00 T) and found it impassable; the time of the Cape Siar landing is written
    "08:00[?]" (probably later) and the main body was ashore by 09:00 (10:30 T) (1409, 1414-1415). The proposal's "landed 06:30 at Cape Siar" was
    rewritten accordingly. "27 small craft" is not in the transcript and was left out.
  - Hill 160 times: the sketch title 10:30-18:30 is Tokyo time; Malaya 09:00-17:00. The point reached Hill 160 at 09:20 (10:50 T), the attack was
    ordered 10:30 (12:00 T), the counter-attack came at 14:30 (16:00 T) and the break-out at 17:00 (18:30 T) (1438-1446). The proposal's
    "10:30-17:00" start is the attack order, not the first contact.
  - "~20 AA guns at Batu Pahat" is not in the transcript (AA fire is mentioned, 1420, 1425): left out. Enemy figures for 18 Jan come from
    telegram 36 (1429), not 1425.
  - Order 188 was issued 14:30 (16:00 T) 25 Jan; II/4 had been in action at Senggarang "since 12:30 T" = 11:00 Malaya.
- **S29 `outcome_note`** appended (the proposal's A item): the J account elaborates Kirby's "J landed nearby 16 Jan; road to Ayer Hitam cut and
  reopened 22nd" and does not contradict the outcome. `outcome` untouched.
- **S29 `att_men`** not filled: the report gives the block's 354 only, not the force that attacked Batu Pahat.
- **S30:** J_III_4GDS, J_I_4GDS and J_GDSRECON, sent to Senggarang by order 304 on 26 Jan (hour not given), were not added: arrival before the
  stand's end (14:00 26 Jan) is not shown. Noted in `notes`.
- **JM-54's '2nd Battalion'** (JM-54 typescript p. 91, `sources/text/JM-54/091.txt`) is not put into `alt_ja`: the series cites JM-54 by an
  index (`jm54:NNN`) that could not be resolved for this page, so the point is in section 3 only.
- **Added beyond the proposal:** the cr5 note (the division commendation, jacar:C14110709700@1373) in S29 `notes`; S30 `notes` with the other
  4 Gds units sent to Senggarang; telegram No. 28's '4 km S of Senggarang' landing place in S29 `alt_ja`.

**Totals.**
- **Field changes:** 14 in 3 stands: S29 8 (1 `att_units` extension; fills of empty `att_arty_note`, `c_losses`, `j_losses`, `alt_ja`; appends to
  `outcome_note`, `notes`; 1 `sources`), S30 4 (`att_units`, `notes`, `alt_ja` fill, `sources`), S26 2 (`alt_ja` append, `sources`).
- **New stands:** none (S29a declined, section 3). Next free id stays S57.
- **Conflicts:** 5 recorded in `alt_ja` (section 2).
- **Strength:** 1 `add` row (J_I_4GDS 354 engaged, 16 Jan); timeline 361 → 362 rows.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S29 | att_units | J_4GDS;J_GDSRECON;J_IGD | J_4GDS;J_GDSRECON;J_IGD;J_I_4GDS;J_III_4GDS | jacar:C14110710400@1409;jacar:C14110711100@1461;jacar:C14110711500@1490 |
| 2 | S29 | outcome_note | J landed nearby 16 Jan; road to Ayer Hitam cut and reopened … (kept) | + J (I/4 Gds combat report No. 6): I/4 Gds less 3 and 4 Coys (354 all ranks) left the Malacca pier 20:00 (21:30 T) 15 Jan by sea, found the Rengit shore impassable (mangrove, chest-deep mud) at 06:30 (08:00 T) 16 Jan and landed unopposed 1 km S of Cape Siar, ~7 km SW of Batu Pahat, the main body ashore by 09:00 (10:30 T) (jacar:C14110710400@1409; jacar:C14110710500@1410; jacar:C14110710700@1414-1415); it drove ~100 enemy off the Siar - Batu Pahat road 09:20-10:00 (10:50-11:30 T) and from 14:00 (15:30 T) 16 Jan held a position at Sungei Ayam Kechil, S of the Batu Pahat - Koris road, until the evening of 26 Jan (jacar:C14110710700@1415-1417); supplied by air drops (rifle and MG ammunition 15:00, 16:30 T, 19 Jan) (jacar:C14110710700@1432); it reached the main road only on 22 Jan, at Hills 160 and 120 ~8 km SE of Batu Pahat, from 09:20 (10:50 T); a counter-attack by ~200 with 'several tanks' and lorries at 14:30 (16:00 T) was beaten off, but with the enemy closing in from Batu Pahat and Koris the battalion broke out at 17:00 (18:30 T) back to its position (jacar:C14110710700@1438-1446): the J side of 'road to Ayer Hitam cut and reopened 22nd' | jacar:C14110710400@1409;jacar:C14110710500@1410;jacar:C14110710700@1414-1415;jacar:C14110710700@1415-1417;jacar:C14110710700@1432;jacar:C14110710700@1438-1446 |
| 3 | S29 | att_arty_note | (empty) | J rear block (I/4 Gds): its bn-gun pl (1 + 28; 24 HE fired 15-26 Jan) and an attached AT pl of 2 Coy, 1st Independent AT Bn (1 + 16), which claimed 3 'tanks' and a heavy-gun position at Hill 160 on 22 Jan (jacar:C14110711100@1461; jacar:C14110711100@1462; jacar:C14110710700@1444; jacar:C14110710800@1449); the artillery of the 4 Gds attack on Batu Pahat is not in this report | jacar:C14110711100@1461;jacar:C14110711100@1462;jacar:C14110710700@1444;jacar:C14110710800@1449 |
| 4 | S29 | c_losses | (empty) | J (I/4 Gds) claims, conf l: 16-26 Jan 2 offrs + 78 men captured, 99 rifles, 4 MG, 1 heavy gun, 5 vehicles and 1 'tank' taken (table, jacar:C14110711100@1463; the narrative names about 7 prisoners); 16 Jan on the Siar road 10 dead (white) and 5 POW (jacar:C14110710700@1416); Hill 160, 22 Jan: at least 200 killed and wounded, 1 heavy gun, 3 'tanks' and 2 lorries destroyed (jacar:C14110710700@1447); the 'tanks' were probably carriers or armoured cars | jacar:C14110711100@1463;jacar:C14110710700@1416;jacar:C14110710700@1447 |
| 5 | S29 | j_losses | (empty) | I/4 Gds seaborne force (354 engaged) 15-26 Jan: killed 1 offr + 5, wounded 1 offr + 16, missing 2 (table, jacar:C14110711100@1461); of these 3 killed (1 offr) and 13 wounded (1 offr) at Hill 160 on 22 Jan (jacar:C14110710700@1447); III/4 and the 4 Gds main body attacking Batu Pahat not reported here | jacar:C14110711100@1461;jacar:C14110710700@1447 |
| 6 | S29 | notes | Higher command held the brigade in place against the brigadi… (kept) | + J_I_4GDS (the seaborne block, 16-26 Jan; jacar:C14110710400@1409; jacar:C14110711100@1461) and J_III_4GDS (attacking Batu Pahat on 25 Jan, I Bn order 188; jacar:C14110711500@1490) added from the I/4 Gds combat report No. 6 (Lt-Col Oka, written 26-27 Jan); II/4 Gds is in S30; the Guards Division commendation of 22 Feb 1942 credits I/4 Gds with 'more than ten days' in the enemy's rear (jacar:C14110709700@1373); att_men not filled: the report gives the block's 354 only (table, jacar:C14110711100@1461), not the force attacking Batu Pahat; the Hill 160 fight of 22 Jan (candidate S29a) kept inside S29: no British unit identified (CHANGELOG_jacar_cr6_batu_pahat.md) | jacar:C14110710400@1409;jacar:C14110711100@1461;jacar:C14110711500@1490;jacar:C14110709700@1373 |
| 7 | S29 | alt_ja | (empty) | end: J (I/4 Gds combat report No. 6): the enemy at Batu Pahat 'had not begun to withdraw even by the 26th' and 'seems to have begun a hurried withdrawal that evening' when II/4 Gds reached Senggarang (jacar:C14110710700@1448); I Bn order 189 (dated '24' for 26 Jan, 20:30, 22:00 T): the enemy on Hill 160 'seems to have withdrawn' (jacar:C14110711500@1492); vs Kirby's evacuation of Batu Pahat 20:30 25 Jan - 04:00 26 Jan (end 20:30 25 Jan kept: the J view is the inference of an isolated battalion, though the Koris-road flank may have been held a day longer); def_men: J estimates from inhabitants ~3,000 in Batu Pahat on 16 Jan (jacar:C14110710700@1420), 'several thousand' there, ~1,000 near Koris and 400-500 on the Siar - Batu Pahat road on 18 Jan (jacar:C14110710700@1429), ~1,000 'all white' round Hill 160 on 22 Jan (jacar:C14110710600@1413; jacar:C14110710700@1438), consistent with def_men_basis ~3,200+; landing place: the 16 Jan telegram No. 28 has 'landing completed 08:00 (06:30 Malaya) 4 km S of Senggarang' (jacar:C14110710700@1419), the narrative and sketches Cape Siar | jacar:C14110710700@1448;jacar:C14110711500@1492;jacar:C14110710700@1420;jacar:C14110710700@1429;jacar:C14110710600@1413;jacar:C14110710700@1438;jacar:C14110710700@1419 |
| 8 | S30 | att_units | J_5GDS;J_4GDS | J_5GDS;J_4GDS;J_II_4GDS | jacar:C14110711500@1490;jacar:C14110711400@1471 |
| 9 | S30 | notes | Conflict: Kirby 2,700 evacuated by sea vs Percival ~2,000.… (kept) | + J_II_4GDS added from the I/4 Gds combat report No. 6: I Bn order 188 (14:30, 16:00 T, 25 Jan) has II/4 Gds, with 3 and 4 Coys of I/4 under command, fighting at Senggarang since 11:00 (12:30 T) 25 Jan (jacar:C14110711500@1490), and 4 Gds order 304 (26 Jan, hour not given) has it still fighting there (jacar:C14110711400@1471); the same order sends III/4 Gds, the Gds Recon Regt and I/4 Gds down the coast road to Senggarang (jacar:C14110711400@1471-1472): not added (arrival before this stand's end not shown); I/4 Gds joined the regiment N of Koris at dawn 27 Jan and pursued S of Senggarang (jacar:C14110710700@1448) | jacar:C14110711500@1490;jacar:C14110711400@1471;jacar:C14110711400@1471-1472;jacar:C14110710700@1448 |
| 10 | S30 | alt_ja | (empty) | start: J (I/4 Gds combat report No. 6, orders received): II/4 Gds in action at Senggarang from 11:00 (12:30 T) 25 Jan (I Bn order 188, jacar:C14110711500@1490) vs Kirby's ambush of the 6 Norfolk column 08:00 25th (start kept): Kirby's 08:00 contact may be another J force, as I Bn order 187 (23 Jan) has the Iwaguro pursuit force (5 Gds) pressing by the Sri Gading - Senggarang road (jacar:C14110711500@1488); 26 Jan: II/4 fighting an enemy with 'about 100' vehicles at Senggarang (the figure may read 10) (4 Gds order 304, jacar:C14110711400@1471; I Bn order 189, jacar:C14110711500@1492) | jacar:C14110711500@1490;jacar:C14110711500@1488;jacar:C14110711400@1471;jacar:C14110711500@1492 |
| 11 | S26 | alt_ja | tank attack: J night 19/20 Jan (jacar:C14110760100@0899) vs … (kept) | + tank attack date: I/4 Gds combat report No. 6, 18 Jan wireless log: 4 Gds telegram No. 142, received 11:00 (12:30 T) 18 Jan, 'the pursuit force has since early this morning been attacking the enemy near the Bakri T-junction' (jacar:C14110710700@1428); No. 146, received 11:30 (13:00 T): the enemy near Bakri 'fairly stubborn', the main body may not reach E of Batu Pahat until tomorrow (jacar:C14110710700@1429): a contemporary J record of a J attack at Bakri on the morning of 18 Jan, with Kirby and the Australian diaries, against the J summary's printed 19/20 Jan | jacar:C14110710700@1428;jacar:C14110710700@1429 |
| 12 | S29 | sources | (kept) | + jacar:C14110710400@1409;jacar:C14110711100@1461;jacar:C14110711500@1490;jacar:C14110710500@1410;jacar:C14110710700@1414-1415;jacar:C14110710700@1415-1417;jacar:C14110710700@1432;jacar:C14110710700@1438-1446;jacar:C14110711100@1462;jacar:C14110710700@1444;jacar:C14110710800@1449;jacar:C14110711100@1463;jacar:C14110710700@1416;jacar:C14110710700@1447;jacar:C14110709700@1373;jacar:C14110710700@1448;jacar:C14110711500@1492;jacar:C14110710700@1420;jacar:C14110710700@1429;jacar:C14110710600@1413;jacar:C14110710700@1438;jacar:C14110710700@1419 |  |
| 13 | S30 | sources | (kept) | + jacar:C14110711500@1490;jacar:C14110711400@1471;jacar:C14110711400@1471-1472;jacar:C14110710700@1448;jacar:C14110711500@1488;jacar:C14110711500@1492 |  |
| 14 | S26 | sources | (kept) | + jacar:C14110710700@1428;jacar:C14110710700@1429 |  |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes (`set`, incl. the
filling of an empty field) show both values in full. The full text is in `stands.csv`.

## 2. Conflicts recorded in `alt_ja`

| stand | field | Commonwealth (kept) | Japanese (I/4 Gds report) |
|---|---|---|---|
| S29 | end | 20:30 25 Jan; brigade left 20:30-04:00 (Kirby) | enemy at Batu Pahat had not begun to withdraw by the 26th, 'seems to have' left that evening; Hill 160 'seems' abandoned by 20:30 26 Jan (1448, 1492). An inference by an isolated battalion; end kept |
| S29 | def_men | ~3,200+ implied | ~3,000 in Batu Pahat (inhabitants, 16 Jan), 'several thousand', ~1,000 at Koris and 400-500 on the Siar road (18 Jan), ~1,000 white troops at Hill 160 (22 Jan): consistent |
| S29 | landing place | 'J landed nearby 16 Jan' | narrative and sketches: 1 km S of Cape Siar; telegram No. 28: '4 km S of Senggarang' (1419) |
| S30 | start | 08:00 25 Jan, 6 Norfolk column ambushed (Kirby) | II/4 Gds in action at Senggarang from 11:00 (order 188, 1490); the 08:00 contact may be the Iwaguro (5 Gds) force via Sri Gading (order 187, 1488); start kept |
| S26 | tank attack date (existing conflict) | dawn 18 Jan (Kirby; 4 Australian diaries) | 4 Gds telegram received 11:00 18 Jan: attacking at the Bakri T-junction 'since early this morning' (1428): supports the 18th against the J summary's printed 19/20 Jan |

## 3. Not applied / for the user

1. **S29a Hill 160, Batu Pahat - Koris road, 22 Jan (candidate new stand): not added.** The J side is well documented (times, 354 engaged,
   3 killed and 13 wounded, the counter-attack and break-out), but the British side is not identifiable: the report has ~1,000 'white troops'
   with artillery and 'tanks', and Kirby says only that the road to Ayer Hitam was cut and reopened on the 22nd; the 2 Cambs, British Bn and
   5 Norfolk diaries are not open (`sources/uk_ind/README.md`). `lat/lon` would also have to be resolved on the mosaic. The brief adds a new
   stand only with an identifiable British side.
   - Options: (a) keep it inside S29 (done: `outcome_note`, `j_losses`, `c_losses`); (b) add S57 when a British source names the defender.
   - **Recommendation: (a)** now, (b) when the UK diaries are available. Exact fields for (b) are in the proposal (`STANDS_NOTES.md`, "Candidate
     new stand"), with these corrections: start 1942-01-22T09:20, end 1942-01-22T17:00 (duration 8 h), `att_men` 354 hi (less the aid party and a
     section left behind), outcome `held`.
2. **Which battalion was the seaborne block?** The unit's own report says I/4 Gds (cover, title page, Table 1, orders 180-189); JM-54 p. 91 says
   "the 2nd Battalion landed in the vicinity of SENGGARANG ... at 0800 hours of the 16th". The report's own order 188 puts II/4 at Senggarang only
   from 25 Jan. **Recommendation:** follow the unit report (done: J_I_4GDS in S29, J_II_4GDS in S30); if the user wants it in the table, add to
   S29 `alt_ja` "JM-54 p. 91: '2nd Battalion' landing near Senggarang 08:00 16 Jan" with the JM-54 citation in the series' form.
3. **Gazetteer:** Cape Siar, Sungei Ayam Kechil and Hills 160 / 120 on the Batu Pahat - Koris road are needed for `resolve.py` (punch list 2).
4. **What were the British 'tanks' at Hill 160?** Probably carriers or armoured cars (3 Cav, battalion carrier platoons); needs a British source.
5. **Commander of 4 Gds:** this report's appendix calls 4 Gds the "Kunishi pursuit force" (order 277, 15 Jan, as transcribed), consistent with
   Kokushi/Kunishi in command from January; see `CHANGELOG_jacar_cr4_sungei_siput.md` section 3, item 1 (Masaki in December).

## 4. `units/strength_manual.csv` and the strength timeline

One `action=add` row (`kind=reported`, `basis=stated`; "engaged" in the note), from Table 1 (frame 1461):

| unit_id | date | src | men | note (short) |
|---|---|---|---|---|
| J_I_4GDS | 1942-01-16 | jacar:C14110711100@1461 | 354 | seaborne block: 20 offrs + 334, less 3 and 4 Coys; incl. AT pl 17, medical 23, signals 17; infantry 297; losses 6 killed, 17 wounded, 2 missing (not deducted) |

- **Not written:** the proposed `after_loss` row (1942-01-27, 329 = 354 - 25, `basis=derived`): derived, and a loss is not written as a strength.
- The AT platoon (2 Coy, 1st Indep AT Bn, 17) has no unit id; it stays in the note.
- J_I_4GDS now has three stated engaged strengths: 548 (26 Dec, less 4 Coy), 404 (10 Jan, less 4 Coy), 354 (16 Jan, less 3 and 4 Coys).

**Timeline rebuild.** Rebuilt with the exact `build_strength.py` command from the brief: 361 → 362 rows. `diff` against the copy saved before:
one line added (`355a356 > J_I_4GDS,1942-01-16,354,...,reported,stated,jacar:C14110711100@1461,h,...`), none changed or removed.
`strength_unresolved.csv` unchanged; no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.31 | v0.32 |
|---|---|---|
| outcomes, durations, quartiles, tank and flank cross-tables | median 27 h (10.25 / 27 / 49) | unchanged (no time, outcome, `att_tanks` or `def_atk_guns` changed) |
| attacker strength known | 26 of 56 | unchanged |
| fill: `att_arty_note` / `c_losses` / `j_losses` / `alt_ja` | 27 / 43 / 33 / 47 of 56 | 28 / 44 / 34 / 49 of 56 |

- **`STANDS.md`:** title and version line (v0.31 → v0.32, one clause); a v0.32 column in the Headline table ("unchanged" throughout); one row in
  "Conflicts between sources" (S26/S29/S30).
