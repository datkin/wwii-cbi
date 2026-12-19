#!/usr/bin/env python3
"""Download the PDFs of every sub-item in a JACAR item, given one sample PDF URL.

JACAR PDF URLs look like
  https://www.jacar.archives.go.jp/content/item/aj12/C200131880900/raw/
      C14110762000.c1228300006.nansei-malayjava-024.nansei-malayjava-024_0995_01.pdf
Within one item (one film reel):
  - the folder id (C200131880900) rises in step with the reference code (both by 100);
  - the file id (c1228300006) and the reel name (nansei-malayjava-024) are constant;
  - the image number (0995) is the reel frame of the first image of that sub-item.
    It roughly follows the CSV image counts but can drift by a frame or two,
    so the script probes a small window around the expected value.

Usage:
  python3 -I tools/fetch_jacar.py SUBITEMS.csv SAMPLE_URL OUTDIR [--pause 2]
  python3 -I tools/fetch_jacar.py --scan PARENT_REF SAMPLE_URL OUTDIR
In --scan mode no sub-item CSV is needed: sub-item refs are taken as PARENT+100,
PARENT+200, ... up to (not including) the next item in
sources/jacar/folder_malaya_java_241.csv, and each sub-item's first frame is found
by stepping forward (or, before the sample, backward) one frame at a time.
SUBITEMS.csv is the JACAR search export for the item's sub-items (columns
レファレンスコード, 画像数). SAMPLE_URL is the PDF URL of any one sub-item.
"""
import argparse, csv, re, sys, time, urllib.request, urllib.error
from pathlib import Path

PAT = re.compile(r"^(?P<base>https://www\.jacar\.archives\.go\.jp/content/item/aj12/)"
                 r"C(?P<folder>\d+)/raw/C(?P<ref>\d+)\.(?P<fid>c\d+)\.(?P<reel>[^.]+)\.(?P=reel)_(?P<img>\d{4})_01\.pdf$")
UA = "jacar-research-fetch/1.0 (stdlib urllib)"


def url_for(m, folder, ref, img):
    return (f"{m['base']}C{folder}/raw/C{ref}.{m['fid']}.{m['reel']}."
            f"{m['reel']}_{img:04d}_01.pdf")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        return data if data[:5] == b"%PDF-" else None
    except urllib.error.HTTPError:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", help="sub-item CSV, or the parent ref with --scan")
    ap.add_argument("sample_url"); ap.add_argument("outdir")
    ap.add_argument("--scan", action="store_true")
    ap.add_argument("--max-gap", type=int, default=120)
    ap.add_argument("--pause", type=float, default=2.0)
    ap.add_argument("--window", type=int, default=4)
    a = ap.parse_args()
    m = PAT.match(a.sample_url.strip())
    if not m:
        sys.exit("sample URL does not match the expected JACAR PDF pattern")
    s_ref, s_folder, s_img = int(m["ref"]), int(m["folder"]), int(m["img"])
    if a.scan:
        return scan(a, m, s_ref, s_folder, s_img)
    rows = [r for r in csv.DictReader(open(a.csv, encoding="utf-8-sig"))
            if r.get("レファレンスコード", "").startswith("C")]
    rows.sort(key=lambda r: r["レファレンスコード"])
    refs = [int(r["レファレンスコード"][1:]) for r in rows]
    counts = [int(r["画像数"] or 1) for r in rows]
    if s_ref not in refs:
        sys.exit(f"sample ref C{s_ref} is not in the CSV")
    k = refs.index(s_ref)
    # expected first frame of each sub-item, anchored on the sample
    exp = [0] * len(refs)
    exp[k] = s_img
    for i in range(k + 1, len(refs)):
        exp[i] = exp[i - 1] + counts[i - 1]
    for i in range(k - 1, -1, -1):
        exp[i] = exp[i + 1] - counts[i]
    out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
    log = []
    shift = 0   # carry the observed drift forward
    for i, (ref, n) in enumerate(zip(refs, counts)):
        folder = s_folder + (ref - s_ref)   # both step by 100
        dest = out / f"C{ref}.pdf"
        if dest.exists():
            log.append((ref, n, "exists", "")); continue
        got = None
        for d in [0] + [x for w in range(1, a.window + 1) for x in (-w, w)]:
            img = exp[i] + shift + d
            if img < 0:
                continue
            u = url_for(m, folder, ref, img)
            data = get(u)
            time.sleep(a.pause)
            if data:
                dest.write_bytes(data); got = (img, u); shift += d; break
        if got:
            print(f"C{ref}: frame {got[0]}, {n} images", flush=True)
            log.append((ref, n, "ok", got[1]))
        else:
            print(f"C{ref}: NOT FOUND near frame {exp[i] + shift}", flush=True)
            log.append((ref, n, "missing", ""))
    with open(out / "fetch_log.csv", "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for r in log:
            w.writerow([f"C{r[0]}", r[1], r[2], r[3]])


def scan(a, m, s_ref, s_folder, s_img):
    parent = int(a.csv.lstrip("C"))
    cat = Path(__file__).resolve().parent.parent / "sources/jacar/folder_malaya_java_241.csv"
    tops = sorted(int(r["レファレンスコード"][1:])
                  for r in csv.DictReader(open(cat, encoding="utf-8")))
    nxt = min([t for t in tops if t > parent], default=parent + 100 * 100)
    refs = list(range(parent + 100, nxt, 100))
    if s_ref not in refs:
        sys.exit(f"sample C{s_ref} is not a sub-item of C{parent} (next item C{nxt})")
    out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
    found = {s_ref: s_img}
    k = refs.index(s_ref)

    def fetch(ref, img):
        data = get(url_for(m, s_folder + (ref - s_ref), ref, img))
        time.sleep(a.pause)
        if data:
            (out / f"C{ref}.pdf").write_bytes(data)
        return data is not None

    fetch(s_ref, s_img)
    for order, step in ((refs[k + 1:], 1), (refs[:k][::-1], -1)):
        prev = s_img
        for ref in order:
            hit = None
            for d in range(1, a.max_gap + 1):
                img = prev + step * d
                if img < 0:
                    break
                if fetch(ref, img):
                    hit = img; break
            if hit is None:
                print(f"C{ref}: not found within {a.max_gap} frames; stopping this direction", flush=True)
                break
            found[ref] = hit; prev = hit
            print(f"C{ref}: frame {hit}", flush=True)
    with open(out / "fetch_log.csv", "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for ref in refs:
            w.writerow([f"C{ref}", "", "ok" if ref in found else "missing",
                        url_for(m, s_folder + (ref - s_ref), ref, found[ref]) if ref in found else ""])
    print(f"{len(found)}/{len(refs)} sub-items fetched")


if __name__ == "__main__":
    main()
