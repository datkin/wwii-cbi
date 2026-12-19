# Stands table: changes from the 5th Division landing combat report (2026-12-19, stands v0.25)

Applies the proposals in `sources/jacar/div5_cr_landing/STANDS_NOTES.md` (JACAR C14110567800 to C14110569500, 5th Division
『馬來上陸作戰戰鬪詳報』, 25 Nov - 8 Dec 1941) to `stands.csv`. Also adds the report's embarkation strengths to `units/strength_manual.csv`.
Not committed. The pass starts from v0.24 (`CHANGELOG_review_2026-12-19.md`).

**Conventions.**
- **Citation.** `jacar:<ref>@<frame>`. Every citation used in a changed field was also appended to that stand's `sources`, with no
  duplicates. `wig08:357` was already in S05 `sources`.
- **Times.** Malaya time, with Tokyo time (as the report writes it) in brackets. Malaya = Tokyo − 1:30 (`TOKYO_TIME_AUDIT.md`). No `start`
  or `end` changed.
- **Scope.** The report ends at 20:00 Tokyo on 8 Dec and records **no contact with British troops**. It supplies Japanese composition and
  context for S03, S05 and S08. It does not supply the actions themselves.
- **Strength figures.** All figures are **planned embarkation figures** (tables dated Nov 1941 / 10 Nov 1941), not counts after landing.
  The stands' `att_men` fields were therefore not changed. The figures are in `notes` and in `strength_manual.csv`.
- **Editing.** "Add" proposals were appended with "; ". Nothing was removed or rewritten. `stands.csv` was edited with the csv module
  (QUOTE_MINIMAL, `\n`); an unchanged file round-trips byte-identically (checked first). The text is ASCII ("Ando", "Bannang Sata").
- **Outcome.** No proposal touched `outcome`, and none changed.

**Options chosen.**
- S05 `att_men_lo/hi` kept at 2600/2600, the 42i figure. The detachment figure is in `notes`; see section 3, item 1.
- The "Thai resistance cost time" lesson went into S03 `alt_ja` only. It was proposed for S03/S04, and S03 is the first frontier
  fight, so repeating it in S04 would only duplicate it.
- The J air-target plan went into S05 `alt_ja`, as proposed.
- The proposal's 5 Div losses row (`J_5DIV`, empty `men`, `after_loss`) was folded into the note of the `J_5DIV` 8,180 row. A
  strength row with no number would add an empty line to the timeline.

**Totals.**
- **Field changes:** 10, in 3 stands (S03, S05, S08). 7 are content changes and 3 are `sources` additions.
- **No new stand.** The Sadao candidate is deferred (section 3).
- **Unchanged:** no time, duration or outcome changed. No unit id was added to `def_units`/`att_units`. All unit ids used exist in
  `units/units.csv`.
