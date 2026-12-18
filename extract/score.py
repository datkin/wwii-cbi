#!/usr/bin/env python3
"""Score extractor output against the hand-made gold set (schema v0.1).

Usage:
  score.py extract/runs/<run> [--gold extract/pilot] [--seg extract/pilot/seg]
                               [--coverage extract/pilot/coverage.json]

Inputs
  <run>/<slice>.jsonl   one file per slice named in coverage.json "slices"
                        (kirby1, prasad, perc, wig11, jm54_a, jm54_bc).
  gold_{kirby,prasad,percival,wigmore,jm54,jm54_totals}.jsonl in --gold. A gold
  record belongs to the slice that contains its LAST cited sentence; gold outside
  every slice is ignored (so gold_jm54_totals only counts where a slice covers it).

Matching (per source id, bipartite, Hungarian on a pair score). A predicted record
and a gold record are compatible only if
  * same record type `r`;
  * cited sentences overlap or lie within +-2 sentences (min |a-b| <= 2);
  * date `d` equal, or missing on one side (or one day apart when the two share a
    cited sentence: order date vs execution date);
  * names agree: if the pair has a comparable unit field (both sides non-empty:
    u, or att/def for eng, to/by for ord, ...), one of them has fuzzy similarity
    >= NAME_GATE; generic actors ("the enemy", "Japanese", "our forces") are
    wildcards. With no comparable unit field, a comparable place field (pl, fr,
    to, loc) must agree in the same way.
Names are normalised before comparison: case, punctuation, transcriber markers,
ordinal suffixes (11th -> 11), OCR digit/letter confusions inside numeric tokens
(llth -> 11, 2/tst -> 2 1, gth -> 9 or 4), plural -s.
Among compatible pairs the assignment maximises a score built from sentence
overlap, name similarity, identity-bearing closed fields (cat, item, act, ...),
number agreement and date agreement.

Coverage. Precision counts only predictions whose last cited sentence is in a span
where the gold is complete (coverage.json "complete"). Recall is reported on all
gold of the slices that have a prediction file, and also on gold in complete spans.

Leakage: the worked examples in INSTRUCTIONS_v0.md (round 1) are gold records. Headline scores drop
gold records and predictions citing any example sentence of the --instructions file; scores with them
are kept under "with_leaked". INSTRUCTIONS_v0.2.md examples come from outside the gold slices, so for
round 2 (--instructions extract/INSTRUCTIONS_v0.2.md) nothing should be excluded.

Outputs (in the run directory)
  score.md             Markdown report
  score.json           JSON summary
  unmatched_pred.jsonl unmatched predictions inside complete spans, with cited text
  missed_gold.jsonl    unmatched gold records, with cited text and nearby predictions
"""
from __future__ import annotations

import argparse
import contextlib
import difflib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402

GOLD_FILES = ["kirby", "prasad", "percival", "wigmore", "jm54", "jm54_totals"]
SENT_TOL = 2
NAME_GATE = 0.35
NAME_FUZZY = 0.6

UNIT_KEYS = {"ud": ["u"], "pos": ["u"], "loss": ["u"], "eq": ["u"], "mv": ["u"], "oob": ["u", "par"],
             "cmd": ["u", "who"], "x": [], "eng": ["att", "def"], "ord": ["to", "by"], "dem": ["by"],
             "air": ["tgt"]}
PLACE_KEYS = {"pos": ["pl"], "eng": ["pl"], "mv": ["to", "fr"], "dem": ["pl"], "ord": ["pl"], "air": ["pl"],
              "ud": ["loc"]}  # x: no name gate; its u/pl are incidental, txt similarity goes into the score
# closed fields that distinguish two records of the same type in the same sentence
IDENT_CLOSED = ["cat", "item", "obj", "act", "rel", "kind", "how", "sd", "eff", "ev"]

CLOSED_FIELDS = ["sd", "b", "c", "dq", "post", "rel", "out", "tac", "cat", "nq", "of", "item", "how", "mode",
                 "kind", "obj", "eff", "act", "ev", "ocr"]
NUM_FIELDS = ["men", "off", "ors", "all", "fmen", "guns", "tanks", "pct", "n", "ac", "lost"]
NAME_FIELDS = ["u", "pu", "pl", "fr", "to", "via", "loc", "by", "who", "par", "tgt", "att", "def", "grid", "dist",
               "strw", "t", "t_end", "arr", "until"]

GENERIC = {"", "i", "we", "enemy", "the enemy", "japanese", "the japanese", "our", "our forces", "our force", "we", "they",
           "japs", "enemy forces", "enemy force", "british", "the british"}
