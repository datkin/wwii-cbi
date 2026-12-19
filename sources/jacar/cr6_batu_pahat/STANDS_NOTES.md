# Proposed changes to `analysis/stands/stands.csv` from I/4 Gds combat report No. 6 (JACAR C14110710100 to C14110711600)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.32): S29, S30 and S26 changes applied (times corrected from the transcript); S29a not added (no British unit identified); the JM-54 clause and the derived after_loss strength row not written; see `analysis/stands/CHANGELOG_jacar_cr6_batu_pahat.md`.

These are proposals only. stands.csv has **not** been edited. Citations are `jacar:<ref>@<frame>`. Each item is **field: current → proposed**, followed by the evidence.

Times are Malayan, with the document's Tokyo time in brackets (Malaya = Tokyo − 1:30).

Priority:
- **A**: a fix or addition backed by the unit's own contemporary report.
- **B**: a unit or a note.
- **C**: a new stand candidate.

**Caveat:** this is a battalion report written on 26-27 Jan, within a day of the action. Its own figures are firm (Table 1, orders, the air log). Its claims about British losses and prisoners are inflated in the usual way: 80 prisoners in the table against ~7 named in the narrative.

## S29 Batu Pahat (15 Bde)

- **`att_units` (B):** `J_4GDS;J_GDSRECON;J_IGD` → **`J_4GDS;J_I_4GDS;J_III_4GDS;J_GDSRECON;J_IGD`**.
  - **J_I_4GDS:** the seaborne block in the British rear, 16-26 Jan (jacar:C14110710400@1409; jacar:C14110711100@1461).
  - **J_III_4GDS:** attacking Batu Pahat on 25 Jan (order 188, jacar:C14110711500@1490).
  - II/4 Gds belongs to S30.
- **`outcome_note` (A).** Add: "**J: I/4 Gds (354 all ranks, less 3 and 4 Coys) sailed from Malacca 20:00 [21:30] 15 Jan in 27 small craft, found Rengit impassable (mangrove) and landed unopposed at Cape Siar, 7 km SW of Batu Pahat, 06:30 [08:00] 16 Jan. It routed ~100 on the Siar road 09:20-10:00 [10:50-11:30] and dug in at Sungei Ayam Kechil, ~4 km S of the Batu Pahat-Koris (Ayer Hitam) road, 16-26 Jan. It cut the road only on 22 Jan, at Hill 160 (~8 km SE of Batu Pahat), 10:30-17:00 [12:00-18:30], then broke out back to its perimeter. It was supplied by air drop (ammunition 19 Jan)**" (jacar:C14110710400@1409; jacar:C14110710700@1415-1417; jacar:C14110710700@1438-1445; jacar:C14110711600@1494).
  - This is the J side of Kirby's "road to Ayer Hitam cut and reopened 22nd" (kirby1:5451-5494).
- **`j_losses` (A):** blank → "**I/4 Gds seaborne force 16-27 Jan: 6 killed (1 offr), 17 wounded (1 offr), 2 missing of 354; of these 3 killed, 13 wounded at Hill 160 on 22 Jan**" (jacar:C14110711100@1461; jacar:C14110710700@1447).
  - These are the rear-block battalion only. III/4 and the main body are not covered.
- **`c_losses` (B).** Add as a claim, low confidence: "**J (I/4 Gds) claims 16-26 Jan: 2 offrs + 78 men captured; 99 rifles, 4 MG, 1 heavy gun, 5 vehicles, 1 'tank' taken; Hill 160 22 Jan: 200+ casualties, 3 'tanks' knocked out by the AT platoon, 1 heavy gun position overrun**" (jacar:C14110711100@1463; jacar:C14110710700@1447; jacar:C14110710800@1449).
  - The "tanks" are probably carriers or armoured cars (3 Cav or the battalion carrier platoons); the British had no tanks in Malaya.
- **`att_arty_note` (B).** Add: "**J rear block had 2 bn guns (24 HE fired 16-27 Jan) and an AT platoon of 1st Indep AT Bn (17 men)**" (jacar:C14110711100@1462; jacar:C14110711100@1461).
- **`alt_ja` (B).** Add:
  - "**end: J (I/4 Gds) British withdrew from Batu Pahat and Hill 160 the evening of 26 Jan** (jacar:C14110710700@1448) vs coded 20:30 25 Jan (Kirby); the Koris-road flank may have been held a day longer."
  - "**J estimates: Batu Pahat ~3,000 (natives' report, 16 Jan), Koris ~1,000 with guns, Hill 160 ~1,000 white troops 22 Jan, ~20 AA guns at Batu Pahat**" (jacar:C14110710700@1420; jacar:C14110710600@1413; jacar:C14110710700@1425).
  - "**JM-54 names the seaborne battalion '2nd Battalion' landing near Senggarang 08:00 16th (JM-54 091.txt); the unit's own report is I Bn at Cape Siar.**"
