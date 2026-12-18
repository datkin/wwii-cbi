"""Build units/landings.csv: which Japanese ARMY units sailed in which convoy and landed where/when (JM-107 task-organisation and convoy-load records).

columns: unit_id, convoy, embark_date, land_date, landing_place, src, conf, embark_place, escort, note
  unit_id    an Army unit id of units.csv (J_5DIV, J_23BDE, ...); J_25ARMY / J_3AIR when the Navy text names no sub-unit
  convoy     convoy label (Phase I, Phase II, Operation Q, 2nd-wave 56-transport convoy, Operation S, Singora->Endau pair ...)
  embark_date / land_date  ISO dates; land_date blank = planned / aborted / not stated; dates are those of the JM-107 sentence cited
  src        jm107:<sentence numbers>  (extract/full/seg/jm107_all.sents.jsonl numbering, as used by the `s` field of the records)
  conf       h stated; m inferred from adjacent sentences; l weak
  escort     J_ESC1 / J_ESC2 / J_ESCMAIN ids (units.csv, naval)
The table is hand-curated from jmb01/jmb02 (the extraction records alone do not carry the convoy loads); this script validates the unit and escort ids against
units.csv. usage: python3 units/build_landings.py
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
COLS = ["unit_id", "convoy", "embark_date", "land_date", "landing_place", "src", "conf", "embark_place", "escort", "note"]

P1, P2, Q, W2, S, S18, ENDAU = ("Phase I (26 transports, 8 Dec)", "Phase II (41 transports, 16 Dec)", 'Operation "Q" (Kuantan, suspended)',
                                "2nd wave (56 transports, Pescadores-Singora, 8 Jan)", 'Operation "S" (Endau, aborted 10 Jan)',
                                "18th Div main force (11 transports, Singora 22 Jan)", "Singora-Endau pair (Kansai Maru, Canberra Maru)")
ROWS = [
    # unit, convoy, embark, land, place, src, conf, embark place, escort, note
    ("J_5DIV", P1, "1941-12-04", "1941-12-08", "Singora", "jm107:184, 237, 259", "h", "Samah (Hainan)", "J_ESC1;J_ESCMAIN",
     "Hq 5th Div, 6 inf bns, 4 arty btries, 3 tank cos, air base unit, service units; surprise landing, anchorage reached c.0001, landed by 0400"),
    ("J_5DIV", P1, "1941-12-04", "1941-12-08", "Patani; Thepha", "jm107:184, 259, 431", "h", "Samah (Hainan)", "J_ESC1;J_ESCMAIN",
     "3 inf bns, 2 arty btries, 1 tank co, air base unit, service units of 5th Div (the Ando Detachment landed at Patani and Thepha: s431)"),
    ("J_42INF", P1, "1941-12-04", "1941-12-08", "Patani; Thepha", "jm107:431", "m", "Samah (Hainan)", "J_ESC1",
     "Ando Detachment = 42nd Inf Regt (alias table); JM-107 names the detachment, not the regiment; part of the 3-bn Patani/Thepha group above"),
    ("J_23BDE", P1, "1941-12-04", "1941-12-08", "Kota Bharu", "jm107:184, 261, 429", "h", "Samah (Hainan)", "J_ESC1",
     "Takumi Det (18th Div): Hq 23d Bde, 3 inf bns, 1 arty btry, air base unit, service unit; landing began 0130 against fire from the beach (s261); Navy escorts under R.Adm Hashimoto"),
    ("J_UNODET", P1, "1941-12-05", "1941-12-08", "Nakhon; Prachuap; Chumphon; Bandon", "jm107:185, 242, 243, 259-260", "h", "Saint Jacques / Phuquoc Island", "J_ESC2",
     "3 inf bns of 55th Div, 1 arty coy, 1 signal unit (15th Army; Thailand, not Malaya); Kashii left Saint Jacques 5 Dec evening, Shimushu left Phuquoc 7 Dec with 3 transports"),
    ("J_25ARMY", P2, "1941-12-13", "1941-12-16", "Patani; Kota Bharu; Singora", "jm107:405, 412, 417", "h", "Camranh Bay", "J_ESC1;J_ESCMAIN",
     "Phase II Landing Force, 41 transports: reinforcements for the 25th Army elements already ashore; unit make-up NOT itemised in JM-107; escort of 14 warships incl. Sendai"),
    ("J_23BDE", P2 + " - the two slower transports", "1941-12-12", "1941-12-16", "Singora", "jm107:411, 417", "m", "Camranh Bay", "J_ESC1",
     "'forces of the Takumi Detachment' left a day ahead; arrival date not given separately, convoy entered anchorage before noon 16 Dec"),
    ("J_18DIV", Q, "1941-12-26", "1941-12-30", "Kota Bharu (via Singora 27 Dec)", "jm107:438, 446-447, 456, 461-464", "m", "Saint Jacques", "J_ESC1",
     "two inf bns of 18th Div on Ryujo Maru and Asaka Maru; Kuantan landing suspended 28 Dec, the two transports then went Singora->Kota Bharu 28/29 Dec (escorts Asagiri, Amagiri), unloaded 30 Dec; the Takumi Det took Kuantan overland on 31 Dec (s466)"),
    ("J_25ARMY", W2, "1941-12-31", "1942-01-08", "Singora", "jm107:488, 493, 498", "h", "Pescadores (assembled 28 Dec)", "J_ESC2;J_ESCMAIN",
     "43 transports with the main body of the 25th Army (rest of the 56 went to Bangkok); unit make-up not itemised in JM-107 (JM-54/Kirby give the Guards and 21st Inf)"),
    ("J_15ARMY", W2, "1941-12-31", "1942-01-08", "Bangkok", "jm107:494, 499, 481", "m", "Pescadores", "J_ESC2",
     "12 transports with 15th Army troops; Meiko Maru (15th Army paratroop units) sank 3 Jan, 1,500 rescued (s489-490)"),
    ("J_18DIV", S, "1942-01-08", "", "Endau (aborted; convoy returned to Camranh Bay 10 Jan)", "jm107:523, 533-534", "h", "Humen (south China)", "J_ESC1",
     "main force of 18th Div on 11 transports (13 planned) for Operation S; recalled for air threat; the landing was then dropped (s537-538)"),
    ("J_18DIV", S18, "1942-01-20", "1942-01-22", "Singora", "jm107:544, 588, 592-593", "h", "Camranh Bay", "J_ESC1",
     "main body of 18th Div on 11 transports, debarked without incident 1800; plan changed from Endau to Singora (s588)"),
    ("J_3AIR", ENDAU, "1942-01-24", "1942-01-26", "Endau", "jm107:545, 589, 594-599", "m", "Singora", "J_ESC1",
     "Army air units (two transports), fuel and bombs for the Air Force; debarked 26-27 Jan, four air raids 26 Jan, Thanet sunk 27 Jan"),
    ("J_35BDE", "Borneo Occupation Force convoy (Kawaguchi Det + Borneo Base Force)", "", "", "Miri; Seria; Kuching", "jm107:370, 379", "m", "", "J_ESC2",
     "scheduled landing; actual dates not in jmb01/jmb02 (Borneo, not Malaya)"),
]


def main():
    units = {r["id"] for r in csv.DictReader(open(os.path.join(HERE, "units.csv")))}
    bad = []
    for r in ROWS:
        for u in [r[0]] + [e for e in r[8].split(";") if e]:
            if u not in units:
                bad.append(u)
    if bad:
        sys.exit("unknown unit ids: " + ", ".join(sorted(set(bad))))
    with open(os.path.join(HERE, "landings.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(COLS); w.writerows(ROWS)
    print(f"landings.csv: {len(ROWS)} rows, {len({r[0] for r in ROWS})} units")


if __name__ == "__main__":
    main()
