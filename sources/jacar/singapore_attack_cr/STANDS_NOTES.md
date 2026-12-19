# Stand notes: III/114i Singapore combat report (PRELIMINARY, chunk 1 of 4)

Status: these notes come from the front matter only (C14110616400: force tables 0560-0564, enemy assessment 0565-0569,
orders 0575-0595). The day-by-day chapters (C14110616500 to C14110616900) have not been read yet. **The last chunk is to
turn these notes into proper proposals** in the house format (`field: current -> proposed`, priority A/B/C), after
reading the current rows and `units/strength_timeline.csv`. Times below are Tokyo time with Malaya (−1:30) in brackets.

## Mapping of the battalion's actions to stands (to be confirmed)

| date | III/114i action (Part 2) | enemy (J estimate) / enemy bodies found | likely stand | note |
|---|---|---|---|---|
| 9 Feb | strait crossing, Pt 140, 2 km SE of the "Karanji" river mouth (jacar:C14110616400@0560) | ~400 with mountain guns / 82 | S34 (NW beaches) or S35 | III Bn was Left Wing **reserve** in order Ko 45 (jacar:C14110616400@0594), but is credited with the Pt 140 fight, the objective of the left first line (1 Coy). |
| 10 Feb | Pt 85, 180[?]/280 m E of the 12-mile post on Jurong Rd (jacar:C14110616400@0561) | ~1,000 with mountain guns, many HMG/LMG / 218 | S37 (Jurong Line) | candidate `alt_ja` on defender strength and losses |
| 11 Feb | Pt 45 [145?], 1 km SW of Bukit Timah (jacar:C14110616400@0562) | ~700 Br/Aus with field/mountain guns and mortars / 102 | S39 (Jurong Rd MS 9 / Pt 138 / Sleepy Valley) | |
| 12 Feb | Pt 200, 500 m SE of the Reformatory School (jacar:C14110616400@0563, 0565) | ~1,000 Br/Aus with tens of guns, heavy guns, AT guns / 214; counter-attack "mostly Australian" | S41 (Holland Rd arc, 22 Aus Bde) | the Australian counter-attack fits 2/18 and 2/29 in the Holland Rd arc |
| 15 Feb | Pt 135, ~3 km NW of Empire Dock (jacar:C14110616400@0563-0564) | ~200 British with mountain and AT guns / 13 | S44 (Depot Rd - Alexandra) | "British ~200" may be 2 Loyals (S44 has ~130) |

## Points for the last chunk to check

- **S34/S35, artillery timing:** order Ko 45 planned the 18 Div artillery opening at 12:00 [10:30] on X day
  (jacar:C14110616400@0591). The 5 Div report has registration 15:00-17:00 [13:30-15:30] and preparation from 18:00 [16:30]. Look in
  C14110616500 for the actual start, and for when III Bn crossed and landed.
- **S34, air:** the 75th Air Regiment and 71st Independent Air Company supported 18 Div directly (jacar:C14110616400@0587). Compare with
  the `air` field.
- **S41:** the J force at Pt 200 was III/114i less 11 Coy, plus the 114i regimental-gun company main body, 2/12 Engr less
  1 pl, and 1 wire section (jacar:C14110616400@0563). The J attacker strength comes from annex 2-4 (in 616800).
- **Attacker strengths:** the personnel annexes 附表第二ノ一 to ノ五 should give III/114i strength per action. Put them in
  `strength.csv` and propose rows for `units/strength_manual.csv` (`J_114INF`; there is no battalion-level id, so
  list it as missing if needed).
- **Missing ids, provisionally:** III/114i, the 12th Engineer Regiment (18 Div), the 5th and 12th Independent Anti-tank
  Companies, the 18th Mountain Artillery Regiment, and the 75th Air Regiment. Check them against `units/units.csv`.

## For the user (preliminary)

- Should Japanese "bodies left" counts per action go into `c_losses` as `alt_ja`? The figures are 82, 218, 102, 214 and
  13. They are battalion-front counts, so only part of a stand's total.
