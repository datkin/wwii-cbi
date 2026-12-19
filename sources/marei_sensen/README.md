# 『マレー戦線』(大東亜戦記) — extraction

**Book**: 大東亜戦記『マレー戦線』, 河出書房, Tokyo; 1st printing 25 May 1942 (昭和17), 5,000 copies, 定価1円20銭. Collection of war-correspondent dispatches (朝日 / 読売 / 東京日日) on the Malaya campaign, 8 Dec 1941 – 15 Feb 1942, plus a 戦局日誌 (chronology of official 大本営 communiqués, 8 Dec – 2 Mar 1942) and Malaya-operation totals. Preface by Col. 谷萩那華雄 (Army Press Dept).
**Scan**: National Library of Korea CNTS-00047764043 via Wikimedia Commons. Public domain per Commons. Local file: `cache/uploads/marei_sensen_1942.pdf` (188 pp, no text layer; read from PNG renders at 110–300 dpi).

## Files
- `toc.csv` — TOC (PDF pp. 7–12). `toc_printed_page` = number printed in the TOC; `body_page_in_this_scan` = printed folio in body. Some later `toc_printed_page` values are inferred (body+12) after verifying a first set; treat as approximate.
- `dispatches.csv` — 72 rows (some are series sections/appendix; a few datelines not found, left blank).
- `events.csv` — 114 factual-claim rows (conf: see counts below).

## Page mapping
- PDF p.7–12 = TOC; p.13–24 front plates/maps/preface; **PDF p.25 = book p.3**. Offset PDF = book + 22 up to book p.23 (PDF 45); PDF 46 is a blank (Korean "빈면" stamp).
- **The TOC lists a naval section マレー沖海戦 (book pp.24–36: Repulse/Prince of Wales) that is absent from the body**: body goes p.23 → p.25 (Penang). All later TOC numbers are body +12. Likely excised/renumbered in this edition; not recoverable from this scan.
- Book pp.1–94 (PDF 23–116) offset 22; PDF 117–124 are unnumbered plates (Singapore map, photos, **PDF 124 = army dispositions map**: enemy order of battle and Singapore defence diagram); then PDF = book + 30 (PDF 125 = p.95 … PDF 175 = p.145); PDF 176–186 = 戦局日誌 pp.146–156; PDF 187 colophon; 188 back cover.
- Dates: 発 date resolves to year 1941/42 from context; the printed "(N月N日…掲載)" publication date is given; a few misprints flagged `?`.

## Counts
72 dispatches; 114 events. Plus ~30 pages of Army/Navy 戦局日誌 communiqués (read, only totals/aggregates transcribed below, **not** per-line in events.csv).

## Most useful events (named unit, date, place)
1. 1942-01-07 Slim River — 島田隊 (Shimada tank co., 6th Tank Regt) wheels behind enemy, drives down single road, mine under lead tank, seizes Slim bridge, Lt Sato (Shizuoka) killed ~11:30 by 12-pdr AT gun (pp.72–75 body; also 鉄獅子 article pp.37–40: Lt 渡邊定信 lead tank, 30 km in 6 h, capt. 佐藤東一郎 killed, held 12 h until 友軍 arrived).
2. 1942-01-14 Gemas front 1800; 15 Jan bridge repaired at dawn, tank column (鉄牛部隊) charged; lead tank Sgt Morita killed (pp.66–68, 79–80).
3. 1941-12-08 Kota Bharu (Sabak) landing — AA unit 石松隊 aboard burning transport 06:50; airfield seized by noon (pp.3–6).
4. 1941-12 Jitra: “Jitra Line held by 11th Indian Div, fell in one day” (pp.13, 20).
5. 1942-01-02/07 Kampar — 田村・横山 engineers’ 60 m floating bridge under fire; bicycle troops cross (pp.35–36).
6. 1942-01-11 Kuala Lumpur — entered north at noon (bicycle vanguard), flag raised on state office 19:50; west-coast raiding force joins (pp.48–50).
7. 1942-01-26/28/29 Mengkibol (Kluang) & Kulai — 板家 suicide squad of 23; vanguard at milestone 30 N of Kulai (pp.72–75).
8. 1942-01-31 16:45 Johore Bahru entered; 1 Feb causeway blown in two places (pp.77–78).
9. 1942-02-08/09 Singapore landing — firing begins 23:40, landings from 00:00 9 Feb, Tengah airfield NW reached 9 Feb afternoon, Tengah in hand 10 Feb (pp.97–101, 113–115; 戦局日誌: Tengah fully taken 19:00 on 9th).
10. 1942-02-15 Bukit Timah — Yamashita/Percival meeting 19:50 at Ford factory; surrender terms (pp.131–136).

Official aggregates (戦局日誌 pp.153–156): Johore Bahru captured 31 Jan; 55 days since landing, ~1,100 km advanced, 92 engagements; captured ~330 guns, ~550 MGs, ~250 tanks/AFVs, ~3,600 vehicles; ~8,000 POW; Jan 7 Trolak: ~200 POW, 13 field guns, 20 AT guns, 50 light AFVs; Singapore: ~73,000 POW (28 general officers); Japanese Malaya casualties 3,283 KIA / 6,101 WIA; aircraft 8 self-destroyed, 28 missing, 36 damaged (72 total) — all as printed.

## Legibility / caveats
- Datelines often censored: 〇〇 (unit/place) is common; unit_as_printed preserved. Many events are un-attributable (某部隊 / 〇〇部隊).
- Furigana made small print legible at 110 dpi; some units/place names (e.g. 友野部隊, 飯潟部隊, 板家(板谷?)) are uncertain. 〓 marks unreadable characters.
- Printed claims (enemy strengths, "11th Division annihilated", kill counts, captured numbers) are propaganda-era figures, flagged where noted; positions/dates are better than numbers. Several unit-order claims in the Jitra/Gurun dispatches are unit-nickname based and low confidence.
- Not covered line-by-line: preface (pp.1–2, front plates), photo captions, 戦局日誌 per-day entries (only aggregates above), maps (PDF 15 route/date map; PDF 124 dispositions) — worth a separate pass. PDF 15 map gives march-table dates (e.g. Gurun/Kampar/Slim/Tanjong Malim dates) that were not transcribed in events.csv.

## Copyright
Public domain per Wikimedia Commons; scan from the National Library of Korea (CNTS-00047764043).
