# Search-index pass: decisions for the user (2026-12-19)

Merged from `2026-12-19-search-gaps-S01-S28.md`, `2026-12-19-search-gaps-S29-S56.md` and `2026-12-19-search-conflicts.md`. Proposals only: no data file was edited.
Citation ids are carried over unchanged from those files (book sentences `src:n`, passages `jacar:item#pid` / `awm52:...`, records `file:line`; see `docs/process/source-ingestion.md` §6).
Where a source file gives no explicit recommendation, the item says "(no source recommendation)" and the recommendation is the merger's reading of the evidence quoted. Confidence letters: h / m / l. "Current values" are as the source files read them (`analysis/stands/stands.csv` v0.38, `units/*`).

## Summary

| section | kind | items |
|---|---|---|
| A | flags needing your judgement (outcome / time / source contradictions) | A1-A10 (10) |
| B | stand field fills, grouped by stand (only where the source recommends applying) | B1-B24 (24 stands) |
| C | unit and OOB fixes | C1-C8 (8) |
| D | conflicts fixes by target file | D1-D5 (5) |
| E | alias and place proposals (verified files) | E1-E3 (3) |
| F | 18D side-prior rule for `search/ja_units.py` | F1 (1) |

**Reply with:** "Approve all recommendations except A1, A2, A3, A5, A6, C4 ..." (edit the list to the items you want to override or decide yourself; the A items are the ones where the outcome or time is your call).

---
## A. Flags that need your judgement

**A1. S46 Ayer Hitam north approach (2/30 + 2 Loyals): 24 Jan or 25 Jan?** (your call: time)
- Current: stand dated 25 Jan (`start`/`end`; notes already move start to 08:00).
- Evidence, reading 1 (24 Jan): J dates the MS 61-63 fight 24 Jan (jacar:C14110573500@0917-0918); the first S29-S56 pass flagged the CSV 25 Jan as off.
- Evidence, reading 2 (25 Jan): the 2/30 narrative dates it 25 Jan ("On the 25th first sight of enemy patrols ... 0800", awm52:2-30Bn@p80; log "1600 Enemy attack on fwd coys commenced", awm52:2-30Bn@p15). The same file's second pass concludes the diary agrees with the CSV and the J date may be a J-side clock or day off (conf h). The 2 Loyals log entry at 12:30 24 Jan (awm52:2-30Bn log p.14) is the 24 Jan carrier sighting, not the stand start.
- Options: (a) keep 25 Jan; (b) move to 24 Jan on J's dating; (c) keep 25 Jan and record J's 24 Jan in `alt_ja`.
- **Recommendation:** (c): the unit's own diary (two entries) outweighs J's dating.
- Change if approved: `alt_ja` on S46 only; no change to `start`/`end`.

**A2. S52 Paloh, 24 Jan: `held` against the record** (your call: outcome)
- Current: `outcome` held; `outcome_note` "counter-attack halted, J withdrew under shelling".
- Evidence: Paloh already lost 23 Jan (uk_ind:2-12FF@p376-377; prasad:5295; wig13:267). 24 Jan counter-attack "hardly progressed more than a few hundred yards"; battalion ordered to hold and contain; shelling "caused them to withdraw" (uk_ind:2-12FF@p377). J advanced ~7 km: Ōmoto[?] Bn took Niyor 16:30 (jacar:C14110573400@0911; jacar:C14110573500@0918), no J attack on the Kluang position; Niyor fight was 5/11 Sikh's (prasad:5297; prasad:5361-5364). J reached Kluang 19:00 25 Jan (jm54:995).
- Options: (a) keep `held` and reword `outcome_note`; (b) re-code as a failed counter-attack (`withdrew_ordered`-like).
- **Recommendation:** (a); the 22 Bde line at Kluang aerodrome did not move. Conf m (Condon is a later regimental history; no 2/12 FF diary in the corpus).
- Change if approved: `outcome_note` = "Paloh not retaken (lost 23 Jan); counter-attack halted after a few hundred yards; no J assault on the position; J stopped at Niyor/MS 4x under artillery fire". `alt_ja` addition is B24.

