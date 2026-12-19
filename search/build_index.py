#!/usr/bin/env python3
"""Build search/corpus.sqlite from the segmented source corpus + extracted records + unit/place tables.

    python3 search/build_index.py            # about 5 seconds for the books, plus the docs layer (search/docs.py)
    python3 search/build_index.py --cands    # + noisy phrase-pattern unit mentions via units/build_aliases rules (about 2.5 minutes)

Read-only on extract/, units/ and map/campaign/ (units/runs_io.materialise writes its usual git-ignored units/_runs/ shadow copies).
"""
import csv
import glob
import json
import os
import re
import sys
import time
from collections import defaultdict
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import docs  # noqa: E402
from kanji_fold import fold  # noqa: E402
import ja_units  # noqa: E402
from common import DB, ROOT, SEG, WIN_HI, WIN_LO, has_month, hav, is_heading, iso, parse_dates, tokens  # noqa: E402

sys.path.insert(0, os.path.join(ROOT, "units"))
import runs_io  # noqa: E402
from resolve import Resolver  # noqa: E402

CARRY_N = 30        # carry an explicit date forward at most this many sentence numbers
CARRY_PLUS = 2      # carried window = [last_lo, last_hi + CARRY_PLUS days]
UNIT_SKIP_METHODS = {"nonunit", "anaphoric", "unresolved", "generic"}
PLACE_STOP = {  # one-word place names that are ordinary English / road names: not tagged
    "ledge", "rest", "road", "bridge", "gap", "camp", "hill", "island", "river", "point", "line", "town", "port", "gate", "pass", "head",
    "thomson", "alexandra", "racecourse", "jabor", "malaya", "kedah", "perak", "johore", "selangor", "pahang", "siam", "borneo", "java",
    "sumatra", "india", "burma", "china", "japan", "australia", "kelantan", "negri", "malacca", "penang", "mersing",
}
PLACE_BIG = {"state", "island", "area"}   # kinds kept as mentions but conf 'l' (not used by `gaps`)
ECH_W = {"army_group": 6, "army": 6, "fleet": 5, "corps": 5, "div": 5, "command": 5, "fortress": 4, "bde": 4, "regt": 4, "grp": 4,
         "group": 4, "force": 3.5, "bn": 3, "hq": 3, "sqn": 2, "det": 2, "coy": 1, "bty": 1}
MAX_DATE_WINDOW = 10   # days; wider windows are kept in the table but `gaps` ignores them
SCHEMA = """
CREATE TABLE sentences(src TEXT, n INTEGER, text TEXT, page TEXT, chunk_id TEXT, heading TEXT, date_lo TEXT, date_hi TEXT, date_basis TEXT, is_heading INTEGER, text_f TEXT, PRIMARY KEY(src,n));
CREATE TABLE mentions(src TEXT, n INTEGER, kind TEXT, id TEXT, surface TEXT, conf TEXT, method TEXT, start INTEGER);
CREATE TABLE records(rid TEXT PRIMARY KEY, file TEXT, line INTEGER, type TEXT, src TEXT, s TEXT, d TEXT, dq TEXT, t TEXT, u TEXT, pl TEXT,
  unit_ids TEXT, place_ids TEXT, side TEXT, superseded INTEGER, conf TEXT);
CREATE TABLE record_sents(rid TEXT, src TEXT, n INTEGER);
CREATE TABLE record_units(rid TEXT, unit_id TEXT, role TEXT, placing INTEGER, sub INTEGER);
CREATE TABLE record_places(rid TEXT, role TEXT, raw TEXT, place_id TEXT, lat REAL, lon REAL, acc_m INTEGER, relation TEXT);
CREATE TABLE dispositions(unit_id TEXT, from_date TEXT, to_date TEXT, place TEXT, lat REAL, lon REAL, acc_m REAL, frontage_m TEXT, basis TEXT, src TEXT, conf TEXT, note TEXT);
CREATE TABLE regions(id TEXT PRIMARY KEY, name TEXT, kind TEXT, parent TEXT, source TEXT, note TEXT, geojson TEXT);
CREATE TABLE place_parents(place_id TEXT, parent_id TEXT, relation TEXT, method TEXT);
CREATE INDEX i_pp ON place_parents(place_id);
CREATE INDEX i_pp2 ON place_parents(parent_id);
CREATE TABLE places(id TEXT PRIMARY KEY, name TEXT, alt TEXT, kind TEXT, lat REAL, lon REAL, acc_m REAL, n_refs INTEGER);
CREATE TABLE units(id TEXT PRIMARY KEY, side TEXT, short TEXT, name TEXT, echelon TEXT, type TEXT, parent TEXT, ech_w REAL);
CREATE TABLE oob_timeline(unit_id TEXT, parent_id TEXT, rel TEXT, from_date TEXT, to_date TEXT, src TEXT, conf TEXT, note TEXT);
CREATE TABLE meta(k TEXT, v TEXT);
CREATE TABLE doc_passages(id INTEGER PRIMARY KEY, src TEXT, path TEXT, item TEXT, ref TEXT, frame_or_page TEXT, date_lo TEXT, date_hi TEXT,
  lang TEXT, heading TEXT, text TEXT, date_basis TEXT, heading_f TEXT, text_f TEXT);
CREATE TABLE doc_mentions(pid INTEGER, kind TEXT, id TEXT, surface TEXT, conf TEXT, method TEXT, start INTEGER);
"""
INDEXES = """
CREATE INDEX i_sent_date ON sentences(date_lo, date_hi);
CREATE INDEX i_ment ON mentions(kind, id);
CREATE INDEX i_ment_s ON mentions(src, n);
CREATE INDEX i_rs ON record_sents(src, n);
CREATE INDEX i_rs_r ON record_sents(rid);
CREATE INDEX i_ru ON record_units(unit_id);
CREATE INDEX i_ru_r ON record_units(rid);
CREATE INDEX i_rp ON record_places(rid);
CREATE INDEX i_rec_d ON records(d);
CREATE INDEX i_doc_src ON doc_passages(src);
CREATE INDEX i_doc_date ON doc_passages(date_lo, date_hi);
CREATE INDEX i_dm ON doc_mentions(kind, id);
CREATE INDEX i_dm_p ON doc_mentions(pid);
"""


