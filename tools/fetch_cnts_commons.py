#!/usr/bin/env python3
"""Download wartime Japanese-language scans from Wikimedia Commons (National Library of Korea 'CNTS-' uploads).

Two sets:
  papers  Daily newspapers (default: 京城日報, 朝鮮新聞) for 1941-12-08 .. 1942-02-20. They carry the Imperial General
          Headquarters communiques (大本営発表) and Domei dispatches: dated Japanese claims of places taken.
  books   Wartime books whose titles name Malaya / Singapore / the southern campaign (e.g. マレー戦線). Listed in
          books.csv for review; downloaded only with --books.

Standard library only (Python 3.8+). Run on your own computer, not in the cloud session (Commons rate-limits it).

  python3 fetch_cnts_commons.py --contact "you@example.com" --dry-run     # list what it would fetch, with sizes
  python3 fetch_cnts_commons.py --contact "you@example.com"               # download newspapers
  python3 fetch_cnts_commons.py --contact "you@example.com" --books       # ...and the matching books

--contact goes into the User-Agent, as Wikimedia's policy asks of scripts; it is sent only to Wikimedia.
Re-running resumes: files already on disk at the right size are skipped. Output: ./cnts/{papers,books}/ plus
manifest.csv (title, date, size, url, file) and books.csv.

macOS + python.org Python: if you get CERTIFICATE_VERIFY_FAILED, run
  /Applications/Python\\ 3.*/Install\\ Certificates.command   once, then retry.
"""
import argparse, csv, json, os, re, ssl, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
PAPERS = ["京城日報", "朝鮮新聞"]
WINDOW = ("1941-12-08", "1942-02-20")
MONTHS = ["1941-12", "1942-01", "1942-02"]
BOOK_TERMS = ["マレー", "マレ-", "馬來", "馬来", "シンガポール", "新嘉坡", "昭南", "南方作戰", "南方作戦",
              "大東亞戰記", "大東亜戦記", "大東亞戰爭", "大東亜戦争", "報道班", "英領", "比島", "蘭印"]
STRONG = re.compile(r"マレ|馬來|馬来|シンガポール|新嘉坡|昭南|南方|英領")
DATED = re.compile(r"(\d{4}-\d{2}-\d{2})\.pdf$")

UA = None
PAUSE = 1.5


