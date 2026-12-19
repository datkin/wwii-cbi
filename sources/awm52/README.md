# AWM52: 8th Australian Division war diaries, Malaya, Dec 1941 – Feb 1942 (audit and fetch)

Audit date 2026-12-19. All 45 relevant items are **digitised** and public on www.awm.gov.au. The first audit
downloaded 22 PDFs (1.49 GB); the extraction batch of the same day downloaded the other 38 bundled PDFs in full (about
8.4 GB, including the full 2/15 Fd Regt item in place of the earlier page range), so **every item is now downloaded** to
`cache/uploads/awm52/<unit>/` (git-ignored) and **every unit is extracted** (see "Extraction status" below). The
item-by-item list is `catalogue.csv`: AWM control symbol, collection and PDF URLs, pages, size, kind,
legibility, sampled content and local file.

## How the AWM serves these files

- Series → item pages: `https://www.awm.gov.au/collection/C…`. The page's `drupal-settings-json` gives
  `accessionNumber` and the PDF link.
- **Older scans (RCDIG…)** are bundled at `s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIGn/bundled/RCDIGn.pdf`.
  They are greyscale, about 0.25 MB a page. A few HQ items (1/5/17, 1/5/19) use `…/RCDIGn/document/nnnn.PDF` instead;
  those are bitonal photocopies, degraded but legible.
- **Newer scans (AWM2019.366.x, AWM2020.71.x, AWM2021.62.x, AWM2022.5.x)**, which cover artillery, engineers,
  AASC and the MG Bn, are high-resolution colour at **3–4 MB a page**. The RAA HQ Jan–Feb item alone is 1.52 GB.
  Each page is also served singly at `…/<ACC>/large/<id>.JPG` (the full-size page) and `…/<ACC>/screen/<id>.JPG`
  (463×653, about 0.4 MB, enough to identify a page but not to read figures). The ids appear in order on the
  item page. With this you can **fetch a page range** instead of the whole PDF. That is how 2/15 Fd Regt
  pp 78–215 was fetched; the pages were rebuilt into a PDF with img2pdf, so there was no re-encoding.
- The newer PDFs have small page boxes. Render them with `pdftoppm -scale-to 1400` or larger, not `-r 100`.
- No requests were refused. User-Agent was generic, with 2 s between requests.

## Extraction status (2026-12-19)

Every unit below has its own folder with `README.md` (sections (a) day-by-day, (b) cross-checks, further sections, open points),
`transcript.md`, `page_map.csv` (every page of every item), `events.csv`, `strengths.csv` and stand proposals (`STANDS_NOTES.md`,
or README section (d) for 2/30 Bn). Extra tables: `engagements.csv` (gun/tank/MG actions), `itinerary.csv` (HQ moves),
`fire_tasks.csv` and `ammunition.csv` (artillery), `demolitions.csv` (engineers), `logistics.csv` (AASC/MT), `lessons.md` (8 Div GS).
All stand proposals have been applied to `analysis/stands/stands.csv` (one `CHANGELOG_awm52_<tag>.md` per unit; stands v0.3-v0.23).
**Provenance:** almost every Jan-Feb text is a reconstruction written in captivity or soon after (records destroyed); contemporary
Jan-Feb records are the exception (2/26 Bn log to 31 Jan, 60 Bty 2/10 Fd Jan log, HQ RAA Jan notes pp.174-229, 2/3 Res MT Coy).
Each README says which pages are which. `[?]`/`[illeg]` counts below are those in `transcript.md`.

