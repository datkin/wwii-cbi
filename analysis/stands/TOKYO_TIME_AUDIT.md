# Tokyo-time audit: Japanese-source times elsewhere in the project (2026-12-19)

Report only. Nothing outside `analysis/stands/` and `docs/design/` was edited.

**Question.** The JACAR battle summaries give Tokyo time (UTC+9); Malayan civil time in 1941-42 was UTC+7:30, so Malaya = Tokyo − 1:30.
Are Japanese-source times elsewhere in the project Tokyo time without being marked as such, and how many timed records does that touch?

## Verdict

All the Japanese sources checked keep Tokyo time. None of them marks it in its own data files; one consumer
(`map/campaign/build_state.py`) already converts the JM monographs, as an unverified assumption.

| source | timed records | clock times | Tokyo time? | marked in the data? | read by build_state.py |
|---|---|---|---|---|---|
| JM-54 (`extract/runs`, src `jm54`) | 224 | 119 | **yes, verified** (below) | no (`t` is the raw string) | yes: shifted −1:30, flagged "low confidence" |
| JM-107 (`extract/runs`, src `jm107`) | 116 | 56 | **yes, verified** | no | yes: shifted, same flag |
| `sources/jawiki/j_unit_events.csv` (after *Senshi Sōsho*) | 36 of 113 rows have a clock time in `detail_en`/`quote_ja` | 36 | **yes** (Jitra and Kota Bharu checks) | no | date only; clock times deliberately ignored (docstring says so) |
| `sources/marei_sensen/events.csv` (1942 correspondents' book) | 46 of 114 rows have `time` | ~25 | yes for the army's times (two rows say 日本時間); one row (Kulim, an internee's diary) may be local | 2 rows only | no |
| `sources/jacar/*/events.csv` | 672 rows | ~400 | yes (Kota Bharu Table 1: 「時刻ハ日本標準時刻トス」) | `time_malaya` column in slimriver, bakri, singapore_summary and the diary's `itinerary.csv`; **missing** in jitra (27 clock times), kotabharu (32), the diary's merged `events.csv` (284) and `orders.csv` (102) | no |

Commonwealth sources are local time (Wigmore says so: wig07:50; Percival, Prasad and Wigmore give the ceasefire as "2030 British /
local, 2200 Japanese time": perc:3681, prasad:6730, wig17:294).

## Evidence that JM-54 and JM-107 are Tokyo time

| event | JM figure | Malayan figure | fit at −1:30 |
|---|---|---|---|
| *Repulse* sinks, 10 Dec | JM-107: 14:03 | 12:33 (British accounts) | exact |
| Kota Bharu first landing, 8 Dec | JM-54: 02:15 (jm54:429); JM-107: signal 01:30 | Percival 00:25, Wigmore ~00:30 | 00:45 / 00:00 |
| Kota Bharu town taken, 9 Dec | JM-54: by 14:00 (jm54:646) | JACAR 14:00 JST (Table 1 says JST) | same clock |
| Jitra advanced position, 11 Dec | JM-54: enemy retreating 20:20 | JACAR 20:20 JST; Kirby S04 start 20:30 | 18:50, before the main position |
| Kuala Krai taken, 19 Dec | JM-54: 21:00 (jm54:649-650) | JACAR 21:00 JST | same clock |
| Percival signs, 15 Feb | JM-54: 19:50 | British accounts ~17:15-18:10 | 18:20, close; ceasefire 2200 J = 2030 local in Percival, Prasad, Wigmore |

So `build_state.py`'s assumption is right and can be promoted from "low confidence" to verified. The three ends in
`stands.csv` that had been copied from JM-54 / JACAR in Tokyo time (S01, S03, S21) are corrected in v0.1.

## What build_state.py gets wrong or misses

1. **17 JM clock times are not parsed** and fall back to 12:00 ("none"), so they are neither timed nor shifted:
   `2400` / `about 2400` / `2400 of the 8th` (4; the Singapore crossing, which is 22:30 Malaya on the 8th), `0020 of the 9th`,
   `1200 hour` / `1600 hour` (2), ranges `1314-1316`, `1327-1328`, `1350-1354` (5, the *Repulse* / *Prince of Wales* attack),
   `between 0330 and 0930`, `between 0920 and 2010`, `about 2 hours from 1600 X day to 1800`, `lost contact at 0435`.
   The regex in `parse_time` is anchored and requires hour < 24.
2. **3 JM clock records cross midnight** when shifted (00:00-01:29 Tokyo): `parse_time` handles the datetime correctly, but the
   record's `d` (and the search index's dates) stay on the Tokyo day.
3. **165 JM records use words** (dawn, evening, night, "toward evening"). These are solar, so they need no shift; `PART` maps them to
   fixed Malayan hours, which is right.
4. **jawiki clock times are discarded.** Safe (no date errors: the one early-morning time, Kota Bharu 01:35, stays on the same day
   after shifting), but 36 usable times are lost. One jawiki date disagrees with JACAR by more than the time zone: Kuala Krai
   "occupied 08:00 20th" (jawiki J_56INF) against JACAR "completely taken 21:00 19th".
5. **Other Japanese time sources are not read at all** (marei_sensen, JACAR CSVs). If they are wired in later they need the same shift.
6. Commonwealth texts that quote a Japanese time (Kirby and Wigmore occasionally cite "Japanese records") cannot be found
   automatically; the stands table had twelve such values (three ends, nine notes), all now converted. Expect a handful elsewhere.

## Estimate of records affected

- In the extraction pipeline: **~175 JM clock times** (119 JM-54 + 56 JM-107), of which 158 are already shifted by build_state.py and
  17 are mis-parsed as untimed. Plus 3 date-boundary cases. About 1.5% of the 10,648 records, but 11% of all clock-timed records
  and most of the Japanese-side ones.
- In source tables not yet in the pipeline: 36 jawiki, ~25 marei_sensen, ~445 JACAR (jitra, kotabharu, diary events and orders)
  clock times stored as Tokyo time without a Malayan column.

## Suggestions for build_state.py

1. Keep `JM_SHIFT = −1:30`, but change the flag text from "unverified, low confidence" to "Tokyo time (verified against *Repulse*
   sinking, Kota Bharu landing, Jitra and Kuala Krai), shifted −1:30", and the quality from `clock_jm_shifted` low to normal.
2. Make the shift a property of the **source**, not of `src.startswith("jm")`: a small table `TOKYO_SOURCES = {jm54, jm107, jawiki,
   marei, jacar_*}` so that any Japanese source wired in later is shifted by default, and Commonwealth sources never are.
3. Extend `parse_time`: accept `2400` (→ 24:00 = next day 00:00 before the shift, i.e. 22:30 Malaya the same day), `HHMM hour`,
   `HHMM of the Nth`, and ranges / `between A and B` (use the start for attacks and landings, the end for captures, as `jawiki_time`
   already does). That recovers the 17 lost JM times.
4. After shifting, re-derive the day from the shifted datetime and use it for the record's day bucket (3 records today).
5. Use jawiki clock times, shifted, with the same quality as JM, instead of discarding them; keep the date-only fallback.
6. In `sources/jacar/`, add `time_malaya` to jitra, kotabharu and the diary's `events.csv` / `orders.csv` (the diary README says the
   column exists; it does not), so that no consumer has to remember the shift.
