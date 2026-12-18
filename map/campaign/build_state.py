"""Build the campaign state (unit tracks, fronts, moves, sectors, modelled force ratios) for the Leaflet viewer.

    python3 map/campaign/build_state.py extract/pilot/gold_*.jsonl [--seg extract/pilot/seg] [--out map/campaign/campaign.json]

Input-agnostic: any set of extraction .jsonl files in the v0.2 record schema. Unit names resolve through
units/resolve.py (units/aliases.csv), place strings through map/campaign/gazetteer.csv (rebuild both from the same
inputs: units/build_aliases.py, map/campaign/build_gazetteer.py). Sentence texts come from the seg/*.sents.jsonl files.

What is stated and what is not (every element carries a 'k' kind and the sentence ids it rests on):
  observations  k=stated    a pos/mv/eng/dem/ud record puts the unit at a place at a date (and time where given)
                k=order     an ord record (hold/occupy/move/withdraw...) puts it there: INFERRED from the order
                tq          time quality: clock | part (part of day, mapped to a default hour) | none (12:00 default)
                            | ctx_date (date inherited from a nearby dated record in the same source)
  fronts        DERIVED: J front = furthest point down the axis any Japanese observation has reached so far;
                C front = most forward Commonwealth position (<= 3 days old) not behind the J front
  moves         mv records (k=stated; start = 'fr' or the unit's previous observation: from_prev) and ord records
                (k=order, dashed)
  sectors       HAND-DRAWN schematic polygons, each citing the sentences that define it
  force         MODELLED: establishment estimates with low/high bands, adjusted by stated strengths
JM-54 clock times are taken as Tokyo time (UTC+9) and shifted -1h30 to Malayan time (UTC+7:30): an ASSUMPTION.
"""
import argparse
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "units"))
from geo import KL_ANCHORS, PERAK_ANCHORS, Line, MilestoneCount, hav, load_roads, offset  # noqa: E402
from resolve import Resolver  # noqa: E402

T0 = datetime(1942, 1, 6, 12, 0)          # slider start
T1 = datetime(1942, 1, 15, 0, 0)          # slider end
SEED0 = datetime(1942, 1, 1)              # records from here on seed positions
DAYS = [datetime(1942, 1, d) for d in range(7, 15)]
MAX_ACC = 10000                           # metres: places vaguer than this are not used as positions
STALE = timedelta(days=3)
AXIS_DIST = 15000                         # metres: an observation belongs to an axis within this distance
WINDOW = 40000                            # metres either side of the contact point for local force ratio
JM_SHIFT = timedelta(hours=-1, minutes=-30)
MAX_ARROW = {"stated": 250000, "from_prev": 60000, "order": 40000}  # metres; longer inferred arrows are dropped
UNDATED_GAP = 12                          # sentences: undated record inherits a preceding date this close

PART = [  # (regex, hour, minute) for parts of the day
    (r"early hours|very early in the morning|before dawn", 4, 0), (r"first light|dawn|daybreak", 6, 30),
    (r"early morning", 6, 0), (r"late afternoon", 17, 0), (r"afternoon", 15, 0), (r"noon|midday", 12, 0),
    (r"morning", 9, 0), (r"dusk|evening|nightfall", 18, 30), (r"midnight", 23, 59), (r"night", 22, 0),
]
POS_ACTS = {"hold", "occupy", "relieve", "block", "delay", "rest", "deny", "form"}   # orders that put a unit somewhere
ORD_REACH = 40000   # metres: an order places a unit only this close to its last stated position
ARROW_ACTS = {"move", "withdraw", "pursue", "relieve", "reinforce", "follow"}
COMBAT_TYPES = {"inf", "recce", "mixed"}
COMBAT_ECH = {"bn", "regt", "det", "force", "coy"}
TANK_UNITS = ["J_TKBN5", "J_1TK", "J_6TK", "J_MUKAIDE"]
EST_LO = 0.6                              # low bound as a share of establishment (units a month into the campaign)
FIX_BAND = 0.15                           # +- around a stated strength

# Qualitative strength statements turned into a share of establishment (MODELLED, cited)
QUAL = [
    ("kirby1", 4881, "C_12BDE", 0.15, "'virtually ceased to exist'"),
    ("kirby1", 4881, "C_28BDE", 0.33, "'reduced to a third of its original strength'"),
    ("perc", 2123, "C_12BDE", 0.2, "'only the equivalent of about a company each'"),
    ("prasad", 4639, "C_28BDE", 0.33, "'the strength of only one battalion'"),
    ("kirby1", 4888, "C_11DIV", None, "'ceased to be an effective fighting force' (no number applied)"),
]

AXES = {
    "trunk": {"name": "West-coast trunk road (Tapah - Kuala Lumpur - Tampin)", "from": None},
    "johore": {"name": "Johore road net (Tampin - Gemas - Segamat - Labis)", "from": datetime(1942, 1, 11)},
    "coast": {"name": "West coast road (Kuala Selangor - Klang - Port Dickson - Muar - Batu Pahat), schematic",
              "from": None},
    "east": {"name": "Pahang / east (Kuantan - Temerloh - Bentong), schematic", "from": None},
}
COAST = [(3.340, 101.252), (3.219, 101.329), (3.137, 101.360), (3.044, 101.446), (2.820, 101.500), (2.753, 101.443),
         (2.690, 101.745), (2.522, 101.796), (2.196, 102.248), (2.045, 102.568), (1.850, 102.930)]
