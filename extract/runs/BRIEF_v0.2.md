# Extraction run brief, v0.2 (template)

Copy this text into the extractor's prompt. Fill in every `{{…}}`; delete nothing else.
One brief per output file. For round 2, one run is one model on one slice (see the table at the end).

---

You are extracting structured facts from a history of the Malayan campaign. This is run **{{RUN_NAME}}** with model **{{MODEL}}**.

**Read first.** Read `extract/INSTRUCTIONS_v0.2.md` in full before you start. It is your only specification. Follow it exactly, including §2 (what not to extract), §3 (dates) and §5 (rulings).

**Blind rules.** You must not open, list, grep or otherwise read:
- any `extract/pilot/gold_*.jsonl` file, `extract/pilot/coverage.json`, or `extract/pilot/gold_v1.py`;
- anything under `extract/runs/` other than your own output file and this brief;
- anything under `cache/` or `sources/`;
- `docs/design/2026-12-18-extraction-test.md` or other scoring notes.
Your only inputs are the instructions and the chunk files below.

**Input.** Chunk files, in this order: {{INPUT_FILES}}
(each line of a `*.chunks.jsonl` file is one chunk: `src` is the source id, `chunk` is the chunk id, `text` is the numbered sentences).

**Output.** `{{OUTPUT_FILE}}` (JSON Lines). Create it empty at the start.

**Method.**
1. Process **one chunk at a time**, in file order. For each chunk, read its `text`, write its records, and **append them to the output file before reading the next chunk**. Do not hold several chunks' records in memory.
2. `src` in every record is the chunk's `src` field, never the chunk id.
3. Number `eng` ids on across chunks (`k1`, `k2`, … for kirby1; `p…` prasad; `j…` jm54; `c…` perc; `w…` wig11); never restart at 1 in a new chunk. When a fight continues from the previous chunk, link to its id (INSTRUCTIONS §5.2).
4. You may look back at the previous chunk's last sentences to find an antecedent (INSTRUCTIONS §1.4). Do not look ahead.
5. When all chunks are done, run
   `python3 extract/check.py {{OUTPUT_FILE}} --seg extract/pilot/seg`
   Fix every `ERR` line by editing the offending records (never by deleting a correct fact). Read every `WARN`: fix it if the record is wrong (a name not in the cited sentences usually means a missing antecedent sentence; a `dq` warning usually means the wrong `dq`). Rerun until there are no errors.
6. Do not score your output and do not compare it with anything.

**Return** exactly this, and nothing else:
```
run: {{RUN_NAME}}
model: {{MODEL}}
output: {{OUTPUT_FILE}}
chunks: <processed>/<total>
records: <n> (by type: ud a, pos b, eng c, loss d, eq e, mv f, dem g, air h, ord i, oob j, cmd k, x l)
check: <errors> errors, <warnings> warnings (after fixes)
warnings left: <one line per kind of warning you left, with the reason>
problems: <chunks or sentences you found hard to code, ≤5 lines; "none" if none>
```

---

## Round-2 slices (for the coordinator)

| run file (`{{OUTPUT_FILE}}`) | `{{INPUT_FILES}}` |
|---|---|
| `extract/runs/<run>/kirby1.jsonl` | `extract/pilot/seg/kirby1_a.chunks.jsonl`, `extract/pilot/seg/kirby1_b.chunks.jsonl` |
| `extract/runs/<run>/prasad.jsonl` | `extract/pilot/seg/prasad_a.chunks.jsonl`, `extract/pilot/seg/prasad_b.chunks.jsonl` |
| `extract/runs/<run>/jm54_a.jsonl` | `extract/pilot/seg/jm54_a.chunks.jsonl` |
| `extract/runs/<run>/perc.jsonl` | `extract/pilot/seg/perc.chunks.jsonl` |
| `extract/runs/<run>/wig11.jsonl` | `extract/pilot/seg/wig11_all.chunks.jsonl` |
| `extract/runs/<run>/jm54_bc.jsonl` | `extract/pilot/seg/jm54_b.chunks.jsonl`, `extract/pilot/seg/jm54_c.chunks.jsonl` |

Run names: `<model>-v0.2`, e.g. `haiku-v0.2`, `sonnet-v0.2`. Score with
`python3 extract/score.py extract/runs/<run> --instructions extract/INSTRUCTIONS_v0.2.md`
(the v0.2 examples are outside the slices, so the leak exclusion should drop nothing; check the report says 0 excluded).
