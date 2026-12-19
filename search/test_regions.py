#!/usr/bin/env python3
"""Containment checks for map/campaign/place_parents.csv (+ the built index, if present). No pytest: python3 search/test_regions.py"""
import csv, os, sqlite3, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "map", "campaign", "place_parents.csv"))))
par = {}
for r in rows:
    if r["relation"] != "contains":
        par.setdefault(r["place_id"], []).append(r["parent_id"])


def anc(p):
    seen, st = set(), [p]
    while st:
        for q in par.get(st.pop(), ()):
            if q not in seen:
                seen.add(q); st.append(q)
    return seen


CASES = [("parit_sulong", "johore"), ("batu_pahat", "johore"), ("yong_peng", "johore"), ("kluang", "johore"), ("bukit_timah", "singapore_island"),
         ("kampar", "perak"), ("alor_star", "kedah"), ("kota_bharu", "kelantan"), ("singora", "songkhla"), ("singora", "siam_south"),
         ("patani", "pattani"), ("malacca", "malacca_settlement"), ("butterworth", "penang"), ("kuala_lumpur", "selangor"),
         ("kampar", "malaya"), ("johore", "malaya"), ("alor_star", "malaya")]
NOT = [("singora", "malaya"), ("parit_sulong", "perak"), ("bukit_timah", "johore"), ("kuala_lumpur", "negri_sembilan")]
bad = 0
for p, r in CASES:
    ok = r in anc(p)
    bad += not ok
    print("ok  " if ok else "FAIL", p, "in", r)
for p, r in NOT:
    ok = r not in anc(p)
    bad += not ok
    print("ok  " if ok else "FAIL", p, "not in", r)
db = os.path.join(ROOT, "search", "corpus.sqlite")
if os.path.exists(db):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import q, common
    con = common.connect(db)
    for target, must in (("johore", ["parit_sulong", "batu_pahat", "kluang", "yong_peng"]), ("singapore_island", ["bukit_timah"]), ("siam_south", ["singora"])):
        mem = q.members_of(con, target)
        for m in must:
            ok = m in mem
            bad += not ok
            print("ok  " if ok else "FAIL", f"q.members_of({target}) has {m}")
    near = q.near(con, "yong_peng", 10, limit=None, docs=False)
    ok = near["sentences"] and not near["sentences"][0]["vague"] and near["sentences"][-1]["vague"]
    bad += not ok
    print("ok  " if ok else "FAIL", "near yong_peng: precise first, vague last")
print("FAILED" if bad else "all passed", bad)
sys.exit(1 if bad else 0)
