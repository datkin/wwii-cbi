#!/usr/bin/env python3
"""Query the corpus index (search/corpus.sqlite). See search/README.md.

  q.py text "<fts query>" [--src S] [--from D --to D] [-n 20] [--books-only]   # book sentences, then document passages
  q.py doc "<fts query>" [--src PREFIX] [--from D --to D] [-n 20]             # document passages only (awm52:, jacar:, uk_ind:, text:)
  q.py unit <unit_id|name> [--from D --to D] [--unextracted] [--books-only]
  q.py near <place|lat,lon> --km K [--precise|--include-vague] [--by-date] [--from D --to D] [--side J|C] [--books-only]   # acc_m circles, precise first
  q.py in <region_or_place_id> [--from D --to D] [--side J|C] [--books-only]      # everything tagged with a place whose part_of chain includes it
  q.py gaps [--side J|C] [--from D --to D] [--src S]
  q.py conflicts [--from D --to D] [--km 30]
  q.py ctx <src> <n> [-k 5]
Add --json for machine output. Importable: text_search, doc_search, unit_sentences, unit_docs, near, gaps, conflicts, ctx.
"""
import argparse
import json
import math
import os
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DB, connect, hav, circle_overlap  # noqa: E402
from kanji_fold import fold  # noqa: E402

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
    return [sent_row(r) for r in _fts(con, sql, query, params + [n])]



# ---------------------------------------------------------------------------------------------------- documents
def _terms(query):
    return [a or b for a, b in re.findall(r'"([^"]+)"|(\S+)', query) if (a or b).upper() not in ("AND", "OR", "NOT")]


def _fts(con, sql, query, params):
    """Run an FTS5 MATCH query; a query that is not valid FTS syntax is retried as one quoted phrase. The trigram tokenizer cannot
    match a term shorter than 3 characters (two-kanji words such as 戦車), so such a query becomes an AND of LIKE '%term%' scans."""
    query = fold(query)   # same folding as the indexed text_f / heading_f columns
    terms = _terms(query)
    if terms and min(len(t) for t in terms) < 3:
        tab, alias = re.search(r"JOIN (\w+) (\w+) ON", sql).groups()
        like = " AND ".join(f"{alias}.text_f LIKE ?" for _ in terms)
        sql2 = re.sub(r"FROM \w+_fts f JOIN (\w+ \w+) ON \S+", r"FROM \1", sql).replace(r"bm25(" + tab + "_fts)", "0")
        sql2 = re.sub(r"WHERE \w+_fts MATCH \?", "WHERE " + like, sql2)
        return con.execute(sql2, [f"%{t}%" for t in terms] + params).fetchall()
    try:
        return con.execute(sql, [query] + params).fetchall()
    except sqlite3.OperationalError:
        return con.execute(sql, ['"' + query.replace('"', '""') + '"'] + params).fetchall()