- **Conflicts:** 1 conflict recorded in `alt_ja` (S05 tanks).
- **Strength:** 7 strength rows added.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S05 | att_tanks | light tanks (2 coys light tanks per wig08:357) (kept) | + J: one coy 1 Tk Regt with the Ando Det, 73 men, 10 light tanks (embarkation table; jacar:C14110568700@0089; jacar:C14110568800@0109) | jacar:C14110568700@0089;jacar:C14110568800@0109 |
| 2 | S05 | att_arty_note | 1 field battery (wig08:357); artillery-supported attack 08:30 12 Dec (kept) | + J: III/5 FA less one battery (258 men, 20 vehicles embarked) + 5th Indep QF (AT) Gun Coy (120 men) with the Ando Det (jacar:C14110568700@0089; jacar:C14110568800@0109); a battalion less one battery is two batteries, consistent with Wigmore's 1 field battery in action | jacar:C14110568700@0089;jacar:C14110568800@0109 |
| 3 | S05 | notes | Moorhead estimated 3 J battalions (kirby1:3336). lat/lon not… (kept) | + att_men 2600 kept as the 42i figure: 42i embarked 2,703 men (44 vehicles) and lost 18 killed and 37 wounded against Thai troops at Patani on 8 Dec (…@0089; …@0228), so about 2,650 on 9 Dec; the whole Ando Det ground element was ~4,000 (5D part 3,539 + attached 474, excluding air units; …@0091); Ando Det: landed N of Patani and Tepha 03:00 8 Dec (04:30), fought Thai troops from 05:10 (06:40) and disarmed an infantry regiment and the police; Patani airfield taken 12:30 (14:00), Tepha 17:30 (19:00); barges could beach only at high tide; first raiding party left Patani 16:30 (18:00) 8 Dec for the Bannang Sata ferry on the Betong road, main body to leave before dawn 9 Dec (…@0062; …@0066-0067), i.e. the J head was on the Betong road ~40 h before this stand's start; the plan told Ando to send a party ahead at once to hold the communications N of Betong (…@0116) | jacar:C14110568700@0089;jacar:C14110569500@0228;jacar:C14110568700@0091;jacar:C14110568300@0062;jacar:C14110568300@0066-0067;jacar:C14110568800@0116 |
| 4 | S05 | alt_ja | (empty) | tanks: J landing tables 1 coy / 10 light tanks with the Ando Det (…@0089) vs Wigmore 2 coys light tanks (wig08:357); a second coy may have joined later (this source ends 8 Dec); J plan: air reconnaissance and bombing targets included enemy forces moving north on the Patani - Betong road (jacar:C14110569000@0145), i.e. the J expected a British advance on this axis | jacar:C14110568700@0089;wig08:357;jacar:C14110569000@0145 |
| 5 | S03 | notes | Classic tank shock vs untried Indian troops; … (kept) | + Saeki force (5 Recon less 3rd Coy) embarked 354 men, 14 vehicles, 8 armoured cars and landed with a mountain-gun platoon and an engineer platoon (jacar:C14110568700@0093; jacar:C14110568800@0107); the 581 of Table 2 includes attachments made after the landing (3/1 Tk etc.); 5 Recon losses before contact with the British (vs Thai troops, 8 Dec): 2 wounded (jacar:C14110569500@0228) | jacar:C14110568700@0093;jacar:C14110568800@0107;jacar:C14110569500@0228 |
| 6 | S03 | alt_ja | break: J Asun 17:20-17:40 … (kept) | + why a frontier fight: 5 Div lessons, Thai resistance on 8 Dec cost time, let the British cross into southern Thailand and frustrated the plan to cross the frontier at one bound into Kedah (jacar:C14110568500@0078) | jacar:C14110568500@0078 |
| 7 | S08 | notes | Water-borne outflanking on the Perak River … (kept) | + 42i was the whole Ando Det infantry: 3 bns, 2,703 embarked (jacar:C14110568700@0089); 27th Bridging Materiel Coy (250 men, 100 boats) was with the Ando Det from the landing (jacar:C14110568700@0089; jacar:C14110568800@0109): relevant to the Perak River rafts of 20 Dec | jacar:C14110568700@0089;jacar:C14110568800@0109 |
| 8 | S05 | sources | kirby1:3322-3342;…;awm52-2-3mt:dec-p130-131 (kept) | + jacar:C14110568700@0089;jacar:C14110568800@0109;jacar:C14110569500@0228;jacar:C14110568700@0091;jacar:C14110568300@0062;jacar:C14110568300@0066-0067;jacar:C14110568800@0116;jacar:C14110569000@0145 | |
| 9 | S03 | sources | kirby1:3653-3674;…;bellers:p334 (kept) | + jacar:C14110568700@0093;jacar:C14110568800@0107;jacar:C14110569500@0228;jacar:C14110568500@0078 | |
| 10 | S08 | sources | kirby1:4080-4086;kirby1:4152-4160 (kept) | + jacar:C14110568700@0089;jacar:C14110568800@0109 | |

In the table, `…@NNNN` abbreviates the full citation shown in the source column. The field holds the full form.

**Evidence checked in `transcript.md`.**
- 42i 2,703 / 44 vehicles, 1/1 Tk 73 men / 10 light tanks, III(-9)/5A 258 / 20, 5 TAs 120 / 4, 27 BK 250 men / 100 boats, and
  5D part 3,539 + attached 474: frames 0089-0091.
- 5So(-3) 354 / 14 vehicles / 8 armoured cars: frames 0093-0095.
- Ando Det OOB (42i, one coy 1 Tk, III/5 FA less a battery, 5 Indep QF Gun Coy, 27 Bridging Materiel Coy) and Saeki force OOB: frames
  0107-0113.
- Ando times: 04:30, 06:40, 14:00, 19:00, raiding party 18:00 Tokyo (frames 0062, 0066-0067).
- Air targets: frame 0145. Casualty table: frame 0228. Lessons: frame 0078.
- **Frame-level caveat.** The transcript gives the OOB as one block, frames 0107-0113. The citations `@0109` (Ando Det) and `@0107`
  (Saeki force) are the frames the notes give. The text is confirmed, but the exact frame within that range is not.

## 2. Conflicts recorded in `alt_ja`

| stand | existing value (kept) | Japanese value | note |
|---|---|---|---|
| S05 | `att_tanks`: 2 coys light tanks (wig08:357) | 1 coy, 73 men, 10 light tanks with the Ando Det at embarkation (jacar:C14110568700@0089) | A second company may have joined after 8 Dec. The report ends that evening. The current Japanese figure is also in `att_tanks` with a "J:" prefix, following the S03 pattern. |

## 3. Not applied / for the user

