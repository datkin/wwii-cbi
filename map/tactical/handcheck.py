"""Hand check of the area classes.

make:  draws 130 uniform-random points on the sheet face plus 15 per predicted class (stratified, so rare classes are
       tested), shuffles them, and writes contact sheets (24 crops each, 430 m square, red ring at the point) to
       cache/tactical/sungkai/handcheck/ and the point list to map/tactical/sungkai/handcheck_points.csv.
       The predicted class is NOT shown on the sheets; it is stored in the csv for scoring only.
score: scores the CURRENT areas.npy against my labels (map/tactical/sungkai/handcheck_labels.csv: id,label[,note]) and prints the confusion matrix,
       per-class precision/recall and overall accuracy (on the random subset = map accuracy; on all = class-balanced view).
Note: the labels were made against the v1 classes (handcheck_score_v1.json, frozen). Later rule changes were made
after looking at the v1 errors, so later scores on the same points are optimistic, not independent.
Labelling rule: the fill class at the ring centre, judged from the fill within ~25 m, ignoring line work and lettering;
"kampong" if the point lies within ~50 m of a group of >= 4 building squares.
Usage: python3 -I map/tactical/handcheck.py make|score [_150dpi]
"""
import csv, json, os, sys
import numpy as np
import cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
from extract_areas import CLASSES  # noqa: E402

PTS = os.path.join(C.OUT, "handcheck_points.csv")
LAB = os.path.join(C.OUT, "handcheck_labels.csv")
DIR = os.path.join(C.CACHE, "handcheck")
SCALE = 2.0  # areas.npy is at half resolution


def make():
    rng = np.random.default_rng(20261219)
    cls = np.load(os.path.join(C.CACHE, "areas.npy"))
    inner = cv2.erode(C.neat_mask(cls.shape, SCALE).astype(np.uint8), np.ones((81, 81), np.uint8)).astype(bool)
    ys, xs = np.nonzero(inner)
    pick = [("random", i) for i in rng.choice(len(ys), 130, replace=False)]
    for c in CLASSES:
        idx = np.nonzero(cls[ys, xs] == c)[0]
        for i in rng.choice(idx, min(15, len(idx)), replace=False):
            pick.append((f"strat_{CLASSES[c]}", i))
    rng.shuffle(pick)
    rows = []
    for k, (how, i) in enumerate(pick, 1):
        x, y = xs[i] * SCALE + 1, ys[i] * SCALE + 1
        rows.append(dict(id=k, sample=how, px=int(x), py=int(y), pred=CLASSES[int(cls[ys[i], xs[i]])]))
    with open(PTS, "w", newline="") as fh:
        w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
    os.makedirs(DIR, exist_ok=True)
    f = C.full(); r = 80; D = 200
    for s in range(0, len(rows), 24):
        sheet = np.full((4 * (D + 24), 6 * D, 3), 255, np.uint8)
        for j, row in enumerate(rows[s:s + 24]):
            x, y = row["px"], row["py"]
            crop = np.ascontiguousarray(np.asarray(f[y - r:y + r, x - r:x + r]))
            crop = cv2.resize(cv2.cvtColor(crop, cv2.COLOR_RGB2BGR), (D, D), interpolation=cv2.INTER_AREA)
            cv2.circle(crop, (D // 2, D // 2), 7, (0, 0, 255), 2)
            oy, ox = (j // 6) * (D + 24), (j % 6) * D
            sheet[oy + 24:oy + 24 + D, ox:ox + D] = crop
            cv2.putText(sheet, str(row["id"]), (ox + 6, oy + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
        cv2.imwrite(os.path.join(DIR, f"sheet_{s // 24 + 1:02d}.jpg"), sheet)
    print(len(rows), "points;", (len(rows) + 23) // 24, "sheets in", DIR)


def score(tag=""):
    """tag '' scores areas.npy (half res); '_150dpi' scores areas_150dpi.npy (the NLA 150 dpi JPG run)."""
    pts = {int(r["id"]): r for r in csv.DictReader(open(PTS))}
    cls = np.load(os.path.join(C.CACHE, f"areas{tag}.npy"))  # score the current classes (the csv "pred" is the v1 run's)
    sc = C.full().shape[1] / cls.shape[1]
    for r in pts.values():
        r["pred"] = CLASSES[int(cls[min(cls.shape[0] - 1, int(int(r["py"]) / sc)), min(cls.shape[1] - 1, int(int(r["px"]) / sc))])]
    lab = {int(r["id"]): r["label"].strip() for r in csv.DictReader(open(LAB))}
    names = list(CLASSES.values())
    out = {}
    for subset in ("random", "all"):
        ids = [i for i in lab if subset == "all" or pts[i]["sample"] == "random"]
        M = np.zeros((len(names), len(names)), int)  # rows = truth (hand label), cols = predicted
        for i in ids:
            M[names.index(lab[i]), names.index(pts[i]["pred"])] += 1
        acc = np.trace(M) / M.sum()
        print(f"\n== {subset}: n={M.sum()}, overall accuracy {acc:.3f}")
        print("truth\\pred".ljust(12) + "".join(n[:8].rjust(9) for n in names))
        for k, n in enumerate(names):
            print(n.ljust(12) + "".join(str(v).rjust(9) for v in M[k]))
        per = {}
        for k, n in enumerate(names):
            tp = M[k, k]; p = M[:, k].sum(); t = M[k].sum()
            per[n] = dict(precision=round(tp / p, 3) if p else None, recall=round(tp / t, 3) if t else None, n_true=int(t), n_pred=int(p))
            print(f"  {n:11s} precision {per[n]['precision']}  recall {per[n]['recall']}  (truth {t}, pred {p})")
        out[subset] = dict(n=int(M.sum()), accuracy=round(float(acc), 3), classes=names, confusion_truth_x_pred=M.tolist(), per_class=per)
    json.dump(out, open(os.path.join(C.OUT, f"handcheck_score{tag}.json"), "w"), indent=1)


if __name__ == "__main__":
    {"make": make, "score": score}[sys.argv[1]](*sys.argv[2:])