def log(*a):
    print(f"[{time.time() - T0:6.1f}s]", *a, flush=True)


T0 = time.time()
USE_CANDS = "--cands" in sys.argv


# ------------------------------------------------------------------------------------------------ sentences
def src_of(fname):
    b = os.path.basename(fname).split(".")[0]
    return b.rsplit("_", 1)[0] if "_" in b else b


def cited_dates():
    """{(src, n): set of date} from the dates of the live records citing each sentence (extraction read the sentence in context, so its day
    is more reliable than the bare-day heuristic of common.parse_dates)."""
    out = defaultdict(set)
    for x in read_records():
        r = x["rec"]
        d = r.get("d")
        if x["sup"] or r.get("x_drop") or not d or not re.match(r"^\d{4}-\d\d-\d\d$", d):
            continue
        try:
            dd = date.fromisoformat(d)
        except ValueError:
            continue
        for n in r.get("s") or []:
            out[(r.get("src"), n)].add(dd)
    return out


DATE_FIXED = []   # (src, n, parsed, record-informed) bare-day sentences whose month was taken from the citing records


def load_sentences():
    cited = cited_dates()
    by = defaultdict(list)
    chunks = defaultdict(list)
    for f in sorted(glob.glob(os.path.join(SEG, "*.sents.jsonl"))):
        src = src_of(f)
        for ln in open(f):
            if ln.strip():
                r = json.loads(ln)
                by[src].append(r)
    for f in sorted(glob.glob(os.path.join(SEG, "*.chunks.jsonl"))):
        for ln in open(f):
            if ln.strip():
                c = json.loads(ln)
                chunks[c["src"]].append((c["s"][0], c["s"][1], c["chunk"]))
    rows = []
    for src, L in by.items():
        L.sort(key=lambda r: r["n"])
        ch = sorted(chunks[src])
        ci = 0
        last = None            # (lo, hi, n) last explicit date window
        head = None            # current heading text
        hrange = None          # (lo, hi) dated heading in force
        for r in L:
            n, t = r["n"], r["t"]
            while ci < len(ch) and ch[ci][1] < n:
                ci += 1
            chunk = ch[ci][2] if ci < len(ch) and ch[ci][0] <= n <= ch[ci][1] else None
            hd = is_heading(t)
            ref = (last[0], last[1]) if last and n - last[2] <= CARRY_N else hrange
            ds = parse_dates(t, ref)
            if ds and not has_month(t) and (src, n) in cited:     # bare "the 28th": the month the parser guessed vs the month the records citing it use
                days = {d.day for d in ds}
                alt = sorted(d for d in cited[(src, n)] if d.day in days and WIN_LO <= d <= WIN_HI)
                if alt and set(alt) != set(ds) and {d.day for d in alt} == days:
                    DATE_FIXED.append((src, n, [str(d) for d in ds], [str(d) for d in alt]))
                    ds = alt
            if hd:
                head = t.strip()[:120]
                if re.match(r"^(chapter|part)\b", t.strip(), re.I) or not ds:
                    if not ds:
                        last = None if re.match(r"^(chapter|part)\b", t.strip(), re.I) else last
                        hrange = None
                if ds:
                    hrange = (ds[0], ds[-1])
            if ds:
                lo, hi, basis = ds[0], ds[-1], "stated"
                last = (lo, hi, n)
            elif last and n - last[2] <= CARRY_N:
                lo, hi, basis = last[0], last[1] + timedelta(days=CARRY_PLUS), "carried"
            elif hrange:
                lo, hi, basis = hrange[0], hrange[1], "heading"
            else:
                lo = hi = None
                basis = "none"
            rows.append((src, n, t, str(r.get("page")), chunk, head, iso(lo), iso(hi), basis, int(hd)))
    return rows


