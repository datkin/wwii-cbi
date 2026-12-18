#!/usr/bin/env python3
"""Mechanical validation of extraction records (gold or model output), schema v0.1.

v0.1 (2026-12-18, JM-54 gold): oob rel `same_as`; ord act `occupy`, `relieve`, `repair`, `support`.

Checks: JSON parses; `r` is a known record type; required keys present; no
unknown keys; closed-list values legal; dates ISO 1941-12..1942-02; cited
sentences exist in the segmentation for that source; and (soft) that every
unit / place string appears in the text of the cited sentences, which catches
wrong sentence numbers and paraphrased names.

Usage:
  check.py RECORDS.jsonl [...] --seg extract/pilot/seg [--normalize]
The seg dir must hold <prefix>.sents.jsonl files; each is indexed by its `src`
via the chunks file. --normalize rewrites the files in compact key order.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

COMMON = {"r", "src", "s", "d", "dq", "t", "b", "c", "note", "ocr", "raw"}
TYPES = {
    "ud":   ({"u"}, {"u", "pu", "sd", "men", "off", "ors", "all", "fmen", "guns", "tanks", "pct", "nq", "strw", "post", "mis", "loc", "cond"}),
    "pos":  ({"u"}, {"u", "pu", "sd", "pl", "rel", "dist", "grid", "post"}),
    "eng":  ({"att", "def"}, {"id", "att", "def", "pl", "rel", "grid", "out", "tac", "t_end"}),
    "loss": ({"u", "cat"}, {"e", "u", "pu", "sd", "cat", "n", "off", "ors", "of", "nq"}),
    "eq":   ({"item"}, {"e", "u", "pu", "sd", "item", "n", "nq", "how", "by"}),
    "mv":   ({"u"}, {"u", "pu", "sd", "fr", "to", "via", "mode", "kind", "dist", "arr", "post"}),
    "dem":  ({"obj"}, {"obj", "pl", "by", "sd", "eff"}),
    "air":  ({"sd"}, {"sd", "tgt", "pl", "ac", "typ", "eff", "lost", "kill"}),
    "ord":  ({"act"}, {"by", "to", "act", "pl", "via", "until"}),
    "oob":  ({"u", "rel"}, {"u", "pu", "sd", "par", "rel"}),
    "cmd":  ({"u", "who"}, {"u", "sd", "who", "ev"}),
    "x":    ({"kind"}, {"kind", "u", "sd", "pl", "txt"}),
}
CLOSED = {
    "b": {"stated", "approx", "estimated", "claimed", "reported", "quoted"},
    "c": {"h", "m", "l"},
    "dq": {"ctx"},
    "sd": {"J", "C"},
    "post": {"defend", "outpost", "delay", "rearguard", "reserve", "rest", "harbour", "move", "withdraw",
             "attack", "counterattack", "pursue", "ambush", "garrison", "cover"},
    "rel": {"at", "near", "astride", "toward", "between", "north_of", "south_of", "east_of", "west_of",
            "ahead_of", "behind", "along", "in_area",
            # oob relations
            "part_of", "composed_of", "under_command", "attached", "support", "reinforced_by", "detached",
            "amalgamated", "formed", "passed_through", "same_as"},
    "out": {"held", "checked", "halted", "withdrew", "broke_contact", "overrun", "dispersed", "surrounded",
            "surrendered", "att_withdrew", "att_ambushed", "unclear"},
    "tac": {"tank", "inf_follow", "env", "infil", "frontal", "night", "mine", "roadblock", "demo", "demo_fail",
            "ambush", "surprise", "air", "arty", "mortar", "at", "counterattack", "river", "seaborne", "bicycle",
            "close", "comms_fail", "pursuit"},
    "cat": {"killed", "wounded", "missing", "captured", "killed_or_captured", "casualties", "dead_or_ineffective",
            "drowned", "destroyed", "dispersed", "survivors", "unwounded"},
    "nq": {"exact", "approx", "at_least", "at_most", "many", "few", "some", "most", "all", "several_hundred"},
    "of": {"men", "percent", "companies"},
    "item": {"tank", "armoured_car", "carrier", "vehicle", "gun_field", "gun_at", "gun_aa", "howitzer", "mortar",
             "mmg", "weapon", "aircraft", "boat", "stores"},
    "how": {"destroyed", "disabled", "damaged", "knocked_out", "captured", "abandoned", "lost", "overrun",
            "destroyed_own"},
    "mode": {"foot", "mt", "rail", "sea", "boat", "bicycle", "swim", "tank"},
    "kind": None,  # free for x; checked below for mv
    "obj": {"bridge", "railway_bridge", "road", "culvert", "airfield", "stores", "petrol", "installation", "ferry"},
    "eff": None,   # differs by type, checked below
    "act": {"hold", "deny", "delay", "withdraw", "move", "attack", "counterattack", "pursue", "follow", "demolish",
            "block", "ambush", "form", "rest", "occupy", "relieve", "repair", "support"},
    "ev": {"assumed", "relieved", "killed", "wounded", "captured"},
}
MV_KIND = {"advance", "withdraw", "redeploy", "reinforce", "landing", "pursue", "counterattack"}
DEM_EFF = {"blown", "failed", "partial", "prepared", "intact", "repaired", "captured_intact"}
AIR_EFF = {"casualties", "damage", "morale", "delay", "destroyed", "none_stated"}
NAME_KEYS = ("u", "pl", "fr", "to")


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def load_sents(seg: Path) -> dict[str, dict[int, str]]:
    out: dict[str, dict[int, str]] = {}
    for sf in seg.glob("*.sents.jsonl"):
        cf = Path(str(sf).replace(".sents.jsonl", ".chunks.jsonl"))
        src = json.loads(cf.open().readline())["src"] if cf.exists() else sf.stem.split("_")[0]
        d = out.setdefault(src, {})
        for line in sf.open():
            r = json.loads(line)
            d[r["n"]] = r["t"]
    return out


def check(path: Path, sents: dict, normalize: bool) -> tuple[int, int, int]:
    errs = warns = n = 0
    recs = []
    for i, line in enumerate(path.open(), 1):
        if not line.strip():
            continue
        n += 1
        where = f"{path.name}:{i}"
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            print(f"ERR {where} json: {e}")
            errs += 1
            continue
        recs.append(r)
        typ = r.get("r")
        if typ not in TYPES:
            print(f"ERR {where} unknown type {typ!r}")
            errs += 1
            continue
        req, allowed = TYPES[typ]
        for k in req | {"src", "s", "b", "c"}:
            if k not in r:
                print(f"ERR {where} {typ} missing {k}")
                errs += 1
        for k in r:
            if k not in allowed | COMMON:
                print(f"ERR {where} {typ} unknown key {k}")
                errs += 1
        for k, legal in CLOSED.items():
            if legal is None or k not in r:
                continue
            vals = r[k] if isinstance(r[k], list) else [r[k]]
            for v in vals:
                if v not in legal:
                    print(f"ERR {where} {k}={v!r} not in closed list")
                    errs += 1
        if typ == "mv" and r.get("kind") and r["kind"] not in MV_KIND:
            print(f"ERR {where} mv kind={r['kind']!r}")
            errs += 1
        if typ == "dem" and r.get("eff") and r["eff"] not in DEM_EFF:
            print(f"ERR {where} dem eff={r['eff']!r}")
            errs += 1
        if typ == "air" and r.get("eff") and r["eff"] not in AIR_EFF:
            print(f"ERR {where} air eff={r['eff']!r}")
            errs += 1
        if "d" in r and not re.fullmatch(r"194(1-12|2-0[12])-\d\d", str(r["d"])):
            print(f"ERR {where} bad date {r['d']!r}")
            errs += 1
        src = sents.get(r.get("src"), {})
        cited = r.get("s", [])
        if not isinstance(cited, list) or not cited:
            print(f"ERR {where} s must be a non-empty list")
            errs += 1
            continue
        missing = [x for x in cited if x not in src]
        if missing:
            print(f"ERR {where} cited sentences not in segmentation: {missing}")
            errs += 1
            continue
        text = norm(" ".join(src[x] for x in cited))
        names = [r[k] for k in NAME_KEYS if isinstance(r.get(k), str) and r[k]]
        names += [x for k in ("att", "def") for x in r.get(k, []) if x]
        for nm in names:
            if norm(nm) and norm(nm) not in text:
                print(f"WARN {where} {nm!r} not found verbatim in cited sentences {cited}")
                warns += 1
    if normalize and not errs:
        order = ["r", "src", "s", "id", "e", "d", "dq", "t", "t_end"]
        with path.open("w") as f:
            for r in recs:
                keys = [k for k in order if k in r] + [k for k in r if k not in order and k not in ("b", "c", "note")] \
                    + [k for k in ("b", "c", "note") if k in r]
                f.write(json.dumps({k: r[k] for k in keys}, ensure_ascii=False, separators=(",", ":")) + "\n")
    return n, errs, warns


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--seg", type=Path, default=Path(__file__).parent / "pilot" / "seg")
    ap.add_argument("--normalize", action="store_true")
    a = ap.parse_args(argv)
    sents = load_sents(a.seg)
    tot = [0, 0, 0]
    for p in a.files:
        n, e, w = check(p, sents, a.normalize)
        print(f"{p.name}: {n} records, {e} errors, {w} warnings")
        tot = [x + y for x, y in zip(tot, (n, e, w))]
    print(f"TOTAL {tot[0]} records, {tot[1]} errors, {tot[2]} warnings")
    sys.exit(1 if tot[1] else 0)


if __name__ == "__main__":
    main()
