# 獨立自動車第四十二大隊第一中隊 行動詳報・陣中日誌, Jan-Feb 1942
(Independent Motor Transport Battalion No.42, 1st Company: Action Reports no.3 and no.4 and War Diary no.5)
Issuer: 1st Coy, 42nd Indep. MT Bn (15th Army transport). Dates: 1 Jan - 28 Feb 1942. Archive refs C14110628900 (2pp file cover),
629000 (39pp), 629100 (57), 629200 (50), 629300 (42), 629400 (50), 629500 (50), 629600 (14); 304 pages. Stamped CAPTURED AT HUMBOLT 3 May 44.

Status: PAGE MAP + LOGISTICS FIGURES ONLY (prioritised cut 2026-12-19); not transcribed in full.

## Structure (from contents pages 29000 p2, 29100 p2)
- C14110629000 (frames 0552-0590): 行動詳報 第三号, 1-31 Jan, coy level: 概要 p3-4, weather/terrain p4, diary p5-30, 附録 其一 運行表 p31-33,
  其二 輸送状況一覧表 p34, 其三 中隊長及部隊行動概見表 p35-38, 其四 行動車輛及燃料消費統計表 p39 (assignments by thumbnail).
- C14110629100 (0591-0646): 別冊 第一小隊行動詳報, Jan: summary p3-7, daily diary p8-45 (each day has a vehicles/men/tons/veh-km/fuel block), 運行表 p46-48,
  輸送状況一覧表 p49-52 (A3 split), 行動概見表 p53-57.
- C14110629200-629300 (0647-0736): 行動詳報 第四号, 1-28 Feb: summary 29200 p3-7, diary 29200 p8-29300 p28, 運行表 29300 p29-31,
  一覧表 p33-36, 概見表 p37-41.
- C14110629400-629600 (0737-0850): 陣中日誌 第五号 (war diary), Feb; sketch map 29400 p26 (town); tables 29500 p18-20, 24, 37; charts 29600 p1, 3-5.
Frames for 29200 onward are inferred from printed frame counters and may be off by one on A3-split pages.

## Malaya/Singapore relevance and value
Medium. This is 15th Army line-of-communication lorry transport: Bangkok to Taiping (late Jan), then Taiping-Sungei Patani-Ipoh shuttles
(ammunition, sick, fuel drums, stores), and in Feb the post-fall (Singapore?) period. Valuable for lift per truck-day, daily vehicle availability,
crews, fuel per km and the 運行表 shuttle charts, not for combat. Singapore-period content (Feb) is unread.

## Pages read for figures (110-120 dpi)
29000 p2, p3, p4, p7; 29100 p14, p20, p38; 29200 p1, p3 (illegible hand-lettered, no figures). All others thumbnail only (35 dpi).
NOT read: 29000 p34-39 tables, 29100 p46-57 tables, 29300 p29-41 tables, all Feb diary pages, all of 29400-29600.

## Suggested next
1. C14110629100 p8-44 (daily vehicle/fuel/load blocks): the Jan series; and 29100 p50-57 totals.
2. 29000 p34-39 and 29300 p33-41 (monthly summary tables incl. 其四 fuel statistics) to resolve the fuel unit; then 29400-29500 for Singapore-period tasks.
Outputs: page_map.csv, logistics.csv (6 rows), LEDGER_NOTES.md.

## Progress (2026-12-19, low-hanging-fruit pass)
- **Fuel settled: 0.26 L per vehicle-km.** Frame 0604 re-read at 250 dpi: 輸送延距離 二八〇〇粁, 所要燃料 七二八立 (728 L, not 7280).
  All 14 daily blocks read give fuel/veh-km = 0.259, so it is a planning norm, not measured. logistics.csv and LEDGER_NOTES.md corrected.
- `transport_daily.csv`: C14110629100 pp.13-35 (frames 0603-0625) read at reduced scale: daily blocks 6-24 Jan 1942 (14 blocks,
  1st Pl / Yamamoto platoon of 299th Ind MT Coy, Taiping base, shuttles Sungei Patani ↔ Taiping, plus Ipoh, Port Weld, Bukit Mertajam).
  Totals: 193.5 t in 123 truck-days = **1.57 t per truck-day**, 272 km per truck-day (round trip ~280 km).
- Remaining: pp.36-44 (frames 0626-0634, 25-31 Jan blocks; the 27 Jan block is in logistics.csv, its fuel 6555 should read ~655);
  task text for 6, 11, 13 Jan is on the facing pages 0602, 0608, 0611 (not read).
