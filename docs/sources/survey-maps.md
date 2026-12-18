# Period map sources: Malaya and Singapore, 1941–42

Survey date: 2026-12-18. Purpose: find base maps for a hex-based operational wargame covering southern Thailand (Singora/Songkhla, Patani) south to Singapore Island. The maps will be georeferenced and terrain read from them. They also set the visual style.

**Access status key**
- **FETCHED**: the index page or a sample sheet was downloaded in this session and inspected.
- **CATALOGUE**: the item was confirmed only through search-engine catalogue records. Not fetched.
- **BLOCKED**: the host is outside the session's network allow-list. In this session that covered ANU (`openresearch-repository.anu.edu.au`, `digitalcollections.anu.edu.au`), NLA/Trove (`nla.gov.au`), NAS (`nas.gov.sg`), NUS (`libmaps.nus.edu.sg`) and the archive.org download data-nodes (`dn*.archive.org`). Other archive.org URLs work: `/metadata/` and `/stream/…_djvu.txt`.

---

## 0. Key facts about the map systems (read first)

1. **Pre-war Malayan sheet system.** The FMS & SS Survey Department mapped Malaya in **1° × 1° degree sheets** using the Indian-style numbering. A block of 4° × 4° (`2` = 4–8°N, 100–104°E; `3` = 0–4°N, 100–104°E; `4` = east of 104°E) is divided into 16 lettered degree squares (`2E`, `2I`, `3L` …). Each degree square is cut into 16 one-inch sheets of 15′ × 15′ (`2-N7`, `3L/12` …). Examples: Penang = 2I, Kuala Lipis = 2O, Temerloh = 3C, Port Dickson = 3F, Mersing = 3H, Singapore = 3L. By this logic Songkhla/Hat Yai (7.2°N 100.6°E) falls in **2A** and Patani/Yala in **2F**.
2. **Grid and projection.** Both are on the sheets themselves: **Cassini, Everest spheroid, origin 4°N 102°E, false origin 500,000 yd E / 300,000 yd N**, with grid lines in yards. This "Malayan Northern Grid" / "Malay Grid" is the grid behind the 6-figure grid references in Percival's despatch, such as "road junction 838117" in Gazette p.1344. For georeferencing, use the printed lat/long neatline ticks (graticule). Do not rely on the yard grid, because it needs a custom Cassini/Everest PROJ definition. That definition is worth building later to convert despatch grid references.
3. **Two scales matter.** The **1:253,440 ("4 miles to 1 inch") 1° sheets** are the right size for an operational map. About 20 sheets cover the whole theatre. The **1:63,360 one-inch sheets** (about 200 for the peninsula) carry the terrain detail: rubber and other plantation symbols, padi, swamp, 50-ft contours, and metalled vs unmetalled roads.
4. **Wartime British/Indian/US series are reprints of FMS survey sheets**, mostly surveyed in the 1920s–1930s. Content therefore reflects 1930–1940 conditions, which is ideal for Dec 1941. A 1944–45 edition date usually means a reprint, sometimes with air-survey revision. Check the "surveyed / revised" note in each sheet's margin.
5. **Licence.** UK Crown copyright on published material lasts 50 years from publication, so 1940s GSGS/War Office maps and Kirby (1957) are expired. Survey of India HIND maps are the same. The Australian Commonwealth official history (Wigmore 1957) is also expired. US AMS maps are US government works and public domain. ANU marks its HIND/GSGS scans "Copyright Expired". FMS Survey Department originals (colonial government, 1920s–30s) are expired under the 50-year Crown-style rule. NAS (Singapore) still asks for reproduction permission on its scans, because the scan carries its own rights.

---

## 1. Topographic series

### 1A. HIND 1076 (Survey of India edition of GSGS 4218), Malaya 1:253,440, 1944–45 — RECOMMENDED BASE (CATALOGUE; host BLOCKED here)

| field | value |
|---|---|
| Series | HIND 1076 = Indian reprint of War Office **GSGS 4218** ("Burma, Thailand & Malay Peninsula 1:253,440") |
| Scale | 1:253,440 (4 mi : 1 in) |
| Dates | 1944–1945 editions, compiled from FMS surveys |
| Coverage | Whole peninsula, one 1° square per sheet |
| Sheets | About 20 for the theatre (2A, 2B, 2E–2P, 3A–3D, 3F–3H, 3K–3L, 4E, 4I) |
| Scan | 300 dpi TIFF (per ANU records), plus JPG preview |
| Licence | ANU: "Copyright Expired", open access |
| Host | ANU Asia-Pacific Map Collection (Open Research repository) |