# ------------------------------------------------------------------------------------------------ matcher
class Matcher:
    """Longest-match token matcher. add(tokens, cs, payload); find(text) -> [(start, end, payload_list, surface)]."""

    def __init__(self):
        self.idx = defaultdict(dict)    # first token lower -> {(tok tuple key): (toks, cs, [payloads])}

    def add(self, toks, cs, payload):
        key = tuple(toks) if cs else tuple(t.lower() for t in toks)
        d = self.idx[toks[0].lower()]
        k = (key, cs)
        if k not in d:
            d[k] = (key, cs, [])
        if payload not in d[k][2]:
            d[k][2].append(payload)

    def finalize(self):
        for fk, d in self.idx.items():
            self.idx[fk] = sorted(d.values(), key=lambda e: -len(e[0]))

    def find(self, text, upper_first=False):
        tk = tokens(text)
        out = []
        i = 0
        while i < len(tk):
            cands = self.idx.get(tk[i][0].lower())
            hit = None
            if cands:
                for key, cs, pl in cands:
                    L = len(key)
                    if i + L > len(tk):
                        continue
                    seg = [x[0] for x in tk[i:i + L]]
                    if cs:
                        ok = tuple(seg) == key
                    else:
                        ok = tuple(s.lower() for s in seg) == key
                    if ok and upper_first and not (seg[0][0].isupper() or seg[0][0].isdigit()):
                        ok = False
                    if ok:
                        hit = (L, pl)
                        break
            if hit:
                L, pl = hit
                st, en = tk[i][1], tk[i + L - 1][2]
                out.append((st, en, pl, text[st:en]))
                i += L
            else:
                i += 1
        return out



ANCHORS = {w.lower() for w in """division divisions brigade brigades regiment regiments battalion battalions battery batteries squadron squadrons company companies
detachment force unit column group guards guard gurkhas gurkha punjab punjabis jat jats dogra dogras baluch sikh sikhs garhwal garhwalis hyderabad hyderabads
highlanders loyals leicesters leicesterhire norfolks cambridgeshire cambridgeshires rifles cavalry regt bde div bn volunteers artillery engineers tanks
army corps command fleet flotilla""".split()}
BADFIRST = {"the", "a", "an", "of", "and", "in", "on", "at", "to", "by", "from", "with", "that", "this", "these", "those", "its", "his", "their", "our", "one", "two", "three"}


_BA = None
_UNITS = None


def _cls(args):
    (phrase, src), n = args
    res = None
    try:
        for row in _BA.classify(phrase, set(), [(src, n)]):
            s_, lo, hi, ids, meth, conf, note, sub = row
            if meth in ("context", "pattern", "exact", "ocr", "multi", "subunit_of") and ids and "_GEN" not in ids:
                if s_ and s_ != src:
                    continue
                r = ([i for i in ids.split(";") if i in _UNITS], meth, conf or "m", sub == "1")
                if r[0]:
                    res = r
                    break
    except Exception:
        res = None
    return (phrase, src), res