EAST = [(3.810, 103.330), (3.586, 102.770), (3.450, 102.420), (3.480, 102.350), (3.420, 102.040), (3.520, 101.910)]
TAMPIN = (2.478, 102.235)
TOWNS = [("Sungkai", 3.995, 101.311), ("Trolak", 3.8918, 101.3781), ("Kg Slim", 3.8319, 101.4097),
         ("Slim River Bridge", 3.8508, 101.4800), ("Tanjong Malim", 3.686, 101.520), ("Kuala Kubu Road", 3.567, 101.635),
         ("Serendah", 3.373, 101.610), ("Rawang", 3.322, 101.577), ("Kuala Lumpur", 3.1478, 101.6953),
         ("Kajang", 2.993, 101.789), ("Seremban", 2.733, 101.945), ("Tampin", 2.478, 102.235),
         ("Gemencheh", 2.536, 102.403), ("Gemas", 2.580, 102.600), ("Batu Anam", 2.580, 102.706),
         ("Segamat", 2.5084, 102.8124), ("Labis", 2.393, 103.036), ("Kuala Selangor", 3.340, 101.252),
         ("Kapar", 3.137, 101.360), ("Klang", 3.044, 101.446), ("Morib", 2.753, 101.443), ("Port Dickson", 2.522, 101.796),
         ("Malacca", 2.196, 102.248), ("Muar", 2.045, 102.568), ("Batu Pahat", 1.850, 102.930), ("Kuantan", 3.810, 103.330),
         ("Temerloh", 3.450, 102.420), ("Bentong", 3.520, 101.910), ("Batang Berjuntai", 3.365, 101.410),
         ("Batu Arang", 3.324, 101.465), ("Kuang", 3.262, 101.553)]


# ----------------------------------------------------------------------------------------------------------- inputs
def load_records(files):
    recs = []
    for f in files:
        for i, ln in enumerate(open(f)):
            if ln.strip():
                r = json.loads(ln)
                r["_id"] = f"{os.path.basename(f)}:{i + 1}"
                recs.append(r)
    return recs


def load_sents(segdir):
    S = {}
    for f in glob.glob(os.path.join(segdir, "*.sents.jsonl")):
        src = os.path.basename(f).split(".")[0].rsplit("_", 1)[0]
        for ln in open(f):
            r = json.loads(ln)
            S[f"{src}:{r['n']}"] = r["t"]
    return S


class Gazetteer:
    def __init__(self, path=os.path.join(HERE, "gazetteer.csv")):
        self.rows = defaultdict(list)
        for r in csv.DictReader(open(path)):
            self.rows[r["place"]].append(r)

    def get(self, place, src, s):
        rows = self.rows.get(place)
        if not rows:
            return None
        ctx = [r for r in rows if r["src"] == src and r["s_lo"] and int(r["s_lo"]) <= s <= int(r["s_hi"])]
        r = ctx[0] if ctx else next((r for r in rows if not r["src"]), None)
        if not r or not r["lat"]:
            return None
        return {"ll": [float(r["lat"]), float(r["lon"])], "acc": int(float(r["acc_m"] or 99999)),
                "method": r["method"], "ms": r["ms"], "note": r["note"]}


# ------------------------------------------------------------------------------------------------------------ times
def parse_time(rec, day):
    """-> (datetime, quality). JM-54 clock times are shifted from Tokyo to Malayan time."""
    t = (rec.get("t") or "").strip()
    low = t.lower().replace("i a.m", "1 a.m").replace("l a.m", "1 a.m")
    m = re.match(r"^(?:about |at |by |from |until |nearly |shortly before |after )?(\d{2}):?(\d{2})(?:\s*hours|\s*hrs)?$", low) \
        or re.search(r"about (\d{2})(\d{2}) hours", low)
    hm = None
    if m and int(m.group(1)) < 24:
        hm = (int(m.group(1)), int(m.group(2)))
    else:
        m = re.search(r"(\d{1,2})(?:[.:](\d{2}))?\s*([ap])\.?\s*m\b", low)
        if m:
            h = int(m.group(1)) % 12 + (12 if m.group(3) == "p" else 0)
            hm = (h, int(m.group(2) or 0))
    if hm:
        dt = day.replace(hour=hm[0], minute=hm[1])
        if rec["src"].startswith("jm"):
            return dt + JM_SHIFT, "clock_jm_shifted"
        return dt, "clock"
    m = re.search(r"night (?:of )?(\d{1,2})(?:th|st|nd|rd)?\s*/\s*(\d{1,2})", low)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if day.day == b:
            return day.replace(hour=1), "part"
        return day.replace(day=a).replace(hour=22) if 1 <= a <= 31 else day.replace(hour=22), "part"
    for rx, h, mi in PART:
        if re.search(rx, low):
            return day.replace(hour=h, minute=mi), "part"
    return day.replace(hour=12), "none"


