"""Resolve unit-name strings in extraction records to canonical unit ids (units/units.csv) via units/aliases.csv.

Library:
    R = Resolver()                      # loads units.csv and aliases.csv beside this file
    R.name("2/9th Gurkhas", src="kirby1", s=4846, side="C", d="1942-01-12")
        -> Res(ids=['C_2_9GR'], method='pattern', conf='h', note='', sub=False)
    R.record(rec, "u")                  -> [(raw name, Res)] for that role; sub-unit/anaphoric names fall back to the record's pu
                                           ("subunit_of"); person names resolve to the unit he commanded ON THE RECORD DATE.
Methods: exact ocr pattern person context generic multi subunit subunit_of | unresolved anaphoric nonunit unknown (no ids).
`sub` is True when the string names a sub-unit (company/battery/squadron/part of ...) and ids is its parent.

CLI (coverage; lists what does not resolve):
    python3 units/resolve.py extract/runs/sonnet-v0.3-full/*.jsonl [--all]
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, namedtuple

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
Res = namedtuple("Res", "ids method conf note sub", defaults=(False,))
ROLES = ("u", "par", "att", "def")
EXTRA = {"ord": ("by", "to"), "dem": ("by",), "eq": ("by",), "cmd": ("who",)}
OWN_SIDE = {"jm54": "J", "jm107": "J"}   # whose side "the enemy" is NOT, by source; others are Commonwealth texts
OUR = ("our", "we ")


class Resolver:
    def __init__(self, aliases=os.path.join(HERE, "aliases.csv"), units=os.path.join(HERE, "units.csv")):
        import build_aliases as BA
        import commanders_seed as CS
        self.BA, self.CS = BA, CS
        self.units = {r["id"]: r for r in csv.DictReader(open(units))}
        self.rows = {}
        for r in csv.DictReader(open(aliases)):
            self.rows.setdefault(r["name"], []).append(r)

    def _person_by_date(self, nm, d):
        t0 = self.BA.norm(nm)
        for rx, tenures, conf, note in self.CS.PERSONS:
            if re.fullmatch(rx, t0) or re.fullmatch(rx, self.BA.ocr_fix(t0)):
                if len(tenures) == 1 or not d:
                    return None
                cur = [u for u, f, t in tenures if (not f or f <= d) and (not t or d <= t)]
                if cur:
                    return cur[-1]
                prior = [u for u, f, t in tenures if f and f <= d]
                return prior[-1] if prior else tenures[0][0]
        return None

    def name(self, nm, src=None, s=None, side=None, d=None):
        rows = self.rows.get(nm)
        if not rows:
            return Res([], "unknown", "", "name not in alias table: rebuild with units/build_aliases.py")
        ctx = [r for r in rows if r["src"] and r["src"] == src and s is not None and int(r["s_lo"]) <= s <= int(r["s_hi"])]
        if ctx:
            r = min(ctx, key=lambda r: int(r["s_hi"]) - int(r["s_lo"]))
        else:
            gen = [r for r in rows if not r["src"]]
            if not gen:
                return Res([], "unresolved", "", "context-only alias; no row for this context")
            r = gen[0]
        ids = [i for i in r["ids"].split(";") if i]
        # date rule: from 1 Feb 1942 a bare "22nd Brigade" is the 22nd Australian Bde (22nd Indian Bde was lost in Johore by 31 Jan)
        if d and d >= "1942-02-01" and set(ids) <= {"C_22BDE", "C_22AUSBDE"} and ids and "C_22AUSBDE" in ids \
                and self.BA.re.fullmatch(r"(?:the )?22(?:nd)? brigade|22 brigade", self.BA.norm(nm)):
            ids = ["C_22AUSBDE"]
        if ids == ["SIDE_GEN"]:
            ids = [side + "_GEN"] if side in ("C", "J") else []
        sub = r.get("subunit") == "1"
        if r["method"] == "person" and d:
            u = self._person_by_date(nm, d)
            if u:
                return Res([u], "person", r["conf"], r["note"] + f"; tenure on {d}", sub)
        return Res(ids, r["method"], r["conf"], r["note"], sub)

    def record(self, rec, role):
        v = rec.get(role)
        if v is None:
            return []
        side = rec.get("sd")
        d = rec.get("d")
        own = OWN_SIDE.get(rec["src"], "C"); opp = "J" if own == "C" else "C"
        if rec["r"] == "eq" and role == "by" and side:      # sd = side that LOST the item; the actor is the other side
            side = {"J": "C", "C": "J"}.get(side)
        elif rec["r"] == "dem" and role == "by":
            side = None
        if rec["r"] == "eng":   # att and def are opposite sides; sd is not set on eng
            side = None
            other = "def" if role == "att" else "att"
            for nm in rec.get(other) or []:
                o = self.name(nm, rec["src"], rec["s"][-1], None, d)
                sides = {i[0] for i in o.ids if i[:2] in ("C_", "J_")}
                if len(sides) == 1:
                    side = "J" if sides == {"C"} else "C"
                    break
        out = []
        for nm in (v if isinstance(v, list) else [v]):
            sd = side
            if sd is None:
                low = nm.lower()
                sd = own if low.startswith(OUR) else opp if ("enem" in low or "japan" in low and own == "C") else None
            res = self.name(nm, rec["src"], rec["s"][-1], sd, d)
            if res.method in ("subunit", "unresolved", "anaphoric") and rec.get("pu") and role == "u":
                p = self.name(rec["pu"], rec["src"], rec["s"][-1], side, d)
                if p.ids:
                    res = Res(p.ids, "subunit_of", p.conf or "m", f"'{nm}' of {rec['pu']}", True)
            out.append((nm, res))
        return out


PRIMARY = {"ud": ("u",), "pos": ("u",), "mv": ("u",), "loss": ("u",), "eq": ("u",), "x": ("u",), "cmd": ("u",),
           "oob": ("u", "par"), "eng": ("att", "def"), "ord": ("to",), "dem": ("by",)}


def classify_res(res):
    if res.ids and all(i.endswith("_GEN") for i in res.ids):
        return "generic"
    if res.ids:
        return "resolved"
    return {"anaphoric": "anaphoric", "nonunit": "nonunit"}.get(res.method, "unresolved")


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    files = [f for g in a for f in sorted(glob.glob(g))]
    R = Resolver()
    meth, unres, n = Counter(), Counter(), 0
    for f in files:
        for ln in open(f):
            if not ln.strip():
                continue
            rec = json.loads(ln)
            roles = list(ROLES) + list(EXTRA.get(rec["r"], ()))
            for role in roles:
                for nm, res in R.record(rec, role):
                    if nm == "":
                        continue
                    n += 1
                    c = classify_res(res)
                    meth[c] += 1
                    if c == "unresolved":
                        unres[(nm, res.method)] += 1
    print(f"{n} non-empty unit-name occurrences in {len(files)} files")
    for m, k in meth.most_common():
        print(f"  {m:11} {k:6} {100*k/n:5.1f}%")
    print(f"\nunresolved: {sum(unres.values())} occurrences, {len(unres)} distinct names")
    for (nm, m), k in sorted(unres.items(), key=lambda x: -x[1])[:None if "--all" in sys.argv else 40]:
        print(f"  {k:3}  {m:10} {nm!r}")


if __name__ == "__main__":
    main()
