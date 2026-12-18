#!/usr/bin/env python3
"""Query the corpus index (search/corpus.sqlite). See search/README.md.

  q.py text "<fts query>" [--src S] [--from D --to D] [-n 20]
  q.py unit <unit_id|name> [--from D --to D] [--unextracted]
  q.py near <place|lat,lon> --km K [--from D --to D] [--side J|C]
  q.py gaps [--side J|C] [--from D --to D] [--src S]
  q.py conflicts [--from D --to D] [--km 30]
  q.py ctx <src> <n> [-k 5]
Add --json for machine output. Importable: text_search, unit_sentences, near, gaps, conflicts, ctx.
"""
import argparse
import json
import os
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DB, connect, hav  # noqa: E402

MAX_WIN = 10
PLAN = re.compile(r"\b(will|would|was to|were to|is to|are to|plan(?:s|ned)?|intend(?:ed|s)?|propos\w+|decided|decision|ordered|orders?|instruct\w+|should|expected|contemplat\w+|objectives?|mission)\b", re.I)


def _win(frm, to, alias="s"):
    """SQL fragment + params: sentence date window overlaps [frm, to]."""
    sql, p = [], []
    if frm or to:
        sql.append(f"{alias}.date_lo IS NOT NULL")
    if frm:
        sql.append(f"{alias}.date_hi >= ?")
        p.append(frm)
    if to:
        sql.append(f"{alias}.date_lo <= ?")
        p.append(to)
    return (" AND " + " AND ".join(sql)) if sql else "", p


def _rec_marks(con, src, n, unit_id=None):
    q = """SELECT r.rid, r.type, r.d, r.u, r.pl, r.unit_ids, ru.placing FROM record_sents rs JOIN records r ON r.rid=rs.rid AND r.superseded=0
           LEFT JOIN record_units ru ON ru.rid=r.rid AND ru.unit_id=? WHERE rs.src=? AND rs.n=? GROUP BY r.rid"""
    out = []
    for r in con.execute(q, (unit_id, src, n)):
        if unit_id is None or r["placing"] is not None:
            out.append(dict(rid=r["rid"], type=r["type"], d=r["d"], u=r["u"], pl=r["pl"], placing=bool(r["placing"])))
    return out


def sent_row(r):
    return dict(src=r["src"], n=r["n"], text=r["text"], page=r["page"], heading=r["heading"], date_lo=r["date_lo"], date_hi=r["date_hi"], date_basis=r["date_basis"])


def fmt_date(d):
    if not d.get("date_lo"):
        return "undated"
    a, b = d["date_lo"], d["date_hi"]
    return f"{a}" if a == b else f"{a}..{b[5:] if a[:4] == b[:4] else b}"


def fmt_sent(d, width=240, full=False):
    t = d["text"] if full or len(d["text"]) <= width else d["text"][:width - 1] + "…"
    return f"{d['src']}:{d['n']} p{d['page']} [{fmt_date(d)} {d['date_basis'][:3]}] {t}"


def fmt_marks(marks):
    if not marks:
        return "   NO RECORD"
    return "\n".join(f"   <{m['rid']} {m['type']}{'*' if m['placing'] else ''} {m['d'] or '-'} u={m['u'] or '-'} pl={m['pl'] or '-'}>" for m in marks)


# ---------------------------------------------------------------------------------------------------- text
def text_search(con, query, src=None, frm=None, to=None, n=20):
    w, p = _win(frm, to)
    extra = (" AND s.src=?" if src else "") + w
    params = ([src] if src else []) + p
    sql = f"""SELECT s.*, bm25(sentences_fts) AS score FROM sentences_fts f JOIN sentences s ON s.rowid=f.rowid
              WHERE sentences_fts MATCH ?{extra} ORDER BY score LIMIT ?"""
    try:
        rows = con.execute(sql, [query] + params + [n]).fetchall()
    except sqlite3.OperationalError:
        rows = con.execute(sql, ['"' + query.replace('"', '""') + '"'] + params + [n]).fetchall()
    return [sent_row(r) for r in rows]


