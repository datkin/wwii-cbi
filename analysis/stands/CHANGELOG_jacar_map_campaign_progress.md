# Stands table: changes from the J campaign progress sketches, Sheets B and C (2026-12-19, stands v0.37)

Applies the proposals in `sources/jacar/map_campaign_progress/STANDS_NOTES.md` (JACAR C14110770100 Sheet B, 'Sketch of the course of the
annihilation battle near Parit Sulong', 15-24 Jan 1942, frames 0098-0100; C14110770200 Sheet C, campaign overview with the 25th Army losses
to Johore Bahru, frame 0104) to `stands.csv`. Not committed. The pass starts from v0.36 (`CHANGELOG_jacar_map_sg_island_progress.md`).

**Conventions.** As in the earlier JACAR passes: `jacar:<ref>@<frame>` citations, appended to the stand's `sources` without duplicates;
Commonwealth values kept and the J account in `alt_ja`; "add" = append with "; "; csv module, byte-identical round-trip checked; ASCII only
(Japanese place readings transliterated). No `start`, `end`, `duration_h` or `outcome` changed. No unit id added. The sheets give dates
only, except one time (1100/15), which is assumed to be Tokyo time.

**Evidence.** `transcript.md` lines 112-146: 0098 (45 Ind Bde bracket Bakri - Parit Sulong; pocket at Parit Sulong '21-22'; 'evening 20th
III/4Gi' at the bridge; 'I/5Gi' at 'Perandoku[?]' 20-24 facing Yong Peng; 4Gi main body S of Parit Sulong), 0099 (I/5Gi 16th moving E to
Simpang Jeram; III[?]/5Gi at Muar; Ito Bn dashed route SE from Muar; II/5Gi W of Bakri; Bakri '18-21'), 0100 (5Gi Iwaguro, 15th, arrow
'1100/15' east to 'Surimu[?]'); line 217 (frame 0104: own losses killed 1,793, wounded 2,772).

**Options chosen.**
- **Wording tightened from the transcript.** S25: the proposal's '5 Gds advances across the Muar 11:00 15 Jan' is an interpretation; the
  sheet has an assembly sign dated 15th and an arrow east marked 11:00 15th to an unidentified place ('Surimu[?]'), and that is what was
  written. S28: the place is read 'Perandoku[?]' on the sheet; S28 `alt_ja` and `notes` already hold the J 20-24 Jan block and the I/5 Gds
  identification (0901, 0907), so the sheet went in as a second J source, not as a new conflict.
- **S27:** the proposal's `notes` and `alt_ja` items were merged into one `alt_ja` clause (the evening-20th block is before the coded start,
  the 21-22 pocket agrees with the stand). J_III_4GDS not added to `att_units` (not proposed; J_4GDS covers it).
- **S26:** applied (priority C): the 18th start date is a third J-side datum beside the 4 Gds telegram (v0.32) supporting Kirby's 18 Jan.
- **Strength:** the proposed army-level row (J_25ARMY, killed 1,793, wounded 2,772, landing to Johore Bahru) was not written: it is a loss
  count, not a stated engaged strength (section 3).
