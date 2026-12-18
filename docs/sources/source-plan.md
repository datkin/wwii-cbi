# Source plan (phase 0 synthesis, 2026-12-18)

This plan draws on `survey-commonwealth.md`, `survey-japanese.md` and `survey-maps.md`. Read those files for citations,
URLs, copyright reasoning and verification marks. Here: what each source is for, and in what order to use it.

## Copyright and use policy

- Official histories (Kirby 1957, Wigmore 1957, Prasad 1960) and the 1948 Gazette despatches are public domain at home.
  Kirby and Wigmore may be under US copyright (URAA) until about 2052.
- The Japanese Monographs and US wartime intelligence are US government works, so public domain.
- Tsuji (1960) and modern works (Farrell, Warren, Frei, Ong) are in copyright. Use them for facts only, and cite them.
- **Repo policy:** commit extracted facts, with provenance pointers to source pages and paragraphs. Keep raw scans and texts out of git,
  in a fetch script and a local cache, unless they are US government works.

## Text sources, by role

| Role | Primary | Supporting |
|---|---|---|
| Commonwealth unit-day narrative (brigade/battalion) | Prasad (III Indian Corps, 68% of paragraphs have a date and a unit; 94 war-diary citations); Wigmore Ch 7–17 (8th Aus Div; densest) | Kirby (theatre view, 53%); Percival despatch (numbered, hour-timed paragraphs, Malay Grid references) |
| Commonwealth OOB at 8 Dec, and reinforcements | Percival App. B; Prasad appendices | Kirby appendices (its folded App. 10 chart is missing from the archive.org text) |
| Commonwealth air | Maltby despatch (squadron strength by date) | Brooke-Popham |
| Naval / Force Z | Layton despatch | JM-107 (not yet obtained); Senshi Sosho vol. 24 (amateur translation) |
| Japanese OOB and strength | Kirby App. 15/18/25 (establishment strengths; App. 15 still includes the 124th Regiment, which went to Borneo) | Tsuji (committed strengths, for facts only) |
| Japanese unit-day narrative | **JM-54 *Malay Operations Record* (not online; top acquisition)** | Senshi Sosho vol. 1 (Japanese; NIDS page images) |
| Japanese air and logistics | JM-55 (126-page image scan, needs OCR; aircraft per unit, airfield moves, losses, fuel and bombs) | USSBS Nav No. 77 (22nd Air Flotilla) |
| Japanese TO&E templates | TM-E 30-480 (1944); MIS Special Series 26 (tanks) | Tactical and Technical Trends No. 15 |
| Battalion-level ground truth (sample) | AWM52 war diaries (image typescript, OCR) | Regimental-site scans of British diaries |

## Map sources, by role

| Role | Source | Status |
|---|---|---|
| Base geometry and terrain, whole theatre | HIND 1076 / GSGS 4218, 1:253,440, 1944–45, 1° sheets, at ANU (300 dpi, "Copyright Expired") | ANU host blocked; key sheets not yet confirmed |
| Road and rail as of 1941 | War Office Jan 1942 reprints of the state maps (GSGS 4253/4254/4255): metalled roads, unmetalled roads and cart tracks; railways | Pahang sheets downloaded at UT PCL; Kedah and Perak at ANU |
| Battle-area terrain detail | One-inch GSGS 4203 / HIND 1035 / AMS L705 | NLA set of about 380 sheets (blocked); UT PCL has 40, none in the battle areas |
| Dated dispositions, front lines, visual style | Kirby's coloured campaign maps; Wigmore's maps and sketches | archive.org / AWM; available |
| Southern Thailand (Singora, Patani) | Gap: nothing found yet | Open |

## Acquisition list (order of value)

1. **JM-54 *Malay Operations Record*, Nov 1941–Mar 1942:** the user may have a PDF. Otherwise CRL ddsnext, or the NDL Japanese original.
2. **JM-107 *Malaya Invasion Naval Operations*:** the user may have a PDF. Otherwise CRL.
3. **JM-55:** on HyperWar (215 MB scan) → OCR.
4. **HIND 1076 sheets plus one-inch battle-area sheets:** ANU and NLA (needs those hosts allowed).
5. **Kirby, Prasad and Wigmore texts:** downloaded by the survey. Fetch them into a local cache with a script.
6. **Senshi Sosho vol. 1:** NIDS page images (Japanese; needs host access and OCR/translation). Second wave.

## Next steps (phase 0 → 1)

1. Write `sources/fetch.py`, a reproducible download of everything above into an ignored `cache/`.
2. Run a trial extraction: one week (e.g. 7–14 Jan 1942, Slim River → Kuala Lumpur), Prasad + Kirby + JM-54,
   down to brigade/battalion-day. Judge which fields are measurable and how the sides' accounts reconcile.
3. Draft the schema (unit-day, positions-as-recorded, engagements, OOB with establishment / landed / present strengths) from that trial.
4. Georeference one HIND 1076 sheet and one state-map sheet as a map pilot.
