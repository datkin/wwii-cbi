# Stand notes: map_campaign_progress (C14110770100 Sheet B; C14110770200 Sheet C)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.37): S25-S28 `alt_ja` clauses added (S27 notes and alt_ja items merged; S25 wording tightened to what the sheet shows); no time changed; the J_25ARMY loss row not written (a loss count, not an engaged strength) and the units.csv label renames left for the user; see `analysis/stands/CHANGELOG_jacar_map_campaign_progress.md`.

Times in stands.csv are Malaya; Sheet B and C give dates only (no times except 11:00 15 Jan = 09:30 Malaya).

## S27 Parit Sulong (45 Bde column trapped)
| field | current | proposed | evidence | priority |
|---|---|---|---|---|
| notes | – | add: "J: III/4 Gds on the Parit Sulong bridge from the evening of 20 Jan; pocket shown 21-22 Jan; 4 Gds main body S of the village" | C14110770100@0098 | B |
| alt_ja | – | "J sketch: block in place evening 20 Jan; annihilation 21-22 Jan" | same | B |

## S28 Bukit Pelandok defile (53 Bde)
| field | current | proposed | evidence | priority |
|---|---|---|---|---|
| alt_ja | – | "J: I/5 Gds at 'Pelandok' [?] facing Yong Peng 20-24 Jan" (end 24 Jan vs current 23 Jan 00:00) | C14110770100@0098 | C |

## S25/S26 Muar–Bakri
| field | current | proposed | evidence | priority |
|---|---|---|---|---|
| alt_ja (S25) | – | "J: 5 Gds (Iwaguro) advances across the Muar 11:00 JST 15 Jan (09:30 Malaya); I/5 Gds east from Muar 16 Jan" | @0100, @0099 | B |
| alt_ja (S26) | – | "J: fighting at Bakri 18-21 Jan (II/5 Gds; Ito Bn round the south)" | @0099 | C |

## For the user
1. units.csv labels J_5GDS "(Iwase)" and J_55INF "(Kiba)"; the maps write 岩畔 (Iwaguro) and 木庭 (Koba). Options: rename the labels /
   leave. Recommend rename.
2. Campaign totals (1,793 KIA, 2,772 WIA to Johore Bahru) could anchor the J loss calibration for the whole campaign before
   Singapore. Options: add to units/strength_manual.csv as an army-level row / keep in results only. Recommend a single army-level
   row (unit_id J_25ARMY, date 1942-01-31, action "landing to Johore Bahru", kind killed / wounded, conf high).
