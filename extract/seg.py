#!/usr/bin/env python3
"""Segment a source text into numbered sentences and ~1-2k-word chunks.

Sentence numbers are global and deterministic for a given source file and
segmenter version: the whole file is always segmented, then chunks are
selected by line / page / paragraph range. Extractor output and gold records
cite these numbers (`s`), so do not change the splitting rules without
re-numbering the gold files (bump SEG_VERSION).

Source kinds
  djvu     archive.org *_djvu.txt OCR (Kirby, Prasad). Pointer: file line
           number + printed page (from running heads; OCR page numbers are
           checked for monotonicity and flagged when inferred).
  gazette  London Gazette two-column PDF (Percival 38215, Maltby 38216).
           Columns are split per page at the gutter found from word
           bounding boxes (pdftotext -bbox). Pointer: gazette page +
           numbered despatch paragraph.
  pdf      single-column PDF with a text layer (Wigmore chapters).
           Pointer: PDF page (1-based) + line within the extracted text.
           OmniPage letter-spacing artefacts ("compan y") are repaired.
  jm       Japanese Monograph corrected transcription: a directory with one
           NNN.txt per page image (sources/text/JM-54/). Pointer: page =
           image number ("084"), line = line within that page file; the
           handwritten/typed page number, if the header gives one, goes in
           `pp`. Duplicate scans of a page are dropped (JM_DUPLICATES), so
           sentence numbers depend on that table: changing it re-numbers.
           Lines made only of editorial brackets ("[hw: 69]", "[map: ...]")
           are dropped; inline markers ([illeg], [sic?], (TN-?)) are kept.

Output (JSON Lines)
  <out>.sents.jsonl  one record per sentence: {n, t, line, page, para, fn}
  <out>.chunks.jsonl one record per chunk: {src, chunk, s:[first,last],
                     (chunk = "<out file name>-NNN", unique across outputs of one source)
                     line:[a,b], page:[a,b], para:[a,b], words, text}
                     where text is "[n] sentence" lines, ready for a model.

Usage
  seg.py djvu cache/kirby/kirby_vol1_djvu.txt --src kirby1 \
         --lines 16950-18030 --out extract/pilot/seg/kirby1
  seg.py gazette cache/gazette/38215.pdf --src perc --paras 293-310 ...
  seg.py pdf cache/wigmore/ch11.pdf --src wig11 --pages 9-14 ...
  seg.py jm sources/text/JM-54 --src jm54 --pages 71-87 --out extract/pilot/seg/jm54
  seg.py pdf cache/wigmore/ch07.pdf --src wig07 --sents 1-126,289-371 --out extract/full/seg/wig07
  (--sents selects by sentence number, for sources whose pages or paragraphs do not delimit the part wanted)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

SEG_VERSION = "seg-v0"
JM_SEG_VERSION = "seg-jm1"  # jm kind: v0 splitting + page-file reader, duplicate table, list-item rule

# ---------------------------------------------------------------- lines

@dataclass
class Line:
    text: str
    line: int            # 1-based line in the (extracted) text
    page: str | None     # printed / gazette / pdf page
    para: str | None = None   # despatch paragraph number (gazette)
    fn: bool = False     # looks like a footnote line
    brk: bool = False    # paragraph break before this line
    pp: str | None = None     # printed / handwritten page number (jm)
    cap: bool = False    # map / chart caption (jm): kept, but outside the running text
    nosplit: bool = False  # table row / list line (gazette --table-pages / --list-pages): one sentence, never split


HEAD_WORD = re.compile(r"^[A-Z][A-Z'’\-—\.,&]*$")


def _is_running_head(s: str) -> int | None:
    """Return the page number if `s` looks like a running head, else None.

    e.g. 'THE LOSS OF CENTRAL MALAYA 273', '276 THE LOSS OF CENTRAL MALAYA',
    'DISPOSITIONS AT THE SLIM RIVER 275', '244 CAMPAIGNS IN SOUTH-EAST ASIA 1941-42 MALAYA'.
    """
    s = s.strip().strip("|'‘’ .-~—_")
    m = re.match(r"^(\d{2,3})\s+(.+)$", s) or re.match(r"^(.+?)\s+(\d{2,3})$", s)
    if not m:
        return None
    if m.group(1).isdigit():
        num, rest = m.group(1), m.group(2)
    else:
        rest, num = m.group(1), m.group(2)
    words = [w for w in re.split(r"\s+", rest) if w and not re.match(r"^\d{4}-\d{2}$", w)]
    if not words:
        return None
    caps = sum(1 for w in words if HEAD_WORD.match(w) or w.lower() in ("in", "of"))
    if caps / len(words) >= 0.6 and len(words) >= 2:
        return int(num)
    return None


def _junk(s: str) -> bool:
    """OCR noise from maps and plates: few letters, mostly short tokens."""
    t = s.strip()
    if not t:
        return False
    if re.search(r"(Digitized|Diaitized|Google)", t) and len(t) < 40:
        return True
    letters = sum(c.isalpha() for c in t)
    if len(t) < 25:
        # keep short lines that are plausibly text (end of a paragraph, list items)
        words = re.findall(r"[A-Za-z]{3,}", t)
        lower_words = [w for w in words if w.islower()]
        if re.match(r"^\d+\s*[A-Z]", t) or re.search(r"\d", t) and words:
            return False
        return not (lower_words or (words and t.rstrip().endswith((".", ",", ";", ":"))))
    if letters / max(1, len(t)) < 0.55:
        return True
    toks = t.split()
    short = sum(1 for w in toks if len(re.sub(r"\W", "", w)) <= 2)
    return len(toks) >= 4 and short / len(toks) > 0.6


FOOTNOTE_START = re.compile(
    r"^\s*(\d{1,3}|[*†$§])\s+(?!(January|February|March|April|May|June|July|August|September|October|November|December)\b)[A-Z‘'\"]")


def _page_series(cands: list[tuple[int, int]]) -> dict[int, tuple[int, str]]:
    """Clean OCR page numbers from running heads: (line, num) -> {line: (page, flag)}.

    Running heads come about once per page (some are lost to OCR), so page numbers
    should rise by about one per head. Walk forward from the current page: accept a
    head that is 1-3 pages on; else try the common Tesseract misread of a leading
    '2' as '9' (940 -> 240); else re-anchor if the next two heads confirm it; else
    infer current+1 and flag '~'.
    """
    ok = lambda a, b: 0 < b - a <= 3
    fix = lambda n: n - 700 if 900 <= n < 1000 else n
    out, page = {}, None
    for i, (ln, n) in enumerate(cands):
        nxt = [fix(c[1]) for c in cands[i + 1:i + 3]]
        confirmed = len(nxt) == 2 and ok(n, nxt[0]) and ok(nxt[0], nxt[1])
        if page is not None and ok(page, n):
            page, flag = n, ""
        elif page is not None and ok(page, fix(n)):
            page, flag = fix(n), "~"
        elif confirmed:
            page, flag = n, ""
        elif page is not None:
            page, flag = page + 1, "~"
        else:
            continue
        out[ln] = (page, flag)
    return out


def read_djvu(path: Path) -> list[Line]:
    raw = path.read_text(encoding="utf-8", errors="replace").splitlines()
    cands = [(i, p) for i, s in enumerate(raw, 1) if s.strip() and (p := _is_running_head(s)) is not None]
    heads = _page_series(cands)
    out: list[Line] = []
    page: str | None = None
    blank = False
    in_fn = False
    for i, s in enumerate(raw, 1):
        if not s.strip():
            blank = True
            continue
        if i in heads:
            pg, flag = heads[i]
            page = f"{pg}{flag}"
            blank, in_fn = True, False
            continue
        if _is_running_head(s) is not None:
            blank, in_fn = True, False
            continue
        if _junk(s):
            continue
        fn = False
        if blank and FOOTNOTE_START.match(s):
            in_fn = True
        if in_fn:
            fn = True
        if blank and not FOOTNOTE_START.match(s):
            in_fn = False
            fn = False
        out.append(Line(s.rstrip(), i, page, fn=fn, brk=blank))
        blank = False
    return out


def _pdf_bbox_pages(pdf: Path, first: int | None, last: int | None) -> list[tuple[float, float, list]]:
    args = ["pdftotext", "-bbox"]
    if first:
        args += ["-f", str(first)]
    if last:
        args += ["-l", str(last)]
    html = subprocess.run(args + [str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pages = []
    for pm in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', html, re.S):
        w, h = float(pm.group(1)), float(pm.group(2))
        words = [(float(a), float(b), float(c), float(d), _unescape(t)) for a, b, c, d, t in re.findall(
            r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pm.group(3))]
        pages.append((w, h, words))
    return pages


def _unescape(t: str) -> str:
    import html
    return html.unescape(t)


def _group_lines(words: list, tol: float = 3.0) -> list[list]:
    words = sorted(words, key=lambda w: (w[1], w[0]))
    lines: list[list] = []
    for w in words:
        if lines and abs(lines[-1][0][1] - w[1]) <= tol:
            lines[-1].append(w)
        else:
            lines.append([w])
    return [sorted(l, key=lambda w: w[0]) for l in lines]


def _layout_rows(pdf: Path, pdf_page: int, mode: str) -> list[str]:
    """Rows of a full-width table or list page, from `pdftotext -layout` (the two-column reader cannot read these).
    mode "list": one row per line. mode "table": a row starts at a line with no indent (a region heading or a station);
    its further lines are joined with " // ", the cells of each line (split at 2+ spaces) with " | ". After a line
    starting NOTE the rest of the page is read as a list (notes, the radar table). Lines before the first row start
    (the column headings) make one row. The running head and blank lines are dropped."""
    txt = subprocess.run(["pdftotext", "-layout", "-f", str(pdf_page), "-l", str(pdf_page), str(pdf), "-"],
                         capture_output=True, text=True, check=True).stdout
    lines = [l.rstrip() for l in txt.splitlines() if l.strip()]
    lines = [l for l in lines if not re.match(r"^\s*SUPPLEMENT TO THE LONDON", l) and not re.fullmatch(r"\s*\d{4}\s*", l)]
    rows: list[list[str]] = []
    as_list = mode == "list"
    for l in lines:
        cells = " | ".join(c for c in re.split(r"\s{2,}", l.strip()) if c)
        if re.match(r"^\s*NOTES?\b", l):
            as_list = True
        start = as_list or not rows or (len(l) - len(l.lstrip()) <= 1)
        if start:
            rows.append([cells])
        else:
            rows[-1].append(cells)
    return [" // ".join(r) for r in rows]


def _page_set(spec: str | None) -> set[int]:
    out: set[int] = set()
    for part in (spec or "").split(","):
        if part.strip():
            a, _, b = part.partition("-")
            out |= set(range(int(a), int(b or a) + 1))
    return out


def read_gazette(pdf: Path, first_page_no: int, table_pages: set[int] = frozenset(),
                 list_pages: set[int] = frozenset()) -> list[Line]:
    """Two-column gazette; first_page_no = printed number of PDF page 1.
    table_pages / list_pages: printed page numbers of full-width pages (opt-in; the v0 sources use neither)."""
    out: list[Line] = []
    n = 0
    para: str | None = None
    for pi, (w, h, words) in enumerate(_pdf_bbox_pages(pdf, None, None)):
        page = str(first_page_no + pi)
        if first_page_no + pi in table_pages or first_page_no + pi in list_pages:
            mode = "table" if first_page_no + pi in table_pages else "list"
            for row in _layout_rows(pdf, pi + 1, mode):
                n += 1
                out.append(Line(row, n, page, para=para, brk=True, nosplit=True))
            continue
        body = [x for x in words if x[1] > 0.04 * h]  # drop running head
        cov = Counter()
        for x0, _, x1, _, _ in body:
            for x in range(int(x0), int(x1) + 1):
                cov[x] += 1
        lo, hi = int(0.38 * w), int(0.62 * w)
        gutter = min(range(lo, hi), key=lambda x: (cov[x], abs(x - w / 2))) if body else w / 2
        cols = ([x for x in body if (x[0] + x[2]) / 2 < gutter], [x for x in body if (x[0] + x[2]) / 2 >= gutter])
        for col in cols:
            if not col:
                continue
            glines = _group_lines(col)
            # left margin = most common line start (min is skewed by outdented marks)
            left = Counter(round(l[0][0] / 2) * 2 for l in glines).most_common(1)[0][0]
            prev_y, prev_indent = None, 0.0
            for ln in glines:
                text = " ".join(x[4] for x in ln)
                if re.match(r"^SUPPLEMENT TO THE LONDON", text) or re.fullmatch(r"\d{4}", text.strip()):
                    continue
                n += 1
                indent = ln[0][0] - left
                gap = (ln[0][1] - prev_y) if prev_y is not None else 0
                prev_y = ln[0][1]
                m = re.match(r"^[\s'‘.,-]*(\d{1,3})\.\s+\S", text)
                brk = (indent > 6 and prev_indent <= 6) or gap > 16
                prev_indent = indent
                # despatch paragraph numbers run in sequence; accept the next 1-3 numbers
                if m and (para is None or 0 < int(m.group(1)) - int(para) <= 3):
                    para = m.group(1)
                    brk = True
                if re.match(r"^SECTION\s+[XLVI]+", text):
                    brk = True
                out.append(Line(text, n, page, para=para, brk=brk))
    return out


def _despace(s: str) -> str:
    # OmniPage artefact: "compan y", "th e", "b e" -> join a trailing single lowercase letter
    return re.sub(r"(?<=[a-z]{1}) ([b-hj-z])(?=[\s,.;:!?)'’]|$)", r"\1", s)


def read_pdf(pdf: Path) -> list[Line]:
    txt = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    out: list[Line] = []
    n = 0
    for pi, pg in enumerate(txt.split("\f"), 1):
        blank = True
        for s in pg.splitlines():
            n += 1
            if not s.strip():
                blank = True
                continue
            if re.fullmatch(r"\s*\d{1,3}\s*", s) or re.match(r"^\s*\d{1,3}\s+[A-Z][A-Z ,\-—']+$", s) or re.match(r"^[A-Z][A-Z ,\-—']+\d{1,3}\s*$", s):
                continue
            fn = bool(re.match(r"^\s*\d\s+[A-Z][a-z]+\s+[A-Z]", s)) and blank
            out.append(Line(_despace(s.rstrip()), n, str(pi), fn=fn, brk=blank))
            blank = False
    return out


# ------------------------------------------------------- japanese monographs

# Scans of the same typescript page that appear twice in a volume: {vol: {dropped image: kept image}}.
# The poorer or partial scan is dropped. Changing this table re-numbers every later sentence.
JM_DUPLICATES = {
    "JM-54": {
        "016": "015",  # partial re-photograph of the lower half of 015
        "083": "084",  # 083 smeared at line ends; 084 is the clean re-scan
        "097": "096",  # 097 is the poorer second scan
        "113": "114",  # 113 is the poorer scan
    },
}
_BRACKETS = re.compile(r"\[[^\]]*\]")


def _jm_pp(header: str) -> str | None:
    """Printed page number from a JM page header line, e.g. '[hw: 77]  [hw page no. 68]' -> '68'."""
    m = (re.search(r"hw page no\.?\s*(\w+)", header) or re.search(r"typed page (\w+)", header)
         or re.search(r"printed page(?: number)?:\s*(\w+)", header))
    return m.group(1) if m else None


def read_jm(folder: Path, drop: set[str] | None = None) -> list[Line]:
    vol = folder.name
    drop = set(JM_DUPLICATES.get(vol, {})) if drop is None else drop
    out: list[Line] = []
    for f in sorted(folder.glob("[0-9][0-9][0-9].txt")):
        img = f.stem
        if img in drop:
            continue
        raw = f.read_text(encoding="utf-8").splitlines()
        # on a map or chart sheet, the title lines above the "[map: ...]" marker are a caption
        map_at = next((i for i, x in enumerate(raw, 1) if x.lstrip().startswith("[map")), 0)
        pp = None
        blank = True  # a page break counts as a paragraph break; _join rejoins lowercase continuations
        prev_cap = False
        for i, s in enumerate(raw, 1):
            if i == 1 and s.startswith("#"):
                continue
            if i <= 3 and pp is None and s.lstrip().startswith("["):
                pp = _jm_pp(s)
            if not s.strip():
                blank = True
                continue
            rest = _BRACKETS.sub("", s)
            if not re.search(r"[A-Za-z0-9]", rest):
                continue  # editorial-only line ([hw: ...], [map: ...], [note: ...])
            if re.fullmatch(r"\s*\d{1,3}\s*", s):
                continue  # bare page number at foot (JM-107)
            cap = i < map_at
            out.append(Line(s.rstrip(), i, img, brk=blank or cap != prev_cap, pp=pp, cap=cap))
            blank, prev_cap = False, cap
    return out


# ------------------------------------------------------------- sentences

ABBR = {
    "lieut", "lt", "col", "gen", "brig", "maj", "capt", "no", "nos", "p", "pp", "bn", "regt", "bde", "div",
    "mt", "st", "sqn", "fd", "coy", "hrs", "jan", "feb", "dec", "op", "instr", "vol", "chap", "para", "paras",
    "fig", "approx", "viz", "cf", "ibid", "op. cit", "cit", "sgt", "cpl", "pte", "rev", "mr", "dr", "kg", "bt",
    "s", "g", "r", "rif", "garh", "inf", "ind", "aus", "e.g", "i.e", "etc", "est", "ft", "yds", "m",
}


@dataclass
class Sent:
    n: int
    t: str
    line: int
    page: str | None
    para: str | None
    fn: bool
    line_end: int = 0
    pp: str | None = None
    page_end: str | None = None
    cap: bool = False


def _join(lines: list[Line]) -> list[tuple[str, Line]]:
    """Join lines into paragraphs, dehyphenating; returns (char-offset-indexed text, map)."""
    paras: list[list[Line]] = []
    last_body: list[Line] | None = None
    for ln in lines:
        t = re.sub(r"^[|'‘_.,;:\s]+", "", ln.text)
        aside = ln.fn or ln.cap
        cont = t[:1].islower() and not aside
        if cont and last_body is not None and (ln.brk or paras[-1][-1].fn or paras[-1][-1].cap):
            # text resumes after a page break / footnote block / map sheet: rejoin its paragraph
            last_body.append(ln)
            continue
        if not paras or ln.brk or (aside != (paras[-1][-1].fn or paras[-1][-1].cap)):
            paras.append([ln])
        else:
            paras[-1].append(ln)
        if not aside:
            last_body = paras[-1]
    return paras


def split_sentences(lines: list[Line], list_items: bool = False) -> list[Sent]:
    """list_items (jm): a run-in list number ("... discipline. 2. No physical ...") opens a sentence
    instead of standing alone. Off for the v0 sources so their numbering does not move."""
    sents: list[Sent] = []
    for para in _join(lines):
        text = ""
        offs: list[tuple[int, Line]] = []
        for ln in para:
            s = ln.text.strip()
            s = re.sub(r"^[|'‘_]\s+", "", s)
            if text.endswith("-") and not text.endswith(" -") and s[:1].islower():
                text = text[:-1]
            elif text.endswith(("—", "-")):
                pass
            elif text:
                text += " "
            offs.append((len(text), ln))
            text += s
        text = re.sub(r"\s+", " ", text)
        # candidate boundaries
        starts = [0]
        for m in (() if para[0].nosplit else re.finditer(r"[.!?][’'”\")]*\s+(?=[A-Z‘“'\"(\d])", text)):
            pre = text[: m.start() + 1]
            tok = re.search(r"([A-Za-z.]+)\.$", pre)
            word = tok.group(1).lower().rstrip(".") if tok else ""
            if re.fullmatch(r"[\s'‘.,-]*\d{1,3}\.", pre):
                continue  # despatch paragraph number at paragraph start
            if list_items and re.search(r"[.:;!?)\]]\s+\d{1,2}\.$", pre):
                continue  # run-in list number
            if tok and (len(tok.group(1)) == 1 or word in ABBR or re.fullmatch(r"([a-z]\.)+[a-z]?", word)):
                # initials, abbreviations; a.m./p.m. still end a sentence before a capital
                if word not in ("a.m", "p.m"):
                    continue
            starts.append(m.end())
        starts.append(len(text))
        for a, b in zip(starts, starts[1:]):
            seg = text[a:b].strip()
            if not seg or not re.search(r"\w", seg):
                continue
            first = max((o for o in offs if o[0] <= a), key=lambda o: o[0])[1]
            last = max((o for o in offs if o[0] <= max(a, b - 1)), key=lambda o: o[0])[1]
            sents.append(Sent(len(sents) + 1, seg, first.line, first.page, first.para, first.fn, last.line,
                              first.pp, last.page if last.page != first.page else None, first.cap))
    return sents


# ---------------------------------------------------------------- chunks

def _in_range(v, rng):
    if rng is None:
        return True
    if v is None:
        return False
    try:
        x = int(str(v).rstrip("~"))
    except ValueError:
        return False
    return rng[0] <= x <= rng[1]


def chunk(sents: list[Sent], src: str, target: int, hard: int, version: str = SEG_VERSION,
          cid: str | None = None) -> list[dict]:
    """cid: chunk-id prefix (default src). main() passes the output file name, so ids are unique across
    the several outputs of one source (prasad_a-001, prasad_b-001); `src` stays the source id records cite."""
    cid = cid or src
    chunks, cur, words = [], [], 0
    def flush():
        nonlocal cur, words
        if cur:
            pages = [s.page for s in cur if s.page]
            paras = [s.para for s in cur if s.para]
            chunks.append({
                "src": src, "chunk": f"{cid}-{len(chunks) + 1:03d}", "seg": version,
                "s": [cur[0].n, cur[-1].n], "line": [cur[0].line, cur[-1].line_end],
                "page": [pages[0], pages[-1]] if pages else None,
                "para": [paras[0], paras[-1]] if paras else None,
                "words": words,
                "text": "\n".join(f"[{s.n}]{'(fn)' if s.fn else ''}{'(map)' if s.cap else ''} {s.t}" for s in cur),
            })
        cur, words = [], 0
    for s in sents:
        w = len(s.t.split())
        # prefer to cut at a paragraph boundary once over target
        if cur and (words + w > hard or (words >= target and s.t[:1].isupper() and not s.fn and cur[-1].t.endswith("."))):
            flush()
        cur.append(s)
        words += w
    flush()
    return chunks


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=["djvu", "gazette", "pdf", "jm"])
    ap.add_argument("path", type=Path)
    ap.add_argument("--src", required=True, help="source_id, e.g. kirby1, prasad, perc, wig11")
    ap.add_argument("--lines", help="a-b file-line range to keep (djvu)")
    ap.add_argument("--pages", help="a-b page range to keep")
    ap.add_argument("--paras", help="a-b despatch paragraph range to keep (gazette)")
    ap.add_argument("--sents", help="a-b[,c-d...] sentence-number ranges to keep (any kind); selection only, "
                                    "numbering is unchanged")
    ap.add_argument("--keep-duplicates", action="store_true", help="jm: do not drop duplicate page scans")
    ap.add_argument("--first-page", type=int, default=1, help="printed page number of PDF page 1 (gazette)")
    ap.add_argument("--table-pages", help="a-b[,c] printed pages that are full-width tables (gazette): one sentence per row")
    ap.add_argument("--list-pages", help="a-b[,c] printed pages that are full-width lists (gazette): one sentence per line")
    ap.add_argument("--target", type=int, default=1200, help="target words per chunk")
    ap.add_argument("--hard", type=int, default=2000, help="max words per chunk")
    ap.add_argument("--out", type=Path, required=True, help="output prefix")
    a = ap.parse_args(argv)

    if a.kind == "djvu":
        lines = read_djvu(a.path)
    elif a.kind == "gazette":
        lines = read_gazette(a.path, a.first_page, _page_set(a.table_pages), _page_set(a.list_pages))
    elif a.kind == "jm":
        lines = read_jm(a.path, set() if a.keep_duplicates else None)
    else:
        lines = read_pdf(a.path)
    sents = split_sentences(lines, list_items=a.kind == "jm")

    rng = lambda r: tuple(int(x) for x in r.split("-")) if r else None
    lr, pr, par = rng(a.lines), rng(a.pages), rng(a.paras)
    sr = [rng(x) for x in a.sents.split(",")] if a.sents else None
    keep = [s for s in sents if (lr is None or lr[0] <= s.line <= lr[1]) and _in_range(s.page, pr) and _in_range(s.para, par)
            and (sr is None or any(lo <= s.n <= hi for lo, hi in sr))]

    a.out.parent.mkdir(parents=True, exist_ok=True)
    with open(f"{a.out}.sents.jsonl", "w") as f:
        for s in keep:
            rec = {"n": s.n, "t": s.t, "line": s.line, "page": s.page}
            if s.para:
                rec["para"] = s.para
            if s.fn:
                rec["fn"] = 1
            if s.page_end and a.kind == "jm":
                rec["page_end"] = s.page_end
            if s.pp:
                rec["pp"] = s.pp
            if s.cap:
                rec["cap"] = 1
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    chunks = chunk(keep, a.src, a.target, a.hard, JM_SEG_VERSION if a.kind == "jm" else SEG_VERSION, cid=a.out.name)
    with open(f"{a.out}.chunks.jsonl", "w") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    with open(f"{a.out}.chunks.txt", "w") as f:
        for c in chunks:
            f.write(f"=== {c['chunk']} s{c['s'][0]}-{c['s'][1]} lines {c['line']} pages {c['page']} paras {c['para']} words {c['words']}\n{c['text']}\n\n")
    tot = sum(len(s.t.split()) for s in sents)
    print(f"{a.src}: {len(sents)} sentences / {tot} words in file; kept {len(keep)} sentences, "
          f"{sum(c['words'] for c in chunks)} words, {len(chunks)} chunks", file=sys.stderr)


if __name__ == "__main__":
    main()
