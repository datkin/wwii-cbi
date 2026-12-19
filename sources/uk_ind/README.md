# British and Indian unit sources, Malaya 1941–42 (survey of 2026-12-19)

The catalogue is in `catalogue.csv` (66 rows). Downloads are in `cache/uploads/uk_ind/` (git-ignored, about 13 MB):
- `ia/<identifier>/…_djvu.txt`: archive.org OCR, fetched with `fetch_ia_text.py` through `/stream/`. The archive.org data nodes (`ia*.us.archive.org`, `dn*.ca.archive.org`) are refused, so there are **no PDFs or page images**.
- `bmh/`: 15 Palmer OOB/history PDFs from britishmilitaryhistory.co.uk.
- `fepow/wavell_report_1942/`: the May 1942 New Delhi report, in HTML.

## Headline findings

1. **National Archives of Singapore: blocked.** Every `www.nas.gov.sg` URL returns HTTP 202 with
   `x-amzn-waf-action: challenge`, an AWS WAF JavaScript bot check. I did not try to get around it. So it is still
   **UNVERIFIED** whether the NAS WO 172 / WO 361 / WO 106 / CAB 106 / CO 273 microfilm is viewable online. The oral-history
   list is blocked the same way, and so is `catalog.crl.edu`. Next step: check by hand in a browser.
2. **No British or Indian unit war diary for Malaya is freely online,** apart from the 2 East Surrey Dec 41 and Jan 42 scans
   that were already known (queensroyalsurreys.org.uk; that host is not allowed here). britishmilitaryhistory.co.uk has
   OOBs only. fepow.family links unit narratives (Cambridgeshires, 9 Ind Div/Goodman), but they sit on blocked sister hosts.
3. **Stewart (1947), the 2nd Argylls history, is lend-only on archive.org** (`historyofargylls0000ianm`, 208 images). It
   is in copyright, and there is no full view anywhere I could reach: HathiTrust is blocked, Google Books returned 429 on its quota,
   and LOC has no digitised copy. I recovered the chapter structure through IA full-text search (see the catalogue). The chapters are
   one per action with a map: Titi-Karangan, Grik Road, Chemor, Gopeng-Dipang (Kampar front), Telok Anson, Slim River/Trolak,
   the Causeway. There is also a day-by-day itinerary appendix. The book is hour- and company-grained. Borrow it with a free IA account.

## Ranked: what to transcribe for the game

| Rank | Source | Why |
|---|---|---|
| 1 | **Bellers, 1st GR vol 2 (1956), chs 5–9**: 2/1 GR in 28 Bde (Asun/Jitra, Gurun, Kampar, Slim River, Johore, Singapore). Open text in hand. | The best open item. **Hour-stamped, company-level, with milestone positions** (sampled: Asun outpost on 11 Dec, entries at 1500, 1600 and 1700 hrs, Bn HQ perimeter at M.S. 15). Covers Jitra and Slim River, matching our JACAR accounts of those actions. App. 4 covers men cut off behind Japanese lines. |
| 2 | **Stewart (1947), 2 A&SH**: lend-only. | Grik Road, Kampar-front covering actions, and **Trolak/Slim River**, all hour-grained (snippets show e.g. "arriving 06.00 hours"; "dispositions… as at 08:00 hrs"). The best British-side counterpart to the Japanese Slim River account. It needs a borrowing session, or a purchased copy. |
| 3 | **Condon, The Frontier Force Regiment (1962), ch XIX**: 2/12 FFR. Open. | Kota Bharu landing and Kuantan, by day and company. Matches our JACAR Kota Bharu material. |
| 4 | **2 East Surrey WO 172/100, Dec 41 and Jan 42** (regimental-site scans, known). | The only real British battalion war diary online: Jitra, Gurun, and Kampar as the British Battalion. Needs that host allowed. |
| 5 | **Sandes, The Indian Engineers 1939–47 (1956)**, Malaya chapter. Open. | Bridge demolitions by field company, by date (including the failed Trolak bridge). Feeds the bridge/demolition rules. |
| 6 | **Crew, Army Medical Services: Campaigns vol 2 (1957)**, Malaya. Open and Crown-PD. | Casualty flow and medical-unit locations by date. An attrition cross-check. |
| 7 | Daniell, *East Surrey vol IV* (1952); Bell, *Manchesters* (1954); Norfolk and Suffolk histories. All lend-only. | Battalion detail for Kampar and Batu Pahat (Surreys/Leicesters) and for the island (18 Div, Manchesters). |
| 8 | 1942 New Delhi "Wavell Report" (fepow.family); Percival, *The War in Malaya* (1949, open DLI copy). | Narrative and lessons only. Mostly duplicates the despatch. |

Muar/Bakri (45 Ind Bde, 2/19 and 2/29 AIF) and Batu Pahat (53 Bde, 2 Cambridgeshire, 6/15 Bde): **no open British or Indian
unit source was found.** The AIF side is covered by AWM52. For 45 Bde, Kirby, Prasad and the 2 Cambridgeshire page
(britain-at-war.org.uk, blocked) are the leads.

## Needs a paid copy from The National Archives (Kew), or Indian MoD History Division copies

Prasad's footnotes (about 98 war-diary citations) show which diaries survived and were used in the 1950s. Several are
**hour-stamped**, so they are the priority for Kew copying:
- **5/2 Punjab** (25–28 Dec 41, incl. 1445 hrs; 6–7 Jan 42: Kampar, Trolak/Slim River): first priority for Slim River.
- **12 Ind Inf Bde** (27 Dec; 5 and 11 Jan), **2/2 GR** (7 citations), **2/1 GR**, **3/16 Punjab**, **15 Ind Inf Bde** (24–29 Dec, Kampar),
  **22 Ind Inf Bde** (Kuantan), **2/9 Jat** (Jan–Feb), **21 Mtn Bty**, **155 Fd Regt**, **17 Fd Coy S&M**.
- Formation level: **HQ Malaya Command GS** (hour-stamped, Dec–Jan), **III Indian Corps** Part II, **9 Ind Div GS**, **GHQ Far East**
  (with appendices).
- Known pieces: WO 172/17 (Malaya HQ GS 1939–41), WO 172/108 (8 Ind Bde), WO 172/100 (2 E Surrey). Find the other piece
  numbers in TNA Discovery under series WO 172, or from Farrell's notes. Also CAB 106 (the historians' unit narratives) and
  WO 106 (post-war reports). TNA notes that many 1941–42 Malaya diaries are post-war reconstructions.

## Blocked or rate-limited hosts (noted, not bypassed)

`www.nas.gov.sg` and `catalog.crl.edu` (WAF challenge); `ia*/dn*.archive.org` data nodes; `catalog.hathitrust.org`;
`www.fepow.family`, `www.britain-at-war.org.uk` and `www.far-eastern-heroes.org.uk` (proxy 403); Google Books API (429 daily
quota); `upload.wikimedia.org` (429).
