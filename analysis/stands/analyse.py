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
    if not t or t.startswith("unknown"):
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


BAD = {"broken", "cut_off", "surrendered"}


def at(r):
    """AT guns recorded for the stand (def_atk_guns filled). A proxy for 'AT cover', not a coding of it."""
    return "AT" if r["def_atk_guns"].strip() else "no AT recorded"


def headline():
    """The headline statistics quoted in STANDS.md, the rule ledger and the campaign-framing addendum."""
    print("## Headline")
    c = Counter(r["outcome"] for r in rows)
    print("- outcomes: " + ", ".join(f"{o} {c.get(o, 0)}" for o in OUT) + f" (n={len(rows)})")
    ds = sorted(dur(r) for r in rows if dur(r) is not None)
    q = st.quantiles(ds, n=4)
    print(f"- duration: median {q[1]:.0f} h, IQR {q[0]:.0f}-{q[2]:.0f} h (n={len(ds)}, max {ds[-1]:.0f})")
    tk = [r for r in rows if tanks(r) == "yes"]
    for k in ("AT", "no AT recorded"):
        g = [r for r in tk if at(r) == k]
        print(f"- J tanks present, {k}: {len(g)} stands, {sum(r['outcome'] in BAD for r in g)} broken/cut off/surrendered")
    no = [r for r in rows if tanks(r) == "no"]
    print(f"- J tanks absent: {len(no)} stands, {sum(r['outcome'] in BAD for r in no)} broken/cut off/surrendered")
    br = [r for r in rows if r["outcome"] == "broken"]
    print(f"- broken at night: {sum(r['night'] == 'y' for r in br)} of {len(br)}")
    k = sum(bool(r["att_men_lo"].strip() or r["att_men_hi"].strip()) for r in rows)
    print(f"- attacker strength known (att_men_lo or _hi): {k} of {len(rows)}")
    print()


headline()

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