| Unit (folder) | Cite tag | Items (pp) | Pages mapped | Transcribed in full | Contemporary? | [?] / [illeg] |
|---|---|---|---|---|---|---|
| 2/29 Bn (`2-29Bn`) | awm52-2-29 | 8/3/29/7 (147) | 147 | Dec log; Jan-Feb log; CO's comments | Dec yes; Jan-Feb from memory (Apr 42) | 25 / 6 |
| 2/30 Bn (`2-30Bn`) | awm52-2-30 | 8/3/30/7-11 | (in README) | Jan-Feb log, Narratives 1-4 | Log near-contemporary; narratives later | 16 / 0 |
| 2/4 A-Tk Regt (`2-4ATkRegt`) | awm52:4/4/4/12 | 4/4/4/12 (164) | 164 | Dec-Feb diary and App C | Fair copy | 4 / 1 |
| 2/19 Bn (`2-19Bn`) | awm52-2-19 | 8/3/19/5-9 (1,075) | 254 + 821 (messages index) | Jan-Feb C.2118, appendices, citations | Written up after 13 Feb; Dec contemporary; messages Dec 41 only | 69 / 8 |
| 2/26 Bn (`2-26Bn`) | awm52-2-26 | 8/3/26/7 (184) | 184 | Jan log, Narratives 1-5, Feb log | Nov-Jan yes; Feb typed at Changi | 8 / 1 |
| 2/18 Bn (`2-18Bn`) | awm52-2-18 | 8/3/18/12-14 (207) | 207 | Jan-Feb narrative; Op Order No.1 | Jan-Feb reconstruction | 56 / 11 |
| 2/20 Bn (`2-20Bn`) | awm52-2-20 | 8/3/20/10-11 (229) | 229 | Jan Versions A/B, Endau Force, Feb narrative; Dec log | Jan-Feb Changi; Oct-Dec yes | 12 / 1 |
| HQ 27 Bde (`HQ27Bde`) | awm52-27bde | 8/2/27/11-13 (349) | 349 | Log 14 Jan-15 Feb, Gordons extracts, App C | Jan fair copy; Feb reconstruction | 12 / 3 |
| HQ 22 Bde (`HQ22Bde`) | awm52-22bde | 8/2/22/9 (173) | 173 | Jan-Feb log, X Bn App A, Taylor App B, casualty returns | Fair copy at Changi | 33 / 4 |
| 2/4 MG Bn (`2-4MGBn`) | awm52-2-4mg | 8/5/4/8 (47) | 47 | Whole diary | Reconstruction from memory | 3 / 5 |
| HQ 8 Div GS (`HQ8DivGS`) | awm52-8divgs | 1/5/17/4-5 (206) | 206 | Jan-Feb log, App B-C; all "Notes and reports" (lessons.md) | Reconstruction (original burnt 15 Feb) | 94 / 46 |
| 2/10 Fd Regt (`2-10FdRegt`) | awm52-2-10fd | 4/2/10/6-7 (196) | 196 | Jan-Feb typescripts, 60 Bty log, position tables | Typescripts 29 Mar 42; 60 Bty log yes | 51 / 10 |
| 2/15 Fd Regt (`2-15FdRegt`) | awm52-2-15fd | 4/2/15/4 (215) | 215 | Regimental narrative, battery diaries, appendices | Captivity reconstruction | 31 / 54 |
| HQ RAA (`HQRAA`) | awm52-raa | 4/1/15/3-5 (654) | 654 | Jan log (artillery), Jan notes, Feb log, App B, E | Changi reconstruction; Jan notes yes | 82 / 6 |
| HQ RAE (`HQRAE`) | awm52-rae | 5/5/12/5-6 (168) | 168 | Jan-Feb | Reconstruction; Dec yes | 8 / 3 |
| 2/12 Fd Coy (`2-12FdCoy`) | awm52-2-12fdcoy | 5/13/12/5-6 (199) | 199 | Jan-Feb (51 demolitions) | Captivity fair copy | 6 / 2 |
| 2/10 Fd Coy (`2-10FdCoy`) | awm52-2-10fdcoy | 5/13/10/4 (57) | 57 | All but nominal rolls (43 demolitions) | Reconstruction (Selarang) | 14 / 4 |
| HQ 8 Div AASC (`HQ8DivAASC`) | awm52-aasc | 10/2/23/5-7 (134) | 134 | Jan-Feb; Dec logs and supply papers | Jan-Feb fair copy ~Apr 42 | 10 / 1 |
| 2/3 Res MT Coy (`2-3ResMTCoy`) | awm52-2-3mt | 10/11/3/3-4 (150) | 150 | Jan; Dec III Corps lifts | Yes | 8 / 1 |
| Admin HQ AIF Malaya (`AdminHQAIFMalaya`) | awm52-adminhq | 1/5/19/7-8 (484) | 484 | Dec supply entries; 16-19 Feb | Dec yes; no Jan or 1-15 Feb item | 6 / 1 |
| 8 Div Amn Sub Park (`8DivAmmSubPark`) | awm52-asp | 10/32/28/3-4 (509) | 509 | Malaya Jan-Feb (two reconstructions) | C Section was in Australia; Jan original lost | 5 / 3 |

