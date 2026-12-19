# wwii-cbi: Malaya and Singapore 1941–42 operational wargame

A turn-based, browser-based operational wargame of the Japanese invasion of Malaya and
Singapore (8 Dec 1941 – 15 Feb 1942), grounded in the historical record. It follows the
combat-modelling-game-process skill (datkin/ai-resources): sources, then extraction, map, measures,
combat model, simulator and AIs, calibration.

## Layout

- `docs/sources/`: phase 0 source surveys (Commonwealth texts, Japanese texts, period maps).
- `docs/design/`: dated design notes, one section per round. They hold reasoning and dead ends.
- `docs/rules.md`: (later) the game as a player reads it.

## State (2026-12-18)

Phase 0 is done; phase 1 (extraction) and phase 2 (map) have been piloted.
- Sources: cached by `sources/fetch.py` (Kirby, Prasad, Wigmore, Gazette despatches). The user supplied page PDFs of Kirby and Prasad
  (not in git) and the Japanese Monograph TIFFs (branch `monographs-raw`). Transcriptions are in `sources/text/` (JM-54, JM-107 complete;
  Kirby and Prasad OOB appendices).
- Extraction: schema v0.1 (`extract/INSTRUCTIONS_v0.md`, `check.py`, `seg.py`). Gold set for 7-14 Jan 1942 in `extract/pilot/`
  (Prasad, Kirby, Percival, Wigmore, JM-54). Not yet run on a model.
- Map: all 21 HIND 1076 sheets warped to one 25 m EPSG:3857 grid (`map/mosaic.py`, `tiles.py`); preview and viewer in `map/mosaic/`;
  full tiles in cache/. ANU scans can be re-fetched with `map/download_anu.sh` or `map/inventory.py`.
- Tactical pilot (branch `claude/tactical-sungkai`): HIND 1035 3B/2 Sungkai (Slim River) as WGS84 GeoJSON layers, a 100-yd
  movement/LOS grid and QA page in `map/tactical/` (report in its README; schema in `docs/design/tactical-map-schema.md`).
  Milestones on these sheets use the Perak count from Ipoh (increasing southward); resolve source positions by milestone number.
- Design notes: `docs/design/2026-12-18-*.md` (framing and decisions, trial extraction, JM-54 reconciliation, map pilot and mosaic, book maps).

## Process

New sources, transcription, the gazetteer and the unit resolver follow the `historical-source-corpus` skill (datkin/ai-resources)
plus this project's profile, `docs/process/source-ingestion.md`: register every URL,
build a page map, transcribe and translate into `sources/<collection>/<item>/`, index, resolve units and places through
`units/resolve.py` and `map/campaign/places.csv`, and send proposals through a review list before they are applied.

## Search index

`search/corpus.sqlite` (git-ignored) indexes the book sentences, the extracted records and every transcript, extract and appendix
under `sources/` (AWM52, JACAR, uk_ind, sources/text). After any new transcript or source batch lands, rebuild it with
`python3 search/build_index.py` (about 25 s), then `python3 search/make_reports.py`. Query with `search/q.py` (`text`, `doc`, `unit`, `near`);
see `search/README.md`.

## Network

Sessions should use the personal "wwii-cbi" cloud environment. It allows HyperWar (ibiblio), archive.org,
the AWM, UT PCL maps, the London Gazette, LoC, Wikimedia, DTIC, the Dupuy Institute and LSU Digital Commons.

## Punch list

1. `extract/score.py`, then run a cheap model on the gold slice and measure precision and recall.
2. `resolve.py`: unit alias table (Kirby App 15/25, Prasad App C/D/H) and a gazetteer of milestones, bridges and towns on the mosaic.
3. Full extraction of the campaign once the scores are acceptable.
4. Terrain classes (jungle/rubber/padi/swamp) from the 1942 state maps and Prasad's tactical maps; roads and rail by class from HIND 1076.
5. Correction pass over the OCR of JM-55 (air and logistics) and JM-24.
6. OOB build with canonical IDs, and the units module (hex size and turn length are still open).