STOP = {"the", "a", "an", "of", "and", "his", "their", "its", "at", "on", "in", "to"}
MARKERS = re.compile(r"\[(?:sic\??|\?|illeg|hw:[^\]]*|struck:[^\]]*)\]|\(TN-\??\)", re.I)
OCR_MAP = str.maketrans({"l": "1", "i": "1", "|": "1", "!": "1", "t": "1", "o": "0", "s": "5", "z": "2", "b": "8"})
CONFUSABLE = set("0123456789li|!tosgzb")


# ---------------------------------------------------------------- names

def _num_token(tok: str) -> list[str]:
    """Normalise one lower-case token; return variants (g is 9 or 4 in this OCR)."""
    m = re.fullmatch(r"(.+?)(st|nd|rd|th|d)", tok)
    core = tok
    if m and any(ch.isdigit() for ch in m.group(1)) and set(m.group(1)) <= CONFUSABLE:
        core = m.group(1)
    elif m and m.group(2) != "d" and len(m.group(1)) <= 2 and set(m.group(1)) <= set("li|!tgs"):
        core = m.group(1)  # llth, tst, gist, gth: an ordinal with every digit misread
    elif not (any(ch.isdigit() for ch in tok) and set(tok) <= CONFUSABLE):
        return [tok[:-1] if len(tok) > 3 and tok.endswith("s") and not tok.endswith("ss") else tok]
    if core.isdigit():
        return [core]
    if not set(core) <= CONFUSABLE:
        return [tok]
    base = core.translate(OCR_MAP)
    return sorted({base.replace("g", "9"), base.replace("g", "4")})


def name_variants(s) -> list[tuple[str, ...]]:
    if isinstance(s, list):
        s = " ; ".join(str(x) for x in s)
    s = MARKERS.sub(" ", str(s or "")).lower().replace("&", " and ")
    toks = [t for t in re.split(r"[^0-9a-z|!]+", s) if t and t not in STOP]
    out: list[list[str]] = [[]]
    for t in toks:
        vs = _num_token(t)
        out = [o + [v] for o in out for v in vs][:8]
    return [tuple(o) for o in out]


def is_generic(s) -> bool:
    if isinstance(s, list):
        return all(is_generic(x) for x in s) if s else True
    return re.sub(r"[^a-z ]+", "", str(s or "").lower()).strip() in GENERIC


def name_sim(a, b) -> float:
    best = 0.0
    for ta in name_variants(a):
        for tb in name_variants(b):
            if ta == tb:
                return 1.0
            A, B = set(ta), set(tb)
            if not A or not B:
                continue
            inter = len(A & B)
            setsim = 0.5 * (inter / min(len(A), len(B)) + inter / len(A | B))
            seq = difflib.SequenceMatcher(None, " ".join(ta), " ".join(tb)).ratio()
            na, nb = {t for t in A if t.isdigit()}, {t for t in B if t.isdigit()}
            pen = 0.5 if na and nb and not na & nb else 1.0  # 2/10 Baluch vs 3/17 Dogras
            best = max(best, pen * setsim, pen * seq)
    return best


def name_equal(a, b) -> bool:
    return bool(set(name_variants(a)) & set(name_variants(b)))


# ---------------------------------------------------------------- numbers

def _nums(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return [float(v)]
    if isinstance(v, list) and v and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v):
        return [float(x) for x in v]
    return None


def num_outcome(p, g) -> str:
    if g is None and p is None:
        return "none"
    if g is None:
        return "extra"
    if p is None:
        return "missing"
    pn, gn = _nums(p), _nums(g)
    if pn is None or gn is None:
        return "exact" if p == g else "wrong"
    if pn == gn:
        return "exact"
    if len(pn) == 1 and len(gn) == 2 and gn[0] <= pn[0] <= gn[1]:
        return "within10"
    if len(pn) == len(gn) and all(abs(x - y) <= 0.1 * abs(y) for x, y in zip(pn, gn)):
        return "within10"
    return "wrong"


# ---------------------------------------------------------------- loading

def load_coverage(path: Path) -> dict:
    cov = json.loads(path.read_text())
    cov["_complete"] = {src: [tuple(x["span"]) for x in spans] for src, spans in cov["complete"].items()}
    return cov


def slice_of(cov: dict, src: str, s: list[int]) -> str | None:
    last = s[-1] if s else None
    for name, sl in cov["slices"].items():
        if sl["src"] == src and last is not None and any(lo <= last <= hi for lo, hi in sl["ranges"]):
            return name
    return None


def in_complete(cov: dict, src: str, s: list[int]) -> bool:
    if not s:
        return False
    last = s[-1]
    return any(lo <= last <= hi for lo, hi in cov["_complete"].get(src, []))


