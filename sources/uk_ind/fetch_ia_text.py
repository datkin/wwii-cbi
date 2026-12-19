#!/usr/bin/env python3
"""Fetch archive.org djvu.txt OCR via /stream/ (the ia*.archive.org data nodes are blocked from this session).
Usage: python3 -I sources/uk_ind/fetch_ia_text.py IDENT FILENAME [IDENT FILENAME ...]
Writes cache/uploads/uk_ind/ia/IDENT/FILENAME. Idempotent."""
import html, re, subprocess, sys, time, urllib.parse
from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / "cache/uploads/uk_ind/ia"
UA = "Mozilla/5.0 (research-archive-survey)"
args = sys.argv[1:]
for ident, fname in zip(args[::2], args[1::2]):
    dest = OUT / ident / fname
    if dest.exists() and dest.stat().st_size > 1000:
        print("have", dest); continue
    url = f"https://archive.org/stream/{ident}/{urllib.parse.quote(fname)}"
    r = subprocess.run(["curl", "-sSfL", "--max-time", "600", "-A", UA, url], capture_output=True)
    time.sleep(2.5)
    if r.returncode:
        print("FAIL", ident, r.stderr.decode()[:200]); continue
    m = re.search(r"<pre[^>]*>(.*?)</pre>", r.stdout.decode("utf-8", "replace"), re.S)
    if not m:
        print("no <pre>", ident); continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html.unescape(m.group(1)), encoding="utf-8")
    print("ok", dest, dest.stat().st_size)
