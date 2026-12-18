"""Resolve unit-name strings in extraction records to canonical unit ids (units/units.csv) via units/aliases.csv.

Library:
    R = Resolver()                      # loads units.csv and aliases.csv beside this file
    R.name("2/9th Gurkhas", src="kirby1", s=4846, side="C")  -> Res(ids=['C_2_9GR'], method='pattern', conf='h', note='')
    R.record(rec, "u")                  -> Res for that role; subunit names fall back to the record's pu ("subunit_of")
CLI (reports what does not resolve):
    python3 units/resolve.py extract/pilot/gold_*.jsonl [--all]
"""
import csv
import glob
import json
import os
import sys
from collections import Counter, namedtuple

HERE = os.path.dirname(os.path.abspath(__file__))
Res = namedtuple("Res", "ids method conf note")
ROLES = {"u": "u", "pu": "pu", "att": "att", "def": "def", "par": "par"}
EXTRA = {"ord": ("by", "to"), "dem": ("by",), "eq": ("by",), "cmd": ("who",)}
OWN_SIDE = {"jm54": "J", "jm107": "J"}   # whose side "the enemy" is NOT, by source; others are Commonwealth texts
OUR = ("our", "we ")


class Resolver:
    def __init__(self, aliases=os.path.join(HERE, "aliases.csv"), units=os.path.join(HERE, "units.csv")):
        self.units = {r["id"]: r for r in csv.DictReader(open(units))}
        self.rows = {}
        for r in csv.DictReader(open(aliases)):
            self.rows.setdefault(r["name"], []).append(r)

    def name(self, nm, src=None, s=None, side=None):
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
        if ids == ["SIDE_GEN"]:
            ids = [side + "_GEN"] if side in ("C", "J") else []
        return Res(ids, r["method"], r["conf"], r["note"])

    def record(self, rec, role):
        v = rec.get(role)
        if v is None:
            return []
        side = rec.get("sd")
        own = OWN_SIDE.get(rec["src"], "C"); opp = "J" if own == "C" else "C"
        if rec["r"] == "eng":   # att and def are opposite sides; sd is not set on eng
            side = None
            other = "def" if role == "att" else "att"
            for nm in rec.get(other) or []:
                o = self.name(nm, rec["src"], rec["s"][-1], None)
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
            res = self.name(nm, rec["src"], rec["s"][-1], sd)
            if res.method in ("subunit", "unresolved") and rec.get("pu") and role == "u":
                p = self.name(rec["pu"], rec["src"], rec["s"][-1], side)
                if p.ids:
                    res = Res(p.ids, "subunit_of", p.conf or "m", f"'{nm}' of {rec['pu']}")
            out.append((nm, res))
        return out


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
            roles = ["u", "pu", "att", "def", "par"] + list(EXTRA.get(rec["r"], ()))
            for role in roles:
                for nm, res in R.record(rec, role):
                    n += 1
                    meth[res.method] += 1
                    if not res.ids:
                        unres[(nm, res.method, res.note)] += 1
    print(f"{n} unit-name occurrences in {len(files)} files")
    for m, k in meth.most_common():
        print(f"  {m:11} {k}")
    print(f"\nunresolved: {sum(unres.values())} occurrences, {len(unres)} distinct names")
    for (nm, m, note), k in sorted(unres.items(), key=lambda x: -x[1]):
        if "--all" in sys.argv or k > 0:
            print(f"  {k:3}  {m:10} {nm!r}  {note}")


if __name__ == "__main__":
    main()
