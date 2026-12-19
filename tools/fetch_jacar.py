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
    ap.add_argument("csv"); ap.add_argument("sample_url"); ap.add_argument("outdir")
    ap.add_argument("--pause", type=float, default=2.0)
    ap.add_argument("--window", type=int, default=4)
    a = ap.parse_args()
    m = PAT.match(a.sample_url.strip())
    if not m:
        sys.exit("sample URL does not match the expected JACAR PDF pattern")
    s_ref, s_folder, s_img = int(m["ref"]), int(m["folder"]), int(m["img"])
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


if __name__ == "__main__":
    main()
