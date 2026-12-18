#!/usr/bin/env python3
"""Download the phase-0 text sources into cache/ (git-ignored). Idempotent: skips files already present.

Usage: python3 sources/fetch.py [--only KEY ...] [--big]
--big also fetches large scans (JM-55, ~215 MB).
"""
import argparse, html, re, subprocess, sys, time, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "cache"

def get(url, tries=4):
    """curl, not urllib: some hosts (the Gazette) refuse urllib, and curl follows the session proxy settings."""
    for i in range(tries):
        r = subprocess.run(["curl", "-sSfL", "--max-time", "600", url], capture_output=True)
        if r.returncode == 0:
            return r.stdout
        if i == tries - 1:
            raise RuntimeError(f"curl failed for {url}: {r.stderr.decode()[:300]}")
        print(f"  retry {i+1} {url}: {r.stderr.decode()[:200]}", file=sys.stderr)
        time.sleep(2 ** i)

def archive_text(ident, fname):
    """archive.org's download hosts are not reachable from here; /stream/ serves the djvu text in an HTML <pre>."""
    url = f"https://archive.org/stream/{ident}/{urllib.parse.quote(fname)}"
    page = get(url).decode("utf-8", "replace")
    m = re.search(r"<pre[^>]*>(.*?)</pre>", page, re.S)
    if not m:
        raise RuntimeError(f"no <pre> in {url}")
    return html.unescape(m.group(1)).encode("utf-8")

def awm_chapter_pdf(collection_id):
    page = get(f"https://www.awm.gov.au/collection/{collection_id}").decode("utf-8", "replace")
    links = sorted(set(re.findall(r"https://s3-ap-southeast-2\.amazonaws\.com/awm-media/collection/[^\"']+?\.PDF", page)))
    if len(links) != 1:
        raise RuntimeError(f"{collection_id}: expected 1 PDF link, got {links}")
    return get(links[0])

# key -> (path in cache, fetcher)
WIGMORE = {7: "C1417207", 8: "C1417208", 9: "C1417697", 10: "C1417209", 11: "C1417210", 12: "C1417211",
           13: "C1417212", 14: "C1417213", 15: "C1417214", 16: "C1417215", 17: "C1417216"}
SOURCES = {
    "kirby": ("kirby/kirby_vol1_djvu.txt", lambda: archive_text("war-against-japan-vol-1", "WarAgainstJapanVol1_djvu.txt")),
    "prasad": ("prasad/prasad_sea_1941-42_djvu.txt", lambda: archive_text("campaigns-in-south-east-asia-1941-42",
               "ACL-CPL 00217 Official History Of The Indian Armed Forces south-east asia 1941-42_djvu.txt")),
    **{f"wigmore{n:02d}": (f"wigmore/ch{n:02d}.pdf", (lambda c: lambda: awm_chapter_pdf(c))(c)) for n, c in WIGMORE.items()},
    **{f"gazette{i}": (f"gazette/{i}.pdf", (lambda i: lambda: get(f"https://www.thegazette.co.uk/London/issue/{i}/data.pdf"))(i))
       for i in (38183, 38214, 38215, 38216)},  # Brooke-Popham, Layton, Percival, Maltby
}
BIG = {
    "jm55": ("jm/JM-55.pdf", lambda: get("https://www.ibiblio.org/hyperwar/Japan/Monos/pdfs/JM-55/JM-55.pdf")),
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--big", action="store_true")
    a = ap.parse_args()
    todo = dict(SOURCES, **(BIG if a.big else {}))
    if a.only:
        todo = {k: v for k, v in {**SOURCES, **BIG}.items() if k in a.only}
    for i, (key, (rel, fn)) in enumerate(todo.items(), 1):
        out = CACHE / rel
        if out.exists() and out.stat().st_size > 0:
            print(f"[{i}/{len(todo)}] {key}: cached")
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        data = fn()
        out.write_bytes(data)
        print(f"[{i}/{len(todo)}] {key}: {len(data)/1e6:.1f} MB -> {rel}")

if __name__ == "__main__":
    main()
