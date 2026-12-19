#!/usr/bin/env python3
"""Check sources/works.csv and sources/witnesses.csv against the registry and the item directories.

Run:  python3 -I tools/check_works.py        (exit 1 on any error; warnings do not fail)

Checks (see docs/process/source-ingestion.md section 2a):
  - headers are exactly the documented columns; ids are unique
  - required fields are present and enumerated fields hold allowed values
  - every witness names an existing work
  - every sources/url_registry.csv row maps to a witness, by url, by local_path (a witness local_path
    may be a directory ending in '/', or a ';' list), or by 'reg:<source>|<item>' in the witness note
  - every sources/<collection>/<item> directory (non-empty) is named in some work's item_dirs
    (written '<collection>/<item>', ';'-separated), and every item_dirs entry exists
Warnings: works with no witness; witnesses whose local_path is absent on this machine are not flagged (cache/ is git-ignored).
"""
import csv, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WC = "work_id,title,title_orig,creator,creator_type,date,place_pub,edition_of,language,kind,pagination,archive_ref,collection,rights_status,rights_basis,rights_conf,publish,licence,attribution,item_dirs,note".split(",")
XC = "witness_id,work_id,kind,platform,url,retrieved,local_path,sha256,bytes,covers,quality,platform_terms,how,note".split(",")
ENUM_W = {
    "creator_type": {"person", "crown", "state", "corporate", "unknown"},
    "kind": {"book", "diary", "report", "order", "map", "photo", "oral_history", "web", "dataset"},
    "pagination": {"printed", "frames", "sheets", "none"},
    "rights_status": {"pd", "in_copyright", "licensed", "unknown"},
    "rights_conf": {"h", "m", "l"},
    "publish": {"yes", "no", "check"},
}
REQ_W = ["work_id", "title", "creator_type", "kind", "rights_status", "rights_basis", "rights_conf", "publish", "collection"]
ENUM_X = {"kind": {"archive_pdf", "archive_image", "ocr_text", "platform_text", "user_upload", "user_screenshot", "user_photo", "print_copy"}}
REQ_X = ["witness_id", "work_id", "kind", "quality", "how"]
errors, warns = [], []


def load(name, cols):
    p = os.path.join(ROOT, name)
    with open(p, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != cols:
            errors.append(f"{name}: header differs from the documented columns")
        return list(rd)


def main():
    works = load("sources/works.csv", WC)
    wits = load("sources/witnesses.csv", XC)
    reg = load("sources/url_registry.csv", "source,collection,item,ref,url,local_path,bytes,pages,sha256,how".split(","))
    wid = {}
    for w in works:
        if w["work_id"] in wid:
            errors.append(f"duplicate work_id {w['work_id']}")
        wid[w["work_id"]] = w
        for c in REQ_W:
            if not w[c].strip():
                errors.append(f"work {w['work_id']}: empty {c}")
        for c, ok in ENUM_W.items():
            if w[c] and w[c] not in ok:
                errors.append(f"work {w['work_id']}: {c}={w[c]!r} not in {sorted(ok)}")
        if w["edition_of"] and w["edition_of"] not in {x["work_id"] for x in works}:
            errors.append(f"work {w['work_id']}: edition_of {w['edition_of']} is not a work")
    xid = set()
    for x in wits:
        if x["witness_id"] in xid:
            errors.append(f"duplicate witness_id {x['witness_id']}")
        xid.add(x["witness_id"])
        for c in REQ_X:
            if not x[c].strip():
                errors.append(f"witness {x['witness_id']}: empty {c}")
        for c, ok in ENUM_X.items():
            if x[c] and x[c] not in ok:
                errors.append(f"witness {x['witness_id']}: {c}={x[c]!r} not allowed")
        if x["work_id"] not in wid:
            errors.append(f"witness {x['witness_id']}: work_id {x['work_id']} is not in works.csv")
    # registry -> witness
    urls = {x["url"] for x in wits if x["url"]}
    paths = [p for x in wits for p in x["local_path"].split(";") if p]
    notes = " ".join(x["note"] for x in wits)
    for r in reg:
        lp = r["local_path"]
        ok = (r["url"] and r["url"] in urls) or (lp and any(lp == p or (p.endswith("/") and lp.startswith(p)) for p in paths)) \
            or f"reg:{r['source']}|{r['item']}" in notes
        if not ok:
            errors.append(f"registry row has no witness: {r['source']}|{r['item']}|{r['ref']}|{r['url'][:70]}")
    # directories <-> item_dirs
    named = set()
    for w in works:
        for d in w["item_dirs"].split(";"):
            d = d.strip()
            if d:
                named.add(d)
                if not os.path.isdir(os.path.join(ROOT, "sources", d)):
                    errors.append(f"work {w['work_id']}: item_dirs entry sources/{d} does not exist")
    base = os.path.join(ROOT, "sources")
    for coll in sorted(os.listdir(base)):
        cp = os.path.join(base, coll)
        if not os.path.isdir(cp):
            continue
        for it in sorted(os.listdir(cp)):
            ip = os.path.join(cp, it)
            if os.path.isdir(ip) and not it.startswith(".") and not it == "__pycache__" and any(True for _ in os.scandir(ip)):
                if f"{coll}/{it}" not in named:
                    errors.append(f"directory sources/{coll}/{it} is not named in any work's item_dirs")
        if coll == "marei_sensen" and coll not in named:
            errors.append("sources/marei_sensen is not named in any work's item_dirs")
    have = {x["work_id"] for x in wits}
    for w in works:
        if w["work_id"] not in have:
            warns.append(f"work {w['work_id']} has no witness (catalogued only?)")
    for m in warns:
        print("WARN ", m)
    for m in errors:
        print("ERROR", m)
    print(f"works={len(works)} witnesses={len(wits)} registry_rows={len(reg)} errors={len(errors)} warnings={len(warns)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