1. **S05 `att_men_hi`: regiment or detachment?**
   - Question: should `att_men_hi` count the Ando Det rather than 42i?
   - Options:
     - (a) keep 2600 (42i);
     - (b) raise `att_men_hi` to ~3,500-4,000.
   - Ando Det ground element: 5D part 3,539 + attached 474 = ~4,000 embarked (jacar:C14110568700@0091). That total includes the bridging
     company, transport, medical and the airfield parties, which were not all forward at the Ledge position.
   - Recommendation: **(a) keep**. `att_units` is J_42INF, and the other figures are planned embarkation figures, not a count of
     the force in contact. Option (b) would also be inconsistent with S08, which uses 2600 for the same detachment.
   - Exact change if (b) is chosen: S05 `att_men_hi` 2600 → 4000, appending to `notes` "att_men_hi = Ando Det ground element embarked
     (jacar:C14110568700@0091)".
2. **New stand "Sadao / frontier road, 8-9 Dec 1941" (C).** Not added, by instruction.
   - This item has no British-side contact. Its only evidence is a Japanese intelligence report of a British mechanised column with
     armoured cars passing Sadao at about 10:30 (12:00 Tokyo) on 8 Dec (jacar:C14110568300@0064; jacar:C14110568400@0073), and Saeki's
     head 7 km S of Hat Yai at 16:30 (18:00) (jacar:C14110568300@0065).
   - `sources/jacar/div5_cr_north/STANDS_NOTES.md` proposes the same stand as **S03a**: contact 21:30 8 Dec, ~200 British-Indian with 5
     light armoured cars against J_SAEKI (jacar:C14110570200@0261-0262).
   - Recommendation: decide it in the div5_cr_north pass. Cite this item's @0064 and @0073 there for the noon sighting.
3. **S03 / S04 `alt_ja` Thai-resistance lesson.** Applied to S03 only (row 6). S04 is not changed, to avoid repeating the clause. If
   you want it in S04, the exact change is to append the same text to S04 `alt_ja` and jacar:C14110568500@0078 to S04 `sources`.
4. **S06 / S07.** No change, as the notes say. 9 Bde was 11i less II Bn and 41i less I Bn at the landing (jacar:C14110568800@0107).
   This is context only.

## 4. `units/strength_manual.csv` and the strength timeline

Seven `action=add` rows were added. All are dated 1941-12-08, with kind `reported`, basis `stated` and conf `m`. Each `note` says
the figure is a planned embarkation figure. `unit_raw` is transliterated, because the file is ASCII. The only column for numbers
is `men`, so tanks and vehicles are in `note`.

| unit_id | men | src | note (short) |
|---|---|---|---|
| J_42INF | 2703 | jacar:C14110568700@0089 | Ando side, 44 veh; less 18 k 37 w at Patani 8 Dec (@0228) |
| J_41INF | 2621 | jacar:C14110568700@0093 | main body, 50 veh; 13 k (3 offrs) at Singora; 3,4 Coys + half 1 MG Coy under Army HQ from 8 Dec (@0070) |
| J_11INF | 2464 | jacar:C14110568700@0093 | main body, 50 veh; incl. III Bn (less 8,9 Coys) 472; 1 k 4 w |
| J_III_11 | 472 | jacar:C14110568700@0093 | Ichikawa Det core; Ichikawa Det planned ~1,000[?] with attachments (@0115) |
| J_5RECON | 354 | jacar:C14110568700@0093 | less 3 Coy (33 men with Ando); 14 veh + 8 armoured cars; 2 w |
| J_1TK | 450 | jacar:C14110568700@0093 | less 1 coy, 40 tanks; + 1 coy 73 men 10 light tanks with Ando (@0089) |
| J_5DIV | 8180 | jacar:C14110568700@0095 | **not the division total**: 5D units in the Singora convoy only; Ando side 3,539 (@0091); 2nd flight 1,070 (@0083); division losses 25 Nov - 8 Dec 33 k, 45 w, 14 died of disease, 1 missing (@0228) |

**Timeline rebuild.** `strength_timeline.csv` was rebuilt with the exact `build_strength.py` command from the brief, over the landed batches.
- The file went from 352 to 359 data rows. The diff against the saved copy shows exactly these seven rows added (J_11INF, J_1TK,
  J_41INF, J_42INF, J_5DIV, J_5RECON, J_III_11, all 1941-12-08), and no other line changed.
- `strength_unresolved.csv` is unchanged.
- The existing `establishment` rows for the same units and date are kept: J_42INF 2600, J_41INF 2600, J_11INF 2600, J_III_11 867,
  J_5DIV 15342 and J_1TK 57 tanks.
- **Effect:** the timeline now has two figures for these units on 8 Dec, establishment and planned embarkation.

## 5. Effect on `analyse.py`

- The only change in its output is the `alt_ja` fill count, which rises from 24/54 to 25/54 (S05).
- Outcomes, durations, quartiles and the cross-tables are unchanged.
- `STANDS.md` does not paste the field-fill counts, so no table was regenerated. Only the version line changed (v0.24 → v0.25).