- **`def_men_basis` (C, note only).** The J figure "~3,000 at Batu Pahat" (16 Jan) is close to the coded ~3,200+. No change.

## S30 Senggarang - Rengit road blocks

- **`att_units` (B):** `J_5GDS;J_4GDS` → **`J_5GDS;J_4GDS;J_II_4GDS`**. II/4 Gds, with 3 and 4 Coys of I/4 under command, was "in action at Senggarang since 11:00 [12:30] 25 Jan" (order 188, jacar:C14110711500@1490). On 26 Jan it was fighting "~100 enemy vehicles" there (order 304, jacar:C14110711400@1471; order 189, jacar:C14110711500@1492).
- **`alt_ja` (B).** Add: "**J: II/4 Gds at Senggarang from 11:00 [12:30] 25 Jan** (jacar:C14110711500@1490) vs Kirby's ambush of the 6 Norfolk column 08:00 25th; JM-54 credits the Senggarang cut to the Iwase pursuit unit (5 Gds) via Sri Gading" (order 187, jacar:C14110711500@1488).
  - Both J regiments' battalions were converging on Senggarang. Kirby's 08:00 contact may be the 5 Gds force, and II/4 arrived later in the morning.
- **`start`:** no change.

## S26 Bakri (date of the J attack)

- **`alt_ja` (A).** Add: "**4 Gds regimental telegram No. 142, received by I/4 Gds 11:00 [12:30] 18 Jan: 'the pursuit force has since early this morning been attacking the enemy near the Bakri T-junction'**" (jacar:C14110710700@1428).
  - A second telegram at 13:00 [Tokyo] says the Bakri enemy is "fairly stubborn" (jacar:C14110710700@1429).
  - This is a **contemporary Japanese record for 18 Jan**. It supports Kirby and the 2/29 diary against the printed date in the JACAR Bakri summary (night 19/20). It strengthens the case already made in `sources/awm52/2-29Bn/STANDS_NOTES.md`.

## S27 / S28

- No new J figures. Regimental order 277 (15 Jan) gives the Iwaguro pursuit force's axis Jasin-Tangkak-Muar-Bakri-Yong Peng (jacar:C14110711400@1468). This is consistent with the coded att_units. No change.

## Candidate new stand (C)

- **S29a Hill 160, Batu Pahat-Koris road, 22 Jan 1942** (J attack on the British line of communication; the British held).

  | field | value |
  |---|---|
  | place | ~8 km SE of Batu Pahat on the Ayer Hitam road (Hills 160 and 120); lat/lon to be resolved on the mosaic |
  | start | 1942-01-22T10:30 [12:00] |
  | end | 1942-01-22T17:00 [18:30] |
  | att_units | J_I_4GDS |
  | att_men | ~300 (354 less the aid party, 1 section and the wounded) |
  | def | British troops of 15 Bde/53 Bde on the Batu Pahat road (J: ~1,000, with artillery, mortars and "tanks"); the British identity is unknown, possibly British Bn or 5 Norfolk elements |
  | outcome | for the defender: **held** (the J attacker broke out after a counter-attack with carriers) |
  | j_losses | 3 killed, 13 wounded |
  | c_losses (claim) | 200+, 3 AFV, 1 gun |
  | flank_threat | y |
  | night | n |
  | sources | jacar:C14110710700@1438-1447; jacar:C14110711500@1484-1486 |

  It is a rare well-documented case of a cut-off battalion trying to close the road and failing against artillery and a mobile reserve.

## Rows for `units/strength_manual.csv` (proposed)

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_I_4GDS | 1942-01-16 | jacar:C14110711100@1461 | add | 354 | engaged | stated | h | seaborne force incl. attachments (20 offrs + 334 men); 3 and 4 Coys not included (left with II Bn); infantry-only 297 | 近衛歩兵第四聯隊第一大隊 |
| J_I_4GDS | 1942-01-27 | jacar:C14110711100@1461 | add | 329 | after_loss | derived | m | 354 − 6 killed − 17 wounded − 2 missing | 近衛歩兵第四聯隊第一大隊 |

## For the user

- **Which battalion was the seaborne block?** The unit's own report says I/4 Gds; JM-54 says the "2nd Battalion". The difference matters for the OOB placement of J_I_4GDS and J_II_4GDS on 16-25 Jan.
- **Where exactly did the force land?** Cape Siar (narrative) or 4 km S of Senggarang (telegram)? The narrative and the sketch maps agree on Siar. The gazetteer needs Cape Siar, Sungei Ayam Kechil and Hills 160/120.
- **What were the British "tanks" at Hill 160?** Unit diaries (2 Cambs, British Bn, 5 Norfolk) are not open (sources/uk_ind/README.md). A British source for the 22 Jan fight on the Ayer Hitam road would also identify the defender of S29a.
