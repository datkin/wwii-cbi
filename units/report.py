"""Write units/OOB_REPORT.md and append a line to units/round_log.csv.   usage: python3 units/report.py <batch.jsonl>... [--close-round]   (--close-round: the next report diffs units against this round and the round is logged)

Coverage definitions
  occurrence : every non-empty unit-name string in the roles u, par, att, def (+ by, to on ord; by on dem/eq; who on cmd), pu excluded
  resolved   the name maps to >=1 unit id (person names count: they map to the unit commanded on the record date)
  generic    side-level reference ('the enemy', 'Japanese troops'): maps to C_GEN / J_GEN, no unit
  anaphoric  pronoun / antecedent forms ('the brigade', 'his battalion', 'the Divisional Commander'): per-record resolution only
  nonunit    places, ships, aircraft, civil and political bodies in a unit field
  unresolved everything else (incl. bare sub-unit names with no pu)
  record     'resolved' if every primary name of the record resolves to a unit (or generic): ud/pos/mv/loss/eq/x/cmd -> u; oob -> u and par;
             eng -> att and def; ord -> to; dem -> by. Records with no primary name are not counted.
"""
import csv
import datetime
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from resolve import Resolver, ROLES, EXTRA, PRIMARY, classify_res  # noqa: E402


def pct(a, b):
    return f"{100*a/b:.1f}%" if b else "n/a"


