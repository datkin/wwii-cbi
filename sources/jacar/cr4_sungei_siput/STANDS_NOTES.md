# Proposed changes to `analysis/stands/stands.csv` from I/4 Gds combat report No. 4 (Sungei Siput, 26-27 Dec 1941)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.30): S09 changes applied except `night` (kept n); S09a not added; the derived after_loss strength row not written; the Masaki/Kunishi question left for the user; see `analysis/stands/CHANGELOG_jacar_cr4_sungei_siput.md`.

These are proposals only: stands.csv has **not** been edited. Citations use `jacar:<ref>@<frame>`. Stand times are Malayan civil time
(= Tokyo − 1:30); Tokyo time is given in brackets. Each item gives **field: current → proposed**, then the evidence.
Priority: **A** = a number or time from the unit's own account; **B** = adding a unit or a note; **C** = a new stand candidate.
Source caveat: a battalion's own report. Its losses and ammunition tables are reliable; its enemy strengths are estimates and its tank-kill
claims may double-count.

## S09 Chemor (north of Ipoh)

**A**
- `att_units`: J_4GDS → **J_I_4GDS;J_4GDS**. The whole action of 26 Dec and the morning of 27 Dec was fought by I/4 Gds less 4 Coy; "on the
  26th the battalion fought entirely alone"; from mid-27th one platoon of regimental 37 mm AT guns and in the evening one 15 cm howitzer
  battery joined (jacar:C14110707700@1297). Keep J_4GDS for the regiment arriving on the 27th (regt orders 29-31, jacar:C14110708200@1319-1327).
- `att_men_lo` / `att_men_hi`: 2600 / 2600 → **548 / 2600**. Lo = I/4 Gds engaged, 28 officers + 520 men (jacar:C14110708000@1306);
  hi = the regiment, which was not all engaged.
- `j_losses`: 'at heavy cost' (kirby1:4267) → **"I/4 Gds 26-27 Dec: killed 1 off + 12, wounded 2 off + 32, missing 0 = 47 of 548 engaged
  (jacar:C14110708000@1306); Kirby 'at heavy cost' (kirby1:4267)"**.
- `start`: 1941-12-26T14:00 → **1941-12-26T12:00**. First contact at the south end of Sungei Siput 13:30 Tokyo (12:00 Malaya)
  (jacar:C14110707600@1274); battalion deployed by 15:30 (14:00 Malaya) (jacar:C14110707600@1276). Kirby's "afternoon 26th" is compatible.

**B**
- `alt_ja`: add "**I/4 Gds report: forward position S end of Sungei Siput 26 Dec, enemy ≥1,200-1,300 with 7-8 field guns, a dozen+ mortars,
  several tanks, Indian mechanised (jacar:C14110707500@1273); night attack 24:00 (22:30 Malaya) found it evacuated, enemy to 2nd line N of
  Chemor (jacar:C14110707600@1282); 27 Dec ~1,000 with 2 tanks and a 'railway gun' at an unnamed village 4-5 km N of Chemor, attacked 07:30
  (06:00), village taken 08:30 (07:00), 3-tank counter-attack ~09:00 (07:30) beaten by grenades and regt AT guns (3 'tanks' claimed);
  80 Indian POW 13:30 (12:00); 3 Coy fought ~100 at 15:00 and ~50 at 18:30; battalion withdrawn 20:00 (18:30) to move SE of Ipoh
  (jacar:C14110707600@1283-1293); regt order 30: enemy ~600 'mixed black and white', 4 guns, 3 mortars (jacar:C14110708200@1321)**".
  Enemy strength estimate (2,400 in `def_men_hi`) is consistent with J's 1,200-1,300 forward + ~1,000 second line.
- `notes`: add "C armour: J reports 'several tanks' (probably armoured cars/carriers) on both days and a counter-attack by 3 on 27 Dec
  (jacar:C14110707600@1292). J heavy artillery: one 15 cm howitzer battery (野戰重砲兵第六中隊 [unit id unknown; 3 HFA?]) fired evening 27 Dec and is
  credited with forcing the withdrawal south of Ipoh (jacar:C14110707700@1297)". The `att_arty_note` field (empty) could take: "**1 bn-gun pl
  (Type 92, 18 rds fired); regt 37 mm AT pl from mid-27th; 15 cm how bty evening 27th**" (jacar:C14110708000@1307; C14110707700@1297).
