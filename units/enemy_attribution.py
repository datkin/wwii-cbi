#!/usr/bin/env python3
"""Which Japanese formation does a generic reference ("the enemy", "the Japanese", "enemy tanks" ...) mean?

    python3 units/enemy_attribution.py          # -> units/enemy_attribution.csv

Input: every extracted record (landed batches + supplementary, units/runs_io.py) with a position-bearing type whose Japanese
party resolves only to the side-level generic unit J_GEN (units/aliases.csv 'generic' class: "the Japanese", "the enemy",
"enemy troops", "the column" with side J ...). Roles checked: u, att, def, by, to, par.

Method (INFERENCE, never stated): record date + record place -> every front axis within 15 km (map/campaign/front_axes.json,
chainage in km) -> the rows of units/j_axis_formations.csv that cover that axis, km window (+-5 km) and date -> the Japanese
formation(s) operating there that day. Every row of that table cites source sentences.
  * one candidate formation: attributed at the level of the row (regiment / detachment only when it is the only one);
  * several formations of ONE division (or a row naming the division): attributed to the division;
  * formations of several divisions: left unattributed unless (a) exactly one of the divisions is named (units mentions) in the
    cited sentences or the three before them, or (b) exactly one has a stated observation within 24 h and 15 km of the record;
    both of those give conf 'l'; otherwise the row stays empty with the reason and the alternatives;
  * tank wording (surface or tac 'tank') uses only the arm='tank' rows; remote fire (tac arty/air/mortar, attacker role) is not
    attributed: the firer is not at the target.
Confidence: h = table row h AND a stated observation of that division within 24 h and 15 km AND the record's date and place are
direct (not inherited date, place <= 5 km and not a context reading); m = table-row evidence only (or one of those weakened);
l = tie-break or two weakenings. The method column is always 'enemy_inference'.

Reads the build_state.py loaders (dates, places, aliases); writes only units/enemy_attribution.csv.
"""
import csv
import os
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "map", "campaign"))
import build_state as BS  # noqa: E402
import resolve as RS  # noqa: E402
import runs_io  # noqa: E402

TABLE = os.path.join(HERE, "j_axis_formations.csv")
OUT = os.path.join(HERE, "enemy_attribution.csv")
DB = os.path.join(ROOT, "search", "corpus.sqlite")
KM_TOL = 5.0
SUPPORT_KM = 15000
TIE_KM = 6000                    # tie-break by a stated observation of one division only this close
SUPPORT_H = 24
PLACE_KEYS = {"pos": ["pl"], "mv": ["to"], "eng": ["pl"], "dem": ["pl"], "ud": ["loc"], "ord": ["pl"]}
ORD = {"h": 3, "m": 2, "l": 1}
INV = {3: "h", 2: "m", 1: "l"}
COLS = ["rid", "src", "s", "date", "place_id", "axis", "inferred_unit_id", "alternatives", "level", "conf", "basis", "method",
        "role", "surface", "place", "km", "reason"]


def load_table():
    rows = list(csv.DictReader(open(TABLE)))
    for r in rows:
        r["km0"], r["km1"] = float(r["km_from"]), float(r["km_to"])
        r["d0"], r["d1"] = r["from_date"], r["to_date"]
        if not r["evidence"].strip():
            raise SystemExit(f"j_axis_formations row {r['row']} cites no evidence")
    return rows


def check_evidence(rows):
    """Every cited sentence must exist in the corpus index (when it is built)."""
    if not os.path.exists(DB):
        return []
    c = sqlite3.connect(DB)
    bad = []
    for r in rows:
        for e in r["evidence"].split(";"):
            s, n = e.split(":")
            if not c.execute("select 1 from sentences where src=? and n=?", (s, int(n))).fetchone():
                bad.append((r["row"], e))
    return bad


class Ctx:
    """unit mentions in sentences (search/corpus.sqlite) for the context tie-break."""

    def __init__(self):
        self.c = sqlite3.connect(DB) if os.path.exists(DB) else None

    def units(self, src, ns):
        if not self.c:
            return {}
        out = {}
        q = ",".join("?" * len(ns))
        for n, i in self.c.execute(f"select n,id from mentions where kind='unit' and src=? and n in ({q}) and id like 'J\\_%' escape '\\'", [src] + list(ns)):
            out.setdefault(i, n)
        return out