def _read_jsonl(path: Path) -> tuple[list[dict], int]:
    recs, bad = [], 0
    for line in path.open():
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            bad += 1
            continue
        if not isinstance(r, dict) or not isinstance(r.get("s"), list) or not r.get("s") \
                or not all(isinstance(x, int) for x in r["s"]) or "r" not in r:
            bad += 1
            continue
        recs.append(r)
    return recs, bad


def _resolve_links(recs: list[dict]) -> None:
    """Give every record an _i (index) and loss/eq records an _eng (index of the eng they point to).
    eng ids are unique only within a chunk, so resolve to the nearest eng with that id."""
    engs = defaultdict(list)
    for i, r in enumerate(recs):
        r["_i"] = i
        if r.get("r") == "eng" and r.get("id"):
            engs[r["id"]].append(i)
    for i, r in enumerate(recs):
        if r.get("e") and engs.get(r["e"]):
            r["_eng"] = min(engs[r["e"]], key=lambda j: (abs(j - i), j > i))


def load_gold(gold_dir: Path, cov: dict) -> list[dict]:
    out = []
    for g in GOLD_FILES:
        p = gold_dir / f"gold_{g}.jsonl"
        if not p.exists():
            continue
        recs, _ = _read_jsonl(p)
        _resolve_links(recs)
        for r in recs:
            r["_file"] = g
            r["_slice"] = slice_of(cov, r["src"], r["s"])
            if r["_slice"]:
                out.append(r)
    for i, r in enumerate(out):
        r["_gid"] = i
    return out


def load_run(run: Path, cov: dict) -> tuple[list[dict], dict]:
    preds, info = [], {}
    for name, sl in cov["slices"].items():
        p = run / f"{name}.jsonl"
        if not p.exists():
            info[name] = {"present": False}
            continue
        recs, bad = _read_jsonl(p)
        _resolve_links(recs)
        for r in recs:
            r.setdefault("src", sl["src"])
            r["_file"] = name
        info[name] = {"present": True, "records": len(recs), "unparsable": bad}
        preds.extend(recs)
    for i, r in enumerate(preds):
        r["_pid"] = i
    return preds, info


def validate(run: Path, cov: dict, seg: Path) -> dict:
    sents = check.load_sents(seg)
    out = {}
    for name in cov["slices"]:
        p = run / f"{name}.jsonl"
        if not p.exists():
            continue
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            n, e, w = check.check(p, sents, False)
        kinds = Counter(re.sub(r"\S+:\d+ ", "", ln).split(" ")[0] + " " + _errkind(ln)
                        for ln in buf.getvalue().splitlines() if ln.startswith(("ERR", "WARN")))
        out[name] = {"records": n, "errors": e, "warnings": w, "kinds": dict(kinds.most_common(8))}
    return out


def _errkind(line: str) -> str:
    for pat, k in [("not found verbatim", "name-not-in-cited"), ("not in closed list", "closed-list"),
                   ("unknown key", "unknown-key"), ("missing", "missing-key"), ("not in segmentation", "bad-sentence"),
                   ("bad date", "bad-date"), ("json", "json"), ("unknown type", "unknown-type")]:
        if pat in line:
            return k
    return "other"


def leak_sentences(instructions: Path) -> dict[str, set[int]]:
    """Sentences cited by the worked examples in the instruction file (they come from the gold set)."""
    out: dict[str, set[int]] = defaultdict(set)
    if not instructions.exists():
        return out
    for line in instructions.read_text().splitlines():
        line = line.strip()
        if line.startswith('{"r"'):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            out[r.get("src")].update(r.get("s", []))
    return out


def drop_leaked(recs: list[dict], leak: dict[str, set[int]]) -> list[dict]:
    return [r for r in recs if not set(r["s"]) & leak.get(r.get("src"), set())]


# ---------------------------------------------------------------- matching

def sent_dist(a: list[int], b: list[int]) -> int:
    return min(abs(x - y) for x in a for y in b)


def _names(rec: dict, keys: list[str]):
    return [(k, rec.get(k)) for k in keys]


def comparable_names(p: dict, g: dict) -> list[tuple[str, float, bool]]:
    """(key, similarity, generic) for unit/place keys present on both sides.
    oob: also tried with the prediction's u and par swapped (X part_of Y = Y composed_of X; gold and
    model also disagree on the direction of reinforced_by); the better reading is used."""
    out = _comparable(p, g)
    if g["r"] == "oob" and p.get("par"):
        sw = _comparable({**p, "u": p.get("par"), "par": p.get("u")}, g)
        if sum(x[1] for x in sw) > sum(x[1] for x in out):
            return sw
    return out


INVERSE_REL = {"part_of": "composed_of", "composed_of": "part_of"}