def get(url, params=None, binary=False, tries=6):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    for i in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            time.sleep(PAUSE)
            if binary:
                return data
            d = json.loads(data.decode("utf-8"))
            if "error" in d:
                code = d["error"].get("code", "")
                if code in ("cirrussearch-too-busy-error", "maxlag", "ratelimited"):
                    wait = 30 * (i + 1)
                    print(f"  api busy ({code}), waiting {wait}s", file=sys.stderr)
                    time.sleep(wait)
                    continue
                raise RuntimeError(d["error"])
            return d
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                wait = int(e.headers.get("Retry-After") or 0) or 60 * (i + 1)
                print(f"  HTTP {e.code}, waiting {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            raise
        except urllib.error.URLError as e:
            if isinstance(e.reason, ssl.SSLCertVerificationError):
                sys.exit("TLS certificate check failed: run 'Install Certificates.command' from your Python folder, then retry.")
            wait = 20 * (i + 1)
            print(f"  network error {e.reason}, waiting {wait}s", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(f"gave up on {url}")


def search(q):
    """All File: titles matching a CirrusSearch query (paged)."""
    out, off = [], 0
    while True:
        d = get(API, {"action": "query", "list": "search", "srnamespace": 6, "srlimit": 50, "sroffset": off,
                      "srsearch": q, "srwhat": "text", "format": "json", "maxlag": 5})
        out += [r["title"] for r in d["query"]["search"]]
        if "continue" not in d or off >= 950:
            return out
        off = d["continue"]["sroffset"]


def info(titles):
    """title -> (url, size) via imageinfo, 50 at a time."""
    res = {}
    for i in range(0, len(titles), 50):
        d = get(API, {"action": "query", "titles": "|".join(titles[i:i + 50]), "prop": "imageinfo",
                      "iiprop": "url|size", "format": "json", "maxlag": 5})
        for p in d["query"]["pages"].values():
            if p.get("imageinfo"):
                ii = p["imageinfo"][0]
                res[p["title"]] = (ii["url"], ii.get("size", 0), ii.get("pagecount"))
    return res


def fetch(title, url, size, dest):
    name = re.sub(r'[/\\:*?"<>|]', "_", title[5:])
    path = os.path.join(dest, name)
    if os.path.exists(path) and (not size or os.path.getsize(path) == size):
        return path, "have"
    data = get(url, binary=True)
    if data[:5] != b"%PDF-":
        raise RuntimeError(f"not a PDF: {title}")
    with open(path + ".part", "wb") as f:
        f.write(data)
    os.replace(path + ".part", path)
    return path, "got"


def main():
    global UA, PAUSE
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--contact", required=True, help="email or URL for the User-Agent (Wikimedia policy)")
    ap.add_argument("--out", default="cnts")
    ap.add_argument("--papers", nargs="*", default=PAPERS, help="newspaper titles (default: %(default)s)")
    ap.add_argument("--from", dest="d0", default=WINDOW[0])
    ap.add_argument("--to", dest="d1", default=WINDOW[1])
    ap.add_argument("--books", action="store_true", help="also download books whose titles match Malaya/Singapore terms")
    ap.add_argument("--no-papers", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="list and size, download nothing")
    ap.add_argument("--pause", type=float, default=1.5, help="seconds between requests (default 1.5)")
    a = ap.parse_args()
    UA = f"cnts-malaya-fetch/1.0 (historical research; {a.contact}) python-urllib"
    PAUSE = a.pause
    os.makedirs(os.path.join(a.out, "papers"), exist_ok=True)
    os.makedirs(os.path.join(a.out, "books"), exist_ok=True)

    # --- newspapers in the window
    papers = []
    if not a.no_papers:
        months = sorted({m for m in MONTHS if a.d0[:7] <= m <= a.d1[:7]})
        for paper in a.papers:
            for m in months:
                ts = search(f'intitle:CNTS intitle:"{paper}" intitle:"{m}"')
                for t in ts:
                    mo = DATED.search(t)
                    if paper in t and mo and a.d0 <= mo.group(1) <= a.d1:
                        papers.append((mo.group(1), paper, t))
                print(f"{paper} {m}: {len(ts)} hits", file=sys.stderr)
        papers = sorted(set(papers))

    # --- books: anything CNTS-titled with a campaign term, not a dated newspaper issue
    books = set()
    for term in BOOK_TERMS:
        for t in search(f'intitle:CNTS intitle:"{term}" filetype:pdf'):
            if not DATED.search(t):
                books.add(t)
    books = sorted(books)
    meta = info([t for _, _, t in papers] + books)

    with open(os.path.join(a.out, "books.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["title", "strong_match", "pages", "size_mb", "url"])
        for t in books:
            u, s, pc = meta.get(t, ("", 0, ""))
            w.writerow([t[5:], "y" if STRONG.search(t) else "", pc or "", round(s / 1e6, 1), u])

    todo = [("papers", d, t) for d, _, t in papers]
    if a.books:
        todo += [("books", "", t) for t in books if STRONG.search(t)]
    total = sum(meta.get(t, ("", 0, ""))[1] for _, _, t in todo)
    print(f"{len(papers)} newspaper issues in {a.d0}..{a.d1}; {len(books)} candidate books "
          f"({sum(1 for t in books if STRONG.search(t))} strong matches, see {a.out}/books.csv)")
    print(f"to download: {len(todo)} files, {total / 1e9:.2f} GB")
    if a.dry_run:
        for kind, d, t in todo:
            print(f"  {kind:6} {t[5:]}  {meta.get(t, ('', 0, ''))[1] / 1e6:.1f} MB")
        return

    man = os.path.join(a.out, "manifest.csv")
    new = not os.path.exists(man)
    with open(man, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["kind", "date", "title", "size", "url", "file"])
        for n, (kind, d, t) in enumerate(todo, 1):
            if t not in meta:
                print(f"[{n}/{len(todo)}] no file info: {t}", file=sys.stderr)
                continue
            u, s, _ = meta[t]
            try:
                path, st = fetch(t, u, s, os.path.join(a.out, kind))
            except Exception as e:  # keep going; a re-run retries
                print(f"[{n}/{len(todo)}] FAILED {t[5:]}: {e}", file=sys.stderr)
                continue
            print(f"[{n}/{len(todo)}] {st} {t[5:]} ({s / 1e6:.1f} MB)")
            if st == "got":
                w.writerow([kind, d, t[5:], s, u, path])
                f.flush()


if __name__ == "__main__":
    main()