Sheets confirmed in ANU catalogue records:

| Sheet | Name | Date | URL |
|---|---|---|---|
| index | Malay Peninsula index GSGS 4218 & HIND 1076 | 1944–54 | https://digitalcollections.anu.edu.au/items/b01682cd-ca3a-4b3f-8627-8467fc263cd6/full |
| 2F | Yala (covers Patani) | 1944 | https://digitalcollections.anu.edu.au/items/9a94a989-a507-4ece-abf4-89df8dd6a30c/full |
| 2I | Penang | 1945 | https://openresearch-repository.anu.edu.au/handle/1885/140604 |
| 2J | Grik | 1944 | (search ANU "HIND 1076 2 J") |
| 2K | Tanah Merah | 1944 | https://digitalcollections.anu.edu.au/items/52a5d040-b86a-4683-8e36-ba4153c6504c/full |
| 2L | Kuala Trengganu | 1944 | https://digitalcollections.anu.edu.au/items/cf99bf51-fba6-4a38-9795-a70715edfac5 |
| 2O | Kuala Lipis | 1944 | https://opensearch-repository.anu.edu.au/items/39d8c4dc-d7ce-4586-a79d-75d357ee1b4b/full |
| 3A | Bagan Datoh | 1944–45 | (search ANU) |
| 3C | Temerloh | 1945 | https://digitalcollections.anu.edu.au/items/799d5ee2-3fc9-49c6-aa10-e6eb0e5fcef4/full |
| 3F | Port Dickson | 1945 | https://digitalcollections.anu.edu.au/items/038976b6-0bd3-47f1-af33-99149595ab3b/full |
| 3H | Mersing | 1945 | https://digitalcollections.anu.edu.au/items/89267a34-ed54-4403-958e-1e41110be9f5/full |
| 3L | Singapore | 1945 | https://digitalcollections.anu.edu.au/items/151e34d3-8946-486e-9678-b86f50ead4af/full |
| 4I | Sedili Besar | 1944–45 | (search ANU) |

**Not yet confirmed, and the most important sheets:**
- 2A/2B: Singora, Hat Yai, the Sadao frontier
- 2E: Alor Star, Jitra
- 2G: Kota Bharu
- 2M: Ipoh, Kampar, Taiping
- 2N
- 3B: Kuala Lumpur, Slim River
- 3G: Muar, Segamat, Gemas
- 3K: Batu Pahat
- 2P, 3D

ANU collection page for this scale: "MYS07 - West - Imperial 1:253 440", https://openresearch-repository.anu.edu.au/collections/bf8c130d-65a6-4e44-b13c-348c3882dfc7

**Action:** allow-list the two ANU hosts, then browse the collection to list and download all sheets.

**Verdict.** (a) Geometry/terrain: good for roads, railways, rivers, coast and settlements at the right scale for hexes of about 5–10 km. Whether vegetation is tinted needs checking on a sheet. (b) Style: authentic wartime look. **Best single base series if the gaps are filled.**

### 1B. GSGS 4253 / 4254 / 4255: War Office reprints (Jan 1942) of pre-war FMS state maps — FETCHED (Pahang)

These are War Office (and AMS) reprints, made in January 1942, of the FMS & SS Survey Dept's pre-war **state maps**. They are exactly the maps available to the defenders in 1941.

| Series | State | Scale | Base date | Sheets | Hosts |
|---|---|---|---|---|---|
| GSGS 4253 | Pahang | 1:253,440 | FMS 1928 | 4 | PCL (FETCHED), ANU, Wikimedia Commons |
| GSGS 4254 | Kedah & Perlis | 1:126,720 | FMS 1932 | ≥4 | ANU (CATALOGUE): sheet 1 https://openresearch-repository.anu.edu.au/items/44e98fe4-3fa5-4c9a-9691-f3db4488e090 ; sheet 2 https://digitalcollections.anu.edu.au/items/d4eb4968-912f-4e9e-b9ce-3fb3e522d204/full ; sheet 4 https://openresearch-repository.anu.edu.au/items/43b87b3e-be5e-4435-b916-298da7db8a87 |
| GSGS 4255 | Perak | 1:126,720 | FMS 1929 | ≥8 | ANU (CATALOGUE): sheets 1, 2, 3, 4, 7, 8, e.g. https://digitalcollections.anu.edu.au/items/7b3831c0-d565-42cf-93a4-6a92159f1829/full ; ANU 1:126,720 collection "MYS06" https://digitalcollections.anu.edu.au/collections/2df309fd-f0c5-4786-a3de-63aa5c8e27c1 |