**Gaps that remain:** no AWM52 item exists for the 8 Div AASC sub-units (supply column, petrol, ammunition and brigade companies)
after mid-1941; Admin HQ has no January or 1-15 Feb item; 2/3 Res MT Coy has no February item. Cross-unit syntheses live in
`analysis/stands/STANDS.md`, `docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md`.

## Coverage matrix (audit, before the extraction batch)

D = downloaded, A = digitised online but not downloaded (size or priority), – = no item exists in AWM52.

| Pri | Unit | Series | Dec 41 | Jan 42 | Feb 42 | Notes |
|---|---|---|---|---|---|---|
| 1 | 2/30 Bn | 8/3/30 | D | D | D | Plus Jan–Feb appendices (nominal roll with the date and place of each casualty) and maps |
| 2 | 2/4 A-Tk Regt (catalogued as "4 Anti-Tank Regiment") | 4/4/4 | D | D | D | One item, 12/41–2/42, 164 pp |
| 3 | 2/19 Bn | 8/3/19 | A | D | D | Dec: diary plus 3 volumes of messages (233 MB), all before contact |
| 3 | 2/29 Bn | 8/3/29 | D | D | D | One item, mostly manuscript |
| 4 | 2/26 Bn | 8/3/26 | D | D | D | One item, 11/41–2/42 |
| 5 | 2/15 Fd Regt | 4/2/15 | D (from 21 Dec) | D | D | Item covers 9/41–2/42; pp 1–77 (Sep–mid-Dec) not fetched |
| 6 | 2/12 Fd Coy RAE | 5/13/12 | A | D | D | Dec is inside the Aug–Dec item (510 MB) |
| 7 | HQ 8 Div AASC | 10/2/23 | A | D | D (to 18 Feb) | Oct–Dec 313 MB; a POW-period item from Feb 42 (37 MB) is A |
| 7 | 2/3 Reserve MT Coy | 10/11/3 | A (31 Dec is in the Jan item) | D | **–** | Oct–Dec item 440 MB |
| 7 | Admin HQ AIF Malaya (A/Q) | 1/5/19 | D | **–** | D (17 Feb on; mostly POW period) | No January item |
| 7 | 8 Div Supply Column, Ammunition Coy, Petrol Coy, 22 Bde Coy AASC | 10/37/11, 10/32/18, 10/25/8, 10/16/2 | **–** | **–** | **–** | No item after mid-1941. **Missing.** |
| 7 | 8 Div Ammunition Sub Park, C Section | 10/32/28 | A | A | A | 830 + 890 MB. A screen-image check suggests C Section was in Australia; low value |
| 8 | HQ 8 Div GS (HQ AIF Malaya) | 1/5/17 | **–** | D | D | Plus D "Notes and reports on the Malayan campaign" (lessons). The 8 Div AQ series (1/5/18) stops in 1940 |
| 8 | HQ 22 Bde | 8/2/22 | A | A | A | One item, 11/41–5/42, 43 MB |
| 8 | HQ 27 Bde | 8/2/27 | D (+ appendices A) | D | D | |
| 8 | HQ RAA 8 Div | 4/1/15 | A | A | A | Jan–Feb is 436 pp, **1.52 GB**: a typescript daily log, high value. Fetch a page range |
| 8 | HQ RAE 8 Div | 5/5/12 | A | A | A | Jan–Feb 48 MB |
| 9 | 2/18 Bn | 8/3/18 | A | D | D | Plus a 2-page map, D |
| 9 | 2/20 Bn | 8/3/20 | A | D (thin) | D (thin) | Jan–Jun item, written up in March 1942 |
| 10 | 2/10 Fd Regt | 4/2/10 | A | A | A | Jan–Feb 275 MB: narrative with rounds fired, battery grid refs |
| 10 | 2/4 MG Bn | 8/5/4 | – (in Australia) | A (voyage, arrived 24 Jan) | A | Island only, 8–15 Feb |
| 10 | 2/10 Fd Coy RAE | 5/13/10 | – | A | A | 177 MB, not checked |

**Gaps:** the 8 Div AASC sub-units (supply column, petrol, ammunition and brigade companies) have nothing
for the campaign. Admin HQ AIF Malaya has no January item. 2/3 Res MT Coy has no February item. HQ 8 Div GS
has nothing before 1 Jan. Several battalions' Jan–Feb diaries are retrospective narratives written in captivity
or in Australia (2/19, 2/18, 2/20, and part of 2/30), not contemporary daily logs.

## What the samples showed (kind and data content)

