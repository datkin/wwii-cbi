# JACAR catalogue: 25th Army, Malaya/Singapore 1941-12-08..1942-02-15. STATUS: BLOCKED, catalogue is empty

## What happened (2026-12-18, UTC, from a cloud session going through an egress proxy)
- `https://www.jacar.go.jp/` (static portal) returned 200. Its search form is a plain GET: `action="https://www.jacar.archives.go.jp/aj/search"`, field `kw`. Hidden legacy params are commented out in the HTML (DB_ID=G0000101EXTERNAL, GRP_ID=G0000101, IS_NUMBER=20, IS_SORT_FLD=sort.seq,sort.refc, ...).
- Every request to `https://www.jacar.archives.go.jp/aj/search` returned **HTTP 403 from CloudFront** (`x-cache: Error from cloudfront`) with the page 「アクセス制限のお知らせ」: "Access is temporarily restricted because of many accesses in a short time; please try again later." This happened on the **very first** request to that path, again after 90 s, and again after a further 5 min with `?kw=歩兵第41聯隊`. That points to a WAF rule on this egress IP or on non-browser clients, not to our request rate. Total requests to /aj/search: 3.
- Other paths on the same host were not blocked: `/aj/howto/` returned 200 and the JS bundles returned 200. The JS has only one JSON endpoint, `aj/ajax/search?fond=<AIP id>`, which is a fonds-tree child lookup and not a keyword search. Two guessed item URLs (`/aj/meta/listPhoto?REFCODE=…`, `/aj/item/<refcode>`) returned origin 404, so I don't know the item and viewer URL pattern. I made no further guesses and did not try to get around the block (no browser UA spoofing, no other hosts).
- NDL Search OpenSearch (`https://ndlsearch.ndl.go.jp/api/opensearch?any=…`) returned 0 hits for JACAR-style queries. It does not index JACAR item records.

## How to repeat
`curl -G --data-urlencode "kw=<term>" https://www.jacar.archives.go.jp/aj/search`. Run it from a browser or from an IP that the JACAR WAF doesn't block, with requests about 1 s apart. The HTML structure of the results page and the paging parameters are still unknown because no results page was ever received.

## Counts
0 items catalogued. `catalogue.csv` has the header row only. There is no sample image.

## Gaps
All units. Nothing has been searched yet.

## Search URLs for a human to paste into a browser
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
