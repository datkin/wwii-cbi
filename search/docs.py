"""Document layer of the search index: transcribed archive documents and notes, cut into passages.

    passages() -> iterator of dict(src, path, item, ref, frame_or_page, date_lo, date_hi, date_basis, lang, heading, text)

Sources (paths relative to the repo root; see search/README.md):
  sources/awm52/<unit>/transcript*.md + events.csv       src awm52:<unit>, ref = AWM52 control symbol (catalogue.csv / transcript header)
  sources/jacar/<item>/**/*.md + events.csv              src jacar:<item>, ref = JACAR C-code, frame from the heading; lang 'ja+en'
  sources/jacar/<item>/page_map.csv                      only for items with no transcript: one passage per page summary
  sources/uk_ind/<unit>/README.md + *.csv                src uk_ind:<unit>; the full OCR text each README names in cache/ -> uk_ind:<unit>:fulltext
  sources/text/<book>/*.md, *.txt, *.log, *.csv          src text:<book>; JM pages already segmented by extract/full/make_seg.sh are skipped
Pure parsing, no database: build_index.py inserts and tags the passages.
"""
import csv
import glob
import os
import re

from common import ROOT, WIN_HI, WIN_LO, iso, parse_dates

MAX_CHARS = 4000          # longer sections are cut at line boundaries
TEXT_DATE_SPAN = 7        # days; dates read from a passage body count only when they span no more than this
CJK = re.compile(r"[\u3000-\u30ff\u3400-\u9fff\uf900-\ufaff\uff00-\uffef]")
HEAD = re.compile(r"^(#{1,4})\s+(.*)$")
JREF = re.compile(r"\bC\d{11}\b")
AWMREF = re.compile(r"\bAWM52 \d+/\d+/\d+/\d+\b")


def rel(path):
    return os.path.relpath(path, ROOT)