class Cands:
    """Second pass: unit-like phrases in raw text that are not literal alias strings, classified with units/build_aliases rules."""

    def __init__(self, BA, units):
        self.BA, self.units, self.cache = BA, units, {}

    gather = None

    def classify(self, phrase, src, n):
        key = (phrase, src)
        if self.gather is not None:
            self.gather.setdefault(key, n)
            return None
        return self.cache.get(key)

    def find(self, text, src, n, taken):
        tk = tokens(text)
        out = []
        used = list(taken)
        for i, (w, st, en) in enumerate(tk):
            if w.lower() not in ANCHORS:
                continue
            for L in (6, 5, 4, 3, 2, 1):
                j0 = i - L + 1
                if j0 < 0:
                    continue
                for j1 in (i, min(i + 1, len(tk) - 1)) if False else (i,):
                    words = [x[0] for x in tk[j0:j1 + 1]]
                    if words[0].lower() in BADFIRST and L > 1:
                        words = words[1:]
                        j = j0 + 1
                    else:
                        j = j0
                    if not words or len(words) < 2 and not any(c.isdigit() for c in words[0]):
                        continue
                    if not (words[0][0].isupper() or words[0][0].isdigit()):
                        continue
                    s0, e0 = tk[j][1], en
                    if any(s0 < ue and us < e0 for us, ue in used):
                        continue
                    phrase = text[s0:e0]
                    r = self.classify(phrase, src, n)
                    if r:
                        out.append((s0, e0, phrase, r))
                        used.append((s0, e0))
                        break
                else:
                    continue
                break
        return out


def strip_the(toks):
    return toks[1:] if len(toks) > 1 and toks[0].lower() == "the" else toks


def build_unit_matcher(R, units, place_keys):
    M = Matcher()
    nal = 0
    for name, rows in R.rows.items():
        good = [r for r in rows if r["ids"] and r["method"] not in UNIT_SKIP_METHODS and "SIDE_GEN" not in r["ids"]]
        if not good or not any(i in units for r in good for i in r["ids"].split(";") if i):
            continue
        toks = [t[0] for t in tokens(name)]
        toks = strip_the(toks)
        if not toks:
            continue
        person = all(r["method"] == "person" for r in good)
        has_digit = any(c.isdigit() for t in toks for c in t)
        if len(toks) == 1 and len(toks[0]) <= 4 and not has_digit:
            continue
        if len(toks) == 1 and re.fullmatch(r"\d+(?:st|nd|rd|th)", toks[0], re.I):
            continue    # bare ordinals ("the 5th") collide with dates ("the 5th February")
        if not (toks[0][0].isupper() or toks[0][0].isdigit()):
            continue
        if person and len(toks) == 1 and len(toks[0]) < 6:
            continue
        if tuple(t.lower() for t in toks) in place_keys:
            continue
        if len(toks) == 1 and toks[0].lower() in {"corps", "army", "tanks", "command", "force", "division", "brigade", "battalion"} and not any(r["src"] for r in good):
            continue
        M.add(toks, not has_digit, ("alias", name))
        nal += 1
    for uid, u in units.items():
        for nm in (u["name"], u["short"]):
            toks = strip_the([t[0] for t in tokens(nm or "")])
            if len(toks) >= 2 or (toks and len(toks[0]) >= 6):
                if tuple(t.lower() for t in toks) not in place_keys:
                    M.add(toks, not any(c.isdigit() for t in toks for c in t), ("direct", uid))
    M.finalize()
    return M, nal


def build_place_matcher(places, pmap):
    M = Matcher()
    seen = 0
    for pid, p in places.items():
        for nm in [p["name"]] + [a for a in (p["alt"] or "").split("|") if a]:
            toks = strip_the([t[0] for t in tokens(nm)])
            if not toks or (len(toks) == 1 and (len(toks[0]) < 4 or toks[0].lower() in PLACE_STOP)):
                continue
            M.add(toks, False, pid)
            seen += 1
    for raw, r in pmap.items():
        pid = r["place_id"]
        if not pid or "|" in pid or pid not in places or r["relation"].startswith(("ms:", "between", "along_road")):
            continue
        toks = strip_the([t[0] for t in tokens(raw)])
        if not toks or (len(toks) == 1 and (len(toks[0]) < 4 or toks[0].lower() in PLACE_STOP)):
            continue
        M.add(toks, False, pid)
    M.finalize()
    return M



# ------------------------------------------------------------------------------------------------ mention tagging
def mid_date(lo, hi):
    """Middle of a date window of <= 10 days (for date-scoped unit rules), else None."""
    if not (lo and hi):
        return None
    a, b = date.fromisoformat(lo), date.fromisoformat(hi)
    return iso(a + (b - a) / 2) if (b - a).days <= 10 else None


