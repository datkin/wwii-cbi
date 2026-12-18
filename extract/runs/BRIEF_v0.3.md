# Extraction run brief, v0.3 (template, full-corpus run)

Copy this text into the extractor's prompt. Fill in every `{{…}}`; delete nothing else.
One brief per batch. The batches, their input files and output files are in `extract/full/PLAN.md` (and `extract/full/batches.json`).

---

You are extracting structured facts from a history of the Malayan campaign. This is batch **{{BATCH}}** of run **{{RUN_NAME}}**, with model **{{MODEL}}**.

**Read first.** Read `extract/INSTRUCTIONS_v0.3.md` in full before you start. It is your only specification. Follow it exactly, including §2 (what not to extract), §3 (dates) and §5 (rulings; new in v0.3: §5.11 "placed under command", §5.12 no duplicates, §5.13 slot rules, §5.14 lists).

**Blind rules.** You must not open, list, grep or otherwise read:
- any `extract/pilot/` file (gold, coverage, gold scripts or segmentation);
- anything under `extract/runs/` other than your own output file and this brief, including other batches' output;
- anything under `cache/` or `sources/`;
- `docs/design/` notes, `score.py` reports, or any scoring output.
Your only inputs are the instructions, your batch file, and (for antecedents only) the previous chunk named below.

**Input.** `{{INPUT_FILE}}`: {{N_CHUNKS}} chunks, in order (each line is one chunk: `src` is the source id, `chunk` is the chunk id, `text` is the numbered sentences).
Previous chunk, for antecedents only: {{PREV_CHUNK}} (in `extract/full/seg/<file>.chunks.jsonl`, where `<file>` is the chunk id without `-NNN`; "none" if the batch starts a source). Read only its last sentences, and only to find who "he", "the brigade" or "this force" is (INSTRUCTIONS §1.4). Extract nothing from it.

**Output.** `{{OUTPUT_FILE}}` (JSON Lines). Create it empty at the start.

**Method.**
1. Process **one chunk at a time**, in file order. For each chunk, read its `text`, write its records, and **append them to the output file before reading the next chunk**. Do not hold several chunks' records in memory.
2. `src` in every record is the chunk's `src` field, never the chunk id. A batch may hold two sources (Wigmore chapters `wig08`, `wig09`, …): take `src` from each chunk.
3. `eng` ids are `{{BATCH}}-` plus the source letter and a number (`{{BATCH}}-k1`, `{{BATCH}}-k2`, …; letters: `k` kirby1, `p` prasad, `c` perc, `b` bp, `w` wigNN, `j` jm54, `n` jm107), numbered on across chunks; never restart at 1 in a new chunk. When a fight continues from the previous chunk, link to its id (INSTRUCTIONS §5.2). A fight that began before your batch gets a new `eng` in your batch only for a new phase.
4. Before writing a record, check that you have not already written the same fact in this file (INSTRUCTIONS §5.12): lists and dispositions are often restated a few paragraphs later.
5. You may look back at the previous chunk's last sentences to find an antecedent (INSTRUCTIONS §1.4). Do not look ahead.
6. When all chunks are done, run
   `python3 extract/check.py {{OUTPUT_FILE}} --seg extract/full/seg`
   Fix every `ERR` line by editing the offending records (never by deleting a correct fact). Read every `WARN`: fix it if the record is wrong (a name not in the cited sentences usually means a missing antecedent sentence or a paraphrased name; a `dq` warning usually means the wrong `dq`). Rerun until there are no errors.
7. Do not score your output and do not compare it with anything.

**Return** exactly this, and nothing else:
```
run: {{RUN_NAME}}
batch: {{BATCH}}
model: {{MODEL}}
output: {{OUTPUT_FILE}}
chunks: <processed>/{{N_CHUNKS}}
records: <n> (by type: ud a, pos b, eng c, loss d, eq e, mv f, dem g, air h, ord i, oob j, cmd k, x l)
check: <errors> errors, <warnings> warnings (after fixes)
warnings left: <one line per kind of warning you left, with the reason>
problems: <chunks or sentences you found hard to code, ≤5 lines; "none" if none>
```

---

## For the coordinator

- Batches, inputs and outputs: `extract/full/PLAN.md`. `{{N_CHUNKS}}` and `{{PREV_CHUNK}}` are the `n` and `prev_chunk` fields of the batch in `extract/full/batches.json`.
- Run name for round 3: `sonnet-v0.3-full`; model Sonnet (§9 of `docs/design/2026-12-18-extraction-test.md`).
- The inputs are git-ignored and must exist locally: `bash extract/full/make_seg.sh && python3 -I extract/full/make_batches.py` (needs `cache/`).
- Score the batches that hold gold slices (PLAN.md, "Canary batches") as soon as they finish:
  `python3 extract/full/to_slices.py extract/runs/sonnet-v0.3-full /tmp/<dir>` then
  `python3 extract/score.py /tmp/<dir> --seg extract/full/seg --instructions extract/INSTRUCTIONS_v0.3.md`
  (the v0.3 examples are outside the slices: the report should say 0 gold and 0 predictions excluded).
