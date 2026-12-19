"""First-look statistics over analysis/stands/stands.csv. Prints markdown tables used in STANDS.md.

Run: python3 analysis/stands/analyse.py
"""
import csv
import os
import statistics as st
from collections import Counter, defaultdict

F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stands.csv")
rows = list(csv.DictReader(open(F)))
OUT = ["held", "withdrew_ordered", "broken", "cut_off", "surrendered"]


def dur(r):
    return float(r["duration_h"]) if r["duration_h"] else None


def tanks(r):
    t = r["att_tanks"].strip().lower()
    if not t:
        return "unknown"
    if t.startswith("0"):
        return "no"
    return "yes"


def prep(r):
    return (r["prep"].split(";")[0].strip() or "unknown")


def flank(r):
    return r["flank_threat"] or "unknown"


def table(key, label):
    g = defaultdict(list)
    for r in rows:
        g[key(r)].append(r)
    print(f"\n| {label} | n | " + " | ".join(OUT) + " | median h | mean h |")
    print("|---|---|" + "---|" * len(OUT) + "---|---|")
    for k in sorted(g):
        c = Counter(r["outcome"] for r in g[k])
        ds = [dur(r) for r in g[k] if dur(r) is not None]
        print(f"| {k} | {len(g[k])} | " + " | ".join(str(c.get(o, 0)) for o in OUT)
              + f" | {st.median(ds):.0f} | {st.mean(ds):.0f} |")


print("## Outcomes")
c = Counter(r["outcome"] for r in rows)
for o in OUT:
    print(f"- {o}: {c.get(o, 0)}")

ds = sorted(dur(r) for r in rows if dur(r) is not None)
q = st.quantiles(ds, n=4)
print(f"\n## Duration (h), n={len(ds)}: min {ds[0]:.0f}, q1 {q[0]:.0f}, median {q[1]:.0f}, q3 {q[2]:.0f}, max {ds[-1]:.0f}")
bins = [(0, 6), (6, 12), (12, 24), (24, 48), (48, 96), (96, 1000)]
for lo, hi in bins:
    n = sum(lo <= d < hi for d in ds)
    print(f"- {lo}-{hi} h: {n} " + "#" * n)

table(tanks, "J tanks present")
table(flank, "flank threat")
table(prep, "prep")
table(lambda r: r["axis"], "axis")
table(lambda r: r["start"][:7], "month")
table(lambda r: r["night"] or "?", "decisive action at night")
table(lambda r: r["def_state"].split(";")[0].split(":")[0].split("(")[0].strip() or "unknown", "def_state")

print("\n## Field fill rate")
for f in rows[0]:
    n = sum(bool(r[f].strip()) for r in rows)
    print(f"- {f}: {n}/{len(rows)}")
