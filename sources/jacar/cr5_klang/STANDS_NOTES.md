# Proposed changes to `analysis/stands/stands.csv` from I/4 Gds combat report No. 5 (Klang, 10-11 Jan 1942)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.31): S16 changes applied (start 12:00 kept; J_II_4GDS not added); S15 `alt_ja` applied, its `att_units` addition not; the derived after_loss strength row not written; the S29/S30 note applied in the cr6 pass (v0.32); see `analysis/stands/CHANGELOG_jacar_cr5_klang.md`.

Proposals only: stands.csv has **not** been edited. Citations `jacar:<ref>@<frame>`. Stand times are Malayan civil time (= Tokyo − 1:30), Tokyo in
brackets. Priority **A** = number/time from the unit's account; **B** = unit or note; **C** = new stand candidate.
Caveat: battalion report; enemy strengths and "destroyed" claims are estimates; Japanese tables reliable.

## S16 Klang bridge / Batu Tiga (Tester's force)

**A**
- `att_units`: J_4GDS → **J_I_4GDS;J_4GDS;J_II_4GDS**. The land attack north of Klang was I/4 Gds (less 4 Coy) as left pursuit unit, with
  4 Coy I/4 Gds as right pursuit unit on the coast road and 6 Coy II/4 in a second envelopment; II/4 (less 6, 7 Coys) was the seaborne force
  (jacar:C14110709800@1375-1377; C14110709800@1381). J_II_4GDS only if the seaborne landing is counted in this stand (the notes already mention it).
- `att_men_lo` / `att_men_hi`: blank → **404 / 2600**. Lo = I/4 Gds less 4 Coy engaged, 22 off + 382 men (jacar:C14110709500@1368); hi = regiment.
- `j_losses`: blank → **"I/4 Gds (less 4 Coy) 10-11 Jan: killed 1 off + 7, wounded 18, missing 0 (jacar:C14110709500@1368); 4 Coy and 6 Coy not included"**.
- `start`: 1942-01-10T12:00 → **1942-01-10T10:30** if 4 Coy's arrival counts (detachment: right pursuit unit reached N of Klang "about noon",
  i.e. 10:30 Malaya, jacar:C14110709900@1395), otherwise keep 12:00. The left pursuit unit's contact was **15:00 (16:30)** 4 km N of Klang
  (jacar:C14110709100@1351). Recommendation: keep 12:00 (the 4 Coy report was later called exaggerated, jacar:C14110709200@1360).

**B**
- `alt_ja`: add "**I/4 Gds report: enemy ~1,000 mainly Indian, several field guns, mortars, many tanks, line Kampong Sungei Pinang-Hill 104,
  artillery S of the Klang River (jacar:C14110709000@1346; C14110708800@1341); point met tanks 15:00 (16:30); 3-tank counter-attack
  16:30 (18:00) repulsed; Hill 104 taken at dusk; J main body through jungle reached and held the railway bridge E of Klang 02:30 (04:00) 11 Jan
  (jacar:C14110709100@1351-1357); detachment order 01:00 (02:30): enemy already S of the river (jacar:C14110709800@1385); enemy 'several hundred'
  casualties, many surrendered (claim, jacar:C14110709200@1360) but the battalion took only 4 POW (jacar:C14110709500@1370); division
  commendation claims ~1,000 destroyed (jacar:C14110709700@1373)**". The J tank counter-attack at 16:30 Malaya is exactly Kirby's Tester
  disengagement time; the J cut-off at the railway bridge came ~1.5 h after Tester's ~200 reached Batu Tiga (01:00).
- `notes`: add "**C armour at Klang: J reports camouflaged tanks at the point (15:00) and a 3-tank counter-attack (16:30); a further tank destroyed by
  the Yamaki patrol N of Kapar (jacar:C14110709100@1358)** — presumably 3 Cav armoured cars/carriers". `att_tanks` 0 is correct (no J tanks).