def oob_reading(p: dict, g: dict) -> dict:
    """The prediction as compared with g: for oob, with u/par swapped (and part_of/composed_of
    inverted) when that reading matches g's names better."""
    if g["r"] != "oob" or not p.get("par"):
        return p
    sw = {**p, "u": p.get("par"), "par": p.get("u")}
    if sum(x[1] for x in _comparable(sw, g)) > sum(x[1] for x in _comparable(p, g)):
        sw["rel"] = INVERSE_REL.get(p.get("rel"), p.get("rel"))
        return sw
    return p


def _comparable(p: dict, g: dict) -> list[tuple[str, float, bool]]:
    out = []
    for k in UNIT_KEYS.get(g["r"], []) + PLACE_KEYS.get(g["r"], []):
        pv, gv = p.get(k), g.get(k)
        if pv in (None, "", []) or gv in (None, "", []):
            continue
        generic = k in ("u", "att", "def", "by", "to", "tgt") and (is_generic(pv) or is_generic(gv))
        out.append((k, name_sim(pv, gv), generic))
    return out


def date_ok(p: dict, g: dict) -> bool:
    """Equal, or missing on one side. One day apart is also accepted when the two records share a
    cited sentence: an order dated the day it was issued vs the day it was to be carried out, or a
    night 9/10 dated either day."""
    pd, gd = p.get("d"), g.get("d")
    if not pd or not gd or pd == gd:
        return True
    if set(p["s"]) & set(g["s"]):
        try:
            return abs((date.fromisoformat(pd) - date.fromisoformat(gd)).days) <= 1
        except (TypeError, ValueError):
            return False
    return False


def compatible(p: dict, g: dict) -> bool:
    if p.get("r") != g.get("r") or p.get("src") != g.get("src"):
        return False
    if sent_dist(p["s"], g["s"]) > SENT_TOL:
        return False
    if not date_ok(p, g):
        return False
    names = comparable_names(p, g)
    units = [x for x in names if x[0] in UNIT_KEYS.get(g["r"], [])]
    if units:  # the actor decides; the place only when no actor is comparable
        return any(sim >= NAME_GATE or gen for _, sim, gen in units)
    return not names or any(sim >= NAME_GATE for _, sim, _ in names)


def pair_score(p: dict, g: dict) -> float:
    sp, sg = set(p["s"]), set(g["s"])
    sc = 1.0 + len(sp & sg) / len(sp | sg) + (0.5 if sp & sg else 0.0) - 0.1 * sent_dist(p["s"], g["s"])
    names = comparable_names(p, g)
    if names:
        sc += sum(0.5 if gen and sim < NAME_GATE else sim for _, sim, gen in names) / len(names)
    idk = [k for k in IDENT_CLOSED if k in p and k in g]
    if idk:
        sc += 0.6 * sum(p[k] == g[k] for k in idk) / len(idk)
    nk = [k for k in NUM_FIELDS if k in p and k in g]
    if nk:
        sc += 0.5 * sum(num_outcome(p[k], g[k]) in ("exact", "within10") for k in nk) / len(nk)
    if p.get("d") and p.get("d") == g.get("d"):
        sc += 0.2
    if g["r"] == "x":
        sc += 0.5 * name_sim(p.get("txt", ""), g.get("txt", "")) + 0.3 * (p.get("kind") == g.get("kind"))
    return sc


def match(preds: list[dict], gold: list[dict]) -> dict[int, int]:
    """Return {pred _pid: gold _gid}."""
    pairs: dict[int, int] = {}
    by_src_p, by_src_g = defaultdict(list), defaultdict(list)
    for p in preds:
        by_src_p[p.get("src")].append(p)
    for g in gold:
        by_src_g[g["src"]].append(g)
    for src, ps in by_src_p.items():
        gs = by_src_g.get(src, [])
        if not gs:
            continue
        M = np.zeros((len(ps), len(gs)))
        for i, p in enumerate(ps):
            for j, g in enumerate(gs):
                if compatible(p, g):
                    M[i, j] = pair_score(p, g)
        rows, cols = linear_sum_assignment(-M)
        for i, j in zip(rows, cols):
            if M[i, j] > 0:
                pairs[ps[i]["_pid"]] = gs[j]["_gid"]
    return pairs


def match_any_type(preds: list[dict], gold: list[dict], pairs: dict[int, int]) -> dict[int, int]:
    """Second pass, diagnostic only: pair still-unmatched gold with still-unmatched predictions of a
    DIFFERENT type that share a cited sentence, agree on date, and share the actor if both name one
    (e.g. gold pos 'our army at KUALA LUMPUR' vs predicted mv 'our army to KUALA LUMPUR').
    Returns {gold _gid: pred _pid}. Not counted in P or R."""
    used_p, used_g = set(pairs), set(pairs.values())
    out = {}
    for g in gold:
        if g["_gid"] in used_g:
            continue
        best, bs = None, 0.0
        for p in preds:
            if p["_pid"] in used_p or p.get("src") != g["src"] or p.get("r") == g["r"]:
                continue
            if not set(p["s"]) & set(g["s"]) or not date_ok(p, g):
                continue
            gu = g.get("u") or g.get("to") or g.get("att")
            pu = p.get("u") or p.get("to") or p.get("att")
            sim = name_sim(pu, gu) if gu and pu else 0.5
            if gu and pu and sim < NAME_GATE and not (is_generic(gu) or is_generic(pu)):
                continue
            sc = sim + len(set(p["s"]) & set(g["s"])) / len(set(p["s"]) | set(g["s"]))
            if sc > bs:
                best, bs = p, sc
        if best is not None:
            out[g["_gid"]] = best["_pid"]
            used_p.add(best["_pid"])
    return out


