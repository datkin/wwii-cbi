"""NORMALISER (not a resolver): the project resolver is units/resolve.py + units/aliases.csv.

Rule-based Japanese / map-shorthand unit and place tagging (method 'ja_rule'); no LLM.

tag_units(text, ids) -> [(kind, id, surface, conf, method, start)] on text already passed through kanji_fold.fold (offsets kept).
Normalises a mention to (branch, number[, sub]) and maps it to a units.csv id with the tables below (checked against `ids` = the
units.csv ids, so a table entry for a unit that is not in units.csv is silently dropped). Bare 第N大隊/中隊 inherit the nearest explicit
regiment in the same passage (conf 'l'). conf: h formulaic full name; m abbreviation / commander-named detachment; l inherited / ambiguous.
Unit-like strings that did not map are collected by `collect_unmatched` (search/reports/ja_unmatched_units.csv).
"""
import re

NUM = r"[0-9〇一二三四五六七八九十百]+"
_KV = {"〇": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def kint(s):
    """'25' / '二十五' / '百十四' / '一〇二' -> int."""
    if s.isdigit():
        return int(s)
    if not any(c in s for c in "十百"):
        return int("".join(str(_KV[c]) for c in s))
    tot, cur = 0, 0
    for c in s:
        if c == "百":
            tot += (cur or 1) * 100
            cur = 0
        elif c == "十":
            tot += (cur or 1) * 10
            cur = 0
        else:
            cur = _KV[c]
    return tot + cur


# (branch, number) -> unit id.  Numbers of 'G' = Imperial Guards (近衛) series.
T = {}


def _add(branch, nums, fmt):
    for n in nums:
        T[(branch, n)] = fmt.format(n=n)


for b, nums, f in [
    ("DIV", [5, 18, 55, 56, 38, 33], "J_{n}DIV"), ("ARMY", [25, 15, 16], "J_{n}ARMY"),
    ("INF", [11, 41, 42, 21, 114, 56, 55, 143, 124], "J_{n}INF"), ("BDE", [9, 21, 23, 35], "J_{n}BDE"),
    ("GINF", [3, 4, 5], "J_{n}GDS"), ("TK", [1, 2, 6, 14], "J_{n}TK"), ("TKGP", [3], "J_{n}TKGP"),
    ("FA", [5], "J_{n}FA"), ("MTNART", [18], "J_{n}MTNART"), ("IMTNART", [3], "J_{n}MTNART"),
    ("HFA", [3, 18, 21], "J_{n}HFA"), ("ENG", [5, 12], "J_{n}ENG"), ("INDENG", [4, 14, 15, 20, 23, 26], "J_{n}ENG"),
    ("RECON", [5], "J_{n}RECON"), ("CAV", [21, 15], "J_{n}CAV"), ("TRANS", [5, 12], "J_{n}TRANS"),
    ("RLY", [5, 9], "J_{n}RLY"), ("AIR", [3], "J_{n}AIR"),
]:
    _add(b, nums, f)
T[("DIV", "G")] = "J_IGD"
T[("ENG", 5)] = "J_5ENGR"   # 工兵第五連隊 = 5 Div engineers (J_5ENGR); 独立工兵 is INDENG
T[("RECON", 18)] = "J_18RECON"
T[("RECON", "G")] = "J_GDSRECON"
T[("FA", "G")] = "J_GDSART"
T[("ENG", "G")] = "J_GDSENG"
T[("TRANS", "G")] = "J_GDSTRANS"
T[("IMORTAR", 14)] = "J_14HVYMORT"
T[("INDENG_COY", 5)] = "J_5INDENG"
T[("ATKBN", 1)] = "J_1ATKBN"
T[("BALLOON", 1)] = "J_BALLOON1"
T[("AIRBDE", 1)] = "J_1AIRBDE"
T[("SIG", 25)] = "J_25SIG"
BATT = {("GINF", 4, 1): "J_I_4GDS", ("GINF", 4, 2): "J_II_4GDS", ("GINF", 4, 3): "J_III_4GDS",
        ("INF", 11, 3): "J_III_11", ("INF", 114, 3): "J_III_114"}
ANY = {"AD": "J_ARMYAD", "SIGU": "J_25SIG", "ARMYHQ": "J_ARMYHQ", "ATKCOY": "J_ATKCOY", "FTRANS": "J_5FTRANS", "MORTAR": "J_MORTAR", "BRIDGE": "J_BRIDGE", "LOC": "J_LOCTPS", "RLYUNIT": "J_2RLY"}

# detachments named after commanders (folded kanji); ids from units.csv names / aliases.csv (ANDO Det = 42 Inf, KAWAMURA = 9 Bde, ...)
CMDR = {"安藤": "J_42INF", "河村": "J_9BDE", "向田": "J_MUKAIDE", "佐伯": "J_SAEKI", "市川": "J_III_11", "渡辺": "J_11INF", "杉浦": "J_SUGIURA",
        "国司": "J_4GDS", "吉田": "J_III_4GDS", "岩畔": "J_5GDS", "正木": "J_MASAKI", "佗美": "J_56INF", "侘美": "J_23BDE", "木庭": "J_55INF",
        "西村": "J_IGD", "松井": "J_5DIV", "山下": "J_25ARMY"}
COMMONWEALTH = {("DIV", "英", 11): "C_11DIV", ("DIV", "英", 9): "C_9DIV", ("DIV", "英", 18): "C_18DIV", ("DIV", "豪", 8): "C_8AUSDIV",
                ("BDE", "豪", 22): "C_22AUSBDE", ("BDE", "豪", 27): "C_27AUSBDE", ("BDE", "英", 6): "C_6BDE", ("BDE", "英", 8): "C_8BDE",
                ("BDE", "英", 12): "C_12BDE", ("BDE", "英", 15): "C_15BDE", ("BDE", "英", 28): "C_28BDE", ("BDE", "英", 44): "C_44BDE",
                ("BDE", "英", 45): "C_45BDE", ("BDE", "英", 53): "C_53BDE", ("BDE", "英", 54): "C_54BDE"}

# ---- Japanese formulaic names (folded text). (regex, branch, kind) ; kind 'r' regiment-like, handled uniformly
_N = r"第(" + NUM + r")(?:[・]第?" + NUM + r")*"
JA = [
    (r"近衛歩兵" + _N + r"(?:連隊)", "GINF"), (r"歩兵" + _N + r"連隊", "INF"), (r"歩兵" + _N + r"旅団", "BDE"),
    (r"近衛師団", ("DIV", "G")), (r"近衛" + _N + r"連隊", "GINF"), (r"(?<![一-龥])" + _N + r"師団", "DIV"),
    (r"戦車" + _N + r"連隊", "TK"), (r"戦車" + _N + r"団|" + _N + r"戦車団", "TKGP"),
    (r"近衛野砲兵連隊|近衛砲兵連隊", ("FA", "G")), (r"野砲兵" + _N + r"連隊", "FA"),
    (r"独立山砲兵" + _N + r"連隊", "IMTNART"), (r"山砲兵" + _N + r"連隊", "MTNART"), (r"野戦重砲兵" + _N + r"(?:連隊|大隊)", "HFA"),
    (r"独立臼砲" + _N + r"大隊", "IMORTAR"), (r"臼砲" + _N + r"大隊", "MORTAR"),
    (r"近衛工兵連隊", ("ENG", "G")), (r"独立工兵" + _N + r"連隊", "INDENG"), (r"独立工兵" + _N + r"中隊", "INDENG_COY"), (r"工兵" + _N + r"連隊", "ENG"),
    (r"近衛捜索連隊", ("RECON", "G")), (r"捜索" + _N + r"連隊", "RECON"), (r"騎兵" + _N + r"連隊", "CAV"),
    (r"近衛輜重兵連隊", ("TRANS", "G")), (r"輜重兵" + _N + r"連隊", "TRANS"), (r"鉄道" + _N + r"連隊", "RLY"),
    (r"独立速射砲" + _N + r"大隊", "ATKBN"), (r"独立速射砲" + _N + r"中隊", "ATKCOY"), (r"(?:独立)?(?:野戦)?高射砲" + _N + r"(?:連隊|大隊|中隊)|独立野戦高射砲" + _N + r"中隊|" + _N + r"野戦防空隊|野戦高射砲" + _N + r"大隊", "AD"),
    (r"迫撃" + _N + r"大隊", "MORTAR"),
    (r"電信" + _N + r"連隊|独立(?:有線|無線)" + _N + r"(?:中隊|小隊)|" + _N + r"固定無線隊", "SIGU"),
    (r"第?(?:" + NUM + r")?停車場司令部|鉄道材料廠|特設鉄道隊", "RLYUNIT"),
    (r"独立輜重兵" + _N + r"中隊|" + _N + r"野戦(?:道路|測量|建築|郵便|勤務|防疫給水|輸送)[隊部]|患者輸送" + _N + r"小隊|" + _N + r"患者輸送隊|手押軽便鉄道隊", "LOC"),
    (_N + r"軍司令部", "ARMYHQ"), (_N + r"軍鉄道隊", "RLYUNIT"), (_N + r"軍直属兵站部隊", "LOC"),
    (r"(?:独立)?自動車" + _N + r"(?:大隊|中隊)", "FTRANS"),
    (r"第(?:" + NUM + r")鉄道(?:監部|隊)", "RLYUNIT"), (r"(?:渡河|架橋)材料" + _N + r"中隊|" + _N + r"(?:渡河|架橋)材料中隊", "BRIDGE"),
    (r"(?:兵站|陸上勤務|建築勤務|野戦病馬廠|野戦勤務|馬防疫|野戦作井)[^。、\s]{0,12}?" + r"中隊|" + _N + r"兵站[^。、\s]{0,6}", "LOC"),
    (_N + r"飛行団", "AIR"), (r"気球" + _N + r"中隊", "BALLOON"), (_N + r"軍通信隊", "SIG"), (_N + r"軍(?!隊|属|医|司令部|鉄道|直属|通信)", "ARMY"),
    (r"南方軍", ("ARMY", "S")),
]
JA = [(re.compile(r), b) for r, b in JA]
BARE = re.compile(r"(?:(?<![一-龥ァ-ヶ])|(?<=連隊))第(" + NUM + r")(大隊|中隊)")
CMDR_RX = re.compile("(" + "|".join(CMDR) + r")(支隊|部隊|挺進隊|大隊|挺進|主力|隊)(?!長)|(" + "|".join(CMDR) + r")(?=（[一二三四五六]大）)")
CW_RX = re.compile(r"(印度|英印軍|英印|英軍|英|濠洲軍|豪洲軍|豪洲|濠洲|豪軍)第(" + NUM + r")(師団|旅団)")
AUS_RX = re.compile(r"濠洲軍|豪洲軍|濠軍|豪軍")
# ---- shorthand on maps and in English glosses
SH = [  # (regex, resolver(match) -> (id|None, conf))
    (re.compile(r"(?<![A-Za-z0-9/])(II|III|Ⅱ|Ⅲ|I|Ⅰ|[123])/(\d{1,3})\s?(Inf|Gds|Gi|i)(?![A-Za-z0-9])"), "bn"),
    (re.compile(r"(?<![A-Za-z0-9/])(\d{1,3})\s?(Inf|Gds|Gi|i)(?![A-Za-z0-9/])"), "reg"),
    (re.compile(r"(?<![A-Za-z0-9/])(\d{1,2})\s?(Div|D)(主力|(?![A-Za-z0-9]))"), "div"),
    (re.compile(r"(?<![A-Za-z0-9/])(\d{1,2})\s?iB(?![A-Za-z0-9])"), "bde"),
    (re.compile(r"(?<![A-Za-z0-9/])GD(?![a-z])|近師|(?<![A-Za-z])Gds Div(?![a-z])|(?<![A-Za-z])Guards Div(?![a-z])"), "gd"),
    (re.compile(r"(?<![A-Za-z0-9/])(\d{1,2})\s?TK(?![A-Za-z0-9])"), "tk"),
]
ROMAN = {"I": 1, "Ⅰ": 1, "II": 2, "Ⅱ": 2, "III": 3, "Ⅲ": 3, "1": 1, "2": 2, "3": 3}


JCUE = re.compile(r"Japanese|\bJap\b|\bIJA\b|Guards|Nishimura|Yamashita|Ando\b|Kawamura|landing|Singora|Patani|\bJ\b|日本|我", re.I)
CCUE = re.compile(r"British|\bBrit\b|Indian|Australian|\bAIF\b|Commonwealth|\bCW\b|enemy|英|濠|豪|敵|Percival|Heath|Bennett")


class Mapper:
    def __init__(self, ids, resolver=None):
        self.ids = set(ids)
        self.R = resolver              # units.resolve.Resolver; None = table only (validation)
        self.proposals = {}            # (alias, unit_id) -> [count, evidence]
        self.ambig = []                # (surface, candidate ids, evidence)
        self.src = self.d = self.ref = None
        self.names = {}

    def confirm(self, i, surf, conf, cands):
        """Ask the project Resolver for the canonical alias strings in `cands` (side J/C taken from the id); accept the first whose ids
        contain i -> method ja_rule with the alias confidence. Otherwise keep the table id as method ja_rule_prop (alias proposed)."""
        side = i[0]
        if self.R is not None:
            for c in cands:
                res = self.R.name(c, self.src, None, side, self.d)
                if i in res.ids:
                    return "ja_rule", res.conf or conf
            k = (cands[0] if cands else surf, i)
            e = self.proposals.setdefault(k, [0, f"{self.ref or ''}: {surf}"])
            e[0] += 1
            return "ja_rule_prop", "l"
        return "ja_rule", conf

    def lookup(self, key):
        i = T.get(key) or ANY.get(key[0])
        return i if i in self.ids else None

    def tag(self, t):
        out, taken = [], []

        def add(i, surf, conf, start, meth="ja_rule", cands=None):
            if i in self.ids:
                if meth == "ja_rule":
                    meth, conf = self.confirm(i, surf, conf, cands if cands is not None else self.canon(i))
                out.append(("unit", i, surf, conf, meth, start))

        last_reg = None   # (start, branch, number, id) of the nearest explicit regiment
        for rx, b in JA:
            for m in rx.finditer(t):
                if any(s <= m.start() < e for s, e in taken):
                    continue
                if isinstance(b, tuple):
                    key = b
                else:
                    g = [x for x in m.groups() if x]
                    key = (b, kint(g[0])) if g else (b, None)
                i = self.lookup(key) if key[1] is not None else ANY.get(key[0])
                if i and i in self.ids:
                    add(i, m.group(), "h", m.start())
                    taken.append((m.start(), m.end()))
                    if key[0] in ("INF", "GINF"):
                        last_reg = (m.start(), key[0], key[1], i)
        # commonwealth names
        for m in CW_RX.finditer(t):
            if any(s <= m.start() < e for s, e in taken):
                continue
            side = "豪" if m.group(1)[0] in "豪濠" else "英"
            br = "DIV" if m.group(3) == "師団" else "BDE"
            i = COMMONWEALTH.get((br, side, kint(m.group(2))))
            if i:
                add(i, m.group(), "m", m.start())
                taken.append((m.start(), m.end()))
        # commander-named detachments
        for m in CMDR_RX.finditer(t):
            if any(s <= m.start() < e for s, e in taken):
                continue
            add(CMDR[m.group(1) or m.group(3)], m.group(), "m", m.start())
            taken.append((m.start(), m.end()))
        # bare 第N大隊/中隊 -> battalion unit or parent regiment, when an explicit regiment precedes it in the passage
        for m in BARE.finditer(t):
            if any(s <= m.start() < e for s, e in taken):
                continue
            prev = [r for r in self._regs(t, m.start())]
            if not prev:
                continue
            st, br, num, rid = prev[-1]
            if m.start() - st > 400:
                continue
            n = kint(m.group(1))
            bid = BATT.get((br, num, n)) if m.group(2) == "大隊" else None
            add(bid or rid, m.group(), "m" if bid else "l", m.start())
        # shorthand
        for rx, kind in SH:
            for m in rx.finditer(t):
                if any(s <= m.start() < e for s, e in taken):
                    continue
                i, conf = self.short(kind, m, t)
                if isinstance(i, list):   # ambiguous side: tag every candidate, conf l
                    for x in i[1:]:
                        out.append(("unit", x, m.group(), "l", "ja_rule_ambig", m.start()))
                    taken.append((m.start(), m.end()))
                elif i:
                    add(i, m.group(), conf, m.start())
                    taken.append((m.start(), m.end()))
        for m in AUS_RX.finditer(t):
            if not any(s <= m.start() < e for s, e in taken):
                add("C_8AUSDIV", m.group(), "l", m.start())
        return out

    def canon(self, i):
        """Canonical English alias strings for a unit id, using the units.csv name and the 'Nth Infantry Regiment' style."""
        nm = self.names.get(i)
        c = []
        if nm:
            c += [nm, "The " + nm]
        m = re.match(r"J_(\d+)(DIV|INF|BDE)$", i)
        if m:
            n = int(m.group(1))
            o = f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
            w = {"DIV": "Division", "INF": "Infantry Regiment", "BDE": "Infantry Brigade"}[m.group(2)]
            c += [f"Japanese {o} {w}", f"{o} {w}"] + ([f"{o} Regiment"] if m.group(2) == "INF" else [])
        return c

    def _regs(self, t, upto):
        for rx, b in JA[:3]:
            for m in rx.finditer(t, 0, upto):
                if b in ("INF", "GINF"):
                    k = (b, kint(m.group(1)))
                    if T.get(k) in self.ids:
                        yield (m.start(), b, k[1], T[k])
        # keep chronological order
    def short(self, kind, m, t):
        g = m.groups()
        if kind == "bn":
            n = ROMAN[g[0]]
            reg = int(g[1])
            br = "GINF" if g[2] in ("Gds", "Gi") else "INF"
            i = BATT.get((br, reg, n))
            if i:
                return i, "m"
            p = T.get((br, reg))
            return (p, "l") if p else (None, None)
        if kind == "reg":
            br = "GINF" if g[1] in ("Gds", "Gi") else "INF"
            if br == "INF" and g[1] == "i":
                # 41i / 42i / 11i : Japanese regiment shorthand; 'i' alone only for regiment numbers we know
                pass
            p = T.get((br, int(g[0])))
            return (p, "m") if p else (None, None)
        if kind == "div":
            n = int(g[0])
            cands = [x for x in (T.get(("DIV", n)), {18: "C_18DIV", 11: "C_11DIV", 8: "C_8AUSDIV", 9: "C_9DIV"}.get(n)) if x in self.ids]
            if not cands:
                return None, None
            win = t[max(0, m.start() - 100):m.end() + 100]
            j, c = bool(JCUE.search(win) or g[2] == "主力"), bool(CCUE.search(win))
            if j != c:
                side = "J" if j else "C"
                pick = [x for x in cands if x[0] == side]
                return (pick[0], "m") if pick else (None, None)
            self.ambig.append((m.group(), "|".join(cands), f"{self.ref or ''}: {win.strip()[:100]}"))
            return ["AMBIG"] + cands, "l"
        if kind == "bde":
            return {8: "C_8BDE", 22: "C_22AUSBDE", 27: "C_27AUSBDE", 28: "C_28BDE", 44: "C_44BDE", 53: "C_53BDE", 54: "C_54BDE", 55: "C_55BDE"}.get(int(g[0])), "m"
        if kind == "gd":
            return "J_IGD", "m"
        if kind == "tk":
            return T.get(("TK", int(g[0]))), "m"
        return None, None


UNITLIKE = re.compile(r"[一-龥ァ-ヶ]{0,10}(?:第" + NUM + r")?[一-龥ァ-ヶ0-9]{0,6}(?:連隊|師団|旅団|大隊|中隊|飛行団|支隊|部隊|挺進隊|戦隊|兵団|工兵隊|通信隊)")


def unit_like(t):
    """Strings in folded text that look like unit names: [(start, string)]."""
    return [(m.start(), m.group()) for m in UNITLIKE.finditer(t) if len(m.group()) >= 3]


# ------------------------------------------------------------------------------------------------ places
KANA = re.compile(r"[ァ-ヶー・]{3,}")
BRACK = re.compile(r"「([^」\n]{1,20})」")
GLOSS = re.compile(r"「?([ァ-ヶー]{3,})」?\s*(?:=|＝|→|\(|（)\s*([A-Z][A-Za-z'.-]+(?: [A-Z][A-Za-z'.-]+){0,2})")
KANA_STOP = {"ノ", "ニ", "ヲ", "ハ", "ガ", "テ"}


def clean_ja(s):
    return re.sub(r"\[\?\]|[「」]|\s", "", s).strip("・、")


class PlaceMap:
    """Japanese place string -> place id, from tables only: positions.csv place_as_written/place_en, plus 'カナ = English' / 'カナ (English)'
    glosses in sources/jacar/**/*.md|csv; English resolved through places.csv names + alt names and place_map.csv single-place raws.
    Unresolvable pairs go to `proposals` (-> place_proposals.csv)."""

    def __init__(self, root):
        import csv, glob, os
        self.en = {}
        for r in csv.DictReader(open(os.path.join(root, "map/campaign/places.csv"))):
            for n in [r["name"]] + r["alt"].split("|"):
                if n:
                    self.en.setdefault(n.lower(), r["id"])
        self.info = {r["id"]: r for r in csv.DictReader(open(os.path.join(root, "map/campaign/places.csv")))}
        for r in csv.DictReader(open(os.path.join(root, "map/campaign/place_map.csv"))):
            if r["place_id"] and r["place_id"] in self.info and ";" not in r["place_id"]:
                self.en.setdefault(r["raw"].lower(), r["place_id"])
        self.ja, self.proposals = {}, {}
        for f in glob.glob(os.path.join(root, "sources/jacar/*/positions.csv")):
            for r in csv.DictReader(open(f)):
                if r["place_as_written"]:
                    self.add(clean_ja(r["place_as_written"]), r["place_en"], f"{r['item']} {r['ref']} f.{r['frame']}")
        for f in glob.glob(os.path.join(root, "sources/jacar/**/*.md"), recursive=True) + glob.glob(os.path.join(root, "sources/jacar/**/*.csv"), recursive=True):
            for ln, line in enumerate(open(f, errors="replace"), 1):
                for m in GLOSS.finditer(line):
                    self.add(m.group(1), m.group(2), f"{os.path.relpath(f, root)}:{ln}")

    def add(self, ja, en, ev):
        if not ja or not KANA.fullmatch(ja.replace("ー", "ー")):
            ja = ja if ja and KANA.search(ja) and len(ja) <= 12 else None
        if not ja:
            return
        pid = self.en.get(en.strip().lower())
        if pid:
            self.ja.setdefault(ja, pid)
        else:
            self.proposals.setdefault((ja, en.strip()), ev)

    def tag(self, t):
        out = []
        for m in KANA.finditer(t):
            pid = self.ja.get(m.group().strip("・"))
            if pid:
                acc = float(self.info[pid]["acc_m"] or 99999)
                out.append(("place", pid, m.group(), "h" if acc <= 3000 else "m" if acc <= 10000 else "l", "ja_rule", m.start()))
        return out

    def strings(self, t):
        """Candidate place strings in a passage: 「…」 contents and katakana runs >= 3 chars -> [(string)]"""
        return [m.group(1) for m in BRACK.finditer(t)] + [m.group().strip("・") for m in KANA.finditer(t)]
