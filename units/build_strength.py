"""Build units/strength_timeline.csv: unit_id,date,men,off,ors,all,fmen,guns,tanks,pct,strw,kind,basis,src,conf,note,unit_raw

Only what a source states. kind:
  establishment  paper strength from the reference OOBs (Kirby App.15 notes 1,3; units.csv est_men/est_tanks with their src)
  reported       a `ud` record with a count or fraction (men/off/ors/all/fmen/guns/tanks/pct/strw)
  after_loss     a `ud` whose own words say reduced / left with / remained / survivors, and `loss` records of cat 'survivors'
Ranges are kept as printed ([lo, hi]); nothing is summed or converted (pct stays pct). usage: python3 units/build_strength.py <batch.jsonl>...
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from resolve import Resolver  # noqa: E402
import build_aliases as BA  # noqa: E402

COLS = ["unit_id", "date", "men", "off", "ors", "all", "fmen", "guns", "tanks", "pct", "strw", "kind", "basis", "src", "conf", "note", "unit_raw"]
AFTER = re.compile(r"reduc|left with|only|remain|survivor|after|dwindl|mustered|numbered", re.I)
ESTAB = [  # (unit, date, field, value, strw, src)
    ("J_1TK", "1941-12-08", "tanks", "57", "37 medium + 20 light (3 medium coys of 10 medium+2 light each; 1 light coy of 10; HQ 2M+1L; munition train 5M+3L)", "kirby/app15.md notes 3-4"),
    ("J_6TK", "1941-12-08", "tanks", "57", "37 medium + 20 light", "kirby/app15.md note 3"),
    ("J_14TK", "1941-12-08", "tanks", "45", "45 light", "kirby/app15.md note 3"),
    ("J_3TKGP", "1942-01-31", "tanks", "179", "79 medium + 100 light (HQ 5+5; 1st, 6th, 14th Regts; one light coy 10) after 2nd Tank Regt left 29 Jan", "kirby/app15.md note 3"),
]


def main(files):
    R = Resolver()
    rows = []
    U = R.units
    for u, r in U.items():
        if r["est_men"] or r["est_tanks"]:
            rows.append(dict(unit_id=u, date="1941-12-08" if r["side"] == "J" else "", men=r["est_men"], tanks=r["est_tanks"], kind="establishment",
                             basis="stated", src=r["src"], conf="h" if "app15" in r["src"] else "m", note="units.csv est_men/est_tanks: " + r["note"][:80]))
    for u, d, fld, v, strw, src in ESTAB:
        rows.append(dict(unit_id=u, date=d, strw=strw, kind="establishment", basis="stated", src=src, conf="h", **{fld: v}))
    n_ud = n_loss = 0
    for f in files:
        for ln in open(f):
            if not ln.strip():
                continue
            r = json.loads(ln)
            if r["r"] not in ("ud", "loss"):
                continue
            sid = f"{r['src']}:{r['s'][0]}"
            if r["r"] == "ud":
                if not any(k in r for k in ("men", "off", "ors", "all", "fmen", "guns", "tanks", "pct", "strw")):
                    continue
                kind = "after_loss" if AFTER.search(" ".join(str(r.get(k, "")) for k in ("strw", "cond", "note"))) else "reported"
                nr = 1
            else:
                if r.get("cat") != "survivors":
                    continue
                kind, nr = "after_loss", 2
            res = R.record(r, "u")
            if not res:
                continue
            nm, rs = res[0]
            ids = [i for i in rs.ids if not i.endswith("_GEN")]
            unit = ";".join(ids) if len(ids) <= 1 else ids[0]
            conf = r.get("c", "m") if rs.conf in ("", "h") else ("l" if rs.conf == "l" else "m")
            note = "; ".join(x for x in ((r.get("note") or "")[:80], (r.get("cond") or "")[:60], f"nq={r['nq']}" if r.get("nq") else "",
                                         "ids ambiguous: " + ";".join(ids) if len(ids) > 1 else "", "sub-unit of " + (ids[0] if ids else "") if rs.sub else "") if x)
            if nr == 1:
                n_ud += 1
                rows.append(dict(unit_id=unit, date=r.get("d", ""), men=json.dumps(r["men"]) if isinstance(r.get("men"), list) else r.get("men", ""),
                                 off=r.get("off", ""), ors=r.get("ors", ""), all=r.get("all", ""), fmen=r.get("fmen", ""), guns=r.get("guns", ""),
                                 tanks=r.get("tanks", ""), pct=r.get("pct", ""), strw=r.get("strw", ""), kind=kind, basis=r["b"], src=sid, conf=conf, note=note, unit_raw=nm))
            else:
                n_loss += 1
                rows.append(dict(unit_id=unit, date=r.get("d", ""), men=r.get("n", "") if r.get("of", "men") == "men" else "", off=r.get("off", ""), ors=r.get("ors", ""),
                                 pct=r.get("n", "") if r.get("of") == "percent" else "", kind=kind, basis=r["b"], src=sid, conf=conf, note=note + "; loss cat survivors", unit_raw=nm))
    # hand corrections from other sources (strength_manual.csv): action=add appends a row; action=annotate appends to the note of the matching unit/date/src-prefix row
    mp = os.path.join(HERE, "strength_manual.csv")
    if os.path.exists(mp):
        for m in csv.DictReader(open(mp)):
            if m["action"] == "add":
                rows.append({k: m[k] for k in ("unit_id", "date", "src", "men", "kind", "basis", "conf", "note", "unit_raw")})
            elif m["action"] == "annotate":
                hit = [r for r in rows if r.get("unit_id") == m["unit_id"] and r.get("date") == m["date"] and r["src"].startswith(m["src"].split(":")[0])]
                for r in hit:
                    r["note"] = "; ".join(x for x in (r.get("note", ""), m["note"]) if x)
                if not hit:
                    print("strength_manual: no row for", m["unit_id"], m["date"], m["src"])
    unres = [r for r in rows if not r.get("unit_id")]
    rows = [r for r in rows if r.get("unit_id")]
    with open(os.path.join(HERE, "strength_unresolved.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, COLS, restval=""); w.writeheader(); w.writerows(unres)
    rows.sort(key=lambda r: (r["unit_id"], r.get("date") or "0000", r["src"]))
    with open(os.path.join(HERE, "strength_timeline.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, COLS, restval=""); w.writeheader(); w.writerows(rows)
    print(f"strength_timeline.csv: {len(rows)} rows (ud {n_ud}, survivors {n_loss}, establishment {sum(1 for r in rows if r['kind']=='establishment')}); {len(unres)} more with unresolved unit -> strength_unresolved.csv")


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if not a.startswith("--")])
