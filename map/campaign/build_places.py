"""Canonical place gazetteer for the whole Malaya extraction.

usage: python3 map/campaign/build_places.py [extract/runs/sonnet-v0.3-full/*.jsonl ...]
       (default: extract/runs/sonnet-v0.3-full/*.jsonl + the supplementary globs in units/landed_supp.txt (supersession-aware); unreadable/partial lines are skipped, so it is safe to re-run
        while extraction workers are still writing)

inputs (all in map/campaign/):
  places_seed.csv     hand-typed place list: id;name;alt;kind;lat;lon;acc_m;wiki;note   (';' split, max 9 fields)
  place_fix.csv       coordinate overrides read off the HIND tiles: id;lat;lon;acc_m;method;note
  place_alias.csv     hand alias table for hard strings: norm_key;place_id;relation;km;conf;note
  wiki_cache.json     Wikipedia coordinates (fetch_wiki.py)
  gazetteer.csv, build_gazetteer.BASE   the 342-record prototype (hand map-reading), reused as method `existing`
outputs:
  places.csv          one row per real place (+ road_ms places actually referenced)
  place_map.csv       every distinct raw place string -> place id + relation + confidence, or `unresolved` + reason
  GAZETTEER_REPORT.md coverage, top unresolved, conflicts (numbers are regenerated each run; prose is in report_head.md)
"""
import csv
import difflib
import glob
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geo import MILE, hav, offset, midpoint  # noqa: E402
import build_gazetteer as BG  # noqa: E402

# (record type, field) pairs that hold a PLACE. ord.to is the unit that acts, not a place.
PLACE_FIELDS = {("pos", "pl"), ("ord", "pl"), ("ord", "via"), ("mv", "to"), ("mv", "fr"), ("mv", "via"), ("mv", "from"),
                ("eng", "pl"), ("dem", "pl"), ("air", "pl"), ("x", "pl"), ("ud", "loc"), ("loss", "pl"), ("eq", "pl"),
                ("cmd", "pl"), ("oob", "pl")}

# ---------------------------------------------------------------- normalisation
WORDNUM = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
           "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
           "half": 0.5, "several": None, "some": None}


def norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u2014", " - ").replace("\u2013", " - ")
    s = s.replace("\u00bd", ".5")
    s = re.sub(r"['`]s\b", "", s)                                 # possessives: brigade's -> brigade
    s = re.sub(r"[\"'`]+", " ", s).lower()
    s = re.sub(r"\(\s*tn-?\??\s*\)|\[\s*sic\s*\??\s*\]|\[\s*\?\s*\]|\(\d{3,4}\)|\{|\}", " ", s)
    s = re.sub(r"\b([nsew])\.([nsew])\.", r"\1\2", s)            # N.W. -> nw
    s = re.sub(r"\bkg\.?(?=\s)", "kampong", s)
    s = re.sub(r"\bbt\.?(?=\s)", "bukit", s)
    s = re.sub(r"\b(?:sg|sgi|s)\.?(?=\s+[a-z])", "sungei", s)
    s = re.sub(r"\btg\.?(?=\s)", "tanjong", s)
    s = re.sub(r"\bct\.?(?=\s)", "changkat", s)
    s = re.sub(r"\bsungai\b", "sungei", s)
    s = re.sub(r"\bm\.s\.?", "ms", s)
    s = re.sub(r"\b(baharu|bahru|baru|bharu|bahroe)\b", "bharu", s)
    s = re.sub(r"\bteluk\b", "telok", s)
    s = re.sub(r"\btanjung\b", "tanjong", s)
    s = re.sub(r"\bkota\s*-?\s*bharu\b", "kota bharu", s)
    s = re.sub(r"\bkuala-lumpur\b", "kuala lumpur", s)
    # rivers: "river X", "X river" -> "sungei X"
    s = re.sub(r"\briver\s+(?!of\b)([a-z]+)", r"sungei \1", s)
    s = re.sub(r"\b(?<!sungei )([a-z]{3,})\s+river\b", lambda m: m.group(0) if m.group(1) in ("the", "this", "that", "a", "same", "far", "upper", "lower") else "sungei " + m.group(1), s)
    s = re.sub(r"[.,;:!?()\[\]]", " ", s)
    s = re.sub(r"\s*-\s*", " - ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(the|a|an) ", "", s)
    return s


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


