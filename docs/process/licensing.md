# Licensing and rights register

Status: v1, 2026-12-19. This is **our working understanding, not legal advice.** Each entry gives:
- the basis for our view;
- how sure we are;
- what we have and haven't checked.

When anything is to be published beyond private use (a public repo, a shared artifact, a released game), the "verify" items for the material involved
must be checked first. Entries are by collection. Individual works override their collection where `sources/works.csv` says so (see
`source-ingestion.md` §2a).

## Three layers of rights

These are separate questions. Each one gets its own answer.

1. **The work:** the underlying document or book. Copyright term depends on the author (person, Crown, state, corporate), on publication,
   and on the country.
2. **The witness:** the particular scan, PDF, OCR or photo we used. Platform terms can restrict reuse of the files even where the work is public
   domain (e.g. "personal research use", "cite the reference code"). Under Australian, UK and EU practice, a faithful photographic reproduction of a
   2-D public-domain work generally attracts no new copyright. The US position is clear (*Bridgeman v Corel*). We still honour platform attribution terms.
3. **Our derivatives:** transcriptions, translations, extracted tables, GeoJSON traced from maps.
   - Facts and data points (a unit was at X on date Y; a road runs here) are not protected anywhere. Extracting them is always fine.
   - A **translation or full transcription** of a work that is in copyright is itself a derivative of it. We keep these private, and we don't publish them.
   - For works in copyright we hold **structured facts plus short quotations only**. This is the existing uk_ind practice.

## What may go where

| destination | allowed |
|---|---|
| `cache/` (git-ignored) | any lawfully obtained file, for private research |
| git repo (`datkin/wwii-cbi`, **private**) | our notes and extracts of anything; full transcripts and translations of PD works; derived data. Not copies of in-copyright files |
| artifacts (private, shareable) | PD material, or data and imagery whose licence permits redistribution with attribution. Attribution goes in the page footer |
| a public release (public repo, published game) | only items marked `publish: yes` in `works.csv`, after the "verify" items are checked |

## Register by collection

