# Full-corpus extraction plan (round 3)

Prepared 2026-12-18. The run is Sonnet on instructions v0.3 (`extract/INSTRUCTIONS_v0.3.md`), one worker per batch, with the brief `extract/runs/BRIEF_v0.3.md`. Background: `docs/design/2026-12-18-extraction-test.md` §9.

## 1. Corpus and segmentation

Built by `bash extract/full/make_seg.sh` into `extract/full/seg/` (git-ignored, like `extract/pilot/seg/`; it needs `cache/`). `seg.py` segments each whole source file and then selects, so sentence numbers are the global per-file numbers the pilot gold cites. The only change to `seg.py` is a selection option, `--sents a-b[,c-d]`; numbering is untouched.

What is in, and what is left out:

| source | `src` | selection | left out |
|---|---|---|---|
| Kirby, *War Against Japan* I (`kirby_vol1_djvu.txt`) | `kirby1` | lines 11492–14180 (ch. XI–XII), 14630–16394 (XIV–XV), 16745–18033 (XVII), 18492–21162 (XIX–XX), 21821–25743 (XXII–XXIV) | X (Malaya 1941, pre-war), XIII (British Borneo), XVI (ABDA Command, strategic), XVIII and XXI (Dutch East Indies), XXV on, appendices, index |
| Prasad, *Campaigns in South-East Asia* (`prasad_sea_1941-42_djvu.txt`) | `prasad` | lines 8948–22498 (ch. VII–XI) | I–IV (Hong Kong), V–VI (land, defence plans), XII–XIII (Borneo), appendices (C, D, E, H are transcribed in `sources/text/prasad/`), index |
| Percival's despatch, *LG* 38215 | `perc` | sentences 998–3741 = Parts II–III, paras 119–592 (6 Dec 1941 – 15 Feb 1942) | Part I (pre-war), Part IV (retrospect), appendices |
| Brooke-Popham's despatch, *LG* 38183 | `bp` | sentences 846–1083 = sections XI–XII (start of hostilities; retreat from northern Malaya, to 27 Dec) | the rest (pre-war, Hong Kong, Burma, retrospect, appendices). Its OCR paragraph numbers stop at 109, so the selection is by sentence |
| Wigmore, *The Japanese Thrust*, ch. 7–17 | `wig07` … `wig17` | ch. 7 s1–126 and s289–371; ch. 8, 9 whole; ch. 10 s276–645; ch. 11–16 whole; ch. 17 s1–506 | ch. 7 Pearl Harbor, Philippines, Washington (s127–288, s372–403); ch. 10 Hong Kong, Philippines, Borneo (s1–275); ch. 17 escapes and the Philippines (s507–645). Strategic passages inside the Malaya chapters (ABDA staff, Churchill–Curtin cables) stay in: instructions §2 excludes them |
| JM-54 (`sources/text/JM-54`) | `jm54` | pages 10–123, all chapters | charge-out form, title, contents (pp. 2–9) |
| JM-107 (`sources/text/JM-107`) | `jm107` | pages 8–69, ch. 1–7 | front matter, contents, maps list (pp. 2–7), index (pp. 70–76) |

Not in this run: Maltby's air despatch (*LG* 38216) and the other cached gazettes, JM-55 and JM-24 (OCR not corrected), and the hand-transcribed OOB appendices.

Chunks and words per source (`seg.py` defaults: target 1,200 words, hard limit 2,000):

| source | seg files | chunks | words | batches |
|---|---|---|---|---|
| Kirby vol. I | `kirby1_c11`, `kirby1_c14`, `kirby1_c17`, `kirby1_c19`, `kirby1_c22` | 75 | 88,941 | 8 |
| Prasad | `prasad_c07` | 80 | 96,932 | 8 |
| Percival, LG 38215 | `perc_p2` | 51 | 61,173 | 6 |
| Brooke-Popham, LG 38183 | `bp_ops` | 6 | 6,122 | 1 |
| Wigmore | `wig07`, `wig08`, `wig09`, `wig10`, `wig11`, `wig12`, `wig13`, `wig14`, `wig15`, `wig16`, `wig17` | 119 | 137,605 | 12 |
| JM-54 | `jm54_all` | 23 | 28,098 | 3 |
| JM-107 | `jm107_all` | 11 | 13,904 | 2 |
| **total** | | **365** | **432,775** | **40** |

