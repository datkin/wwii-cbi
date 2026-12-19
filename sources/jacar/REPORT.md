# JACAR Japanese army records: coverage report (2026-12-19)

41 items, 7,397 pages, were downloaded through the `/content/` URLs (all sha256 checks OK against `sources/url_registry.csv`;
PDFs in `cache/uploads/jacar/<item>/`, not in git). Six items transcribed in earlier sessions (jitra, kotabharu, slimriver, bakri,
singapore_summary, campaign_summary_to_31jan) and two maps processed under `map/` (map_malaya_geog_1m -> `map/jp_geog_1m/`,
map_sg_25k -> `map/sg25k/`) are not counted here.

Each item folder follows the house format: `README.md` (status, contents, progress notes for continuation), `page_map.csv`
(`ref,pdf_page,frame,date,type,legibility,summary_en`), and where transcribed `transcript.md` plus `events/forces/results/orders/
strength.csv`; maps add `positions.csv` (not georeferenced), lessons items `lessons.csv`, MT diaries `logistics.csv`.
Citations are `jacar:<ref>@<frame>`. Times are given as written (Tokyo) and as Malaya time (Tokyo - 1:30).

**Scope decision.** The pass began as a full extraction. Part-way through, with the usage limit in view, the user chose a
prioritised cut (2026-12-19): full transcription for the combat reports, the map items, the lessons/doctrine group and the
British-intelligence study; page map plus logistics figures for the MT diaries; page map only for everything else. Page maps
marked `[thumb]` were classified from 30-40 dpi contact sheets, not read.

## Coverage

Status: **full** = every page transcribed; **full\*** = transcribed, but some sketches, signal tables or ration tables were
summarised rather than transcribed (a completion pass is wanted); **partial** = transcription stopped part-way (README has the
resume point); **map+fig** = page map plus logistics figures; **map** = page map only.

| Group | Item | Pages | Status | Legibility (page-map counts) | Notes |
|---|---|---:|---|---|---|
| Combat reports | div5_cr_landing | 236 | full\* | good 174, fair 39, poor 8 | 5 Div, 25 Nov - 8 Dec 41; also logistics.csv |
| | div5_cr_north | 255 | full\* | fair 234, good 15, poor 4, illeg 2 | 9-25 Dec 41 |
| | div5_cr_central | 318 | full\* | fair 279, good 30, poor 7, illeg 2 | 26 Dec - 12 Jan |
| | div5_cr_south | 227 | full\* | good 196, faint 17, fair 9, poor 3 | 13 Jan - 1 Feb |
| | div5_cr_singapore | 246 | full\* | good 242, fair 2, illeg 2 | 2-15 Feb; also logistics.csv |
| | cr4_sungei_siput | 76 | full | good 43, fair 31, illeg 2 | I/4 Gds CR 4 |
| | cr5_klang | 66 | full | good 44, fair 21, illeg 1 | I/4 Gds CR 5; C14110709300 (frame 1361) missing from the registry |
| | cr6_batu_pahat | 96 | full | fair 89, good 4, poor 1, illeg 2 | I/4 Gds CR 6 |
| | cr7_singapore_island | 156 | full | good 152, fair 3 | I/4 Gds CR 7 |
| | div18_combat_report | 23 | full | good 19, fair 2 | 18 Div outline |
| | singapore_attack_cr | 229 | full | good 125, fair 102, poor 1, illeg 1 | III/114 Inf, 1-15 Feb |
| Maps | sg_defence_diagram | 17 | full | good 14, fair 2, illeg 1 | positions.csv |
| | map_sg_island_progress | 16 | full | fair 13, good 2, illeg 1 | positions.csv |
| | map_campaign_progress | 17 | full | good 16, fair 1 | positions.csv |
| | map_malaya_progress | 12 | full | fair 5, good 3, poor 3, illeg 1 | positions.csv |
| | map_takumi | 8 | full | good 8 | positions.csv |
| | map_sg_dispositions | 12 | full | fair 9, good 3 | positions.csv |
| | photos_johore_strait | 9 | full | poor 4, good 2, fair 1, illeg 2 | air photos |
| | sa_offensive_maps | 54 | partial | good 51, poor 2, illeg 1 | sheets F and L done, K partly |
| Lessons, doctrine | doctrine_koredake | 98 | full | good 96 | lessons.csv |
| | lessons_malaya | 244 | partial | fair 194, good 44, poor 3, illeg 2 | ~156 pp done; resume C14110578100 p.37 (frame 1614), 88 pp left |
| | sa_lessons_1942aug | 164 | partial | good 163, illeg 1 | ~78 pp done, ~86 left |
| | weapons_opinions | 106 | map | typeset | Singapore heavy-mortar section (items 94-106) first |
| Intelligence | intel_br_malaya_1941 | 274 | partial | fair 149, good 124 | frames 0001-0029 and part of the 610700 map |
| Unit diaries | diary_11inf_3coy_1941nov_dec | 339 | partial | | segments 583500-583600 transcribed; strength return 1288-1289 transcribed; 583700-584200 otherwise page map only; merged strength series in 11inf_3coy_1942/strength_series.csv |
| | diary_11inf_1bn_gun_1942jan | 545 | partial | | segment 596700 transcribed; 596800-597800 (494 pp) thumbnail placeholders, undated |
| MT diaries | mt42_1coy_1941oct_dec | 550 | map+fig | handwritten | 28 logistics rows |
| | mt42_1coy_1942jan_feb | 304 | map+fig | typed/handwritten | 6 logistics rows; transport_daily.csv 6-24 Jan (14 blocks, frames 0603-0625); fuel settled 0.26 L/veh-km |
| Orders, planning | sa_orders | 251 | map | handwritten | |
| | sa_important_docs_1 / _2 / _3 | 191 / 189 / 109 | map | handwritten | |
| | sa_special_reports_1 / _2 | 330 / 257 | map | typeset | |
| | joint_agreement_1941nov | 113 | map | handwritten | key landing figures in README |
| | shipping_tonnage_charts | 76 | map | handwritten | |
| | sa_oob_1941nov | 159 | map+25A | typeset | 25th Army OOB (別冊第四, 0476-0494) transcribed: oob_25army.csv, proposals_oob.md |
| | sa_offensive_narrative | 126 | map | typeset | postwar; Malaya section items 4-33 |
| | sa_weather_forecast | 16 | map | handwritten | 5 Feb aviation forecast in README |
| | army_navy_coop | 396 | map | handwritten; postwar Q&A typeset | Malaya Force escort orders 11 Dec 41 (items 196-213), Nakhon landing (214-225) first |
| | weapons_study | 487 | map | typeset (pp 1-102) | pp 1-102 a weapons study, probably an earlier draft of weapons_opinions; pp 103-487 an unrelated 16th Army (Java) court-martial file of 1945, out of scope |