# ---------------------------------------------------------------------------------------------------- units
def find_units(con, arg):
    if con.execute("SELECT 1 FROM units WHERE id=?", (arg,)).fetchone():
        return [arg]
    like = f"%{arg}%"
    ids = [r[0] for r in con.execute("SELECT id FROM units WHERE name LIKE ? OR short LIKE ? OR id LIKE ? ORDER BY ech_w DESC", (like, like, like))]
    if ids:
        return ids
    return [r[0] for r in con.execute("SELECT id FROM mentions WHERE kind='unit' AND surface LIKE ? GROUP BY id ORDER BY count(*) DESC LIMIT 3", (arg,))]


def unit_sentences(con, unit_ids, frm=None, to=None, unextracted=False, persons=False, limit=None):
    w, p = _win(frm, to)
    ph = ",".join("?" * len(unit_ids))
    sql = f"""SELECT s.*, m.id AS uid, group_concat(DISTINCT m.surface) AS surf FROM mentions m JOIN sentences s ON s.src=m.src AND s.n=m.n
              WHERE m.kind='unit' AND m.id IN ({ph}){'' if persons else " AND m.conf!='p'"}{w} GROUP BY s.src, s.n, m.id ORDER BY s.date_lo IS NULL, s.date_lo, s.src, s.n"""
    out = []
    for r in con.execute(sql, list(unit_ids) + p):
        marks = _rec_marks(con, r["src"], r["n"], r["uid"])
        if unextracted and marks:
            continue
        d = sent_row(r)
        d.update(unit=r["uid"], surface=r["surf"], records=marks)
        out.append(d)
        if limit and len(out) >= limit:
            break
    return out


# ---------------------------------------------------------------------------------------------------- near
def resolve_point(con, arg):
    m = re.match(r"^\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*$", arg)
    if m:
        return float(m.group(1)), float(m.group(2)), f"{arg}"
    r = con.execute("SELECT * FROM places WHERE id=? OR lower(name)=lower(?)", (arg, arg)).fetchone() or \
        con.execute("SELECT * FROM places WHERE name LIKE ? OR alt LIKE ? ORDER BY n_refs DESC", (f"%{arg}%", f"%{arg}%")).fetchone()
    if not r:
        raise SystemExit(f"no place or lat,lon matches {arg!r}")
    return r["lat"], r["lon"], r["name"]


def near(con, arg, km, frm=None, to=None, side=None, limit=None):
    lat, lon, label = resolve_point(con, arg)
    pl = {r["id"]: (hav(lat, lon, r["lat"], r["lon"]), r["name"]) for r in con.execute("SELECT * FROM places WHERE lat IS NOT NULL")
          if hav(lat, lon, r["lat"], r["lon"]) <= km}
    w, p = _win(frm, to)
    out = {"centre": label, "lat": lat, "lon": lon, "places": len(pl), "records": [], "sentences": []}
    if not pl:
        return out
    ph = ",".join("?" * len(pl))
    # sentences
    sql = f"""SELECT s.*, group_concat(DISTINCT m.id) AS pids FROM mentions m JOIN sentences s ON s.src=m.src AND s.n=m.n
              WHERE m.kind='unit' AND 0 UNION ALL SELECT 0""" if False else None
    sql = f"""SELECT s.*, group_concat(DISTINCT m.id) AS pids FROM mentions m JOIN sentences s ON s.src=m.src AND s.n=m.n
              WHERE m.kind='place' AND m.id IN ({ph}){w} GROUP BY s.src, s.n ORDER BY s.date_lo IS NULL, s.date_lo, s.src, s.n"""
    for r in con.execute(sql, list(pl) + p):
        us = [(x["id"], x["side"]) for x in con.execute(
            "SELECT DISTINCT m.id, u.side FROM mentions m JOIN units u ON u.id=m.id WHERE m.kind='unit' AND m.conf!='p' AND m.src=? AND m.n=?", (r["src"], r["n"]))]
        if side and not any(s == side for _, s in us):
            continue
        d = sent_row(r)
        d["places"] = [f"{pl[i][1]} {pl[i][0]:.0f}km" for i in r["pids"].split(",")]
        d["units"] = [u for u, s in us if not side or s == side]
        out["sentences"].append(d)
    # placing records within km
    sql = f"""SELECT r.rid, r.type, r.d, r.u, r.src, r.s, rp.raw, rp.lat, rp.lon, rp.acc_m, group_concat(DISTINCT ru.unit_id) AS uids
              FROM record_places rp JOIN records r ON r.rid=rp.rid AND r.superseded=0 JOIN record_units ru ON ru.rid=r.rid AND ru.placing=1
              WHERE rp.lat IS NOT NULL AND r.type IN ('pos','mv','eng','ord') GROUP BY r.rid, rp.raw"""
    for r in con.execute(sql):
        if hav(lat, lon, r["lat"], r["lon"]) > km:
            continue
        if (frm and (not r["d"] or r["d"] < frm)) or (to and (not r["d"] or r["d"] > to)):
            continue
        uids = [u for u in r["uids"].split(",") if not side or u.startswith(side + "_")]
        if uids:
            out["records"].append(dict(rid=r["rid"], type=r["type"], d=r["d"], units=uids, place=r["raw"], km=round(hav(lat, lon, r["lat"], r["lon"]), 1), src=r["src"], s=r["s"]))
    out["records"].sort(key=lambda x: (x["d"] or "9", x["km"]))
    if limit:
        out["sentences"] = out["sentences"][:limit]
        out["records"] = out["records"][:limit]
    return out


