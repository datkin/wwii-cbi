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

Output (JSON Lines)
  <out>.sents.jsonl  one record per sentence: {n, t, line, page, para, fn}
  <out>.chunks.jsonl one record per chunk: {src, chunk, s:[first,last],
                     line:[a,b], page:[a,b], para:[a,b], words, text}
                     where text is "[n] sentence" lines, ready for a model.

Usage
  seg.py djvu cache/kirby/kirby_vol1_djvu.txt --src kirby1 \
         --lines 16950-18030 --out extract/pilot/seg/kirby1
  seg.py gazette cache/gazette/38215.pdf --src perc --paras 293-310 ...
  seg.py pdf cache/wigmore/ch11.pdf --src wig11 --pages 9-14 ...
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

# ---------------------------------------------------------------- lines

@dataclass
class Line:
    text: str
    line: int            # 1-based line in the (extracted) text
    page: str | None     # printed / gazette / pdf page
    para: str | None = None   # despatch paragraph number (gazette)
    fn: bool = False     # looks like a footnote line
    brk: bool = False    # paragraph break before this line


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


def read_gazette(pdf: Path, first_page_no: int) -> list[Line]:
    """Two-column gazette; first_page_no = printed number of PDF page 1."""
    out: list[Line] = []
    n = 0
    para: str | None = None
    for pi, (w, h, words) in enumerate(_pdf_bbox_pages(pdf, None, None)):
        page = str(first_page_no + pi)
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


def _join(lines: list[Line]) -> list[tuple[str, Line]]:
    """Join lines into paragraphs, dehyphenating; returns (char-offset-indexed text, map)."""
    paras: list[list[Line]] = []
    last_body: list[Line] | None = None
    for ln in lines:
        t = re.sub(r"^[|'‘_.,;:\s]+", "", ln.text)
        cont = t[:1].islower() and not ln.fn
        if cont and last_body is not None and (ln.brk or paras[-1][-1].fn):
            # text resumes after a page break / footnote block: rejoin its paragraph
            last_body.append(ln)
            continue
        if not paras or ln.brk or (ln.fn != paras[-1][-1].fn):
            paras.append([ln])
        else:
            paras[-1].append(ln)
        if not ln.fn:
            last_body = paras[-1]
    return paras


def split_sentences(lines: list[Line]) -> list[Sent]:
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
        for m in re.finditer(r"[.!?][’'”\")]*\s+(?=[A-Z‘“'\"(\d])", text):
            pre = text[: m.start() + 1]
            tok = re.search(r"([A-Za-z.]+)\.$", pre)
            word = tok.group(1).lower().rstrip(".") if tok else ""
            if re.fullmatch(r"[\s'‘.,-]*\d{1,3}\.", pre):
                continue  # despatch paragraph number at paragraph start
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
            sents.append(Sent(len(sents) + 1, seg, first.line, first.page, first.para, first.fn, last.line))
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


def chunk(sents: list[Sent], src: str, target: int, hard: int) -> list[dict]:
    chunks, cur, words = [], [], 0
    def flush():
        nonlocal cur, words
        if cur:
            pages = [s.page for s in cur if s.page]
            paras = [s.para for s in cur if s.para]
            chunks.append({
                "src": src, "chunk": f"{src}-{len(chunks) + 1:03d}", "seg": SEG_VERSION,
                "s": [cur[0].n, cur[-1].n], "line": [cur[0].line, cur[-1].line_end],
                "page": [pages[0], pages[-1]] if pages else None,
                "para": [paras[0], paras[-1]] if paras else None,
                "words": words,
                "text": "\n".join(f"[{s.n}]{'(fn)' if s.fn else ''} {s.t}" for s in cur),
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
    ap.add_argument("kind", choices=["djvu", "gazette", "pdf"])
    ap.add_argument("path", type=Path)
    ap.add_argument("--src", required=True, help="source_id, e.g. kirby1, prasad, perc, wig11")
    ap.add_argument("--lines", help="a-b file-line range to keep (djvu)")
    ap.add_argument("--pages", help="a-b page range to keep")
    ap.add_argument("--paras", help="a-b despatch paragraph range to keep (gazette)")
    ap.add_argument("--first-page", type=int, default=1, help="printed page number of PDF page 1 (gazette)")
    ap.add_argument("--target", type=int, default=1200, help="target words per chunk")
    ap.add_argument("--hard", type=int, default=2000, help="max words per chunk")
    ap.add_argument("--out", type=Path, required=True, help="output prefix")
    a = ap.parse_args(argv)

    if a.kind == "djvu":
        lines = read_djvu(a.path)
    elif a.kind == "gazette":
        lines = read_gazette(a.path, a.first_page)
    else:
        lines = read_pdf(a.path)
    sents = split_sentences(lines)

    rng = lambda r: tuple(int(x) for x in r.split("-")) if r else None
    lr, pr, par = rng(a.lines), rng(a.pages), rng(a.paras)
    keep = [s for s in sents if (lr is None or lr[0] <= s.line <= lr[1]) and _in_range(s.page, pr) and _in_range(s.para, par)]

    a.out.parent.mkdir(parents=True, exist_ok=True)
    with open(f"{a.out}.sents.jsonl", "w") as f:
        for s in keep:
            rec = {"n": s.n, "t": s.t, "line": s.line, "page": s.page}
            if s.para:
                rec["para"] = s.para
            if s.fn:
                rec["fn"] = 1
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    chunks = chunk(keep, a.src, a.target, a.hard)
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