**Pilot sentence ids are preserved.** `extract/test_full_seg.py` checks that every sentence of the ten pilot segmentations (2,019 sentences: kirby1, prasad, perc, wig11, jm54, jm107) is in the full segmentation with the same number, text, line, page and paragraph, and that every gold record's cited sentences resolve. `check.py` on the 860 gold records with `--seg extract/full/seg` gives 0 errors and 0 warnings. Full chunk ids (`<file>-NNN`) are unique and do not reuse a pilot chunk id.

## 2. Batches

`python3 -I extract/full/make_batches.py` cuts each source's chunk sequence, in reading order, into ceil(n/10) near-equal batches (sources are never mixed; Wigmore batches may span two chapters, i.e. two `src` ids). It writes `extract/full/batches.json` (committed) and the batch input files `extract/full/seg/batches/<batch>.chunks.jsonl` (git-ignored). The input file of a batch holds exactly the chunks listed. `prev_chunk` in `batches.json` names the chunk before the batch, which the worker may read for antecedents only.

Prefixes: `kir` Kirby, `pra` Prasad, `per` Percival, `bpo` Brooke-Popham, `wgm` Wigmore, `jma` JM-54, `jmb` JM-107. The "sentences" column is the first and last sentence number (per source file, so Wigmore batches that span two chapters show "by chapter").