# ---------------------------------------------------------------------------------------------------- gaps
def placed_counts(con):
    """(side, day) -> number of distinct units of that side with a placing record dated that day."""
    cnt = defaultdict(set)
    for r in con.execute("""SELECT r.d, ru.unit_id FROM records r JOIN record_units ru ON ru.rid=r.rid AND ru.placing=1
                            WHERE r.superseded=0 AND r.d GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'"""):
        cnt[(r["unit_id"][0], r["d"])].add(r["unit_id"])
    return {k: len(v) for k, v in cnt.items()}


def gaps(con, side=None, frm=None, to=None, src=None, limit=None, max_per_unit=None, min_acc=8000, no_plans=False):
    """Sentences with a unit of `side` + a place + a usable date window, where no record citing the sentence places that unit."""
    w, p = _win(frm, to)
    pc = placed_counts(con)
    sql = f"""SELECT s.*, mu.id AS uid, mu.surface AS usurf, mu.conf AS uconf, u.side AS uside, u.ech_w, u.name AS uname,
                     mp.id AS pid, mp.surface AS psurf, pl.name AS pname
              FROM sentences s
              JOIN mentions mu ON mu.src=s.src AND mu.n=s.n AND mu.kind='unit' AND mu.conf IN ('h','m')
              JOIN units u ON u.id=mu.id
              JOIN mentions mp ON mp.src=s.src AND mp.n=s.n AND mp.kind='place' AND mp.conf IN ('h','m')
              JOIN places pl ON pl.id=mp.id AND pl.acc_m <= ?
              WHERE s.date_lo IS NOT NULL AND s.is_heading=0 AND julianday(s.date_hi)-julianday(s.date_lo) <= {MAX_WIN}{w}
                {"AND u.side=?" if side else ""} {"AND s.src=?" if src else ""}
                AND NOT EXISTS (SELECT 1 FROM record_sents rs JOIN records r ON r.rid=rs.rid AND r.superseded=0
                                JOIN record_units ru ON ru.rid=r.rid AND ru.placing=1 AND ru.unit_id=mu.id WHERE rs.src=s.src AND rs.n=s.n)"""
    params = [min_acc] + p + ([side] if side else []) + ([src] if src else [])
    by = {}
    for r in con.execute(sql, params):
        k = (r["src"], r["n"])
        e = by.get(k)
        if e is None:
            e = by[k] = dict(sent_row(r), units={}, places={}, cov=None)
            a, b = date.fromisoformat(r["date_lo"]), date.fromisoformat(r["date_hi"])
            days = [(a + timedelta(days=i)).isoformat() for i in range((b - a).days + 1)]
            e["days"] = days
            e["_side"] = {}
        sd = r["uside"]
        e["units"][r["uid"]] = (r["ech_w"], r["uname"], r["usurf"], sd)
        e["places"][r["pid"]] = (r["pname"], r["psurf"])
    out = []
    for k, e in by.items():
        sides = {v[3] for v in e["units"].values()}
        score = 0.0
        for uid, (ew, nm, surf, sd) in e["units"].items():
            cov = sum(1 / (1 + pc.get((sd, d), 0)) for d in e["days"]) / len(e["days"])
            sc = ew + 6 * cov + (1.0 if e["date_basis"] == "stated" else 0) - 0.15 * (len(e["days"]) - 1)
            e.setdefault("_sc", {})[uid] = sc
            score = max(score, sc)
        e["score"] = round(score, 2)
        e["cov_mean"] = round(sum(1 / (1 + pc.get((max(sides) if sides else "J", d), 0)) for d in e["days"]) / len(e["days"]), 3)
        e["primary"] = max(e["_sc"], key=e["_sc"].get)
        e["records"] = _rec_marks(con, e["src"], e["n"])
        e["plan"] = bool(PLAN.search(e["text"]))
        if no_plans and e["plan"]:
            continue
        out.append(e)
    # when no side is given, Japanese first (stable): add 1.5 to J scores
    if not side:
        for e in out:
            if e["units"][e["primary"]][3] == "J":
                e["score"] += 1.5
    out.sort(key=lambda e: -e["score"])
    if max_per_unit:
        cnt, kept = defaultdict(int), []
        for e in out:
            if cnt[e["primary"]] < max_per_unit:
                cnt[e["primary"]] += 1
                kept.append(e)
        out = kept
    return out[:limit] if limit else out


