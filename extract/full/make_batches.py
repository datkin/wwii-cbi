#!/usr/bin/env python3
"""Split the full-corpus chunks into worker batches (round 3). Run after make_seg.sh, from the repo root:
  python3 -I extract/full/make_batches.py

Reads extract/full/seg/<file>.chunks.jsonl in SOURCES order and, per source, cuts the chunk sequence into
ceil(n / 10) batches of near-equal size (about 8-10 chunks), never mixing sources. Writes
  extract/full/batches.json                       batch -> chunk ids, words, previous chunk (committed)
  extract/full/seg/batches/<batch>.chunks.jsonl   the batch's chunks, the worker's only input (git-ignored)
and prints the PLAN.md tables.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SEG = ROOT / "extract" / "full" / "seg"
SOURCES = [  # (label, batch prefix, files in reading order)
    ("Kirby vol. I", "kir", ["kirby1_c11", "kirby1_c14", "kirby1_c17", "kirby1_c19", "kirby1_c22"]),
    ("Prasad", "pra", ["prasad_c07"]),
    ("Percival, LG 38215", "per", ["perc_p2"]),
    ("Brooke-Popham, LG 38183", "bpo", ["bp_ops"]),
    ("Wigmore", "wgm", [f"wig{c:02d}" for c in range(7, 18)]),
    ("JM-54", "jma", ["jm54_all"]),
    ("JM-107", "jmb", ["jm107_all"]),
]
OUT_RUN = "extract/runs/sonnet-v0.3-full"


def main():
    batches, rows, src_rows = [], [], []
    (SEG / "batches").mkdir(exist_ok=True)
    for label, prefix, files in SOURCES:
        chunks = []
        for f in files:
            chunks += [json.loads(line) | {"_file": f} for line in (SEG / f"{f}.chunks.jsonl").open()]
        k = math.ceil(len(chunks) / 10)
        sizes = [len(chunks) // k + (1 if i < len(chunks) % k else 0) for i in range(k)]
        src_rows.append((label, files, len(chunks), sum(c["words"] for c in chunks), k))
        i = 0
        for j, n in enumerate(sizes, 1):
            part = chunks[i:i + n]
            name = f"{prefix}{j:02d}"
            prev = chunks[i - 1]["chunk"] if i else None
            b = {"batch": name, "source": label, "chunks": [c["chunk"] for c in part], "n": n,
                 "words": sum(c["words"] for c in part), "srcs": sorted({c["src"] for c in part}),
                 "s": [part[0]["s"][0], part[-1]["s"][1]], "prev_chunk": prev,
                 "input": f"extract/full/seg/batches/{name}.chunks.jsonl", "output": f"{OUT_RUN}/{name}.jsonl"}
            batches.append(b)
            with (SEG / "batches" / f"{name}.chunks.jsonl").open("w") as fh:
                for c in part:
                    fh.write(json.dumps({k: v for k, v in c.items() if k != "_file"}, ensure_ascii=False) + "\n")
            i += n
    (ROOT / "extract" / "full" / "batches.json").write_text(
        json.dumps(batches, indent=1, ensure_ascii=False) + "\n")
    print("| source | seg files | chunks | words | batches |\n|---|---|---|---|---|")
    for label, files, n, w, k in src_rows:
        print(f"| {label} | {', '.join(f'`{f}`' for f in files)} | {n} | {w:,} | {k} |")
    print(f"| **total** | | **{sum(r[2] for r in src_rows)}** | **{sum(r[3] for r in src_rows):,}** | "
          f"**{len(batches)}** |\n")
    print("| batch | source ids | chunks | n | words | sentences | input file | output file |\n|---|---|---|---|---|---|---|---|")
    for b in batches:
        print(f"| {b['batch']} | {', '.join(b['srcs'])} | `{b['chunks'][0]}` … `{b['chunks'][-1]}` | {b['n']} | {b['words']:,} | "
              f"{(str(b['s'][0]) + '–' + str(b['s'][1])) if len(b['srcs']) == 1 else 'by chapter'} | `{b['input']}` | `{b['output']}` |")


if __name__ == "__main__":
    main()