Selangor, Negri Sembilan, Johore and Kelantan equivalents (presumably GSGS 4256+) were **not found** in any catalogue.

**PCL Pahang 1:253,440 (FETCHED)**
- Index page: https://maps.lib.utexas.edu/maps/ams/malaya_253k/
- Sample sheet: `https://maps.lib.utexas.edu/maps/ams/malaya_253k/txu-pclmaps-oclc-6539070-pahang-1-1942.jpg`, 6145 × 5769 px at 300 dpi, about 5.5 MB JPG. Sheets 2–4 use the same pattern (`…-pahang-2-1942.jpg` etc.).
- Sheet notes: "Geographical Section, General Staff, No. 4253, War Office 1942", "Army Map Service … Reprint January 1942", "Copied from a map published by the F.M.S. & S.S. Survey Dept. 1928". The Malayan Northern Grid is in yards.
- Legend: railways open (with mile and station symbols) and railways under construction; roads metalled with mile-stones; roads unmetalled / cart tracks; footpaths and tracks; rivers surveyed / unsurveyed; trig stations; agricultural land; mining land; forest reserves; Malay reserves; district boundaries.
- Printing: monochrome purple/black, with **no relief shading and no jungle tint**.
- Coverage: Sheet 1 includes the Slim River – Tanjong Malim stretch of the trunk road and railway on its western edge.

**Verdict.** (a) Excellent for the 1941 road/rail network and its classification. Weak for terrain: there is no vegetation or relief colour, only "agricultural land" outlines. (b) Style is plain, but very period-authentic as "what Malaya Command actually had".

### 1C. GSGS 4203 / HIND 1035 / AMS L705: Malaya 1:63,360 (one inch to one mile) — FETCHED (PCL sample and index)

| field | value |
|---|---|
| Series | War Office **GSGS 4203** "Malaya 1:63,360" (from 1941), based on FMS & SS Survey Dept one-inch sheets. Indian edition **HIND 1035** ("Provisional GSGS 4203 (Survey of India)"). US reprint **AMS L705** (1945–). |
| Scale | 1:63,360 |
| Sheets | About 200 for the peninsula, numbered e.g. `2-N7`, `3L/12` |
| Content | 6 colours, 50-ft contours (brown), blue drainage, padi, swamp (tidal and fresh), plantations (rubber, coconut, oil palm), cultivation limits, roads metalled / unmetalled, railways, estates, kampongs |
| Survey dates | Varies; sample sheet "Surveys up to July 1930" |

**PCL (AMS L705) — FETCHED**
- Page: https://maps.lib.utexas.edu/maps/ams/malaya/ (archived site, still served)
- Index map: https://maps.lib.utexas.edu/maps/ams/malaya/index_map.jpg (AMS, Oct 1948, shows the full sheet grid)
- Holdings: 40 sheets, scattered and mostly east coast / interior. Useful ones include Kota Bharu 2-G13, Bachok 2-G14, Pasir Puteh 2-K2, Tanah Merah 2-K1, Kuala Krai 2-K5, Golok 2-J4, Sungei Patani 2-I6, Kulim 2-I11, Kuala Kangsar 2-M4, Segamat 3-G4/8, Jerantut 3-C2, Cameron Highlands 3-C1. **No Jitra, Kampar, Slim River, Muar, Johore Bahru or Singapore sheets.**
- Sample: G. Bedong 2-N7, `https://maps.lib.utexas.edu/maps/ams/malaya/txu-pclmaps-oclc-6538748-g-bedong.jpg`, 4778 × 5592 px at 300 dpi, about 5 MB JPG. Sheet note: "Survey of India Edition 1940 – AMS 1 1943; Second Survey of India Edition 1944 – AMS 2 1944". Lat/long neatline ticks are present, so it is easy to georeference.
- Licence: public domain (US govt). Wikimedia Commons mirrors the PCL L705 scans (search "Map by the US Army Map Service … malaya … txu-pclmaps-oclc-6538748").

**NLA / Trove "[Malaya 1:63,360] / F.M.S. Surveys" — CATALOGUE, BLOCKED**
- About 380 items, 1943–1949, colour, 47 × 47 cm.
- https://nla.gov.au/nla.obj-233686880/view ; also https://nla.gov.au/nla.obj-257425378 and https://nla.gov.au/nla.obj-257424499
- This is probably the most complete digitised one-inch set. Check whether the Jitra, Kampar, Slim River, Muar/Bakri, Ayer Hitam and Singapore sheets are present.