# ---------------------------------------------------------------------------------------------------- conflicts
def conflicts(con, frm=None, to=None, km=30.0, max_acc=10000, same_src=False, limit=None, sents=False):
    """Same unit, same day, placing records > km apart (different sources unless same_src)."""
    sql = """SELECT r.rid, r.src, r.type, r.d, r.t, r.s, ru.unit_id, rp.raw, rp.lat, rp.lon, rp.acc_m, u.ech_w, u.name
             FROM records r JOIN record_units ru ON ru.rid=r.rid AND ru.placing=1 AND ru.sub=0 JOIN units u ON u.id=ru.unit_id
             JOIN record_places rp ON rp.rid=r.rid AND rp.role IN ('pl','to')
             WHERE r.superseded=0 AND r.type IN ('pos','mv','eng') AND rp.lat IS NOT NULL AND rp.acc_m <= ?
               AND r.d GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'""" + (" AND r.d>=?" if frm else "") + (" AND r.d<=?" if to else "")
    params = [max_acc] + ([frm] if frm else []) + ([to] if to else [])
    grp = defaultdict(list)
    for r in con.execute(sql, params):
        grp[(r["unit_id"], r["d"])].append(r)
    if sents:   # pseudo-records: stated single-day sentences naming exactly one unit and one place (acc-limited)
        w, p = _win(frm, to)
        q2 = f"""SELECT s.src, s.n, s.date_lo AS d, mu.id AS unit_id, u.ech_w, u.name, pl.name AS raw, pl.lat, pl.lon, pl.acc_m
                 FROM sentences s JOIN mentions mu ON mu.src=s.src AND mu.n=s.n AND mu.kind='unit' AND mu.conf IN ('h','m')
                 JOIN units u ON u.id=mu.id JOIN mentions mp ON mp.src=s.src AND mp.n=s.n AND mp.kind='place' AND mp.conf IN ('h','m')
                 JOIN places pl ON pl.id=mp.id AND pl.acc_m<=?
                 WHERE s.date_basis='stated' AND s.date_lo=s.date_hi{w}
                 AND (SELECT count(DISTINCT id) FROM mentions x WHERE x.src=s.src AND x.n=s.n AND x.kind='unit' AND x.conf IN ('h','m'))=1
                 AND (SELECT count(DISTINCT id) FROM mentions x WHERE x.src=s.src AND x.n=s.n AND x.kind='place' AND x.conf IN ('h','m'))=1"""
        for r in con.execute(q2, [max_acc] + p):
            grp[(r["unit_id"], r["d"])].append({"rid": f"sent:{r['src']}:{r['n']}", "src": r["src"], "type": "sent", "d": r["d"], "t": None, "s": f"[{r['n']}]",
                                                "unit_id": r["unit_id"], "raw": r["raw"], "lat": r["lat"], "lon": r["lon"], "acc_m": r["acc_m"], "ech_w": r["ech_w"], "name": r["name"]})
    out = []
    for (uid, d), L in grp.items():
        best = None
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                a, b = L[i], L[j]
                if (a["src"] == b["src"] and not same_src) or a["rid"] == b["rid"]:
                    continue
                dist = hav(a["lat"], a["lon"], b["lat"], b["lon"])
                if dist > km and (best is None or dist > best[0]):
                    best = (dist, a, b)
        if best:
            dist, a, b = best
            out.append(dict(unit=uid, name=a["name"], d=d, km=round(dist, 1), ech=a["ech_w"],
                            a=dict(rid=a["rid"], src=a["src"], type=a["type"], t=a["t"], place=a["raw"], s=a["s"]),
                            b=dict(rid=b["rid"], src=b["src"], type=b["type"], t=b["t"], place=b["raw"], s=b["s"])))
    out.sort(key=lambda x: (-x["km"] * (1 + 0.1 * x["ech"])))
    return out[:limit] if limit else out


