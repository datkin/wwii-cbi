# Stands table: changes from the J map of the Singapore island operation (2026-12-19, stands v0.36)

Applies the proposals in `sources/jacar/map_sg_island_progress/STANDS_NOTES.md` (JACAR C14110793700, 'Shingaporu-to koryakusen keika yozu' (Singapore
island operation progress sketch), frames 1859-1870, a dated sketch of the J lines and crossings) to `stands.csv`. Not committed. The pass
starts from v0.35 (`CHANGELOG_jacar_singapore_attack_cr.md`).

**Conventions.** As in the earlier JACAR passes: `jacar:<ref>@<frame>` citations, appended to the stand's `sources` without duplicates;
Malaya time with Tokyo in brackets ("T", Malaya = Tokyo - 1:30); Commonwealth values kept and the J account in `alt_ja`; "add" = append with
"; "; csv module, byte-identical round-trip checked; ASCII only (the map title transliterated). No `start`, `end`,
`duration_h` or `outcome` changed. No unit id added.

**Evidence.** `transcript.md` lines 54-55 (frame 1859): 'Nishimura shuryoku' (Nishimura main body), hatched bar in the Strait W of the Causeway with
'2245 9/2 [gatsu]' = 22:45 9 Feb Tokyo = 21:15 Malaya; the proposal says the time is repeated on 1860/1863 (not re-read).

**Options chosen.**
- **S36 start kept 21:00**; the map time logged in `alt_ja` beside the existing 20:15 (J landing report, 0954), Kirby 21:00 and the I/4 Gds
  X-hour 21:30 (v0.34) clauses. Of the three J times, two (map 21:15, I/4 Gds plan 21:30) sit with Kirby.
- **S43:** no change, as proposed (the coast-road bars dated 13th, 14th and 15th are evidence for the open map check on S43's end and the
  Hill 226 question, already noted in S43 `alt_ja`).
- **S34 / Ubin:** pointer only, no change (landing times 22:40 and 22:50 and the Ubin feint agree with the existing clauses).

**Totals.**
- **Field changes:** 2 in 1 stand: S36 2 (`alt_ja` append, `sources`).
- **New stands:** none. Next free id stays S57.
- **Conflicts:** 1 recorded in `alt_ja` (section 2).
- **Strength:** no rows; timeline rebuilt with the prescribed command, 365 rows, identical to v0.35.
- **analyse.py:** output identical to v0.35. STANDS.md: version line, v0.36 clause, a v0.36 column ('unchanged') in the headline table, one
  row in 'Conflicts between sources'.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S36 | alt_ja | start: J landing 20:15 (Tokyo 21:45; jacar:C14110761400@0954... (kept) | + start: J map 'Shingaporu-to koryakusen keika yozu' (Singapore island operation progress sketch): the Guards main body (Nishimura) crossing bar in the Strait W of the Causeway marked 22:45 9 Feb T = 21:15 Malaya (jacar:C14110793700@1859; repeated on 1860, 1863); agrees with Kirby's ~21:00 and the I/4 Gds X-hour 21:30 rather than with the 20:15 of the J divisional landing report (0954); start kept 21:00 | jacar:C14110793700@1859 |
| 2 | S36 | sources | (kept) | + jacar:C14110793700@1859 |  |

## 2. Conflicts recorded in `alt_ja`

| stand | coded / Commonwealth value (kept) | J values | where |
|---|---|---|---|
| S36 | start 21:00 9 Feb (Kirby) | J map 21:15 (22:45 T, jacar:C14110793700@1859); J divisional landing report 20:15 (21:45 T, 0954); I/4 Gds X-hour 21:30 (plan) | `alt_ja` |

## 3. Not applied / for the user

1. **S36 start.** Two J records disagree by an hour (0954: 21:45 T; this map: 22:45 T). Options: (a) keep Kirby's 21:00 and log both in
   `alt_ja` (done); (b) move `start` to 20:15 (duration 7 -> 7.75 h, rounded 8). Recommendation: (a): the map, the I/4 Gds plan and Kirby
   agree within 30 min.
2. **S43 end.** The map's coast-road bars (13th Pasir Panjang village / Buona Vista; 14th Pasir Panjang estate; 15th Tg Berlayer,
   jacar:C14110793700@1866) suggest the ridge was not all taken on the 13th, so S43's end (20:00 13 Feb) may be a day early. No change;
   needs the map check already open in S43 `alt_ja`.

## 4. Strength rows

None. `strength_timeline.csv` rebuilt with the prescribed command: 365 rows, no diff.
