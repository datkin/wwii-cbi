#!/usr/bin/env python3
"""Sanity tests for score.py. Run: python3 extract/test_score.py  (or pytest extract/test_score.py)

1. Gold scored against itself gives P = R = 1 and perfect field agreement.
2. Dropping 10% of the gold lowers R to about 0.9 and leaves P at 1.
3. Changing numbers leaves P and R alone and moves number accuracy.
4. Garbling the unit name breaks the match; OCR-style variants do not.
5. An oob stated the other way round (X part_of Y vs Y composed_of X) still matches; a date one day
   off matches when the records share a cited sentence.
6. Predictions outside complete spans do not count against precision.
7. Name normalisation handles ordinals, OCR digits and transcriber markers.
Needs extract/pilot/seg/ (git-ignored) only for the end-to-end run_dir test, which is skipped without it.
"""
from __future__ import annotations

import copy
import json
import random
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "extract"))
import score as S  # noqa: E402

PILOT = ROOT / "extract" / "pilot"
COV = S.load_coverage(PILOT / "coverage.json")


def _gold():
    return S.load_gold(PILOT, COV)


def _as_preds(gold):
    """Turn gold records into prediction records as load_run would."""
    preds = []
    by_file = {}
    for g in gold:
        by_file.setdefault(g["_slice"], []).append({k: v for k, v in g.items() if not k.startswith("_")})
    for name, recs in by_file.items():
        S._resolve_links(recs)
        for r in recs:
            r["_file"] = name
        preds.extend(recs)
    for i, p in enumerate(preds):
        p["_pid"] = i
    return preds


def _score(preds, gold):
    return S.score(preds, copy.deepcopy(gold), COV, set(COV["slices"]))


def test_self_perfect():
    gold = _gold()
    assert len(gold) > 500
    res = _score(_as_preds(gold), gold)
    t = res["total"]
    assert t["P"] == 1.0 and t["R"] == 1.0 and t["R_cov"] == 1.0, t
    for k, c in res["by_type"].items():
        assert c["R"] == 1.0, (k, c)
    F = res["fields"]
    for k, c in F["closed"].items():
        assert set(c) == {"agree"}, (k, c)
    for k, c in F["numbers"].items():
        assert set(c) == {"exact"}, (k, c)
    for k, c in F["names"].items():
        assert set(c) == {"exact"}, (k, c)
    assert F["other"]["e_link"] == {"exact": F["other"]["e_link"]["exact"]}
    assert F["s_jaccard"] == 1.0


def test_drop_ten_percent():
    gold = _gold()
    preds = _as_preds(gold)
    rnd = random.Random(1)
    keep = [p for p in preds if rnd.random() > 0.10]
    for i, p in enumerate(keep):
        p["_pid"] = i
    t = _score(keep, gold)["total"]
    dropped = len(preds) - len(keep)
    assert t["P"] == 1.0, t
    assert t["found"] == len(gold) - dropped, (t, dropped)
    assert 0.85 < t["R"] < 0.95, t


def test_change_numbers():
    gold = _gold()
    preds = _as_preds(gold)
    changed = 0
    for p in preds:
        if isinstance(p.get("n"), int) and changed < 20:
            p["n"] = p["n"] * 3 + 7  # far off: "wrong"
            changed += 1
    near = 0
    for p in preds:
        for k in ("all", "ors", "men"):
            if isinstance(p.get(k), int) and p[k] >= 50 and near < 5:
                p[k] = int(p[k] * 1.05)  # within 10%
                near += 1
                break
    res = _score(preds, gold)
    t = res["total"]
    assert t["P"] == 1.0 and t["R"] == 1.0, t
    nums = res["fields"]["numbers"]
    assert nums["n"]["wrong"] == changed, nums["n"]
    assert sum(nums[k].get("within10", 0) for k in nums) == near, nums


def test_garbled_names_break_match_ocr_does_not():
    gold = [g for g in _gold() if g["_slice"] == "wig11"]
    preds = _as_preds(gold)
    target = next(p for p in preds if p["r"] == "pos" and "Dogras" in p["u"])
    target["u"] = "Fiji Defence Force"
    t = _score(preds, gold)["total"]
    assert t["found"] == len(gold) - 1, t
    # OCR / ordinal variants still match
    preds = _as_preds(gold)
    target = next(p for p in preds if p["r"] == "pos" and "Dogras" in p["u"])
    target["u"] = target["u"].replace("17th", "l7th").upper()
    t = _score(preds, gold)["total"]
    assert t["found"] == len(gold), t