# ---------------------------------------------------------------------------------------------------- ctx
def ctx(con, src, n, k=5):
    rows = con.execute("SELECT * FROM sentences WHERE src=? AND n BETWEEN ? AND ? ORDER BY n", (src, n - 3 * k, n + 3 * k)).fetchall()
    idx = [i for i, r in enumerate(rows) if r["n"] == n]
    if not idx:
        raise SystemExit(f"no sentence {src}:{n}")
    i = idx[0]
    sel = rows[max(0, i - k):i + k + 1]
    out = []
    for r in sel:
        d = sent_row(r)
        d["records"] = _rec_marks(con, r["src"], r["n"])
        d["mentions"] = [f"{m['kind'][0]}:{m['id']}" for m in con.execute("SELECT kind,id FROM mentions WHERE src=? AND n=? AND conf!='p' ORDER BY start", (r["src"], r["n"]))]
        d["focus"] = r["n"] == n
        out.append(d)
    return dict(heading=rows[i]["heading"], chunk=rows[i]["chunk_id"], sentences=out)


# ---------------------------------------------------------------------------------------------------- CLI
def main(argv=None):
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true")
    common.add_argument("--db", default=DB)
    common.add_argument("--full", action="store_true", help="do not trim sentence text")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, **kw):
        sp = sub.add_parser(name, parents=[common], **kw)
        return sp

    def window(sp):
        sp.add_argument("--from", dest="frm")
        sp.add_argument("--to")
    sp = add("text"); sp.add_argument("query"); sp.add_argument("--src"); window(sp); sp.add_argument("-n", type=int, default=20)
    sp = add("unit"); sp.add_argument("unit"); window(sp); sp.add_argument("--unextracted", action="store_true"); sp.add_argument("--persons", action="store_true"); sp.add_argument("-n", type=int, default=100)
    sp = add("near"); sp.add_argument("place"); sp.add_argument("--km", type=float, default=10); window(sp); sp.add_argument("--side", choices="JC"); sp.add_argument("-n", type=int, default=30)
    sp = add("gaps"); sp.add_argument("--side", choices="JC"); window(sp); sp.add_argument("--src"); sp.add_argument("-n", type=int, default=40); sp.add_argument("--max-per-unit", type=int); sp.add_argument("--no-plans", action="store_true", help="drop sentences with plan/order/intention words")
    sp = add("conflicts"); window(sp); sp.add_argument("--km", type=float, default=30); sp.add_argument("-n", type=int, default=30); sp.add_argument("--same-src", action="store_true"); sp.add_argument("--sents", action="store_true", help="also use single-unit single-place stated-date sentences")
    sp = add("ctx"); sp.add_argument("src"); sp.add_argument("n", type=int); sp.add_argument("-k", type=int, default=5)
    a = ap.parse_args(argv)
    if not os.path.exists(a.db):
        raise SystemExit("no database: run python3 search/build_index.py")
    con = connect(a.db)
    J = lambda o: print(json.dumps(o, ensure_ascii=False, indent=1))
    if a.cmd == "text":
        r = text_search(con, a.query, a.src, a.frm, a.to, a.n)
        if a.json:
            return J(r)
        for d in r:
            print(fmt_sent(d, full=a.full))
    elif a.cmd == "unit":
        ids = find_units(con, a.unit)
        if not ids:
            raise SystemExit("no such unit")
        if len(ids) > 3 and not con.execute("SELECT 1 FROM units WHERE id=?", (a.unit,)).fetchone():
            print("several units match; using the 3 most senior:", ", ".join(ids[:8]), file=sys.stderr)
            ids = ids[:3]
        r = unit_sentences(con, ids, a.frm, a.to, a.unextracted, a.persons, a.n)
        if a.json:
            return J(r)
        print(f"# {', '.join(ids)}: {len(r)} sentences (* = record places the unit)")
        for d in r:
            print(fmt_sent(d, full=a.full), f"  «{d['surface']}»")
            print(fmt_marks(d["records"]))
    elif a.cmd == "near":
        r = near(con, a.place, a.km, a.frm, a.to, a.side, a.n)
        if a.json:
            return J(r)
        print(f"# within {a.km} km of {r['centre']} ({r['lat']:.3f},{r['lon']:.3f}): {r['places']} gazetteer places")
        print("## placing records")
        for x in r["records"]:
            print(f"{x['d'] or '-'} {x['rid']} {x['type']} {','.join(x['units'])} @ {x['place']} ({x['km']} km) {x['src']}{x['s']}")
        print("## sentences")
        for d in r["sentences"]:
            print(fmt_sent(d, full=a.full), "  places:", "; ".join(d["places"]), " units:", ",".join(d["units"]))
    elif a.cmd == "gaps":
        r = gaps(con, a.side, a.frm, a.to, a.src, a.n, a.max_per_unit, no_plans=a.no_plans)
        if a.json:
            return J([{k: v for k, v in e.items() if not k.startswith("_")} for e in r])
        for e in r:
            us = "; ".join(f"{u}«{v[2]}»" for u, v in list(e["units"].items())[:4])
            ps = "; ".join(v[0] for v in list(e["places"].values())[:4])
            print(f"{e['score']:5.2f}{' P' if e['plan'] else '  '} {fmt_sent(e, full=a.full)}\n      units: {us} | places: {ps}")
            if e["records"]:
                print(fmt_marks(e["records"]))
    elif a.cmd == "conflicts":
        r = conflicts(con, a.frm, a.to, a.km, same_src=a.same_src, limit=a.n, sents=a.sents)
        if a.json:
            return J(r)
        for c in r:
            print(f"{c['d']} {c['unit']} {c['km']} km: {c['a']['src']}{c['a']['s']} {c['a']['type']} {c['a']['place']!r} ({c['a']['rid']}) vs {c['b']['src']}{c['b']['s']} {c['b']['type']} {c['b']['place']!r} ({c['b']['rid']})")
    elif a.cmd == "ctx":
        r = ctx(con, a.src, a.n, a.k)
        if a.json:
            return J(r)
        print(f"# {a.src} chunk {r['chunk']}  heading: {r['heading']}")
        for d in r["sentences"]:
            print(("=> " if d["focus"] else "   ") + fmt_sent(d, full=True), "  {" + " ".join(d["mentions"]) + "}")
            if d["records"]:
                print(fmt_marks(d["records"]))


if __name__ == "__main__":
    main()