# ---------------------------------------------------------------- field scoring

def field_scores(pairs: dict[int, int], preds: list[dict], gold: list[dict]) -> dict:
    P = {p["_pid"]: p for p in preds}
    G = {g["_gid"]: g for g in gold}
    closed = defaultdict(Counter)
    confusion = defaultdict(Counter)
    tac_j = []
    nums = defaultdict(Counter)
    names = defaultdict(Counter)
    other = defaultdict(Counter)
    s_j = []
    gold_eng_to_pred = {}
    pred_eng_gid = {}
    for pid, gid in pairs.items():
        p, g = P[pid], G[gid]
        if g["r"] == "eng":
            pred_eng_gid[(p["_file"], p["_i"])] = (g["_file"], g["_i"])
    for pid, gid in pairs.items():
        p, g = oob_reading(P[pid], G[gid]), G[gid]
        sp, sg = set(p["s"]), set(g["s"])
        s_j.append(len(sp & sg) / len(sp | sg))
        for k in CLOSED_FIELDS:
            if k == "kind" and g["r"] == "x":
                continue
            pv, gv = p.get(k), g.get(k)
            if pv is None and gv is None:
                continue
            if gv is None:
                closed[k]["extra"] += 1
                confusion[k][("-", _lbl(pv))] += 1
                continue
            if pv is None:
                closed[k]["missing"] += 1
                confusion[k][(_lbl(gv), "-")] += 1
                continue
            if k == "tac":
                A, B = set(pv if isinstance(pv, list) else [pv]), set(gv if isinstance(gv, list) else [gv])
                tac_j.append(len(A & B) / len(A | B) if A | B else 1.0)
                ok = A == B
                for t in B - A:
                    confusion[k][(t, "-")] += 1
                for t in A - B:
                    confusion[k][("-", t)] += 1
            else:
                ok = pv == gv
                if not ok:
                    confusion[k][(_lbl(gv), _lbl(pv))] += 1
            closed[k]["agree" if ok else "disagree"] += 1
        for k in NUM_FIELDS:
            o = num_outcome(p.get(k), g.get(k))
            if o != "none":
                nums[k][o] += 1
        for k in NAME_FIELDS + (["kind"] if g["r"] == "x" else []):
            pv, gv = p.get(k), g.get(k)
            if pv in (None, []) and gv in (None, []):
                continue
            if gv in (None, []):
                names[k]["extra"] += 1
            elif pv in (None, []):
                names[k]["missing"] += 1
            elif name_equal(pv, gv):
                names[k]["exact"] += 1
            elif name_sim(pv, gv) >= NAME_FUZZY:
                names[k]["fuzzy"] += 1
            else:
                names[k]["wrong"] += 1
        pv, gv = p.get("d"), g.get("d")
        if pv or gv:
            other["d"]["extra" if not gv else "missing" if not pv else "exact" if pv == gv else "wrong"] += 1
        if g["r"] in ("loss", "eq") and ("_eng" in g or "_eng" in p):
            if "_eng" not in g:
                other["e_link"]["extra"] += 1
            elif "_eng" not in p:
                other["e_link"]["missing"] += 1
            else:
                got = pred_eng_gid.get((p["_file"], p["_eng"]))
                other["e_link"]["exact" if got == (g["_file"], g["_eng"]) else "wrong"] += 1
    return {"closed": {k: dict(v) for k, v in closed.items()},
            "confusion": {k: [[a, b, n] for (a, b), n in v.most_common()] for k, v in confusion.items()},
            "tac_jaccard": round(sum(tac_j) / len(tac_j), 3) if tac_j else None,
            "numbers": {k: dict(v) for k, v in nums.items()},
            "names": {k: dict(v) for k, v in names.items()},
            "other": {k: dict(v) for k, v in other.items()},
            "s_jaccard": round(sum(s_j) / len(s_j), 3) if s_j else None}


def _lbl(v) -> str:
    return ",".join(map(str, v)) if isinstance(v, list) else str(v)


# ---------------------------------------------------------------- scoring