| collection | work status (our understanding) | basis | conf | platform / witness terms | attribution | verify before publishing |
|---|---|---|---|---|---|---|
| **JACAR** (Japanese Army records held by NIDS, Tokyo; files `C1411…`, `C1406…`) | **PD in Japan** for the wartime state/army documents | Japanese works by an organisation (incl. the state) run 50 years from creation (unpublished) or publication. The 2018 extension to 70 years did not revive works already expired, and these expired by about 1992–1995 | m | JACAR asks users to cite the reference code. Its site terms set conditions for reuse of the images | "JACAR (Japan Center for Asian Historical Records) Ref. C14110…, National Institute for Defense Studies" | JACAR's current terms-of-use page; whether any item has an individual author (e.g. signed diaries) |
| **AWM52 unit war diaries** | **PD** | Australian Commonwealth (Crown) works. AWM's own collection records mark many AWM52 items "Copyright expired – public domain". The 2019 reforms to the Crown and unpublished-work terms put the 1941–42 diaries out of copyright | m | AWM: free reuse of PD items with credit | "Australian War Memorial, AWM52 <series>" | each item's copyright field on its AWM collection page |
| **Kirby, *The War Against Japan* vol. I** (HMSO 1957) | **PD (UK)** | UK Crown copyright in published works lasts 50 years from publication, so it expired at the end of 2007 | h | witness from archive.org (DLI / other uploads) | "Kirby, S. W., *The War Against Japan*, vol. I (HMSO 1957)" | none for UK; the US status of the Crown work also PD (1957 publication without renewal) to confirm |
| **Prasad, *Campaigns in South-East Asia 1941–42*** (Combined Inter-Services Historical Section, India–Pakistan, 1960) | **PD (India)** | Indian government works: 60 years from publication, so it expired 2021 | h | archive.org | standard citation | US status (likely PD; no renewal) |
| **Wigmore, *The Japanese Thrust*** (AWM 1957) | **PD (Australia)** | Commonwealth publication, 50 years, expired 2008 | h | AWM/HyperWar | standard citation | — |
| **Percival despatch** (London Gazette supplement, 1948) | **PD**; Gazette content is also under OGL | Crown, published 1948 | h | thegazette.co.uk: OGL v3 | "Contains public sector information licensed under the Open Government Licence v3.0" | — |
| **Percival, *The War in Malaya*** (book, Eyre & Spottiswoode 1949) | **in copyright (UK)** until 2036 (author d. 1966, life + 70) | personal authorship, not a Crown work | h | archive.org DLI copy (open) / lending copy | — | facts and short quotes only. Don't confuse it with the despatch |
| **Japanese Monographs 24, 54, 55, 107** (US Army, post-war) | **PD (US)** | US federal government works | h | user-supplied TIFFs (branch `monographs-raw`) | "Japanese Monograph No. N, Office of the Chief of Military History" | — |
| **Regimental histories**: Bellers (2/1 GR, 1956), Condon (FFR, 1962), Stewart (2 A&SH, Nelson 1947) | **probably in copyright** (private authorship; life + 70) | privately published regimental histories | m | archive.org uploads (DLI, folkscanomy). Their upload status is no guarantee of PD | standard citation | treat as in copyright: structured facts + short quotes, no transcript (current practice) |
| **HIND / GSGS maps** (Survey of India / War Office 1940s: HIND 1076, 1035 sheets) | **PD** | Crown/Government of India publications of the 1940s; UK 50 years from publication, India 60 years. Both expired | m–h | NLA and ANU digitisations. NLA labels such items "Out of copyright". ANU's terms to check | "Survey of India / GSGS, HIND 1035 sheet 3L/12 (1945); digitised by NLA" | ANU repository terms for the TIFFs we use |
| **Japanese 1:25,000 / 1:1M maps from JACAR** | as JACAR | — | m | as JACAR | as JACAR | as JACAR |
| **『マレー戦線』** (Kawade Shobō, 1942; correspondents' dispatches) | **PD** per Wikimedia Commons | Japanese works published 1942 under corporate or anonymous authorship have expired | m | National Library of Korea scan via Commons | as Commons gives | named-author pieces, if we quote extensively |
| **Wikipedia / jawiki** (`sources/jawiki`) | **CC BY-SA 4.0** (text) | site licence | h | — | link + licence | facts are free. Copying text needs share-alike: **don't paste article text into the repo**. Keep facts and links |
| **Copernicus DEM GLO-30** | free licence, attribution required | Copernicus | h | AWS Open Data | as in `map/geodata/README.md` | — |
| **ESA WorldCover 2021** | **CC BY 4.0** | ESA | h | AWS Open Data | as in `map/geodata/README.md` | — |
| **Natural Earth** | **PD** | | h | | optional credit | — |
| **UT PCL maps** | mostly PD (US government); **per map** | | m | | per map | each map's own note |
| **Wikimedia Commons / LoC** | **per file** | | — | | per file | record each file's licence in `witnesses.csv` |
| **britishmilitaryhistory.co.uk (Palmer), fepow.family** | **in copyright** (website content) | | h | site terms | cite the page | facts only; no copying of tables or text |
| **NAS Singapore** (Archives Online, oral histories, WO 172 microfilm copies) | records: variable (Crown originals are PD in the UK; NAS reproductions and oral-history recordings are subject to NAS terms) | | l | NAS terms of use; access by the user only (bot check) | "National Archives of Singapore, <accession>" | NAS terms before quoting oral histories |
| **TNA Kew** (WO 172 etc.) | Crown records, PD (UK public records > 50 years) | | h | TNA image-reuse terms (OGL for many digitised items) | "The National Archives, WO 172/…" | the terms for any copy bought |
| **Theses** (NPS Calhoun etc.) | per item. US federal-employee theses are PD; others are in copyright | | m | | | per item |
| **User uploads and screenshots** | inherit the status of the work they show | — | — | the user's own copy | as the work | note the underlying work in `witnesses.csv` |

## Practice

- **Each new collection** gets a row here when it is first used, and **each new work** gets `rights_status`, `rights_basis`, `rights_conf` and `publish`
  in `sources/works.csv`.
- **Artifacts:** put an attribution line for each map or imagery source in the page footer. This is already done for the geodata, and to be done for HIND and JACAR imagery.
- **When unsure,** treat a work as in copyright: facts plus short quotes, and no full transcript or translation in git.
- **Things to settle before any public release:**
  - JACAR's reuse terms;
  - the ANU repository terms;
  - the US status of the 1957–60 official histories;
  - NAS terms.
