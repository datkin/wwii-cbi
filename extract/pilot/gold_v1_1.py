#!/usr/bin/env python3
"""Gold v1.1 (round-3 prep): apply the INSTRUCTIONS_v0.2 §4 type table to gold v1 and fix the gold
errors found by the round-2 blind adjudication (extract/runs/compare-v0.2/). Run after gold_v1.py.
Idempotent: a second run changes nothing, and `gold_v1.py && gold_v1_1.py` always gives the same files.
Recorded in docs/design/2026-12-18-extraction-test.md §9 ("Addendum: gold v1.1").

Steps, applied to every gold_*.jsonl in this directory:
 1. Type conventions (v0.2 §4):
    a. "reached / arrived at / entered / occupied X" with no origin or route on the record: mv -> pos
       (`pl` = the old `to`, `rel` "at" unless stated otherwise, `t` = the arrival time).
    b. The same verbs on an mv that does carry an origin or route: the mv stays and a pos is added
       for the arrival.
    c. "was to / were to / was ordered to" coded as mv or pos: -> ord (`to` = the unit, `act`).
    d. "A sent B to X" narrated as done, coded as pos: -> mv.
    "Placed under command" (also "was to come under command", "ordered to go to <formation>") stays
    oob: the v0.3 ruling (INSTRUCTIONS_v0.3.md §5.11).
 2. Adjudicated gold errors:
    - prasad s4754 (gold 407): oob 2/9 Jat part_of "Klang" -> one ord per unit of the list, replacing
      the addressee-less s4753 ord they restate.
    - jm54 s948 (gold 756): ud whose strw only restates the unit name -> deleted.
    - jm54 s832 (gold 666): dem "captured_intact" for "secured the bridge" (condition not stated) -> pos.
    - jm54 s881 (gold 778): eng dated 3 Jan (the annihilation) -> 31 Dec, the night assault.
    - prasad s4843-44: Key cmd dated 14 Jan ("replaced") -> assumed 15 Jan ("took over", s4844),
      plus Paris relieved on 14 Jan (s4843).
 3. dq recomputed with check.day_status, key order normalized, exact duplicates (ignoring note, dq)
    dropped.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import check  # noqa: E402
from gold_v1 import key_order, same, set_dq  # noqa: E402

MARK = "gold v1.1"
VERSION = ("gold v1.1 (2026-12-18, round-3 prep): v0.2 §4 type conventions (reached/arrived/occupied = pos, "
           "was to = ord) and the 5 adjudicated gold errors, by gold_v1_1.py; spans unchanged")


def M(**kw):
    """A matcher: every given key must equal the record's value."""
    return kw


def hit(r, m):
    return all(r.get(k) == v for k, v in m.items())


def note(r, txt):
    old = r.get("note", "")
    if old.startswith(MARK):
        return old
    old = "" if old == "gold v1 addition (round-2 prep)" else old
    return f"{MARK}: {txt}" + (f"; {old}" if old else "")


def to_pos(r, *, pl=None, rel="at", t=None, drop_t=False, extra=None, why="arrival is pos (v0.2 §4)"):
    out = {k: v for k, v in r.items() if k not in ("to", "fr", "via", "mode", "kind", "arr", "t")}
    out["r"] = "pos"
    out["pl"] = pl if pl is not None else r["to"]
    out["rel"] = rel
    tt = t if t is not None else r.get("arr", r.get("t"))
    if tt and not drop_t:
        out["t"] = tt
    out.update(extra or {})
    out["note"] = note(r, why + (f"; mode {r['mode']}" if r.get("mode") else ""))
    return out


def to_ord(r, *, to, act, pl, keep_d=True, extra=None, why="'was to' is ord (v0.2 §4)"):
    out = {"r": "ord", "src": r["src"], "s": r["s"]}
    if keep_d and "d" in r:
        out["d"] = r["d"]
    for k in ("ocr", "raw"):
        if k in r:
            out[k] = r[k]
    out.update(to=to, act=act, pl=pl)
    out.update(extra or {})
    out.update(b=r.get("b", "stated"), c=r.get("c", "h"))
    out["note"] = note(r, why)
    return out


def add(src, s, **kw):
    rec = {"src": src, "s": s, **kw}
    rec.setdefault("b", "stated")
    rec.setdefault("c", "h")
    rec["note"] = f"{MARK}: " + rec.pop("why", "added arrival pos (v0.2 §4)")
    return rec


