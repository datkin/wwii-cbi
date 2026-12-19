"""Build units/oob_timeline.csv (+ oob_conflicts.csv, oob_unresolved.csv).

oob_timeline.csv: unit_id,parent_id,rel,from_date,to_date,src,conf,note
  1. Seed: every unit's parent-at-start from units.csv (Dec 1941 charts: Kirby App.10, Percival App.B, Kirby App.15; later arrivals
     start at their first dated mention).
  2. Dated `oob` records of the landed batches, in date order (rel part_of changes the unit's parent; under_command/attached/detached
     are overlays that do not end the part_of row; undated records are listed with an empty from_date and never change state).
  3. The 8 Feb 1942 reconstruction (sources/text/reconstructed/oob_1942-02-08.csv) is compared with the state reached by 2; any
     difference is a CONFLICT row in oob_conflicts.csv, and the reconstruction's parent is added from 1942-02-08.
Conflicts are noted, not silently resolved: a part_of record that contradicts a REFERENCE row opens a new row (conf m) and is listed.
usage: python3 units/build_timeline.py <batch.jsonl>...
"""
import csv
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_aliases as BA  # noqa: E402
from resolve import Resolver  # noqa: E402

REF_SRC = ("app10", "appB", "app15", "app21", "reconstructed")
STATE_RELS = ("under_command", "attached", "detached")
MODEL = ("part_of",) + STATE_RELS
RANK = {"army_group": 9, "army": 8, "command": 7, "corps": 7, "fortress": 6, "div": 6, "bde": 5, "regt": 4, "bn": 3, "hq": 3, "coy": 2, "bty": 2, "sqn": 2,
        "det": 4, "force": 5, "grp": 4, "fleet": 6, "": 3}
EQUIV = {("C_CMDRESERVE", "C_MALAYA")}   # the reconstruction names HQ Malaya Command for units in the Command Reserve
OVERLAY_PARENTS = ("force", "det", "grp", "fleet")   # task forces / detachments: part_of them is an operational overlay, not a change of parent


def load(files):
    for f in files:
        for ln in open(f):
            if ln.strip():
                yield json.loads(ln)


def single(res):
    ids = [i for i in res.ids if not i.endswith("_GEN")]
    return ids


# arrival dates of formations that reached Malaya after 7 Dec 1941 (units/BMH_CROSSCHECK.md)
_A45 = "prasad:4578 (first reinforcement convoy, 3 Jan 1942, brought 45 Ind Bde); bmh/indep note 1 (arrived January 1942)"
_A44 = "44 Ind Bde arrived 22 Jan 1942 (C_44BDE); bmh/indep note 1 (arrived January 1942)"
ARRIVAL = {"C_45BDE": ("1942-01-03", _A45), "C_7_6RAJ": ("1942-01-03", _A45), "C_4_9JAT": ("1942-01-03", _A45), "C_5_18GARH": ("1942-01-03", _A45),
           "C_6_1PJB": ("1942-01-22", _A44), "C_7_8PJB": ("1942-01-22", _A44), "C_6_14PJB": ("1942-01-22", _A44)}


