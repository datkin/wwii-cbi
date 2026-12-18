#!/usr/bin/env python3
"""Tests for seg.py. Run: python3 extract/test_seg.py  (or pytest extract/test_seg.py)

1. The sources re-segment to the pilot files (extract/pilot/seg/, git-ignored) byte for byte, so the
   jm changes did not move any sentence number the gold set cites.
   (Skipped for a source whose cache/ file is absent.)
   Chunk ids are "<output name>-NNN" (seg.py since round 2), so they are unique across the pilot files.
2. The jm reader drops duplicate scans, keeps page pointers, rejoins text across
   page breaks and map sheets, and pins the sentence numbers gold_jm54 cites.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEG = ROOT / "extract" / "seg.py"
PILOT = ROOT / "extract" / "pilot" / "seg"
sys.path.insert(0, str(ROOT / "extract"))
import seg  # noqa: E402

V0 = [  # prefix, argv (as used for the pilot)
    ("kirby1_a", ["djvu", "cache/kirby/kirby_vol1_djvu.txt", "--src", "kirby1", "--lines", "16950-18030"]),
    ("kirby1_b", ["djvu", "cache/kirby/kirby_vol1_djvu.txt", "--src", "kirby1", "--lines", "18540-18660"]),
    ("prasad_a", ["djvu", "cache/prasad/prasad_sea_1941-42_djvu.txt", "--src", "prasad", "--lines", "14290-15000"]),
    ("prasad_b", ["djvu", "cache/prasad/prasad_sea_1941-42_djvu.txt", "--src", "prasad", "--lines", "15598-16560"]),
    ("perc", ["gazette", "cache/gazette/38215.pdf", "--src", "perc", "--paras", "293-316", "--first-page", "1245"]),
    ("wig11_all", ["pdf", "cache/wigmore/ch11.pdf", "--src", "wig11"]),
    ("jm54_a", ["jm", "sources/text/JM-54", "--src", "jm54", "--pages", "64-96"]),
    ("jm54_b", ["jm", "sources/text/JM-54", "--src", "jm54", "--pages", "120-120"]),
    ("jm54_c", ["jm", "sources/text/JM-54", "--src", "jm54", "--pages", "33-34"]),
    ("jm107_a", ["jm", "sources/text/JM-107", "--src", "jm107", "--pages", "52-58"]),
]


def _sents(path: Path) -> dict[int, dict]:
    if not path.exists():  # extract/pilot/seg/ is git-ignored: rebuild a jm file from sources/text
        prefix = path.name.split(".")[0]
        argv = dict(V0)[prefix]
        subprocess.run([sys.executable, "-I", str(SEG), *argv, "--out", str(PILOT / prefix)], cwd=ROOT, check=True,
                       capture_output=True)
    return {r["n"]: r for r in map(json.loads, path.open())}


def test_pilot_segmentation_is_reproducible():
    with tempfile.TemporaryDirectory() as tmp:
        for prefix, argv in V0:
            if not (ROOT / argv[1]).exists() or not (PILOT / f"{prefix}.sents.jsonl").exists():
                print(f"skip {prefix}: source or pilot segmentation not present")
                continue
            out = Path(tmp) / prefix
            subprocess.run([sys.executable, "-I", str(SEG), *argv, "--out", str(out)], cwd=ROOT, check=True,
                           capture_output=True)
            for ext in (".sents.jsonl", ".chunks.jsonl"):
                assert (Path(f"{out}{ext}")).read_bytes() == (PILOT / f"{prefix}{ext}").read_bytes(), prefix + ext


def test_chunk_ids_unique():
    ids = [json.loads(line)["chunk"] for f in sorted(PILOT.glob("*.chunks.jsonl")) for line in f.open()]
    assert ids and len(ids) == len(set(ids)), "chunk ids repeat across pilot files"
    for f in PILOT.glob("*.chunks.jsonl"):
        prefix = f.name.split(".")[0]
        assert all(json.loads(line)["chunk"].startswith(prefix + "-") for line in f.open()), f.name
    # the id prefix does not leak into the source id that records cite
    c = seg.chunk([seg.Sent(1, "One.", 1, "1", None, False, 1)], "prasad", 1200, 2000, cid="prasad_b")
    assert c[0]["chunk"] == "prasad_b-001" and c[0]["src"] == "prasad"


def test_jm_duplicates_dropped():
    vol = ROOT / "sources" / "text" / "JM-54"
    lines = seg.read_jm(vol)
    pages = {ln.page for ln in lines}
    assert not pages & {"016", "083", "097", "113"}
    assert {"015", "084", "096", "114"} <= pages
    all_lines = seg.read_jm(vol, drop=set())
    assert {"083", "097", "113"} <= {ln.page for ln in all_lines}
    # one copy of the casualty table only
    sents = seg.split_sentences(lines, list_items=True)
    assert sum("death - 1793" in s.t for s in sents) == 1
    assert sum("death - 1793" in s.t for s in seg.split_sentences(all_lines, list_items=True)) == 2


def test_jm_pointers_and_joins():
    s = _sents(PILOT / "jm54_a.sents.jsonl")
    # page = image number, line = line in that page file, pp = typed/handwritten page number
    assert s[832]["page"] == "075" and s[832]["t"].startswith("At 1330 the company secured the bridge")
    assert s[929]["page"] == "084" and s[929].get("pp") == "68"
    # sentence running across a page break carries page_end
    assert s[818]["page"] == "071" and s[818]["page_end"] == "072"
    # text resumes after the map sheet (073/074) and is rejoined to page 072
    assert s[830]["page"] == "072" and s[830]["page_end"] == "075"
    assert s[830]["t"].endswith("encircled both flanks of the enemy.")
    # the map caption is kept but flagged
    assert s[834].get("cap") == 1 and s[834]["t"].startswith("Appended Map # 5")
    # editorial-only lines dropped; inline markers kept
    assert not any(r["t"].startswith("[hw: scribble") for r in s.values())
    assert "[sic]" in s[948]["t"]
    # run-in list numbers open their item instead of standing alone
    assert s[1087]["t"] == "1. High morale, strict discipline."


def test_jm_gold_pins():
    s = _sents(PILOT / "jm54_a.sents.jsonl")
    pins = {848: "was invaded by our army on the 11th at 2000", 872: "landed on the 10th at 1730",
            947: "at 1530 hours of the same day arrived", 1083: "death - 1793 wounded - 2772"}
    for n, frag in pins.items():
        assert frag in s[n]["t"], n
    b = _sents(PILOT / "jm54_b.sents.jsonl")
    assert "Killed in action--1714 men" in b[1353]["t"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
