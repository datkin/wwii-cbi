#!/usr/bin/env python3
"""Merge the per-segment CSVs of a JACAR diary into one set, adding a source_ref column.

Usage: python3 -I tools/merge_jacar_diary.py OUTDIR SEGDIR [SEGDIR ...]
Each SEGDIR holds itinerary.csv, events.csv and orders.csv with identical headers.
"""
import csv, sys
from pathlib import Path

out = Path(sys.argv[1]); segs = [Path(p) for p in sys.argv[2:]]
out.mkdir(parents=True, exist_ok=True)
for name in ("itinerary", "events", "orders"):
    header, rows = None, []
    for s in segs:
        with open(s / f"{name}.csv", encoding="utf-8-sig", newline="") as f:
            r = csv.reader(f)
            h = [c.strip() for c in next(r)]
            if header is None:
                header = h
            elif h != header:
                sys.exit(f"{s}/{name}.csv header differs: {h}")
            rows += [[s.name] + row for row in r if any(c.strip() for c in row)]
    with open(out / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["source_ref"] + header)
        w.writerows(rows)
    print(name, len(rows))
