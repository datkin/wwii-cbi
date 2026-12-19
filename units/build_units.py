"""Build units/units.csv = units_proto.csv (the 108-unit prototype, ids frozen) + corrections + ext_defs.DEFS.

usage: python3 units/build_units.py        (writes units/units.csv; prints a summary; also writes units/units_added.txt)

Parent-at-start corrections to the prototype are listed in PARENT_FIX (each is logged in the unit's note). Ids never change.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ext_defs import DEFS  # noqa: E402

COLS = ["id", "side", "short", "name", "echelon", "type", "parent", "est_men", "est_tanks", "src", "note"]

PARENT_FIX = {  # id: (new parent, reason)
    "C_2LOYALS": ("C_1MALAYABDE", "Kirby App.10 / Percival App.B: 1 Malaya Bde (prototype had Malaya Cmd)"),
    "C_1BAHAW": ("C_AFDEF", "Kirby App.10: Airfield Defence Troops (two coys were with 8 Bde in Feb, W p.296)"),
    "C_JATPJB": ("C_15BDE", "Kirby App.10: 2/9th Jat in 15 Ind Bde at 7 Dec (prototype: L of C)"),
    "C_3_17DOG": ("C_8BDE", "Kirby App.10 / Percival App.B: 8 Ind Bde (prototype: L of C)"),
    "C_2_16PJB": ("C_6BDE", "Kirby App.10: 6 Ind Bde at 7 Dec; to 28 Bde only when 6/15 Bde was reshaped"),
    "C_5_14PJB": ("C_PENANG", "Kirby App.10 / Percival App.B: Penang Fortress at 7 Dec (12 Bde from 1 Jan, see timeline)"),
    "C_2SEL": ("C_FMSVF", "FMSVF battalion (prototype: L of C)"),
    "C_3SEL": ("C_FMSVF", "FMSVF battalion (prototype: L of C)"),
    "C_3NS": ("C_FMSVF", "FMSVF battalion (prototype: L of C)"),
    "C_FMSVF_AC": ("C_FMSVF", "FMSVF armoured car company"),
    "C_2MALAY": ("C_1MALAYABDE", "reconstructed/oob_1942-02-08.csv; not in the Dec 1941 charts"),
    # bmh cross-check (units/BMH_CROSSCHECK.md): parents at start that disagreed with Kirby App.10 itself
    "C_12BDE": ("C_MALAYA", "Kirby App.10: 12 Ind Bde directly under H.Q. Malaya Command (Command reserve) at 7 Dec; bmh/indep note 1 agrees; "
                            "under III Corps / 11 Div only by the dated under_command rows (kirby1:3812, 4161)"),
    "C_272ATK": ("C_9DIV", "Kirby App.10 '1st Bty. 80th A/Tk. Regt.' under 9th Indian Div = 272 Bty (prasad:2950 '80 A/Tk Regt (less 272 Battery "
                           "with the 9th Indian Division)'; bmh/9ind note 9); with Moir's L of C force only from 2 Jan (prasad:4619; kirby1:4735)"),
    "C_73BTY": ("C_5FD", "73 Fd Bty is a battery of 5th Fd Regt (bmh/9ind, divisional troops); supporting 8 Bde at 8 Dec, "
                         "transferred 'from 8th Brigade' to Moir 1 Jan (kirby1:4719); L of C was a dated attachment, see oob_reorg.csv"),
    "C_56INF": ("J_23BDE", ""), "J_56INF": ("J_23BDE", "Kirby App.15: 23rd Inf Bde (Takumi)"),
    "J_55INF": ("J_23BDE", "Kirby App.15: 23rd Inf Bde (Takumi)"),
    # J_114INF: no correction. The prototype parent (J_18DIV) is right; an earlier fix to J_35BDE was wrong (see FIELD_FIX note).
}
FIELD_FIX = {  # id: {field: value}
    "J_11INF": {"est_men": "2600"}, "J_41INF": {"est_men": "2600"}, "J_21INF": {"est_men": "2600"}, "J_42INF": {"est_men": "2600"},
    "J_4GDS": {"est_men": "2600"}, "J_5GDS": {"est_men": "2600"},
    "J_5DIV": {"est_men": "15342"}, "J_IGD": {"est_men": "12649"}, "J_18DIV": {"est_men": "22206"},
    "J_25ARMY": {"est_men": "125408"}, "J_3TKGP": {"est_tanks": "179"},
    "J_114INF": {"note": "18th Division (Mutaguchi), in Malaya and on Singapore Island, NOT Borneo: sailed from Humen (Canton) 9 Jan 1942, "
                         "landed Singora 22 Jan (ja.wikipedia 歩兵第114連隊, after Senshi Sosho; sources/jawiki/j_unit_events.csv; "
                         "sources/JAPANESE_SOURCES_REPORT.md); Kirby App.25: '114th Infantry Regiment (less one company)' = 18th Div Left Wing; "
                         "JM-54 p.111: left flank built on III/114 under the 114th commander, crossing 00:15 9 Feb (8/9 Feb night); "
                         "JM-54 p.102: one company ('6th Troop') detached. Only 35 Bde HQ + 124th Inf (Kawaguchi Det) went to Borneo"},
    "J_55INF": {"short": "55 Inf (Kiba)",
                "name": "55th Infantry Regiment (Kiba [木庭] Detachment; JM-54 'KIBA'/'Kiniwa'; Prasad 'Koba')"},
}
FIELD_NOTE = {"J_5DIV": "Kirby App.15: 15,342 men, 1,008 vehicles (mechanized)", "J_IGD": "Kirby App.15: 12,649 men, 914 vehicles",
              "J_18DIV": "Kirby App.15: 22,206 men, 5,707 horses", "J_25ARMY": "Kirby App.15 note 1: 125,408 earmarked (A 88,689 + B 36,719); far fewer landed",
              "J_3TKGP": "Kirby App.15 note 3: 79 medium + 100 light at end Jan 1942 (after 2nd Tank Regt left)",
              "J_55INF": "detachment name is Kiba (木庭支隊, ja.wikipedia after Senshi Sosho; JM-54 KIBA), not Koba (Prasad's reading)"}


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "units_proto.csv"))))
    ids = {r["id"] for r in rows}
    log = []
    for r in rows:
        if r["id"] in PARENT_FIX and PARENT_FIX[r["id"]][1]:
            p, why = PARENT_FIX[r["id"]]
            if r["parent"] != p:
                log.append(f"{r['id']}: parent {r['parent']} -> {p} ({why})")
                r["note"] = (r["note"] + "; " if r["note"] else "") + f"parent corrected from {r['parent']}: {why}"
                r["parent"] = p
        for k, v in FIELD_FIX.get(r["id"], {}).items():
            r[k] = v
        if r["id"] in FIELD_NOTE:
            r["note"] = (r["note"] + "; " if r["note"] else "") + FIELD_NOTE[r["id"]]
    added = []
    for d in DEFS:
        i, side, short, name, ech, typ, par, men, tk, src, note, _rx = d
        if i in ids:
            continue
        ids.add(i)
        rows.append(dict(id=i, side=side, short=short, name=name, echelon=ech, type=typ, parent=par, est_men=men, est_tanks=tk, src=src, note=note))
        added.append(i)
    bad = [r["id"] for r in rows if r["parent"] and r["parent"] not in ids]
    if bad:
        print("WARNING parents missing:", bad, file=sys.stderr)
    with open(os.path.join(HERE, "units.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
    open(os.path.join(HERE, "units_parent_fixes.txt"), "w").write("\n".join(log) + "\n")
    open(os.path.join(HERE, "units_added.txt"), "w").write("\n".join(added) + "\n")
    print(f"units.csv: {len(rows)} units ({len(added)} added, {len(log)} parent corrections)")


if __name__ == "__main__":
    main()