**NLA "Singapore and Johore", FMS Survey Dept 1942, 1:63,360, 53 × 67 cm — CATALOGUE**
- https://nla.gov.au/nla.obj-232842679 ; also "Singapore and Johore Bahru" https://nla.gov.au/nla.obj-233357248
- A probable pre-fall special sheet. Key for the Singapore Island battle.

**NUS "Historical Maps of Singapore" — CATALOGUE, BLOCKED**
- https://libmaps.nus.edu.sg/maps/1945 is HIND 1035 sheet 3L/12, 4th edition, "Singapore & Johore Bahru" 1:63,360, **already georeferenced** and viewable as GIS layers.
- https://libmaps.nus.edu.sg/maps/1943 is a 1943 Singapore & Johore topographical map, 1:63,360.
- The site holds 31 georeferenced map sets, 1846–2010. **Best ready-made georeferenced Singapore base.**

**AWM "Singapore & Johore Bahru", Malaya 1 inch to 1 mile — CATALOGUE**
- GSGS, revised by 7 Ind. Air Survey Coy, reproduced June 1945. https://www.awm.gov.au/collection/LIB100041315
- The AWM library has many such sheets but is generally catalogue-only (no scan).

**British Library IOR/X/14251** holds HIND 1035 sheets (catalogue only, not digitised), e.g. https://searcharchives.bl.uk/catalog/037-002246289

**Verdict.** (a) **Best terrain source**: colour-separable plantation, padi, swamp and contours. Use for key battle areas and to calibrate how terrain classes read on the 1:253,440 sheets. Too many sheets to digitise the whole peninsula at once. (b) Style: the classic British one-inch colour look; excellent reference for the game's palette.

### 1D. Other pre-war and wartime small/medium-scale maps

| Title | Scale | Date | Host / URL | Status | Use |
|---|---|---|---|---|---|
| "Map of British Malaya", Survey Dept, Kuala Lumpur | 1:760,320 (12 mi/in) | 1921 | Stanford, public domain: https://purl.stanford.edu/cx983dv4026 | CATALOGUE | Style reference (relief shading, colour). Network too early: east coast line incomplete. |
| War Office "Map of the Malay Peninsula and South China Sea" (railways revised 1931), the copy FDR studied on 6 Dec 1941 | small | 1926/1931 | Google Arts & Culture: https://artsandculture.google.com/asset/map-of-malay-peninsula-and-south-china-sea/VgGtzv1V9cMPbA | CATALOGUE | Style and anecdote. |
| "Malaya 1939", FMS/SS map showing railways, roads, tracks, footpaths | ? | 1939 | NAS Singapore (search "Malaya 1939" in Maps & Building Plans) | CATALOGUE | **Network check for 1939–41.** |
| L.H.Q. Malaya Command map, Batu Pahat – Muar – Kluang – Segamat, from FMS Surveys No. 133-1941 | 1:190,080 (3 mi/in) | 1941 | NAS: https://nas.gov.sg/archivesonline/maps_building_plans/record-details/98eb6fac-d787-11e9-90d4-001a4a5ba61b | CATALOGUE | A **contemporary staff map** of the Muar/Bakri battle area. Permission needed for reuse. |
| "Singapore and Southern Malaya" survey map | ? | 28 Jan 1942 | NAS (Maps & Building Plans) | CATALOGUE | Contemporary. |
| "1941 RAF map of the Malay Peninsula" | ? | 1941 | Roots.gov.sg: https://www.roots.gov.sg/collection-landing/listing/1388408 | CATALOGUE | Airfields. |
| OSS "Roads and railroads of Malaya", provisional edition | ~1:2,000,000 | 1942 | Stanford OSS collection (SearchWorks) | CATALOGUE | US intelligence summary of the road/rail net with classification. Small scale. |
| FMS Railways illustrated map | – | 1930s | Roots.gov.sg: https://www.roots.gov.sg/Collection-Landing/listing/1609047 | CATALOGUE | Style and route check. |
| Map of FMS Railways showing lines open/closed/under construction | – | 1931 | UK National Archives (Kew) catalogue (search FMSR 1931 map) | CATALOGUE | Rail network baseline. |
| Japanese gaihōzu (外邦図): e.g. 陸地測量部 "Motor map of Malaya" 1:760,320 (1937); 英領マレー 1:1,140,480 (1942) | small | 1937–42 | NDL guide: https://ndlsearch.ndl.go.jp/rnavi/maps/post_302 ; Tohoku Univ. gaihōzu digital archive; Kyoto CSEAS map collection https://map.cseas.kyoto-u.ac.jp/ | CATALOGUE | The **Japanese planning view** of the road net. Good for asymmetric-information flavour and style. |