def main():
    rows = load_table()
    bad = check_evidence(rows)
    if bad:
        print("WARNING: evidence sentences missing from the corpus index:", bad)
    if os.environ.get("CBI_SHADOW"):              # private copy of the superseded-line shadows (units/_runs is shared with other builders)
        runs_io.SHADOW = os.environ["CBI_SHADOW"]
    files, _ = runs_io.materialise(runs_io.landed())
    recs = BS.load_records(files)
    sents = BS.load_sents(os.path.join(ROOT, "extract", "full", "seg"))
    BS.assign_dates(recs, Counter())
    B = BS.Builder(recs, sents, inferred={})          # stated observations only (support)
    B.observations()
    B.flag_jumps()
    U = B.R.units
    ctx = Ctx()

    def div_of(u):
        cur, n = u, 0
        while cur and n < 8:
            if cur in U and U[cur]["echelon"] == "div" and U[cur]["type"] == "hq":
                return cur
            cur = U[cur]["parent"] if cur in U else ""
            n += 1
        return u

    stated = defaultdict(list)       # division -> [(t, ll)]
    for u, obs in B.obs.items():
        if u[0] != "J" or U[u]["type"] in ("naval", "air"):
            continue
        d = div_of(u)
        for o in obs:
            if o["k"] == "stated" and not o.get("jump") and o["acc"] <= 5000 and o["r"] != "mv_from":
                stated[d].append((o["t"], o["ll"]))

    def support(div, t, ll, km=SUPPORT_KM):
        lo = (t - timedelta(hours=SUPPORT_H)).strftime("%Y-%m-%dT%H:%M")
        hi = (t + timedelta(hours=SUPPORT_H)).strftime("%Y-%m-%dT%H:%M")
        return any(lo <= ot <= hi and BS.hav(ll, p) <= km for ot, p in stated.get(div, []))

    out = []
    skipped = Counter()
    for r in recs:
        if r["r"] not in BS.POSITION_TYPES:
            continue
        for role in list(RS.ROLES) + list(RS.EXTRA.get(r["r"], ())):
            res_l = B.R.record(r, role)
            if not res_l:
                continue
            gens = [nm for nm, res in res_l if res.ids and all(i == "J_GEN" for i in res.ids)]
            if not gens:
                continue
            if any(res.ids and any(i[:2] == "J_" and not i.endswith("_GEN") for i in res.ids) for nm, res in res_l):
                continue                                  # a specific Japanese unit is named in this role
            for nm in gens:
                row = dict.fromkeys(COLS, "")
                row.update(rid=r["_id"], src=r["src"], s=";".join(str(n) for n in r["s"]), method="enemy_inference", role=role, surface=nm)
                out.append(row)
                day = r.get("_day")
                if day is None:
                    row["reason"] = "undated record"
                    continue
                row["date"] = day.strftime("%Y-%m-%d")
                if not (BS.SEED0 <= r["_t"] < BS.T1):
                    row["reason"] = "outside the campaign window"
                    continue
                if not BS.is_candidate(r):
                    row["reason"] = "record does not place a unit"
                    continue
                tac = set(r.get("tac") or [])
                if r["r"] == "eng" and role == "att" and tac & {"arty", "air", "mortar"}:
                    row["reason"] = "remote fire (arty/air/mortar): the firer is not at the target"
                    continue
                g, key = None, None
                for key in PLACE_KEYS.get(r["r"], ["pl"]):
                    if isinstance(r.get(key), str) and r[key].strip():
                        g = B.place(r, key)
                        if g:
                            break
                if not g:
                    row["reason"] = "no usable place: " + (r.get("_why") or "no place named")
                    continue
                raw = r[key].strip()
                pm = B.P.map.get(raw)
                row["place"] = raw
                row["place_id"] = (pm["place_id"].split("|")[0] if pm and pm.get("place_id") else "")
                if g["acc"] > BS.MAX_ACC:
                    row["reason"] = "place too vague"
                    continue
                ll, t = g["ll"], r["_t"]
                axes = []
                for a, L in B.axes.items():
                    d, c = L.project(ll)
                    if d <= BS.AXIS_DIST:
                        axes.append((d, a, c / 1000.0))
                axes.sort()
                axes = axes[:1]                 # the nearest axis only (axes share stretches; the table has a row per axis)
                if not axes:
                    row["reason"] = "place is more than 15 km from every front axis"
                    continue
                row["axis"] = axes[0][1]
                row["km"] = f"{axes[0][2]:.0f}"
                tank = "tank" in nm.lower() or "tank" in tac
                ds = row["date"]
                cands = [x for x in rows if (x["arm"] == "tank") == tank
                         and any(x["axis"] == a and x["km0"] - KM_TOL <= c <= x["km1"] + KM_TOL for _, a, c in axes)
                         and x["d0"] <= ds <= x["d1"]]
                if not cands:
                    row["reason"] = ("no tank formation on file for this axis/date" if tank else "no formation evidence for this axis, km and date (j_axis_formations)")
                    continue
                groups = defaultdict(list)
                for x in cands:
                    groups["tank" if tank else div_of(x["formation_id"])].append(x)
                weak = 0
                if r.get("_dq") == "inherited" or any("g_fixed" in f for f in r.get("_dflag", [])):
                    weak += 1
                if g["acc"] > BS.FRONT_ACC or g.get("conf") == "l":
                    weak += 1
                how = None
                if len(groups) > 1:
                    divs = sorted(groups)
                    near = {i: n for i, n in ctx.units(r["src"], sorted(set(r["s"]) | {min(r["s"]) - k for k in (1, 2, 3)})).items()}
                    named = sorted({div_of(i) for i in near} & set(divs))
                    pick = None
                    if len(named) == 1:
                        pick = named[0]
                        u0 = [i for i in near if div_of(i) == pick][0]
                        how = f"context: {u0} named in {r['src']}:{near[u0]}"
                    else:
                        sup = [d for d in divs if support(d, t, ll, TIE_KM)]
                        if len(sup) == 1:
                            pick = sup[0]
                            how = f"stated {pick} observation within 24 h and 6 km"
                    if pick is None:
                        row["alternatives"] = ";".join(divs)
                        row["reason"] = f"ambiguous: {len(divs)} divisions share this axis/date (rows " + ",".join(x["row"] for x in cands) + ")"
                        continue
                    row["alternatives"] = ";".join(d for d in divs if d != pick)
                    use = groups[pick]
                    base = 1
                else:
                    use = cands
                    pick = next(iter(groups))
                    base = max(ORD[x["conf"]] for x in use)
                    how = how
                forms = sorted({x["formation_id"] for x in use})
                divlvl = [x for x in use if x["level"] == "div"]
                if tank:
                    uid, lvl = forms[0], use[0]["level"]
                    note = "the only Japanese armour on file for this axis"
                elif divlvl or len(forms) > 1:
                    uid, lvl = pick, "div"
                    note = "two regiments/detachments of the division share the axis" if len(forms) > 1 and not divlvl else "division-level evidence on the axis"
                else:
                    uid, lvl = forms[0], use[0]["level"]
                    note = "only J formation on the axis"
                    if div_of(uid) != uid:
                        alts = [a for a in row["alternatives"].split(";") if a]
                        row["alternatives"] = ";".join([div_of(uid)] + alts)
                conf = base - weak
                if tank:
                    sup = any(BS.hav(ll, o["ll"]) <= SUPPORT_KM and abs((datetime.strptime(o["t"], "%Y-%m-%dT%H:%M") - t).total_seconds()) <= SUPPORT_H * 3600
                              for f in forms for o in B.obs.get(f, []) if o["k"] == "stated")
                else:
                    sup = support(pick, t, ll)
                if conf == 3 and not sup:
                    conf = 2
                if how:
                    conf = 1
                conf = max(conf, 1)
                rowids = ",".join(x["row"] for x in use)
                row["inferred_unit_id"] = uid
                row["level"] = lvl
                row["conf"] = INV[conf]
                span = ", ".join(sorted({f"{x['d0'][5:]}..{x['d1'][5:]}" for x in use}))
                row["basis"] = (f"{how}; " if how else "") + f"{note} on {row['axis']} axis km {row['km']}, {span} (j_axis_formations row {rowids})" \
                    + ("; support: stated obs within 24 h/15 km" if sup else "") + (f"; weakened x{weak} (inherited date / coarse place)" if weak else "")
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(out)
    att = [o for o in out if o["inferred_unit_id"]]
    print(f"{OUT}: {len(out)} generic Japanese references in position-bearing records; {len(att)} attributed")
    print(" by conf:", dict(Counter(o["conf"] for o in att)), " by level:", dict(Counter(o["level"] for o in att)))
    print(" by unit:", dict(Counter(o["inferred_unit_id"] for o in att).most_common()))
    print(" unattributed:", dict(Counter(o["reason"].split(" (")[0].split(":")[0] for o in out if not o["inferred_unit_id"]).most_common()))


if __name__ == "__main__":
    main()