# (file, matcher, function(rec) -> list of records). A rule fires only on its old form, so it is a no-op
# once applied.
RULES = [
    # 1a. mv -> pos
    ("gold_kirby.jsonl", M(r="mv", s=[4949], to="Singora"), lambda r: [to_pos(r, extra={"raw": "2rst"})]),
    ("gold_kirby.jsonl", M(r="mv", s=[4950], to="Ipoh"), lambda r: [to_pos(r)]),
    ("gold_kirby.jsonl", M(r="mv", s=[5020], to="Batu Anam"), lambda r: [to_pos(r)]),
    ("gold_kirby.jsonl", M(r="mv", s=[5020], to="Tampin"), lambda r: [to_pos(r, extra={"raw": "rath"})]),
    ("gold_prasad.jsonl", M(r="mv", s=[4296, 4297, 4298], to="Tanjong Malim"), lambda r: [to_pos(r)]),
    ("gold_jm54.jsonl", M(r="mv", s=[815], to="the battle field"), lambda r: [to_pos(r)]),
    ("gold_jm54.jsonl", M(r="mv", s=[852], to="KUALA LUMPUR"), lambda r: [to_pos(r, why="'entered' is pos (v0.2 §4)")]),
    ("gold_jm54.jsonl", M(r="mv", s=[845, 846], to="BANTANG BERJUNTAI"),
     lambda r: [to_pos({**r, "u": "the spearhead of the detachment", "pu": "the Ichikawa Detachment"})]),
    ("gold_jm54.jsonl", M(r="mv", s=[872, 873], to="KAJIAN"), lambda r: [to_pos(r, why="'occupied' is pos (v0.2 §4)")]),
    ("gold_jm54.jsonl", M(r="mv", s=[942], u="a part of the 5th Division"),
     lambda r: [to_pos(r, pl="KUALAPAR and CHERAS", rel="near", t="noon of the 12th")]),
    ("gold_jm54.jsonl", M(r="mv", s=[947], to="a point 15KM. west of GEMAS"), lambda r: [to_pos(r)]),
    ("gold_jm54.jsonl", M(r="mv", s=[972], to="the MUAR River"), lambda r: [to_pos(r)]),
    # 1c. "was to" -> ord
    ("gold_prasad.jsonl", M(r="mv", s=[4814, 4815], to="Alor Gajah"),
     lambda r: [to_ord(r, to=r["u"], act="move", pl="Alor Gajah")]),
    ("gold_prasad.jsonl", M(r="mv", s=[4815], to="Jasin"), lambda r: [to_ord(r, to=r["u"], act="move", pl="Jasin")]),
    ("gold_prasad.jsonl", M(r="mv", s=[4816], to="Muar"),
     lambda r: [to_ord(r, to=r["u"], act="withdraw", pl="Muar"),
                to_ord(r, to="The Line of Communication Area troops", act="withdraw", pl="Malacca area")]),
    ("gold_prasad.jsonl", M(r="pos", s=[4755], u="A and CG Companies of 2/9 Jat"),
     lambda r: [to_ord(r, to=r["u"], act="hold", pl=r["pl"], why="'were to be' (plan of defence) is ord (v0.2 §4)")]),
    ("gold_kirby.jsonl", M(r="mv", s=[5003, 5004], kind="landing"),
     lambda r: [to_ord(r, to=r["u"], act="move", pl="near Port Swettenham", extra={"raw": "roth"},
                       why="'was ordered to land' is ord (v0.2 §4); to land on the afternoon of the 10th")]),
    # 1d. "was sent" narrated as done -> mv
    ("gold_prasad.jsonl", M(r="pos", s=[4578, 4579], pl="Malacca-Jasin area"),
     lambda r: [{**{k: v for k, v in r.items() if k not in ("pl", "rel", "note")}, "r": "mv",
                 "to": "the Malacca—Jasin area", "kind": "redeploy", "note": note(r, "'was sent' narrated as done is mv (v0.2 §4)")}]),
    # 2. adjudicated gold errors
    ("gold_prasad.jsonl", M(r="ord", s=[4753], to=""), lambda r: []),
    ("gold_prasad.jsonl", M(r="oob", s=[4754], par="Klang"),
     lambda r: [{"r": "ord", "src": "prasad", "s": [4753, 4754], "to": u, "act": "hold", "pl": "Klang bridge",
                 "until": "11 January", "b": "stated", "c": "h",
                 "note": f"{MARK}: adjudication fix (was oob par 'Klang'); one ord per assigned unit; s4703 says 10 January"}
                for u in ["2/9 Jat", "3 Negri Sembilan Battalion", "73 Field Battery", "one company of 2 Selangor"]]),
    ("gold_jm54.jsonl", M(r="ud", s=[948], strw="2 Infantry Companies"), lambda r: []),
    ("gold_jm54.jsonl", M(r="dem", s=[832], eff="captured_intact"),
     lambda r: [{"r": "pos", "src": "jm54", "s": [831, 832], "d": r["d"], "t": "1330", "u": "the tank company", "sd": "J",
                 "pl": "the bridge at the SLIM RIVER", "rel": "at", "b": "stated", "c": "h",
                 "note": f"{MARK}: adjudication fix (was dem captured_intact); 'secured', bridge condition not stated"}]),
    ("gold_jm54.jsonl", M(r="eng", s=[881], id="j15", d="1942-01-03"),
     lambda r: [{**r, "d": "1941-12-31", "note": note(r, "adjudication fix: night assault on the 31st; annihilated on 3 January")}]),
    ("gold_prasad.jsonl", M(r="cmd", s=[4843], who="Major-General Key"),
     lambda r: [{"r": "cmd", "src": "prasad", "s": [4843, 4844], "d": "1942-01-15", "u": "the 11th Indian Division", "sd": "C",
                 "who": "Major-General Key", "ev": "assumed", "b": "stated", "c": "h",
                 "note": f"{MARK}: adjudication fix; 'took over the command' 15 Jan (s4844), named as replacement on 14 Jan (s4843)"},
                {"r": "cmd", "src": "prasad", "s": [4843], "d": "1942-01-14", "u": "the llth Indian Division", "sd": "C",
                 "who": "Major-General Paris", "ev": "relieved", "ocr": 1, "raw": "llth", "b": "stated", "c": "h",
                 "note": f"{MARK}: 'was replaced by Major-General Key'"}]),
]