- **Contemporary daily logs with times:** 2/4 A-Tk (by battery, gun counts and types, positions by milepost),
  2/26 (C.2118 typescript), 2/29 (manuscript, pencil in the Bakri section, fair to poor), 2/12 Fd Coy (numbered
  serials, demolitions by milepost and time), HQ AASC, 2/3 Res MT Coy (vehicles per lift by section), HQ 27 Bde,
  HQ AIF Malaya GS.
- **Ammunition figures:** **2/15 Fd Regt battery diaries have a "rounds fired per troop" column** (C–G Tps)
  for each day, plus totals for each phase (e.g. Ayer Hitam–Sempang Rengam 1,650 rds). HQ AASC gives echelons of
  ammunition, petrol in gallons and supplies in tons. 2/10 Fd Regt (not downloaded) gives rounds per task.
- **Strengths:** weekly field returns (AF W.3008/3009) in 2/26, 2/15, 2/4 A-Tk and 2/30 Dec; 2/20 gives a
  strength at 31 Jan.
- **Casualties:** the 2/30 nominal-roll appendix gives the date and place for each KIA/DOW/WIA. 2/15 has battle
  casualty lists by battery. Battalion narratives give casualties per action.
- **Map references:** 2/15, 27 Bde, 2/18 and 2/29 give 6-figure grid refs. Most others use milepost (m.p.) references.

## Best files to cross-check our Japanese documents

1. **2/30 Bn Jan–Feb**, `cache/uploads/awm52/2-30Bn/RCDIG1027059.pdf` (log for 10–13 Jan, Johnston's Gemas
   ambush narrative, ambush sprung about 16:15 on 14 Jan, island entries). Compare with the **11th Inf 3rd Coy
   diary at Gemas, 16–18 Jan** (`sources/jacar/11inf_3coy_1942/`: "three counter-attacks repulsed"). Also
   `RCDIG1027061.pdf` for 2/30 casualties by date and place.
2. **2/4 A-Tk Regt**, `cache/uploads/awm52/2-4ATkRegt/AWM2019.366.1005.pdf`: tank kills at Gemas and Bakri, gun
   positions and losses. Compare with the 25th Army **Bakri** Map 2 and the loss of the Gotanda company
   (`sources/jacar/bakri/`). This should settle the date of the tank attack (18 or 19 Jan).
3. **2/29 Bn**, `2-29Bn/RCDIG1026851.pdf`, and **2/19 Bn Jan–Feb**, `2-19Bn/RCDIG1021337.pdf`: the Bakri
   T-junction, the road blocks east of Bakri and at Parit Sulong, and the break-out. These check the 25th Army
   dating of the II/5 Guards road block (19 or 20 Jan) and its Table 1 claims.
4. **2/15 Fd Regt**, `2-15FdRegt/AWM2019.366.625_p078-215.pdf`: rounds fired per troop per day, map refs and
   casualties. 65 Bty was at Bakri, so it bears on the Bakri summary. On the island it checks the 11th Inf
   3rd Coy's Hill 130, 12 Feb ("18 of 20 casualties by shell splinters"), and the **Singapore summary**.
5. **2/12 Fd Coy RAE Jan–Feb**, `2-12FdCoy/AWM2020.71.2381.pdf`: demolition times by milepost between Segamat
   and Labis. Compare with the 3rd Coy diary ("about 6 blown bridges between Segamat and Labis cost the lorries
   about 6.5 h").
6. **HQ 8 Div AASC Jan–Feb**, `HQ8DivAASC/AWM2021.62.434.pdf`, and **2/3 Res MT Coy Jan**,
   `2-3ResMTCoy/AWM2022.5.1045.pdf`: echelons, tonnages, petrol, and vehicles per lift (including the III Corps
   lifts at Bidor and Trolak before Slim River). Compare with the **Japanese 42nd (Independent) Motor Transport**
   reports for supply rates.
7. **HQ 27 Bde Jan–Feb**, `HQ27Bde/RCDIG1025544.pdf`, and **HQ AIF Malaya GS Jan–Feb**,
   `HQ8DivGS/RCDIG1022707.pdf`: the brigade and division timeline from Gemas to the Causeway, and the 10 Feb
   Western Area/Kranji line. These are the frame for the **Singapore summary** (`sources/jacar/singapore_summary/`).

## Further pulls

- All AWM52 items in `catalogue.csv` are now downloaded and extracted.
- AWM54 written records and the AWM Transcribe project, for transcriptions of these diaries. Not checked.