def _pr(tp_p, n_p, tp_g, n_g):
    p = tp_p / n_p if n_p else None
    r = tp_g / n_g if n_g else None
    f = 2 * p * r / (p + r) if p and r else None
    return p, r, f


def score(preds: list[dict], gold: list[dict], cov: dict, present: set[str] | None = None) -> dict:
    """Core scorer. `present`: slices that have a prediction file (gold of other slices is ignored)."""
    if present is None:
        present = {p["_file"] for p in preds}
    gold = [g for g in gold if g["_slice"] in present]
    for g in gold:
        g["_cov"] = in_complete(cov, g["src"], g["s"])
    for p in preds:
        p["_cov"] = in_complete(cov, p.get("src"), p["s"])
    pairs = match(preds, gold)
    matched_g = set(pairs.values())

    def tally(keyf):
        t = defaultdict(Counter)
        for p in preds:
            k = keyf(p)
            t[k]["pred"] += 1
            if p["_cov"]:
                t[k]["pred_cov"] += 1
                t[k]["tp_cov"] += p["_pid"] in pairs
            t[k]["tp_all"] += p["_pid"] in pairs
        for g in gold:
            k = keyf(g)
            t[k]["gold"] += 1
            t[k]["found"] += g["_gid"] in matched_g
            if g["_cov"]:
                t[k]["gold_cov"] += 1
                t[k]["found_cov"] += g["_gid"] in matched_g
        rows = {}
        for k, c in sorted(t.items(), key=lambda kv: str(kv[0])):
            P, R, F = _pr(c["tp_cov"], c["pred_cov"], c["found"], c["gold"])
            _, Rc, _ = _pr(0, 0, c["found_cov"], c["gold_cov"])
            rows[k] = {**{x: c[x] for x in ("pred", "pred_cov", "tp_cov", "gold", "found", "gold_cov", "found_cov")},
                       "P": _r(P), "R": _r(R), "R_cov": _r(Rc), "F1": _r(F)}
        return rows

    anytype = match_any_type(preds, gold, pairs)
    by_type = tally(lambda r: r["r"])
    by_slice = tally(lambda r: r["_file"] if "_pid" in r else r["_slice"])
    total = tally(lambda r: "all")["all"]
    total["found_other_type"] = len(anytype)
    total["R_any_type"] = _r((total["found"] + len(anytype)) / total["gold"]) if total["gold"] else None
    tc = Counter((g["r"], next(p["r"] for p in preds if p["_pid"] == pid)) for g in gold
                 for gid, pid in anytype.items() if g["_gid"] == gid)
    return {"total": total, "by_type": by_type, "by_slice": by_slice,
            "fields": field_scores(pairs, preds, gold), "pairs": pairs, "gold": gold, "anytype": anytype,
            "type_confusion": [[a, b, n] for (a, b), n in tc.most_common()]}


def _r(x):
    return None if x is None else round(x, 3)


# ---------------------------------------------------------------- adjudication files

def _slim(r: dict) -> dict:
    return {k: v for k, v in r.items() if not k.startswith("_")}


def write_review(run: Path, preds, gold, pairs, sents, anytype=None):
    matched_g = set(pairs.values())

    def text(src, s):
        d = sents.get(src, {})
        return {str(n): d.get(n, "?") for n in sorted(set(s))}

    def near(rec, pool, kind):
        out = []
        for o in pool:
            if o.get("r") == rec.get("r") and o.get("src") == rec.get("src") and sent_dist(o["s"], rec["s"]) <= 3:
                out.append({"why_not": _why_not(o, rec) if kind == "pred" else _why_not(rec, o), **_slim(o)})
        return out[:6]

    with (run / "unmatched_pred.jsonl").open("w") as f:
        for p in preds:
            if p["_pid"] in pairs or not p["_cov"]:
                continue
            row = {"_file": p["_file"], "_pid": p["_pid"], "rec": _slim(p), "text": text(p["src"], p["s"]),
                   "near_gold": near(p, gold, "gold")}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    with (run / "missed_gold.jsonl").open("w") as f:
        for g in gold:
            if g["_gid"] in matched_g:
                continue
            row = {"_gold": g["_file"], "_gid": g["_gid"], "_cov": g["_cov"],
                   "other_type_pred": (anytype or {}).get(g["_gid"]), "rec": _slim(g),
                   "text": text(g["src"], g["s"]), "near_pred": near(g, preds, "pred")}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def _why_not(p: dict, g: dict) -> str:
    if sent_dist(p["s"], g["s"]) > SENT_TOL:
        return "sentences"
    if not date_ok(p, g):
        return "date"
    if not compatible(p, g):
        return "names"
    return "compatible(assigned elsewhere)"


# ---------------------------------------------------------------- report

def _fmt(x):
    return "–" if x is None else f"{x:.2f}"


