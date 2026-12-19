"""Airfields with status by date -> airfields.json (read by index.html).

Inputs: airfields.csv (one row per airfield: coordinates and their basis, initial owner, 1:1M annotation ids)
        airfield_events.csv (status changes: t, status, basis stated|inferred, sentence ids, note)
        extract/full/seg/*.sents.jsonl (to quote the cited sentences; rebuild with extract/full/make_seg.sh)
        map/jp_geog_1m/annotations.csv (Japanese 1:1M sheet notes on the airfield, quoted in the popup)
Status codes: C_use (in Commonwealth use), C_evac (evacuated / abandoned / denied by the air force; ground not
yet lost), J_capt (in Japanese hands), J_use (stated Japanese air use). Initial status: C_use for owner C,
J_use from the first event for Siamese fields.
usage: python3 map/campaign/build_airfields.py [--seg extract/full/seg] [--out map/campaign/airfields.json]
"""
import argparse, csv, glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STATUS = {"C_use", "C_evac", "J_capt", "J_use"}


def load_sents(segdir):
    S = {}
    for f in glob.glob(os.path.join(segdir, "*.sents.jsonl")):
        src = os.path.basename(f).split(".")[0].rsplit("_", 1)[0]
        for ln in open(f, encoding="utf-8"):
            r = json.loads(ln)
            S[f"{src}:{r['n']}"] = r["t"]
    return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seg", default=os.path.join(ROOT, "extract/full/seg"))
    ap.add_argument("--out", default=os.path.join(HERE, "airfields.json"))
    a = ap.parse_args()
    S = load_sents(a.seg)
    if not S:
        sys.exit("no sentences: run bash extract/full/make_seg.sh first")
    ann = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "map/jp_geog_1m/annotations.csv"), encoding="utf-8"))}
    fields = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "airfields.csv"), encoding="utf-8"))}
    ev = list(csv.DictReader(open(os.path.join(HERE, "airfield_events.csv"), encoding="utf-8")))
    out, errs, quotes = [], [], {}
    for fid, f in fields.items():
        evs = sorted((e for e in ev if e["airfield"] == fid), key=lambda e: e["t"])
        rows = []
        for e in evs:
            if e["status"] not in STATUS:
                errs.append(f"{fid} {e['t']}: bad status {e['status']}")
            if e["basis"] not in ("stated", "inferred"):
                errs.append(f"{fid} {e['t']}: bad basis {e['basis']}")
            sids = [s for s in e["s"].split(";") if s]
            for s in sids:
                if s not in S:
                    errs.append(f"{fid} {e['t']}: sentence {s} not found")
                else:
                    quotes[s] = S[s][:420]
            if e["basis"] == "stated" and not sids:
                errs.append(f"{fid} {e['t']}: stated event without sentences")
            rows.append({"t": e["t"], "st": e["status"], "b": e["basis"], "s": sids, "note": e["note"]})
        jg = [{"id": j, "en": ann[j]["text_en"], "ja": ann[j]["text_ja"]} for j in f["jg_annot"].split(";") if j and j in ann]
        out.append({"id": fid, "name": f["name"], "ll": [float(f["lat"]), float(f["lon"])], "acc": int(f["acc_m"]),
                    "cb": f["coord_basis"], "own0": f["owner_0"], "note": f["note"], "ev": rows, "jg": jg})
    if errs:
        sys.exit("\n".join(errs))
    json.dump({"doc": "Airfields and their status by date; see map/campaign/README.md (Airfields).",
               "fields": out, "sents": quotes}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"{len(out)} airfields, {len(ev)} events, {len(quotes)} sentences -> {a.out}")


if __name__ == "__main__":
    main()
