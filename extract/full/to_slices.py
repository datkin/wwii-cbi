#!/usr/bin/env python3
"""Cut a full-corpus run into the pilot slice files, so score.py can score it against the gold.

Usage:
  python3 extract/full/to_slices.py extract/runs/sonnet-v0.3-full OUT_DIR
  python3 extract/score.py OUT_DIR --seg extract/full/seg --instructions extract/INSTRUCTIONS_v0.3.md

Every record of every *.jsonl in the run directory whose last cited sentence falls in a pilot slice
(extract/pilot/coverage.json "slices", the same rule score.py uses for gold) is written to
OUT_DIR/<slice>.jsonl, in input order. Batch files are read in name order. Sentence ids in
extract/full/seg are the pilot ids (extract/test_full_seg.py), so no renumbering is needed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import score  # noqa: E402


def main(argv=None):
    argv = argv or sys.argv[1:]
    run, out = Path(argv[0]), Path(argv[1])
    cov = score.load_coverage(HERE.parent / "pilot" / "coverage.json")
    out.mkdir(parents=True, exist_ok=True)
    files = {name: [] for name in cov["slices"]}
    for f in sorted(run.glob("*.jsonl")):
        if f.name in ("missed_gold.jsonl", "unmatched_pred.jsonl"):
            continue
        recs, bad = score._read_jsonl(f)
        for r in recs:
            sl = score.slice_of(cov, r.get("src"), r["s"])
            if sl:
                files[sl].append(r)
    for name, recs in files.items():
        with (out / f"{name}.jsonl").open("w") as fh:
            for r in recs:
                fh.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
        print(f"{name}: {len(recs)} records")


if __name__ == "__main__":
    main()