### 1E. Southern Thailand (Singora/Songkhla, Hat Yai, Patani, Sadao)

This is the weakest-covered area.
- **PCL GSGS 4218 "Burma and Thailand 1:253,440"** (https://maps.lib.utexas.edu/maps/ams/burma_and_thailand/, FETCHED index): the southernmost sheet held is **B-47 J "Thailand & Malaya – Phuket & Nagorn Sridharmraj"**, which is north of Songkhla. This series uses IMW-style numbering (`B-47 J`) instead of the Indian `2A` style.
- **PCL AMS L509 "Indochina and Thailand 1:250,000"** (1954+, FETCHED list) stops at NC 47-15 Nakhon Si Thammarat. There is no Songkhla/Pattani sheet.
- **ANU HIND 1076 2F Yala** covers Patani/Yala. **2A/2B (Songkhla/Hat Yai) need checking** at ANU.
- Fallbacks: Kirby Map 5 (Malaya) and Map 8 (Kedah), plus modern OSM. The Thai road/rail net in the area was simple in 1941: the Hat Yai junction, the Songkhla branch, the line to Padang Besar, and the line via Yala to Sungai Kolok.

---

## 2. Campaign maps from official histories and despatches

| Source | Maps | Access | Licence | Verdict |
|---|---|---|---|---|
| **Kirby et al., *The War Against Japan* vol. I, *The Loss of Singapore* (HMSO 1957)** | Has colour maps with **natural jungle in green and plantations (mostly rubber) by tree symbol**, roads in black/red/brown. Maps: Map 5 Malaya (p.153); Sketch 4 dispositions, airfields and air units 8 Dec 1941; Map 6 Kota Bharu; Map 8 Kedah; Map 9 Jitra 11–12 Dec; Map 10 Gurun; Map 12 Perak; Sketch 5 Grik Road; Map 13 Kampar; Map 14 Selangor; Map 15 Kuantan; Map 16 Slim River 7 Jan; Bakri; Bukit Pelandok defile; Northern Johore (mid–late Jan); Mersing & Endau; trunk road southern Johore 27–31 Jan; Southern Johore 24–31 Jan; Singapore Island dispositions Feb 1942; assault 8–9 Feb; ops 10 Feb; ops 11 Feb; Singapore Town 12–15 Feb. | archive.org: https://archive.org/details/war-against-japan-vol-1 (open, PDF 18.7 MB; JP2 zip 893 MB, likely holding the fold-outs at full resolution). Text: https://archive.org/stream/war-against-japan-vol-1/WarAgainstJapanVol1_djvu.txt (FETCHED). Lending copy: https://archive.org/details/waragainstjapanv0001majo (restricted). HyperWar lists the title but has **no online copy**. Map files are on archive.org data-nodes (BLOCKED here). | UK Crown, published 1957: expired | **Best source for front lines and dispositions by date**, and the **best visual-style model** (green jungle and rubber symbology at operational scale). |
| **Wigmore, *The Japanese Thrust* (AWM official history vol. IV, 1957)** | Maps: Malaya (p.54); Location of forces 8 Dec 1941 (p.105); Japanese objectives; opening moves; withdrawal across the Perak; Western Johore 25 Jan; Japanese conquest of Malaya (p.280); Dispositions Singapore Island 7 Feb; Western front 10 Feb. Sketch maps: Kota Bharu 8 Dec; fall of Jitra; advance to Slim River; Kuantan; Perak to Johore; Westforce front 14 Jan; Gemas; Bakri; withdrawal from Bakri; Mersing–Endau; Ayer Hitam; Nithsdale Estate; Namazie Estate; Ayer Bemban; 22 Bde 8 Feb; Bulim line 9 Feb; Causeway sector 9 Feb; SW front 12 Feb; Singapore 14 Feb. | AWM chapter PDFs. Volume page: https://www.awm.gov.au/collection/C1417233. Front-matter PDF (FETCHED via S3): https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1070094/document/5519423.PDF. Other chapters follow `…/awm-media/collection/RCDIG10701xx/document/NNNNNNN.PDF`; the IDs are on each chapter's record page. Commons has "Singapore map 1942.jpg" (Singapore dispositions) from this volume. | Commonwealth of Australia, 1957: expired | B/W line maps. Good for **dated dispositions** and the Johore battles. Style is plain. |
| **Indian official history, *Campaigns in South-East Asia 1941–42* (Bisheshwar Prasad ed., 1960)** | Campaign maps (not inspected) | archive.org: https://archive.org/details/campaigns-in-south-east-asia-1941-42 (open; PDF 276 MB, text PDF 29 MB, djvu txt) | Govt of India, 1960: probably expired (60-year term). Verify. | Secondary cross-check for Indian formations' positions. |
| **Percival's despatch, *London Gazette* Supplement 38215 (26 Feb 1948), pp.1245–1346** | **No maps printed.** The appendix list was checked: App. A–K are all text, with the Order of Battle in App. B (p.1340). Uses Malay Grid references (e.g. p.1344). | https://www.thegazette.co.uk/London/issue/38215/supplement/1245/data.pdf (one PDF per page; change the page number). FETCHED. | Crown 1948: expired | Text only. Useful for **grid-referenced lines** that can be plotted after the Malay Grid is set up. Brooke-Popham's despatch (Gazette 38183) is similar. |
| Percival, *The War in Malaya* (1949) | Sketch maps | archive.org: https://archive.org/details/dli.ernet.353 (Digital Library of India) | Author's copyright: Percival died 1966, so UK protection runs to 2036. **Not public domain.** | Reference only; do not reproduce. |
| Kirby atlas reprint (Naval & Military Press: all 223 maps from the UK War Against Japan series) | – | commercial | – | Convenient print copy of the colour maps. |

---

## 3. Railway and road network as of December 1941

**Authoritative period sources**, in order of preference:
1. GSGS 4253/4254/4255 state maps (railways open / under construction; roads metalled / unmetalled / cart track).
2. NAS "Malaya 1939".
3. The 1931 FMSR network map at Kew.
4. OSS "Roads and railroads of Malaya" (1942).
5. Kirby Map 5.

The one-inch sheets give fine detail.

**Railways that existed in Dec 1941** (standard: metre gauge). This list is from general knowledge; verify each item against the sheets.
- **West coast main line:** Prai/Butterworth – Bukit Mertajam – Sungei Patani – Alor Star – Arau – Padang Besar, joining the Royal State Railways of Siam (through-running from 1918). South of Bukit Mertajam: Taiping – Ipoh – Kampar – Tapah Road – Tanjong Malim – Kuala Lumpur – Seremban – Tampin – Gemas – Segamat – Kluang – Johore Bahru, then the **Causeway (opened 1923–24; breached 31 Jan 1942)** – Bukit Timah – Tanjong Pagar (new station 1932).
- **East coast line:** Gemas – Mentakab – Kuala Lipis – Gua Musang – Kuala Krai – Pasir Mas – Tumpat, **completed 1931**. Pasir Mas – Rantau Panjang links to the Siamese line at Sungai Golok (1921).
- **Branches, believed open in 1941** (verify each): Bukit Mertajam – Prai; Taiping – Port Weld; Tapah Road – Teluk Anson; Kuala Lumpur – Klang – Port Swettenham; Kuala Lumpur (Sentul) – Batu Caves; Seremban – Port Dickson; Tampin – Malacca.
- **Branches possibly closed before 1941:** Kuala Selangor, Tronoh, Ayer Tawar. **Verify on the sheets.**
- **Siam (southern line):** Bangkok – Thung Song – Hat Yai junction. From Hat Yai: the **Songkhla branch** (open 1941, closed 1978), the line to Padang Besar, and the line via Khok Pho ("Pattani" station) – Yala – Sungai Kolok.
- **Ignore (built or changed later):** the Kra Isthmus railway (1943); the Burma–Thailand railway (1942–43); all post-war lines (Jurong 1965, KTM double-tracking, the Kuantan / East Coast Rail Link, etc.).
- **Japanese removals during the occupation** (affects only post-Feb-1942 maps): branches and sections were lifted for the Burma–Thailand railway. Secondary sources say "nearly 300 miles of line". Usually cited are parts of the east coast line, Tampin – Malacca and other branches. **Do not use 1943–45 Japanese or Allied maps for the rail net without cross-checking**, although most Allied 1944–45 reprints show the pre-war net, because they were compiled from pre-war surveys.

**Roads.** The main trunk road ran Singora/Hat Yai – Sadao – Changlun – Jitra – Alor Star – Sungei Patani – (Prai) – Taiping – Kuala Kangsar – Ipoh – Kampar – Tapah – Slim River – Tanjong Malim – Rawang – Kuala Lumpur – Seremban – Tampin – Gemas – Segamat – Labis – Yong Peng – Ayer Hitam – Kulai – Johore Bahru. Other routes:
- Parallel west coast roads: Klang – Morib – Port Dickson – Malacca – Muar – Batu Pahat – Pontian.
- **Patani – Yala – Betong – Kroh – Grik / Kuala Kangsar road** (the "Krohcol" axis).
- Kuala Lumpur – Bentong – Karak – Temerloh – Maran – Kuantan.
- Gemas – Kuala Pilah.
- Kluang – Mersing – Endau.

Points to check on the sheets:
- Kota Bharu had **no direct road link to the west coast** in 1941; that link came only with the East–West Highway (1982). The rail line was its main overland link.
- There was **no continuous east coast road** from Kota Bharu to Kuantan; there were river ferries and gaps.

Classify roads using the sheet legend: "metalled" vs "unmetalled / cart track".

---

## 4. Modern vector and raster data, and where 1941 differs

| Dataset | Use | 1941 caveats |
|---|---|---|
| **OpenStreetMap** (Geofabrik `malaysia-singapore-brunei` and `thailand` extracts) | Rivers, coast control points, railway alignments. OSM tags `railway=abandoned/razed` for the Songkhla branch, Port Weld, Teluk Anson and Malacca lines, which helps trace pre-war routes. | Road net is modern (expressways, East–West Highway, FELDA roads). Use only for GCPs and alignment snapping. |
| **OpenHistoricalMap** | Possible dated rail/road features | Coverage of Malaya is likely sparse. Check. |
| **Natural Earth** 10m coastline, rivers, lakes | Overview map and insets | Modern reservoirs appear as lakes. |
| **Copernicus GLO-30 / SRTM DEM** | Relief and hill-shading for the game map; slope for movement costs | Relief is essentially unchanged, apart from reservoirs and open-cast tin-mine pools around Kinta and Selangor (some already existed in 1941). |
| **NUS libmaps** georeferenced layers | Singapore 1:63,360 (1945) already warped | See §1C. |

**Known 1941 vs today differences to correct manually**

- **Singapore**
  - Land area has grown about 25% by reclamation (≈580 → ≈730 km²): the Marina Bay / East Coast Park shoreline, Changi Airport land, Jurong Island (formed from about seven islets), Tuas, Pulau Tekong and Sentosa changes.
  - Reservoirs existing in 1941: MacRitchie, Lower Peirce, and Seletar (opened 1940, enlarged 1969 as Upper Seletar).
  - Reservoirs that did **not** exist in 1941: Upper Peirce (1975), Kranji (1975, dammed the Kranji estuary, the scene of the 9 Feb landing), Pandan, Bedok, Marina, Punggol/Serangoon.
  - **Kranji and Sungei Buloh mangroves** were far more extensive in 1941.
  - The Tengah, Sembawang, Seletar and Kallang airfields existed. Changi airfield did not (it was built by POWs in 1943–44).
  - New towns (Jurong, Woodlands, Tampines etc.) were rubber and kampong in 1941.
- **Causeway**: the single 1924 causeway carried both road and rail. The Second Link (1998) did not exist.
- **Peninsula**
  - Modern reservoirs to remove include Kenyir (1985), Temenggor/Banding (1970s), Muda/Pedu (1969) and Linggiu (1990s). **Chenderoh dam on the Perak River (1930) did exist.**
  - Large Felda and oil-palm clearances since the 1950s mean modern land cover is useless for 1941 jungle extent. In 1941 **rubber dominated**; oil palm covered only a few tens of thousands of acres (mainly Selangor and Johore).
  - Kedah/Perlis padi plain extent is broadly similar to today.
  - Penang and Port Klang reclamation; Putrajaya and Cyberjaya.
  - Coastline accretion and erosion at river mouths (Kelantan delta, Perak) is modest at game scale.
- **Thailand**: Hat Yai has grown from a railway junction into the regional city; Songkhla is the old provincial town.

---

## 5. Recommended pipeline

1. **Geometry base:** HIND 1076 / GSGS 4218 1:253,440 degree sheets (ANU), about 20 sheets. Georeference each by its 1° corner coordinates, which is trivial because the sheets are exact degree squares. Fill the gaps with:
   - GSGS 4253 Pahang (PCL, in hand);
   - GSGS 4254 Kedah and 4255 Perak (ANU, 1:126,720, 1942 reprints of pre-war maps; best for Jitra and Kampar);
   - PCL L705 one-inch sheets where held.
2. **Terrain classes:** sample one-inch sheets (NLA FMS 1:63,360 set; PCL L705; NUS Singapore) over each battle area. Read jungle, rubber, padi, swamp and built-up, then generalise to hexes. Cross-check with Kirby's colour maps, which show jungle in green and rubber by symbol.
3. **Network:** trace from the 1942 GSGS state maps and HIND 1076. Classify metalled / unmetalled / track. Snap to OSM alignments, including abandoned railways.
4. **Situation overlays:** Kirby maps (dated lines), Wigmore sketch maps, Gazette text grid references.
5. **Style:** Kirby colour maps plus the one-inch GSGS 4203 palette (brown contours, blue water, green jungle, red roads, purple overprint grid).

## 6. Hosts to allow-list for the next step
`openresearch-repository.anu.edu.au`, `digitalcollections.anu.edu.au` (HIND 1076, GSGS 4254/4255), `nla.gov.au` (and Trove image servers) for the FMS 1:63,360 set and Singapore & Johore 1942, `libmaps.nus.edu.sg`, `nas.gov.sg`, archive.org data-nodes (`*.us.archive.org`) for the Kirby fold-out maps, `s3-ap-southeast-2.amazonaws.com` (AWM PDFs; this one worked).

## Wanted one-inch sheets (battle areas), derived 2026-12-18

The numbering scheme was checked against the known sheets Penang 2I, Kuala Lipis 2O, Temerloh 3C, Port Dickson 3F, Mersing 3H, Singapore 3L, and Singapore & Johore Bahru 3L/12. Within a 4° block, the degree squares A–P are numbered row-wise from the NW corner (A–D is the top row, west to east). Each degree square divides into 15′ sheets 1–16 in the same row-wise order. Confirm each sheet by its title, because border sheets are ambiguous.

| Priority | Battle | Sheet | Check name / centre |
|---|---|---|---|
| 1 | Slim River | 3B/2 (+3B/7 Tanjong Malim) | Trolak 3.92N 101.37E |
| 1 | Singapore NW (landing beaches, Kranji, Bukit Timah) | 3L/11, 3L/12 | 3L/12 = NUS libmaps/1945 |
| 2 | Jitra | 2E/10 (+2E/14 Alor Star) | 6.27N 100.42E |
| 2 | Kampar | 2N/9 | 4.31N 101.15E |
| 2 | Muar–Bakri–Parit Sulong | 3G/15, 3K/4 | 2.05N 102.6E; 1.98N 102.87E |
| 3 | Gemas / Gemencheh | 3G/6, 3G/7 | 2.55N 102.4–102.6E |
| 3 | Kroh / the Ledge | 2I/8 or 2J/5 (border) | 5.70N 101.0E |
| 3 | Gurun | 2I/2 | 5.82N 100.47E |
| 3 | Kuantan | 3D/1, 3D/2 | 3.8N 103.2–103.33E |

**Received 2026-12-18:** NLA nla.obj-257424152 is HIND 1035 sheet 3B/2 "Sungkai", 4th edn 1945. It covers Trolak, Kampong Slim, Slim River Bridge and the Klapa Bali, Tilau and Cluny estates. The sheet number derived above was correct. Two downloads are kept in cache/maps/nla_raw/257424152/ (not in git):
- **JPG:** 3875×5000 at 150 dpi, about 8 m/px on the ground, 7.6 MB.
- **TIF:** 12188×15728 at 600 dpi, about 2 m/px, 575 MB raw.

The JPG is enough for terrain classes, roads, milestones and most names. The TIF adds legible rubber hatching, small estate names and tracks. **Policy:** JPGs for the other sheets; the TIF only for a sheet that needs close reading.

**Received 2026-12-18 (2):**
- **HIND 1035 sheet 3L/12 "Singapore & Johore Bahru", 4th edn 1945.** Full-resolution TIF: 19338×14453 px, about 838 MB, sha256 f3bf5ff1…5f63. Stored as cache/maps/nla_raw/singapore_tif/singapore.tif, rebuilt from two `split` parts. This is an enlarged special sheet, about 103°37′–104°E. It covers the whole island, including the NW landing coast (Sarimbun, Kranji), the Johore Strait and Johore Bahru, with an inset for the southern islands.
  - **Caveat:** its reliability diagram shows revision from 1945 air photographs and airfield information to March 1945. A few features may be post-February 1942, such as wartime Japanese airfield works. Cross-check against the 1:63,360 Survey Dept sheets from before 1942 where it matters.
- **NLA nla.obj-257427896: HIND 1035 sheet 3L/11 "Johore: Kangkar Choh" (part of), 2nd edn 1944.** The 1st edition is FMS Surveys to Jan 1928 with partial revision to Dec 1935, copied by the War Office in 1941. The JPG is 3663×5000. It covers SW Johore from the Pontian district to Tanjong Kupang and the western Johore Strait. It is pre-war survey content, so it is a good 1941-state source for the western approach.
