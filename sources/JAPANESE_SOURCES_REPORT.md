# Japanese-side sources: Japanese Wikipedia, AWM, theses (run of 2026-12-19)

All fetched content was handled as untrusted data. Raw downloads are in the session scratchpad
(`jsrc_raw/`), which is not durable. The durable copies are the wikitext files in `sources/jawiki/raw/`. Nothing is committed.

## Counts

| Task | Output | Count |
|---|---|---|
| 1 jawiki | `jawiki/raw/*.wiki` | 29 articles of wikitext |
| 1 jawiki | `jawiki/j_unit_events.csv` | 113 events across 24 unit ids (h 84, m 21, l 8) |
| 1 jawiki | `jawiki/j_commanders.csv` | 30 commander rows |
| 2 AWM | `awm/awm_japanese.csv` | 23 items (17 marked digitised; 6 marked n: 4 series pages, 1 film, 1 file page showing no PDF link). None of them is a Japanese account of Malaya. |
| 3 theses | `theses/theses.csv` | 5 NPS records, all marginal, plus 1 row for the blocked CGSC search. 0 PDFs downloaded. |

### Task 1 notes
- No articles exist for 戦車第6連隊, 戦車第14連隊 or 侘美浩. The article title is spelled 佗美, and the text uses 佗美. The 川口支隊 page redirects to 第18師団. Japanese Wikipedia has no separate battle articles for Jitra, Kampar, Slim River, Muar/Bakri or Bukit Timah; a search found only the campaign article. I also fetched 島田豊作, 英領ボルネオ作戦, 戦車連隊, 山下奉文, 松井太久郎, 牟田口廉也, 西村琢磨, コタバル and ブキッ・ティマ.
- Almost all the day-by-day detail comes from マレー作戦, and its footnotes cite 戦史叢書1『マレー進攻作戦』(1966), mostly pp.269-626, and 戦史叢書24. Each row's `cites` column carries the page. The regiment articles have only one or two dated lines each.
- Every `quote_ja` was checked by script against the wikitext after refs and link markup were stripped (`build.py`); all 113 match.
- Conflicts to resolve:
  - Slim River: マレー作戦 has 安藤部隊 (42nd Regt) with 島田's tank company leading, but the 第5師団 article (uncited) credits the 41st.
  - Shimada's company: the 島田豊作 article puts it in 戦車第6連隊 (4th Coy).
  - 18th Div arrival at Singora: the text gives 22 Jan and the OOB list gives 23 Jan.
  - 近歩5: the article says it "took part in the battle of Singapore" on 2月25日. That date is probably an error.
  - 41st Regt commander: Japanese Wikipedia gives 岡部貫一, and 矢沢清美 from 1942-02-08. Prasad gives "Toru Okabe".

## Specific questions

**114th Infantry: it fought in Malaya and on Singapore Island. It was not in Borneo.**
- 歩兵第114連隊: 「1月9日 - 広東・虎門を出港」「1月22日 - シンゴラに上陸、マレー作戦に参加」. マレー作戦 OOB: 「歩兵第114連隊と師団主力は1/23シンゴラ着」.
- Borneo was the 124th. 第18師団: 「歩兵第35旅団司令部および歩兵第124連隊基幹の川口支隊…師団の指揮下を離れ」. 英領ボルネオ作戦: 「川口清健少将指揮する日本第35歩兵旅団本部」 landed at Miri on 16 Dec.
- Japanese Wikipedia does not name the 114th on the island. The island evidence comes from files already in the repo:
  - Kirby App. 25 puts "114th Infantry Regiment (less one company)" as the 18th Div Left Wing.
  - JM-54 p.111 has "the core of the left flank was the 3rd Infantry Battalion under the 114th Infantry commander", landing 00:15 on 9 Feb.
  - JM-54 p.102 lists "6th Troop [company] of the 114th" as detached.

**3rd Guards: III Battalion only (with half the regimental gun and anti-tank companies). The regiment itself stayed in Saigon.**
- 近衛歩兵第3連隊: 「1月 - 仏印サイゴンに駐屯、第3大隊を基幹にシンガポールの戦いに参加する。」
- This agrees with Kirby App. 25 ("III/3rd Guards Battalion" in the Guards Assault Group) and with JM-54 p.102 (Guards units "Remaining in SAIGON (Nucleus: 3 … Infantry)").
- Prasad marks 3Gi as on guard duty in French Indochina. That holds for the regiment less III Bn.

**55th Infantry: on the east coast until late January, then (per Kirby) on the island.**
- 木庭支隊 (55th less one battalion; Japanese Wikipedia says "二個大隊") landed at Kota Bharu on 28 Dec and went overland to Kuantan. It was at Endau on 22 Jan and Mersing on 26 Jan (戦史叢書1 pp.285, 391-392).
- Japanese Wikipedia is silent on the island.
- Kirby App. 25 gives the 18th Div Right Wing as "23rd Infantry Brigade (less RHQ and II and III/56th)", which is the 55th plus I/56.
- JM-54 p.102 lists "2nd Troop of the 55th" (II/55) as detached. Where II/55 was is not established.

## What failed or was blocked
- **ja.wikipedia**: HTTP 429 (`x-envoy-ratelimited`, retry-after 2) on the first request. It worked with 3 s spacing and backoff; two later bursts of 429s were absorbed by retries.
- **CGSC (cgsc.contentdm.oclc.org)**: HTTP 403 Cloudflare challenge (`cf-mitigated: challenge`, title "Just a moment...") on both the dmwebservices API and `/digital/search/searchterm/malaya`. I stopped after 2 requests.
- **Calhoun (NPS)**: the API works, but 20 queries found nothing substantive on the 1941-42 campaign.
- **AWM**:
  - `/collection/search?q=` returns 404. The working search is `/advanced-search?query=…&collection=true[&facet_type=Digitised%20Collection]&page=N`, a server-rendered page parsed from `li.listing__item` elements.
  - Only digitised official records appear. `facet_type=Official Record` returns 0. AWM54 553 (Campaign in Malaya and Singapore) shows only 2 digitised children, and AWM67 3 shows 4. Undigitised files, including any Wigmore correspondence with Japanese officers, can't be found online here.
  - collection.awm.gov.au (the AWM's "test site") is not on the allowlist.

## How to repeat
- Japanese Wikipedia: `api.php?action=parse&page=<title>&prop=wikitext|links&redirects=1&format=json&formatversion=2`, generic UA, ≥3 s apart. Search uses `action=query&list=search&srsearch=…`. Scripts: `wk.sh`, `srch.sh`, `norm.py`, `events.py`, `build.py`, `cmd.py` (scratchpad `jsrc_work/`).
- AWM: the advanced-search URL above, with queries such as "AWM54 Japanese", "AWM54 Malaya", "Malaya Japanese" and "Records of Lionel Wigmore". Walk the hierarchy with `/collection/<C id>`, reading children from `data-list__title` links. Scripts: `awm_parse.py`, `awm_crawl.sh`, `awm_items.py`.
- Calhoun: `/server/api/discover/search/objects?query=…&size=40&dsoType=ITEM`.
- CGSC: only from a browser.