## Outputs outside the item folders

- `analysis/stands/stands.csv` and `STANDS.md`: v0.25-v0.37 (13 changelogs `CHANGELOG_jacar_*.md`); two new stands, S55 Ban Sadao
  and S56 Titi Karangan. `units/strength_manual.csv` and `strength_timeline.csv`: 13 strength rows added (352 -> 365), and
  Japanese loss figures as annotate rows.
- `docs/design/rule-ledger.md`: JACAR evidence for 18 rules, 8 new hypothesis rules (R-NIGHT-1, R-BIKE-1, R-JUN-1, R-XING-1,
  R-LAND-1, R-CB-1, R-FORT-1, R-CAP-1), conflicts noted in Notes.
- `docs/design/logistics-evidence.md`: Japanese-side section (JACAR, 2026-12-19).
- `docs/review/2026-12-19-jacar-decisions.md`: 47 questions for the user.

## What remains

1. Completion passes on the five div5 reports for the pages summarised in the first pass.
2. lessons_malaya (88 pp), sa_lessons_1942aug (~86 pp), intel_br_malaya_1941 (~245 pp), sa_offensive_maps sheet K and the rest.
3. Unit diaries: date and transcribe the gun-diary segments; 3 Coy 583900 (8-12 Dec landing) first (strength return
   1288-1289 and the merged series done 2026-12-19; the Dec daily lines 583700-584200 would fill the series gap).
4. MT diaries: blocks for 25-31 Jan (C14110629100 pp.36-44). Fuel settled 2026-12-19: 0.26 L/veh-km (7280 was a misread of 728).
5. Everything marked **map**: each README lists the pages worth transcribing first.
6. ~~C14110709300~~ fetched 2026-12-19 from a user link; frame 1361 is sketch 3 (Klang, described in cr5_klang).

## Earlier catalogue note (2026-12-18, superseded: the items were later fetched through /content/ URLs)

