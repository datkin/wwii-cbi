#!/usr/bin/env python3
"""Mechanical validation of extraction records (gold or model output), schema v0.2.

v0.1 (2026-12-18, JM-54 gold): oob rel `same_as`; ord act `occupy`, `relieve`, `repair`, `support`.
v0.2 (2026-12-18, round 2; see extract/INSTRUCTIONS_v0.2.md):
  * dq gains `ocr` (day written in a cited sentence but OCR-garbled); dq needs d.
  * item gains `gun` (artillery piece of unstated type, "cannon"), `rifle`, `rolling_stock`;
    ord act gains `reinforce`.
  * x kind is a closed list (X_KIND).
  * eng needs at least one of att / def (a fight may name only one side).
  * oob rel `composed_of` and `reinforced_by` are deprecated (always write member part_of formation,
    reinforcement attached to formation): still legal, but warned.
  * soft checks: date wording vs dq (day_status), `e` pointing to an eng id not in the file,
    eng ids repeated in a file.

Checks: JSON parses; `r` is a known record type; required keys present; no
unknown keys; closed-list values legal; dates ISO 1941-09..1942-03 (planning orders from Sep 1941; post-surrender reports to Mar 1942); cited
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
from collections import Counter
from pathlib import Path

COMMON = {"r", "src", "s", "d", "dq", "t", "b", "c", "note", "ocr", "raw", "x_drop", "x_inf"}   # x_drop / x_inf: corrective records in extract/runs/supp-fix/ (x_drop = mark the superseded line bad; x_inf = what was inferred from context)
TYPES = {
    "ud":   ({"u"}, {"u", "pu", "sd", "men", "off", "ors", "all", "fmen", "guns", "tanks", "pct", "nq", "strw", "post", "mis", "loc", "cond"}),
    "pos":  ({"u"}, {"u", "pu", "sd", "pl", "rel", "dist", "grid", "post"}),
    "eng":  (set(), {"id", "att", "def", "pl", "rel", "grid", "out", "tac", "t_end"}),  # + att or def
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
    "dq": {"ctx", "ocr"},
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
    "item": {"tank", "armoured_car", "carrier", "vehicle", "gun", "gun_field", "gun_at", "gun_aa", "howitzer",
             "mortar", "mmg", "rifle", "weapon", "aircraft", "boat", "rolling_stock", "stores"},
    "how": {"destroyed", "disabled", "damaged", "knocked_out", "captured", "abandoned", "lost", "overrun",
            "destroyed_own"},
    "mode": {"foot", "mt", "rail", "sea", "boat", "bicycle", "swim", "tank"},
    "kind": None,  # free for x; checked below for mv
    "obj": {"bridge", "railway_bridge", "road", "culvert", "airfield", "stores", "petrol", "installation", "ferry"},
    "eff": None,   # differs by type, checked below
    "act": {"hold", "deny", "delay", "withdraw", "move", "attack", "counterattack", "pursue", "follow", "demolish",
            "block", "ambush", "form", "rest", "occupy", "relieve", "repair", "support", "reinforce"},
    "ev": {"assumed", "relieved", "killed", "wounded", "captured"},
}
X_KIND = {"naval", "obstacle", "comms", "intel", "supply", "command", "method", "stats", "status", "other"}
DEPRECATED_REL = {"composed_of": "write each member as u part_of the formation",
                  "reinforced_by": "write the reinforcing unit as u attached to the formation"}
MV_KIND = {"advance", "withdraw", "redeploy", "reinforce", "landing", "pursue", "counterattack"}
DEM_EFF = {"blown", "failed", "partial", "prepared", "intact", "repaired", "captured_intact"}
AIR_EFF = {"casualties", "damage", "morale", "delay", "destroyed", "none_stated"}
NAME_KEYS = ("u", "pl", "fr", "to")


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


# ---------------------------------------------------------------- dates in the text

MONTHS = r"(?:September|Sept?\.?|October|Oct\.?|November|Nov\.?|December|Dec\.?|January|Jan\.?|February|Feb\.?|March|Mar\.?)"
_ORD_WORDS = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth",
              "eleventh", "twelfth", "thirteenth", "fourteenth", "fifteenth", "sixteenth", "seventeenth",
              "eighteenth", "nineteenth", "twentieth"]
ORD_WORD = {i + 1: w for i, w in enumerate(_ORD_WORDS)}
ORD_WORD.update({20 + i: f"twenty[- ]{w}" for i, w in enumerate(_ORD_WORDS[:9], 1)})
ORD_WORD.update({30: "thirtieth", 31: "thirty[- ]first"})
# OCR misreadings of day digits seen in the Kirby / Prasad / Percival OCR: Ist, roth, loth, gth, rath, nth, 2oth, aist
_OCR_DIGIT = {"l": "1", "I": "1", "i": "1", "|": "1", "!": "1", "t": "1", "r": "1", "o": "0", "O": "0", "s": "5",
              "S": "5", "b": "8", "q": "9", "g": "94", "z": "12", "Z": "12", "a": "2"}
# A day token followed by one of these words is a unit number ("11th Division", "45th Indian Brigade",
# "2nd Loyals"), not a day. Any other following word, including a place ("the 15th Gemas was bombed"), is a day.
UNIT_WORDS = (r"Div|Indi|Brig|Austral|Air\b|Inf|Escort|Arm(?:y|ies)|Bat|Guard|Indep|Cav|Destroy|Field|Regt|Regim|"
              r"Eng(?:r|ineer)|Tank|Brit|Seaplane|Loyal|Echelon|Compan|Coy|Railway|Anti|Heavy|Light|SubDiv|Base\b|"
              r"Cruiser|Jat|Navy|Malay|Argyll|A\.?I\.?F|Garhwal|Gurkha|Punjab|Sikh|Dogra|Hyderabad|Frontier|Rajput|"
              r"Norfolk|Suffolk|Cambridge|Manchester|Gordon|East Surrey|Leicester|Corps|Squadron|Mountain|Fortress|"
              r"Pioneer|Bahawalpur|Mysore|Fighter|Bomb|Flotilla|Fleet|Group|Wing|Imperial|Royal|Pursuit|Motor|"
              r"Machine|Medium|Recon|Transport|Signal|Sapper|Volunteer|Hussar|Lancer|Highland|Fusilier|Sentai|Sqn|Bn\b|Bde\b")
_NOT_UNIT = rf"(?!\s*(?:{UNIT_WORDS}))"  # next word is not a unit word
_NOT_DAY_WORDS = {"and"}  # English words that pass the suffix test ('a' + 'nd' = 2nd)
_DAY_SUFFIX = {1: "st", 21: "st", 31: "st", 2: "nd", 22: "nd", 3: "rd", 23: "rd"}


def _ocr_days(tok: str) -> set[int]:
    """Days a garbled day token could stand for ('rath' -> {12}, 'gth' -> {4, 9}, 'nth' -> {11})."""
    outs = [""]
    for ch in tok:
        if ch.isdigit():
            alts = ch
        elif ch == "n":
            alts = None
        else:
            alts = _OCR_DIGIT.get(ch)
            if alts is None:
                return set()
        outs = [o + "11" for o in outs] if alts is None else [o + a for o in outs for a in alts]
    return {int(o) for o in outs if o and 1 <= int(o) <= 31}


def day_status(d: str, text: str) -> str:
    """How the day of ISO date `d` is written in `text`: 'stated' (legible), 'ocr' (only as a garbled
    token such as 'roth' or 'gth'), or 'absent'. Unit numbers ('11th Division', '5/14th Punjab') do not
    count; a day needs an ordinal suffix, a month name next to it, or a night form ('4th/5th', '9/10')."""
    day = int(d[8:10])
    pats = [rf"(?<![\d/.])(?<!\d ){day}(?:st|nd|rd|th|d)\b{_NOT_UNIT}", rf"(?<![\d/.])(?<!\d ){day}\s+{MONTHS}",
            rf"{MONTHS}\s+{day}(?!\d)", rf"(?<![\d/]){day}(?:st|nd|rd|th)?/\d{{1,2}}(?:st|nd|rd|th)?\b{_NOT_UNIT}",
            rf"(?<![\d/])\d{{1,2}}(?:st|nd|rd|th)?/{day}(?:st|nd|rd|th)?\b{_NOT_UNIT}",
            rf"\b{ORD_WORD[day]}\b"]
    if any(re.search(p, text, re.I if p.startswith(r"\b") else 0) for p in pats):
        return "stated"
    for m in re.finditer(r"(?<!\w)([0-9A-Za-z|!]{1,2})(st|nd|rd|th)\b", text):
        tok = m.group(1)
        if tok.isdigit():
            continue
        # the suffix must agree with the day ('aist' = 21st, 'roth' = 10th), so words such as 'lost'
        # ('lo' + 'st' would be 10 with the wrong suffix) and 'last' are not read as days
        if _DAY_SUFFIX.get(day, "th") != m.group(2).lower() or (tok + m.group(2)).lower() in _NOT_DAY_WORDS:
            continue
        if day in _ocr_days(tok) and re.match(_NOT_UNIT, text[m.end():]):
            return "ocr"
    # a day split by OCR spacing: '1 5 January', '1 5th'
    for m in re.finditer(rf"(?<![\d/.])(\d) (\d)(?:(st|nd|rd|th)\b{_NOT_UNIT}|\s+{MONTHS})", text):
        if int(m.group(1) + m.group(2)) == day:
            return "ocr"
    return "absent"


def date_warning(r: dict, text: str) -> str | None:
    """Soft check of dq against the cited text (v0.2 rule 7)."""
    if "d" not in r:
        return None
    st = day_status(r["d"], text)
    want = {"stated": None, "ocr": "ocr", "absent": "ctx"}[st]
    if r.get("dq") != want:
        return (f"dq={r.get('dq')!r} but the day of {r['d']} is {st} in the cited sentences "
                f"(expected {'no dq' if want is None else 'dq=' + repr(want)})")
    return None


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
        if typ == "eng" and not (r.get("att") or r.get("def")):
            print(f"ERR {where} eng needs att or def")
            errs += 1
        if typ == "x" and r.get("kind") not in X_KIND:
            print(f"ERR {where} x kind={r.get('kind')!r} not in {sorted(X_KIND)}")
            errs += 1
        if typ == "oob" and r.get("rel") in DEPRECATED_REL:
            print(f"WARN {where} oob rel={r['rel']!r} is deprecated in v0.2: {DEPRECATED_REL[r['rel']]}")
            warns += 1
        if "dq" in r and "d" not in r:
            print(f"ERR {where} dq without d")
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
        if "d" in r and not re.fullmatch(r"194(1-(09|1[012])|2-0[123])-\d\d", str(r["d"])):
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
        dw = date_warning(r, " ".join(src[x] for x in cited))
        if dw:
            print(f"WARN {where} {dw}")
            warns += 1
    eng_ids = Counter(r.get("id") for r in recs if r.get("r") == "eng" and r.get("id"))
    for k, v in eng_ids.items():
        if v > 1:
            print(f"WARN {path.name} eng id {k!r} used {v} times (ids must be unique in the file)")
            warns += 1
    for i, r in enumerate(recs):
        if r.get("e") and r["e"] not in eng_ids:
            print(f"WARN {path.name} record {i + 1}: e={r['e']!r} names no eng id in the file")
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
