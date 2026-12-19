# Changes from the AWM52 review decisions (2026-12-19, stands v0.24)

The user approved every recommendation in `docs/review/2026-12-19-awm-decisions.md` (26 items). This file records what was changed for
each item. `units/units.csv`, `units/aliases.csv`, `units/strength_timeline.csv` and `units/oob_timeline.csv` were regenerated with
`python3 units/rebuild.py` from the edited sources (`units/ext_defs.py`, `units/units_proto.csv`, `units/strength_manual.csv`).
`stands.csv` was edited with the Python csv module (column order, quoting and ASCII kept; `duration_h` recomputed, rounded half-to-even).

| # | change made | before → after |
|---|---|---|
| 1 | C_65BTY name, parent and note (`ext_defs.py` DEFS) | name '65th Battery (Australian anti-tank/field battery with the 2/29th at Bakri)' → '65th Field Battery, 2/15th Field Regiment AIF (25-pdr)'; parent C_8AUSDIV → C_2_15FD; note 'supported 2/29th Bn at Bakri 17-19 Jan 1942' → 'formed 30 Dec 41 from B Tp 29 Bty and D Tp 30 Bty (awm52-2-15fd:p184); under 45 Ind Bde at Muar, Bakri and Parit Sulong 15-22 Jan 1942; supported 2/29th Bn at Bakri 17-19 Jan 1942'. Consequence: `oob_timeline.csv` C_65BTY part_of C_8AUSDIV → C_2_15FD |
| 2 | C_MERRETT note (`ext_defs.py` DEFS) | 'Lt-Col Merrett (2/26 Bn)' → 'Maj R.O. Merrett (2/20 Bn, OC A Coy); composite 2/19-2/20 force, 9-11 Feb 1942; wounded night 10/11 Feb (awm52-2-20:p25-26)' |
| 3 | `ALIAS_EXT` rule for 2/10 Fd Coy added before the 2/12 catch-all | `aliases.csv`: '2/10th Field Company', 'The 2/ 10th Field Company', 'about 150 survivors of the 2/10th Field Company', 'the 2/10th Field Company' C_2_10FD → C_2_10FDCOY; `strength_timeline.csv` C_2_10FD,1942-02-09,200,wig15:191 → C_2_10FDCOY. Consequence: the oob records of those names (wig13:32, wig14:358, wig15:191, wig16:17) moved from C_2_10FD to C_2_10FDCOY in `oob_timeline.csv` |
| 4 | `ALIAS_EXT` rule for 2/12 Fd Coy added before the 2/12 catch-all | `aliases.csv`: '2/12th Field Company', 'Engineers of the 2/ 12th Field Company', 'the 2/ 12th Australian Field Company' C_2_12FF → C_2_12FDCOY; `oob_timeline.csv` wig14:357 C_2_12FF → C_2_12FDCOY; no strength row changed |
| 5 | C_350BTY note (`units_proto.csv`) | '' → 'HQ RAA has 350 Fd Bty as "135[sic] Fd Regt RA" (awm52-raa:feb-p79) and "7[?] Fd Regt RA" (awm52-raa:p.144); regiment unresolved, parent kept'; parent C_11DIV kept |
| 6 | C_16ATK note (`units_proto.csv`) | 'parent not in OOBs' → 'parent not in OOBs; not the Australian 16 A/Tk Bty of 2/4 A-Tk Regt (Jemaluang, Dec 41; awm52-2-19 dec-p.119, dec-p.148), which is C_4ATKAUS' |
| 7 | skip | none |
| 8 | three ids added (`ext_defs.py` DEFS, no alias pattern) and six rows in `strength_manual.csv` | `units.csv` + C_8DIVAASC (parent C_8AUSDIV), C_8DIVAMSP (parent C_8DIVAASC), C_2_3RESMT (parent C_IIICORPS); `strength_timeline.csv` + C_8DIVAASC 1941-12-06 82 and 1942-02-15 1907; C_8DIVAMSP 1941-11-29 189 and 1942-01-31 201; C_2_3RESMT 1941-10-04 396 (reported) and 471 (establishment). The Amn Sub Park rows were proposed with id C_8DIV_AMNSUBPARK and conf 'high'/'med'; written with C_8DIVAMSP and conf h/m, the codes the file uses |
| 9 | C_JVE added (`ext_defs.py` DEFS, no alias pattern, so 'johore volunteer' strings still resolve to C_FMSVF); S35 `def_units` | `units.csv` + C_JVE (parent C_MALAYA, 'parent not verified'); S35 `def_units` '...;C_2_10FDCOY;C_2_15FD' → '...;C_2_10FDCOY;C_2_15FD;C_JVE' |
| 10 | skip | none |
| 11 | keep | S36 `outcome` withdrew_ordered unchanged |
| 12 | S41 `outcome`; reason appended to `notes`; a pointer appended to `outcome_note`, whose earlier clauses said 'outcome kept' | held → withdrew_ordered. `notes` + 'outcome was held; changed to withdrew_ordered (review 2026-12-19, item 12): parts of the arc were lost to attack before the ordered withdrawal (...), which fails the definition of held; the western sub-sector was not split off'. Counts: held 6 → 5, withdrew_ordered 33 → 34 |
| 13 | keep | S37 unchanged |
| 14 | keep | S35 `outcome` unchanged |
| 15 | keep | S25 `outcome` broken unchanged |
| 16 | keep as one stand | S39 unchanged |
| 17 | do not add | no new stand |
| 18 | confirm | S23, S27, S31, S33, S34, S53, S54 unchanged |
| 19 | S48 `def_units`; `notes` | 'C_22AUSBDE;C_2GORDON;C_2_26AIF;C_2_30AIF;C_2ASH;C_2_10FD;C_88FD' → 'C_22AUSBDE;C_2GORDON;C_2ASH;C_2_10FD;C_88FD'; `notes` + '2/26 and 2/30 removed from def_units (passed through the bridgehead; awm52-2-26:p143-144; awm52-2-30:p19-20; awm52-27bde:p51-52)'. No engineers added |
| 20 | keep | S37 `def_units` unchanged |
| 21 | S47 `start`, `duration_h`, `notes` | start 1942-01-18T18:00 → 1942-01-21T11:00; duration_h 174 → 109; `notes` + 'start was 18:00 18 Jan (Kirby, the line becoming the front; kirby1:5263-5266)' |
| 22 | S41 `start`, `duration_h`, `notes` | start 1942-02-11T12:00 → 1942-02-11T05:00; duration_h 35 → 42; `notes` + 'start was 12:00 11 Feb (Kirby, kirby1:6814-6816)' |
| 23 | `STANDS.md` Method, bullet after 'Time' | + '**Diary reliability.** ...' as worded in the item |
| 24 | confirm declined | no new stand |
| 25 | `docs/design/rule-ledger.md` Evidence column | appended, as hypothesis evidence without parameters: R-TIME-1 J foot speed 2-3 mi at the run (notes-p57), companies by bicycle (notes-p52; notes-p65), halts of 'some hours' after a success (notes-p72); R-FOG-1 visibility in rubber a few hundred yd, jungle nil (notes-p51), target distance 100-150 yd (notes-p73); R-WEAR-1 two drivers on trips over 100 mi (notes-p119). No status changed (R-FOG-1 stays `design choice`, R-TIME-1 and R-WEAR-1 `hypothesis`); R-CA-1 not added |
| 26 | leave open | none |

## Effect on `analyse.py`

- outcomes: held 6 → 5, withdrew_ordered 33 → 34 (broken 7, cut_off 5, surrendered 3 unchanged).
- duration: median 28 h, quartiles 11.75 / 28 / 51.25 unchanged; max 174 → 132 (S47 Mersing 109 h is no longer the longest; Batang
  Berjuntai 132 h is). No duration bin changed. Cross-tables move by S41 (held → withdrew in each row it falls in: tanks `unknown`, flank `none`, `hasty`,
  `singapore`, `1942-02`, night `n`, `exhausted`) and by the S47 duration in the medians of its rows (e.g. `coastal_landing` upper quartile 73 → 62).
- Tank, night and attacker-strength headline lines unchanged.

## Effect on `map/campaign/campaign.json` (`build_state.py`)

- units 206 → 208 (C_2_10FDCOY and C_2_12FDCOY now have positions from the re-resolved names); C_65BTY name and parent updated.
- moves 326 → 325; modelled unit-days 2077 → 2073; units with positions 193 → 195. The four new unit ids have no positioned record.