def assign_dates(recs):
    """Date each record: its own d, or (marked ctx_date) the nearest preceding dated record in the same source."""
    by_src = defaultdict(list)
    for r in recs:
        by_src[r["src"]].append(r)
    for src, rs in by_src.items():
        rs.sort(key=lambda r: (min(r["s"]), r["_id"]))
        last = None
        for r in rs:
            if r.get("d") and re.match(r"^\d{4}-\d{2}-\d{2}$", r["d"]):
                last = r
                r["_day"] = datetime.strptime(r["d"], "%Y-%m-%d"); r["_dq"] = "stated" if r.get("dq") != "ctx" else "ctx"
            elif last and min(r["s"]) - max(last["s"]) <= UNDATED_GAP:
                r["_day"] = last["_day"]; r["_dq"] = "inherited"
            else:
                r["_day"] = None
        for r in rs:
            if r["_day"] is not None:
                r["_t"], r["_tq"] = parse_time(r, r["_day"])
                if r["_dq"] == "inherited":
                    r["_tq"] = "ctx_date"


# -------------------------------------------------------------------------------------------------------- geometry
def hull(pts):
    """Convex hull (monotone chain) of (lat, lon) points."""
    P = sorted(set(pts), key=lambda p: (p[1], p[0]))
    if len(P) < 3:
        return P
    cross = lambda o, a, b: (a[1] - o[1]) * (b[0] - o[0]) - (a[0] - o[0]) * (b[1] - o[1])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def buffer(pts, w):
    """Schematic sector outline: convex hull of points w metres either side of a road stretch (resampled)."""
    L = Line(pts)
    n = max(2, int(L.length / 300))
    samp = [L.at(L.length * i / n) for i in range(n + 1)]
    ring = []
    for p in samp:
        for b in range(0, 360, 30):
            ring.append(offset(p, b, w))
    return [[round(a, 5), round(b, 5)] for a, b in hull(ring)]


def thin(pts, step=8):
    return [[round(p[0], 5), round(p[1], 5)] for p in pts[::step]] + [[round(pts[-1][0], 5), round(pts[-1][1], 5)]]


def nearest_town(ll):
    best = min(TOWNS, key=lambda t: hav(ll, (t[1], t[2])))
    d = hav(ll, (best[1], best[2]))
    return best[0] if d < 1500 else f"{d / 1000:.0f} km from {best[0]}"


