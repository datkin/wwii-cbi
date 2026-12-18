#!/usr/bin/env python3
"""The full-corpus segmentation (extract/full/seg/, built by extract/full/make_seg.sh) keeps the pilot's
sentence ids. Run: python3 extract/test_full_seg.py  (or pytest extract/test_full_seg.py)

1. Every sentence of every pilot segmentation (extract/pilot/seg/*.sents.jsonl) is in the full
   segmentation of the same source with the same number, text, line, page, paragraph and flags.
2. Every gold record's cited sentences are in the full segmentation, so score.py and check.py work on
   full-run output with --seg extract/full/seg.
3. Chunk ids are unique across the full segmentation and do not reuse a pilot chunk id.
Skipped when extract/full/seg/ or extract/pilot/seg/ has not been built (both are git-ignored).
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "extract" / "full" / "seg"
PILOT = ROOT / "extract" / "pilot" / "seg"
GOLD = ROOT / "extract" / "pilot"


def _by_src(seg: Path) -> dict[str, dict[int, dict]]:
    out: dict[str, dict[int, dict]] = defaultdict(dict)
    for sf in sorted(seg.glob("*.sents.jsonl")):
        src = json.loads(Path(str(sf).replace(".sents.jsonl", ".chunks.jsonl")).open().readline())["src"]
        for line in sf.open():
            r = json.loads(line)
            assert r["n"] not in out[src] or out[src][r["n"]] == r, (sf.name, r["n"])
            out[src][r["n"]] = r
    return out


def _ready() -> bool:
    if not any(FULL.glob("*.sents.jsonl")) or not any(PILOT.glob("*.sents.jsonl")):
        print("skip: extract/full/seg or extract/pilot/seg not built")
        return False
    return True


def test_pilot_sentence_ids_preserved():
    if not _ready():
        return
    full, pilot = _by_src(FULL), _by_src(PILOT)
    n = 0
    for src, sents in pilot.items():
        assert src in full, f"source {src} missing from the full segmentation"
        for k, r in sents.items():
            assert full[src].get(k) == r, (src, k, r, full[src].get(k))
            n += 1
    print(f"{n} pilot sentences identical in the full segmentation")


def test_gold_citations_resolve():
    if not _ready():
        return
    full = _by_src(FULL)
    for gf in sorted(GOLD.glob("gold_*.jsonl")):
        for line in gf.open():
            r = json.loads(line)
            missing = [s for s in r["s"] if s not in full.get(r["src"], {})]
            assert not missing, (gf.name, r, missing)


def test_full_chunk_ids_unique():
    if not _ready():
        return
    pilot_ids = {json.loads(line)["chunk"] for f in PILOT.glob("*.chunks.jsonl") for line in f.open()}
    ids = [json.loads(line)["chunk"] for f in sorted(FULL.glob("*.chunks.jsonl")) for line in f.open()]
    assert len(ids) == len(set(ids))
    assert not set(ids) & pilot_ids


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