# ------------------------------------------------------------------------------------------------ dates
KNUM = {"〇": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
JNUM = r"[〇一二三四五六七八九十廿卅\d０-９]{1,4}"
JDATE = re.compile(r"(?:(" + JNUM + r")年\s*)?(" + JNUM + r")月\s*(" + JNUM + r")日")


def knum(s):
    """Kanji / full-width / ASCII numeral -> int ('十七' 17, '廿二' 22, '一〇' 10, '３１' 31); None if unreadable."""
    s = s.translate(str.maketrans("０１２３４５６７８９", "0123456789")).replace("廿", "二十").replace("卅", "三十")
    if s.isdigit():
        return int(s)
    if "十" in s:
        a, _, b = s.partition("十")
        hi = KNUM.get(a, 1 if a == "" else None)
        lo = KNUM.get(b, 0 if b == "" else None)
        return None if hi is None or lo is None else hi * 10 + lo
    if all(c in KNUM for c in s):
        return int("".join(str(KNUM[c]) for c in s))
    return None


def ja_dates(text):
    """'昭和十七年一月九日', '一月九日', '1月9日' -> [date] inside the index window (Showa 16/17 or a bare month)."""
    from datetime import date
    out = []
    for m in JDATE.finditer(text):
        y, mo, d = (knum(g) if g else None for g in m.groups())
        if not mo or not d:
            continue
        year = {16: 1941, 17: 1942, 1941: 1941, 1942: 1942}.get(y, 1941 if mo >= 11 else 1942) if y else (1941 if mo >= 11 else 1942)
        try:
            v = date(year, mo, d)
        except ValueError:
            continue
        if WIN_LO <= v <= WIN_HI:
            out.append(v)
    return sorted(set(out))


def all_dates(text):
    return sorted(set(parse_dates(text)) | set(ja_dates(text)))


ISO_SPAN = re.compile(r"^(\d{4})-(\d\d)(?:-(\d\d))?(?:\s*(?:/|\.\.)\s*(?:(\d{4})-(\d\d)-)?(\d\d))?")


def iso_span(s):
    """'1942-01-16', '1942-01-16/17', '1942-01-09/1942-01-12', '1942-02' (whole month) -> (lo, hi) ISO strings, or (None, None)."""
    from datetime import date, timedelta
    m = ISO_SPAN.match((s or "").strip())
    if not m:
        return None, None
    y, mo, d, y2, mo2, d2 = m.groups()
    try:
        if not d:
            lo = date(int(y), int(mo), 1)
            hi = date(int(y) + (mo == "12"), int(mo) % 12 + 1, 1) - timedelta(days=1)
        else:
            lo = date(int(y), int(mo), int(d))
            hi = date(int(y2 or y), int(mo2 or mo), int(d2)) if d2 else lo
    except ValueError:
        return None, None
    return (iso(lo), iso(hi)) if hi >= lo else (iso(lo), iso(lo))


def date_window(known, heading, body):
    """-> (lo, hi, basis): dates in the (last) heading; else known = (lo, hi) from a page map; else body dates spanning <= TEXT_DATE_SPAN
    days. The heading wins because page maps are keyed by page or frame number only, which can repeat across the files of one item."""
    ds = all_dates(heading.split(" › ")[-1])
    if ds:
        return iso(ds[0]), iso(ds[-1]), "heading"
    if known and known[0]:
        return known[0], known[1], "page_map"
    ds = all_dates(body)
    if ds and (ds[-1] - ds[0]).days <= TEXT_DATE_SPAN:
        return iso(ds[0]), iso(ds[-1]), "text"
    return None, None, None


# ------------------------------------------------------------------------------------------------ markdown
def md_sections(path):
    """-> [(heading path, body)] split at '#'..'####' headings; heading path = 'parent › child' (level-2 parent kept for level 3/4)."""
    out, stack, body = [], {}, []
    cur = ""
    for ln in open(path, encoding="utf-8"):
        m = HEAD.match(ln.rstrip("\n"))
        if m:
            if "".join(body).strip():
                out.append((cur, "".join(body).strip()))
            body = []
            lvl = len(m.group(1))
            stack = {k: v for k, v in stack.items() if k < lvl}
            stack[lvl] = m.group(2).strip()
            cur = " › ".join(stack[k] for k in sorted(stack) if k >= 2 or len(stack) == 1)
        else:
            body.append(ln)
    if "".join(body).strip():
        out.append((cur, "".join(body).strip()))
    return out


def cut(text, n=MAX_CHARS):
    """Split text into pieces of <= n chars at line boundaries (a single longer line is kept whole)."""
    parts, cur = [], ""
    for ln in text.splitlines(keepends=True):
        if cur and len(cur) + len(ln) > n:
            parts.append(cur.strip())
            cur = ""
        cur += ln
    if cur.strip():
        parts.append(cur.strip())
    return parts


def frame_of(heading):
    """'C14110583500 p.2, frame 0981: ...' -> 'f.0981'; '1320 (PDF p.2)' -> 'f.1320'; '### p.12 (Sheet 10)' -> 'p.12'."""
    last = heading.split(" › ")[-1]
    m = re.search(r"\bframes? (\d{3,4}(?:[-–]\d{3,4})?)", last) or re.match(r"^(\d{4}) \(PDF", last)
    if m:
        return "f." + m.group(1)
    m = re.search(r"\bpp?\.\s?(\d+(?:[-–]\d+)?)", last)
    return "p." + m.group(1) if m else None


def first_num(frame):
    m = re.search(r"\d+", frame or "")
    return int(m.group()) if m else None


def md_passages(path, src, item, ref, lang, page_dates=None, ref_rx=None, ref_at_start=False):
    """Passages of one markdown file. page_dates: {int page or frame: (lo, hi)}; ref_rx: a reference found in a heading sets ref from
    there on (in the body only for the file's first section, the header; later body hits are cross-references). ref_at_start: only a
    reference that opens the heading counts (JACAR headings name the sub-item first and cite neighbours later)."""
    for i, (heading, body) in enumerate(md_sections(path)):
        if ref_rx:
            last = heading.split(" › ")[-1]
            m = ref_rx.match(last)
            hit = ([m.group()] if m else []) if ref_at_start else ref_rx.findall(last)
            hit = hit or (ref_rx.findall(body[:400]) if i == 0 else [])
            ref = hit[0] if hit else ref
        frame = frame_of(heading)
        known = (page_dates or {}).get(first_num(frame))
        lo, hi, basis = date_window(known, heading, body)
        for piece in cut(body):
            yield dict(src=src, path=rel(path), item=item, ref=ref, frame_or_page=frame, date_lo=lo, date_hi=hi, date_basis=basis,
                       lang=lang, heading=heading[:300], text=piece)


# ------------------------------------------------------------------------------------------------ csv rows
def row_text(row, skip=()):
    return "; ".join(f"{k}: {v}" for k, v in row.items() if k and v and k not in skip)


def csv_passages(path, src, item, ref, lang="en", date_col="date", page_col="page"):
    """One passage per row: 'col: value; ...'. Date from the row's ISO date column (spans '1942-01-16/17' allowed)."""
    with open(path, encoding="utf-8", newline="") as f:
        for i, row in enumerate(csv.DictReader(f), 2):
            text = row_text(row)
            if not text:
                continue
            lo, hi = iso_span(row.get(date_col))
            hit = JREF.findall(row.get("source_ref") or row.get("ref") or row.get(page_col) or "")
            yield dict(src=src, path=rel(path), item=item, ref=hit[0] if hit else ref, frame_or_page=row.get(page_col) or None,
                       date_lo=lo, date_hi=hi, date_basis="row" if lo else None, lang=lang,
                       heading=f"{os.path.basename(path)} row {i}", text=text)


# ------------------------------------------------------------------------------------------------ AWM52
def awm_refs():
    """{unit dir: 'AWM52 a/b/c/d; ...'} from sources/awm52/catalogue.csv (local_file = cache/uploads/awm52/<dir>/...)."""
    out = {}
    for r in csv.DictReader(open(os.path.join(ROOT, "sources", "awm52", "catalogue.csv"), encoding="utf-8")):
        parts = (r.get("local_file") or "").split("/")
        if len(parts) > 3 and r.get("awm_control_symbol"):
            out.setdefault(parts[3], []).append(r["awm_control_symbol"])
    return {k: "; ".join(v) for k, v in out.items()}


def awm_page_dates(d):
    f = os.path.join(d, "page_map.csv")
    if not os.path.exists(f):
        return {}
    out = {}
    for r in csv.DictReader(open(f, encoding="utf-8")):
        lo, hi = iso_span(r.get("date"))
        if lo and (r.get("page") or "").isdigit():
            out[int(r["page"])] = (lo, hi)
    return out


def awm52():
    refs = awm_refs()
    for d in sorted(glob.glob(os.path.join(ROOT, "sources", "awm52", "*", ""))):
        unit = os.path.basename(d.rstrip("/"))
        src, ref = f"awm52:{unit}", refs.get(unit)
        pdates = awm_page_dates(d)
        for f in sorted(glob.glob(os.path.join(d, "transcript*.md"))):
            yield from md_passages(f, src, unit, ref, "en", pdates, AWMREF)
        ev = os.path.join(d, "events.csv")
        if os.path.exists(ev):
            yield from csv_passages(ev, src, unit, ref)


# ------------------------------------------------------------------------------------------------ JACAR
def jacar_page_map(d):
    """{frame: (lo, hi)} and [rows] from every page_map*.csv under an item."""
    dates, rows = {}, []
    for f in sorted(glob.glob(os.path.join(d, "**", "page_map*.csv"), recursive=True)):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            lo, hi = iso_span(r.get("date"))
            fr = first_num(r.get("frame"))
            if lo and fr:
                dates[fr] = (lo, hi)
            rows.append((f, r))
    return dates, rows


def jacar():
    for d in sorted(glob.glob(os.path.join(ROOT, "sources", "jacar", "*", ""))):
        item = os.path.basename(d.rstrip("/"))
        src = f"jacar:{item}"
        ref = item if JREF.fullmatch(item) else None
        fdates, pm_rows = jacar_page_map(d)
        mds = sorted(glob.glob(os.path.join(d, "**", "*.md"), recursive=True))
        for f in mds:
            sub = os.path.basename(os.path.dirname(f))
            r0 = sub if JREF.fullmatch(sub) else ref
            yield from md_passages(f, src, item, r0, "ja+en", fdates, JREF, ref_at_start=True)
        for f in sorted(glob.glob(os.path.join(d, "**", "events.csv"), recursive=True)):
            sub = os.path.basename(os.path.dirname(f))
            yield from csv_passages(f, src, item, sub if JREF.fullmatch(sub) else ref)
        if not any(os.path.basename(f).startswith("transcript") for f in mds):
            for f, r in pm_rows:      # no transcript: the page summaries are the only per-page text
                lo, hi = iso_span(r.get("date"))
                text = row_text(r, skip=("legibility",))
                yield dict(src=src, path=rel(f), item=item, ref=r.get("ref") or ref, frame_or_page=("f." + r["frame"]) if r.get("frame") else None,
                           date_lo=lo, date_hi=hi, date_basis="row" if lo else None, lang="en",
                           heading=f"{os.path.basename(f)} p.{r.get('pdf_page')}", text=text)


# ------------------------------------------------------------------------------------------------ British / Indian unit extracts
CACHE_TXT = re.compile(r"`(cache/[^`]+\.txt)`")
DJVU_PAGE = re.compile(r"^\s*(?:(\d{1,3})\s+\S.{0,70}|\S.{0,70}\s(\d{1,3}))\s*$")


def fulltext_passages(path, src, item):
    """archive.org djvu OCR: paragraphs re-joined (hyphenated line ends mended), cut at ~MAX_CHARS/2. frame_or_page = last running-head
    page number seen (a short line that starts or ends with 1-3 digits), so it is approximate."""
    page, cur, out = None, [], []

    def flush():
        if cur:
            out.append((page, " ".join(cur)))
            cur.clear()
    paras = re.split(r"\n\s*\n", open(path, encoding="utf-8", errors="replace").read())
    for p in paras:
        lines = [x.strip() for x in p.strip().splitlines() if x.strip()]
        if len(lines) == 1:
            m = DJVU_PAGE.match(lines[0])
            if m and not lines[0].endswith("."):
                page = m.group(1) or m.group(2)
                continue
        t = re.sub(r"-\s+(?=[a-z])", "", " ".join(lines))
        if t:
            cur.append(t)
        if sum(len(x) for x in cur) >= MAX_CHARS // 2:
            flush()
    flush()
    for pg, text in out:
        ds = parse_dates(text)
        ok = ds and (ds[-1] - ds[0]).days <= TEXT_DATE_SPAN
        yield dict(src=src, path=rel(path), item=item, ref=os.path.basename(os.path.dirname(path)), frame_or_page=f"p~{pg}" if pg else None,
                   date_lo=iso(ds[0]) if ok else None, date_hi=iso(ds[-1]) if ok else None, date_basis="text" if ok else None,
                   lang="en", heading=os.path.basename(path), text=text)


def uk_ind():
    base = os.path.join(ROOT, "sources", "uk_ind")
    for d in sorted(glob.glob(os.path.join(base, "*", ""))):
        unit = os.path.basename(d.rstrip("/"))
        src = f"uk_ind:{unit}"
        readme = os.path.join(d, "README.md")
        if os.path.exists(readme):
            yield from md_passages(readme, src, unit, None, "en")
            for p in dict.fromkeys(CACHE_TXT.findall(open(readme, encoding="utf-8").read())):
                full = os.path.join(ROOT, p)
                if os.path.exists(full):
                    yield from fulltext_passages(full, src + ":fulltext", unit)
        for f in sorted(glob.glob(os.path.join(d, "*.csv"))):
            yield from csv_passages(f, src, unit, None)
    for f in ("README.md", "STANDS_NOTES.md"):
        if os.path.exists(os.path.join(base, f)):
            yield from md_passages(os.path.join(base, f), "uk_ind:survey", "survey", None, "en")


# ------------------------------------------------------------------------------------------------ sources/text
def segmented_pages():
    """{dir name: (first, last)} JM page ranges that extract/full/make_seg.sh already segments into extract/full/seg."""
    out = {}
    sh = os.path.join(ROOT, "extract", "full", "make_seg.sh")
    for m in re.finditer(r"sources/text/(\S+)\s.*?--pages (\d+)-(\d+)", open(sh).read()):
        out[m.group(1).rstrip("/")] = (int(m.group(2)), int(m.group(3)))
    return out


def text_dir():
    seg = segmented_pages()
    for d in sorted(glob.glob(os.path.join(ROOT, "sources", "text", "*", ""))):
        book = os.path.basename(d.rstrip("/"))
        src = f"text:{book}"
        for f in sorted(glob.glob(os.path.join(d, "*"))):
            name, ext = os.path.splitext(os.path.basename(f))
            if ext == ".md":
                yield from md_passages(f, src, name, None, "en")
            elif ext == ".csv":
                yield from csv_passages(f, src, name, None)
            elif ext in (".txt", ".log"):
                if name.isdigit() and book in seg and seg[book][0] <= int(name) <= seg[book][1]:
                    continue      # already in extract/full/seg
                body = open(f, encoding="utf-8", errors="replace").read().strip()
                lo, hi, basis = date_window(None, "", body) if ext == ".txt" else (None, None, None)
                for piece in cut(body):
                    yield dict(src=src, path=rel(f), item=name, ref=None, frame_or_page=f"p.{name}" if name.isdigit() else None,
                               date_lo=lo, date_hi=hi, date_basis=basis, lang="en", heading=os.path.basename(f), text=piece)


# ------------------------------------------------------------------------------------------------ all
FAMILIES = (("awm52", awm52), ("jacar", jacar), ("uk_ind", uk_ind), ("text", text_dir))


def passages():
    for _name, fn in FAMILIES:
        yield from fn()


def tag_view(text, lang):
    """Text handed to the English unit/place tagger: Japanese characters blanked (offsets kept) for ja+en passages."""
    return CJK.sub(" ", text) if lang.startswith("ja") else text