**A3. S45: who held the cemetery heights (Hill 160, Pt 138), and when lost?** (your call: outcome)
- Current: `outcome_note`/`alt_ja` "still held at surrender"; `def_units` C_18DIV;C_53BDE;...
- Evidence: the 5 Div "cemetery heights" are the Bukit Brown / Mount Pleasant ridge held by 18 Div, not Bidadari (2/10 Baluch, 2/18 Garhwal in reserve: prasad:6469, 6471; attacked by the Guards, jacar:C14110713100@1637, = S49). British line at nightfall 14 Feb (kirby1:7040; prasad:6549, 6599). J: Ichikawa Bn Hill 130 at 20:15 and Hill 160 at 22:30 14 Feb, Miyamoto Bn Pt 138 at 03:50 15 Feb (jacar:C14110575000@1219; jacar:C14110575100@1221). British concede a footing on the ridge, partly regained (perc:3623, perc:3625; prasad:6643, 6645). "Hill 130" also names a 12 Feb feature (jacar:C14110575000@1185; jacar:C14110585100@1632): not resolved.
- Options: (a) no outcome change, reword notes; (b) re-code outcome as lost.
- **Recommendation:** (a). Conf m; no 18 Div diary in the corpus, "Bukit Brown" has no awm52 hit 14-15 Feb. Adding `def_units` C_4SUFF (4 Suffolk, prasad:6594) is conf l: your call.
- Change if approved: `outcome_note`/`alt_ja` = "perimeter line still held at the ceasefire; J claims Hills 130/160/138 by 03:50 15 Feb; British concede a footing on the Mount Pleasant ridge the night 14/15, partly regained"; S45/S49 notes say the J "Bidadari" action is S49; optional C_4SUFF.