class Tagger:
    """Unit and place mentions of one text: tag(text, src, n, d) -> [(kind, id, surface, conf, method, start)]."""

    def __init__(self, R, UM, PM, CD, units, places):
        self.R, self.UM, self.PM, self.CD, self.units, self.places = R, UM, PM, CD, units, places

    def tag(self, t, src, n, d):
        out = self.unit_mentions(t, src, n, d)
        taken = [(m[5], m[5] + len(m[2])) for m in out]
        for st, en, surf, (ids, meth, conf, sub) in self.CD.find(t, src, n, taken):
            for uid in ids:
                out.append(("unit", uid, surf, "l" if (conf == "l" or len(ids) > 1) else "m", "cand:" + meth, st))
        return out + self.place_mentions(t)

    def unit_mentions(self, t, src, n, d):
        out, seen = [], set()
        for st, en, pls, surf in self.UM.find(t):
            for kind_, val in pls:
                if kind_ == "direct":
                    ids, conf, meth = [val], "h", "unit_name"
                else:
                    res = self.R.name(val, src, n, None, d)
                    ids = [i for i in res.ids if not i.endswith("_GEN")]
                    conf = res.conf or "m"
                    meth = res.method
                    if res.sub and conf == "h":
                        conf = "m"
                    if meth == "person":
                        conf = "p"
                for uid in ids:
                    if uid in self.units and (uid, st) not in seen:
                        seen.add((uid, st))
                        out.append(("unit", uid, surf, conf, meth, st))
                if ids:
                    break
        return out

    def place_mentions(self, t):
        out, seen = [], set()
        for st, en, pls, surf in self.PM.find(t, upper_first=True):
            pid = pls[0]
            if (pid, st) in seen:
                continue
            seen.add((pid, st))
            p = self.places[pid]
            acc = float(p["acc_m"] or 99999)
            conf = "h" if acc <= 3000 and p["kind"] not in PLACE_BIG else "m" if acc <= 10000 and p["kind"] not in PLACE_BIG else "l"
            out.append(("place", pid, surf, conf, p["kind"], st))
        return out


# ------------------------------------------------------------------------------------------------ documents
DOC_COLS = ("src", "path", "item", "ref", "frame_or_page", "date_lo", "date_hi", "lang", "heading", "text", "date_basis")


def ja_tag(p, pid, d_, existing, mapper, pmap, un_cnt, pl_cnt):
    """ja_rule unit/place mentions of a jacar passage (folded text, so offsets match the original); skips ones the English tagger already found."""
    t = fold(p["text"])
    mapper.src, mapper.d, mapper.ref = p["src"], d_, f"{p['src']} {p['ref'] or ''} {p['frame_or_page'] or ''}".strip()
    have = [(m[1], m[5], m[5] + len(m[2])) for m in existing]
    out, spans = [], []
    for m in mapper.tag(t):
        if any(h[0] == m[1] and h[1] < m[5] + len(m[2]) and m[5] < h[2] for h in have):
            continue
        out.append(m)
        spans.append((m[5], m[5] + len(m[2])))
    for m in ja_units.PlaceMap.tag(pmap, t):
        if not any(h[0] == m[1] and h[1] < m[5] + len(m[2]) and m[5] < h[2] for h in have):
            out.append(m)
    for st, s_ in ja_units.unit_like(t):
        if not any(a <= st < b or st <= a < st + len(s_) for a, b in spans):
            e = un_cnt.setdefault(s_, [0, mapper.ref])
            e[0] += 1
    got = set(pmap.ja)
    for s_ in pmap.strings(t):
        if s_ not in got and not any(g in s_ for g in got):
            e = pl_cnt.setdefault(s_, [0, mapper.ref])
            e[0] += 1
    return out


