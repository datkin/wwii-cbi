# Changes from the JACAR review decisions (2026-12-19, stands v0.38)

The user approved every recommendation in `docs/review/2026-12-19-jacar-decisions.md` (47 items). This file records what was changed for
each item. `units/units.csv`, `units/strength_timeline.csv`, `units/commanders.csv`, `units/oob_timeline.csv` and `units/OOB_REPORT.md` were
regenerated with `python3 units/rebuild.py` from the edited sources (`units/units_proto.csv`, `units/ext_defs.py`, `units/build_aliases.py`,
`units/commanders_seed.py`, `units/build_commanders.py`, `units/strength_manual.csv`); `map/campaign/campaign.json` with
`python3 map/campaign/build_state.py`. `stands.csv` was edited with the Python csv module (column order, quoting and ASCII kept). No `start`,
`end`, `duration_h` or `outcome` changed; no new stand (next free id stays S57).

## 1. Changes

| # | change made | before → after |
|---|---|---|
| 1 | J_III_11 note (`units_proto.csv`) | '1/3 of regiment establishment (kirby app15 note 1)' → + '; battalion number disputed: III/11 in the landing table (jacar:C14110568700@0093) and the 5 Div Singapore report (jacar:C14110575000@1175); II/11 on the central report sketch (jacar:C14110572100@0771); Miyake (Dec) and Shiba (Jan) also named CO III/11' |
| 2 | 4 Gds commanders (`build_commanders.py` SUPPLEMENT, `commanders_seed.py`) | new row J_4GDS 'Col Masaki' from 1941-12-08 (jacar:C14110708200@1314; jawiki); Kunishi/Kokushi row 1941-12-08 → 1942-01-02, src + 'jacar:C14110709800@1375 (signs 9 Jan)' |
| 3 | J_MASAKI name and note (`ext_defs.py`) | '... 5 GDS nucleus)' → '... 4 Gds nucleus)'; note → 'Guards 4 Inf Regt + 1 FA bn + 1 engr coy + medical/water parts (jacar:C14110570400@0371); JM-54 "5th Guards nucleus" (jm54:582); under GOC 5 Div 15/18-25 Dec; direct Army control 12 Dec 1941' |
| 4 | J_5GDS label (`units_proto.csv`; `commanders_seed.py`) | short '5 Gds (Iwase)' → '5 Gds (Iwakuro)'; name → '5th Guards Infantry Regiment (Iwakuro [岩畔] Pursuit Unit; earlier label "Iwase")'; commander 'Col Iwaguro (Prasad: Iwakuro)' → 'Col Iwakuro (岩畔; also read Iwaguro)' |
| 5 | J_55INF 'Kiba' | no change |
| 6 | J_MUKAIDE label (`units_proto.csv`, `build_aliases.py`) | short 'Mukaide Det' → 'Mukoda Det'; name → 'Mukoda [向田] Detachment (Kirby: Mukaide; JM-54: Kouda)'; alias + `mukoda|mukaida` (no `aliases.csv` row changed) |
| 7 | J_PENANGDET note (`ext_defs.py`) | + '; 5 Div report: an inf bn less ~2 coys, sketch names the Kobayashi Bn (?/41) (jacar:C14110570400@0373)' |
| 8-10 | battalion identities, J_II_11, Nakajima thrust unit | no change |
| 11 | new unit J_III_114 (`ext_defs.py` DEFS) | 'III/114th Battalion', bn, inf, parent J_114INF, est 867, src jacar:C14110616500@0627, alias `iii/114|3rd battalion of the 114th`; `strength_manual.csv` rows 1942-02-09 (527) and 1942-02-13 (494) J_114INF → J_III_114, 'NOT the regiment: ' dropped |
| 12-16 | AT coys, air units, map ids, company/battery ids, S05 `att_men_hi` | no change |
| 17 | S04 `notes`, `sources` | + 'J: Okabe took the position N of the blown Kepala Batas bridge 03:00 13 Dec (04:30 T) (jacar:C14110570200@0305)'; jacar:C14110570200@0305 to `sources` |
| 18-20 | S09, S15 `end`, S15/S16/S11/S50 membership | no change |
| 21 | S29 `alt_ja`, `sources` | + "JM-54 p. 91: '2nd Battalion' landing near Senggarang 08:00 16 Jan (jm54:1014); the unit report is I/4 Gds' own"; `jm54:1014` to `sources` (the sentence index resolved in `extract/full/seg/jm54_all.sents.jsonl`, which the cr6 pass could not do) |
| 22 | S24 + C_4ATKAUS | no change (waits for the 2/4 A-Tk diary) |
| 23 | S51 `att_units`, `att_tanks` | '' → 'J_SAEKI;J_42INF'; '0' → 'unknown (a medium tank coy with the Saeki force, 0862)' |
| 24 | S52 outcome | `held` kept |
| 25 | S54 `att_units`, `sources` | 'J_5DIV;J_SUGIURA' → 'J_5DIV;J_SUGIURA;J_21INF'; jacar:C14110573600@0967 to `sources` |
| 26-39 | S26-S28/S18-S19 dates, S36 start, S40, S41 end, S43 end, S45/S49, S49 `att_men_lo`, S53, Pt 140/S44/Gillman, declined new stands, outcome checks, C14110709300, loss figures, readings | no change (as recommended); 37 (fetch the missing frame) and 39 (re-reads) stay open |
| 40 | R-MORT-1 (`docs/design/rule-ledger.md`) | statement 'J mortars out-range the C 3-in mortar, so C units cannot counter-mortar; per bomb the C 3-in is the more lethal' → 'J mortars out-range the C 3-in mortar (~4,000 vs ~1,600 yd); the C 3-in gets a strong close-defence fire bonus (more lethal per bomb, very effective at short range); neither side has counter-mortar fire'; evidence + jacar:C14110577600@1468, jacar:C14110577700@1498, jacar:C14110577700@1501 |
| 41-42 | spot-height and Batu Pahat gazetteer | no data change; gazetteer task (punch list 2) stays open |
| 43-47 | fuel container, MT42 fuel, rifle return, 'Oka Bn', L of C ids | no change; the logistics file already flags 43-45 as unresolved/not used and R-SUP-1 already holds both readings for 46 |

## 2. Side effects and checks

- **`analyse.py`:** `tanks()` returned 'yes' for any non-empty value not starting '0', so S51's 'unknown (...)' would have counted as tanks
  present. It now treats a value starting 'unknown' as unknown (only S51 has one). Headline: outcomes unchanged (held 5, withdrew_ordered 36,
  broken 7, cut_off 5, surrendered 3); duration median 27 h, IQR 10-49 h, unchanged; J tanks absent 15 → 14 stands (S51 moves to unknown);
  `att_units` coverage 55 → 56/56.
- **`strength_timeline.csv`:** 365 → 366 rows. Only intended changes: the two III/114i rows moved from J_114INF to J_III_114 (notes without
  'NOT the regiment: '), a J_III_114 establishment row (867, from `units.csv` est_men, as for the other battalion ids), and the J_III_11
  establishment row's note (copied from `units.csv`).
- **`commanders.csv`:** one new row (Masaki), Kunishi row re-dated, J_5GDS name changed. **`oob_timeline.csv`:** one new part_of row for
  J_III_114. **`campaign.json`:** labels only (J_5GDS, J_MASAKI, J_MUKAIDE); `map/campaign/dist/` not refreshed (it was already stale).
- STANDS.md: version line v0.38, v0.38 clause, v0.38 column in the headline table.