def main(files):
    R = Resolver()
    U = R.units
    recs = list(load(files))
    # first dated mention of each unit
    first = {}
    for r in recs:
        if not r.get("d"):
            continue
        for role in ("u", "att", "def", "par"):
            for nm, res in R.record(r, role):
                for i in single(res):
                    if i in U and (i not in first or r["d"] < first[i]):
                        first[i] = r["d"]
    rows = []   # dicts
    openrow = {}  # (unit, "org"|"op") -> row

    def add(u, p, rel, frm, to, src, conf, note="", ref=False):
        row = dict(unit_id=u, parent_id=p, rel=rel, from_date=frm, to_date=to, src=src, conf=conf, note=note, _ref=ref)
        rows.append(row)
        return row

    for u, r in U.items():
        if not r["parent"]:
            continue
        in_dec = any(k in r["src"] for k in REF_SRC[:3]) or r["src"].startswith("gold")
        frm = ("1941-12-07" if r["side"] == "C" else "1941-12-08") if in_dec else first.get(u, "")
        conf = "h" if in_dec and any(k in r["src"] for k in REF_SRC[:3]) else ("m" if frm else "l")
        note = "parent at start (units.csv)" + ("" if in_dec else "; start = first dated mention")
        if u in ARRIVAL:   # late arrivals whose 'gold' src would otherwise date them to 7 Dec 1941
            frm, why = ARRIVAL[u]
            conf, note = "m", "parent at start (units.csv); start = arrival in Malaya: " + why
        row = add(u, r["parent"], "part_of", frm, "", r["src"], conf, note, True)
        openrow[(u, "org")] = row
    conflicts, unresolved, skipped_sub, applied = [], [], 0, 0
    oobs = [r for r in recs if r["r"] == "oob"]
    dated = sorted([r for r in oobs if r.get("d")], key=lambda r: (r["d"], r["src"], r["s"][0]))
    for r in oobs:
        if not r.get("d"):
            us, ps = R.record(r, "u"), R.record(r, "par")
            for nm, res in us:
                for pn, pres in ps:
                    ui, pi = single(res), single(pres)
                    if len(ui) == 1 and len(pi) == 1 and ui[0] != pi[0] and not res.sub:
                        add(ui[0], pi[0], r["rel"], "", "", f"{r['src']}:{r['s'][0]}", "l", "undated record: not applied to state")
    seen = set()
    for r in dated:
        us, ps = R.record(r, "u"), R.record(r, "par")
        if len(ps) != 1:
            continue
        pn, pres = ps[0]
        pi = single(pres)
        for nm, res in us:
            ui = single(res)
            src = f"{r['src']}:{r['s'][0]}"
            if not ui or len(pi) != 1:
                unresolved.append((r["src"], r["s"][0], r.get("d", ""), nm, r["rel"], pn, "u" if not ui else "par"))
                continue
            if res.sub:
                skipped_sub += 1
                continue
            if r["rel"] not in MODEL:
                continue
            for u in ui:
                p = pi[0]
                k = (u, p, r["rel"], r["d"])
                if u == p or k in seen:
                    continue
                seen.add(k)
                conf = r.get("c", "m")
                if res.conf in ("m", "l") or pres.conf in ("m", "l") or len(ui) > 1:
                    conf = "l" if conf == "l" or res.conf == "l" or pres.conf == "l" else "m"
                if r["rel"] == "part_of" and U[p]["echelon"] in OVERLAY_PARENTS:
                    cur = openrow.get((u, "op"))
                    if cur and cur["parent_id"] == p:
                        continue
                    if cur and cur["to_date"] == "":
                        cur["to_date"] = r["d"]
                    openrow[(u, "op")] = add(u, p, "part_of", r["d"], "", src, conf, "overlay: member of a task force/detachment (does not replace the formation parent)")
                    applied += 1
                    continue
                if (r["rel"] == "part_of" and RANK.get(U[p]["echelon"], 3) < RANK.get(U[u]["echelon"], 3)
                        and pres.method not in ("context", "subunit_of", "anaphoric") and U[u]["echelon"] not in OVERLAY_PARENTS):
                    # echelons make the direction unambiguous (a corps cannot be part_of a division): apply with parent and member swapped
                    u, p = p, u
                    src += " swapped"
                    seen.add((u, p, r["rel"], r["d"]))
                    cur = openrow.get((u, "org"))
                    if cur and cur["parent_id"] == p:
                        continue                      # swapped record only restates the parent in force
                    if cur:
                        cur["to_date"] = r["d"]
                        if cur["_ref"] and cur["from_date"] and cur["from_date"] <= "1941-12-08":
                            conflicts.append((u, cur["parent_id"], p, cur["src"], src, r["d"], "oob record (applied swapped) changes the Dec-1941 parent"))
                    openrow[(u, "org")] = add(u, p, "part_of", r["d"], "", src, "m", "swapped: record had parent and member reversed (echelons: " + U[u]["echelon"] + " < " + U[p]["echelon"] + ")" + (f"; CHANGE from {cur['parent_id']}" if cur else ""))
                    applied += 1
                    continue
                if r["rel"] == "part_of" and RANK.get(U[p]["echelon"], 3) < RANK.get(U[u]["echelon"], 3):
                    add(u, p, "part_of", r["d"], "", src, "l", "DIRECTION SUSPECT: parent ranks below the member but the parent is a context/overlay descriptor, so the direction is ambiguous; not applied")
                    conflicts.append((u, (openrow.get((u, "org")) or {}).get("parent_id", ""), p, (openrow.get((u, "org")) or {}).get("src", ""), src, r["d"],
                                      "oob record's parent ranks below its member (reversed u/par in the extraction, or an attachment)"))
                    continue
                if r["rel"] == "part_of":
                    cur = openrow.get((u, "org"))
                    if cur and cur["parent_id"] == p:
                        continue                          # restatement
                    if cur and cur["from_date"] and cur["from_date"] > r["d"]:
                        add(u, p, "part_of", r["d"], "", src, "l", f"CONFLICT: precedes the start of the {cur['parent_id']} row ({cur['from_date']})")
                        conflicts.append((u, cur["parent_id"], p, cur["src"], src, r["d"], "record dated before the open row began"))
                        continue
                    if cur:
                        cur["to_date"] = r["d"]
                        note = f"CHANGE from {cur['parent_id']}" + (" (a REFERENCE row: check)" if cur["_ref"] else "")
                        if cur["_ref"] and cur["from_date"] and cur["from_date"] <= "1941-12-08":
                            conflicts.append((u, cur["parent_id"], p, cur["src"], src, r["d"], "oob record changes the Dec-1941 parent"))
                    else:
                        note = ""
                    openrow[(u, "org")] = add(u, p, "part_of", r["d"], "", src, conf if not cur else min(conf, "m"), note)
                elif r["rel"] in ("under_command", "attached"):
                    cur = openrow.get((u, "op"))
                    if cur and cur["parent_id"] == p and cur["rel"] == r["rel"]:
                        continue
                    if cur and cur["to_date"] == "":
                        cur["to_date"] = r["d"]
                    openrow[(u, "op")] = add(u, p, r["rel"], r["d"], "", src, conf, r.get("t", "") and "at " + r["t"])
                elif r["rel"] == "detached":
                    for key in ((u, "op"), (u, "org")):
                        cur = openrow.get(key)
                        if cur and cur["parent_id"] == p and cur["to_date"] == "":
                            cur["to_date"] = r["d"]
                    add(u, p, "detached", r["d"], "", src, conf)
                applied += 1
    # dated reorganisations found in the narrative text by hand (units/oob_reorg.csv): cited in src, approximate dates flagged in note
    rp = os.path.join(HERE, "oob_reorg.csv")
    if os.path.exists(rp):
        for r in sorted(csv.DictReader(open(rp)), key=lambda x: x["from_date"]):
            u, p, rel, d = r["unit_id"], r["parent_id"], r["rel"], r["from_date"]
            src = r["src"] + " (reorg)"
            if rel == "part_of":
                cur = openrow.get((u, "org"))
                if cur and cur["parent_id"] == p:
                    continue
                note = "REORG: " + r["note"]
                if cur:
                    if not cur["to_date"] or cur["to_date"] > d:
                        cur["to_date"] = d
                    note += f"; CHANGE from {cur['parent_id']}"
                openrow[(u, "org")] = add(u, p, "part_of", d, "", src, r["conf"], note)
            else:
                ops = [x for x in rows if x["unit_id"] == u and x["rel"] in ("under_command", "attached") and x["from_date"]]
                later = [x["from_date"] for x in ops if x["from_date"] > d]
                if later:   # earlier than an op row already built from the records: slot it in, closed by the next op row
                    for x in ops:
                        if x["from_date"] < d and (not x["to_date"] or x["to_date"] > d):
                            x["to_date"] = d
                    add(u, p, rel, d, min(later), src, r["conf"], "REORG: " + r["note"])
                    continue
                cur = openrow.get((u, "op"))
                if cur and cur["to_date"] == "":
                    cur["to_date"] = d
                openrow[(u, "op")] = add(u, p, rel, d, "", src, r["conf"], "REORG: " + r["note"])
    # reconstruction comparison
    snap = os.path.join(ROOT, "sources", "text", "reconstructed", "oob_1942-02-08.csv")
    def rid(nm):
        for _s, _l, _h, ids, m, _c, _n, sub in BA.classify(nm.replace("\u2019", "'"), {"C"}, set()):
            if ids and not _s:
                return ids.split(";")[0], m, sub
        return None, "", ""
    nsnap = nmatch = 0
    for r in csv.DictReader(open(snap)):
        u, mu, subu = rid(r["unit"]); p, mp, subp = rid(r["parent"]) if r["parent"] else (None, "", "")
        if not u or not p or subu or u == p or u not in U:
            continue
        nsnap += 1
        state = [x for x in rows if x["unit_id"] == u and x["rel"] == "part_of" and not x["note"].startswith("undated") and not x["note"].startswith("DIRECTION") and not x["note"].startswith("overlay") and (not x["from_date"] or x["from_date"] <= "1942-02-08")
                 and (not x["to_date"] or x["to_date"] > "1942-02-08")]
        # an overlay (under_command/attached) from the same parent also confirms the reconstruction
        overlay = [x for x in rows if x["unit_id"] == u and x["parent_id"] == p and x["rel"] in STATE_RELS and (not x["from_date"] or x["from_date"] <= "1942-02-08")
                   and (not x["to_date"] or x["to_date"] > "1942-02-08")]
        if any(x["parent_id"] == p or (x["parent_id"], p) in EQUIV for x in state) or overlay:
            nmatch += 1
            continue
        old = state[-1] if state else None
        if old:
            conflicts.append((u, old["parent_id"], p, old["src"], "reconstructed/oob_1942-02-08.csv", "1942-02-08",
                              "8 Feb reconstruction differs from the state built from the records; no dated source found in the landed facts (reorganisation not coded as dated oob, or error)"))
            if not old["to_date"]:
                old["to_date"] = "1942-02-07"
                old["note"] += "; closed by 8 Feb reconstruction (change date unknown)"
        add(u, p, "part_of", "1942-02-08", "", "reconstructed/oob_1942-02-08.csv", r["conf"] or "m", f"8 Feb snapshot; {r['state'][:40]}", True)
    rows.sort(key=lambda x: (x["unit_id"], x["from_date"] or "0000", x["rel"]))
    with open(os.path.join(HERE, "oob_timeline.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, ["unit_id", "parent_id", "rel", "from_date", "to_date", "src", "conf", "note"], extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
    EXPL = {("C_53BDE", "1942-01-21"): "EXPLAINED: kirby1:5385 puts 53 Bde under 11th Div only for the counter-attack ('would revert' to 18th Div): temporary under_command, not a change of parent",
            ("C_4_19HYD", "1942-02-08"): "snapshot lists this unit twice (under 12 Bde and under HQ Malaya Command): internal inconsistency of the reconstruction; 12 Bde parent kept",
            ("C_1BAHAW", "1942-02-08"): "snapshot lists Bahawalpur Inf twice (2 coys in 8 Bde, W p.296; ISF task cut, K-fold note 8): reconstruction's own CONFLICT C17",
            ("C_KAPISF", "1942-02-08"): "snapshot lists the ISF unit under HQ Malaya Command (task cut, K-fold note 8) while the Dec-1941 chart has it in Singapore Fortress: no dated source",
            ("C_FMSVF", "1942-02-08"): "FMSVF: kirby1/prasad:4932 puts it under 28 Bde in January; snapshot puts it under 18th Div; no dated source for the move"}
    conflicts = [c if (c[0], c[5]) not in EXPL else c[:6] + (c[6] + "; " + EXPL[(c[0], c[5])],) for c in conflicts]
    # hand-entered conflicts with secondary OOB papers (units/oob_conflicts_manual.csv; e.g. the bmh cross-check): never applied to the state
    mp = os.path.join(HERE, "oob_conflicts_manual.csv")
    if os.path.exists(mp):
        for r in csv.DictReader(open(mp)):
            conflicts.append(tuple(r[k] for k in ("unit_id", "parent_in_timeline", "parent_in_other", "src_timeline", "src_other", "date", "what")))
    with open(os.path.join(HERE, "oob_conflicts.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["unit_id", "parent_in_timeline", "parent_in_other", "src_timeline", "src_other", "date", "what"])
        w.writerows(conflicts)
    with open(os.path.join(HERE, "oob_unresolved.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["src", "s", "date", "u_raw", "rel", "par_raw", "side_unresolved"])
        w.writerows(unresolved)
    print(f"oob_timeline.csv: {len(rows)} rows; {applied} dated oob records applied, {len(unresolved)} not resolvable (oob_unresolved.csv), "
          f"{skipped_sub} sub-unit records skipped; 8 Feb reconstruction: {nmatch}/{nsnap} parent links confirmed, {len(conflicts)} conflicts (oob_conflicts.csv)")


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if not a.startswith("--")])