def main(files):
    R = Resolver()
    U = R.units
    occ = defaultdict(Counter)       # (src) -> class counts
    occ_all = Counter()
    rec_cnt = defaultdict(lambda: [0, 0])   # (src, type) -> [records with primary names, resolved]
    unres = Counter(); unres_ex = {}
    mentions = Counter()
    nrec = 0
    batches = [os.path.basename(f)[:-6] for f in files]
    for f in files:
        for ln in open(f):
            if not ln.strip():
                continue
            r = json.loads(ln); nrec += 1
            roles = list(ROLES) + list(EXTRA.get(r["r"], ()))
            cache = {}
            for role in roles:
                cache[role] = R.record(r, role)
                for nm, res in cache[role]:
                    if nm == "":
                        continue
                    c = classify_res(res)
                    occ[r["src"]][c] += 1; occ_all[c] += 1
                    if c == "unresolved":
                        unres[nm] += 1; unres_ex.setdefault(nm, f"{r['src']}:{r['s'][0]}")
                    for i in res.ids:
                        mentions[i] += 1
            prim = [x for role in PRIMARY.get(r["r"], ()) for x in cache.get(role, []) if x[0] != ""]
            if r["r"] in ("ord", "dem") and not prim:
                continue
            if prim:
                k = (r["src"], r["r"]); rec_cnt[k][0] += 1
                if all(classify_res(res) in ("resolved", "generic") for nm, res in prim):
                    rec_cnt[k][1] += 1
    tot = sum(occ_all.values())
    resolvable = occ_all["resolved"] + occ_all["unresolved"]
    L = []
    L.append("# OOB and unit-normalisation report\n")
    L.append(f"Generated {datetime.date.today()} from {len(files)} landed batches ({', '.join(batches)}); {nrec} records; {len(U)} units "
             f"({sum(1 for u in U.values() if u['side']=='C')} Commonwealth, {sum(1 for u in U.values() if u['side']=='J')} Japanese). Rebuild: `python3 units/rebuild.py`.\n")
    L.append("## 1. Coverage of unit names\n")
    L.append(f"{tot} non-empty unit-name occurrences. **Resolved to a unit: {occ_all['resolved']} ({pct(occ_all['resolved'], tot)})**; generic side-level {occ_all['generic']} "
             f"({pct(occ_all['generic'], tot)}); anaphoric {occ_all['anaphoric']} ({pct(occ_all['anaphoric'], tot)}); not a unit {occ_all['nonunit']} "
             f"({pct(occ_all['nonunit'], tot)}); unresolved {occ_all['unresolved']} ({pct(occ_all['unresolved'], tot)}). "
             f"Of the names that could in principle resolve (resolved + unresolved), **{pct(occ_all['resolved'], resolvable)}** do.\n")
    L.append("By source (occurrences):\n")
    L.append("| src | names | resolved | generic | anaphoric | not a unit | unresolved | resolved of resolvable |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for s in sorted(occ):
        c = occ[s]; n = sum(c.values())
        L.append(f"| {s} | {n} | {pct(c['resolved'], n)} | {pct(c['generic'], n)} | {pct(c['anaphoric'], n)} | {pct(c['nonunit'], n)} | {pct(c['unresolved'], n)} | {pct(c['resolved'], c['resolved']+c['unresolved'])} |")
    L.append("\nBy record type (records whose primary unit names all resolve / records with a primary name):\n")
    types = sorted({t for _, t in rec_cnt})
    srcs = sorted({s for s, _ in rec_cnt})
    L.append("| src | " + " | ".join(types) + " | all |")
    L.append("|---|" + "---:|" * (len(types) + 1))
    for s in srcs:
        cells, a, b = [], 0, 0
        for t in types:
            n, ok = rec_cnt.get((s, t), [0, 0])
            cells.append(pct(ok, n) + f" ({n})" if n else "-")
            a += ok; b += n
        L.append(f"| {s} | " + " | ".join(cells) + f" | {pct(a, b)} ({b}) |")
    tt = [sum(rec_cnt.get((s, t), [0, 0])[0] for s in srcs) for t in types]
    tk = [sum(rec_cnt.get((s, t), [0, 0])[1] for s in srcs) for t in types]
    L.append("| **all** | " + " | ".join(f"{pct(k, n)} ({n})" for k, n in zip(tk, tt)) + f" | {pct(sum(tk), sum(tt))} ({sum(tt)}) |")
    # units added
    prev_f = os.path.join(HERE, ".prev_units.txt")
    base = {r["id"] for r in csv.DictReader(open(os.path.join(HERE, "units_proto.csv")))}
    prev = set(open(prev_f).read().split()) if os.path.exists(prev_f) else base
    added = [u for u in U if u not in prev]
    L.append("\n## 2. Units added this round\n")
    L.append(f"{len(added)} added to the {len(prev)} that existed before ({'the 108 prototype units' if prev == base else 'previous round'}); total now {len(U)}. Ids of the prototype are unchanged; "
             f"{len(open(os.path.join(HERE,'units_parent_fixes.txt')).read().split(chr(10)))-1} prototype parents were corrected to the Dec 1941 charts (units/units_parent_fixes.txt).\n")
    for side, nm in (("C", "Commonwealth"), ("J", "Japanese")):
        L.append(f"**{nm}** ({sum(1 for u in added if U[u]['side']==side)}): " + ", ".join(f"`{u}`" for u in added if U[u]["side"] == side) + "\n")
    # unresolved
    L.append("## 3. Top 40 unresolved names (by frequency)\n")
    L.append("| n | name | first seen |\n|---:|---|---|")
    for nm, n in unres.most_common(40):
        L.append(f"| {n} | {nm.replace('|', '/')} | {unres_ex[nm]} |")
    L.append(f"\n({len(unres)} distinct unresolved names, {sum(unres.values())} occurrences; the full list: `python3 units/resolve.py <batches> --all`.)\n")
    # conflicts
    L.append("## 4. OOB conflicts\n")
    cf = list(csv.DictReader(open(os.path.join(HERE, "oob_conflicts.csv"))))
    ref_conf = [c for c in cf if c["src_other"].startswith("reconstructed")]
    rec_conf = [c for c in cf if not c["src_other"].startswith("reconstructed")]
    L.append(f"{len(cf)} conflicts in `units/oob_conflicts.csv`: {len(rec_conf)} where a dated `oob` record contradicts the parent in force "
             f"(a real reorganisation or a mis-coded record), {len(ref_conf)} where the 8 Feb 1942 reconstruction disagrees with the state built from the records. Examples:\n")
    for c in rec_conf[:12]:
        L.append(f"- {c['unit_id']}: {c['parent_in_timeline']} ({c['src_timeline']}) vs {c['parent_in_other']} ({c['src_other']}) on {c['date']}: {c['what']}")
    L.append("\nReference-vs-reference disagreements, found while seeding (not in the CSV):\n")
    L.append("- 28th Indian Bde: Kirby App.10 puts it under 'Corps Reserve' (III Corps); Percival App.B and Prasad App.C put it under 11th Indian Div. units.csv follows Percival/Prasad.")
    L.append("- 5/14th Punjab: Penang Fortress (Kirby, Percival) at 7 Dec; 12 Bde in the prototype gold set from January; timeline row from the records.")
    L.append("- 2/12th FF Regt: Percival App.B lists it under 8 Bde; Kirby App.10 note 3 settles it as 22 Bde 'temporarily attached to 8 Bde' (units.csv: 22 Bde).")
    L.append("- Brigade grouping of 41st/42nd Inf Regts: Prasad App.H puts 41i, 42i under 21 Bde, 11i, 21i under 9 Bde; Kirby App.15 has 9 Bde = 11th+41st, 21 Bde = 21st+42nd (used; Kirby is consistent with its own text).")
    L.append("- JM-54 detachment names, VERIFIED against the text in round 2 (conf h; evidence in the alias notes):")
    L.append("  - WAMI/WABIMI Detachment = Takumi Detachment = 23rd Inf Bde (Maj-Gen Takumi/'Wami') built on the 56th Inf Regt (alias now J_23BDE, was J_56INF): jm54 051:10-25 (23 Bde HQ + 56th Inf), 058:32 (landed Kota Bharu), 078:8 (56th Inf main force took Kuantan 31 Dec); prasad appH:30; jm107 018:10.")
    L.append("  - KIBA / KINIWA [sic] Detachment = Koba Detachment = 55th Inf Regt (Col. Koba) (J_55INF): jm54 078:10 (main force of 55th Inf, landed Kota Bharu 28 Dec, overland to Kuantan, under the Wami Det commander in Jan), 093:6-14 (Kuantan, Endau, Mersing 26 Jan); prasad appH:100-103. Kirby app15:116-118 lists both regiments under 23 Bde.")
    L.append("  - KOUDA/KOURA Detachment = Mukaide Detachment (J_MUKAIDE): jm54 083:10, 085:3-23 (1st Tank Regt + 1 bn of 5th Div, Gemas bridge 14 Jan, under 5th Div 15 Jan: 086:10) = kirby1:5183, 5198 and wig11:649-650.")
    L.append("  - SAENI/SAINI (Jitra, 5th Recon Regt nucleus, 581 men: jm54 038:26-32, 040:5-12) and SAHEKI (Kluang/Zeraman: jm54 093:16, 094:4) are the one SAEKI Detachment of the jm54 table of contents (008:10); the Kluang employment had a different make-up (1 inf bn + art/eng coys), so the identity of the two employments is by name only (J_SAEKI, conf m).")
    L.append("- Kokushi (Prasad) / Kunishi (Kirby) and Iwakuro / Iwaguro are one man each; both spellings resolve.\n")
    L.append("### Round 2: reorganisations found in the text (units/oob_reorg.csv) and what is left\n")
    L.append("- 8 Bde -> 11th Div: Kirby 6218-6219 (9th Div broken up, 8 Bde absorbed into 11th Div; no day given, dated approx 1 Feb); 12 Bde -> Command Reserve: kirby1:6211; 15 Bde under III Corps (Corps/Command Reserve): kirby1:6471 (9 Feb); 18th Div under III Corps: kirby1:6207-6208; 5th Fd Regt supporting 44 Bde: kirby1:6338-6339. Reorg rows are conf m/l and flagged approximate.")
    L.append("- 53 Bde under 11th Div (21 Jan) is explained as a temporary under_command ('would revert', kirby1:5385). C_IIICORPS part_of C_9DIV (wig11:97) is a reversed record ('made up from'); applied swapped it only restates the Dec-1941 parent. J_42INF part_of J_TKBN5 (kirby1:4882, 'spearhead' column) is left DIRECTION SUSPECT (ambiguous).")
    L.append("- Remaining 8 Feb conflicts have no dated source in the landed facts (the 'what' column says so); several are internal duplicates of the reconstruction (Bahawalpur, 4/19 Hyderabad, ISF units).\n")
    # weak
    comm = defaultdict(list)
    for r in csv.DictReader(open(os.path.join(HERE, "commanders.csv"))):
        comm[r["unit_id"]].append(r)
    stren = Counter(r["unit_id"] for r in csv.DictReader(open(os.path.join(HERE, "strength_timeline.csv"))))
    tl = Counter(r["unit_id"] for r in csv.DictReader(open(os.path.join(HERE, "oob_timeline.csv"))) if r["src"][:3] != "kir" or ":" in r["src"])
    weak = []
    for u, r in U.items():
        if r["side"] != "J" or r["echelon"] in ("army_group",):
            continue
        flags = []
        if mentions[u] < 5: flags.append(f"{mentions[u]} mentions")
        if not r["est_men"] and not r["est_tanks"]: flags.append("no strength")
        if u not in comm: flags.append("no commander")
        if not stren[u]: flags.append("no reported strength")
        if len(flags) >= 3 or mentions[u] < 3:
            weak.append((mentions[u], u, r["name"], flags))
    L.append("## 5. Units with weak data (Japanese first)\n")
    L.append("Criteria: fewer than 5 mentions, no establishment strength, no commander row, no reported strength; listed when 3+ apply or fewer than 3 mentions. "
             f"{len(weak)} of {sum(1 for u in U.values() if u['side']=='J')} Japanese units.\n")
    L.append("| unit | name | flags |\n|---|---|---|")
    for m, u, n, fl in sorted(weak)[:45]:
        L.append(f"| `{u}` | {n[:60]} | {'; '.join(fl)} |")
    wc = []
    for u, r in U.items():
        if r["side"] == "C" and mentions[u] == 0 and r["echelon"] in ("div", "bde", "regt", "bn", "corps"):
            wc.append(u)
    L.append(f"\nCommonwealth battalion/regiment-level units never named in the landed batches ({len(wc)}): " + ", ".join(f"`{u}`" for u in wc[:60]) + "\n")
    L.append("Known data gaps: Japanese battalions below regiment are not separate units (only the III/11, III/4 Gds, I/II/III 4 Gds ids of the prototype); "
             "Japanese tank-regiment company numbers, Guards Division regiment commanders other than Kirby's names, and all brigade/regiment strengths after 8 Dec are not in the sources read; "
             "Japanese engineer, bridging, mortar, anti-tank and L-of-C units are lumped (J_BRIDGE, J_MORTAR, J_ATKCOY, J_LOCTPS) because JM-54 numbers them only in tabulations.\n")
    # ---- 7. Japanese side (round 3)
    J = {u: r for u, r in U.items() if r["side"] == "J"}
    naval = [u for u, r in J.items() if r["type"] == "naval"]
    army = [u for u in J if u not in naval]
    land_f = os.path.join(HERE, "landings.csv")
    land = list(csv.DictReader(open(land_f))) if os.path.exists(land_f) else []
    landed = Counter(r["unit_id"] for r in land)
    has_c = [u for u in army if u in comm]
    has_s = [u for u in army if J[u]["est_men"] or J[u]["est_tanks"] or stren[u]]
    has_l = [u for u in army if landed[u]]
    L.append("\n## 7. Japanese side (round 3: JM-107, the Navy's account)\n")
    L.append(f"{len(J)} Japanese units: {len(army)} Army/Air, {len(naval)} naval (type `naval`: Southern Force, Malay Force = Southern Expeditionary Fleet, Escort Group and its 1st/2nd Escort Units and Main Force, "
             "22nd Air Flotilla and its Genzan/Mihoro/Kanoya air groups, 12th Seaplane Tender Div, 4th Carrier Div, 9th/11th Base Forces, Submarine Force, Minelaying Unit, Borneo Base Force + Yokosuka 2nd SNLF). Destroyer, submarine, minesweeper and subchaser divisions are folded into the naval formation they served under in the first chart that names them "
             "(conf l: they moved between formations over the charts); individual ships and anonymous transports are `nonunit`. Naval units carry commanders from the charts (commanders_seed.py) but no strengths.\n")
    jm = occ.get("jm107", Counter()); jn = sum(jm.values())
    L.append(f"JM-107 name coverage: {pct(jm['resolved'], jn)} resolved, {pct(jm['nonunit'], jn)} not a unit (ships), {pct(jm['unresolved'], jn)} unresolved (was 7.7% / 28.9% / 58.5% before the naval ids).\n")
    L.append(f"Army/Air units with: a commander row {len(has_c)}/{len(army)}; an establishment or reported strength {len(has_s)}/{len(army)}; "
             f"landing data in `landings.csv` {len(has_l)} units ({len(land)} rows: " + ", ".join(f"`{u}`" for u in sorted(has_l)) + "). "
             "`landings.csv` columns: unit_id, convoy, embark_date, land_date, landing_place, src (jm107 sentence numbers), conf, embark_place, escort, note. "
             "JM-107 itemises the convoy loads only for 8 Dec (5th Div at Singora and Patani/Thepha, Takumi Det/23 Bde at Kota Bharu, Uno Det in Thailand) and the 18th Div follow-ups "
             "(2 bns for the suspended Kuantan landing, Operation S aborted, main body at Singora 22 Jan, Endau 26 Jan only air units/supplies); the Phase II and the 43-transport 8 Jan convoys are "
             "recorded at 25th Army level (contents not itemised), and the Guards Division landing is not in jmb01/jmb02.\n")
    weakJ = [u for u in army if u in {w[1] for w in weak}]
    L.append(f"Still weak (Army/Air; {len(weakJ)} units, list in section 5): most have no JM-107 mention at all (engineer, transport, artillery, tank regiments, 55th/56th/38th Div, Guards support units); "
             "commanders are known only for the units in Kirby/Prasad App.15 and JM-54 detachments; no Japanese unit has a reported strength after 8 Dec except the JM-54 detachment figures. "
             "Landing places for 55th/56th Inf, Guards regiments and the 21st/41st/11th Inf come from JM-54/Kirby (timeline notes), not from landings.csv.\n")
    L.append("## 6. Files\n")
    L.append("units.csv (extended), aliases.csv, oob_timeline.csv, commanders.csv, strength_timeline.csv, landings.csv (round 3); side files: oob_conflicts.csv, oob_unresolved.csv "
             "(dated `oob` records whose u or par does not resolve), strength_unresolved.csv, commanders_skipped.txt, units_parent_fixes.txt, round_log.csv.")
    open(os.path.join(HERE, "OOB_REPORT.md"), "w").write("\n".join(L) + "\n")
    close = "--close-round" in sys.argv
    lf = os.path.join(HERE, "round_log.csv")
    new = not os.path.exists(lf)
    if close:
        open(prev_f, "w").write("\n".join(U) + "\n")
    with open(lf if close else os.devnull, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "batches", "records", "units", "names", "pct_resolved", "pct_resolved_of_resolvable", "unresolved_names", "conflicts"])
        w.writerow([datetime.datetime.now().isoformat(timespec="minutes"), " ".join(batches), nrec, len(U), tot, pct(occ_all["resolved"], tot),
                    pct(occ_all["resolved"], resolvable), len(unres), len(cf)])
    print(f"OOB_REPORT.md written: {tot} names, resolved {pct(occ_all['resolved'], tot)} ({pct(occ_all['resolved'], resolvable)} of resolvable), "
          f"{len(unres)} distinct unresolved, {len(added)} units added, {len(cf)} conflicts")


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if not a.startswith("--")])