# ------------------------------------------------------------------------------------------------------------ build
class Builder:
    def __init__(self, recs, sents):
        self.R = Resolver()
        self.G = Gazetteer()
        self.L = load_roads()
        self.perak = MilestoneCount(self.L["trunk_perak"], PERAK_ANCHORS)
        self.kl = MilestoneCount(self.L["kl_north"], KL_ANCHORS)
        trunk = self.L["trunk"]
        ctampin = trunk.project(TAMPIN)[1]
        self.axes = {"trunk": Line(trunk.sub(0, ctampin)), "johore": Line(trunk.sub(ctampin, trunk.length)),
                     "coast": Line(COAST), "east": Line(EAST)}
        self.recs, self.sents = recs, sents
        self.cited = set()
        self.used = Counter()
        self.unplaced = Counter()
        self.obs = defaultdict(list)      # unit id -> observations
        self.generic = []                 # J_GEN / C_GEN / multi-unit observations (fronts only)
        self.moves = []
        self.long_moves = 0

    # -- helpers
    def sid(self, r):
        ids = [f"{r['src']}:{n}" for n in r["s"]]
        self.cited.update(ids)
        return ids

    def place(self, r, key):
        v = r.get(key)
        if not isinstance(v, str) or not v:
            return None
        g = self.G.get(v, r["src"], r["s"][-1])
        if g is None or g["acc"] > MAX_ACC:
            self.unplaced[v] += 1
            return None
        g["name"] = v
        return g

    def units(self, r, role):
        out = []
        for nm, res in self.R.record(r, role):
            for i in res.ids:
                if i in self.R.units or i.endswith("_GEN"):
                    out.append((i, nm, res.method, res.conf, len(res.ids)))
        return out

    def add_obs(self, r, role, g, k, rtype=None):
        n = 0
        for uid, nm, meth, conf, nids in self.units(r, role):
            ob = {"t": r["_t"].strftime("%Y-%m-%dT%H:%M"), "ll": g["ll"], "acc": g["acc"], "pl": g["name"],
                  "gm": g["method"], "k": k, "r": rtype or r["r"], "tq": r["_tq"], "s": self.sid(r), "as": nm,
                  "um": meth, "rel": r.get("rel", ""), "sd": uid[0], "id": r["_id"]}
            if r.get("note"):
                ob["note"] = r["note"][:200]
            if uid.endswith("_GEN") or nids > 1 and self.R.units.get(uid, {}).get("echelon") in ("army", "army_group"):
                self.generic.append(dict(ob, u=uid))
            else:
                self.obs[uid].append(ob)
                if nids > 1:
                    ob["multi"] = 1
                self.generic.append(dict(ob, u=uid))
            n += 1
        return n

    # -- observations and moves
    def observations(self):
        recs = [r for r in self.recs if r.get("_day") is not None and SEED0 <= r["_t"] < T1]
        # orders last, so they can be checked against stated positions
        for r in sorted(recs, key=lambda r: r["r"] == "ord"):
            used = 0
            t = r["r"]
            if t == "pos":
                g = self.place(r, "pl")
                if g:
                    used += self.add_obs(r, "u", g, "stated")
            elif t == "mv":
                to, fr = self.place(r, "to"), self.place(r, "fr")
                if fr and to:
                    r0 = dict(r, _t=r["_t"] - timedelta(minutes=1))
                    used += self.add_obs(r0, "u", fr, "stated", "mv_from")
                if to:
                    used += self.add_obs(r, "u", to, "stated")
                    for uid, nm, meth, conf, nids in self.units(r, "u"):
                        self.moves.append({"r": r, "u": uid, "as": nm, "fr": fr, "to": to, "k": "stated"})
                    if not self.units(r, "u"):
                        self.unplaced["(mv unit unresolved) " + str(r.get("u"))] += 1
            elif t == "eng":
                g = self.place(r, "pl")
                if g:
                    used += self.add_obs(r, "att", g, "stated") + self.add_obs(r, "def", g, "stated")
            elif t == "dem":
                g = self.place(r, "pl")
                if g:
                    used += self.add_obs(r, "by", g, "stated")
            elif t == "ud":
                g = self.place(r, "loc")
                if g:
                    used += self.add_obs(r, "u", g, "stated")
            elif t == "ord" and r.get("act") in POS_ACTS | ARROW_ACTS:
                g = self.place(r, "pl")
                if g:
                    if r["act"] in POS_ACTS:
                        ts = r["_t"].strftime("%Y-%m-%dT%H:%M")
                        for uid, nm, meth, conf, nids in self.units(r, "to"):
                            last = self.last_obs(uid, ts, stated_only=True)
                            if last and hav(last["ll"], g["ll"]) > ORD_REACH:
                                self.unplaced["(order destination too far from last stated position)"] += 1
                                break
                        else:
                            used += self.add_obs(r, "to", g, "order")
                    if r["act"] in ARROW_ACTS:
                        for uid, nm, meth, conf, nids in self.units(r, "to"):
                            self.moves.append({"r": r, "u": uid, "as": nm, "fr": None, "to": g, "k": "order"})
                            used += 1
            if used:
                self.used[t] += 1
                r["_used"] = True
        for u in self.obs:
            self.obs[u].sort(key=lambda o: (o["t"], o["k"] != "stated"))
        self.generic.sort(key=lambda o: o["t"])

    def last_obs(self, uid, t, stated_only=False):
        best = None
        for o in self.obs.get(uid, []):   # lists are sorted only once observations() is done: scan all
            if o["t"] <= t and not (stated_only and o["k"] != "stated") and (best is None or o["t"] >= best["t"]):
                best = o
        return best

    def build_moves(self):
        out = []
        for m in self.moves:
            r = m["r"]
            t = r["_t"].strftime("%Y-%m-%dT%H:%M")
            fr, how = (m["fr"]["ll"], "stated") if m["fr"] else (None, None)
            if fr is None and not m["u"].endswith("_GEN"):
                prev = None
                for o in self.obs.get(m["u"], []):
                    if o["t"] >= t:
                        break
                    if o["pl"] != m["to"]["name"] and o["k"] == "stated":
                        prev = o
                if prev and datetime.strptime(t, "%Y-%m-%dT%H:%M") - datetime.strptime(prev["t"], "%Y-%m-%dT%H:%M") <= STALE:
                    fr, how = prev["ll"], "from_prev"
            if fr is None or hav(fr, m["to"]["ll"]) < 800:
                continue
            lim = MAX_ARROW[m["k"] if how == "stated" or m["k"] == "order" else "from_prev"]
            if hav(fr, m["to"]["ll"]) > lim:
                self.long_moves += 1
                continue
            u = self.R.units.get(m["u"], {})
            out.append({"t": t, "u": m["u"], "lbl": u.get("short") or m["as"], "as": m["as"], "sd": m["u"][0],
                        "fr": fr, "to": m["to"]["ll"], "frn": how, "ton": m["to"]["name"], "k": m["k"],
                        "kind": r.get("kind") or r.get("act"), "mode": r.get("mode", ""), "tq": r["_tq"],
                        "s": self.sid(r), "id": r["_id"]})
        out.sort(key=lambda x: x["t"])
        # one arrow per (unit, time, destination)
        seen, ded = set(), []
        for a in out:
            key = (a["u"], a["t"], tuple(a["to"]))
            if key not in seen:
                seen.add(key); ded.append(a)
        return ded

    # -- fronts
    def steps(self, hours=1):
        t = T0
        while t <= T1:
            yield t
            t += timedelta(hours=hours)

    def axis_of(self, ll):
        best = None
        for a, L in self.axes.items():
            d, c = L.project(ll)
            if d <= AXIS_DIST and (best is None or d < best[1]):
                best = (a, d, c)
        return best

    def ms_label(self, ll):
        d, c = self.L["trunk_perak"].project(ll)
        if d < 3000 and 3.70 <= ll[0] <= 4.0:
            return f"MS {self.perak.ms_of(c):.1f} (Perak count)"
        d, c = self.L["kl_north"].project(ll)
        if d < 3000 and 3.15 <= ll[0] <= 3.70:
            return f"MS {self.kl.ms_of(c):.1f} (KL count)"
        return ""

    def fronts(self):
        # project every observation once
        proj = []
        for o in self.generic:
            ax = self.axis_of(o["ll"])
            if ax:
                proj.append((o, ax[0], ax[2]))
        res = {}
        for a, L in self.axes.items():
            keys, prev = [], None
            jmax = None
            pa = [(o, c) for o, ax, c in proj if ax == a]
            for t in self.steps():
                ts = t.strftime("%Y-%m-%dT%H:%M")
                if AXES[a]["from"] and t < AXES[a]["from"]:
                    continue
                for o, c in pa:
                    if o["sd"] == "J" and o["k"] == "stated" and o["t"] <= ts and (jmax is None or c > jmax[0]):
                        jmax = (c, o)
                # current C positions (latest per unit, <= STALE)
                cur = {}
                for o, c in pa:
                    if o["sd"] == "C" and o["t"] <= ts:
                        cur[o["u"] if not o["u"].endswith("_GEN") else o["id"]] = (c, o)
                limit = (t - STALE).strftime("%Y-%m-%dT%H:%M")
                cand = [(c, o) for c, o in cur.values() if o["t"] >= limit and (jmax is None or c >= jmax[0] - 500)]
                cfront = min(cand, key=lambda x: x[0]) if cand else None
                state = (jmax[0] if jmax else None, cfront[0] if cfront else None)
                if state == prev:
                    continue
                prev = state
                k = {"t": ts}
                if jmax:
                    p = L.at(jmax[0])
                    k["j"] = {"ch": round(jmax[0]), "ll": [round(p[0], 5), round(p[1], 5)], "at": nearest_town(p),
                              "ms": self.ms_label(p), "by": jmax[1]["u"], "pl": jmax[1]["pl"], "ot": jmax[1]["t"],
                              "s": jmax[1]["s"], "bar": self.bar(L, jmax[0])}
                    k["held"] = thin(L.sub(0, jmax[0]), 6)
                if cfront:
                    p = L.at(cfront[0])
                    k["c"] = {"ch": round(cfront[0]), "ll": [round(p[0], 5), round(p[1], 5)], "at": nearest_town(p),
                              "ms": self.ms_label(p), "by": cfront[1]["u"], "pl": cfront[1]["pl"], "ot": cfront[1]["t"],
                              "s": cfront[1]["s"], "bar": self.bar(L, cfront[0])}
                if jmax and cfront and cfront[0] > jmax[0]:
                    k["gap_km"] = round((cfront[0] - jmax[0]) / 1000, 1)
                    k["zone"] = thin(L.sub(jmax[0], cfront[0]), 3)
                keys.append(k)
            res[a] = {"name": AXES[a]["name"], "line": thin(L.pts, 4), "keys": keys}
        return res

    def bar(self, L, c, w=2500):
        import math
        a, b = L.at(max(0, c - 1500)), L.at(min(L.length, c + 1500))
        brg = math.degrees(math.atan2((b[1] - a[1]) * math.cos(math.radians(a[0])), b[0] - a[0]))
        p = L.at(c)
        return [list(map(lambda x: round(x, 5), offset(p, brg - 90, w))), list(map(lambda x: round(x, 5), offset(p, brg + 90, w)))]

    # -- strength model
    def strength_points(self):
        """Stated strengths per unit: list of (time, value or share, kind, sentence ids)."""
        pts = defaultdict(list)
        units = self.R.units

        def kids(uid):
            return [k for k, v in units.items() if v["parent"] == uid and self.is_combat(k)]

        for r in self.recs:
            if r.get("_day") is None or not (SEED0 <= r["_t"] < T1):
                continue
            if r["r"] == "ud":
                val = None
                if isinstance(r.get("all"), (int, float)):
                    val = r["all"]
                elif isinstance(r.get("men"), (int, float)):
                    val = r["men"]
                elif isinstance(r.get("men"), list):
                    val = sum(r["men"]) / 2
                elif r.get("ors") is not None:
                    val = (r.get("off") or 0) + r["ors"]
                if val is None:
                    continue
                for uid, nm, meth, conf, n in self.units(r, "u"):
                    if uid.endswith("_GEN") or meth in ("subunit",):
                        continue
                    tgt = [uid] if self.is_combat(uid) else kids(uid)
                    est = sum(self.est(k) for k in tgt) or 1
                    for k in tgt:
                        pts[k].append((r["_t"], val * self.est(k) / est, "stated", self.sid(r), f"{nm}: {val:g} all ranks"))
                    r["_used"] = True; self.used["ud(strength)"] += 1
            elif r["r"] == "loss" and r.get("cat") == "destroyed" and r.get("nq") in ("all", "most"):
                for uid, nm, meth, conf, n in self.units(r, "u"):
                    if meth in ("subunit", "subunit_of") or uid.endswith("_GEN") or not self.is_combat(uid):
                        continue
                    pts[uid].append((r["_t"], 0.1 * self.est(uid) if r["nq"] == "most" else 0, "stated", self.sid(r),
                                     f"{nm}: destroyed ({r['nq']})"))
                    r["_used"] = True; self.used["loss(destroyed)"] += 1
        byid = {}
        for r in self.recs:
            for n in r["s"]:
                byid.setdefault((r["src"], n), r)
        for src, s, uid, share, why in QUAL:
            r = byid.get((src, s))
            if share is None or r is None or r.get("_day") is None:
                continue
            for k in kids(uid):
                pts[k].append((r["_t"], share * self.est(k), "qualitative", [f"{src}:{s}"], why))
            self.cited.add(f"{src}:{s}")
        for k in pts:
            pts[k].sort(key=lambda x: x[0])
        return pts

    def is_combat(self, uid):
        u = self.R.units.get(uid)
        return bool(u and u["type"] in COMBAT_TYPES and u["echelon"] in COMBAT_ECH and u["est_men"])

    def est(self, uid):
        u = self.R.units[uid]
        e = float(u["est_men"] or 0)
        # a regiment whose battalion is carried separately counts only the rest
        for k, v in self.R.units.items():
            if v["parent"] == uid and self.is_combat(k):
                e -= float(v["est_men"])
        return max(e, 0)

    def position(self, uid, t):
        """Latest stated-or-order observation <= STALE old for the unit, else for its nearest located parent."""
        ts, lim = t.strftime("%Y-%m-%dT%H:%M"), (t - STALE).strftime("%Y-%m-%dT%H:%M")
        cur, via = uid, None
        while cur:
            o = self.last_obs(cur, ts)
            if o and o["t"] >= lim:
                return o, via
            p = self.R.units.get(cur, {}).get("parent")
            if not p or self.R.units[p]["echelon"] in ("div", "corps", "army", "command", "army_group"):
                return None, None
            cur, via = p, p
        return None, None

    def force(self):
        spts = self.strength_points()
        combat = [u for u in self.R.units if self.is_combat(u)]
        out = []
        for day in DAYS:
            t = day.replace(hour=18)
            for a, L in self.axes.items():
                if AXES[a]["from"] and t < AXES[a]["from"]:
                    continue
                key = None
                for k in self.front_keys[a]:
                    if k["t"] <= t.strftime("%Y-%m-%dT%H:%M"):
                        key = k
                if not key or not ("j" in key or "c" in key):
                    continue
                contact = key["j"]["ch"] if "j" in key else key["c"]["ch"]
                sides = {"J": {"lo": 0, "hi": 0, "tanks": 0, "units": []}, "C": {"lo": 0, "hi": 0, "tanks": 0, "units": []}}
                cutoff = []
                jf = key["j"]["ch"] if "j" in key else None
                located = set()
                for uid in combat + [x for x in TANK_UNITS if x not in combat]:
                    o, via = self.position(uid, t)
                    if not o:
                        continue
                    d, c = L.project(o["ll"])
                    if d > AXIS_DIST or abs(c - contact) > WINDOW:
                        continue
                    sd = uid[0]
                    if sd == "C" and jf is not None and c < jf - 2000:
                        cutoff.append({"u": uid, "lbl": self.R.units[uid]["short"], "pos": o["pl"], "ot": o["t"],
                                       "km": round((c - contact) / 1000, 1)})
                        continue
                    located.add(uid)
                    ent = {"u": uid, "lbl": self.R.units[uid]["short"], "pos": o["pl"], "ot": o["t"], "via": via or "",
                           "s": o["s"], "k": o["k"], "km": round((c - contact) / 1000, 1)}
                    if self.is_combat(uid):
                        e = self.est(uid)
                        lo, hi, basis = EST_LO * e, e, f"establishment {e:.0f} (low {EST_LO:.0%})"
                        fix = [p for p in spts.get(uid, []) if p[0] <= t]
                        if fix:
                            f = fix[-1]
                            lo, hi = f[1] * (1 - FIX_BAND), min(e, f[1] * (1 + FIX_BAND)) if f[1] else 0
                            lo = min(lo, hi)
                            basis = f"{f[2]}: {f[4]} ({f[0]:%d %b %H:%M})"
                            ent["fs"] = f[3]
                        ent.update(lo=round(lo), hi=round(hi), basis=basis)
                        sides[sd]["lo"] += lo; sides[sd]["hi"] += hi
                    tk = int(float(self.R.units[uid]["est_tanks"] or 0))
                    if tk and not (uid == "J_1TK" and "J_MUKAIDE" in located):
                        ent["tanks"] = tk
                        sides[sd]["tanks"] += tk
                    sides[sd]["units"].append(ent)
                if not sides["J"]["units"] and not sides["C"]["units"]:
                    continue
                J, C = sides["J"], sides["C"]
                for s in (J, C):
                    s["lo"], s["hi"] = round(s["lo"]), round(s["hi"])
                rlo = J["lo"] / C["hi"] if C["hi"] and J["hi"] else None
                rhi = J["hi"] / C["lo"] if C["lo"] and J["hi"] else None
                gap = "no Japanese infantry located near the contact point" if not J["hi"] else \
                      "no Commonwealth infantry located near the contact point" if not C["hi"] else ""
                out.append({"axis": a, "date": day.strftime("%Y-%m-%d"), "t": t.strftime("%Y-%m-%dT%H:%M"),
                            "contact": key.get("j", key.get("c"))["at"], "J": J, "C": C,
                            "ratio_lo": None if rlo is None else round(rlo, 2),
                            "ratio_hi": None if rhi is None else round(rhi, 2), "modelled": True, "gap": gap,
                            "cutoff": cutoff})
        return out

    # -- sectors (hand-drawn)
    def sectors(self):
        P, K = self.perak, self.kl
        tp = self.L["trunk_perak"]; ts = self.L["kl_north"]; bu = self.L["buloh_road"]; cs = Line(COAST)
        S = []

        def add(id_, name, side, poly, t0, t1, cites, note):
            for c in cites:
                self.cited.add(c)
            S.append({"id": id_, "name": name, "sd": side, "poly": poly, "from": t0, "to": t1, "s": cites, "note": note})

        add("trolak", "Trolak sector - 12th Bde (+5/14 Punjab, 1 sqn 3 Cav)", "C",
            buffer(tp.sub(P.chainage(59.5), P.chainage(65)), 2500), "1942-01-04T06:00", "1942-01-07T10:00",
            ["kirby1:4747", "kirby1:4759", "kirby1:4760", "kirby1:4761", "perc:2099"],
            "Outpost 4/19 Hyd about MS 60, main position 5/2 Punjab MS 61-62, Argylls behind, check position MS 65. "
            "Width schematic.")
        add("slim", "Slim River sector - 28th Bde", "C",
            buffer(tp.sub(P.chainage(65), P.chainage(77)), 2500), "1942-01-04T06:00", "1942-01-07T10:00",
            ["kirby1:4747", "kirby1:4762", "kirby1:4763", "prasad:4236"],
            "Positions reconnoitred near Kampong Slim and the Cluny Estate but not occupied; brigade in bivouac at "
            "Kampong Slim. Southern limit at the Slim River bridge (MS 76) is assumed.")
        add("kl_trunk", "Trunk road sector - 28th Bde (+3/17 Dogra less 2 coys)", "C",
            buffer(ts.sub(K.chainage(14), K.chainage(32)), 3000), "1942-01-08T18:00", "1942-01-11T06:00",
            ["kirby1:4990", "perc:2194", "prasad:4645"], "Rawang - Serendah. Extent schematic.")
        add("kl_central", "Central sector - 15th Bde (+5/11 Sikh)", "C",
            buffer(bu.sub(bu.length * 0.45, bu.length), 4000), "1942-01-08T18:00", "1942-01-11T06:00",
            ["kirby1:4990", "perc:2192", "prasad:4642", "prasad:4643", "prasad:4644"],
            "Batang Berjuntai - Batu Arang - Kuang (the Batang Berjuntai-Rawang road). Extent schematic.")
        add("kl_coast", "Coastal sector - Moir (Jat/Punjab Bn, 3rd Cav)", "C",
            buffer(cs.sub(0, cs.project((3.0, 101.392))[1] + 3000), 5000), "1942-01-08T18:00", "1942-01-11T06:00",
            ["kirby1:4990", "perc:2193", "prasad:4647", "prasad:4648", "prasad:4650"],
            "Kuala Selangor - Jeram - Kapar - Klang. Extent schematic.")
        add("westforce", "Westforce (Gordon Bennett): 8 Aus Div less 22 Bde, 9 Ind Div, 45 Bde", "C",
            [[2.62, 102.36], [2.67, 102.62], [2.63, 102.90], [2.40, 103.08], [1.80, 103.00], [1.98, 102.50],
             [2.30, 102.36]], "1942-01-13T00:00", "1942-01-15T00:00",
            ["perc:2161", "prasad:4796", "kirby1:5176", "kirby1:5178"],
            "Forward area from the Gemencheh/Gemas front back to the Segamat - Mount Ophir - Muar line. Command of the "
            "forward area passed to Gordon Bennett on 14 Jan (prasad 4796). Outline schematic.")
        jt = self.L["trunk"]
        cg = jt.project((2.536, 102.403))[1]; cgm = jt.project((2.580, 102.600))[1]
        cba = jt.project((2.580, 102.706))[1]; cse = jt.project((2.5084, 102.8124))[1]
        add("wf_27aus", "27th Aus Bde astride the trunk road near Gemas (forward troops ~7 mi W)", "C",
            buffer(jt.sub(cg - 2000, cgm + 3000), 3500), "1942-01-13T00:00", "1942-01-15T00:00",
            ["kirby1:5176"], "Extent schematic.")
        add("wf_9div", "9th Ind Div: 8 Bde near Batu Anam, 22 Bde astride the Segamat - Malacca road (Jementah)", "C",
            buffer(jt.sub(cba - 3000, cse + 2000), 4000) , "1942-01-13T00:00", "1942-01-15T00:00",
            ["kirby1:5176"], "Jementah forward troops lie south of this band. Extent schematic.")
        add("wf_45", "45th Ind Bde - coastal sector, line of the Sungei Muar", "C",
[list(p) for p in hull([(2.10, 102.50), (2.30, 102.62), (2.42, 102.75), (2.36, 102.80), (2.22, 102.68),
                                    (2.02, 102.60), (1.98, 102.52)])], "1942-01-13T00:00", "1942-01-15T00:00",
            ["kirby1:5178"], "Muar river line from the coast upstream. Outline schematic.")
        add("eastforce", "Eastforce (22nd Aus Bde, Brig. Taylor) - Mersing / Endau", "C",
            [[2.70, 103.70], [2.70, 103.95], [2.30, 103.95], [2.30, 103.70]], "1942-01-13T00:00", "1942-01-15T00:00",
            ["perc:2174"], "Placement on the east coast from general knowledge of the 22 Aus Bde area: box only.")
        return S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--seg", default=os.path.join(ROOT, "extract", "pilot", "seg"))
    ap.add_argument("--out", default=os.path.join(HERE, "campaign.json"))
    a = ap.parse_args()
    files = [f for g in a.files for f in sorted(glob.glob(g))]
    recs = load_records(files)
    sents = load_sents(a.seg)
    assign_dates(recs)
    B = Builder(recs, sents)
    B.observations()
    moves = B.build_moves()
    fr = B.fronts()
    B.front_keys = {k: v["keys"] for k, v in fr.items()}
    force = B.force()
    sectors = B.sectors()

    # units
    U = {}
    for uid, obs in B.obs.items():
        u = B.R.units[uid]
        U[uid] = {"sd": u["side"], "short": u["short"], "name": u["name"], "ech": u["echelon"], "type": u["type"],
                  "parent": u["parent"], "obs": obs}
    # coverage
    per_day = {}
    for day in DAYS:
        d = day.strftime("%Y-%m-%d")
        on = {u for u, ob in B.obs.items() if any(o["t"].startswith(d) for o in ob)}
        st = {u for u, ob in B.obs.items() if any(o["t"].startswith(d) and o["k"] == "stated" for o in ob)}
        t = day.replace(hour=18)
        cur = {u for u in B.obs if B.position(u, t)[0] and B.position(u, t)[1] is None}
        per_day[d] = {"units_observed": len(on), "units_stated": len(st), "units_current_1800": len(cur),
                      "C": len({u for u in on if u[0] == "C"}), "J": len({u for u in on if u[0] == "J"})}
    window = [r for r in recs if r.get("_day") and SEED0 <= r["_t"] < T1]
    acc = Counter()
    for ob in [o for v in B.obs.values() for o in v]:
        acc["<=500 m" if ob["acc"] <= 500 else "<=1.5 km" if ob["acc"] <= 1500 else "<=3 km" if ob["acc"] <= 3000 else "<=10 km"] += 1
    gaz = Counter()
    for rows in B.G.rows.values():
        for r in rows:
            m = r["method"].replace("context:", "")
            gaz[m] += 1
    cov = {
        "inputs": [os.path.relpath(f, ROOT) for f in files], "records": len(recs),
        "records_in_window": len(window), "records_undated_excluded": sum(1 for r in recs if r.get("_day") is None),
        "records_date_inherited": sum(1 for r in window if r["_dq"] == "inherited"),
        "records_used": sum(1 for r in recs if r.get("_used")), "used_by_type": dict(B.used),
        "in_window_by_type": dict(Counter(r["r"] for r in window)),
        "units_with_positions": len(B.obs), "observations": sum(len(v) for v in B.obs.values()),
        "observations_stated": sum(1 for v in B.obs.values() for o in v if o["k"] == "stated"),
        "observations_order": sum(1 for v in B.obs.values() for o in v if o["k"] == "order"),
        "time_quality": dict(Counter(o["tq"] for v in B.obs.values() for o in v)),
        "obs_place_accuracy": dict(acc), "gazetteer_methods": dict(gaz), "per_day": per_day,
        "moves": len(moves), "moves_dropped_too_long": B.long_moves, "moves_by_kind": dict(Counter(m["k"] for m in moves)),
        "unplaced_strings": B.unplaced.most_common(40),
    }
    out = {
        "meta": {"title": "Malaya 7-14 January 1942: Slim River - Kuala Lumpur - Gemas",
                 "t0": T0.strftime("%Y-%m-%dT%H:%M"), "t1": T1.strftime("%Y-%m-%dT%H:%M"),
                 "built": datetime.now().strftime("%Y-%m-%d %H:%M"), "doc": __doc__,
                 "assumptions": [
                     "JM-54 clock times read as Tokyo time (UTC+9) and shifted -1h30 to Malayan time (UTC+7:30).",
                     "Untimed records placed at 12:00; parts of the day at default hours (dawn 06:30, morning 09:00, "
                     "afternoon 15:00, evening 18:30, night 22:00, early hours 04:00).",
                     "Undated records inherit the date of the preceding dated record in the same source if within "
                     f"{UNDATED_GAP} sentences (tq=ctx_date); otherwise they are left out.",
                     f"Places vaguer than {MAX_ACC // 1000} km are not used as positions.",
                     "Fronts are derived, not stated: see the 'fronts' doc.",
                     "Force ratios are MODELLED from establishment estimates (units/units.csv est_men), low bound "
                     f"{EST_LO:.0%} of establishment, stated strengths +-{FIX_BAND:.0%}.",
                 ]},
        "units": U, "moves": moves, "fronts": fr, "sectors": sectors, "force": force,
        "force_doc": "MODELLED. Units within %d km of an axis and %d km of the contact point (J front, else C front) at "
                     "18:00 each day, using each unit's latest position up to 3 days old (or its brigade's/regiment's). "
                     "Infantry, cavalry, armoured-car and mixed detachments only; tanks counted separately. Commonwealth units whose last position is more than 2 km behind the Japanese front are listed as cut off "
                     "and not counted. Ratio "
                     "band = J low / C high .. J high / C low." % (AXIS_DIST // 1000, WINDOW // 1000),
        "milestones": [r for r in csv.DictReader(open(os.path.join(HERE, "milestones.csv")))],
        "coverage": cov,
        "sents": {k: B.sents.get(k, "") for k in sorted(B.cited)},
    }
    for m in out["milestones"]:
        m["lat"], m["lon"] = float(m["lat"]), float(m["lon"])
    json.dump(out, open(a.out, "w"), separators=(",", ":"))
    print(f"wrote {a.out}: {len(U)} units, {cov['observations']} obs, {len(moves)} moves, "
          f"{sum(len(v['keys']) for v in fr.values())} front keys, {len(sectors)} sectors, {len(force)} force rows, "
          f"{len(out['sents'])} sentences, {os.path.getsize(a.out) // 1024} KB")
    print(json.dumps({k: v for k, v in cov.items() if k not in ("unplaced_strings", "inputs")}, indent=1))


if __name__ == "__main__":
    main()