### What happened (2026-12-18, UTC, from a cloud session going through an egress proxy)
- `https://www.jacar.go.jp/` (static portal) returned 200. Its search form is a plain GET: `action="https://www.jacar.archives.go.jp/aj/search"`, field `kw`. Hidden legacy params are commented out in the HTML (DB_ID=G0000101EXTERNAL, GRP_ID=G0000101, IS_NUMBER=20, IS_SORT_FLD=sort.seq,sort.refc, ...).
- Every request to `https://www.jacar.archives.go.jp/aj/search` returned **HTTP 403 from CloudFront** (`x-cache: Error from cloudfront`) with the page 「アクセス制限のお知らせ」: "Access is temporarily restricted because of many accesses in a short time; please try again later." This happened on the **very first** request to that path, again after 90 s, and again after a further 5 min with `?kw=歩兵第41聯隊`. That points to a WAF rule on this egress IP or on non-browser clients, not to our request rate. Total requests to /aj/search: 3.
- Other paths on the same host were not blocked: `/aj/howto/` returned 200 and the JS bundles returned 200. The JS has only one JSON endpoint, `aj/ajax/search?fond=<AIP id>`, which is a fonds-tree child lookup and not a keyword search. Two guessed item URLs (`/aj/meta/listPhoto?REFCODE=…`, `/aj/item/<refcode>`) returned origin 404, so I don't know the item and viewer URL pattern. I made no further guesses and did not try to get around the block (no browser UA spoofing, no other hosts).
- NDL Search OpenSearch (`https://ndlsearch.ndl.go.jp/api/opensearch?any=…`) returned 0 hits for JACAR-style queries. It does not index JACAR item records.

### How to repeat
`curl -G --data-urlencode "kw=<term>" https://www.jacar.archives.go.jp/aj/search`. Run it from a browser or from an IP that the JACAR WAF doesn't block, with requests about 1 s apart. The HTML structure of the results page and the paging parameters are still unknown because no results page was ever received.

### Counts
0 items catalogued. `catalogue.csv` has the header row only. There is no sample image.

### Gaps
All units. Nothing has been searched yet.