def snippet(text, query, width=240):
    """Text around the first query term found (case-insensitive), whitespace collapsed."""
    t = " ".join(text.split())
    terms = _terms(fold(query))
    tf = fold(t).lower()   # folded copy has the same length, so offsets carry over to the original text
    hits = [i for i in (tf.find(x.lower()) for x in terms) if i >= 0]
    i = max(0, min(hits) - width // 3) if hits else 0
    out = t[i:i + width]
    return ("…" if i else "") + out + ("…" if i + width < len(t) else "")


def doc_row(r):
    return dict(id=r["id"], src=r["src"], path=r["path"], item=r["item"], ref=r["ref"], frame_or_page=r["frame_or_page"], date_lo=r["date_lo"],
                date_hi=r["date_hi"], date_basis=r["date_basis"], lang=r["lang"], heading=r["heading"], text=r["text"])


def doc_search(con, query, src=None, frm=None, to=None, n=20):
    """Document passages matching an FTS5 (trigram) query; src is a prefix ('jacar:', 'awm52:2-29Bn')."""
    w, p = _win(frm, to, "d")
    extra = (" AND d.src LIKE ?" if src else "") + w
    params = ([src + "%"] if src else []) + p + [n]
    sql = f"""SELECT d.*, bm25(doc_passages_fts) AS score FROM doc_passages_fts f JOIN doc_passages d ON d.id=f.rowid
              WHERE doc_passages_fts MATCH ?{extra} ORDER BY score LIMIT ?"""
    out = []
    for r in _fts(con, sql, query, params):
        d = doc_row(r)
        d["snippet"] = snippet(r["text"], query)
        out.append(d)
    return out


def unit_docs(con, unit_ids, frm=None, to=None, persons=False, limit=None):
    """Document passages with a mention of one of the units."""
    w, p = _win(frm, to, "d")
    ph = ",".join("?" * len(unit_ids))
    sql = f"""SELECT d.*, m.id AS uid, group_concat(DISTINCT m.surface) AS surf FROM doc_mentions m JOIN doc_passages d ON d.id=m.pid
              WHERE m.kind='unit' AND m.id IN ({ph}){'' if persons else " AND m.conf!='p'"}{w}
              GROUP BY d.id, m.id ORDER BY d.date_lo IS NULL, d.date_lo, d.src, d.id{' LIMIT ?' if limit else ''}"""
    out = []
    for r in con.execute(sql, list(unit_ids) + p + ([limit] if limit else [])):
        d = doc_row(r)
        d.update(unit=r["uid"], surface=r["surf"], snippet=snippet(r["text"], f'"{r["surf"].split(",")[0]}"'))
        out.append(d)
    return out


def near_docs(con, pl, frm=None, to=None, side=None, by_score=True):
    """Document passages naming a place of pl ({place id: (km, name)}); with side, only those that also name a unit of that side."""
    w, p = _win(frm, to, "d")
    ph = ",".join("?" * len(pl))
    sql = f"""SELECT d.*, group_concat(DISTINCT m.id) AS pids FROM doc_mentions m JOIN doc_passages d ON d.id=m.pid
              WHERE m.kind='place' AND m.id IN ({ph}){w} GROUP BY d.id ORDER BY d.date_lo IS NULL, d.date_lo, d.src, d.id"""
    out = []
    for r in con.execute(sql, list(pl) + p):
        us = [(x["id"], x["side"]) for x in con.execute(
            "SELECT DISTINCT m.id, u.side FROM doc_mentions m JOIN units u ON u.id=m.id WHERE m.kind='unit' AND m.conf!='p' AND m.pid=?", (r["id"],))]
        if side and not any(s == side for _, s in us):
            continue
        d = doc_row(r)
        d["places"] = [f"{pl[i][1]} {_plabel(pl[i])}" for i in r["pids"].split(",")]
        d["units"] = [u for u, s in us if not side or s == side]
        d["snippet"] = snippet(r["text"], " ".join(f'"{pl[i][1]}"' for i in r["pids"].split(",")))
        d["score"] = max(pl[i][3] for i in r["pids"].split(","))
        d["vague"] = all(pl[i][4] for i in r["pids"].split(","))
        out.append(d)
    out.sort(key=lambda d: (d["vague"], -d["score"]) if by_score else (0,))
    return out


def fmt_doc(d, width=240, full=False):
    where = " ".join(x for x in (d["ref"] and d["ref"].split(";")[0], d["frame_or_page"]) if x)
    t = " ".join(d["text"].split()) if full else d.get("snippet") or snippet(d["text"], "", width)
    basis = f" {d['date_basis'][:3]}" if d.get("date_basis") and d.get("date_lo") else ""
    return f"{d['src']}#{d['id']} {where} [{fmt_date(d)}{basis}] {(d['heading'] or '')[:70]}\n      {t}"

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


CAP_KM = 50.0      # mention radius cap for scoring
VAGUE_X = 5.0      # a mention is "vague" when its (uncapped) radius > VAGUE_X * query radius
MIN_R_KM = 0.05


def _plabel(v):
    return v[5] if v[5] else f"{v[0]:.0f}km" + (" VAGUE" if v[4] else "")


def place_circles(con, lat, lon, km, precise=False):
    """{place id: (dist_km, name, acc_km, score, vague, '')} for gazetteer places whose acc_m circle (capped at CAP_KM) meets the query circle.
    score = overlap area / mention-circle area (1.0 = mention wholly inside the query circle); vague = uncapped radius > VAGUE_X x km."""
    out = {}
    for r in con.execute("SELECT id, name, lat, lon, acc_m FROM places WHERE lat IS NOT NULL"):
        d = hav(lat, lon, r["lat"], r["lon"])
        acc = (r["acc_m"] if r["acc_m"] is not None else 1000.0) / 1000
        v = _circ_hit(d, km, acc)
        if v and not (precise and v[1]):
            out[r["id"]] = (d, r["name"], acc, v[0], v[1], "")
    return out


def _circ_hit(d, km, acc):
    """(score, vague) if the mention circle (radius acc km, capped) meets the query circle (km) at centre distance d, else None."""
    r = min(max(acc, MIN_R_KM), CAP_KM)
    if d > km + r:
        return None
    return circle_overlap(d, km, r) / (math.pi * r * r), acc > VAGUE_X * km


def _sentences_for(con, pl, frm, to, side):
    ph = ",".join("?" * len(pl))
    w, p = _win(frm, to)
    sql = f"""SELECT s.*, group_concat(DISTINCT m.id) AS pids FROM mentions m JOIN sentences s ON s.src=m.src AND s.n=m.n
              WHERE m.kind='place' AND m.id IN ({ph}){w} GROUP BY s.src, s.n"""
    out = []
    for r in con.execute(sql, list(pl) + p):
        us = [(x["id"], x["side"]) for x in con.execute(
            "SELECT DISTINCT m.id, u.side FROM mentions m JOIN units u ON u.id=m.id WHERE m.kind='unit' AND m.conf!='p' AND m.src=? AND m.n=?", (r["src"], r["n"]))]
        if side and not any(s == side for _, s in us):
            continue
        ids = r["pids"].split(",")
        d = sent_row(r)
        d["places"] = [f"{pl[i][1]} {_plabel(pl[i])}" for i in ids]
        d["units"] = [u for u, s in us if not side or s == side]
        d["score"] = max(pl[i][3] for i in ids)
        d["vague"] = all(pl[i][4] for i in ids)
        out.append(d)
    return out


def _rank(items, key_date, by_score=True):
    if by_score:
        items.sort(key=lambda x: (x.get("vague", False), -x.get("score", 0), key_date(x) or "9"))
    else:
        items.sort(key=lambda x: key_date(x) or "9")
    return items


def _finish(out, limit):
    if limit:
        for k in ("sentences", "records", "docs"):
            if k in out:
                out[k] = out[k][:limit]
    return out


def near(con, arg, km, frm=None, to=None, side=None, limit=None, docs=True, precise=False, by_score=True):
    """Place mentions are circles of radius acc_m (capped CAP_KM); a mention matches when its circle meets the query circle.
    Precise hits (score = overlap / mention area) first; vague mentions (radius > 5x km) flagged and last, or dropped with precise=True."""
    lat, lon, label = resolve_point(con, arg)
    pl = place_circles(con, lat, lon, km, precise)
    out = {"centre": label, "lat": lat, "lon": lon, "km": km, "places": len(pl), "records": [], "sentences": []}
    if docs:
        out["docs"] = []
    if not pl:
        return out
    out["sentences"] = _rank(_sentences_for(con, pl, frm, to, side), lambda d: d["date_lo"], by_score)
    sql = """SELECT r.rid, r.type, r.d, r.u, r.src, r.s, rp.raw, rp.lat, rp.lon, rp.acc_m, group_concat(DISTINCT ru.unit_id) AS uids
              FROM record_places rp JOIN records r ON r.rid=rp.rid AND r.superseded=0 JOIN record_units ru ON ru.rid=r.rid AND ru.placing=1
              WHERE rp.lat IS NOT NULL AND r.type IN ('pos','mv','eng','ord') GROUP BY r.rid, rp.raw"""
    for r in con.execute(sql):
        dkm = hav(lat, lon, r["lat"], r["lon"])
        v = _circ_hit(dkm, km, (r["acc_m"] if r["acc_m"] is not None else 1000) / 1000)
        if not v or (precise and v[1]):
            continue
        if (frm and (not r["d"] or r["d"] < frm)) or (to and (not r["d"] or r["d"] > to)):
            continue
        uids = [u for u in r["uids"].split(",") if not side or u.startswith(side + "_")]
        if uids:
            out["records"].append(dict(rid=r["rid"], type=r["type"], d=r["d"], units=uids, place=r["raw"], km=round(dkm, 1), src=r["src"], s=r["s"],
                                       score=v[0], vague=v[1]))
    _rank(out["records"], lambda x: x["d"], by_score)
    if docs:
        out["docs"] = near_docs(con, pl, frm, to, side, by_score)
        if by_score is False:
            out["docs"].sort(key=lambda d: d["date_lo"] or "9")
    return _finish(out, limit)


# ---------------------------------------------------------------------------------------------------- in (regions)
def resolve_target(con, arg):
    """-> (id, label, kind): a region id/name, else a place id/name."""
    r = con.execute("SELECT id, name, kind FROM regions WHERE id=? OR lower(name)=lower(?)", (arg, arg)).fetchone()
    if r:
        return r["id"], r["name"], "region:" + r["kind"]
    r = con.execute("SELECT id, name, kind FROM places WHERE id=? OR lower(name)=lower(?)", (arg, arg)).fetchone() or \
        con.execute("SELECT id, name, kind FROM places WHERE name LIKE ? OR alt LIKE ? ORDER BY n_refs DESC", (f"%{arg}%", f"%{arg}%")).fetchone()
    if not r:
        raise SystemExit(f"no region or place matches {arg!r}")
    return r["id"], r["name"], r["kind"]


def members_of(con, target):
    """{place id: tag}: the place itself ('self'), every place whose part_of chain includes target ('in', or 'border' when some link is near_border),
    and, for areas, the places inside the area circle ('in-area')."""
    par = defaultdict(list)
    cont = []
    for r in con.execute("SELECT place_id, parent_id, relation FROM place_parents"):
        if r["relation"] == "contains":
            if r["place_id"] == target:
                cont.append(r["parent_id"])
        else:
            par[r["place_id"]].append((r["parent_id"], r["relation"] == "near_border"))
    out = {}
    for pid in list(par):
        seen = {}                      # ancestor -> reached only through a border link?
        stack = [(pid, False)]
        while stack:
            x, b = stack.pop()
            for q, qb in par.get(x, ()):
                nb = b or qb
                if q not in seen or (seen[q] and not nb):
                    seen[q] = nb
                    stack.append((q, nb))
        if target in seen:
            out[pid] = "border" if seen[target] else "in"
    for m in cont:
        out.setdefault(m, "in-area")
    if con.execute("SELECT 1 FROM places WHERE id=?", (target,)).fetchone():
        out[target] = "self"
    return out


def in_region(con, arg, frm=None, to=None, side=None, limit=None, docs=True):
    tid, label, kind = resolve_target(con, arg)
    mem = members_of(con, tid)
    known = {r["id"]: r["name"] for r in con.execute("SELECT id, name FROM places")}
    mem = {k: v for k, v in mem.items() if k in known}
    pl = {k: (0.0, known[k], 0.0, 1.0 if v in ("self", "in", "in-area") else 0.5, False, v) for k, v in mem.items()}
    out = {"target": tid, "label": label, "kind": kind, "places": len(pl), "records": [], "sentences": []}
    if docs:
        out["docs"] = []
    if not pl:
        return out
    out["sentences"] = _rank(_sentences_for(con, pl, frm, to, side), lambda d: d["date_lo"])
    sql = f"""SELECT r.rid, r.type, r.d, r.u, r.src, r.s, rp.raw, rp.place_id, group_concat(DISTINCT ru.unit_id) AS uids
              FROM record_places rp JOIN records r ON r.rid=rp.rid AND r.superseded=0 JOIN record_units ru ON ru.rid=r.rid AND ru.placing=1
              WHERE rp.place_id IN ({','.join('?' * len(pl))}) AND r.type IN ('pos','mv','eng','ord') GROUP BY r.rid, rp.raw"""
    for r in con.execute(sql, list(pl)):
        if (frm and (not r["d"] or r["d"] < frm)) or (to and (not r["d"] or r["d"] > to)):
            continue
        uids = [u for u in r["uids"].split(",") if not side or u.startswith(side + "_")]
        if uids:
            out["records"].append(dict(rid=r["rid"], type=r["type"], d=r["d"], units=uids, place=r["raw"], via=r["place_id"], tag=mem[r["place_id"]],
                                       src=r["src"], s=r["s"], score=pl[r["place_id"]][3], vague=False))
    _rank(out["records"], lambda x: x["d"])
    if docs:
        out["docs"] = near_docs(con, pl, frm, to, side)
    return _finish(out, limit)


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
    def books(sp):
        sp.add_argument("--books-only", action="store_true", help="book sentences only, no document passages (the old behaviour)")
    sp = add("text"); sp.add_argument("query"); sp.add_argument("--src"); window(sp); sp.add_argument("-n", type=int, default=20); books(sp)
    sp = add("doc"); sp.add_argument("query"); sp.add_argument("--src", help="src prefix: awm52:, jacar:, jacar:bakri, uk_ind:, text:"); window(sp); sp.add_argument("-n", type=int, default=20)
    sp = add("unit"); sp.add_argument("unit"); window(sp); sp.add_argument("--unextracted", action="store_true"); sp.add_argument("--persons", action="store_true"); sp.add_argument("-n", type=int, default=100); books(sp)
    sp = add("near"); sp.add_argument("place"); sp.add_argument("--km", type=float, default=10); window(sp); sp.add_argument("--side", choices="JC"); sp.add_argument("-n", type=int, default=30); books(sp)
    sp.add_argument("--precise", action="store_true", help="drop vague mentions (radius > 5x --km)")
    sp.add_argument("--include-vague", action="store_true", help="keep vague mentions, flagged and ranked last (the default)")
    sp.add_argument("--by-date", action="store_true", help="order by date instead of precision")
    sp = add("in"); sp.add_argument("place", help="region id/name (johore, singapore_island, malaya, siam_south ...) or place id"); window(sp); sp.add_argument("--side", choices="JC"); sp.add_argument("-n", type=int, default=30); books(sp)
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
        if a.books_only:
            return J(r) if a.json else [print(fmt_sent(d, full=a.full)) for d in r]
        dr = doc_search(con, a.query, a.src, a.frm, a.to, a.n)
        if a.json:
            return J(dict(sentences=r, docs=dr))
        print(f"## book sentences ({len(r)})")
        for d in r:
            print(fmt_sent(d, full=a.full))
        print(f"## document passages ({len(dr)})")
        for d in dr:
            print(fmt_doc(d, full=a.full))
    elif a.cmd == "doc":
        r = doc_search(con, a.query, a.src, a.frm, a.to, a.n)
        if a.json:
            return J(r)
        for d in r:
            print(fmt_doc(d, full=a.full))
    elif a.cmd == "unit":
        ids = find_units(con, a.unit)
        if not ids:
            raise SystemExit("no such unit")
        if len(ids) > 3 and not con.execute("SELECT 1 FROM units WHERE id=?", (a.unit,)).fetchone():
            print("several units match; using the 3 most senior:", ", ".join(ids[:8]), file=sys.stderr)
            ids = ids[:3]
        r = unit_sentences(con, ids, a.frm, a.to, a.unextracted, a.persons, a.n)
        dr = [] if a.books_only else unit_docs(con, ids, a.frm, a.to, a.persons, a.n)
        if a.json:
            return J(r if a.books_only else dict(sentences=r, docs=dr))
        print(f"# {', '.join(ids)}: {len(r)} sentences (* = record places the unit)")
        for d in r:
            print(fmt_sent(d, full=a.full), f"  «{d['surface']}»")
            print(fmt_marks(d["records"]))
        if not a.books_only:
            print(f"## document passages ({len(dr)}; no records are extracted from these)")
            for d in dr:
                print(fmt_doc(d, full=a.full), f"  «{d['surface']}»")
    elif a.cmd == "near":
        if a.precise and a.include_vague:
            raise SystemExit("--precise and --include-vague are mutually exclusive")
        r = near(con, a.place, a.km, a.frm, a.to, a.side, a.n, docs=not a.books_only, precise=a.precise, by_score=not a.by_date)
        if a.json:
            return J(r)
        print(f"# circles meeting {a.km} km of {r['centre']} ({r['lat']:.3f},{r['lon']:.3f}): {r['places']} gazetteer places; precise first, VAGUE = mention radius > 5x {a.km} km")
        print("## placing records")
        for x in r["records"]:
            print(f"{x['d'] or '-'} {x['rid']} {x['type']} {','.join(x['units'])} @ {x['place']} ({x['km']} km{' VAGUE' if x['vague'] else ''}) {x['src']}{x['s']}")
        print("## sentences")
        for d in r["sentences"]:
            print(fmt_sent(d, full=a.full), "  places:", "; ".join(d["places"]), " units:", ",".join(d["units"]))
        if "docs" in r:
            print("## document passages")
            for d in r["docs"]:
                print(fmt_doc(d, full=a.full), "\n      places:", "; ".join(d["places"]), " units:", ",".join(d["units"]))
    elif a.cmd == "in":
        r = in_region(con, a.place, a.frm, a.to, a.side, a.n, docs=not a.books_only)
        if a.json:
            return J(r)
        print(f"# in {r['label']} [{r['target']}, {r['kind']}]: {r['places']} gazetteer places (tags: self, in, border = only via a near_border link, in-area = inside an area circle)")
        print("## placing records")
        for x in r["records"]:
            print(f"{x['d'] or '-'} {x['rid']} {x['type']} {','.join(x['units'])} @ {x['place']} [{x['via']} {x['tag']}] {x['src']}{x['s']}")
        print("## sentences")
        for d in r["sentences"]:
            print(fmt_sent(d, full=a.full), "  places:", "; ".join(d["places"]), " units:", ",".join(d["units"]))
        if "docs" in r:
            print("## document passages")
            for d in r["docs"]:
                print(fmt_doc(d, full=a.full), "\n      places:", "; ".join(d["places"]), " units:", ",".join(d["units"]))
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
