#!/usr/bin/env python3
"""Build sources/url_registry.csv: every concrete download URL behind the files in cache/.

Columns: source, collection, item, ref, url, local_path, bytes, pages, sha256, how
  source      jacar | awm | archive.org | anu | other
  item        our folder/short name (e.g. div5_cr_landing, 2-29Bn)
  ref         archive reference (JACAR C-number, AWM RCDIG, IA identifier, ...)
  how         fetch_log | catalogue | user_upload (no URL known: file came from an upload)

Sources read:
  cache/uploads/jacar/*/fetch_log*.csv          (tools/fetch_jacar.py logs; 'ok' rows carry the URL)
  sources/jacar/map_pdf_urls.csv, sources/jacar/DOWNLOAD_LINKS*.csv (first-sub-item URLs the user supplied)
  sources/awm52/catalogue.csv                   (bundled PDF URLs)
  sources/uk_ind/catalogue.csv                  (archive.org identifiers)
  map/sheets.csv                                (ANU / NLA period map sheets)
  sources/jacar/user_links.csv                  (every JACAR PDF link pasted in chat, plus reconstructed Jitra links)
JACAR URL pattern (for guessing a missing sub-item): .../aj12/<folder>/raw/<ref>.<fileid>.<reel>.<reel>_<frame4>_<sfx>.pdf
  where <folder> rises by 100 per sub-item within a run (C14110762400 -> C200131881300, 762500 -> C200131881400),
  <frame4> is the sub-item's first frame (a repeated frame counts), and <sfx> is 01, 00 (maps) or 01_01.
Re-run after any new download:  python3 -I tools/build_url_registry.py
"""
import csv, glob, hashlib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "sources", "url_registry.csv")
COLS = ["source", "collection", "item", "ref", "url", "local_path", "bytes", "pages", "sha256", "how"]


def rel(p):
    return os.path.relpath(p, ROOT)


def pdf_pages(p):
    try:
        out = subprocess.run(["pdfinfo", p], capture_output=True, text=True, timeout=30).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        return m.group(1) if m else ""
    except Exception:
        return ""


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fileinfo(p, hash_it=True):
    if not p or not os.path.exists(p):
        return "", "", ""
    return str(os.path.getsize(p)), pdf_pages(p) if p.endswith(".pdf") else "", sha(p) if hash_it else ""


def jacar(rows):
    base = os.path.join(ROOT, "cache", "uploads", "jacar")
    url_of = {}
    # URLs from fetch logs (all parts), user-supplied link lists
    for d in sorted(glob.glob(os.path.join(base, "*"))):
        for lg in glob.glob(os.path.join(d, "fetch_log*.csv")):
            for r in csv.reader(open(lg, encoding="utf-8")):
                if len(r) >= 4 and r[3].startswith("https://"):
                    url_of.setdefault(r[0], r[3])
    for lst in glob.glob(os.path.join(ROOT, "sources", "jacar", "*.csv")):
        for line in open(lst, encoding="utf-8"):
            for u in re.findall(r"https://www\.jacar\.archives\.go\.jp/content/[^\s,\"]+\.pdf", line):
                m = re.search(r"/raw/(C\d+)\.", u)
                if m:
                    url_of.setdefault(m.group(1), u)
    seen = set()
    for d in sorted(glob.glob(os.path.join(base, "*"))):
        if not os.path.isdir(d):
            continue
        item = os.path.basename(d)
        for p in sorted(glob.glob(os.path.join(d, "*.pdf"))):
            m = re.match(r"(C\d{11})", os.path.basename(p))
            ref = m.group(1) if m else os.path.basename(p)
            url = url_of.get(ref, "")
            b, n, h = fileinfo(p)
            rows.append(dict(source="jacar", collection="nansei", item=item, ref=ref, url=url, local_path=rel(p),
                             bytes=b, pages=n, sha256=h, how="fetch_log" if url else "user_upload"))
            seen.add(ref)
    # URLs known but no local file (e.g. listed links not yet fetched)
    for ref, url in sorted(url_of.items()):
        if ref not in seen:
            rows.append(dict(source="jacar", collection="nansei", item="", ref=ref, url=url, how="known_not_local"))


def awm(rows):
    p = os.path.join(ROOT, "sources", "awm52", "catalogue.csv")
    if not os.path.exists(p):
        return
    for r in csv.reader(open(p, encoding="utf-8")):
        urls = [x for x in r if x.startswith("https://s3-ap-southeast-2.amazonaws.com/")]
        if not urls or r[0] == "unit":
            continue
        loc = next((x for x in r if x.startswith("cache/")), "")
        lp = os.path.join(ROOT, loc) if loc else ""
        b, n, h = fileinfo(lp)
        page = next((x for x in r if "awm.gov.au/collection" in x), "")
        ref = re.search(r"collection/([^/]+)/bundled", urls[0])
        rows.append(dict(source="awm", collection=r[1] if len(r) > 1 else "", item=r[0], ref=ref.group(1) if ref else page,
                         url=urls[0], local_path=loc if b else "", bytes=b, pages=n, sha256=h, how="catalogue"))


def uk_ind(rows):
    p = os.path.join(ROOT, "sources", "uk_ind", "catalogue.csv")
    if not os.path.exists(p):
        return
    rd = csv.DictReader(open(p, encoding="utf-8"))
    for r in rd:
        vals = list(r.values())
        url = next((v for v in vals if v and v.startswith("http")), "")
        loc = next((v for v in vals if v and v.startswith("cache/")), "")
        lp = os.path.join(ROOT, loc) if loc else ""
        b, n, h = fileinfo(lp, hash_it=False)
        rows.append(dict(source=vals[0] or "other", collection="", item=vals[1] if len(vals) > 1 else "",
                         ref=vals[3] if len(vals) > 3 else "", url=url, local_path=loc if b else "", bytes=b, pages=n, how="catalogue"))


def sheets(rows):
    p = os.path.join(ROOT, "map", "sheets.csv")
    if not os.path.exists(p):
        return
    for r in csv.reader(open(p, encoding="utf-8")):
        if not r or r[0] in ("source", "archive"):
            continue
        urls = [x for x in r if x.startswith("http")]
        dl = [u for u in urls if "bitstreams" in u] or urls
        if not dl:
            continue
        rows.append(dict(source=r[0].lower(), collection=r[1], item=r[3], ref=r[2], url=dl[0], how="catalogue"))


def main():
    rows = []
    jacar(rows)
    awm(rows)
    uk_ind(rows)
    sheets(rows)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS, restval="")
        w.writeheader()
        w.writerows(rows)
    by = {}
    for r in rows:
        by.setdefault((r["source"], r["how"]), 0)
        by[(r["source"], r["how"])] += 1
    print(f"{rel(OUT)}: {len(rows)} rows")
    for k, v in sorted(by.items()):
        print(f"  {k[0]:12s} {k[1]:16s} {v}")


if __name__ == "__main__":
    main()
