# Rule ledger

Every rule: its evidence, status, engine switch (once the simulator exists) and test. Status values:
`hypothesis` (proposed, not measured) · `calibrated` (fitted to data) · `design choice` (labelled, not measured) ·
`parked` (doubtful, kept with notes) · `retired`. Audit for binding constraints after each round.

| id | Rule (short) | Status | Evidence / target | Switch | Test | Notes |
|---|---|---|---|---|---|---|
| R-MAP-1 | Map is a road/rail network + off-road zones + coastal sea zones | hypothesis | Campaign channelled by roads; to test with the reference path | — | — | 2026-12-19 framing |
| R-TIME-1 | Daily turn, day + night phases | hypothesis | Pace data; stands: 6 of 7 broken positions broke at night → a night phase looks needed | — | — | |
| R-CBT-1 | Combat at a position resolves duration held + outcome (held / withdrew / broken / cut off) | hypothesis | analysis/stands (48 stands): median 30 h, IQR 12–50 h, max 174 h; held 3, withdrew 31 (forced 15 / flank-threatened 6 / planned 10), broken 7, cut off 5, surrendered 2 | — | — | |
| R-CBT-2 | J tanks vs C anti-tank capability modifies the result | hypothesis | stands: with tanks 9/17 ended broken/cut off/surrendered vs 1/12 without; tanks were stopped wherever AT guns were sited and firing → test a yes/no 'AT cover in action' term rather than a tank ratio | — | — | |
| R-CUT-1 | Cut-off mechanic: blocking force behind a road-bound unit | hypothesis | stands: all 5 cut-off stands had a road block, captured bridge or tanks in the rear; worst losses when ordered to hold while the rear was being cut | — | — | |
| R-BRG-1 | Bridge demolition vs repair race | hypothesis | demolition/repair times in sources | — | — | |
| R-AIR-1 | Air superiority track driven by airfields held | hypothesis | Maltby despatch (LG 38216) extraction | — | — | |
| R-WEAR-1 | C cohesion/fatigue; J supply strain | hypothesis | strength/loss timelines | — | — | |
| R-VIC-1 | Victory ladder: Singapore at ~70 days is a draw | design choice | History: 8 Dec – 15 Feb | — | — | |
| R-FOG-1 | Japanese envelopments hidden until contact | design choice | C intelligence poor (Kirby, Percival) | — | — | |
