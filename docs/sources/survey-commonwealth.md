# Source survey: Commonwealth side, Malaya and Singapore, 8 Dec 1941 to 15 Feb 1942

Phase 0 inventory. Goal: find text that can later be machine-extracted into unit-day records (strength, losses, position, posture, supply) and OOBs.
Survey date: 2026-12-18.

**Status codes:**
- **FETCHED**: downloaded and inspected in this session.
- **REACHED**: HTTP 200 from the page, but the content was not inspected in detail.
- **INDEXED**: a web search returned the URL, but this session could not reach the host.
- **UNVERIFIED**: no confirmation either way.

Hosts not on this session's allowlist: `fepow.family`, `apps.dtic.mil`, `queensroyalsurreys.org.uk`, `britishmilitaryhistory.co.uk`, `malayanvolunteersgroup.org.uk`, `nas.gov.sg`, and the **archive.org data nodes** (`*.archive.org` download redirects). The archive.org text was fetched another way: `archive.org/stream/<id>/<file>_djvu.txt` serves the OCR text in a `<pre>` block from the main host.

## Copyright quick reference

| Jurisdiction | Rule | Consequence |
|---|---|---|
| UK Crown copyright, published works | 50 yrs from end of year of publication (CDPA 1988 s.163) | Gazette despatches (1948) expired in the UK after 1998. Kirby (1957) expired in the UK after 2007. |
| USA, foreign works | URAA (1996) restored copyright in works still protected in their source country on 1 Jan 1996, for 95 yrs from publication | **Caveat:** Kirby and Wigmore (both 1957) were still protected at home in 1996, so they may be in US copyright until about 2052. The Gazette had already expired in 1996, so it is PD in the US. Facts and data extracted from them are not copyrightable. Avoid redistributing the full text or page images without advice. |
| Australian Commonwealth copyright | 50 yrs from publication for published Crown works (Copyright Act 1968 s.180, kept in the 2019 reform) | Wigmore expired after 2007. The AWM gives it away as PDFs. |
| India, government works | 60 yrs from publication (Copyright Act 1957 s.28) | Prasad (1960) is PD in India from 1 Jan 2021. |
| Unpublished Crown records (war diaries) | UK: unpublished pre-1989 works are protected until end-2039 under CDPA transitional rules (**check**). Australia: unpublished Commonwealth works are now 50 yrs from creation (2019 reform), so expired | Extracting facts is fine. For republishing images, follow each archive's licence. The AWM release is free. |
| Post-1970 secondary works | In copyright | Use for facts and cross-checks only. |

## A. Official histories