**A4. S08 Grik road: fighting after the stand `end` 20:00 20 Dec** (your call: time/outcome)
- Current: `end` 20:00 20 Dec.
- Evidence: Kirby has the withdrawal on the evening of 20 Dec to MS 55 (kirby1:4158); Wigmore has the Argylls attacked again on the morning and afternoon of 21 Dec (wig09:284-287); J has Ando still engaging at Kota Tampan 21 Dec (jacar:C14110570500@0419). Also Kirby "on rafts" (kirby1:4156) vs J "through the rubber" (jacar:C14110570500@0412), already in the J notes.
- Options: (a) keep `end`; (b) extend to 21 Dec.
- **Recommendation:** (a) (no source recommendation; Kirby's dated withdrawal matches the current end); record the 21 Dec J/Wigmore fighting in `alt_ja`.
- Change if approved: `alt_ja` text only.

**A5. S21 Kuala Krai railhead: `start` 08:00 16 Dec vs Condon 06:30** (your call: time)
- Current: `start` 08:00 16 Dec.
- Evidence: Pasir Gajah attack at dawn 16 Dec, 06:30 per Condon's engagement row (uk_ind:2-12FF engagements.csv FF09; Condon p357), before the start.
- Options: (a) keep 08:00; (b) move `start` to 06:30.
- **Recommendation:** (a) (no source recommendation; single source for 06:30, unit history written later); mention 06:30 in `notes`.
- Change if approved: `notes` only. (The S21 field fills are B15.)

**A6. S36 Kranji-Causeway: `att_men_lo` 867 vs 577: where did 867 come from?** (your call: source check)
- Current: `att_men_lo` 867.
- Evidence: I/4 Gds own table, engaged 9-15 Feb: 27 officers + 550 men = 577 (jacar:C14110712700@1553); 9 Feb wave not split out; 3 Coy detached 9-11 Feb. S29 uses 354 for the seaborne block. Conf m. HQ 27 Bde "two Bns both at full strength" (awm52:HQ27Bde@p69) supports `def_men_hi` 1800 (establishment); no lo found.
- Options: (a) keep 867 until its source is checked; (b) replace by 577; (c) keep 867 and add 577 to basis.
- **Recommendation:** (c) unless you can name the origin of 867. 577 is whole-period, not the assault wave.
- Change if approved: `def_men_basis` note "I/4 Gds engaged 577 (27 off + 550) 9-15 Feb (jacar:C14110712700@1553)".

**A7. S46 `def_men_hi` 1700 (and `def_men_lo`)** (your call: basis)
- Current: `def_men_lo` blank; `def_men_hi` 1700 (establishment 900 + 800).
- Evidence: Loyals counted by coy: "A Coy (90 strong) ... C Coy (30 Strong) ... H.Q. Coy (120)" = 240, "rather depleted" (awm52:2-30Bn@p79); 2/30 figures lost in the transcript table, only the 10 Dec ration figure 991 (awm52:AdminHQAIFMalaya@dec-p33); D Coy back to Simpang Rengam 16:00 24 Jan.
- Options: (a) hi ~1,150 (900 + 240), mixed-basis note; (b) also lo ~1,100 (l); (c) leave.
- **Recommendation:** (a); lo only after a page-image check of the 2/30 table (conf l). Conf m for hi.
- Change if approved: `def_men_hi` ~1,150 and basis note (Loyals by coy strengths, 2/30 establishment, mixing flagged).

**A8. S27 Parit Sulong: `def_men_lo/hi` fill and the 259 vs 359 casualty typo** (your call: number)
- Current: `def_men_lo/hi` blank.
- Evidence: 2/29 ~200 (7 off + 190 ORs under Maher 19:30 19 Jan, awm52:2-29Bn@p114; wig12:884 has "130" mustered later). 2/19 ~345-445 (29 off + 690 ORs less 15 off + 259 [typed 359] casualties, awm52:2-19Bn@p46); Varley rejoined with 50 at 03:00 22 Jan (awm52:2-19Bn@p6). ~400 Indians escaped (kirby1:5400-5401) is an outcome figure.
- Options: (a) fill lo ~550 / hi ~650, Australians only; (b) leave blank.
- **Recommendation:** (a), basis "engaged, Australians only: 2/29 ~200 + 2/19 ~345-445; Indians and 2/15 Fd not counted" (conf l-m). The range depends on whether the diary's 259 or 359 is right; confirm the reading or accept the range.
- Change if approved: `def_men_lo` 550, `def_men_hi` 650, `def_men_basis` as above.

**A9. J reports of defender "tanks": S09, S16 (and the other 'tank' claims)** (your call: outcome of the contradiction)
- Current: S09/S16 `att_tanks` blank for J (S09 fill in B5); no British tanks were in Malaya.
- Evidence: S09 Chemor: J says defenders counter-attacked with "several"/3 tanks and estimates "several tanks" (jacar:C14110707600@1292; jacar:C14110707500@1273); British (kirby1:4260-4278) name none. S16 Klang: J "many tanks" (jacar:C14110709100@1351-1357; jacar:C14110709000@1346), C order of battle has 3 Cav armoured cars/carriers; Kirby none. Others, all carriers/armoured cars, units unidentified (conf l): S46 12-13 'tanks', 2 captured (jacar:C14110573500@0918); 23 Jan Paloh 'armoured cars' (jacar:C14110573400@0908; jacar:C14110584800@1480); S29 22 Jan Hill 160, 3 'tanks' (jacar:C14110710700@1447); 10 Feb Hill 168 'tanks', 2 destroyed (jacar:C14110712400@1514; jacar:C14110712500@1548).
- Options: (a) record in notes/`alt_ja` as C carriers/armoured cars, no tank count; (b) leave unrecorded.
- **Recommendation:** (a). Source file: "not recommended either way" for S09/S16; the 10 Feb Hill 168 candidate stand stays declined.
- Change if approved: one `alt_ja`/notes sentence per stand (S09, S16, S46, S29); no field values change.

**A10. Minor flags, no change recommended**
- S12: Kirby puts 12 Bde ~7 miles E of Telok Anson at nightfall 2 Jan (kirby1:4357), Wigmore 2 miles W of Changkat Jong (wig10:458); `end` 00:00 4 Jan matches Kirby's Ayer Kuning order (kirby1:4359). Keep.
- S24/S26: five-tank attack at Bakri 06:45 18 Jan (awm52:2-29Bn@p111) is S26's; check S26 `att_tanks` already holds it. S24 `att_tanks` stays blank.
- S19: Condon's 3 Jan 19:00 assault vs `end` 03:00 4 Jan: no contradiction. S04: Alor Star demolition 10 Dec (kirby1:3604; prasad:3028-3029) is before the start: not a stand demolition.
- S23 `cut_off_men` candidate (awm52:2-30Bn@p33-51) may belong to S22: do not apply unread (`q.py ctx`).
- **Recommendation:** no change to any of them.

---
## B. Stand field fills (source recommends applying; grouped by stand)

Items marked "(no source recommendation)" are proposals at conf m with no explicit apply line. Proposed but **not** recommended, left blank or put in `def_men_basis` only: S02 def_men_lo; S07, S11, S13, S15, S16 def_men (basis notes only); S15 c_losses; S19 air and def_men_lo; S20 j_losses/c_losses; S43, S39, S41 J-loss tables; S56 c_losses; S08 att_arty_note.

**B1. S02** `demolition` blank. Add the prasad:2825 clause only: "Key authorised withdrawal to Kubang Krian line; troops W of the Kelantan R ordered to complete demolitions and withdraw" (prasad:2824-2825); do not duplicate the Kota Bharu aerodrome demolition already on S01 (prasad:2829). Conf m. Also `def_men_basis`: "bns back to ~600 each, 10 Dec" (kirby1:3397).
**Recommendation:** apply.

**B2. S03** `c_losses`: if it omits the battalion figure, add 2/1 GR "550-odd men in action" at Asun, ~350 missing, 20-30 probably killed, 9 of 10 BOs lost (uk_ind:2-1GR strengths_casualties.csv, Bellers p78-79). Conf h (unit's own history, later).
**Recommendation:** apply if absent.

**B3. S06** `air` blank. Note: "RAF from Ipoh attacked Japanese convoys on the Simpang-Alor Star-Kepala Batas road 13-15 Dec" (maltby:1066-1067). Conf l (no day or hour): note, not a count.
**Recommendation:** add as a note.

**B4. S08** `att_tanks` blank. "n (none in Ando Det)": task organisation lists no tank unit (jacar:C14110570400@0389-0392); J tanks were with Kawamura (jacar:C14110570500@0412). Conf l-m.
**Recommendation:** fill. (J-tank context: A9.)

**B5. S09** `att_tanks` blank. "n (J 4 Gds had none)": I/4 Gds names only its own AT platoon (jacar:C14110707600@1292; jacar:C14110707700@1297); no J tanks in its tables (jacar:C14110708000@1308). Conf m.
**Recommendation:** fill "n". (Contradiction: A9.)

**B6. S10** `att_arty_note` supplement: J field artillery 2nd and 8th batteries, direct support and counter-battery 17:30-18:45 on 29 Dec (jacar:C14110571800@0592); "heavy enemy artillery from the Malim Nawar road" (jacar:C14110571800@0591); Prasad "guns of about five-inch calibre" (prasad:4116). Conf m. `att_tanks` "about 8" stays (kirby1:4286; wig10:431; prasad:4124).
**Recommendation:** add as a note.

**B7. S11** `att_tanks` add: "one medium-tank coy 6 Tk Regt (2nd Echelon) under Kawamura from 09:30 1 Jan; with Marudai Bn passed through Kampar 3 Jan (jacar:C14110571900@0630; @0657); Wigmore: 41 Inf 'supported by tanks and artillery' (wig10:461)"; no number (conf m for coy, l for number). `demolition`: "bridge ~3 km N of Kampar demolished on the withdrawal night 2/3 Jan; J engineers had a tank crossing ready 06:00 and rebuilt a bridge 08:00-15:00 3 Jan (jacar:C14110571900@0665)", time before 02:30 3 Jan, just after the stand end 21:00 2 Jan (conf m).
**Recommendation:** add both, with the date note. Not recommended: `def_men` J estimate "about 2,500-3,000" (jacar:C14110571600@0494), basis note only.

**B8. S12** `demolition` blank. "bridge ~13.5 km SE of Telok Anson on the Changkat Jong road found demolished by J afternoon 3 Jan; 3 Coy I/11 gathered bridging 13:30-16:00, crossed on foot beside it from ~18:00" (jacar:C14110584500@1336-1337). Conf m-h; time of the act unknown. `j_losses`: note only (jacar:C14110584500@1339).
**Recommendation:** add `demolition`.

**B9. S14** `att_arty_note`: "none: tank guns and MGs only; no J artillery or mortars reported against 2/1 GR" (uk_ind:2-1GR engagements.csv S14; Bellers p116-122), conf m. `air`: "n at 2/1 GR (Bellers)", conf m (position only, not sector-wide).
**Recommendation:** add both.

**B10. S16** `att_arty_note`: "I/4 Gds battalion-gun platoon (1 off + 28) with the point; J cites very heavy enemy artillery and mortar fire from S of the Klang River" (jacar:C14110709500@1368; jacar:C14110709100@1354; jacar:C14110708800@1343). Conf m. (J "many tanks": A9.)
**Recommendation:** add.

**B11. S17** `def_atk_guns`: "at least 3 AT guns lost (J capture claim, with 3 AFVs, 4 lorries)" (jacar:C14110584600@1392). Conf l-m.
**Recommendation:** add as a note.

**B12. S18** `att_tanks` "n" (uk_ind:2-12FF engagements.csv S18 rows 30 Dec; Condon p360-363); `att_arty_note` "J mortars on the beach posts and MGs; no guns reported" (same). Conf m. (no source recommendation)
**Recommendation:** add both. The 1,000-casualty J remark (Condon p364) is hearsay: not proposed.

**B13. S19** `att_tanks` "n" (engagements.csv S19 rows, tanks=n; Condon p365-372); `att_arty_note` "J mortars at the 3 Jan dusk assaults on 2/12 FF; no guns reported" (Condon p365-369). Conf m. (no source recommendation)
**Recommendation:** add both.

**B14. S20** `att_arty_note`: "J had no field guns at Kota Bharu; own artillery superior" (Condon p356/358; uk_ind:2-12FF engagements.csv FF07), conf m. `air`: "n (Condon)" (FF07 air=n; Condon p356), conf m. `j_losses`: "considerable" at the dawn attack 13 Dec, no number (events.csv 1941-12-13), conf l: note only.
**Recommendation:** add `att_arty_note` and `air`.

**B15. S21** `def_men_lo` 650 (2/12 FF "~650 (est.)" at Pasir Gajah 16 Dec, uk_ind:2-12FF engagements.csv FF09; Condon p357; basis engaged; hi 2,000 stays the J estimate), conf l. `att_arty_note` "J light gun ('2-inch') and mortars, jitter parties at Pasir Gajah 16 Dec" (FF09; Condon p357), conf m. `air` "2/12 FF train at Kuala Krai bombed on the morning of 18 Dec without a hit" (events.csv 1941-12-17; Condon p357-358), conf m. `c_losses` "~12 killed at Pasir Gajah 16 Dec (Hav Shingara Singh among them)" (strengths_casualties.csv 1941-12-16; Condon p357), conf h.
**Recommendation:** apply all four. (Start time: A5.)

**B16. S22** `att_men_lo` 150: the 2/30 narrative estimates the J party through the ambush at "roughly 150 to 200 strong" (awm52:2-30Bn@p33-51); basis engaged (defender's estimate); hi 1,200 stays (J: Mukaide Det). Conf l-m.
**Recommendation:** fill lo 150.

**B17. S24** `air`: "J aircraft continuously active 17 Jan bombing Batu Anam, Buloh Kasap, Segamat, Yong Peng and covering the Gemas-Labis road (awm52:HQ27Bde@p27); 18 Jan the 2/26 withdrawal bombed and machine-gunned along the route (awm52:2-26Bn@p147)", conf h. `att_arty_note` "J shelled Batu Anam 17 Jan" (awm52:HQ27Bde@p27), conf m.
**Recommendation:** add both.

**B18. S25** `air`: add the C side, "RAF believed to have machine-gunned the ~40 J power landing craft driven off the river mouth at last light 16 Jan" (awm52:2-15FdRegt@p210; "it is believed"). Conf l-m: note, not a count.
**Recommendation:** add as a note.

**B19. S28** `air`: add "also 22 Jan: Loyals bombed and machine-gunned while assembling (kirby1:5379)" (existing: 18 Jan). Conf m. Window 19 Jan 13:30 - 23 Jan 00:00 covers 22 Jan.
**Recommendation:** add.

**B20. S29 Batu Pahat** `att_men_lo` 354 (engaged, I/4 Gds seaborne block: "354 all ranks, 25 casualties in 11 days", jacar:C14110711100@1461; cr6 README summary; S16 convention), conf h for the figure, m for the fit. `att_men_hi` 2600 (S16 convention) conf l: report gives no III/4 Gds figure. `j_losses` stays (jacar:C14110711100@1461).
**Recommendation:** apply lo; hi only if you want the S16 convention repeated (your call).

**B21. S41 Holland Road arc** `def_men_lo/hi` 800/1100 supported: "by the morning of the 12th ... reduced to 800 all ranks. Attached ... about 200 survivors of 15th B[de]" (text:kirby#13080, p.400 note), engaged, conf h.
**Recommendation:** keep; add the citation. J table jacar:C14110616800@0722 not applied (fit unproven).

**B22. S42 Nee Soon** `j_losses` "3 tanks" rests on Kirby alone (kirby1:6850; prasad:6371 names the parent 80 A Tk Regt; compatible); no J-side figure found. Conf m.
**Recommendation:** no value change; note the C-side source.

**B23. S46** `def_atk_guns`: "1 sec A Tk guns (B Coy, 59 MP) + 2 armoured cars" (awm52:2-30Bn@p78), conf m. `att_arty_note` append: J infantry guns, 1 gun both crews destroyed by 3-in mortars, then 2, later 4 shelling the Sembrong bridge, "over 200 shells ... without one hit" (awm52:2-30Bn@p80-81), conf m. `air`: note only, no casualties from direct air attack (awm52:2-30Bn@p78). `att_tanks`: none for J; `alt_ja` "12-13 'tanks' = C carriers/armoured cars of 2 Loyals / 2/30" (awm52:2-30Bn log p.14; narrative p.78-88), conf l. (Date and `def_men_hi`: A1, A7.)
**Recommendation:** apply.

**B24. S52** `alt_ja` add: Kobayashi column beat ~100 enemy 5 km W of Paloh 17:00 23 Jan and reached Yong Peng 11:30 24 Jan (jacar:C14110573500@0917); the outflanking column, not a fight against 22 Bde. `att_units` J_9BDE;J_11INF stays (Ōmoto Bn is Kawamura's; bn number uncertain, see the jacar review items 1 and 8).
**Recommendation:** add. (Outcome: A2.)

---
## C. Unit and OOB fixes

**C1. Oka commander row, J_I_4GDS**
- Current: no `units/commanders.csv` row for J_I_4GDS (the only Oka there is Col Meinosuke Oka, 124 Inf, Borneo).
- Evidence: Lt-Col Oka (岡中佐) commanded I/4 Gds, the Cape Siar seaborne block in the Kunishi pursuit force (jacar:cr6_batu_pahat README; jacar:C14110711500@1476-1477; jacar:C14110711300@1466); `sa_lessons_1942aug` (jacar:C14060118100@1734). Conf h.
- **Recommendation:** add "Lt-Col Oka, I/4 Gds, from 15 Jan 1942" and close the "[For the user: identify ...]" note in `sa_lessons_1942aug`.
- Change if approved: `units/build_commanders.py` SUPPLEMENT (not by hand), then `python3 units/rebuild.py`.

**C2. Percival App. B (perc 4269-4296) OCR normaliser**
- Current: 55 oob_unresolved rows; every target id exists; ~34 high-value lines unresolved. Causes: trailing full stops, `Div.`/`Bde.` forms, `i` for `1`, `A I.F.` for AIF, `io` for 10, `22 A.I F.`, split `2/1 8`, `Mountaiin`.
- Options: (a) normaliser in `units/resolve.py` (strip trailing `.`, `i`/`l` before a digit -> 1, `io` -> 10, `A I.F.` -> AIF); (b) ~35 perc-scoped alias rows (source `perc`, lines 4260-4300) in `units/aliases.csv`.
- **Recommendation:** (a); it fixes the whole class. The top-40 table (34 to existing ids, e.g. row 20 -> `C_1MALAYABDE`, 30 -> `C_1MANCH`, 21/22 -> `C_1HAA`/`C_2HAA`, 55/56 -> `C_9DIV`/`C_11DIV`, 65 -> `C_22BDE`) is in `2026-12-19-search-conflicts.md` §4.
- Change if approved: `units/resolve.py`; re-run the OOB resolution.

**C3. Six rows that need new ids** (oob_unresolved row numbers)
- 164 "the 29th Field Battery"; 178 "the 2/9th Field Ambulance" (under `C_8AUSDIV`); 208 / 106 "344 / 501 Field Battery" (parent regiment not named); 44 / 45 "2/io Fd. Coy." / "2/15 Fd. Coy." (AIF field companies, no ids).
- **Recommendation:** create the ids (sub-unit ids; parent for 208/106 unknown, mark pending); add the aliases afterwards.
- Change if approved: `units/ext_defs.py` DEFS + `units/build_aliases.py`, then rebuild.

**C4. `C_FLTSQN` pools every RAF/RAAF squadron** (your call: model)
- Current: one id (units.csv:226); 3 of 25 cross-source conflicts (up to 580 km) are different squadrons: bpo01:37 "No. 62 Squadron" Butterworth vs supp-maltby mal02:53 Tengah (9 Dec); bpo01:10 Patani vs mal02:15 Kuantan (8 Dec); kir02:174 "453(F) Squadron" Butterworth vs mal02:115 Ipoh (13 Dec).
- Options: (a) tooling only: exclude `C_FLTSQN`/`C_RAF`/`C_RAAF` from conflicts in `search/make_reports.py`, or key on raw name; (b) split per squadron in units.csv (many new ids).
- **Recommendation:** (a) now (source proposal); (b) when squadron-level positions are needed.
- Change if approved: `search/make_reports.py` (see D1).

**C5. Takumi Det short-name fix**
- Current: `J_23BDE` = the detachment (units.csv:237, aliases `Takumi Det`/`WAMI Detachment`); `J_56INF` = 56th Inf Regt (units.csv:102, parent `J_23BDE`); `map_takumi/positions.csv` rows (`1/56i`, `6 Coy (II/56)`) correctly use `J_56INF`. Both tables are right at different echelons; units.csv:102 labels it "56 Inf (Takumi)", inviting 佗美支隊 -> J_56INF.
- Evidence: jacar:25army#2734; units.csv:237 note; aliases.csv:3101 (jm54 051:10-25, 078:8).
- **Recommendation:** relabel units.csv:102 as "56 Inf"; keep the detachment name on `J_23BDE`.
- Change if approved: label via `units/ext_defs.py`/`FIELD_FIX`, then rebuild.

**C6. Settled under-command (12 lines) vs parent change**
- Current: oob_conflicts rows where the corpus shows a temporary command or attachment, not a new parent; model as dated `under_command` (as `C_53BDE`).
- Lines: `C_2_12FF` to 8 Bde (wig07:100); `C_12BDE` to III Corps 14-18 Dec (kirby1:3813, 3866); `C_22AUSBDE` under Eastforce (wig11:221; perc:2174); `C_3_16PJB` to 53 Bde from 19 Jan (kirby1:5293, 5300); `C_2_29AIF` to 22 Aus Bde 9-10 Feb (kirby1:6410; the 12 Bde cell is a reader error); `C_2_30AIF` keep 27 Aus Bde (wig15:588); `C_2GORDON` to 27 Aus Bde from 13 Feb (kirby1:7018); `C_5_14PJB` to 8 Bde 10 Feb (prasad:6133/6145); `C_1_8PJB` 8 Bde until 10 Feb (prasad:6132); `J_15ENG`/`J_5FA`/`J_5RECON` to `J_11INF` (jm54:779); `C_2_18GARH` to 8 Bde 10 Feb (kirby1:6642, proposal); `C_7_6RAJ` keep 45 Bde (kirby1:5188; perc:4804); `C_272ATK` keep 9 Div (perc:4269; prasad:2950; "272" a slip for 273, kirby 3347).
- **Recommendation:** apply as date-scoped `under_command` rows; keep parents.
- Change if approved: `units/oob_timeline.csv`.

**C7. Corrections to parent**
- `C_EASTFORCE` parent -> `C_MALAYA` (wig11:221; perc:2174; not III Corps). `C_3_17DOG` date-scoped: 28 Bde in Jan (to check; prasad:4817), Massy Force from 12 Feb (prasad:6315; kirby1:6837). `C_85ATK` parent `C_18DIV` (wig16:105; kirby1:6625; kirby1:4414; needs one more source). `J_42INF`/`J_TKBN5` reversed: tank bn attached to 42 Inf (jm54:836; wig10:548).
- **Recommendation:** apply `C_EASTFORCE` and `J_42INF`; `C_3_17DOG` and `C_85ATK` only after the extra source (conf: not stated).
- Change if approved: `units/ext_defs.py` DEFS / `units/oob_timeline.csv`.

**C8. Hand rows for anaphora in strength_unresolved** (optional)
- prasad:4965 "the latter division" = `C_11DIV`; prasad:6200 = `C_22AUSBDE`; wig12:883 "Anderson's battalion" = `C_2_19AIF`; wig15:456 "Taylor's brigade" = `C_22AUSBDE`.
- **Recommendation:** add the four as hand rows (`units/strength_fix`-style); leave the other ~200 as reported figures.

---
## D. Conflicts fixes, by target file (tooling; nothing in shared tables)

**D1. `search/make_reports.py`** (conflicts report): skip `C_FLTSQN` (C4); skip pseudo-records from intention verbs (keep, hold, until: #4 kirby1:4904 / per03:181), negation (#21 wig10:575 "Instead of occupying"), subordinate clauses (#6 wig09:6) and headings (#24 perc:1607 'The Grik Road'). Real same-day movements (#3, 8, 12-14, 16-18, 20, 22, 23, 25) and artefacts #5, #10 need no fix.
**Recommendation:** apply.

**D2. `search/build_index.py` Tagger:** "X Road" must not tag place X (#7 prasad:3259 'the Patani Road'); heading-only place tags should not make pseudo-records (#24).
**Recommendation:** apply.

**D3. `units/build_aliases.py`:** extend the SUBHEAD sub-unit rule to "the company of ..." (#15 prasad:3810 'a company of 2 A and SH remained at Grik' = detached company).
**Recommendation:** apply.

**D4. Supp-fix copies of two index sentences** (genuine disagreements, third source sides with one):
- #11 kir07:56 (kirby1:6347 "Sungei Skudai area") vs Kluang (jm54:1063; `jacar:map_malaya_progress#7609`; wig14:595): copy with d=1942-02-01/02 and x_inf, or conf `l`.
- #19 jm54:1009 (jma02:395) "north side of YONPEN on the 22nd" vs `jacar:div5_cr_south#6608`, #6609, #6611: copy with d=1942-01-23/24, x_inf citing div5_cr_south#6609.
**Recommendation:** apply both.

**D5. Place seeds from unplaced positions:** `nasu_creek` (那須川) on the Sabak spit, acc 1.5 km, conf l (`jacar:kotabharu#7238` f.0774; `jacar:kotabharu#7196`; coordinates from Fig. 3 plan, not read); "creek island" = same area; Tg Berlayer SW Singapore W of Keppel Harbour, acc 1 km (`jacar:map_sg_island_progress#7644`). Thai-Kedah frontier, Selangor coast, Johore Strait NW: keep unplaced or give region ids (`kedah`, `selangor`, `johore_strait`) with a `relation=in` row.
**Recommendation:** add the two seeds; regions optional. 18 Div 8 Feb "PERUMA" (jm54:1230) stays out of the position set (unresolvable).

---
## E. Alias and place proposals (verified files)

**E1. Apply accept and modify rows in one batch**
- Files: `search/reports/alias_proposals_verified.csv` (58 rows: **55 accept / 3 modify**) and `search/reports/place_proposals_verified.csv` (58 rows: **32 accept / 18 modify / 8 reject**); each has `verdict`, `evidence`, `note`. Checks: id exists in units.csv, surface found in corpus, side/echelon agrees. Place accepts rest on a kana-to-romanisation check and presence in the cited item; Indochina and Thai places not checked against an atlas.
- Notable accepts: J_14ENG evidence is the Patani shipment list (jacar:div5_cr_landing#5870), which settles oob-check open question 2 against assigning 14th Ind Eng to Kota Bharu; J_12TRANS and J_25SIG are Takumi attachments at sub-unit level (jacar:kotabharu#7212).
- **Recommendation:** apply the 55 + 3 alias rows and the 32 + 18 place rows (modified values as in the files); skip the 8 place rejects (persons Brooke-Popham, Pulford, Babington, Murray-Lyon, Simmons; a gun, Czech/Bren; a ship, Prince of Wales, romanised as Repulse; アタップ = atap thatch, not Bedok).
- Change if approved: aliases to `units/aliases.csv` via `units/build_aliases.py`; places to the place seed; rebuild.

**E2. The 3 alias modifications**
- J_I_4GDS bare 第一大隊 must not be a global alias (scope it). J_5GDS Ⅱ/5Gi is a battalion (not the regiment). J_3AIR 第三飛行団 is the wing below 第三飛行集団 (jacar:div5_cr_singapore#6321).
- **Recommendation:** apply as modified in the file.

**E3. The 18 place modifications (brief)**
- Mostly route/compound strings (two places in one string) and parse errors: `コリス` = Koris airfield, not "SE"; `バツパハツト` = Batu Pahat, not "NW"; `バドー` = Batu near KL, not Batu Pahat; `ペランドツク` is a fragment of Bukit Pelandok. The remaining modifications are in the file.
- **Recommendation:** apply as modified in the file.

---
## F. 18D side-prior rule for `search/ja_units.py`

**F1. 18D / 18 Div: item-level side prior**
- Current: 223 `ja_ambiguous` records (393 lines); 142 are single-candidate (`5D`/`5 Div` -> `J_5DIV` 125; `8D`/`8 Div` -> `C_8AUSDIV` 8; `11 Div`/`11D` -> `C_11DIV` 7; `9 Div`, `56 Div` 1 + 1), so not ambiguous. 81 are genuine (`18 Div` 58, `18D` 23: `J_18DIV` or `C_18DIV`).
- Evidence: J operations reports by item: `div5_cr_singapore` 30, `singapore_attack_cr` 14, `div18_combat_report` 6, `singapore_summary` 6, `map_malaya_progress` 5, campaign_summary 2; British: `sg_defence_diagram` 7 ("18 Division, moved on the 13th"); mixed: `map_sg_island_progress` 7 (J "18 Div (Mutaguchi) ... Tg Murai", but "British formation labels ... 8D, 11D, 18D").
- **Recommendation:** add the rule: (1) a surface with one candidate is tagged without ambiguity, conf `m`; (2) 18D/18 Div: cue window first as now, else item prior `{sg_defence_diagram: C, intel_br_malaya_1941: C, lessons_malaya: C}`, other `jacar:` items J; (3) in a mixed item the 100-char window decides: 牟田口/Mutaguchi/Tg Murai/Sarimbun/crossing = J; 英/oval/British labels/town perimeter = C. Expected: 81 fall to ~10 genuinely mixed.
- Change if approved: `search/ja_units.py`, then rebuild the index.

---
## Not covered

- Stands whose blank fields were **not searched**: S32, S34, S35, S37, S38, S40, S42, S44, S45, S47-S53 (S42 and S45 got contradiction checks only, A3/B22; S52 got the Paloh check, A2/B24).
- Searches that found nothing (do not repeat) are listed at the end of `2026-12-19-search-gaps-S01-S28.md` ("Searches that found nothing") and `2026-12-19-search-gaps-S29-S56.md` ("Searches that found nothing / not done"). Also unresolved in the corpus (no dated source): the 8 Feb OOB reconstruction rows (`C_5FD`, `C_FMSVF`, `C_FMSVF_AC`, `C_9NF`, `C_135FD`, `C_148FD`, `C_88FD`, `C_80ATK`, `C_KAPISF`, `C_4_19HYD`, `C_1BAHAW`, 8 Feb `C_2_18GARH`); strength_unresolved/oob_unresolved rows with no resolvable referent (~60%).
