# STANDS_NOTES: map_sg_island_progress (新嘉坡島攻略戦経過要図)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.36): S36 `alt_ja` start clause added (start kept 21:00); S43 and S34 no change; no strength rows; see `analysis/stands/CHANGELOG_jacar_map_sg_island_progress.md`.

Times in Malaya time with Tokyo in brackets. Citations `jacar:C14110793700@<frame>`.

## S36 Kranji - Causeway (27 Aus Bde) - priority B
- alt_ja (start): currently "J landing 20:15 (Tokyo 21:45; jacar:C14110761400@0954) vs Kirby" ->
  add: "J map 新嘉坡島攻略戦経過要図: Guards main body (西村主力) crossing bar W of the Causeway marked 2245 9/2月 =
  21:15 Malaya (jacar:C14110793700@1859); this agrees with Kirby's ~21:00 rather than with 0954's 20:15."
- Evidence: the time is written beside the Guards' crossing bar in the Strait W of the Causeway (frame 1859, repeated
  on 1860/1863). Two Japanese sources therefore differ by an hour; keep `start` 21:00.

## S43 Pasir Panjang ridge (1 Malaya Bde) - priority C
- No change proposed. The map's coast-road bars are dated 13th (Pasir Panjang village / Buona Vista), 14th (Pasir
  Panjang estate) and 15th (Tg Berlayer) (jacar:C14110793700@1866). The 14th line short of the Gap/Bukit Chandu supports
  singapore_summary's note that Hill 226 fell on the 14th, i.e. that the stand's `end` (13 Feb 20:00) may be a day early.
  Needs the map check already noted there.

## S34 / Ubin (pointer, no change)
- Landing times 22:40 (00:10 [?] Tokyo, 18 Div) and 22:50 (00:20 Tokyo, 5 Div) agree with singapore_summary.
- Ubin feint: 00?5 8 Feb Tokyo (0035-0055 [?]) - compatible with singapore_summary's 00:45 8 Feb Tokyo.

## For the user
- Question: S36 start - two Japanese records disagree (0954 says 21:45 Tokyo; this map 22:45 Tokyo).
  Options: (a) keep Kirby 21:00 and log both in alt_ja; (b) move start to 20:15. Recommendation: (a).
