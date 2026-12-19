# search/ - structured search index over the source corpus

A SQLite database (`search/corpus.sqlite`, git-ignored, ~89 MB) built by script from the segmented sources, the extracted records, the unit / place tables and (the `docs` layer) every transcribed archive document, extract and appendix under `sources/`. It exists to find gaps and contradictions in the extraction (sentences that state a unit's position that no record captured; the same unit placed in two places the same day) and to look up the source text for any unit, place or phrase. Read-only on `extract/`, `units/`, `map/campaign/` (`units/runs_io.materialise` writes its usual git-ignored `units/_runs/` copies).

## Rebuild

```sh
python3 map/geodata/build_regions_1941.py   # only when the polygons change (fetches Natural Earth)
python3 map/campaign/build_place_parents.py # after build_places.py: place_parents.csv; read by build_index
python3 search/build_index.py           # ~25 s, 89 MB (books + records ~8 s; docs layer ~15 s, mostly unit/place tagging)
python3 search/build_index.py --cands   # + ~570 extra unit mentions from phrase patterns via units/build_aliases rules; ~2.5 min; noisy, off by default
python3 search/make_reports.py          # search/reports/gaps_J.md, conflicts.md (reads reports/fp_estimate.txt)
```
Re-run after new batches land (`units/landed_batches.txt`, `units/rebuild.py`, `map/campaign/build_places.py`) **and after any new transcript or
source batch lands** under `sources/awm52/`, `sources/jacar/`, `sources/uk_ind/` or `sources/text/` (a new folder there is picked up
automatically; no list to edit). The download tools (`tools/fetch_jacar.py`, `sources/uk_ind/fetch_ia_text.py`, then
`tools/build_url_registry.py`, whose docstring says "re-run after any new download") do not call the rebuild: run it by hand once the
transcripts exist, since a download alone adds nothing searchable (a full text in `cache/` is indexed only once a `sources/uk_ind/<unit>/README.md` names it).
`make_reports.py` reads only the book sentences and records, so its output changes only when those do.

## Tables

| table | contents |
|---|---|
| `sentences(src,n,text,page,chunk_id,heading,date_lo,date_hi,date_basis,is_heading)` | all sentences (24,348 at 2026-12-19) of `extract/full/seg/*.sents.jsonl`; `src` is the record `src` (kirby1, prasad, perc, bp, wig07..wig17, jm54, jm107), `n` the global sentence number. `sentences_fts`: FTS5, `tokenize='trigram'` (case-insensitive, substring/OCR-tolerant, query terms >= 3 chars) |
| `mentions(src,n,kind,id,surface,conf,method,start)` | `kind` unit or place, tagged on the raw sentence text |
| `records(rid,file,line,type,src,s,d,dq,t,u,pl,unit_ids,place_ids,side,superseded,conf)` | 11,747 records (landed batches + `supp-*`) plus 92 superseded lines (`superseded=1`, kept for reference, ignored by queries). `rid` = `<file>:<line>` (1-based line of the file); `unit_ids`/`place_ids` are `\|a\|b\|` strings |
| `record_sents(rid,src,n)` | cited sentences |
| `record_units(rid,unit_id,role,placing,sub)` | units resolved by `units/resolve.py Resolver.record` (date/source-scoped rules apply). `placing=1` when the record places that unit: `pos` (u, with `pl`), `mv` (u, with `to`), `eng` (att/def, with `pl`), `ord` (`to`, with `pl`). `sub=1` when the name was a sub-unit resolved to its parent |
| `record_places(rid,role,raw,place_id,lat,lon,acc_m,relation)` | record place strings via `place_map.csv` (offsets/midpoints as built there), fallback `places.csv` names |
| `doc_passages(id,src,path,item,ref,frame_or_page,date_lo,date_hi,lang,heading,text,date_basis)` | the docs layer, 13,239 passages (see below). `doc_passages_fts`: FTS5 trigram over `heading`, `text` |
| `doc_mentions(pid,kind,id,surface,conf,method,start)` | unit / place mentions of a passage (`pid` = `doc_passages.id`), same tagger and `conf` codes as `mentions`; English text only |
| `regions(id,name,kind,parent,source,note,geojson)` | 19 polygons of `map/geodata/regions_1941.geojson`: Malay states, Straits Settlements parts (`penang` = island + Province Wellesley, `malacca_settlement`, `singapore_island`), Thai `songkhla`/`pattani`/`yala`/`narathiwat`, and the unions `malaya`, `straits_settlements`, `siam_south`. Natural Earth 10m admin-1 (public domain), modern boundaries adjusted to 1941 (each adjustment in `note`; KL merged into Selangor; Labuan outside the box) |
| `place_parents(place_id,parent_id,relation,method)` | `map/campaign/place_parents.csv`: `in` / `near_border` (within 2 km of a border, or snapped from the generalised coast within 5 km; one row per candidate) = part_of; `contains` = place_id contains parent_id (read as member): region -> child region, area -> places inside its `acc_m` circle |
| `dispositions`, `places`, `units`, `oob_timeline` | copies of `island_dispositions.csv`, `places.csv`, `units.csv` (+ `ech_w` echelon weight), `oob_timeline.csv` |

### Sentence dates (`date_lo`/`date_hi`, `date_basis`)
`stated`: explicit dates in the sentence ("9th January", "7th/8th December 1941", "on the 15th" resolved against the last date, forward-biased); window = earliest..latest date named. `carried`: no date, but an explicit date within the previous 30 sentence numbers: window = [that sentence's lo, its hi + 2 days]. `heading`: no carried date, but a dated heading is in force. `none`: otherwise (2,874). Only dates 1 Nov 1941 - 31 Mar 1942 are read. OCR-garbled ordinals ("roth", "gth", "2ist", "joth" ...) are repaired by `common.fix_ocr_days`; a bare "the 28th" takes its month from the records citing the sentence when there are any (`build_index` logs how many), else from the forward-biased guess. Known limits: `carried` windows are guesses of up to 3 days after the last date, and bare days with no citing record can still pick the wrong month when the last date is old. 73% of sentences are `carried`, so treat windows as windows.

### Documents (`doc_passages`, built by `search/docs.py`)
Everything transcribed that is not in `extract/full/seg`. One passage per markdown section (headings `#`..`####`; the heading kept as `parent › child`), cut at line boundaries to <= 4,000 characters; one passage per CSV row (`col: value; ...`). `path` is the file the passage came from (repo-relative).

| src | files | ref / frame_or_page | passages |
|---|---|---|---|
| `awm52:<unit>` | `sources/awm52/<unit>/transcript*.md` (split by page heading), `events.csv` rows | AWM52 control symbol (from the transcript, else every symbol of the unit in `catalogue.csv`); `p.N` | 2,225 |
| `jacar:<item>` | every `.md` under `sources/jacar/<item>/` incl. sub-item folders (`transcript.md` split by frame heading, README, LEDGER/STANDS notes), `events.csv` rows; items with no transcript also get one passage per `page_map.csv` row (the page summaries). `lang='ja+en'` for markdown: Japanese and English stay together | JACAR C-code (heading, sub-folder or item name); `f.NNNN` frame | 9,441 |
| `uk_ind:<unit>` | `sources/uk_ind/<unit>/README.md` and its CSVs (Bellers 2/1 GR, Condon 2/12 FF); `uk_ind:survey` = the folder README and STANDS_NOTES | - | 321 |
| `uk_ind:<unit>:fulltext` | the archive.org OCR full text each unit README names in `cache/uploads/uk_ind/ia/` (whole book, paragraphs re-joined, ~2,000-char passages); `path` points into `cache/` | IA identifier; `p~N` = last running-head page number seen (approximate) | 1,029 |
| `text:<book>` | `sources/text/<book>/*.md`, `*.csv`, `*.txt`, `*.log` (Kirby appendices and maps, Percival App. B + cross-check, Prasad apps, reconstructed OOBs, JM progress logs, JM front matter and index). JM pages inside the `--pages` ranges of `extract/full/make_seg.sh` are skipped (already sentences) | `p.NNN` for JM pages | 223 |

Dates (`date_basis`): `heading` = a date in the passage's own heading (English "15 Feb", "1 Nov 1941", or Japanese 一月九日 / 昭和十七年一月九日); `page_map` = the page's date in the unit/item `page_map.csv` (AWM page, JACAR frame); `text` = dates in the passage body spanning <= 7 days; `row` = the CSV row's ISO date (`1942-01-16/17` and whole months allowed). Otherwise NULL (about a third of passages: covers, notes, lessons, undated tables). Only dates 1 Nov 1941 - 31 Mar 1942 are read, as for sentences. Headings win over page maps because page numbers can repeat across the files of one AWM unit.

Mentions: the sentence tagger (`build_index.Tagger`) on the passage text with Japanese characters blanked, plus (jacar passages only) the `ja_rule` pass below. The `--cands` phrase pass applies to sentences only.

### Mentions
- **Units**: every alias string of `units/aliases.csv` that resolves to a unit id (all methods except generic/non-unit/anaphoric), plus `units.csv` names, matched on tokens, longest match, case-sensitive unless the alias has a digit; aliases equal to a place name, bare ordinals ("the 5th") and short surnames are skipped. Each match is resolved with `Resolver.name(alias, src, n, date)` so source/sentence-scoped and date-scoped rules apply. `conf` is the alias confidence (`h`,`m`,`l`; sub-unit names `m`); `p` = a commander's name (method `person`; excluded from `gaps` and `unit` unless `--persons`). Coverage check: 92% of the (unit, sentence) pairs of placing records are found in the raw text of a cited sentence. Anaphora ("the brigade") is not tagged.
- **Places**: `places.csv` name + alt names and `place_map.csv` raw strings with a single place id, token match, longest match, first letter must be capitalised; one-word names of 3 letters or fewer and common words/state names (`PLACE_STOP`) are skipped. `conf` h (acc <= 3 km), m (<= 10 km), l (vaguer or state/island/area).

## Kanji folding (`kanji_fold.py`)
One function, `fold(text)`: ~340 kyūjitai→shinjitai pairs (戰戦 聯連 團団 國国 鐵鉄 獨独 步歩 ...) and full-width ASCII → half-width, one character to one character (offsets survive). The FTS tables index the folded copy (`sentences.text_f`, `doc_passages.heading_f/text_f`); the original `text` is kept for display; `q.py` folds every query and snippet search with the same function. 戦車/戰車 and 連隊/聯隊 return identical hit counts (358 and 686 passages). Add missing forms to `PAIRS`, then rebuild.

## ja_rule tagging (`ja_units.py`, jacar passages)
`ja_units` is a **normaliser**, not a resolver: the project resolver stays `units/resolve.py` + `units/aliases.csv`; places stay `map/campaign/places.csv` / `place_map.csv`. On folded text it normalises 歩兵第四十一聯隊, 近衛歩兵第N連隊, 第N師団, 戦車/野砲兵/重砲兵/工兵/捜索/輜重兵/鉄道/独立速射砲/独立自動車 …, kanji numerals, commander-named detachments (安藤支隊, 河村部隊, 佐伯 …, small table), bare 第N大隊/中隊 (inherit the nearest regiment within 400 chars, conf `l`), and map shorthand (5D, 18D主力, GD, 41i, 4Gi, II/41, III/114 Inf, I/4 Gds, 1TK, 22iB) to (branch, number) → a canonical alias string. `Resolver.name` is asked first (method `ja_rule`, conf from the alias). If the alias is not in `aliases.csv` the table id is still tagged but marked `ja_rule_prop`, conf `l`, and the alias goes to `reports/alias_proposals.csv`. Japanese text defaults to J; 英/英印/濠 prefixes give Commonwealth ids (only for the formations in the table). Bare English/map divisions (`5D`, `18D`, `11 Div`) need a side cue (Japanese/Guards/landing … vs British/Indian/enemy … within 100 chars), else every candidate id is tagged `ja_rule_ambig` conf `l` and the case is in `reports/ja_ambiguous.csv`. Places: only strings in tables (`positions.csv` place_as_written/place_en, `カナ = English` glosses in sources/jacar, resolved through places.csv/place_map.csv) are tagged (`ja_rule`); unresolvable pairs → `reports/place_proposals.csv`.
Reports written by every build (all in `search/reports/`): `ja_unmatched_units.csv`, `ja_unmatched_places.csv` (string, count, example ref; unit-like strings and 「…」/katakana strings that mapped to nothing), `ja_ambiguous.csv`, `alias_proposals.csv`, `place_proposals.csv`. Review them, apply with the usual build scripts, rebuild: `ja_rule_prop` tags then become `ja_rule`.

## q.py

```sh
python3 search/q.py text "Slim River" --from 1942-01-05 --to 1942-01-10 -n 10   # FTS5 trigram; plain words = AND; "quote phrases"; OCR-tolerant substrings: text "Gemas" matches GEMAS
                                                                                 # book sentences, then document passages (-n each); --books-only = sentences only
python3 search/q.py doc 138高地 --src jacar: -n 5                                  # document passages only; --src is a prefix (awm52:2-29Bn, jacar:bakri, uk_ind:, text:kirby)
python3 search/q.py doc 戦車                                                        # terms under 3 characters (most two-kanji words) fall back to LIKE scans (slower, unranked)
python3 search/q.py unit C_2_29AIF --from 1942-01-14 --to 1942-01-20            # sentences naming the unit, each with the records citing it or "NO RECORD" (* = record places it)
python3 search/q.py unit "Guards" --unextracted                                  # name/short/id substring, or a surface string; only sentences with no record on that unit
python3 search/q.py near Muar --km 15 --from 1942-01-18 --to 1942-01-20 --side J # placing records + sentences whose place circle meets the 15 km circle (place id/name or "lat,lon")
python3 search/q.py near yong_peng --km 10 [--precise]                           # precise first; Johore-only mentions flagged VAGUE and last; --precise drops them (--include-vague = default)
python3 search/q.py in johore                                                    # anything tagged with a place whose part_of chain includes it (also singapore_island, perak, malaya, siam_south, an area id)
python3 search/q.py gaps --side J --from 1941-12-08 --to 1942-02-15 -n 30        # see below; --src S, --no-plans, --max-per-unit N
python3 search/q.py conflicts --from 1942-01-01 --to 1942-01-31 --km 30 --sents  # --same-src also allows two records of one source
python3 search/q.py ctx jm54 760 -k 5                                            # sentence +-5 with heading, mentions and records
```
`unit` and `near` also list the document passages with a matching mention (no records are extracted from documents, so they carry no record marks); `--books-only` drops them. With `--json`, `text` and `unit` then return `{"sentences": [...], "docs": [...]}` and `near` adds a `docs` key. Document lines read `src#id ref frame [date basis] heading`, then a snippet around the hit.
All take `--json` (and `--full` for untrimmed text). Record marks: `<rid type* date u= pl=>`, `*` = the record places a unit. In Python: `import q; con = common.connect(); q.gaps(con, 'J', '1941-12-08', '1942-02-15')`, also `text_search`, `doc_search`, `unit_sentences`, `unit_docs`, `near`, `conflicts`, `ctx`.

**gaps**: sentences with a unit of the side (mention conf h/m) + a place (conf h/m, acc <= 8 km) + a date window of <= 10 days overlapping `--from/--to`, where no non-superseded record citing the sentence has `placing=1` for that unit. Without `--side`, J first (+1.5). Rank = unit echelon weight (army 6 ... company 1) + 6 x mean over the window days of 1/(1+units of that side already placed by records dated that day) + 1 if `stated` - 0.15 per extra window day. `P` marks sentences with plan/order words (likely intentions).
**conflicts**: same unit, same day (record `d`), `pos`/`mv`/`eng` placings > km apart with place acc <= 10 km, from different `src`; sub-unit resolutions excluded; `--sents` adds single-unit single-place stated-date sentences as pseudo-records (`sent:<src>:<n>`).

## First job (reports/)
- `reports/gaps_J.md` - `gaps --side J`, 8 Dec 1941 - 15 Feb 1942: 155 flagged sentences at the first run (167 after the 2026-12-19 rebuild with the Maltby and later batches) (jm54 67, jm107 28, kirby1 23, prasad 11, Wigmore 25, perc 1); by month Dec 52, Jan 72, Feb 31; most missing: 5th Div, Imperial Guards Div, 25th Army. **False-positive estimate from reading 20 random flags: ~85% false positives, ~15% (3/20) real extractable Japanese positions** (plans/orders 7, flagged unit only a passing mention while the actor is already placed 4, table rows 2, air raids/vessels 3, enemy intelligence 1). Most flags have some other record citing them: they are resolution/slot differences more than missing extraction.
- `reports/conflicts_resolved.md` - the first 50 conflicts triaged: cause, fix layer (gazetteer / `extract/runs/supp-fix/fix01.jsonl` / unit rules / sentence dates), before/after, and what remains (legitimate movement, pseudo-record artefacts, real disagreements).
- `reports/conflicts.md` - top 50; leads include mis-mapped places (`Milestone 71/72` read on the wrong road, `the Causeway` at Kangar vs Singapore, `the gap`, `SLIM` vs `Singora` for 5th Div on 8 Jan, a `mv` to Kota Bharu in jm54 on 28 Dec).

## Limits
Docs layer: unit tagging needs the alias table to know the string, so the extracts' compact unit codes (`2/12FF`, `2/1GR` in the CSV `unit` columns) are not tagged, and Japanese unit/place names only by the `ja_rule` pass (jacar only) (`unit C_2_12FF` finds the Condon passages only where the text spells out "2/12 Frontier Force Regiment"); search them with `doc`. `gaps` and `conflicts` (and so `make_reports.py`) stay on book sentences + records: documents have no extracted records, so every unit/place passage would read as a gap. The trigram index cannot rank terms under 3 characters. Full-text page numbers (`p~N`) are guessed from running heads.
J gaps are few because J unit mentions are only found where the alias table already has the string (about 1,750 J mentions, 805 sentences with a J unit and a place in range). Wigmore/Kirby/Prasad refer to "the Japanese" or to anaphors for most Japanese actions, which no sentence-level tagging resolves; use `--cands` or extend `units/aliases.csv`. Place tagging has no disambiguation for generic names ("the Gap", "the Causeway" resolve to one place each).

## Regions and uncertainty-aware place matching
- **Regions** (`map/geodata/regions_1941.geojson`, built by `map/geodata/build_regions_1941.py`): one feature per 1941 unit, properties `id, name, kind (state|settlement|province|country), parent (malaya|straits_settlements|siam), source, note`. Ids match `places.csv` where one exists (`johore`, `singapore_island`, `penang`); `malacca_settlement` avoids the town `malacca`. Coastlines are Natural Earth's generalised ones (Singapore reclamation is modern).
- **Hierarchy** (`map/campaign/build_place_parents.py` -> `place_parents.csv`): smallest region containing the point (shapely, local km projection). Within 2 km of a border: `near_border` rows for every candidate; outside all polygons but within 5 km (coast): `near_border`, method `coast_snap5km`. 52 places (Saigon, Japan, Java ...) lie outside the box and get no parent. `places.csv` is untouched; `build_places.py` could read `place_parents.csv` later.
- **`in X`** (region id/name or place id): `place_parents` chain closure. Places reached only via a `near_border` link are tagged `border` (ranked after `in`). Areas use their `contains` (circle) members. The place row with the same id (`Johore` mentions) is included.
- **`near P --km K`**: each mention is a circle of `acc_m` (capped 50 km for scoring; a missing `acc_m` counts as 1 km); it matches when it meets the K-km circle. `score` = overlap of the two circles / mention-circle area (1.0 = the mention lies wholly within K km); ordering is vague flag, then -score, then date (`--by-date` restores date order). `vague` = uncapped mention radius > 5 x K. Applies to sentences, placing records (`record_places.acc_m`) and document passages.
- **Operational areas** stay circles; hand shapes go in `map/campaign/area_shapes.csv` (nothing reads it yet).
- **Not done (linear references)**: `place_map` rows `along_road:a|b` and `between:a|b` and milestone ranges ("MS 60-79", "Slim River area (MS 68-77)") are not tagged as mentions (the matcher skips those relations), so there is nothing to index as a polyline. Future work: tag them as segments of `map/campaign/roads_layer.json` lines and match by distance to the line.
- `python3 search/test_regions.py` checks the containments (parit_sulong in johore, bukit_timah in singapore_island, singora in siam_south ...).