| # | Citation | Status | Online / format | Size | Grain / echelon | Quantitative content | Bias / gaps |
|---|---|---|---|---|---|---|---|
| A1 | Kirby, S. Woodburn, et al., *The War Against Japan, Vol. I: The Loss of Singapore* (HMSO 1957; N&MP reprint 2004, ISBN 9781845740603) | UK PD; US probably © (URAA) | **FETCHED.** archive.org `war-against-japan-vol-1` (folkscanomy, open; collection British-Wars-and-Foreign-Policy-1914-1945): https://archive.org/details/war-against-japan-vol-1. Files: PDF 18.7 MB, `_djvu.txt` 1.5 MB, hOCR, EPUB. Tesseract 5 OCR: **good quality**, with OCR errors like "2ist", "grd", "g" for 9 and footnote markers garbled. Second copy: `waragainstjapanv0001majo` (680 images, lending-library restricted). Not on HyperWar (its UK index lists only Burma). | About 255k words of OCR; about 550 pp. 27 appendices. | Brigade, with battalions named in battle passages. Roughly by day. Covers Hong Kong too. | **Appendices (from the OCR ToC):** 5 Japanese navy/army/air components; 7 British organisation 1941; 8 British and Japanese aircraft particulars; 9 RAF strength and dispositions 7 Dec 41; **10 Malaya Command OOB 7 Dec 41 (foldout facing p. 512, MISSING from the folkscanomy OCR text; the body jumps from Appendix 9 to 11, so check the PDF images or the lending copy)**; 11–13 notes on the Indian Army, AIF and local forces (quality and training); 14 Allied naval dispositions 8 Dec; **15 25th Army OOB 8 Dec** (clean OCR verified); 16 3rd Air Div and naval air OOB; 18 Japanese first flights landed at Singora, Patani and Kota Bharu; **19 state of training of reinforcing formations from India**; 21 18th Div OOB (an erratum slip retitles it "Malaya Command, skeleton OOB 8 Feb"); **25 25th Army OOB for the attack on Singapore Island**; 26 landing craft; 24 and 27 operational instructions. About 30 maps. | Balanced Allied/Japanese view, using Japanese post-war sources. Thin on logistics tonnages. Sample metric (chars 700k–900k, central Malaya chapters): 257 paragraphs of 40+ words; **53% contain date + unit; 22% date + unit + a quantity word** (killed, guns, tanks, strength...). Example: the Slim River passage gives brigade sectors with mileage, attached arty/AT/engineer units by number, and reserves. Very extractable. |
| A2 | Wigmore, Lionel, *The Japanese Thrust* (Australia in the War of 1939–1945, Ser. 1 Army, Vol. IV), AWM 1957, xvi + 715 pp. | AU PD; US URAA caveat | **FETCHED.** Volume record (RCDIG1070203): https://www.awm.gov.au/collection/C1417309. Parts: https://www.awm.gov.au/collection/C1417233 (I), C1417234 (II, SE Asia), C1417235 (III, POWs). Malaya chapters: Ch 7 C1417207, **Ch 8 C1417208, Ch 9 C1417697, Ch 10 C1417209, Ch 11 (Gemas) C1417210, Ch 12 (Muar) C1417211, Ch 13 C1417212, Ch 14 C1417213, Ch 15 C1417214, Ch 16 C1417215, Ch 17 C1417216**. Each record links to a **per-chapter PDF on S3**, e.g. Ch 12: https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1070104/document/5519433.PDF (30 pp., 2.2 MB, **OmniPage text layer, clean**; minor spacing artefacts such as "compan y"). Old HyperWar links point to the dead `awm.gov.au/histories/chapter.asp?volume=20`. | Ch 12 = 17.9k words. The Malaya/Singapore chapters (7–17) come to roughly 180k words. | Battalion and company, hour by hour on key days. AIF in depth. Indian and British units adjacent to the AIF (45 Ind Bde, 53 Bde) in detail. | Footnotes give a bio for every officer (rank, unit, fate), which is useful for command data. AIF casualties and strengths per action are in the narrative. **The appendices are not tactical** (Mission 204, ABDA directive, Bennett's escape, CARO and POWs). | Pro-AIF. Critical of Bennett, but defends AIF performance. Weak on the Japanese side. Ch 12 metric: **58% of paragraphs give date + unit; 50% date + unit + quantity word**. The **richest extraction source per page**. |
| A3 | Bhargava, K.D. & Sastri, K.N.V., ed. Bisheshwar Prasad, *Campaigns in South-East Asia 1941–42* (Official History of the Indian Armed Forces in WWII). Combined Inter-Services Historical Section (India & Pakistan), 1960 | India PD (2021). US: likely PD (in 1996 it was still protected in India, so URAA *may* apply; **check**) | **FETCHED.** archive.org `campaigns-in-south-east-asia-1941-42` (folkscanomy): https://archive.org/details/campaigns-in-south-east-asia-1941-42. Files: PDF 276 MB, `_text.pdf` 29 MB, `_djvu.txt` 1.1 MB (Tesseract, good). The DLI id `in.ernet.dli.2015.111425` was not checked. | About 187k words of OCR; about 420 pp. Ch V–XI on Malaya (pp. 119–383); the rest covers Hong Kong and Borneo. | Battalion, by day; the best narrative for III Indian Corps. | **Cites 94 "War Diary" references** (GHQ Far East WD appendix numbers, battalion WDs such as 5/2 Punjab), so it doubles as a **finding aid to the Indian/British war diaries**. Appendices: Malaya Command OOB 8 Dec 41; 25th Army brief OOB; 8 Ind Inf Bde OOB; Malaya Command Op Instr No. 40; Japanese units and commanders in SE Asia. | Defends the Indian Army. Metric (chars 600k–800k): **68% date + unit; 23% date + unit + quantity word**. |

## B. Despatches (London Gazette, 1948): PD worldwide

