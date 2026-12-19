"""Shared helpers for the corpus search index: paths, tokenizer, date parsing, distances."""
import math
import os
import re
import sqlite3
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DB = os.path.join(HERE, "corpus.sqlite")
SEG = os.path.join(ROOT, "extract", "full", "seg")

# ---------------------------------------------------------------- tokens
TOK = re.compile(r"[^\W_]+(?:/[^\W_]+)*")


def tokens(text):
    """-> [(token, start, end)]; hyphens, dots and apostrophes split tokens, slashes stay (2/9th)."""
    return [(m.group(), m.start(), m.end()) for m in TOK.finditer(text)]


# ---------------------------------------------------------------- geometry
def hav(lat1, lon1, lat2, lon2):
    p = math.pi / 180
    a = math.sin((lat2 - lat1) * p / 2) ** 2 + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(a))


def circle_overlap(d, r1, r2):
    """Area of intersection of two circles (radii r1, r2) whose centres are d apart (same units, planar)."""
    if d >= r1 + r2:
        return 0.0
    if d <= abs(r1 - r2):
        return math.pi * min(r1, r2) ** 2
    a1 = math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    a2 = math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    return r1 * r1 * (a1 - math.sin(2 * a1) / 2) + r2 * r2 * (a2 - math.sin(2 * a2) / 2)


# ---------------------------------------------------------------- dates
MON = {"nov": 11, "november": 11, "dec": 12, "december": 12, "jan": 1, "january": 1, "feb": 2, "february": 2}
MONRE = r"(?:November|Nov|December|Dec|January|Jan|February|Feb)\b\.?"
ORD = r"(\d{1,2})(?![\d\[])(?:st|nd|rd|th)?"
SEP = r"(?:\s*(?:/|-|\u2013|\u2014|and|to)\s*" + ORD + r")?"
RA = re.compile(r"\b" + ORD + SEP + r"\s*(?:of\s+)?(" + MONRE + r")(?:,?\s+(19\d\d))?", re.I)
RB = re.compile(r"\b(" + MONRE + r")\s+" + ORD + SEP + r"(?!\d)(?:,?\s+(19\d\d))?", re.I)
RD = re.compile(r"\b(?:on|by|until|till|since|from|before|after|of|to|and|at|during|night of)\s+the\s+(\d{1,2})(?:st|nd|rd|th)(?:\s*/\s*(\d{1,2})(?:st|nd|rd|th)?)?\b(?!\s*[/\-])", re.I)
UNITWORD = re.compile(r"\s+(?:division|brigade|battalion|regiment|infantry|indian|army|battery|company|squadron|field|australian|british|japanese|"
                      r"guards|cavalry|machine|anti|light|heavy|bn|bde|div|regt|punjab|gurkha|jat|dogra|baluch|sikh|frontier|"
                      r"engineer|artillery|tank|reconnaissance|air|fleet|force|column|group)\b", re.I)
WIN_LO, WIN_HI = date(1941, 11, 1), date(1942, 3, 31)


def _mk(y, m, d):
    try:
        v = date(y, m, d)
    except ValueError:
        return None
    return v if WIN_LO <= v <= WIN_HI else None


_OCR_D = {"l": "1", "I": "1", "i": "1", "r": "1", "j": "3", "J": "3", "t": "1", "o": "0", "O": "0", "g": "9", "G": "9", "z": "2", "Z": "2"}
_OCR_TOK = re.compile(r"(?<![\w/])([rIiltjJ2-3]?[rIiltOoGgZz0-9])(st|nd|rd|th)\b")


def fix_ocr_days(text):
    """OCR-garbled ordinal days -> digits ('roth' 10th, 'rrth' 11th, 'r2th' 12th, 'gth' 9th, '2ist' 21st, 'joth' 10th, 'Ist' 1st). Only when the
    result is a legal day with the matching suffix, so ordinary words are left alone."""
    def sub(m):
        tok, suf = m.group(1), m.group(2)
        if tok.isdigit():
            return m.group(0)
        digs = "".join(_OCR_D.get(c, c) for c in tok)
        if not digs.isdigit() or not 1 <= int(digs) <= 31 or digs[0] == "0":
            return m.group(0)
        v = int(digs)
        want = "st" if v % 10 == 1 and v != 11 else "nd" if v % 10 == 2 and v != 12 else "rd" if v % 10 == 3 and v != 13 else "th"
        return f"{v}{suf}" if suf == want else m.group(0)
    return _OCR_TOK.sub(sub, text)


def has_month(text):
    return bool(RA.search(text) or RB.search(text))


def parse_dates(text, ref=None):
    """Explicit dates in a sentence -> sorted list of date. `ref` = (lo, hi) dates used to place a bare 'the 15th'."""
    text = fix_ocr_days(text)
    out = []
    for rx, mi in ((RA, 3), (RB, 1)):
        for m in rx.finditer(text):
            g = m.groups()
            if rx is RA:
                d1, d2, mon, yr = g[0], g[1], g[2], g[3]
            else:
                mon, d1, d2, yr = g[0], g[1], g[2], g[3]
            mo = MON[mon.rstrip(".").lower()]
            y = int(yr) if yr else (1941 if mo >= 11 else 1942)
            for dd in (d1, d2):
                if dd:
                    v = _mk(y, mo, int(dd))
                    if v:
                        out.append(v)
    if not out and ref:
        for m in RD.finditer(text):
            nxt = text[m.end():m.end() + 40]
            if re.match(r"\s+[A-Z]", nxt) or UNITWORD.match(nxt):
                continue
            anchor = ref[1]
            for dd in (m.group(1), m.group(2)):
                if not dd:
                    continue
                best, bs = None, None
                for dm in (-1, 0, 1):
                    mo = (anchor.month - 1 + dm) % 12 + 1
                    y = anchor.year + ((anchor.month - 1 + dm) // 12)
                    v = _mk(y, mo, int(dd))
                    if v:
                        diff = (v - anchor).days
                        sc = abs(diff) + (15 if diff < -3 else 0)   # chronological bias: a bare day usually follows the last date
                        if bs is None or sc < bs:
                            best, bs = v, sc
                if best and bs <= 25:
                    out.append(best)
    return sorted(set(out))


HEAD_START = re.compile(r"^(chapter|part|section|appendix)\b", re.I)


def is_heading(t):
    t = t.strip()
    if not t or len(t) > 120:
        return False
    if HEAD_START.match(t):
        return True
    if t[-1] in ".,;:?!\")" or len(t) > 90:
        return False
    w = t.split()
    if len(w) > 14 or not (t[0].isupper() or t[0].isdigit()):
        return False
    cap = sum(1 for x in w if x[0].isupper() or x[0].isdigit())
    return cap / len(w) >= 0.6


def iso(d):
    return d.isoformat() if d else None


def connect(path=DB):
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    return c