- `night`: n → **y (partial)**. The 24:00 night attack on 26 Dec found the position empty; C withdrawal on both nights. Optional.
- `c_losses`: add "J claims 80 POW (Indian stragglers, 27 Dec) and captured 65 rifles, 8 LMG, 7 SMG (jacar:C14110708000@1308)". Consistent with
  Kirby's 4/19 Hyderabad company surrounded.
- `sources`: add `jacar:C14110707600@1274-1293;jacar:C14110708000@1306-1308`.

**Missing unit ids:** none needed for the proposals (J_I_4GDS exists). The 15 cm battery and the regimental AT gun platoon have no ids; not
proposed for units.csv (support elements).

## Candidate new stand (C): Sungei Siput forward position, 26 Dec

Only if the user wants S09 split (see "For the user"). All fields:
`stand_id` S09a; `name` Sungei Siput (forward position N of Chemor); `axis` trunk; `place` S end of Sungei Siput village, trunk road and railway;
`lat,lon` 4.82,101.07 [approx., S end of Sungei Siput town]; `start` 1941-12-26T12:00; `end` 1941-12-26T22:30; `duration_h` 10.5;
`def_units` C_12BDE (battalion not identified in J; J: "Indian mechanised"); `def_men_lo/hi` — / 1300 (J estimate ≥1,200-1,300);
`def_atk_guns` —; `prep` hasty; `def_state` tired; `att_units` J_I_4GDS; `att_men_lo/hi` 548/548; `att_tanks` 0;
`att_arty_note` 1 bn-gun platoon; `air` —; `flank_threat` none (J turning movement by 3 Coy did not get round); `river_or_defile` n;
`demolition` bridge S of village demolished (jacar:C14110707400@1271); `outcome` withdrew_ordered; `outcome_note` attack stalled by artillery
and mortar concentrations by 16:30 Malaya; C withdrew to 2nd line N of Chemor just before the J 22:30 night attack; `c_losses` —;
`j_losses` part of 47 (S09 total); `cut_off_men` 0; `night` y; `sources` jacar:C14110707300@1269-C14110707600@1282; `conf` m.

## Strength rows for `units/strength_manual.csv`

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_I_4GDS | 1941-12-26 | jacar:C14110708000@1306 | add | 548 | engaged | stated | h | 28 off + 520 men; less 4 Coy; incl. bn gun pl, 10 regt signals, 2 interpreters | 近衛步兵第四聯隊第一大隊 |
| J_I_4GDS | 1941-12-27 | jacar:C14110708000@1306 | add | 501 | after_loss | derived | m | 548 − 47 killed and wounded at Sungei Siput-Chemor | 近衛步兵第四聯隊第一大隊 |

## For the user

1. **Who commanded 4 Gds in December?** This report's regimental orders (26-27 Dec) are signed 正木大佐 Col MASAKI; jawiki has Masaki to 2 Jan
   1942 and Kokushi from 2 Jan; the Klang report (cr5) has Kokushi on 9-11 Jan. `units/commanders.csv` line 177 has "Col Kunishi (Prasad: Kokushi)
   from 1941-12-08" (Kirby App 15). Options: (a) add Masaki 1941-12-08 to 1942-01-01 and start Kokushi 1942-01-02; (b) leave, note conflict.
   **Recommendation: (a)**, citing jacar:C14110708200@1314 and jawiki; Kirby's chart is a later snapshot.
2. **Split S09?** Options: (a) keep S09 as one 32-h stand with J times in alt_ja; (b) split into S09a Sungei Siput (26 Dec, 10.5 h) and S09 Chemor
   (27 Dec). **Recommendation: (a)** for now: the C order of battle by day is not known from this source, and the duration statistic for one
   brigade delaying position is what the model uses.
3. **Outcome** (not proposed for change): J saw the British go back twice without being broken; consistent with `withdrew_ordered`.