| batch | source ids | chunks | n | words | sentences | input file | output file |
|---|---|---|---|---|---|---|---|
| kir01 | kirby1 | `kirby1_c11-001` … `kirby1_c11-010` | 10 | 12,183 | 3160–3641 | `extract/full/seg/batches/kir01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir01.jsonl` |
| kir02 | kirby1 | `kirby1_c11-011` … `kirby1_c14-003` | 10 | 11,173 | 3642–4172 | `extract/full/seg/batches/kir02.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir02.jsonl` |
| kir03 | kirby1 | `kirby1_c14-004` … `kirby1_c17-001` | 10 | 11,727 | 4173–4708 | `extract/full/seg/batches/kir03.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir03.jsonl` |
| kir04 | kirby1 | `kirby1_c17-002` … `kirby1_c19-002` | 9 | 10,834 | 4709–5249 | `extract/full/seg/batches/kir04.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir04.jsonl` |
| kir05 | kirby1 | `kirby1_c19-003` … `kirby1_c19-011` | 9 | 11,017 | 5250–5668 | `extract/full/seg/batches/kir05.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir05.jsonl` |
| kir06 | kirby1 | `kirby1_c19-012` … `kirby1_c22-003` | 9 | 10,162 | 5669–6255 | `extract/full/seg/batches/kir06.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir06.jsonl` |
| kir07 | kirby1 | `kirby1_c22-004` … `kirby1_c22-012` | 9 | 10,900 | 6256–6675 | `extract/full/seg/batches/kir07.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir07.jsonl` |
| kir08 | kirby1 | `kirby1_c22-013` … `kirby1_c22-021` | 9 | 10,945 | 6676–7114 | `extract/full/seg/batches/kir08.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/kir08.jsonl` |
| pra01 | prasad | `prasad_c07-001` … `prasad_c07-010` | 10 | 12,254 | 2551–3099 | `extract/full/seg/batches/pra01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra01.jsonl` |
| pra02 | prasad | `prasad_c07-011` … `prasad_c07-020` | 10 | 12,160 | 3100–3673 | `extract/full/seg/batches/pra02.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra02.jsonl` |
| pra03 | prasad | `prasad_c07-021` … `prasad_c07-030` | 10 | 12,311 | 3674–4172 | `extract/full/seg/batches/pra03.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra03.jsonl` |
| pra04 | prasad | `prasad_c07-031` … `prasad_c07-040` | 10 | 12,352 | 4173–4700 | `extract/full/seg/batches/pra04.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra04.jsonl` |
| pra05 | prasad | `prasad_c07-041` … `prasad_c07-050` | 10 | 12,190 | 4701–5251 | `extract/full/seg/batches/pra05.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra05.jsonl` |
| pra06 | prasad | `prasad_c07-051` … `prasad_c07-060` | 10 | 12,264 | 5252–5752 | `extract/full/seg/batches/pra06.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra06.jsonl` |
| pra07 | prasad | `prasad_c07-061` … `prasad_c07-070` | 10 | 12,244 | 5753–6251 | `extract/full/seg/batches/pra07.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra07.jsonl` |
| pra08 | prasad | `prasad_c07-071` … `prasad_c07-080` | 10 | 11,157 | 6252–6751 | `extract/full/seg/batches/pra08.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/pra08.jsonl` |
| per01 | perc | `perc_p2-001` … `perc_p2-009` | 9 | 11,020 | 998–1465 | `extract/full/seg/batches/per01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/per01.jsonl` |
| per02 | perc | `perc_p2-010` … `perc_p2-018` | 9 | 10,895 | 1466–1931 | `extract/full/seg/batches/per02.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/per02.jsonl` |
| per03 | perc | `perc_p2-019` … `perc_p2-027` | 9 | 11,033 | 1932–2448 | `extract/full/seg/batches/per03.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/per03.jsonl` |
| per04 | perc | `perc_p2-028` … `perc_p2-035` | 8 | 9,828 | 2449–2899 | `extract/full/seg/batches/per04.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/per04.jsonl` |
| per05 | perc | `perc_p2-036` … `perc_p2-043` | 8 | 9,802 | 2900–3351 | `extract/full/seg/batches/per05.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/per05.jsonl` |
| per06 | perc | `perc_p2-044` … `perc_p2-051` | 8 | 8,595 | 3352–3741 | `extract/full/seg/batches/per06.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/per06.jsonl` |
| bpo01 | bp | `bp_ops-001` … `bp_ops-006` | 6 | 6,122 | 846–1083 | `extract/full/seg/batches/bpo01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/bpo01.jsonl` |
| wgm01 | wig07, wig08 | `wig07-001` … `wig08-006` | 10 | 11,621 | by chapter | `extract/full/seg/batches/wgm01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm01.jsonl` |
| wgm02 | wig08, wig09, wig10 | `wig08-007` … `wig10-001` | 10 | 11,188 | by chapter | `extract/full/seg/batches/wgm02.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm02.jsonl` |
| wgm03 | wig10, wig11 | `wig10-002` … `wig11-003` | 10 | 11,249 | by chapter | `extract/full/seg/batches/wgm03.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm03.jsonl` |
| wgm04 | wig11, wig12 | `wig11-004` … `wig12-002` | 10 | 11,780 | by chapter | `extract/full/seg/batches/wgm04.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm04.jsonl` |
| wgm05 | wig12 | `wig12-003` … `wig12-012` | 10 | 12,106 | 106–756 | `extract/full/seg/batches/wgm05.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm05.jsonl` |
| wgm06 | wig12, wig13 | `wig12-013` … `wig13-007` | 10 | 11,118 | by chapter | `extract/full/seg/batches/wgm06.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm06.jsonl` |
| wgm07 | wig13, wig14 | `wig13-008` … `wig14-001` | 10 | 12,109 | by chapter | `extract/full/seg/batches/wgm07.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm07.jsonl` |
| wgm08 | wig14 | `wig14-002` … `wig14-011` | 10 | 12,195 | 52–596 | `extract/full/seg/batches/wgm08.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm08.jsonl` |
| wgm09 | wig14, wig15 | `wig14-012` … `wig15-009` | 10 | 11,473 | by chapter | `extract/full/seg/batches/wgm09.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm09.jsonl` |
| wgm10 | wig15, wig16 | `wig15-010` … `wig16-006` | 10 | 11,032 | by chapter | `extract/full/seg/batches/wgm10.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm10.jsonl` |
| wgm11 | wig16, wig17 | `wig16-007` … `wig17-001` | 10 | 11,858 | by chapter | `extract/full/seg/batches/wgm11.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm11.jsonl` |
| wgm12 | wig17 | `wig17-002` … `wig17-010` | 9 | 9,876 | 47–506 | `extract/full/seg/batches/wgm12.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/wgm12.jsonl` |
| jma01 | jm54 | `jm54_all-001` … `jm54_all-008` | 8 | 10,035 | 152–609 | `extract/full/seg/batches/jma01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/jma01.jsonl` |
| jma02 | jm54 | `jm54_all-009` … `jm54_all-016` | 8 | 9,767 | 610–1018 | `extract/full/seg/batches/jma02.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/jma02.jsonl` |
| jma03 | jm54 | `jm54_all-017` … `jm54_all-023` | 7 | 8,296 | 1019–1403 | `extract/full/seg/batches/jma03.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/jma03.jsonl` |
| jmb01 | jm107 | `jm107_all-001` … `jm107_all-006` | 6 | 7,359 | 85–394 | `extract/full/seg/batches/jmb01.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/jmb01.jsonl` |
| jmb02 | jm107 | `jm107_all-007` … `jm107_all-011` | 5 | 6,545 | 395–644 | `extract/full/seg/batches/jmb02.chunks.jsonl` | `extract/runs/sonnet-v0.3-full/jmb02.jsonl` |