def test_tolerances():
    gold = [g for g in _gold() if g["_slice"] == "perc"]
    preds = _as_preds(gold)
    preds[0]["s"] = [x + 2 for x in preds[0]["s"]]  # within +-2: still matches
    assert _score(preds, gold)["total"]["found"] == len(gold)
    preds = _as_preds(gold)
    g0 = next(p for p in preds if p.get("d"))
    g0["d"] = "1942-02-01"  # date conflict: no match
    assert _score(preds, gold)["total"]["found"] == len(gold) - 1
    preds = _as_preds(gold)
    g0 = next(p for p in preds if p.get("d"))
    del g0["d"]  # missing on one side: still matches
    assert _score(preds, gold)["total"]["found"] == len(gold)


def test_oob_inverse_and_date_tolerance():
    gold = [g for g in _gold() if g["_slice"] == "jm54_a"]
    preds = _as_preds(gold)
    o = next(p for p in preds if p["r"] == "oob" and p.get("rel") == "part_of" and p.get("par"))
    o["u"], o["par"], o["rel"] = o["par"], o["u"], "composed_of"  # same fact, other (deprecated) direction
    res = _score(preds, gold)
    assert res["total"]["found"] == len(gold), res["total"]
    assert set(res["fields"]["closed"]["rel"]) == {"agree"}, res["fields"]["closed"]["rel"]
    preds = _as_preds(gold)
    o = next(p for p in preds if p.get("d") == "1942-01-06" and p["r"] == "ord")
    o["d"] = "1942-01-07"  # order date vs execution date, same sentences: still matches
    assert _score(preds, gold)["total"]["found"] == len(gold)


def test_out_of_coverage_not_counted():
    gold = _gold()
    preds = _as_preds(gold)
    n = len(preds)
    # a junk prediction in a light span (Wigmore biography footnotes) and one in a complete span
    preds.append({"r": "x", "src": "wig11", "s": [400], "kind": "bio", "txt": "x", "b": "stated", "c": "h",
                  "_file": "wig11", "_pid": n, "_i": 9999})
    preds.append({"r": "x", "src": "wig11", "s": [440], "kind": "junk", "txt": "x", "b": "stated", "c": "h",
                  "_file": "wig11", "_pid": n + 1, "_i": 10000})
    t = _score(preds, gold)["total"]
    assert t["pred_cov"] == t["tp_cov"] + 1, t
    assert t["R"] == 1.0


def test_normalisation():
    assert S.name_equal("llth Indian Division", "11th Indian Division")
    assert S.name_equal("2/tst Gurkha Rifles", "2/1st Gurkha Rifles")
    assert S.name_equal("gth Guards Regiment", "4th Guards Regiment")
    assert S.name_equal("RANSU (TN-?)", "Ransu")
    assert S.name_equal("The Argylls.", "the argylls")
    assert S.name_sim("2/10th Baluch", "3/17th Dogras") < S.NAME_GATE
    assert S.num_outcome(105, 100) == "within10"
    assert S.num_outcome(125, [100, 150]) == "within10"
    assert S.num_outcome(120, 100) == "wrong"
    assert S.num_outcome(None, 3) == "missing"


def test_run_dir_end_to_end():
    if not (PILOT / "seg" / "perc.sents.jsonl").exists():
        print("skip end-to-end: extract/pilot/seg missing")
        return
    gold = _gold()
    with tempfile.TemporaryDirectory() as d:
        run = Path(d) / "selfgold"
        run.mkdir()
        for name in COV["slices"]:
            with (run / f"{name}.jsonl").open("w") as f:
                for g in gold:
                    if g["_slice"] == name:
                        f.write(json.dumps({k: v for k, v in g.items() if not k.startswith("_")}) + "\n")
        s = S.run_dir(run, PILOT, PILOT / "seg", PILOT / "coverage.json")
        assert s["total"]["P"] == 1.0 and s["total"]["R"] == 1.0
        assert (run / "score.md").exists() and (run / "score.json").exists()
        assert (run / "unmatched_pred.jsonl").read_text() == ""
        assert (run / "missed_gold.jsonl").read_text() == ""
        assert all(v["errors"] == 0 for v in s["validation"].values()), s["validation"]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