def write_ja_reports(mapper, pmap, un_cnt, pl_cnt):
    import csv
    rd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
    def dump(name, header, rows):
        with open(os.path.join(rd, name), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)
    dump("ja_unmatched_units.csv", ["string", "count", "example_ref"], [(k, v[0], v[1]) for k, v in sorted(un_cnt.items(), key=lambda x: -x[1][0])])
    dump("ja_unmatched_places.csv", ["string", "count", "example_ref"], [(k, v[0], v[1]) for k, v in sorted(pl_cnt.items(), key=lambda x: -x[1][0])])
    dump("ja_ambiguous.csv", ["surface", "candidate_ids", "evidence"], mapper.ambig)
    dump("alias_proposals.csv", ["alias", "unit_id", "side", "scope", "evidence_ref", "conf", "count"],
         [(a, u, u[0], "", v[1], "l", v[0]) for (a, u), v in sorted(mapper.proposals.items(), key=lambda x: -x[1][0])])
    dump("place_proposals.csv", ["name_as_written", "romanised", "place_id_or_latlon", "evidence_ref", "conf"],
         [(ja, en, "", ev, "l") for (ja, en), ev in sorted(pmap.proposals.items())])
    log(f"ja reports: unmatched units {len(un_cnt)}, unmatched places {len(pl_cnt)}, ambiguous {len(mapper.ambig)}, alias proposals {len(mapper.proposals)}, place proposals {len(pmap.proposals)}")


def load_docs(con, tagger):
    """doc_passages (+ trigram FTS) from search/docs.py, and doc_mentions tagged on the English text only."""
    fam = defaultdict(int)
    ments = []
    mapper = ja_units.Mapper(tagger.units, tagger.R)
    mapper.names = {u: (tagger.units[u]["name"] if isinstance(tagger.units[u], dict) or hasattr(tagger.units[u], "keys") else "") for u in tagger.units}
    pmap = ja_units.PlaceMap(ROOT)
    un_cnt, pl_cnt = {}, {}
    for pid, p in enumerate(docs.passages(), 1):
        con.execute(f"INSERT INTO doc_passages VALUES (?,{','.join('?' * (len(DOC_COLS) + 2))})",
                    (pid,) + tuple(p[k] for k in DOC_COLS) + (fold(p["heading"]), fold(p["text"])))
        fam[p["src"].split(":")[0] + (":fulltext" if p["src"].endswith(":fulltext") else "")] += 1
        view = docs.tag_view(p["text"], p["lang"])
        d_ = mid_date(p["date_lo"], p["date_hi"])
        ms = list(tagger.tag(view, p["src"], None, d_))
        if p["src"].startswith("jacar:"):
            ms += ja_tag(p, pid, d_, ms, mapper, pmap, un_cnt, pl_cnt)
        ments += [(pid,) + m for m in ms]
    con.executemany("INSERT INTO doc_mentions VALUES (?,?,?,?,?,?,?)", ments)
    write_ja_reports(mapper, pmap, un_cnt, pl_cnt)
    con.execute("CREATE VIRTUAL TABLE doc_passages_fts USING fts5(heading_f, text_f, content='doc_passages', content_rowid='id', tokenize='trigram')")
    con.execute("INSERT INTO doc_passages_fts(rowid, heading_f, text_f) SELECT id, heading_f, text_f FROM doc_passages")
    log(f"doc passages {sum(fam.values())} ({', '.join(f'{k} {v}' for k, v in sorted(fam.items()))}); "
        f"doc mentions {len(ments)} (unit {sum(1 for m in ments if m[1] == 'unit')}, place {sum(1 for m in ments if m[1] == 'place')})")

# ------------------------------------------------------------------------------------------------ records
def read_records():
    """-> list of dict(rid, file, line, rec, superseded). Uses units/runs_io (landed + supersession)."""
    files = runs_io.landed()
    mat, sup = runs_io.materialise(files)
    out = []
    for orig, m in zip(files, mat):
        base = os.path.basename(orig)[:-6]
        if "supp" in os.path.basename(os.path.dirname(orig)):
            base = os.path.basename(os.path.dirname(orig)) + "/" + base
        shadow = m != orig
        ol = open(orig).read().split("\n") if shadow else None
        for i, ln in enumerate(open(m), 1):
            if ln.strip():
                try:
                    out.append(dict(rid=f"{base}:{i}", file=base, line=i, rec=json.loads(ln), sup=0))
                except ValueError:
                    pass
            elif shadow and i <= len(ol) and ol[i - 1].strip():
                try:
                    out.append(dict(rid=f"{base}:{i}", file=base, line=i, rec=json.loads(ol[i - 1]), sup=1))
                except ValueError:
                    pass
    return out


def placing(rec):
    """-> [(role, raw place, [unit roles])]  the (unit-role, place) pairs a record gives a position to, or [] ."""
    r = rec["r"]
    if r == "pos" and rec.get("pl"):
        return [(("u",), rec["pl"])]
    if r == "mv" and rec.get("to"):
        return [(("u",), rec["to"])]
    if r == "eng" and rec.get("pl"):
        return [(("att", "def"), rec["pl"])]
    if r == "ord" and rec.get("pl"):
        return [(("to",), rec["pl"])]
    return []