40 batches, 365 chunks. Output: `extract/runs/sonnet-v0.3-full/<batch>.jsonl`, one file per batch. `eng` ids carry the batch name (`kir04-k12`), so they stay unique when batches are merged.

## 3. Order of work and checks

1. **Canary batches first.** These hold the pilot gold slices: `kir04` (kirby1), `pra04` and `pra05` (prasad), `per03` (perc), `wgm03` and `wgm04` (wig11), `jma01`, `jma02` and `jma03` (jm54). Run them first, then score:
   `python3 extract/full/to_slices.py extract/runs/sonnet-v0.3-full /tmp/<dir>` and
   `python3 extract/score.py /tmp/<dir> --seg extract/full/seg --instructions extract/INSTRUCTIONS_v0.3.md`.
   Reference (gold v1.1, instructions v0.2, Sonnet on kirby1 + prasad + jm54_a): P 0.68, R 0.84. Expect higher precision on v0.3 from fewer duplicates and type disputes; stop and look if P or R falls below the reference.
2. **Spot-check.** After about every 100 chunks (after roughly batches 10, 20, 30 and 40 in this table), adjudicate a 40-record sample stratified by type, as in `extract/runs/compare-v0.2/`: hallucinated facts, wrong type, duplicates, and unsupported `by` / `to` / `pu` / `par` values or inferred `cmd` events.
3. Every batch output must pass `python3 extract/check.py <file> --seg extract/full/seg` with 0 errors (the brief requires it).

Cost and time, scaled from §9 (Sonnet ≈ 9–10 M tokens for 450 chunks): about 7–8 M tokens for 365 chunks, at 6–7 minutes per 10 chunks per worker.

## 4. Rebuild

```
bash extract/full/make_seg.sh                 # extract/full/seg/*.{sents,chunks}.jsonl, *.chunks.txt
python3 -I extract/full/make_batches.py       # batches.json and extract/full/seg/batches/
python3 -I extract/test_full_seg.py           # pilot ids preserved, gold citations resolve
```

## 3. Run log

- 2026-12-18: canary batches kir04, pra04, pra05, per03, wgm03 and wgm04 were scored against gold v1.1:

  | slice | P | R |
  |---|---|---|
  | kirby1 | 0.64 | 0.78 |
  | prasad | 0.69 | 0.86 |
  | perc | 0.77 | 0.80 |
  | wig11 | 0.55 (n=29 in cov) | 0.78 |

  Kirby recall is low because kir05 holds part of that slice and hasn't run yet.
- Prasad batches left 55–64 "name not verbatim" warnings each. From jma03 on, every worker prompt carries a coordinator addendum on names: cite the antecedent sentence; fix every name-not-verbatim warning, never leave it; put clarifications in `note`. The batches without the addendum are kir04, pra04, pra05, per03, wgm03, wgm04, jma01 and jma02.
- **Kirby OCR digit "g".** The djvu OCR prints several digits as "g": 9 ("gth" = 9th, and "goth" = 9th in ch. XI), 3 ("grd" = 3rd), and 4 ("gend" = 42nd, "gist" = 41st). In ch. XIV–XV, "goth" may also be the 30th. Workers chose by context: kir01 read the 9th, kir03 the 30th. resolve.py must check every Kirby record with `ocr:1` whose `raw` holds "g" against the chronology from the other sources before using its date.