def report_md(run: Path, res: dict, info: dict, val: dict, cov: dict) -> str:
    L = [f"# Score: `{run.name}`", "",
         "Generated by `extract/score.py`. P counts predictions in gold-complete spans only "
         "(`extract/pilot/coverage.json`); R is on all gold of the slices with a prediction file; "
         "R_cov is recall on gold inside complete spans.", ""]
    t = res["total"]
    wl = res.get("with_leaked")
    if wl:
        L += [f"**Leak-free.** The worked examples in `{wl.get('instructions', 'INSTRUCTIONS_v0.md')}` may cite gold sentences. Every number below, and the "
              "review files, exclude gold records and predictions that cite any example sentence "
              f"({wl['excluded_gold']} gold, {wl['excluded_pred']} predictions excluded; sentences "
              + "; ".join(f"{k} {', '.join(map(str, v))}" for k, v in wl["leak_sentences"].items()) + "). "
              "Scores with them included are in the section 'With leaked records'.", ""]
    L += [f"**Overall:** P = {_fmt(t['P'])} ({t['tp_cov']}/{t['pred_cov']}), R = {_fmt(t['R'])} "
          f"({t['found']}/{t['gold']}), R_cov = {_fmt(t['R_cov'])}, F1 = {_fmt(t['F1'])}. "
          f"{t['pred']} predictions in all, {t['pred_cov']} inside complete spans.", "",
          f"**Found under another type** (diagnostic, not in P/R): {t.get('found_other_type', 0)} more gold records share "
          f"a cited sentence and actor with an unmatched prediction of a different type; recall counting them = "
          f"{_fmt(t.get('R_any_type'))}. Gold type → predicted type: "
          + ", ".join(f"{a}→{b} ({n})" for a, b, n in res.get("type_confusion", [])[:12]) + ".", ""]
    L += ["## Files and validation", "", "| slice | present | records | unparsable | check errors | check warnings | main issues |",
          "|---|---|---|---|---|---|---|"]
    for name, i in info.items():
        v = val.get(name, {})
        L.append(f"| {name} | {'yes' if i['present'] else '**no**'} | {i.get('records', '–')} | {i.get('unparsable', '–')} "
                 f"| {v.get('errors', '–')} | {v.get('warnings', '–')} | "
                 + "; ".join(f"{k} {n}" for k, n in list(v.get("kinds", {}).items())[:4]) + " |")
    for title, rows in (("By record type", res["by_type"]), ("By slice", res["by_slice"])):
        L += ["", f"## {title}", "", "| | pred | pred in cov | TP in cov | P | gold | found | R | gold in cov | R_cov | F1 |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for k, c in rows.items():
            L.append(f"| {k} | {c['pred']} | {c['pred_cov']} | {c['tp_cov']} | {_fmt(c['P'])} | {c['gold']} | {c['found']} "
                     f"| {_fmt(c['R'])} | {c['gold_cov']} | {_fmt(c['R_cov'])} | {_fmt(c['F1'])} |")
    F = res["fields"]
    L += ["", "## Field accuracy on matched pairs", "",
          f"Matched pairs: {len(res['pairs'])}. Mean Jaccard of cited sentences: {F['s_jaccard']}. "
          f"Mean Jaccard of `tac` sets: {F['tac_jaccard']}.", "",
          "Closed-list fields. acc = agree / (gold has the field).", "",
          "| field | agree | disagree | missing | extra | acc |", "|---|---|---|---|---|---|"]
    for k, c in sorted(F["closed"].items(), key=lambda kv: -sum(kv[1].values())):
        n = c.get("agree", 0) + c.get("disagree", 0) + c.get("missing", 0)
        L.append(f"| {k} | {c.get('agree', 0)} | {c.get('disagree', 0)} | {c.get('missing', 0)} | {c.get('extra', 0)} "
                 f"| {_fmt(c.get('agree', 0) / n if n else None)} |")
    L += ["", "Numbers. acc = exact / (gold has the field); within10 also counts a value inside a gold range.", "",
          "| field | exact | within10 | wrong | missing | extra | acc |", "|---|---|---|---|---|---|---|"]
    for k, c in sorted(F["numbers"].items(), key=lambda kv: -sum(kv[1].values())):
        n = sum(c.get(x, 0) for x in ("exact", "within10", "wrong", "missing"))
        L.append(f"| {k} | {c.get('exact', 0)} | {c.get('within10', 0)} | {c.get('wrong', 0)} | {c.get('missing', 0)} "
                 f"| {c.get('extra', 0)} | {_fmt(c.get('exact', 0) / n if n else None)} |")
    L += ["", "Names and as-written strings. exact = equal after normalisation; fuzzy = similarity ≥ "
          f"{NAME_FUZZY}. acc = (exact + fuzzy) / (gold has the field).", "",
          "| field | exact | fuzzy | wrong | missing | extra | acc |", "|---|---|---|---|---|---|---|"]
    for k, c in sorted({**F["names"], **F["other"]}.items(), key=lambda kv: -sum(kv[1].values())):
        n = sum(c.get(x, 0) for x in ("exact", "fuzzy", "wrong", "missing"))
        L.append(f"| {k} | {c.get('exact', 0)} | {c.get('fuzzy', 0)} | {c.get('wrong', 0)} | {c.get('missing', 0)} "
                 f"| {c.get('extra', 0)} | {_fmt((c.get('exact', 0) + c.get('fuzzy', 0)) / n if n else None)} |")
    L += ["", "## Confusions in closed-list fields", "", "gold → pred (count); `-` = absent. Top 8 per field.", ""]
    for k, rows in sorted(F["confusion"].items()):
        L.append(f"- **{k}**: " + ", ".join(f"{a}→{b} ({n})" for a, b, n in rows[:8]))
    if wl:
        L += ["", "## With leaked records", "", "| | pred in cov | TP in cov | P | gold | found | R | R_cov |",
              "|---|---|---|---|---|---|---|---|"]
        for k, c in [("all", wl["total"])] + list(wl["by_slice"].items()):
            L.append(f"| {k} | {c['pred_cov']} | {c['tp_cov']} | {_fmt(c['P'])} | {c['gold']} | {c['found']} "
                     f"| {_fmt(c['R'])} | {_fmt(c['R_cov'])} |")
    L += ["", "## Coverage map", "", "| src | complete spans |", "|---|---|"]
    for src, spans in cov["complete"].items():
        L.append(f"| {src} | " + "; ".join(f"{x['span'][0]}–{x['span'][1]} ({x['why']})" for x in spans) + " |")
    L += ["", "Review files: `unmatched_pred.jsonl` (unmatched predictions in complete spans) and "
          "`missed_gold.jsonl` (all unmatched gold), each with the cited sentence text.", ""]
    return "\n".join(L)


def run_dir(run: Path, gold_dir: Path, seg: Path, cov_path: Path, instructions: Path | None = None) -> dict:
    cov = load_coverage(cov_path)
    gold = load_gold(gold_dir, cov)
    preds, info = load_run(run, cov)
    present = {k for k, v in info.items() if v["present"]}
    instructions = instructions or HERE / "INSTRUCTIONS_v0.md"
    leak = leak_sentences(instructions)
    import copy
    res_all = score(copy.deepcopy(preds), copy.deepcopy(gold), cov, present)
    n_leak = (len(gold) - len(drop_leaked(gold, leak)), len(preds) - len(drop_leaked(preds, leak)))
    preds, gold = drop_leaked(preds, leak), drop_leaked(gold, leak)
    res = score(preds, gold, cov, present)
    res["with_leaked"] = {"total": res_all["total"], "by_type": res_all["by_type"], "by_slice": res_all["by_slice"],
                          "excluded_gold": n_leak[0], "excluded_pred": n_leak[1],
                          "leak_sentences": {k: sorted(v) for k, v in leak.items()}, "instructions": instructions.name}
    val = validate(run, cov, seg)
    sents = check.load_sents(seg)
    write_review(run, preds, res["gold"], res["pairs"], sents, res["anytype"])
    (run / "score.md").write_text(report_md(run, res, info, val, cov))
    summary = {k: res[k] for k in ("total", "by_type", "by_slice", "fields", "with_leaked", "type_confusion")}
    summary.update({"run": run.name, "files": info, "validation": val,
                    "params": {"SENT_TOL": SENT_TOL, "NAME_GATE": NAME_GATE, "NAME_FUZZY": NAME_FUZZY}})
    (run / "score.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run", type=Path)
    ap.add_argument("--gold", type=Path, default=HERE / "pilot")
    ap.add_argument("--seg", type=Path, default=HERE / "pilot" / "seg")
    ap.add_argument("--coverage", type=Path, default=HERE / "pilot" / "coverage.json")
    ap.add_argument("--instructions", type=Path, default=HERE / "INSTRUCTIONS_v0.md",
                    help="instruction file whose worked examples are excluded as leaks (round 2: INSTRUCTIONS_v0.2.md)")
    a = ap.parse_args(argv)
    s = run_dir(a.run, a.gold, a.seg, a.coverage, a.instructions)
    t = s["total"]
    print(f"{a.run.name}: P={_fmt(t['P'])} ({t['tp_cov']}/{t['pred_cov']})  R={_fmt(t['R'])} ({t['found']}/{t['gold']})  "
          f"R_cov={_fmt(t['R_cov'])}  -> {a.run}/score.md")


if __name__ == "__main__":
    main()