def main():
    if os.path.exists(DB):
        os.remove(DB)
    import sqlite3
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)

    units = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "units", "units.csv")))}
    places = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "places.csv")))}
    pmap = {r["raw"]: r for r in csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "place_map.csv")))}
    pnames = {}
    for pid, p in places.items():
        for nm in [p["name"]] + [a for a in (p["alt"] or "").split("|") if a]:
            pnames.setdefault(nm.lower().strip(), pid)

    # --- sentences
    srows = load_sentences()
    con.executemany("INSERT INTO sentences VALUES (?,?,?,?,?,?,?,?,?,?,?)", [tuple(r) + (fold(r[2]),) for r in srows])
    con.execute("CREATE VIRTUAL TABLE sentences_fts USING fts5(text_f, content='sentences', content_rowid='rowid', tokenize='trigram')")
    con.execute("INSERT INTO sentences_fts(rowid, text_f) SELECT rowid, text_f FROM sentences")
    log(f"sentences {len(srows)} ({len(DATE_FIXED)} bare-day sentences re-dated from the records citing them)")
    sdate = {(r[0], r[1]): (r[6], r[7], r[8]) for r in srows}

    # --- units / places / dispositions tables
    for pid, p in places.items():
        con.execute("INSERT INTO places VALUES (?,?,?,?,?,?,?,?)", (pid, p["name"], p["alt"], p["kind"], float(p["lat"]) if p["lat"] else None,
                    float(p["lon"]) if p["lon"] else None, float(p["acc_m"]) if p["acc_m"] else None, int(p["n_refs"] or 0)))
    # --- regions (1941 polygons) and the place hierarchy (map/geodata/build_regions_1941.py, map/campaign/build_place_parents.py)
    for f in json.load(open(os.path.join(ROOT, "map", "geodata", "regions_1941.geojson")))["features"]:
        q = f["properties"]
        con.execute("INSERT INTO regions VALUES (?,?,?,?,?,?,?)", (q["id"], q["name"], q["kind"], q["parent"], q["source"], q["note"], json.dumps(f["geometry"])))
    for r in csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "place_parents.csv"))):
        con.execute("INSERT INTO place_parents VALUES (?,?,?,?)", (r["place_id"], r["parent_id"], r["relation"], r["method"]))
    log(f"regions {con.execute('SELECT count(*) FROM regions').fetchone()[0]}, place_parents {con.execute('SELECT count(*) FROM place_parents').fetchone()[0]}")
    for uid, u in units.items():
        con.execute("INSERT INTO units VALUES (?,?,?,?,?,?,?,?)", (uid, u["side"], u["short"], u["name"], u["echelon"], u["type"], u["parent"], ECH_W.get(u["echelon"], 2)))
    for r in csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "island_dispositions.csv"))):
        con.execute("INSERT INTO dispositions VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", (r["unit_id"], r["from_date"] or None, r["to_date"] or None, r["place"],
                    float(r["lat"]) if r["lat"] else None, float(r["lon"]) if r["lon"] else None, float(r["acc_m"]) if r["acc_m"] else None,
                    r["frontage_m"], r["basis"], r["src"], r["conf"], r["note"]))
    for r in csv.DictReader(open(os.path.join(ROOT, "units", "oob_timeline.csv"))):
        con.execute("INSERT INTO oob_timeline VALUES (?,?,?,?,?,?,?,?)", tuple(r[k] or None for k in ("unit_id", "parent_id", "rel", "from_date", "to_date", "src", "conf", "note")))

    # --- mentions
    R = Resolver()
    place_keys = {tuple(t[0].lower() for t in tokens(k)) for k in pnames}
    UM, nal = build_unit_matcher(R, units, place_keys)
    PM = build_place_matcher(places, pmap)
    log(f"unit matcher: {nal} alias strings; place matcher built")
    import build_aliases as BA
    global _BA, _UNITS
    _BA, _UNITS = BA, units
    CD = Cands(BA, units)
    if USE_CANDS:   # optional second pass (--cands): +5% unit mentions, noisy, +2 minutes
        CD.gather = {}
        for s_ in srows:
            CD.find(s_[2], s_[0], s_[1], [])
        import multiprocessing as mp
        with mp.get_context("fork").Pool(mp.cpu_count()) as pool:
            CD.cache = dict(pool.map(_cls, list(CD.gather.items()), chunksize=200))
        CD.gather = None
        log(f"candidate phrases classified: {len(CD.cache)}, resolved {sum(1 for v in CD.cache.values() if v)}")
    tagger = Tagger(R, UM, PM, CD, units, places)
    ments = []
    for src, n, t, _pg, _ch, _h, lo, hi, basis, _hd in srows:
        ments += [(src, n) + m for m in tagger.tag(t, src, n, mid_date(lo, hi))]
    con.executemany("INSERT INTO mentions VALUES (?,?,?,?,?,?,?,?)", ments)
    log(f"mentions {len(ments)} (unit {sum(1 for m in ments if m[2] == 'unit')}, place {sum(1 for m in ments if m[2] == 'place')})")

    # --- documents (transcripts, extracts, appendices)
    load_docs(con, tagger)

    # --- records
    recs = read_records()
    log(f"records {len(recs)} ({sum(r['sup'] for r in recs)} superseded)")
    plrow = lambda raw: pmap.get(raw)
    nrec = 0
    for e in recs:
        rec = e["rec"]
        try:
            unit_roles = {}
            for role in ("u", "par", "att", "def", "to", "by", "who"):
                if role in ("par", "who") or (role in ("by", "to") and rec["r"] not in ("ord", "dem", "eq")):
                    continue
                if role in ("by",) and rec["r"] != "ord":
                    continue
                for nm, res in R.record(rec, role):
                    ids = [i for i in res.ids if not i.endswith("_GEN") and i in units]
                    if ids:
                        unit_roles.setdefault(role, []).append((ids, res.sub))
        except Exception as ex:  # resolver trouble must not kill the build
            unit_roles = {}
            log("resolver error", e["rid"], ex)
        pl_pairs = placing(rec)
        placing_roles = {r_ for roles, _ in pl_pairs for r_ in roles}
        ru = []
        for role, lst in unit_roles.items():
            for ids, sub in lst:
                for uid in ids:
                    ru.append((e["rid"], uid, role, int(role in placing_roles and uid in units), int(sub)))
        ru = list(dict.fromkeys(ru))
        # places of the record
        rp = []
        for role in ("pl", "to", "fr", "via"):
            v = rec.get(role)
            for raw in (v if isinstance(v, list) else [v]):
                if not raw:
                    continue
                m = plrow(raw)
                if m and m["place_id"]:
                    for pid in m["place_id"].split("|"):
                        rp.append((e["rid"], role, raw, pid, float(m["lat"]) if m["lat"] else None, float(m["lon"]) if m["lon"] else None,
                                   int(float(m["acc_m"])) if m["acc_m"] else None, m["relation"]))
                else:
                    pid = pnames.get(raw.lower().strip())
                    p = places.get(pid)
                    rp.append((e["rid"], role, raw, pid, float(p["lat"]) if p else None, float(p["lon"]) if p else None,
                               int(float(p["acc_m"])) if p and p["acc_m"] else None, "at" if p else None))
        uids = sorted({x[1] for x in ru})
        sd = sorted({units[u]["side"] for u in uids})
        con.execute("INSERT INTO records VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            e["rid"], e["file"], e["line"], rec["r"], rec["src"], json.dumps(rec["s"]), rec.get("d"), rec.get("dq"), rec.get("t"),
            json.dumps(rec.get("u"), ensure_ascii=False) if rec.get("u") is not None and not isinstance(rec.get("u"), str) else rec.get("u"),
            rec.get("pl") or rec.get("to"), "|" + "|".join(uids) + "|" if uids else "",
            "|" + "|".join(sorted({x[3] for x in rp if x[3]})) + "|" if rp else "", "".join(sd) or rec.get("sd"), e["sup"], rec.get("c")))
        con.executemany("INSERT INTO record_units VALUES (?,?,?,?,?)", ru)
        con.executemany("INSERT INTO record_places VALUES (?,?,?,?,?,?,?,?)", rp)
        con.executemany("INSERT INTO record_sents VALUES (?,?,?)", [(e["rid"], rec["src"], s) for s in rec["s"]])
        nrec += 1
    log(f"records inserted {nrec}")

    con.executescript(INDEXES)
    con.execute("INSERT INTO meta VALUES ('built', ?)", (time.strftime("%Y-%m-%d %H:%M:%S"),))
    con.commit()
    con.execute("ANALYZE")
    con.commit()
    con.close()
    log(f"done: {os.path.getsize(DB) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