FACETS = {"area", "town", "village", "position", "positions", "vicinity", "sector", "aerodrome", "airfield", "bridge", "station",
          "junction", "crossroads", "defile", "perimeter", "township", "line", "road", "ferry", "pass", "estate", "halt",
          "neighbourhood", "district", "locality", "zone", "front", "railway", "airport", "plateau", "ridge", "hill", "beach", "coast"}

# ---------------------------------------------------------------- loading
class Place:
    def __init__(self, id, name, alt, kind, lat, lon, acc, method, src, wiki=""):
        self.id, self.name, self.alt, self.kind = id, name, alt, kind
        self.lat, self.lon, self.acc, self.method, self.src, self.wiki = lat, lon, acc, method, src, wiki
        self.n = 0
        self.conflicts = []

    @property
    def pt(self):
        return (self.lat, self.lon)


def load_places():
    places = {}
    by_norm = {}
    # 1. prototype BASE (hand map reading / modern)
    for name, (la, lo, m, acc, note) in BG.BASE.items():
        p = Place(slug(name), name, [], "town", la, lo, acc, "existing", f"prototype gazetteer ({'HIND map reading' if m == 'hind' else 'modern coords, unchecked'}){'; ' + note if note else ''}")
        p.proto_method = m
        places[p.id] = p
        by_norm[norm(name)] = p
    wiki = json.load(open(os.path.join(HERE, "wiki_cache.json"))) if os.path.exists(os.path.join(HERE, "wiki_cache.json")) else {}
    # 2. seed
    for ln in open(os.path.join(HERE, "places_seed.csv"), encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        f = (ln.rstrip("\n").split(";", 8) + [""] * 9)[:9]
        pid, name, alt, kind, lat, lon, acc, wt, note = [x.strip() for x in f]
        alts = [a for a in alt.split("|") if a]
        ex = by_norm.get(norm(name))
        if ex:                                     # name known from the prototype: keep its coordinates, merge alts/kind
            ex.alt += alts
            if kind and ex.kind == "town":
                ex.kind = kind
            if wt:
                ex.wiki = wt
                w = wiki.get(wt)
                if w:
                    d = hav(ex.pt, (w["lat"], w["lon"]))
                    if d > 3000:
                        ex.conflicts.append((f"existing ({ex.proto_method}) vs Wikipedia", f"{d / 1000:.1f} km", ex.pt, (w["lat"], w["lon"]), w["title"]))
            continue
        pid = pid or slug(name)
        p = Place(pid, name, alts, kind, float(lat), float(lon), int(acc), "modern_ref", note or "coordinates typed from general knowledge, unchecked", wt)
        w = wiki.get(wt) if wt else None
        if w:
            d = hav((p.lat, p.lon), (w["lat"], w["lon"]))
            point_kind = p.kind in ("town", "kampong", "rail_station", "airfield", "hill")
            usable = point_kind and "District" not in w["title"] and d <= 40000
            if d > 3000:
                p.conflicts.append(("typed vs Wikipedia", f"{d / 1000:.1f} km" + ("" if usable else "; Wikipedia not used (area/river/state, district centroid, or >40 km: likely wrong article)"), (p.lat, p.lon), (w["lat"], w["lon"]), w["title"]))
            if usable:
                p.lat, p.lon, p.method = w["lat"], w["lon"], "wikipedia"
                p.src = f"Wikipedia '{w['title']}'" + (f"; {note}" if note else "")
                p.acc = max(p.acc, 800) if p.kind in ("town", "kampong") else p.acc
        places[pid] = p
        by_norm[norm(name)] = p
    # 3. fixes read off the HIND tiles
    fixp = os.path.join(HERE, "place_fix.csv")
    if os.path.exists(fixp):
        for r in csv.reader(open(fixp, encoding="utf-8")):
            if not r or r[0].startswith("#"):
                continue
            pid, la, lo, acc, method, note = (r + [""] * 6)[:6]
            p = places.get(pid)
            if not p:
                print("place_fix: unknown id", pid, file=sys.stderr)
                continue
            if p.method in ("wikipedia", "existing", "modern_ref"):
                d = hav(p.pt, (float(la), float(lo)))
                if d > 3000:
                    p.conflicts.append((f"{p.method} vs hind_tile", f"{d / 1000:.1f} km", p.pt, (float(la), float(lo)), ""))
            p.lat, p.lon, p.acc, p.method, p.src = float(la), float(lo), int(acc), method or "hind_tile", note
    return places


def build_index(places):
    idx = {}
    clash = defaultdict(set)
    for p in places.values():
        for nm in [p.name] + p.alt:
            k = norm(nm)
            if not k:
                continue
            if k in idx and idx[k] != p.id:
                clash[k].update({idx[k], p.id})
                if places[idx[k]].method == "existing":     # prototype wins a name clash
                    continue
            idx[k] = p.id
    return idx, clash


# ---------------------------------------------------------------- hand alias table
def load_alias():
    out = {}
    fn = os.path.join(HERE, "place_alias.csv")
    if os.path.exists(fn):
        for r in csv.reader(open(fn, encoding="utf-8"), delimiter=";"):
            if not r or r[0].startswith("#") or not r[0].strip():
                continue
            key, pid, rel, km, conf, note = (r + [""] * 6)[:6]
            out[norm(key)] = (pid.strip(), rel.strip() or "at", km.strip(), conf.strip() or "m", note.strip())
    return out


def load_old_gaz():
    out = {}
    fn = os.path.join(HERE, "gazetteer.csv")
    if os.path.exists(fn):
        for r in csv.DictReader(open(fn, encoding="utf-8")):
            if r["src"] or r["method"] == "unresolved" or not r["lat"]:
                continue
            out[norm(r["place"])] = r
    return out


# ---------------------------------------------------------------- milestone handling
_G = None


def gaz():
    global _G
    if _G is None:
        _G = BG.Gaz()
    return _G


MS_RX = re.compile(r"\b(?:milestone|milestones|mile\s*stone|ms|mile)\s*(?:no\.?\s*)?(\d{1,3})(?:\.(\d))?([+\-]|\s*(?:and a half))?", re.I)
KL_CTX = re.compile(r"\b(choh|serendah|rawang|buloh|klang|kuala lumpur|kajang|seremban|kanching|batu caves|kepong|selangor|ulu yam|batang kali|kuala kubu|rasa|kerling|mantin|puchong|dingkil|morib|sepang|labu|port swettenham)\b")
OTHER_RD = re.compile(r"\b(kuantan|maran|jerantut|endau|mersing|kluang|batu pahat|muar|kota bharu|kuala krai|jitra|kota tinggi|johore|bakri|segamat|gemas|ayer hitam|skudai|pontian|jemaluang|batu anam|machang|pasir puteh|pekan|lembing|kodiang|changlun|yong peng|simpang jeram|jeniang|padang besar)\b")


SG_CTX = re.compile(r"\b(mandai|thomson|choa chu kang|bukit timah|jurong|reformatory|holland|changi|pasir panjang|seletar|nee soon|sembawang|woodlands|serangoon|bukit panjang|kranji|lornie|farrer|adam|braddell|upper|alexandra|tengah|singapore)\b")


def ms_resolve(raw, n):
    """-> (count, number, reason) ; count in perak|kl|ambiguous|other:<road>"""
    m = MS_RX.search(raw)
    if not m:
        return None
    num = int(m.group(1)) + (0.5 if m.group(2) == "5" else 0)
    if m.group(3) and m.group(3).strip() in ("+", "and a half"):
        num += 0.5
    t = norm(raw)
    digits = m.group(1)
    if len(digits) >= 3 and not re.search(r"\b(slim|trolak|tanjong malim)\b", t):
        # OCR: a fraction printed as a trailing digit or sign (414 = 41.5, 784 = 78.5, 4394 = 439.5), or a railway milepost (Prai count, 430-460; Sedenak = 437)
        base = int(digits[:-1]) if (digits.endswith("4") and len(digits) in (3, 4)) else int(digits)
        railway = 430 <= base <= 460 or "railway" in t or "rail" in t
        if railway and base >= 400:
            return ("railway", base, "railway milepost, Prai count (Sedenak = MP 437); not modelled")
        return ("ocr", base if digits.endswith("4") and len(digits) == 3 else num, "OCR garble: 3-digit milestone is N + a fraction (e.g. 414 = 41.5) or a different road's count; count unknown")
    road = re.search(r"((?:[a-z]+ ){1,3})(?:road|rd)\b", t)
    rname = road.group(1).strip() if road else ""
    rname = re.sub(r"^(?:milestones? \d+ on|at|on|the|along|of)\s+", "", rname).strip()
    if SG_CTX.search(t) and not re.search(r"\b(slim|trolak|tanjong malim|trunk)\b", t):
        return ("other:singapore " + (rname or "road"), num, "Singapore Island road: milestones count from the city; not modelled")
    if OTHER_RD.search(t) and not re.search(r"\b(slim|trolak|tanjong malim|trunk)\b", t) and not KL_CTX.search(t):
        return ("other:" + OTHER_RD.search(t).group(1) + " road", num, "milestone on another road: own count, not modelled")
    if 55 <= num <= 91:
        return ("perak", num, "")
    if num > 91:
        return ("other:unknown road", num, "milestone > 91: not the Perak count; a different road, or an OCR garble")
    if KL_CTX.search(t):
        return ("kl", num, "")
    return ("ambiguous", num, "milestone < 55: Perak count N of Sungkai, KL count in Selangor, or another road; needs record context")


# ---------------------------------------------------------------- parsing
DIRS = {"north": 0, "northeast": 45, "east": 90, "southeast": 135, "south": 180, "southwest": 225, "west": 270, "northwest": 315,
        "n": 0, "ne": 45, "e": 90, "se": 135, "s": 180, "sw": 225, "w": 270, "nw": 315}
DIRNAME = {0: "n", 45: "ne", 90: "e", 135: "se", 180: "s", 225: "sw", 270: "w", 315: "nw"}
DIR_RX = re.compile(r"\b(north|south)?\s*-?\s*(east|west)?(?:ern|wards?)?\b")
UNIT_RX = re.compile(r"\b(division|brigade|battalion|regiment|corps|company|squadron|force|guards|group|detachment|platoon|battery|army|command|headquarters|hq|rajputana|punjab|gurkha|argyll|jats|hyderabad|garhwal|baluch|norfolk|cambridgeshire|bedfordshire|hertfordshire|battalions|brigades|artillery|infantry|cavalry)\b")
VAGUE = {"the front", "the right", "the left", "the centre", "the center", "better positions", "the rear", "the forward positions", "the perimeter",
         "the flank", "the flanks", "positions", "the line", "the enemy", "enemy positions", "the front line", "the area", "the position", "defensive positions",
         "the centre and left", "the south", "the north", "the east", "the west", "rear", "forward", "south", "north", "east", "west", "the defile", "defile",
         "the ridge", "the hill", "high ground", "the high ground", "the jungle", "the south coast", "the coast", "the east coast", "the west coast", "the northern coast", "transport"}
GENERIC = {"road", "railway", "bridge", "river", "town", "village", "airfield", "aerodrome", "trunk road", "main road", "coast road", "town", "station",
           "railway line", "rail and road", "road and railway", "the coast road", "the main road", "the trunk road", "ferry", "the ferry", "the beach", "beach",
           "the crossing", "crossing", "bridges", "the bridges", "the railway", "the road", "the bridge", "the town", "the village", "the airfield",
           "the aerodrome", "the river", "the station", "the junction", "junction", "the railway line", "the main road", "main road", "the railway bridge", "railway bridge",
           "the road bridge", "road bridge", "the escape route", "the southern escape route", "the river line", "the road junction", "road junction", "the crossroads"}
STOPCAP = {"the", "a", "an", "of", "and", "to", "from", "in", "at", "on", "north", "south", "east", "west", "northern", "southern", "eastern", "western", "japanese", "british",
           "indian", "australian", "malay", "malayan", "river", "road", "bridge", "hill", "line", "area", "position", "village", "town", "island", "point", "strait", "straits",
           "railway", "station", "ridge", "camp", "estate", "battalion", "brigade", "division", "regiment", "company", "force", "milestone", "ms", "no", "near", "between"}


PREFIXW = {"bukit", "sungei", "kampong", "changkat", "telok", "tanjong", "pulau", "kuala", "fort", "port", "mount", "gunong"}


def num_before(text):
    """distance in metres stated in `text` (the words before the place), or None."""
    m = re.search(r"(\d+(?:\.\d+)?|a|an|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|fifty|half|several)(?:\s+and\s+a\s+half)?\s*(?:or\s+\w+\s+)?(?:(?:to|-)\s*(?:\d+|\w+)\s*)?(miles?|mile|mi|km|kilometres?|kilometers?|yards?|yds?|metres?)\b", text)
    if not m:
        m2 = re.search(r"(\d+(?:\.\d+)?)\s*(km)", text)
        if not m2:
            return None
        m = m2
    v = m.group(1)
    v = float(v) if re.match(r"\d", v) else WORDNUM.get(v)
    if v is None:
        return None
    if "and a half" in m.group(0):
        v += 0.5
    u = m.group(m.lastindex)
    mult = {"mile": MILE, "miles": MILE, "mi": MILE, "km": 1000, "kilometre": 1000, "kilometres": 1000, "kilometer": 1000, "kilometers": 1000,
            "yard": 0.9144, "yards": 0.9144, "yd": 0.9144, "yds": 0.9144, "metre": 1, "metres": 1}[u]
    return v * mult * (0.85 if u.startswith("mi") else 1.0)     # straight line = 0.85 road distance (prototype convention)


def direction_in(text):
    t = text.replace("-", "")
    m = re.search(r"\b(north\s*east|north\s*west|south\s*east|south\s*west|northeast|northwest|southeast|southwest|north|south|east|west|ne|nw|se|sw)(?:ern|erly|wards?)?\b(?:\s+of|\s+from|\b)", t)
    if not m:
        return None
    return DIRS[m.group(1).replace(" ", "")]


class Resolver:
    def __init__(self):
        self.places = load_places()
        self.idx, self.clash = build_index(self.places)
        self.alias = load_alias()
        self.old = load_old_gaz()
        self.names = sorted(self.idx, key=len, reverse=True)
        self.fuzzy_names = [k for k in self.idx if len(k) >= 6]
        self.derived = {}                 # id -> Place (road_ms)

    # --- finding place-name matches in a token list
    def find(self, toks):
        out, i = [], 0
        while i < len(toks):
            hit = None
            for j in range(min(len(toks), i + 7), i, -1):
                k = " ".join(toks[i:j])
                if k in self.idx:
                    hit = (i, j, self.idx[k])
                    break
            if hit:
                out.append(hit)
                i = hit[1]
            else:
                i += 1
        return out

    def ms_place(self, count, num):
        pid = f"ms_{count}_{num:g}".replace(".", "_")
        if pid not in self.derived:
            g = gaz()
            M = g.perak if count == "perak" else g.kl
            la, lo = M.point(num)
            acc = 700 if count == "perak" else 1200
            anchors = {m for m, *_ in M.anchors}
            self.derived[pid] = Place(pid, f"Milestone {num:g} ({'Perak count from Ipoh' if count == 'perak' else 'count from Kuala Lumpur'})", [], "road_ms", la, lo, acc,
                                      "milestone", "geo.MilestoneCount interpolation between printed HIND/Kirby anchors" + ("" if num in anchors else " (interpolated)"))
        return pid

    def pt(self, pid):
        p = self.places.get(pid) or self.derived.get(pid)
        return p.pt, p.acc

    # --- main entry
    def resolve(self, raw):
        """-> dict(place_id, relation, km, lat, lon, acc_m, conf, how, note)"""
        t = norm(raw)
        R = dict(place_id="", relation="", km="", lat="", lon="", acc_m="", conf="unresolved", how="", note="")

        def done(pid, rel, pt, acc, conf, how, note="", km=""):
            R.update(place_id=pid, relation=rel, km=km, lat=f"{pt[0]:.5f}", lon=f"{pt[1]:.5f}", acc_m=int(acc), conf=conf, how=how, note=note)
            return R

        def unres(reason, how="unresolved"):
            R.update(conf="unresolved", how=how, note=reason)
            return R

        if not t:
            return unres("empty")
        # 1. hand alias
        if t in self.alias:
            pid, rel, km, conf, note = self.alias[t]
            if pid.upper() == "UNRES":
                return unres(note or "hand-marked unresolved", "alias")
            m = re.match(r"ms:(perak|kl):([\d.]+)$", pid)
            if m:
                num = float(m.group(2))
                pid = self.ms_place(m.group(1), num)
                rel = rel if rel != "at" else f"ms:{num:g}@{m.group(1)}"
            pt, acc = self.pt(pid)
            if rel.endswith("_of") and km:
                pt = offset(pt, {"n": 0, "ne": 45, "e": 90, "se": 135, "s": 180, "sw": 225, "w": 270, "nw": 315}[rel.split("_")[0]], float(km) * 1000)
                acc = max(acc, float(km) * 300 + 1500)
            return done(pid, rel, pt, max(acc, 0), conf, "alias", note, km)
        # 2. milestones
        if re.search(r"\b(milestone|milestones|ms|mile\s*stone)\b", t) and MS_RX.search(t):
            res = ms_resolve(t, 0)
            count, num, why = res
            R["note"] = ""
            # OCR flags: trailing '-' / '4' garble of a half
            ocr = bool(re.search(r"\b\d{3}\b", t)) and not (count == "other")
            if count in ("perak", "kl"):
                # is there also a named place ('milestone 22, just north of S. Choh village')? keep the milestone, it is more exact
                pid = self.ms_place(count, num)
                pt, acc = self.pt(pid)
                return done(pid, f"ms:{num:g}@{count}", pt, acc, "m" if count == "perak" else "m", "milestone", ("OCR garble? " if ocr else "") + ("count assumed: >=55 can only be the Perak count (Ipoh)" if count == "perak" else "count assumed: Selangor place named in string"))
            R.update(relation=f"ms:{num:g}@{count}", how="milestone")
            R["note"] = why
            return R
        if re.search(r"\b(?:milestone|ms)\s*\d{3}\b", t):
            return unres("OCR garble of milestone number (e.g. '414' = 41.5); no road named", "milestone")
        # 3. exact vague / generic / unit strings
        if re.match(r"^(hill|point|pt|no|height|spot height)\.? ?\d+", t) or re.search(r"\bpill-?box\b", t):
            return unres("numbered hill/point/pillbox: needs a map reference")
        if t in VAGUE or re.match(r"^(its|their|his|our|the) (right|left|centre|center|rear|front|flank|flanks|main position|new position|forward positions)( flank)?$", t) or re.match(r"^(the )?(frontier|border|beaches|mainland|garrison|block|position|outpost position|outer bridgehead|inner bridgehead|main position|ridge|coast|area|south bank|north bank|far bank|near bank|enemy.*|crossroads|nearest.*)$", t):
            return unres("vague (no place)")
        if t in GENERIC:
            return unres("generic feature (needs record context)")
        # 4. find named places
        toks = t.split()
        hits = self.find(toks)
        if not hits:
            # old prototype hand resolution?
            o = self.old.get(t)
            if o:
                return done("g_" + slug(o["place"])[:40], "at", (float(o["lat"]), float(o["lon"])), int(float(o["acc_m"] or 3000)), "m", "old_gaz", f"prototype gazetteer ({o['method']}): {o['note']}")
            if UNIT_RX.search(t):
                return unres("unit/force name in a place slot")
            # fuzzy: same token count, every token close (OCR garbles such as Kanjong Iman, Rengitto, Jemuluang)
            core_t = [w for w in toks if w not in FACETS and w not in ("the", "of", "area")]
            best = None
            if core_t and len(" ".join(core_t)) >= 6:
                for nm in self.fuzzy_names:
                    nt = nm.split()
                    if len(nt) != len(core_t):
                        continue
                    sc = [difflib.SequenceMatcher(None, a, b).ratio() for a, b in zip(core_t, nt)]
                    if min(sc) >= (0.85 if len(nt) == 1 else 0.8) and (best is None or sum(sc) > best[0]):
                        best = (sum(sc), nm)
            if best:
                pid = self.idx[best[1]]
                return done(pid, "near" if len(core_t) != len(toks) else "at", self.pt(pid)[0], self.pt(pid)[1] + 1500, "l", "fuzzy", f"fuzzy/OCR match to '{best[1]}'")
            caps = [w for w in re.findall(r"[A-Za-z][A-Za-z'.-]+", raw) if w.lower() not in STOPCAP and w[0].isupper()]
            if caps:
                return unres("unknown place: " + " ".join(caps[:4]))
            return unres("no place named")
        GENERIC_ALIAS = {"island", "reservoir", "racecourse", "kota", "town"}
        if len(hits) == 1 and toks[hits[0][0]:hits[0][1]] and " ".join(toks[hits[0][0]:hits[0][1]]) in GENERIC_ALIAS:
            unk = [w for w in re.findall(r"[A-Za-z][A-Za-z'.-]+", raw) if w[0].isupper() and w.lower() not in STOPCAP and w.lower() not in GENERIC_ALIAS]
            if unk:
                return unres("unknown place: " + " ".join(unk[:4]))
        # 5. relation from words around the hits
        i0, j0, pid0 = hits[0]
        prefix = " ".join(toks[:i0])
        covered = sum(j - i for i, j, _ in hits)
        resid = [w for k, w in enumerate(toks) if not any(i <= k < j for i, j, _ in hits)]
        resid_core = [w for w in resid if w not in FACETS and w not in ("the", "of", "and", "-", "to", "at", "in", "near", "between", "from", "a")]
        covered_t = {w for i, j, _ in hits for w in toks[i:j]}
        cap_set = {norm(w) for w in re.findall(r"[A-Za-z][A-Za-z'.-]+", raw) if w[0].isupper()}
        capw = [w for w in toks if w in cap_set and w not in covered_t and w not in STOPCAP and w not in FACETS and w not in PREFIXW and len(w) > 2 and w != "tn"]
        conf = "h"
        note = ""
        if len(hits) >= 2:
            between = [toks[hits[k][1]:hits[k + 1][0]] for k in range(len(hits) - 1)]
            conn = all(set(b) <= {"-", "and", "to", "&", "or", "via", "thence", "from", "line", "general", "road", "railway", "then"} | FACETS or not b for b in between)
            pre_at = re.search(r"\b(at|near|in|from|beyond|covering)\s+(?:the\s+)?(?:[\w.-]+\s+){0,3}$", " ".join(toks[:hits[-1][0]]))
            ids = []
            for _, _, pid in hits:
                if pid not in ids:
                    ids.append(pid)
            pk = defaultdict(int)
            if conn or "between" in toks or ("line" in toks and len(ids) == 2):
                if len(ids) == 1:
                    pass
                else:
                    pts = [self.pt(p)[0] for p in ids]
                    c = midpoint(pts)
                    spread = max(hav(c, q) for q in pts)
                    acc = spread + max(self.pt(p)[1] for p in ids)
                    road = bool(re.search(r"\b(road|railway|route|line|highway|coast)\b", t))
                    rel = ("along_road:" if road and "between" not in toks else "between:") + "|".join(ids)
                    return done(ids[0], rel, c, acc, "m" if len(ids) == 2 else "l", "parse", "midpoint of named places" + (f"; also unknown: {' '.join(capw[:3])}" if capw else ""))
            # non-adjacent: choose the most specific (smallest acc) of last-introduced, flag low
            cand = [h for h in hits]
            kinds_pri = {"river": 3, "state": 5, "area": 4, "island": 2}
            best = min(cand, key=lambda h: (kinds_pri.get(self.places[h[2]].kind, 0), self.places[h[2]].acc))
            i0, j0, pid0 = best
            prefix = " ".join(toks[:i0])
            conf = "m"
            note = "several places named; chose the most specific: " + ", ".join(self.places[h[2]].name for h in hits)
        pl = self.places[pid0]
        pt, acc = pl.pt, pl.acc
        rel = "at"
        d = num_before(prefix) if prefix else None
        dr = direction_in(prefix) if prefix else None
        facets_after = [w for w in toks[j0:] if w in FACETS]
        facets_before = [w for w in toks[:i0] if w in FACETS]
        if dr is not None:
            rel = DIRNAME[dr] + "_of"
            km = ""
            if d:
                km = f"{d / 1000:.1f}"
                pt = offset(pt, dr, d)
                acc = max(pl.acc, d * 0.3 + 1000)
            else:
                pt = offset(pt, dr, 3000)
                acc = max(pl.acc, 4500)
                conf = "m" if conf == "h" else conf
                note = (note + "; " if note else "") + "direction without distance: point taken 3 km out"
            if capw:
                conf = "l"
            return done(pid0, rel, pt, acc, conf, "parse", note, km)
        if d and re.search(r"\b(from|away|outside|beyond)\b", prefix):
            km = f"{d / 1000:.1f}"
            return done(pid0, "near", pt, max(acc, d * 0.8 + 1000), "m" if conf == "h" else conf, "parse", (note + "; " if note else "") + "distance given, direction not", km)
        if re.search(r"\b(near|nr|around|outside|close|neighbourhood|vicinity|covering|approaches|behind|forward|beyond|adjacent|environs)\b", prefix) or facets_after or facets_before or len(toks) > (j0 - i0) + 1 + 0:
            rel = "near"
            if len(resid_core) == 0 and not re.search(r"\b(near|nr|around|outside|close|neighbourhood|vicinity|approaches|behind|forward|beyond)\b", prefix):
                rel = "at" if not (set(facets_after + facets_before) & {"area", "vicinity", "position", "sector", "line", "positions", "perimeter", "front"}) else "near"
            fac = set(facets_after + facets_before)
            if fac & {"aerodrome", "airfield", "airport", "estate", "station", "bridge", "junction", "crossroads", "halt"} and pl.kind in ("town", "kampong"):
                acc = max(acc, 2500)
            if fac & {"area", "vicinity", "sector", "position", "positions", "line", "perimeter", "district", "zone", "front", "plateau", "ridge", "coast"}:
                acc = max(acc, 3000 if pl.kind in ("town", "kampong") else acc)
            if len(resid_core) >= 2:
                conf = "l" if conf != "unres" else conf
                note = (note + "; " if note else "") + "extra words: " + " ".join(resid_core[:6])
            elif resid_core:
                conf = "m" if conf == "h" else conf
                note = (note + "; " if note else "") + "extra word(s): " + " ".join(resid_core[:6])
        if capw:
            conf = "l" if conf in ("h", "m") and len(capw) >= 1 else conf
            note = (note + "; " if note else "") + "also names (unknown): " + " ".join(capw[:3])
        if pl.kind in ("state", "area") or acc >= 15000:
            conf = "m" if conf == "h" else conf
        return done(pid0, rel, pt, acc, conf, "parse", note)


# ---------------------------------------------------------------- corpus
def load_records(files):
    recs = []
    bad = 0
    for fn in files:
        src_file = os.path.basename(fn)
        with open(fn, encoding="utf-8") as fh:
            for ln in fh:
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    r = json.loads(ln)
                except Exception:
                    bad += 1
                    continue
                r["_file"] = src_file
                recs.append(r)
    return recs, bad


def place_strings(r):
    out = []
    for k, v in r.items():
        if (r.get("r"), k) in PLACE_FIELDS and isinstance(v, str) and v.strip():
            out.append((k, v))
    return out


def main():
    files = [f for a in sys.argv[1:] for f in sorted(glob.glob(a))]
    if not files:   # default: every extraction file under extract/runs/ (batches + supp-*/), superseded supp lines blanked (units/runs_io.py)
        sys.path.insert(0, os.path.join(HERE, "..", "..", "units"))
        import runs_io  # noqa: E402
        sys.path.remove(os.path.join(HERE, "..", "..", "units"))   # keep map/campaign/report.py, not units/report.py
        files = sorted(glob.glob(os.path.join(runs_io.RUNS, "sonnet-v0.3-full", "*.jsonl")))
        files += [f for g in runs_io._list("landed_supp.txt") if g for f in sorted(glob.glob(os.path.join(runs_io.RUNS, g)))]
        files, _ = runs_io.materialise(files)
    recs, bad = load_records(files)
    R = Resolver()
    cnt = Counter()
    srcs = defaultdict(Counter)
    for r in recs:
        for k, v in place_strings(r):
            cnt[v] += 1
            srcs[v][r.get("src", "?")] += 1
    res = {}
    for raw in cnt:
        res[raw] = R.resolve(raw)
    # usage counts per place
    for raw, x in res.items():
        if x["place_id"] and x["place_id"] in R.places:
            R.places[x["place_id"]].n += cnt[raw]
        elif x["place_id"] in R.derived:
            R.derived[x["place_id"]].n += cnt[raw]
    # derived places from the old gazetteer (id g_*)
    for raw, x in res.items():
        if x["how"] == "old_gaz":
            o = R.old[norm(raw)]
            R.derived[x["place_id"]] = Place(x["place_id"], o["place"], [], "area", float(o["lat"]), float(o["lon"]), int(float(o["acc_m"] or 3000)), "existing", f"prototype gazetteer ({o['method']}): {o['note']}")
            R.derived[x["place_id"]].n = cnt[raw]
    # ---- write places.csv
    allp = list(R.places.values()) + list(R.derived.values())
    with open(os.path.join(HERE, "places.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "name", "alt", "kind", "lat", "lon", "acc_m", "method", "src", "n_refs"])
        for p in sorted(allp, key=lambda p: (-p.n, p.name)):
            w.writerow([p.id, p.name, "|".join(dict.fromkeys(p.alt)), p.kind, f"{p.lat:.5f}", f"{p.lon:.5f}", p.acc, p.method, p.src, p.n])
    # ---- write place_map.csv
    with open(os.path.join(HERE, "place_map.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["raw", "n", "place_id", "relation", "km", "lat", "lon", "acc_m", "confidence", "resolver", "note"])
        for raw in sorted(res, key=lambda s: (-cnt[s], s)):
            x = res[raw]
            conf = x["conf"]
            w.writerow([raw, cnt[raw], x["place_id"], x["relation"], x["km"], x["lat"], x["lon"], x["acc_m"], conf, x["how"],
                        ("unresolved: " if conf == "unresolved" else "") + x["note"] if conf == "unresolved" else x["note"]])
    # ---- report numbers
    import report  # noqa: E402  (map/campaign/report.py)
    report.write(HERE, recs, bad, files, R, res, cnt, srcs, place_strings)
    print(len(recs), "records,", bad, "bad lines;", len(cnt), "raw strings;", sum(1 for x in res.values() if x["conf"] != "unresolved"), "resolved;", len(allp), "places", file=sys.stderr)


if __name__ == "__main__":
    main()