### Search URLs for a human to paste into a browser
- 第25軍 戦闘詳報: https://www.jacar.archives.go.jp/aj/search?kw=%E7%AC%AC25%E8%BB%8D%20%E6%88%A6%E9%97%98%E8%A9%B3%E5%A0%B1
- 第二十五軍 作戦: https://www.jacar.archives.go.jp/aj/search?kw=%E7%AC%AC%E4%BA%8C%E5%8D%81%E4%BA%94%E8%BB%8D%20%E4%BD%9C%E6%88%A6
- 馬来作戦: https://www.jacar.archives.go.jp/aj/search?kw=%E9%A6%AC%E6%9D%A5%E4%BD%9C%E6%88%A6
- マレー作戦: https://www.jacar.archives.go.jp/aj/search?kw=%E3%83%9E%E3%83%AC%E3%83%BC%E4%BD%9C%E6%88%A6
- マライ作戦: https://www.jacar.archives.go.jp/aj/search?kw=%E3%83%9E%E3%83%A9%E3%82%A4%E4%BD%9C%E6%88%A6
- 新嘉坡攻略: https://www.jacar.archives.go.jp/aj/search?kw=%E6%96%B0%E5%98%89%E5%9D%A1%E6%94%BB%E7%95%A5
- シンガポール攻略: https://www.jacar.archives.go.jp/aj/search?kw=%E3%82%B7%E3%83%B3%E3%82%AC%E3%83%9D%E3%83%BC%E3%83%AB%E6%94%BB%E7%95%A5
- 昭南: https://www.jacar.archives.go.jp/aj/search?kw=%E6%98%AD%E5%8D%97
- 第5師団 戦闘詳報: https://www.jacar.archives.go.jp/aj/search?kw=%E7%AC%AC5%E5%B8%AB%E5%9B%A3%20%E6%88%A6%E9%97%98%E8%A9%B3%E5%A0%B1
- 第五師団 陣中日誌: https://www.jacar.archives.go.jp/aj/search?kw=%E7%AC%AC%E4%BA%94%E5%B8%AB%E5%9B%A3%20%E9%99%A3%E4%B8%AD%E6%97%A5%E8%AA%8C
- 歩兵第11聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC11%E8%81%AF%E9%9A%8A
- 歩兵第十一聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC%E5%8D%81%E4%B8%80%E8%81%AF%E9%9A%8A
- 歩兵第21聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC21%E8%81%AF%E9%9A%8A
- 歩兵第二十一聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC%E4%BA%8C%E5%8D%81%E4%B8%80%E8%81%AF%E9%9A%8A
- 歩兵第41聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC41%E8%81%AF%E9%9A%8A
- 歩兵第四十一聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC%E5%9B%9B%E5%8D%81%E4%B8%80%E8%81%AF%E9%9A%8A
- 歩兵第41連隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC41%E9%80%A3%E9%9A%8A
- 歩兵第42聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC42%E8%81%AF%E9%9A%8A
- 歩兵第四十二聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC%E5%9B%9B%E5%8D%81%E4%BA%8C%E8%81%AF%E9%9A%8A
- 河村部隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%B2%B3%E6%9D%91%E9%83%A8%E9%9A%8A
- 安藤支隊: https://www.jacar.archives.go.jp/aj/search?kw=%E5%AE%89%E8%97%A4%E6%94%AF%E9%9A%8A
- 佐伯挺進隊: https://www.jacar.archives.go.jp/aj/search?kw=%E4%BD%90%E4%BC%AF%E6%8C%BA%E9%80%B2%E9%9A%8A
- 向田支隊: https://www.jacar.archives.go.jp/aj/search?kw=%E5%90%91%E7%94%B0%E6%94%AF%E9%9A%8A
- 戦車第1聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%88%A6%E8%BB%8A%E7%AC%AC1%E8%81%AF%E9%9A%8A
- 戦車第一聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%88%A6%E8%BB%8A%E7%AC%AC%E4%B8%80%E8%81%AF%E9%9A%8A
- 戦車第6聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%88%A6%E8%BB%8A%E7%AC%AC6%E8%81%AF%E9%9A%8A
- 戦車第14聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%88%A6%E8%BB%8A%E7%AC%AC14%E8%81%AF%E9%9A%8A
- 近衛師団 馬来: https://www.jacar.archives.go.jp/aj/search?kw=%E8%BF%91%E8%A1%9B%E5%B8%AB%E5%9B%A3%20%E9%A6%AC%E6%9D%A5
- 近衛歩兵第3聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E8%BF%91%E8%A1%9B%E6%AD%A9%E5%85%B5%E7%AC%AC3%E8%81%AF%E9%9A%8A
- 近衛歩兵第4聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E8%BF%91%E8%A1%9B%E6%AD%A9%E5%85%B5%E7%AC%AC4%E8%81%AF%E9%9A%8A
- 近衛歩兵第5聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E8%BF%91%E8%A1%9B%E6%AD%A9%E5%85%B5%E7%AC%AC5%E8%81%AF%E9%9A%8A
- 岩畔部隊: https://www.jacar.archives.go.jp/aj/search?kw=%E5%B2%A9%E7%95%94%E9%83%A8%E9%9A%8A
- 国司部隊: https://www.jacar.archives.go.jp/aj/search?kw=%E5%9B%BD%E5%8F%B8%E9%83%A8%E9%9A%8A
- 第18師団 馬来: https://www.jacar.archives.go.jp/aj/search?kw=%E7%AC%AC18%E5%B8%AB%E5%9B%A3%20%E9%A6%AC%E6%9D%A5
- 侘美支隊: https://www.jacar.archives.go.jp/aj/search?kw=%E4%BE%98%E7%BE%8E%E6%94%AF%E9%9A%8A
- 歩兵第55聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC55%E8%81%AF%E9%9A%8A
- 歩兵第56聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC56%E8%81%AF%E9%9A%8A
- 歩兵第五十六聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC%E4%BA%94%E5%8D%81%E5%85%AD%E8%81%AF%E9%9A%8A
- 歩兵第114聯隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%AD%A9%E5%85%B5%E7%AC%AC114%E8%81%AF%E9%9A%8A
- 木庭支隊: https://www.jacar.archives.go.jp/aj/search?kw=%E6%9C%A8%E5%BA%AD%E6%94%AF%E9%9A%8A
- コタバル: https://www.jacar.archives.go.jp/aj/search?kw=%E3%82%B3%E3%82%BF%E3%83%90%E3%83%AB
- 第3飛行集団 馬来: https://www.jacar.archives.go.jp/aj/search?kw=%E7%AC%AC3%E9%A3%9B%E8%A1%8C%E9%9B%86%E5%9B%A3%20%E9%A6%AC%E6%9D%A5

Tip: in the detailed search (詳細検索), restrict to 防衛省防衛研究所 holdings (reference codes C11/C12/C13/C14…). Unit records for this campaign are mostly in the 「陸軍一般史料」/「南西」 series (C14060…, C13071…). If you save result pages as HTML into a folder, a later run can parse them offline into catalogue.csv.