- **units.csv labels** (J_5GDS '(Iwase)', J_55INF '(Kiba)' vs the sheets' Iwaguro and Koba): outside this pass's files; for the user.

**Totals.**
- **Field changes:** 8 in 4 stands: S25 2 (`alt_ja` fill, `sources`), S26 2 (`alt_ja`, `sources`), S27 2 (`alt_ja`, `sources`), S28 2
  (`alt_ja`, `sources`).
- **New stands:** none. Next free id stays S57.
- **Conflicts:** 3 recorded in `alt_ja` (section 2); S25 and S28 clauses agree with the coded values or the J account already present.
- **Strength:** no rows; timeline rebuilt with the prescribed command, 365 rows, identical to v0.36.
- **analyse.py:** headline statistics unchanged; field coverage `alt_ja` 54 -> 55/56 (S25). STANDS.md: version line, v0.37 clause, a v0.37
  column ('unchanged') in the headline table, one row in 'Conflicts between sources'.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S25 | alt_ja |  | + J map Sheet B (Parit Sulong annihilation battle sketch, dates only): 5 Gds (Col Iwaguro) assembly marked 15 Jan with an arrow east marked 11:00 15th (09:30 Malaya if in Tokyo time; the place it points to, read 'Surimu[?]', unidentified) (jacar:C14110770100@0100); I/5 Gds moving east on the Muar - Simpang Jeram road 16 Jan; III[?]/5 Gds S of the road at Muar (jacar:C14110770100@0099); start 08:00 15 Jan kept | jacar:C14110770100@0100;jacar:C14110770100@0099 |
| 2 | S26 | alt_ja | tank attack: J night 19/20 Jan (jacar:C14110760100@0899) vs ... (kept) | + J map Sheet B: fighting at Bakri dated 18-21 Jan, II/5 Gds on the road W of Bakri, the Ito Bn on a dashed route SE from Muar towards Bakri's rear (jacar:C14110770100@0099): the start date with Kirby (18 Jan) against the J summary's 19/20 Jan; the J end date (21st) later than the coded end 07:00 20 Jan (end kept) | jacar:C14110770100@0099 |
| 3 | S27 | alt_ja | prep: J all-round company perimeters ~80 m across with outpo... (kept) | + J map Sheet B: III/4 Gds blocking at the Parit Sulong bridge from the evening of 20 Jan (before the coded start 07:30 21 Jan); the 45 Bde pocket at Parit Sulong dated 21-22 Jan; 4 Gds main body S of the village (jacar:C14110770100@0098); start kept | jacar:C14110770100@0098 |
| 4 | S28 | alt_ja | start/defender: J took the hillside W of Pelandok from ~800 ... (kept) | + J map Sheet B: I/5 Gds at 'Perandoku[?]' (Pelandok) facing E towards Yong Peng 20-24 Jan, with enemy relief arrows from the E (jacar:C14110770100@0098): a second J source for the 20-24 Jan block above | jacar:C14110770100@0098 |
| 5 | S25 | sources | (kept) | + jacar:C14110770100@0100;jacar:C14110770100@0099 |  |
| 6 | S26 | sources | (kept) | + jacar:C14110770100@0099 |  |
| 7 | S27 | sources | (kept) | + jacar:C14110770100@0098 |  |
| 8 | S28 | sources | (kept) | + jacar:C14110770100@0098 |  |

## 2. Conflicts recorded in `alt_ja`

| stand | coded / Commonwealth value (kept) | J value (Sheet B) | where |
|---|---|---|---|
| S26 | end 07:00 20 Jan | fighting at Bakri dated 18-21 Jan (start date agrees with Kirby, end a day later) | `alt_ja` |
| S27 | start 07:30 21 Jan | III/4 Gds block at the Parit Sulong bridge from the evening of 20 Jan | `alt_ja` |
| S28 | end 00:00 23 Jan | I/5 Gds at Pelandok 20-24 Jan (as the existing J clause, 0901/0907) | `alt_ja` |

## 3. Not applied / for the user

1. **Army-level J losses to Johore Bahru.** Sheet C (jacar:C14110770200@0104): killed 1,793, wounded 2,772, landing to Johore Bahru.
   Options: (a) keep in `results.csv` of the item only (done); (b) an `annotate` row on J_25ARMY (date 1942-01-31) in
   `units/strength_manual.csv`, note "losses landing to Johore Bahru: killed 1,793, wounded 2,772 (jacar:C14110770200@0104)", no men figure;
   (c) use it as the campaign-level anchor for J loss calibration (phase 7). Recommendation: (b) plus (c); not written here because this
   pass writes stated engaged strengths only.
2. **units.csv labels.** J_5GDS '(Iwase)' and J_55INF '(Kiba)'; the sheets write Iwaguro and Koba. Options: rename the labels /
   leave. Recommendation: rename (outside the files this pass may touch).
3. **S26 end, S27 start, S28 end.** Sheet B's dates (21st, evening 20th, 24th) are dates without times. Options: (a) keep the coded times,
   J dates in `alt_ja` (done); (b) move them. Recommendation: (a): a sketch's day labels are too coarse to move a coded hour.

## 4. Strength rows

None. `strength_timeline.csv` rebuilt with the prescribed command: 365 rows, no diff.