Per-page URL pattern: `https://www.thegazette.co.uk/London/issue/<issue>/supplement/<page>/data.pdf`. **Whole-issue PDF**: `https://www.thegazette.co.uk/London/issue/<issue>/data.pdf` (FETCHED for all four). The text layer is **good two-column OCR**: run `pdftotext -layout` and split the columns. Minor errors such as "2ist" and "ibe". Paragraphs are numbered, which makes ideal segment keys. HyperWar mirrors 38183, 38214 and 38216 at `https://www.ibiblio.org/hyperwar/UN/UK/LondonGazette/<n>.pdf` (index REACHED: https://www.ibiblio.org/hyperwar/UN/UK/londongazette.html). **38215 (Percival) is not on HyperWar (404).**

| # | Citation | Online / status | Size | Grain | Quantitative content | Bias |
|---|---|---|---|---|---|---|
| B1 | Percival, Lt-Gen A.E., "Operations of Malaya Command, 8th December 1941 – 15th February 1942", Supplement to LG **38215**, 26 Feb 1948 (written 25 Apr 1946) | https://www.thegazette.co.uk/London/issue/38215/data.pdf, **FETCHED**: 102 pp. (1245–1346), 13.8 MB. HTML transcriptions: https://www.fepow.family/Supplement/London_Gazette/Malaya_Command (INDEXED); https://www.pows-of-japan.net/articles/107.html (INDEXED). | About 100 pp. × 2 columns, roughly 90k words. | Brigade and battalion, timed to the hour (e.g. "At 0833 hrs. 21st January I ordered..."). | **Appendix B: Malaya Command OOB, 8 Dec 41** (from p. 1258 on; FETCHED: dispositions by area, including Borneo, Christmas Island and command troops). Numbered paragraphs (about 600). Survivor counts (e.g. Muar: "some 550 Australian troops and some 400 Indian troops rejoined"), strength statements, reinforcement arrivals. | Self-justifying. Written in captivity and after. |
| B2 | Brooke-Popham, ACM Sir R., "Operations in the Far East, 17 Oct 1940 – 27 Dec 1941", LG **38183**, 22 Jan 1948 | https://www.thegazette.co.uk/London/issue/38183/data.pdf **FETCHED** (42 pp., pp. 535–576); HyperWar 38183.pdf (listed) | 42 pp. | Theatre. Pre-war period and the first three weeks. | Appendices with garrison strengths, air strengths, local forces (Prasad cites "Appendix H, Local Colonial and Auxiliary Forces"), Matador. | Defensive. |
| B3 | Maltby, AVM Sir Paul, "Report on the Air Operations during the Campaigns in Malaya and Netherlands East Indies, 8 Dec 1941 – 12 Mar 1942", LG **38216**, 26 Feb 1948 | https://www.thegazette.co.uk/London/issue/38216/data.pdf **FETCHED** (70 pp., from p. 1347); HyperWar https://www.ibiblio.org/hyperwar/UN/UK/LondonGazette/38216.pdf (listed); RAF AHB page (INDEXED): https://www.raf.mod.uk/what-we-do/our-history/air-historical-branch/ahb-despatches-and-reports/air-operations-in-malaya-and-netherlands-east-indies-8dec1941-12mar1942-despatch-by-air-vice-marshal-pc-maltby/ | 70 pp. (about half on the NEI) | Squadron, by day. | Squadron OOB, aircraft types, serviceable strength by date, airfields, losses, reinforcement (Hurricane) arrivals. **Key for the air model.** | RAF-defensive. Overclaims Japanese losses. |
| B4 | Layton, V-Adm Sir G., "Loss of HM Ships Prince of Wales and Repulse" (with the Tennant and Skipwith reports), LG **38214**, 26 Feb 1948 | https://www.thegazette.co.uk/London/issue/38214/data.pdf **FETCHED** (8 pp.); HTML (INDEXED): https://fepow.family/Supplement/London_Gazette/Sir_Geoffrey_Layton/html/london_gazette_1948_-_z_force.html | 8 pp. | Hour, 8–10 Dec, Force Z. | Timeline, hits, losses. | Narrow. No other naval operations covered. |

## C. War diaries (primary, finest grain)

| # | Source | Status | Online / format | Grain | Notes |
|---|---|---|---|---|---|
| C1 | **AWM52** Australian unit war diaries, 8th Australian Division (1/5/17 HQ 8 Div; 8/2/22, 8/2/27 brigades; 8/3/xx battalions; 4/x artillery; etc.) | Free from the AWM | **FETCHED sample.** Series for 2/19 Bn: https://www.awm.gov.au/collection/C1361035 lists 8/3/19/1–9, **including /6–/8 "December 1941, Messages 1–3" and /9 "January – February 1942"** (https://www.awm.gov.au/collection/C1362219). Bundled PDF: https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1021337/bundled/RCDIG1021337.pdf (65 pp., 15 MB). **Image-only JPEG pages, no text layer**, but **clean typescript** (sampled p. 6: the 22 Jan Parit Sulong narrative, with times, companies and casualties, e.g. "only 4 men being left out of 1 platoon"). This looks like a narrative reconstructed after the event. It should OCR well. The page images are also served individually (about 260–400 JPEGs per item page). | Day/hour, company. | Coverage survives for at least some 8 Div units for Dec 41 – Feb 42. Audit unit by unit (2/18, 2/20, 2/26, 2/29, 2/30, 2/4 MG, 2/10, 2/15 Fd Regt, 2/4 A-Tk). Many are retrospective narratives rather than daily logs. The AWM Transcribe project (https://transcribe.awm.gov.au/, INDEXED) has some volunteer transcriptions. See also AWM54 written records (unit narratives, POW-era reports) and AWM67 (Wigmore's notes); not surveyed. |
| C2 | **TNA WO 172** SE Asia war diaries (Malaya Command, III Ind Corps, 9 and 11 Ind Div, brigades, battalions). Series: https://discovery.nationalarchives.gov.uk/SearchUI/Details?uri=C14379 (INDEXED). E.g. WO 172/17 Malaya HQ GS 1939–41; WO 172/108 8 Ind Bde (https://discovery.nationalarchives.gov.uk/details/r/C944475, INDEXED). | UK Crown, unpublished | **Not digitised by TNA** (the catalogue notes that many 1941–42 Malaya originals were lost and replaced by post-war narrative diaries). Regimental-site scans exist, e.g. 2nd East Surreys WO 172/100 Dec 41 and Jan 42: https://www.queensroyalsurreys.org.uk/ww2/ww2-diaries/2nd-bn-east-surrey-regiment/1941/1941-12%20Dec-WO%20172-100.pdf, .../1942/1942-01-Jan-WO-172-100.pdf (INDEXED). | Day, battalion. | For more, Kew copying is needed. Related: **CAB 106** (Cabinet Office historians' working files: unit narratives used by Kirby), **WO 106** (post-war reports), **WO 361** (missing personnel). The footnotes in Prasad (A3) and Farrell (D1) map the TNA pieces. |
| C3 | National Archives of Singapore, Archives Online (microfilm copies of WO 172/WO 361), e.g. https://www.nas.gov.sg/archivesonline/private_records/record-details/212f35c3-11fc-11e8-a2a9-001a4a5ba61b | Varies | INDEXED. Whether it is viewable online is UNVERIFIED. | Day | A possible remote route to WO 172. Follow up. |

## D. Secondary works and websites (copyright unless noted; facts and cross-checks only)

| Source | Status | Value |
|---|---|---|
| Farrell, B.P., *The Defence and Fall of Singapore 1940–1942* (Tempus 2005; Monsoon 2015). Notes PDF: https://www.monsoonbooks.co.uk/wp-content/uploads/2020/06/The-Defence-and-Fall-of-Singapore-Chapter-Notes.pdf (INDEXED) | © | Best modern archival synthesis. Its notes are a **finding aid to TNA piece numbers**. |
| Warren, A., *Singapore 1942: Britain's Greatest Defeat* (2002) | © | Battalion-level, with Japanese cross-references. |
| Smyth, J., *Percival and the Tragedy of Singapore* (1971) | © | Interpretive. Low data value. |
| Moffatt, J. & McCormick, A., *Moon over Malaya* (2003, 2 A&SH and Plymouth Argylls); Moffatt & Riches, *In Oriente Primus* (2010, volunteer forces) | © | Battalion detail for the Argylls. FMSVF/SSVF OOB. |
| Roy, K., *Battle for Malaya: The Indian Army in Defeat* (Indiana UP 2019) | © | Indian unit quality, training and dilution. Input for effectiveness modifiers. |
| britishmilitaryhistory.co.uk OOB PDFs (Palmer): https://www.britishmilitaryhistory.co.uk/wp-content/uploads/sites/124/2019/12/11-Indian-Division-1941-42.pdf, …/2022/07/11-Indian-Division-1941-42-1.pdf, …/2019/12/Singapore-Fortress-1941-42.pdf, …/2019/12/Malaya-Command-1939.pdf (INDEXED; host blocked) | © (free to read) | **Ready-made, cited OOBs** with commanders and attachment dates. Fast seed for the OOB. |
| Malayan Volunteers Group: https://www.malayanvolunteersgroup.org.uk/volunteer-forces-summary.html, …/national-archive-documents.html, …/malayan-volunteer-air-force.html (INDEXED) | © | FMSVF/SSVF/MVAF structure and dispositions. |
| mansell.com volunteers structure: https://www.mansell.com/pow_resources/sing_and_malay_structure.html (INDEXED) | © | Volunteer OOB. |
| malayacommand.blogspot.com, 7/8 Dec dispositions (USMA atlas maps): https://malayacommand.blogspot.com/2010/12/8th-december-1941-malaya-command-land.html (INDEXED) | © blog; USMA maps US Gov PD | Starting positions. |
| SAFTI/MINDEF *One of a Kind*, Appendix I: https://www.mindef.gov.sg/oms/safti/one-of-kind-2nd-ed2015/html/files/assets/basic-html/page-370.html (INDEXED) | © | OOB tables. |
| COFEPOW / "britain-at-war" Malaya unit pages | -- | Not found (UNVERIFIED). Mostly POW rolls; low priority. |

## E. Theses and analytic studies

| Source | Status | URL | Value |
|---|---|---|---|
| Headrick, A.C., "Bicycle Blitzkrieg: The Malayan Campaign and the Fall of Singapore", NWC 1994 | US Gov PD | https://apps.dtic.mil/sti/pdfs/ADA279593.pdf (INDEXED); HTML https://www.ibiblio.org/hyperwar/PTO/RisingSun/BicycleBlitz/ (INDEXED, host now allowed) | Operational-art framing. Secondary-derived. |
| "The Japanese Campaign in Malaya, Dec 1941 – Feb 1942: A Study in Joint Warfighting" (2002) | US Gov PD | https://apps.dtic.mil/sti/pdfs/ADA421611.pdf (INDEXED) | Air–ground integration. Secondary-derived. |
| Other DTIC hits: ADA211838, ADA164821 | US Gov | https://apps.dtic.mil/sti/tr/pdf/ADA211838.pdf, https://apps.dtic.mil/sti/pdfs/ADA164821.pdf (INDEXED; **topic unverified**) | Check. |
| US Army (1942), *Japanese on the Malayan Front* (wartime pamphlet) | US Gov PD | https://archive.org/download/MManuals/UsArmyWwiiJapaneseOnMalayanFront1942.pdf (INDEXED; data node blocked; try `/stream/`) | Contemporary assessment of Japanese tactics. Input for the "styles" model. |
| Australian Army Journal 2(1) 2004, "Out-generalled, outwitted and outfought: Percival and Bennett" | © | https://researchcentre.army.gov.au/library/australian-army-journal-aaj/volume-2-number-1-2004/out-generalled-outwitted-and-outfought-generals-percival-and-bennett-malaya-1941-42 (INDEXED) | Command analysis. |
| NIDS (Japan) paper on Kirby vol. I | © | https://www.nids.mod.go.jp/publication/senshi/pdf/201603/09.pdf (INDEXED) | Historiography. Bridge to Japanese sources. |
| Dupuy Institute | -- | https://dupuyinstitute.org/publications/ | **No Malaya engagement data found.** |
| LSU Digital Commons | -- | -- | **Nothing found.** |

## Extractability summary (sample-based)

Metric: share of paragraphs (40+ words) containing a date and a unit designation, and the share that also contains a quantity word.

| Source | Paragraphs sampled | date + unit | + quantity word | Text quality |
|---|---|---|---|---|
| Wigmore Ch 12 (Muar) | 50 | 58% | 50% | Clean OmniPage text layer |
| Kirby (central Malaya chapters) | 257 | 53% | 22% | Good Tesseract; Appendix 10 missing |
| Prasad (mid-campaign chapters) | 211 | 68% | 23% | Good Tesseract |
| Percival (LG 38215) | qualitative | numbered paras, hour-timed | some | Good OCR; two-column layout |
| AWM52 2/19 Bn Jan–Feb 42 | 1 page viewed | day/hour, company | yes | Images only; clean typescript |

## Recommended extraction order

1. Percival Appendix B + Kirby App. 15/25 + Prasad appendices, for the OOB spine.
2. Percival's numbered paragraphs, for a brigade-level daily timeline.
3. Prasad (III Corps battalions) and Wigmore (AIF and adjacent units) for battalion-day events.
4. Kirby, to reconcile and add the Japanese side.
5. Maltby for air.
6. AWM52 OCR for AIF unit-day detail.
7. WO 172 via Kew/NAS, later.

## Open follow-ups

- Recover Kirby Appendix 10 (Malaya Command OOB foldout): check the PDF images in `war-against-japan-vol-1` or the lending copy.
- AWM52 coverage audit for every 8 Div unit, Dec 41 – Feb 42.
- Ask for the remaining hosts to be allowed: `fepow.family`, `apps.dtic.mil`, the archive.org data nodes, `britishmilitaryhistory.co.uk`, `nas.gov.sg`, `queensroyalsurreys.org.uk`.
