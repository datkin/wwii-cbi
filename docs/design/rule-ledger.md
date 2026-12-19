# Rule ledger

Every rule: its evidence, status, engine switch (once the simulator exists) and test. Status values:
`hypothesis` (proposed, not measured) · `calibrated` (fitted to data) · `design choice` (labelled, not measured) ·
`parked` (doubtful, kept with notes) · `retired`. Audit for binding constraints after each round.

| id | Rule (short) | Status | Evidence / target | Switch | Test | Notes |
|---|---|---|---|---|---|---|
| R-MAP-1 | Map is a road/rail network + off-road zones + coastal sea zones | hypothesis | Campaign channelled by roads; to test with the reference path | — | — | 2026-12-19 framing |
| R-TIME-1 | Daily turn, day + night phases | hypothesis | Pace data; night actions in stands table | — | — | |
| R-CBT-1 | Combat at a position resolves duration held + outcome (held / withdrew / broken / cut off) | hypothesis | analysis/stands | — | — | |
| R-CBT-2 | J tanks vs C anti-tank capability modifies the result | hypothesis | stands: duration vs att_tanks, def_atk_guns | — | — | |
| R-CUT-1 | Cut-off mechanic: blocking force behind a road-bound unit | hypothesis | stands: cut_off_men, C losses by cause | — | — | |
| R-BRG-1 | Bridge demolition vs repair race | hypothesis | demolition/repair times in sources | — | — | |
| R-AIR-1 | Air superiority track driven by airfields held | hypothesis | Maltby despatch (LG 38216) extraction | — | — | |
| R-WEAR-1 | C cohesion/fatigue; J supply strain | hypothesis | strength/loss timelines | — | — | |
| R-VIC-1 | Victory ladder: Singapore at ~70 days is a draw | design choice | History: 8 Dec – 15 Feb | — | — | |
| R-FOG-1 | Japanese envelopments hidden until contact | design choice | C intelligence poor (Kirby, Percival) | — | — | |