# 1b. arrivals on an mv that keeps its origin or route: add the pos.
ADD = {
    "gold_kirby.jsonl": [
        add("kirby1", [4879, 4880], r="pos", d="1942-01-08", t="about 3 a.m.", u="the survivors of 28th Brigade", sd="C",
            pl="Tanjong Malim", rel="at"),
    ],
    "gold_prasad.jsonl": [
        add("prasad", [4734, 4738], r="pos", d="1942-01-11", t="early morning", u="The major party", pu="2/2 Gurkha Rifles", sd="C",
            pl="Tampin area", rel="in_area"),
        add("prasad", [4746, 4748], r="pos", d="1942-01-10", t="about 2300 hours", u="The British Battalion", sd="C",
            pl="Kuala Lumpur", rel="at"),
        add("prasad", [4782], r="pos", d="1942-01-11", t="about 0200 hours", u="Some parties", pu="3 Cavalry and 2/9 Jat", sd="C",
            pl="Batu Tiga", rel="at"),
    ],
    "gold_jm54.jsonl": [
        add("jm54", [809], r="pos", d="1942-01-04", t="1900", u="The Ando Unit", sd="J", pl="SUNGKEI", rel="at"),
        add("jm54", [845, 847], r="pos", d="1942-01-11", t="1500", u="the Ichikawa Detachment", sd="J", pl="RAWANG", rel="at"),
        add("jm54", [863], r="pos", u="The KOKUSHI Detachment", sd="J", pl="SELANGOR", rel="at"),
        add("jm54", [863, 865], r="pos", d="1942-01-09", u="the heavy weapon unit", pu="The KOKUSHI Detachment", sd="J",
            pl="SELANGOR", rel="at"),
        add("jm54", [1068], r="pos", d="1942-01-12", t="afternoon", u="the Army Headquarter", sd="J", pl="KUALA-LUMPUR", rel="at"),
        add("jm54", [969, 970], r="pos", d="1942-01-13", u="the 1st Battalion", pu="the KOKUSHI Pursuit Unit", sd="J",
            pl="PORT DICKSON", rel="at"),
        add("jm54", [969, 970], r="pos", d="1942-01-13", u="the main body", pu="the KOKUSHI Pursuit Unit", sd="J",
            pl="PORT DICKSON", rel="at"),
    ],
}


def apply(name, recs):
    out, fired = [], 0
    for r in recs:
        for f, m, fn in RULES:
            if f == name and hit(r, m):
                out += fn(r)
                fired += 1
                break
        else:
            out.append(r)
    added = 0
    for a in ADD.get(name, []):
        if not any(same(a, r) for r in out):
            out.append(dict(a))
            added += 1
    return out, fired, added


def dedupe(recs):
    out = []
    for r in recs:
        if not any(same(r, o) for o in out):
            out.append(r)
    return out


def main():
    sents = check.load_sents(HERE / "seg")
    for name in sorted(p.name for p in HERE.glob("gold_*.jsonl")):
        path = HERE / name
        recs = [json.loads(line) for line in path.open() if line.strip()]
        n0 = len(recs)
        recs, fired, added = apply(name, recs)
        recs = dedupe([key_order(set_dq(r, sents)) for r in recs])
        with path.open("w") as f:
            for r in recs:
                f.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
        print(f"{name}: {n0} -> {len(recs)} records ({fired} rules fired, {added} added this run)")
    cov_path = HERE / "coverage.json"
    txt = cov_path.read_text()
    cov = json.loads(txt)
    if cov.get("version") != VERSION:
        old = json.dumps(cov["version"], ensure_ascii=False)
        cov_path.write_text(txt.replace(f'"version": {old}', f'"version": {json.dumps(VERSION, ensure_ascii=False)}'))
        print("coverage.json version ->", VERSION)


if __name__ == "__main__":
    main()
