"""Build units/commanders.csv: unit_id,name,from_date,to_date,ev,src,conf,note,unit_raw

Rows come from (1) commanders_seed.SEED: commanders named in the reference OOBs (ev = in_command, as at the chart date);
(2) every `cmd` record in the landed batches, with the unit resolved by units/resolve.py or, where the record's `u` is empty or
unresolved, by commanders_seed.CMD_FIX (src:sentence:who -> unit); (3) SUPPLEMENT: events in the text that were not coded as `cmd`.
to_date of an assumed/in_command row = the date of the next change of commander of that unit, or of the killed/captured/relieved row of
the same man. usage: python3 units/build_commanders.py <batch.jsonl>...
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import commanders_seed as CS  # noqa: E402
from resolve import Resolver  # noqa: E402

SUPPLEMENT = [  # (unit, name, date, ev, src, conf, note)
    ("C_9DIV", "Major-General Barstow", "1942-01-28", "killed", "prasad:5531 (Percival 2666 gives the date; Kirby 5771)", "h",
     "not coded as cmd in the Prasad batch: 'Major-General Barstow disappeared, whose body was later found by the Japanese'"),
    # britishmilitaryhistory.co.uk 9 Ind Div OOB (cache/uploads/bmh_9_Indian_Division_1940-42.pdf), note 2; see units/BMH_CROSSCHECK.md
    ("C_8BDE", "Brigadier W. O. Lay", "1942-01-14", "assumed", "bmh/9ind note 2", "m",
     "transferred from 6 Ind Bde to replace Key, promoted to 11 Div on 14 Jan (Key: prasad:4843-4844); Percival 2190 names Lay but gives no date"),
    ("C_8BDE", "Colonel W. A. Trott", "1942-01-28", "assumed", "bmh/9ind note 2", "m",
     "GSO 1 of 9 Div, appointed after Lay was sacked following the events of 27-28 Jan (day approximate: 28 or 29 Jan); Percival 3191 undated"),
    ("J_4GDS", "Col Masaki", "1941-12-08", "in_command", "jacar:C14110708200@1314; jawiki", "h",
     "signs 4 Gds regimental orders 26-31 Dec 1941; to ~1 Jan 1942 (jawiki: Kokushi from 2 Jan)"),
]
HOLD = ("assumed", "in_command")


def key(name):
    n = re.sub(r"[^a-z\- ]", "", name.lower())
    toks = [t for t in n.split() if t not in ("the", "of", "commander", "commanding", "officer")]
    return toks[-1] if toks else n


def main(files):
    R = Resolver()
    rows, skipped = [], []
    for u, name, d, src in CS.SEED:
        rows.append(dict(unit_id=u, name=name, from_date=d, to_date="", ev="in_command", src=src, conf="h", note="stated as commanding at the chart date", unit_raw=""))
    for f in files:
        for ln in open(f):
            if not ln.strip():
                continue
            r = json.loads(ln)
            if r["r"] != "cmd":
                continue
            who = r.get("who", "")
            if any(w in who for w in CS.CMD_SKIP_WHO):
                skipped.append((r["src"], r["s"][0], who, "not a ground-unit commander"))
                continue
            sid = f"{r['src']}:{r['s'][0]}"
            fix = CS.CMD_FIX.get((r["src"], r["s"][0], who))
            unit, note, conf = fix, "", "h"
            if not unit:
                res = R.record(r, "u")
                if res and res[0][1].ids and not res[0][1].ids[0].endswith("_GEN"):
                    unit = res[0][1].ids[0]
                    if len(res[0][1].ids) > 1:
                        note = "unit ambiguous: " + ";".join(res[0][1].ids); conf = "l"
                    elif res[0][1].conf in ("m", "l"):
                        conf = "m"
            else:
                note, conf = "unit from CMD_FIX (record's u empty/unresolved)", "m"
            if not unit:
                skipped.append((r["src"], r["s"][0], who, f"unit '{r.get('u','')}' unresolved"))
                continue
            n2 = (r.get("note") or "")[:90]
            rows.append(dict(unit_id=unit, name=who, from_date=r.get("d", ""), to_date="", ev=r["ev"], src=sid, conf=conf,
                             note="; ".join(x for x in (note, n2, "" if r.get("d") else "date not given") if x), unit_raw=r.get("u", "")))
    for u, name, d, ev, src, conf, note in SUPPLEMENT:
        rows.append(dict(unit_id=u, name=name, from_date=d, to_date="", ev=ev, src=src, conf=conf, note=note, unit_raw=""))
    # de-duplicate
    seen, out = set(), []
    for r in rows:
        k = (r["unit_id"], key(r["name"]), r["from_date"], r["ev"])
        if k in seen:
            continue
        seen.add(k); out.append(r)
    rows = out
    # fill to_date
    by_unit = {}
    for r in rows:
        by_unit.setdefault(r["unit_id"], []).append(r)
    for u, rs in by_unit.items():
        for r in rs:
            if r["ev"] not in HOLD:
                r["to_date"] = r["from_date"]
                continue
            same_term = [x for x in rs if x is not r and x["ev"] in ("killed", "captured", "relieved", "wounded") and key(x["name"]) == key(r["name"])]
            ends = [x["from_date"] for x in same_term if x["from_date"] and r["from_date"] and x["from_date"] >= r["from_date"]]
            ends += [x["from_date"] for x in rs if x is not r and x["ev"] == "assumed" and x["from_date"] and r["from_date"]
                     and x["from_date"] > r["from_date"] and key(x["name"]) != key(r["name"])]
            if ends:
                r["to_date"] = min(ends)
            elif same_term:
                r["note"] = (r["note"] + "; " if r["note"] else "") + "ended by an undated " + same_term[0]["ev"] + " event"
    rows.sort(key=lambda r: (r["unit_id"], r["from_date"] or "9999", r["name"]))
    with open(os.path.join(HERE, "commanders.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, ["unit_id", "name", "from_date", "to_date", "ev", "src", "conf", "note", "unit_raw"])
        w.writeheader(); w.writerows(rows)
    with open(os.path.join(HERE, "commanders_skipped.txt"), "w") as f:
        for s in skipped:
            f.write("\t".join(map(str, s)) + "\n")
    print(f"commanders.csv: {len(rows)} rows ({sum(1 for r in rows if r['ev'] != 'in_command')} cmd-record/supplement events); {len(skipped)} skipped -> commanders_skipped.txt")


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if not a.startswith("--")])