- `demolition`: blank → **"bridges Kuala Selangor-Kapar thoroughly demolished, repaired by J engineers during the advance 23:20 9 Jan-15:00 10 Jan
  (Tokyo) (jacar:C14110709100@1349); bridges N of Kapar to Klang saved from demolition by a J bicycle patrol (jacar:C14110709400@1366); Klang
  railway bridge E of Klang reached intact? J held it 04:00 11 Jan, then ordered repaired for bicycles 12:30 11 Jan (jacar:C14110709800@1389)"**.
  The last implies some damage [?].
- `night`: y → keep (rain, dark; J night envelopment, jacar:C14110708900@1345).
- `sources`: add `jacar:C14110709100@1347-1359;jacar:C14110709500@1368-1370;jacar:C14110709800@1375-1390`.

## S15 Batang Berjuntai / Sungei Selangor (B)
- `alt_ja`: add "**I/4 Gds order 167 (9 Jan 16:30 Tokyo): enemy at Selangor withdrew toward Klang 20:30 Malaya (22:00 Tokyo) 8 Jan; I/4 Gds crossed
  at the Selangor crossing and left 21:50 Malaya 9 Jan (jacar:C14110709900@1392; C14110709100@1349)**". Supports the 5 Div report's crossing a day
  earlier than Kirby's night 9/10 at the coast end too. The `end` question is the div5_cr_central item; this is a second J source for it.
- `att_units`: add **J_I_4GDS** (the crossing force of the coastal column on 9 Jan).

## Candidate new stand (C): Kapar outpost, 9/10 Jan (Yamaki patrol)
Too small for a stand (≈40 enemy, one vehicle); record in S16 `notes` instead. Not proposed.

## Candidate note for S29 Batu Pahat / S30 Senggarang (B)
- `att_units` (S29 or S30): add **J_I_4GDS** — the commendation (22 Feb 1942) says I/4 Gds was the seaborne pursuit unit ordered to cut the retreat of
  the enemy main body near Batu Pahat, moved 100+ km by sea, landed near "Siar" [?] point, cut the Batu Pahat-Senggarang road and stood isolated for
  ~10 [?] days, raided an artillery position and attacked vehicle columns, "opening the way to the destruction battle near Senggarang"
  (jacar:C14110709700@1373). Check against Kirby before applying (the landing is usually credited to a Guards seaborne battalion near Minyak Beku).

## Strength rows for `units/strength_manual.csv`

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_I_4GDS | 1942-01-10 | jacar:C14110709500@1368 | add | 404 | engaged | stated | h | 22 off + 382 men; less 4 Coy and 1 MG pl; incl. bn gun pl 29, 8 regt signals, 23 attached medical | 近衛步兵第四聯隊第一大隊 |
| J_I_4GDS | 1942-01-11 | jacar:C14110709500@1368 | add | 378 | after_loss | derived | m | 404 − 26 killed and wounded at Klang | 近衛步兵第四聯隊第一大隊 |

Note for the timeline: 548 engaged on 26 Dec (cr4) → 404 engaged on 10 Jan (cr5) for the same three rifle coys + MG + bn gun. Rifle companies
fell from 97-106 to 75-80 men each; MG Coy from 83 to 61 (one platoon detached). Part of the fall is detachments, part wastage.

## For the user
1. **Kiyomiya in orders after his death.** Regimental orders at 18:30 and 01:00 Malaya assign forces to 清宮中尉 after the battalion records him killed at
   17:30 Malaya. Options: (a) treat as the regiment's lag in news (record as evidence for R-C2-1); (b) suspect a second Kiyomiya. Recommendation: (a).
2. **Yamaki patrol times** (11:30/13:00 vs night 9/10): options (a) keep the citation's night times; (b) narrative times. Recommendation: (a), because the
   patrol was created by the 16:30 order and led the battalion, which left at 23:20; time marked low confidence.
3. **Outcome** (not proposed for change): J account is consistent with `withdrew_ordered`; the J cut-off missed Tester's main body.
