"""Build the campaign state of the 1941-42 Malaya campaign (8 Dec 1941 - 15 Feb 1942) for the Leaflet viewer.

    python3 map/campaign/build_state.py [extract/runs/sonnet-v0.3-full/*.jsonl] [--seg extract/full/seg]
                                        [--out map/campaign/campaign.json] [--sents map/campaign/sentences.json]

Re-runnable: it reads the extraction records, map/campaign/place_map.csv + places.csv (build_places.py; fallback
gazetteer.csv), units/units.csv + aliases.csv (via units/resolve.py), units/oob_timeline.csv (date-aware parents) and
units/strength_timeline.csv. Nothing under extract/ or units/ is written.

What is stated and what is not (every element carries a 'k' kind and the record / sentence ids it rests on):
  observations  k=stated   pos/mv/eng/dem/ud record puts the unit at a place at a date (and time where given)
                k=order    an ord record (hold/occupy/...) puts it there: INFERRED from the order
                k=rel      the place slot names another unit ("left of 4 Norfolk"): INFERRED, placed at that unit
                k=inferred_enemy  generic 'the enemy' attributed to a formation (units/enemy_attribution.csv): INFERRED
                k=stated / order  also JACAR progress-map points (sources/jacar/*/positions.csv; 'jm' = item, ref, frame, conf;
                                  objective marks are k=order)
                k=secondary_ja    Japanese Wikipedia unit events after Senshi Sosho (sources/jawiki/j_unit_events.csv): SECONDARY
                                  source, not hand-checked against the original; a stated/order observation within 24 h wins
                tq         time quality: clock | clock_jm_shifted (low confidence) | part | none (12:00) | ctx_date
                fl         flags: jump (contradicts the unit's chronology), g_fixed (Kirby OCR day), ...
  fronts        DERIVED per axis: J front = furthest point along the axis any Japanese observation has reached so
                far; C front = most forward Commonwealth position (<= 3 days old) not behind the J front.
                Axes are traced roads where available (Tapah - Labis) and straight segments between towns elsewhere.
  moves         mv records (stated; start = 'fr' or the unit's previous observation) and ord records (dashed)
  sectors       DERIVED per day: hull of the located units that belong to a formation on that day (oob_timeline)
  force         MODELLED: stated strengths (strength_timeline) else establishment, low/high bands
  loc           line of communication: road distance along an axis from its landing point (J) / to Singapore (C)
  modelled      k=carry/sector/parent/advance/landing/centroid: a unit with no observation in the last 3 days is placed at its
                last known / assigned position (see Builder.modelled). Never stated; drawn as a separate layer 'mod'.
JM-54 / JM-107 clock times are taken as Tokyo time (UTC+9) and shifted -1h30 to Malayan time: an ASSUMPTION,
low confidence.
"""
import argparse
import bisect
import csv
import glob
import json
import math
import os
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "units"))
from geo import KL_ANCHORS, PERAK_ANCHORS, Line, MilestoneCount, hav, load_roads, offset  # noqa: E402
from resolve import Resolver  # noqa: E402

AXES_FILE = os.path.join(HERE, "front_axes.json")
T0 = datetime(1941, 12, 8, 0, 0)          # slider start
T1 = datetime(1942, 2, 16, 0, 0)          # slider end (end of 15 Feb)
SEED0 = datetime(1941, 12, 1)             # records from here on seed positions
DAYS = [T0 + timedelta(days=i) for i in range((T1 - T0).days)]
JACAR_CONFLICT_KM = 10                    # km: JACAR map point vs another position of the unit on the same day
MAX_ACC = 10000                           # metres: places vaguer than this are not used as positions
FRONT_ACC = 5000                          # metres: places vaguer than this do not set fronts
STALE = timedelta(days=3)
AXIS_DIST = 15000                         # metres: an observation belongs to an axis within this distance
WINDOW = 40000                            # metres either side of the contact point for local force ratio
JM_SHIFT = timedelta(hours=-1, minutes=-30)
MAX_ARROW = {"stated": 250000, "from_prev": 60000, "order": 40000}
UNDATED_GAP = 12                          # sentences: undated record inherits a preceding date this close
JUMP_KM_DAY = 80.0                        # chronology check: a unit cannot move further than this per day
ORD_REACH = 40000
POS_ACTS = {"hold", "occupy", "relieve", "block", "delay", "rest", "deny", "form"}
ARROW_ACTS = {"move", "withdraw", "pursue", "relieve", "reinforce", "follow"}
COMBAT_TYPES = {"inf", "recce", "mixed"}
COMBAT_ECH = {"bn", "regt", "det", "force", "coy"}
EST_LO = 0.6
FIX_BAND = 0.15
DEFAULT_EST = {("C", "bn"): 700, ("J", "bn"): 850, ("C", "coy"): 120, ("J", "coy"): 150, ("C", "regt"): 1500,
               ("J", "regt"): 2600, ("C", "det"): 400, ("J", "det"): 800, ("C", "force"): 600, ("J", "force"): 800}
SECT_ECH = {"corps": 1, "div": 2, "fortress": 2, "grp": 3, "group": 3, "force": 3, "bde": 3}
SECT_STALE = timedelta(hours=36)         # sectors use only positions this fresh
SECT_TRIM = 40000                         # metres: members further than this from the median position are left out of the hull
SECT_MAXSPAN = 90000                      # metres: a hull wider than this is not a coherent sector and is not drawn
POSITION_TYPES = {"pos", "mv", "eng", "dem", "ud", "ord"}
FRONT_EXCL_TYPES = {"air", "naval", "svc", "coast", "med", "sigs", "sig"}
FRONT_EXCL_ECH = {"command", "army", "army_group", "fortress", "hq"}
J_KM_DAY = 45.0                           # fastest plausible advance of the Japanese front (km/day)
C_NEAR = 150000                           # the C front must lie within this distance ahead of the J front
ENTRY = {"trunk": 130000, "kroh": 150000, "kelantan": 40000, "pahang": 40000, "east_coast": 40000, "coast": 60000,
         "kluang": 60000, "singapore": 10 ** 9}


# ---- modelled "last known / assigned position" layer
MOD_CAP = 10                              # days a carry-forward / advance / parent anchor lasts
MOD_PARENT_KM = 30000                     # metres: the unit's parent has moved this far since the unit's last position -> re-anchor
MOD_J_KMDAY = 12000                       # metres/day: Japanese advance along an axis between observations (never ahead of the J front)
MOD_SECT_FROM = datetime(1942, 2, 1)      # ASSUMED effective date of the Singapore island area plan (the despatch passages are undated)
MOD_SECT_CAP = 15                         # days an area assignment lasts without a newer observation
MOD_NOOBS_ECH = {"div", "bde", "fortress", "regt", "force", "corps", "grp", "group", "det"}   # may be drawn with no observation of their own
MOD_FORM_ECH = {"bde": 1, "force": 1, "grp": 1, "group": 1, "fortress": 2, "div": 2, "corps": 3}
AXN_SHORT = {"trunk": "trunk road", "kroh": "Kroh road", "kelantan": "Kelantan", "pahang": "Pahang", "east_coast": "east coast", "coast": "west coast road", "kluang": "Kluang", "singapore": "Singapore"}
MOD_TYPES = {"inf", "recce", "mixed", "armour", "mg", "hq", "vol", "cav"}   # combat arms and formation HQs only (no arty, AA, coast, eng, services)
MOD_SKIP_ECH_LOW = {"coy", "bty", "sqn", "troop"}
ISLAND_FROM = datetime(1942, 2, 1)        # all Commonwealth troops were on Singapore island from 1 Feb (withdrawal over the Causeway 31 Jan)
CAUSEWAY_LAT = 1.465
ISLAND_RATIO_FROM = datetime(1942, 2, 9)  # first 18:00 with Japanese ashore (landings night 8/9 Feb): island force ratio counted by area
def on_island(ll):
    return 1.20 < ll[0] < CAUSEWAY_LAT and 103.60 < ll[1] < 104.10
MOD_SKIP_ECH = {"army", "army_group", "command", "fleet"}
# Singapore island areas, transcribed from Percival's despatch (perc:3105-3125), Wigmore ch.14 (wig14:248-256) and Prasad
# (prasad:5857-5878). Area boundaries: Northern = Changi (excl.) to the pipe-line (excl.); Western = pipe-line (incl.) to the
# Sungei Jurong (excl.); Southern = Sungei Jurong (incl.) to Changi (incl.). "right/centre/left" wording and the place chosen
# for each (places.csv id) are this build's reading; accuracy is the size of the area. unit, place id, acc_m, area, sentences.
SECT_ASSIGN = [
    ("C_18DIV", "seletar", 5000, "Northern Area (right)", ["prasad:5860", "prasad:5863", "wig14:248"]),
    ("C_54BDE", "seletar", 4000, "Northern Area (right)", ["prasad:5860", "prasad:5863"]),
    ("C_11DIV", "sembawang", 5000, "Northern Area (left)", ["prasad:5860", "prasad:5864", "wig14:248"]),
    ("C_15BDE", "naval_base", 4000, "Northern Area (11 Div right)", ["prasad:5864", "prasad:5866"]),
    ("C_8BDE", "nee_soon", 3500, "Northern Area (11 Div centre)", ["prasad:5864", "prasad:5866"]),
    ("C_28BDE", "woodlands", 3500, "Northern Area (11 Div left)", ["prasad:5864", "prasad:5866"]),
    ("C_8AUSDIV", "tengah", 6000, "Western Area", ["prasad:5868", "wig14:250"]),
    ("C_27AUSBDE", "sungei_kranji", 4000, "Western Area (right)", ["prasad:5868", "prasad:5871"]),
    ("C_22AUSBDE", "sarimbun", 4000, "Western Area (centre)", ["prasad:5868", "prasad:5871"]),
    ("C_44BDE", "jurong", 4000, "Western Area (left)", ["prasad:5868", "prasad:5871", "perc:3111", "perc:3113"]),
    ("C_SINGFORT", "singapore", 6000, "Southern Area", ["prasad:5873", "wig14:252", "perc:3108"]),
    ("C_1MALAYABDE", "pasir_panjang", 3500, "Southern Area (right)", ["prasad:5873", "prasad:5877"]),
    ("C_2MALAYABDE", "pengerang", 5000, "Southern Area (left)", ["prasad:5873", "prasad:5877"]),
    ("C_SSVF", "singapore", 3000, "Southern Area (Singapore Town)", ["prasad:5873", "prasad:5877"]),
    ("C_COASTDEF", "keppel_harbour", 3000, "Southern Area (fixed defences)", ["perc:3108", "perc:3110"]),
    ("C_JINDISF", "pengerang", 5000, "Southern Area (Pengerang)", ["perc:3123"]),
    ("C_2_17DOG", "pulau_tekong", 3000, "Southern Area (Tekong)", ["perc:3124"]),
    ("C_12BDE", "tanglin", 3500, "Command Reserve", ["perc:3114", "prasad:5878", "wig14:256"]),
]

# Units that no longer existed as such on the island in February (lost in Johore, amalgamated, or mainland volunteer
# columns) and so are not given the area-centroid placement; the area table is otherwise a fallback only for units with
# no island_dispositions.csv row (see load_dispositions).
JOHORE_FORCES = {"C_WESTFORCE", "C_EASTFORCE", "C_BATUPAHAT", "C_MUARFORCE", "C_ENDAUF"}   # dissolved on the withdrawal to the island (31 Jan)
SECT_SKIP = {"C_WESTFORCE", "C_EASTFORCE", "C_BATUPAHAT", "C_MUARFORCE", "C_ENDAUF", "C_LAYCOL", "C_KROHCOL", "C_BANCOL", "C_22BDE", "C_6BDE", "C_2ESURREY", "C_3SEL", "C_3NS", "C_ANDERSON"}

PART = [
    (r"early hours|very early in the morning|before dawn", 4, 0), (r"first light|dawn|daybreak", 6, 30),
    (r"early morning", 6, 0), (r"late afternoon", 17, 0), (r"afternoon", 15, 0), (r"noon|midday", 12, 0),
    (r"morning", 9, 0), (r"dusk|evening|nightfall", 18, 30), (r"midnight", 23, 59), (r"night", 22, 0),
]

# Qualitative strength statements are no longer hard-coded: strength_timeline.csv (units/) carries them.
TOWNS = [("Sadao", 6.64, 100.42), ("Jitra", 6.264, 100.425), ("Alor Star", 6.118, 100.369), ("Gurun", 5.820, 100.477),
         ("Sungei Patani", 5.65, 100.50), ("Butterworth", 5.394, 100.366), ("Taiping", 4.85, 100.74),
         ("Kuala Kangsar", 4.767, 100.933), ("Ipoh", 4.597, 101.09), ("Kampar", 4.313, 101.153), ("Tapah", 4.197, 101.262),
         ("Sungkai", 3.995, 101.311), ("Trolak", 3.8918, 101.3781), ("Kg Slim", 3.8319, 101.4097),
         ("Slim River Bridge", 3.8508, 101.4800), ("Tanjong Malim", 3.686, 101.520), ("Kuala Kubu Road", 3.567, 101.635),
         ("Serendah", 3.373, 101.610), ("Rawang", 3.322, 101.577), ("Kuala Lumpur", 3.1478, 101.6953),
         ("Kajang", 2.993, 101.789), ("Seremban", 2.733, 101.945), ("Tampin", 2.478, 102.235),
         ("Gemencheh", 2.536, 102.403), ("Gemas", 2.580, 102.600), ("Batu Anam", 2.580, 102.706),
         ("Segamat", 2.5084, 102.8124), ("Labis", 2.393, 103.036), ("Yong Peng", 2.01, 103.06),
         ("Ayer Hitam", 1.917, 103.192), ("Kulai", 1.667, 103.60), ("Johore Bahru", 1.46, 103.76),
         ("Bukit Timah", 1.329, 103.802), ("Singapore", 1.29, 103.85), ("Kuala Selangor", 3.340, 101.252),
         ("Kapar", 3.137, 101.360), ("Klang", 3.044, 101.446), ("Morib", 2.753, 101.443), ("Port Dickson", 2.522, 101.796),
         ("Malacca", 2.196, 102.248), ("Muar", 2.045, 102.568), ("Batu Pahat", 1.832, 102.945), ("Pontian", 1.487, 103.389),
         ("Kuantan", 3.810, 103.330), ("Temerloh", 3.450, 102.420), ("Bentong", 3.520, 101.910), ("Maran", 3.583, 102.767),
         ("Pekan", 3.5, 103.417), ("Endau", 2.65, 103.62), ("Mersing", 2.43, 103.84), ("Jemaluang", 2.283, 103.867),
         ("Kluang", 2.03, 103.32), ("Kota Bharu", 6.13, 102.24), ("Tanah Merah", 5.81, 102.15), ("Kuala Krai", 5.533, 102.2),
         ("Gua Musang", 4.88, 101.97), ("Kuala Lipis", 4.184, 102.054), ("Jerantut", 3.94, 102.36), ("Patani", 6.87, 101.25),
         ("Yala", 6.54, 101.28), ("Betong", 5.773, 101.071), ("Kroh", 5.712, 100.993), ("Grik", 5.417, 101.133),
         ("Lenggong", 5.068, 100.972), ("Kranji", 1.4228, 103.7504), ("Tengah", 1.3875, 103.708), ("Jurong", 1.349, 103.719),
         ("Batang Berjuntai", 3.365, 101.410), ("Batu Arang", 3.324, 101.465), ("Kuang", 3.262, 101.553),
         ("Rengam", 1.88, 103.39), ("Paloh", 2.2, 103.22), ("Bakri", 2.013, 102.68), ("Parit Sulong", 1.97, 102.87)]

AX_TRUNK_N = [(7.20, 100.60), (6.64, 100.42), (6.51, 100.42), (6.264, 100.425), (6.118, 100.369), (5.820, 100.477),
              (5.65, 100.50), (5.394, 100.366), (5.17, 100.479), (5.12, 100.49), (5.01, 100.53), (4.85, 100.74),
              (4.767, 100.933), (4.597, 101.09), (4.313, 101.153)]          # then the traced road from Tapah
AX_TRUNK_S = [(2.01, 103.06), (1.917, 103.192), (1.667, 103.60), (1.53, 103.66), (1.46, 103.76), (1.436, 103.787),
              (1.329, 103.802), (1.29, 103.85)]                              # after Labis
AXES_DEF = {   # name, waypoints (None = built from the traced road), direction of the Japanese advance, from-date, loc mode
    "trunk": ("West-coast trunk road and railway: Sadao - Jitra - Gurun - Ipoh - Slim River - Kuala Lumpur - Gemas - Labis - "
              "Johore Bahru - Singapore (Tapah-Labis traced on the HIND tiles; rest straight segments between towns)", None),
    "kroh": ("Patani - Kroh - Grik - Lenggong - Kuala Kangsar (Kroh road, straight segments)",
             [(6.87, 101.25), (6.54, 101.28), (5.773, 101.071), (5.712, 100.993), (5.417, 101.133), (5.068, 100.972),
              (4.767, 100.933)]),
    "kelantan": ("Kota Bharu - Tanah Merah - Kuala Krai - Gua Musang - Kuala Lipis - Jerantut - Temerloh (straight segments)",
                 [(6.13, 102.24), (5.81, 102.15), (5.533, 102.2), (4.88, 101.97), (4.184, 102.054), (3.94, 102.36),
                  (3.45, 102.42)]),
    "pahang": ("Kuantan - Maran - Temerloh - Bentong (straight segments)",
               [(3.81, 103.33), (3.583, 102.767), (3.45, 102.42), (3.52, 101.91)]),
    "east_coast": ("Kuantan - Pekan - Endau - Mersing - Jemaluang - Kluang (straight segments)",
                   [(3.81, 103.33), (3.5, 103.417), (2.65, 103.62), (2.43, 103.84), (2.283, 103.867), (2.03, 103.32)]),
    "coast": ("West coast road: Kuala Selangor - Klang - Port Dickson - Malacca - Muar - Batu Pahat - Pontian - Johore Bahru "
              "(straight segments)", [(3.340, 101.252), (3.219, 101.329), (3.137, 101.360), (3.044, 101.446), (2.820, 101.500),
                                      (2.753, 101.443), (2.690, 101.745), (2.522, 101.796), (2.196, 102.248), (2.045, 102.568),
                                      (2.013, 102.680), (1.97, 102.87), (1.832, 102.945), (1.748, 103.071), (1.487, 103.389),
                                      (1.53, 103.66), (1.46, 103.76)]),
    "kluang": ("Labis - Paloh - Kluang - Rengam - Kulai (Johore railway and road, straight segments)",
               [(2.393, 103.036), (2.20, 103.22), (2.03, 103.32), (1.88, 103.39), (1.667, 103.60)]),
    "singapore": ("Singapore Island: Tanjong Murai - Bulim - Bukit Timah - Singapore (straight segments)",
                  [(1.42, 103.64), (1.40, 103.69), (1.36, 103.74), (1.329, 103.802), (1.31, 103.83), (1.29, 103.85)]),
}


def is_candidate(r):
    """Records that could place a unit: position-bearing types (ud only with a loc, ord only with a placing/moving act)."""
    return r["r"] in POSITION_TYPES and not (r["r"] == "ud" and not r.get("loc")) \
        and not (r["r"] == "ord" and r.get("act") not in POS_ACTS | ARROW_ACTS)


# ----------------------------------------------------------------------------------------------------------- inputs
def load_records(files):
    recs = []
    for f in files:
        for i, ln in enumerate(open(f)):
            if ln.strip():
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                r["_id"] = f"{os.path.basename(f)}:{i + 1}"
                recs.append(r)
    return recs


def load_inferred(path=os.path.join(ROOT, "units", "enemy_attribution.csv")):
    """units/enemy_attribution.py output: (rid, role, surface) -> row, attributed rows only."""
    if not os.path.exists(path):
        return {}
    return {(r["rid"], r["role"], r["surface"]): r for r in csv.DictReader(open(path)) if r["inferred_unit_id"]}


# ------------------------------------------------------------------- secondary source: Japanese Wikipedia (k=secondary_ja)
JAWIKI = os.path.join(ROOT, "sources", "jawiki", "j_unit_events.csv")
JAWIKI_LABEL = "Japanese Wikipedia, after Senshi S\u014dsho"
JAWIKI_UNIT = {"J_KAWAMURA": "J_9BDE", "J_KAWAGUCHI": "J_35BDE"}   # article names for the detachment -> its HQ in units.csv
JAWIKI_BBOX = (1.1, 10.7, 99.0, 104.6)        # Malaya, Singapore and southern Thailand (Chumphon - Singapore)
# Hand decisions for place strings the generic cleaner cannot settle: (unit, date, place_en) or place_en -> (use, reason).
# use = a single place string (the endpoint justified by the event) or None (skip, with the reason logged).
JAWIKI_PLACE = {
    ("J_6TK", "1942-01-07", "Trolak, Slim River"): ("Trolak", "attack from Trolak (08:10) to Slim (11:00): the start of the attack"),
    ("J_6TK", "1942-01-06/1942-01-07", "Trolak, Slim River, Slim"): (None, "duplicate of the 7 Jan Trolak-Slim row, less precise (night 6/7, conf m)"),
    ("J_56INF", "1941-12-22", "Kuala Krai to Kuantan"): (None, "multi-place range: the move only began that day; Kuantan was reached 31 Dec"),
    ("J_55INF", "1942-01-08", "Kuantan to Mersing"): (None, "multi-place range: ordered toward Mersing (an order, not a position)"),
    ("J_5DIV", "1941-12-08", "Singora, Patani"): (None, "two simultaneous landing places; 41st/42nd rows give each"),
    ("J_42INF", "1941-12-08", "Patani, Tepha"): (None, "two simultaneous landing places (Tepha not in the gazetteer)"),
    ("J_42INF", "1941-12-08", "Patani and Tepha airfields"): (None, "two places (Tepha not in the gazetteer)"),
    ("J_5DIV", "1941-12-11/1942-01-06", "Jitra, Kampar, Slim River"): (None, "multi-place summary over four weeks (conf l)"),
    ("J_5GDS", "1942-01-18", "Muar - Parit Sulong - Yong Peng road"): (None, "multi-place route: sent along the road, endpoint not reached that day"),
    ("J_4GDS", "1942-01-18", "Muar - Parit Sulong - Batu Pahat road"): (None, "multi-place route: sent along the road, endpoint not reached that day"),
    ("J_5DIV", "1942-02-08", "Johore Strait / NW Singapore Island (Sarimbun)"): ("Sarimbun", "crossing: the landing area named in the row (Sarimbun)"),
    "Selangor (Kuala Selangor)": ("Kuala Selangor", "the state name stands for the town given in brackets"),
    "\"Sungei Siput\" (as printed; near Kampar R.)": (None, "place as printed (Sungei Siput, 50 km N of Kampar) contradicts the stated location"),
    "Thailand (overland) / Bangkok (III Bn by sea)": (None, "outside Malaya / southern Thailand (Bangkok)"),
    "Thailand to Malaya": (None, "multi-place range, country level"),
    "Thai-Malaya border": (None, "frontier line, not a point"),
    "(planned Kuantan landing)": (None, "planned, not carried out: no position"),
    "(Singapore attack OOB)": (None, "order of battle, no place"),
    "Johore Strait": (None, "water line, not a point (too vague)"),
    "south Johore (vs Singapore Island)": (None, "region, not a point (too vague)"),
}


def jawiki_cat(why):
    """skip reason -> category for the coverage counts"""
    for k, c in (("outside Malaya", "outside the theatre"), ("outside the map window", "outside the map window"), ("duplicate", "duplicate row"),
                 ("multi-place", "multi-place / range"), ("simultaneous", "multi-place / range"), ("two places", "multi-place / range"),
                 ("not identified", "place unidentified"), ("contradicts", "place unidentified"), ("too vague", "place too vague"),
                 ("not a point", "place too vague"), ("unit not in", "unit not in units.csv"), ("date range", "date range, event not landed/attacked/captured/advanced_to"),
                 ("month only", "no day (month only)"), ("no place", "no place"), ("planned", "no place")):
        if k in why:
            return c
    return "other"


def jawiki_clean(s):
    """Strip quotes, '(as printed ...)' notes and other bracketed notes; keep the bare place name."""
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"\((?:as printed|probably|identification|unidentified)[^)]*\)", "", s)
    s = re.sub(r"\([^)]*\)", "", s)
    s = s.replace('"', "").replace("'", "")
    return re.sub(r"\s+", " ", s).strip(" ,;")


def jawiki_time(r):
    """-> (datetime or None, tq, note). Date only -> 12:00 (as other untimed records); 'night of <that day>' in the detail -> 22:00
    (the default for 'night'). Clock times in the detail are not used (Senshi Sosho keeps Tokyo time; unconverted). A range uses its start for landed / attacked, its end for captured / advanced_to; other events with a range are skipped."""
    d, ev = r["date"].strip(), r["event"]
    if re.fullmatch(r"\d{4}-\d{2}", d) or not d:
        return None, "", "month only, no day"
    if "/" in d:
        a, b = d.split("/", 1)
        if ev in ("landed", "attacked"):
            d, note = a, "date range: start used (" + ev + ")"
        elif ev in ("captured", "advanced_to"):
            d, note = b, "date range: end used (" + ev + ")"
        else:
            return None, "", f"date range with event '{ev}' (neither start nor end justified)"
    else:
        note = ""
    try:
        day = datetime.strptime(d, "%Y-%m-%d")
    except ValueError:
        return None, "", "unparsed date"
    m = re.search(r"\bnight of (?:the )?(\d{1,2})(?:st|nd|rd|th)?\b", r["detail_en"], re.I)
    if "/" not in r["date"] and m and int(m.group(1)) == day.day:      # 'night of 8th' / 'night of 8 Feb' on the row's own day
        return day.replace(hour=22), "part", note
    return day.replace(hour=12), "none", note


def load_jawiki(units, path=JAWIKI):
    """sources/jawiki/j_unit_events.csv -> (observations by unit, skipped rows, sentence texts). Places through the gazetteer
    (build_places.Resolver: place_alias.csv, places.csv); nothing is written."""
    import build_places as BPL
    if not os.path.exists(path):
        return {}, [], {}
    PR = BPL.Resolver()
    obs, skipped, sents = defaultdict(list), [], {}
    for n, r in enumerate(csv.DictReader(open(path, encoding="utf-8")), start=2):
        line = f"j_unit_events.csv:{n}"
        def skip(why):
            skipped.append({"line": n, "unit": r["unit_id"], "date": r["date"], "place": r["place_en"], "event": r["event"], "conf": r["conf"], "why": why})
        uid = JAWIKI_UNIT.get(r["unit_id"], r["unit_id"])
        if uid not in units:
            skip("unit not in units.csv")
            continue
        raw = r["place_en"].strip()
        if not raw:
            skip("no place")
            continue
        hand = JAWIKI_PLACE.get((r["unit_id"], r["date"], raw)) or JAWIKI_PLACE.get(raw)
        hand_note = ""
        if hand:
            if hand[0] is None:
                skip(hand[1])
                continue
            pl, hand_note = hand
        else:
            pl = jawiki_clean(raw)
        if not pl:
            skip("no place")
            continue
        if re.search(r",|\s/\s|\bto\b|\s-\s|\band\b", pl):
            skip("multi-place string")
            continue
        g = PR.resolve(pl)
        if not g["lat"]:
            skip("place not identified / not in the gazetteer (" + (g["note"] or "unresolved") + ")")
            continue
        ll, acc = (float(g["lat"]), float(g["lon"])), int(float(g["acc_m"]))
        if not (JAWIKI_BBOX[0] <= ll[0] <= JAWIKI_BBOX[1] and JAWIKI_BBOX[2] <= ll[1] <= JAWIKI_BBOX[3]):
            skip("outside Malaya / Singapore / southern Thailand")
            continue
        if g["relation"].startswith(("between:", "along_road:")):
            skip("multi-place string")
            continue
        if acc > MAX_ACC:
            skip(f"place too vague ({acc / 1000:.0f} km)")
            continue
        t, tq, tnote = jawiki_time(r)
        if t is None:
            skip(tnote)
            continue
        if not (T0 <= t < T1):
            skip("outside the map window (8 Dec 1941 - 15 Feb 1942)")
            continue
        fl = [x for x in (tnote, ("place: " + hand_note) if hand_note else "", ("place: " + g["note"]) if g["note"] else "") if x]
        if re.search(r"identification inferred|as printed", raw):
            fl.append("place identification inferred by the researcher (" + raw + ")")
        sents[line] = f"{r['quote_ja']} \u2014 {r['detail_en']} [ja.wikipedia \u300c{r['article']}\u300d, citing {r['cites']}]"
        ob = {"t": t.strftime("%Y-%m-%dT%H:%M"), "ll": [round(ll[0], 5), round(ll[1], 5)], "acc": acc, "pl": raw,
              "gm": f"jawiki:{g['place_id']} ({g['how']}, {g['relation'] or 'at'})", "k": "secondary_ja", "r": r["event"], "tq": tq,
              "s": [line], "as": r["unit_id"], "um": "jawiki unit_id" + (" (mapped)" if uid != r["unit_id"] else ""), "rel": g["relation"],
              "sd": "J", "id": line, "cf": r["conf"],
              "sj": {"article": r["article"], "detail": r["detail_en"], "quote": r["quote_ja"], "cites": r["cites"], "conf": r["conf"],
                     "place_ja": r["place_ja"], "commander": r["commander"], "event": r["event"], "date": r["date"]}}
        if fl:
            ob["fl"] = fl
        if any(o["t"] == ob["t"] and o["ll"] == ob["ll"] for o in obs[uid]):
            skip("duplicate of an earlier row (same unit, day and place)")
            continue
        obs[uid].append(ob)
    return obs, skipped, sents


# ---- JACAR progress-map positions (sources/jacar/*/positions.csv): dated unit positions read off Japanese operations maps.
# Primary sources (contemporary Japanese maps), imported as k=stated (k=order for 'objective' marks), each with its provenance
# (item, ref, frame, conf) in ob["jm"]. Japanese units with a unit_id only; Commonwealth rows and unit-less marks (axes, fronts,
# ships) are not imported. Tokyo time = Malayan time + 1:30.
JACAR_POS = os.path.join(ROOT, "sources", "jacar", "*", "positions.csv")
JACAR_CONF = {"high": "h", "med": "m", "medium": "m", "low": "l"}
# Hand decisions for map labels the gazetteer cannot settle: place_en -> (place string or None to skip, reason)
JACAR_PLACE = {
    "Kota Bharu airfield": ("Kota Bharu (Pengkalan Chepa) airfield", "airfields.csv kota_bharu (the places.csv alias would put it at the town, ~7 km SW)"),
    "Geylang": ("Kallang", "position_desc 'bar at Geylang / Kallang airport side, E edge of town': Kallang airfield (places.csv)"),
    "Johore Strait opposite S. Buloh": ("Lim Chu Kang", "position_desc: bar toward the Lim Chu Kang - Sungei Buloh shore (the gazetteer's Sungei Buloh is the Selangor one)"),
    "Johore Strait W of S. Buloh": ("Lim Chu Kang", "position_desc: bar toward the Lim Chu Kang - Sungei Buloh shore (the gazetteer's Sungei Buloh is the Selangor one)"),
    "creek island": (None, "creek island off the Kota Bharu beaches: not identified (the gazetteer would match Singapore island)"),
    "Nasu creek": (None, "'Nasu' creek (island ニ) near Sabak: not in the gazetteer"),
    "Tg Berlayer": (None, "Tanjong Berlayer (W of Keppel Harbour): not in the gazetteer"),
}
JACAR_LL = {"Kota Bharu (Pengkalan Chepa) airfield": (6.167, 102.292, 2000, "airfields.csv:kota_bharu")}
JACAR_PART = [("黎明", 6, 30, "dawn"), ("早朝", 6, 0, "early morning"), ("夜半", 0, 0, "midnight"), ("夕", 18, 30, "evening"), ("夜", 22, 0, "night")]
JACAR_MON = {"Dec": 12, "Jan": 1, "Feb": 2}


def jacar_time(r):
    """-> (datetime or None, tq, notes). time_malaya (already Malayan) wins: 'HH:MM', 'HH:MM D Mon', 'YYYY-MM-DD HH:MM', 'c.HH:MM-...',
    'HHMM/HHMM'; else a clock in time_as_written is Tokyo time and shifted -1h30; else a part of the day in time_as_written
    (黎明 dawn 06:30, 早朝 06:00, 夕 18:30, 夜 22:00, 夜半 00:00); else 12:00. Illegible digits ('[4?]') are read as written and flagged."""
    d = r["date"].strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
        return None, "", ["no day (month only)" if re.fullmatch(r"\d{4}-\d{2}", d) else "unparsed date"]
    day = datetime.strptime(d, "%Y-%m-%d")
    notes = []
    tm = r["time_malaya"].strip()
    if tm:
        if "?" in tm:
            notes.append(f"time partly illegible ('{tm}')")
        s = re.sub(r"\[(\d)\??\]", r"\1", tm)
        m = re.match(r"^(?:c\.\s*)?(?:(\d{4}-\d{2}-\d{2})\s+)?(\d{1,2}):?(\d{2})", s)
        if m and int(m.group(2)) < 24 and int(m.group(3)) < 60:
            dd = day
            if m.group(1):
                dd = datetime.strptime(m.group(1), "%Y-%m-%d")
            md = re.search(r"\b(\d{1,2}) (Dec|Jan|Feb)\b", s)
            if md:
                dd = datetime(1941 if md.group(2) == "Dec" else 1942, JACAR_MON[md.group(2)], int(md.group(1)))
            if dd.date() != day.date():
                notes.append(f"Malayan time falls on {dd:%d %b} (row date {day:%d %b}, Tokyo time)")
            return dd.replace(hour=int(m.group(2)), minute=int(m.group(3))), "clock", notes
    tw = r["time_as_written"].strip()
    m = re.match(r"^(\d{2})[.:]?(\d{2})\b", tw)
    if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
        notes.append(f"Tokyo {tw} shifted -1h30")
        return day.replace(hour=int(m.group(1)), minute=int(m.group(2))) - timedelta(hours=1, minutes=30), "clock", notes
    if re.match(r"^\d[?\d]{3}", tw):
        notes.append(f"clock '{tw}' (Tokyo) has an illegible digit: not converted, time of day unknown")
    for k, h, mi, en in JACAR_PART:
        if k in tw:
            return day.replace(hour=h, minute=mi), "part", notes
    return day.replace(hour=12), "none", notes


def load_jacar_positions(units, pattern=JACAR_POS):
    """-> (observations by unit, skipped rows, sentence texts, row count). Places through the gazetteer (build_places.Resolver:
    place_alias.csv, places.csv), place_en first, then place_as_written; nothing is written."""
    import build_places as BPL
    PR = BPL.Resolver()
    obs, skipped, sents, nrows = defaultdict(list), [], {}, 0
    for path in sorted(glob.glob(pattern)):
        item = os.path.basename(os.path.dirname(path))
        for n, r in enumerate(csv.DictReader(open(path, encoding="utf-8")), start=2):
            nrows += 1
            line = f"jacar:{r['ref']}@{r['frame']} ({item}/positions.csv:{n})"
            raw = r["place_en"].strip()
            def skip(why, cat):
                skipped.append({"item": item, "line": n, "ref": r["ref"], "frame": r["frame"], "side": r["side"], "unit": r["unit_id"],
                                "unit_as_written": r["unit_as_written"], "date": r["date"], "kind": r["kind"], "place": raw,
                                "place_as_written": r["place_as_written"], "conf": r["conf"], "why": why, "cat": cat})
            if r["side"] != "J":
                skip("not a Japanese unit (side %s)" % (r["side"] or "blank"), "not Japanese")
                continue
            uid = r["unit_id"].strip()
            if not uid:
                skip("no unit id (axis, front line, ship or event mark)", "no unit id")
                continue
            if uid not in units:
                skip("unit not in units.csv", "unit not in units.csv")
                continue
            if r["kind"] == "arrow_from_to":
                skip("route arrow (from - to), not a point", "route arrow")
                continue
            hand = JACAR_PLACE.get(raw)
            fl = []
            if hand:
                if hand[0] is None:
                    skip(hand[1], "unplaced")
                    continue
                pl = hand[0]
                fl.append("place: " + hand[1])
            else:
                pl = re.sub(r"\s*\[\?\]", "", raw)
            if pl in JACAR_LL:
                la, lo, acc, pid = JACAR_LL[pl]
                g = {"lat": la, "lon": lo, "acc_m": acc, "place_id": pid, "how": "hand", "relation": "at", "note": ""}
            else:
                g = PR.resolve(pl)
                if not g["lat"] and r["place_as_written"].strip():
                    g2 = PR.resolve(r["place_as_written"].strip())
                    if g2["lat"]:
                        g = g2
                        fl.append("place from place_as_written")
            if not g["lat"]:
                skip("place not in the gazetteer (" + (g["note"] or "unresolved") + ")", "unplaced")
                continue
            ll, acc = (float(g["lat"]), float(g["lon"])), int(float(g["acc_m"]))
            if item.startswith(("map_sg", "sg_")) and not (1.15 <= ll[0] <= 1.65 and 103.4 <= ll[1] <= 104.2):
                skip(f"gazetteer match '{g['place_id']}' is outside the Singapore / south Johore map", "unplaced")
                continue
            if acc > MAX_ACC:
                skip(f"place too vague ({acc / 1000:.0f} km: {g['place_id']})", "unplaced")
                continue
            t, tq, tnotes = jacar_time(r)
            if t is None:
                skip("; ".join(tnotes), "no day")
                continue
            if not (T0 <= t < T1):
                skip("outside the map window (8 Dec 1941 - 15 Feb 1942)", "outside window")
                continue
            if "?" in raw:
                fl.append(f"place reading uncertain ('{raw}')")
            if g["relation"].startswith("between:"):
                fl.append("midpoint of a line between two named places")
            if g.get("note"):
                fl.append("place: " + g["note"])
            cf = JACAR_CONF.get(r["conf"], "m")
            if cf == "l":
                fl.append("low-confidence map reading")
            fl += tnotes
            k = "order" if r["kind"] == "objective" else "stated"
            sents[line] = (f"{r['unit_as_written']} @ {r['place_as_written']}" + (f" ({r['time_as_written']})" if r["time_as_written"] else "")
                           + f" \u2014 {r['unit_en']}: {r['kind']}, {r['position_desc']} [JACAR map {r['ref']} frame {r['frame']}"
                           + (f" sheet {r['sheet']}" if r["sheet"] else "") + f", {item}; reading conf {r['conf']}]")
            ob = {"t": t.strftime("%Y-%m-%dT%H:%M"), "ll": [round(ll[0], 5), round(ll[1], 5)], "acc": acc, "pl": raw,
                  "gm": f"jacar map: {g['place_id']} ({g['how']}, {g['relation'] or 'at'})", "k": k, "r": r["kind"], "tq": tq,
                  "s": [line], "as": r["unit_en"], "um": "jacar unit_id", "rel": g["relation"], "sd": "J", "id": f"jacar:{r['ref']}@{r['frame']}",
                  "cf": cf, "note": (r["position_desc"] or "")[:120],
                  "jm": {"item": item, "ref": r["ref"], "frame": r["frame"], "sheet": r["sheet"], "conf": r["conf"], "kind": r["kind"],
                         "unit_as_written": r["unit_as_written"], "place_as_written": r["place_as_written"],
                         "time_as_written": r["time_as_written"], "time_malaya": r["time_malaya"], "row": f"{item}/positions.csv:{n}"}}
            if fl:
                ob["fl"] = fl
            dup = next((o for o in obs[uid] if o["t"][:10] == ob["t"][:10] and o["gm"] == ob["gm"] and o["k"] == ob["k"]), None)
            if dup:
                dup["s"].append(line)
                dup.setdefault("jm_also", []).append(ob["jm"]["row"])
                skip("same unit, day and place as " + dup["jm"]["row"] + " (provenance added to that point)", "duplicate")
                continue
            obs[uid].append(ob)
    return obs, skipped, sents, nrows


def load_sents(segdir):
    S = {}
    for f in glob.glob(os.path.join(segdir, "*.sents.jsonl")):
        src = os.path.basename(f).split(".")[0].rsplit("_", 1)[0]
        for ln in open(f):
            r = json.loads(ln)
            S[f"{src}:{r['n']}"] = r["t"]
    return S


class Gazetteer:
    """Old prototype gazetteer.csv: fallback for strings missing from place_map.csv."""

    def __init__(self, path=os.path.join(HERE, "gazetteer.csv")):
        self.rows = defaultdict(list)
        if os.path.exists(path):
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
                "gm": "gazetteer:" + r["method"].replace("context:", "")}


GENERIC_NOTE = ("generic feature", "which frontier")
STOPNAMES = {"ledge", "thomson", "alexandra", "dairy farm", "racecourse", "naval base", "jabor", "kedah", "perak"}
POINT_KINDS = {"town", "kampong", "airfield", "rail_station", "bridge", "hill", "river"}
GENERIC_RIVER = re.compile(r"river|ferry|bridge|crossing", re.I)


class Places:
    """Raw place string -> point, via place_map.csv (build_places.py), generic-place context, milestone rules."""

    def __init__(self, builder):
        self.B = builder
        self.map = {r["raw"]: r for r in csv.DictReader(open(os.path.join(HERE, "place_map.csv")))}
        self.pl = {r["id"]: r for r in csv.DictReader(open(os.path.join(HERE, "places.csv")))}
        self.gaz = Gazetteer()
        names = {}
        for pid, r in self.pl.items():
            if r["kind"] not in POINT_KINDS or int(float(r["acc_m"] or 99999)) > 3000:
                continue
            for nm in [r["name"]] + [a for a in (r["alt"] or "").split("|") if a]:
                if len(nm) >= 5 and nm.lower() not in STOPNAMES and not nm.lower().startswith(("the ", "kg.", "road")):
                    names.setdefault(nm.lower(), pid)
        self.names = names
        self.rx = re.compile(r"\b(" + "|".join(re.escape(n) for n in sorted(names, key=lambda x: -len(x))) + r")\b", re.I)
        self.ctx_ok = 0
        self.ctx_fail = 0

    def sent(self, src, n):
        return self.B.sents.get(f"{src}:{n}", "")

    def context_place(self, rec, raw):
        """Generic place ('the bridge', 'the town'): the nearest named place in the cited sentences, else in the
        three sentences before them. Accuracy is widened to 2.5 km: this is a reading of the text, not a gazetteer row."""
        src, s = rec["src"], sorted(rec["s"])
        want_river = bool(GENERIC_RIVER.search(raw))
        cands = []
        for back, n in [(0, k) for k in s] + [(i, s[0] - i) for i in (1, 2, 3)]:
            txt = self.sent(src, n)
            low = raw.lower()
            at = txt.lower().find(low)
            for m in self.rx.finditer(txt):
                pid = self.names[m.group(1).lower()]
                kind = self.pl[pid]["kind"]
                pen = 0 if (kind == "river") == want_river else 40
                dist = abs(m.start() - at) if at >= 0 else 60
                cands.append((back * 100 + pen + dist, pid, n))
            if cands and back == 0:
                pass
        if not cands:
            return None
        cands.sort()
        _, pid, n = cands[0]
        p = self.pl[pid]
        return {"ll": [float(p["lat"]), float(p["lon"])], "acc": max(int(float(p["acc_m"])), 2500), "name": f"{raw} [= {p['name']}]",
                "gm": "context:" + pid, "ctx_s": f"{src}:{n}", "conf": "l"}

    def milestone(self, rec, raw, rel):
        m = re.match(r"ms:(\d+)@(\w+)", rel)
        if not m:
            return None
        n, kind = int(m.group(1)), m.group(2)
        half = 0.5 if kind == "ocr" and re.search(r"(\d{2})[34]\b", raw) else 0
        n += half
        day = rec["_day"]
        if 55 <= n <= 91:
            ll, how = self.B.perak.point(n), "ms_perak"
        elif n < 55 and day is not None and datetime(1942, 1, 8) <= day <= datetime(1942, 1, 12) and n <= 52:
            ll, how = self.B.kl.point(n), "ms_kl_by_date"
        else:
            return None
        acc = 1000 if how == "ms_perak" and n <= 84 else 2500   # MS 54-84 anchored on the HIND 1035 3B/2 pilot readings
        return {"ll": [round(ll[0], 5), round(ll[1], 5)], "acc": acc, "name": raw, "gm": how + (" (OCR half)" if half else ""),
                "conf": "l"}

    def get(self, raw, rec, depth=0):
        """-> (place dict, None) or (None, reason)."""
        r = self.map.get(raw)
        if r is None:
            g = self.gaz.get(raw, rec["src"], rec["s"][-1])
            if g:
                g["name"] = raw
                return (g, None) if g["acc"] <= MAX_ACC else (None, "place too vague")
            return None, "place not in place_map"
        if r["lat"]:
            acc = int(float(r["acc_m"] or 99999))
            if acc > MAX_ACC:
                return None, "place too vague"
            pm = self.pl.get(r["place_id"].split("|")[0])
            return {"ll": [float(r["lat"]), float(r["lon"])], "acc": acc, "name": raw, "gm": (pm["method"] if pm else r["resolver"]),
                    "conf": r["confidence"], "rel": r["relation"]}, None
        note = r["note"]
        if r["relation"].startswith("ms:"):
            g = self.milestone(rec, raw, r["relation"])
            return (g, None) if g else (None, "milestone not on a traced road")
        if any(k in note for k in GENERIC_NOTE) or raw.lower().strip() in ("the town", "the village", "the road"):
            g = self.context_place(rec, raw)
            if g:
                self.ctx_ok += 1
                return g, None
            self.ctx_fail += 1
            return None, "generic place, no context"
        if "unit/force name" in note:
            return None, "unit name in place slot"
        if "no place named" in note or "vague" in note:
            return None, "vague or no place named"
        if "milestone" in note:
            return None, "milestone not on a traced road"
        if "numbered hill" in note:
            return None, "numbered hill without a reference"
        if "unknown place" in note:
            return None, "place not in gazetteer"
        return None, "place unresolved"


# ------------------------------------------------------------------------------------------------------------ times
def parse_time(rec, day):
    """-> (datetime, quality). JM clock times are shifted from Tokyo to Malayan time and marked low confidence."""
    t = (rec.get("t") or "").strip()
    low = t.lower().replace("i a.m", "1 a.m").replace("l a.m", "1 a.m")
    m = re.match(r"^(?:about |at |by |from |until |nearly |shortly before |after )?(\d{2}):?(\d{2})(?:\s*hours|\s*hrs)?$", low) \
        or re.search(r"about (\d{2})(\d{2}) hours", low)
    hm = None
    if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
        hm = (int(m.group(1)), int(m.group(2)))
    else:
        m = re.search(r"(\d{1,2})(?:[.:](\d{2}))?\s*([ap])\.?\s*m\b", low)
        if m and int(m.group(1)) <= 12:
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
        return day.replace(hour=22), "part"
    for rx, h, mi in PART:
        if re.search(rx, low):
            return day.replace(hour=h, minute=mi), "part"
    return day.replace(hour=12), "none"


GDAY = re.compile(r"^(?:[\d]{0,2}(?:roth|rath)?\s*[/;]\s*)?(g)(th|rd|nd|st|oth|ist)$|^(g)(th|rd|oth|ist)\s*[/;]|[/;]\s*(g)(th|rd|oth|ist)$",
                  re.I)


def g_candidates(raw):
    """Day-of-month candidates for a Kirby OCR day token with a garbled leading digit ('gth' = 9th or 4th; 'g' = 3, 4 or 9)."""
    m = re.search(r"(?<![\w/])g(th|rd|nd|st|oth|ist)(?![\w])", raw.lower())
    if not m or re.search(r"\b(?:div|brigade|battalion|regiment|infantry|jat|guards|field|company)", raw.lower()):
        return None
    suf = m.group(1)
    if suf == "oth":
        return [30, 9, 4, 3]
    if suf == "ist":
        return [31]
    if suf == "rd":
        return [3]
    return [9, 4, 3]


def assign_dates(recs, stats):
    """Date each record: its own d, or (marked ctx_date) the nearest preceding dated record in the same source.
    Kirby 'g' OCR days are re-read against the neighbouring dated records."""
    by_src = defaultdict(list)
    for r in recs:
        by_src[r["src"]].append(r)
    for src, rs in by_src.items():
        rs.sort(key=lambda r: (min(r["s"]), r["_id"]))
        # neighbours for the g-day check: dated records with no garbled-day raw
        clean = [(min(r["s"]), datetime.strptime(r["d"], "%Y-%m-%d").toordinal()) for r in rs
                 if r.get("d") and re.match(r"^\d{4}-\d{2}-\d{2}$", r["d"]) and not r.get("raw") and r.get("dq") != "ctx"]
        keys = [c[0] for c in clean]
        last = None
        for r in rs:
            r["_dflag"] = []
            ok = r.get("d") and re.match(r"^\d{4}-\d{2}-\d{2}$", r["d"])
            if ok:
                try:
                    day = datetime.strptime(r["d"], "%Y-%m-%d")
                except ValueError:
                    ok = False
            if ok:
                cands = g_candidates(r["raw"]) if r.get("raw") and r.get("dq") in ("ocr", "ctx") else None
                if cands:
                    i = bisect.bisect_left(keys, min(r["s"]))
                    near = [o for k, o in clean[max(0, i - 8):i + 8] if abs(k - min(r["s"])) <= 40]
                    if near:
                        med = statistics.median(near)
                        opts = []
                        for dd in cands:
                            for mo in (day.month, ):
                                try:
                                    opts.append(datetime(day.year, mo, dd))
                                except ValueError:
                                    pass
                        if opts:
                            best = min(opts, key=lambda x: abs(x.toordinal() - med))
                            cur = abs(day.toordinal() - med)
                            if best != day and (day.day not in cands or cur - abs(best.toordinal() - med) >= 3):
                                r["_dflag"].append(f"g_fixed {day:%d %b}->{best:%d %b} (raw '{r['raw']}')")
                                day = best
                                stats["g_fixed"] += 1
                            elif day.day in cands:
                                stats["g_checked"] += 1
                last = r
                r["_day"] = day
                r["_dq"] = "stated" if r.get("dq") != "ctx" else "ctx"
            elif last and min(r["s"]) - max(last["s"]) <= UNDATED_GAP:
                r["_day"] = last["_day"]
                r["_dq"] = "inherited"
            else:
                r["_day"] = None
        for r in rs:
            if r["_day"] is not None:
                r["_t"], r["_tq"] = parse_time(r, r["_day"])
                if r["_dq"] == "inherited":
                    r["_tq"] = "ctx_date"
                    r["_dflag"].append("date inherited")


# -------------------------------------------------------------------------------------------------------- geometry
def hull(pts):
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


def blob(pts, w=3000):
    ring = [offset(p, b, w) for p in pts for b in range(0, 360, 45)]
    return [[round(a, 4), round(b, 4)] for a, b in hull(ring)]


def thin(pts, step=1):
    out = [[round(p[0], 5), round(p[1], 5)] for p in pts[::step]]
    last = [round(pts[-1][0], 5), round(pts[-1][1], 5)]
    return out if out[-1] == last else out + [last]


def nearest_town(ll):
    best = min(TOWNS, key=lambda t: hav(ll, (t[1], t[2])))
    d = hav(ll, (best[1], best[2]))
    return best[0] if d < 2500 else f"{d / 1000:.0f} km from {best[0]}"


# ------------------------------------------------------------------------------------------- organisation / strength
class Org:
    """Date-aware parents from units/oob_timeline.csv (undated rows are not applied; the units.csv parent is the base)."""

    def __init__(self, R):
        self.R = R
        self.rows = defaultdict(list)
        rank = {"h": 3, "m": 2, "l": 1}
        for r in csv.DictReader(open(os.path.join(ROOT, "units", "oob_timeline.csv"))):
            if "not applied" in r["note"] or r["rel"] in ("support", "detached"):
                continue
            self.rows[r["unit_id"]].append((r["from_date"] or "0000", r["to_date"] or "9999", rank.get(r["conf"], 1), r["parent_id"], r["rel"]))
        self.cache = {}

    def parent(self, uid, day):
        k = (uid, day)
        if k in self.cache:
            return self.cache[k]
        best = None
        for f, t, c, p, rel in self.rows.get(uid, []):
            if f <= day <= t and p in self.R.units and (best is None or (f, c) >= best[0]):
                best = ((f, c), p)
        res = best[1] if best else (self.R.units.get(uid, {}).get("parent") or None)
        self.cache[k] = res
        return res

    def chain(self, uid, day):
        out, cur = [], uid
        while cur and len(out) < 8:
            cur = self.parent(cur, day)
            if not cur or cur in out or cur == uid:
                break
            out.append(cur)
        return out


class Strength:
    """Stated strengths (strength_timeline.csv) with fallback to establishment (units.csv est_men, then echelon defaults)."""

    def __init__(self, R):
        self.R = R
        self.st = defaultdict(list)
        self.estrow = {}
        for r in csv.DictReader(open(os.path.join(ROOT, "units", "strength_timeline.csv"))):
            uid = r["unit_id"]
            if uid not in R.units:
                continue
            if r["kind"] == "establishment":
                if r["men"]:
                    try:
                        self.estrow[uid] = float(r["men"])
                    except ValueError:
                        pass
                continue
            d = r["date"]
            if not d:
                continue
            val = None
            num = lambda x: (sum(json.loads(x)) / 2 if x.strip().startswith("[") else float(x))
            try:
                if r["men"]:
                    val = num(r["men"])
                elif r["all"]:
                    val = num(r["all"])
                elif r["ors"]:
                    val = num(r["ors"]) + num(r["off"] or "0")
                elif r["pct"]:
                    val = ("pct", num(r["pct"]) / 100)
            except ValueError:
                val = None
            if val is None:
                continue
            self.st[uid].append((d, val, r["kind"], r["basis"], r["src"], r["note"][:80]))
        for k in self.st:
            self.st[k].sort(key=lambda p: p[0])

    def is_combat(self, uid):
        u = self.R.units.get(uid)
        return bool(u and u["type"] in COMBAT_TYPES and u["echelon"] in COMBAT_ECH)

    def est(self, uid):
        u = self.R.units[uid]
        e = self.estrow.get(uid)
        if e is None and u["est_men"]:
            e = float(u["est_men"])
        basis = "establishment"
        if e is None:
            e = DEFAULT_EST.get((u["side"], u["echelon"]), 600)
            basis = "default for the echelon (no establishment on file)"
        for k, v in self.R.units.items():   # a regiment whose battalions are carried separately counts only the rest
            if v["parent"] == uid and self.is_combat(k) and v["est_men"] and u["echelon"] in ("regt", "force"):
                e -= float(v["est_men"])
        return max(e, 0.0), basis

    def band(self, uid, t):
        """-> (lo, hi, basis text, src). Latest stated value on or before t within +-15%, else establishment (60-100%)."""
        e, ebasis = self.est(uid)
        day = t.strftime("%Y-%m-%d")
        fix = [p for p in self.st.get(uid, []) if p[0] <= day]
        if fix:
            d, v, kind, basis, src, note = fix[-1]
            val = v[1] * e if isinstance(v, tuple) else v
            if val < e * 1.6:   # a stated value far above the establishment is probably the parent's total
                lo, hi = val * (1 - FIX_BAND), min(max(e, val), val * (1 + FIX_BAND))
                return min(lo, hi), hi, f"stated {val:.0f} ({d}, {basis}) {note}", src
        return EST_LO * e, e, f"{ebasis} {e:.0f} (low {EST_LO:.0%})", ""


# ------------------------------------------------------------------------------------------------------------ build
class Builder:
    def __init__(self, recs, sents, inferred="auto", jawiki=True, jacar_maps=True):
        """inferred: {(rid, role, surface): attribution row} from units/enemy_attribution.csv ('auto' loads it; {} or None = none).
        jawiki: load sources/jawiki/j_unit_events.csv as the secondary_ja class (False = baseline without it)."""
        self.R = Resolver()
        self.inf_attr = load_inferred() if inferred == "auto" else (inferred or {})
        self.sj_pending, self.sj_skipped, sj_sents = load_jawiki(self.R.units) if jawiki else ({}, [], {})
        sents.update(sj_sents)
        self.sj_stats = Counter()
        self.jm_pending, self.jm_skipped, jm_sents, self.jm_rows = load_jacar_positions(self.R.units) if jacar_maps else ({}, [], {}, 0)
        sents.update(jm_sents)
        self.jm_stats, self.jm_conflicts = Counter(), []
        self.inf_pending = defaultdict(list)      # unit -> inferred_enemy observations awaiting the 24 h rule
        self.inf_dropped = Counter()
        self.org = Org(self.R)
        self.str = Strength(self.R)
        self.L = load_roads()
        self.perak = MilestoneCount(self.L["trunk_perak"], PERAK_ANCHORS)
        self.kl = MilestoneCount(self.L["kl_north"], KL_ANCHORS)
        self.recs, self.sents = recs, sents
        self.P = Places(self)
        self.cited = set()
        self.used = Counter()
        self.unplaced = Counter()
        self.obs = defaultdict(list)
        self.generic = []
        self.moves = []
        self.long_moves = 0
        self.axes = {}
        self.axdef = {}
        self.axes_from_file = []
        self.build_axes()

    # -- axes
    def build_axes(self):
        tr = self.L["trunk"]
        tpts = [p for p in tr.pts[::3]] + [tr.pts[-1]]
        full = AX_TRUNK_N + [tuple(p) for p in tpts] + AX_TRUNK_S
        defs = {"trunk": full}
        for k, (nm, pts) in AXES_DEF.items():
            if pts:
                defs[k] = pts
        ext = {}
        fp = AXES_FILE                                  # optional: traced axes from another job; overrides AXES_DEF per axis
        if os.path.exists(fp):
            ext = json.load(open(fp))
        self.axes_from_file = []
        self.ax_straight = {}
        for k, pts in defs.items():
            e = ext.get(k)
            if isinstance(e, dict) and isinstance(e.get("pts"), list) and len(e["pts"]) >= 2:
                pts = [tuple(p) for p in e["pts"]]
                self.axes_from_file.append(k)
                self.ax_straight[k] = bool(e.get("straight", False))
            self.axes[k] = Line(pts)
            self.axdef[k] = (e.get("desc") if isinstance(e, dict) and e.get("desc") and k in self.axes_from_file else None) or AXES_DEF[k][0]

    # -- helpers
    def sid(self, r):
        ids = [f"{r['src']}:{n}" for n in r["s"]]
        self.cited.update(ids)
        return ids

    def place(self, r, key):
        v = r.get(key)
        if not isinstance(v, str) or not v.strip():
            r["_why"] = r.get("_why") or "no place named"
            return None
        g, why = self.P.get(v.strip(), r)
        if g is None:
            r["_why"] = r.get("_why") or why
            self.unplaced[f"{v} [{why}]"] += 1
            return None
        g["name"] = g.get("name") or v
        g.setdefault("conf", "m")
        return g

    def units(self, r, role):
        out = []
        for nm, res in self.R.record(r, role):
            if nm == "":
                continue
            for i in res.ids:
                if i in self.R.units or i.endswith("_GEN"):
                    out.append((i, nm, res.method, res.conf, len(res.ids), res.sub))
        return out

    def add_obs(self, r, role, g, k, rtype=None, ll_override=None):
        n = 0
        for uid, nm, meth, conf, nids, sub in self.units(r, role):
            ob = {"t": r["_t"].strftime("%Y-%m-%dT%H:%M"), "ll": g["ll"], "acc": g["acc"], "pl": g["name"],
                  "gm": g["gm"], "k": k, "r": rtype or r["r"], "tq": r["_tq"], "s": self.sid(r), "as": nm,
                  "um": meth, "rel": r.get("rel", ""), "sd": uid[0], "id": r["_id"]}
            if g.get("ctx_s"):
                ob["ctx_s"] = g["ctx_s"]
                self.cited.add(g["ctx_s"])
            if r.get("note"):
                ob["note"] = r["note"][:120]
            fl = list(r.get("_dflag", []))
            if r["_tq"] == "clock_jm_shifted":
                fl.append("JM clock time (Tokyo time shifted -1h30): low confidence")
            if g.get("conf") == "l":
                fl.append("low-confidence place")
            if fl:
                ob["fl"] = fl
            if sub:
                ob["sub"] = 1
            if nids > 1:
                ob["multi"] = 1
            if uid.endswith("_GEN") or nids > 1 and self.R.units.get(uid, {}).get("echelon") in ("army", "army_group"):
                self.generic.append(dict(ob, u=uid))
                a = self.inf_attr.get((r["_id"], role, nm)) if uid == "J_GEN" and ob["r"] != "mv_from" and k == "stated" else None
                if a:
                    iu = a["inferred_unit_id"]
                    iob = dict(ob, k="inferred_enemy", sd="J", um="enemy_inference", cf=a["conf"], r=ob["r"],
                               inf={"surface": nm, "unit": iu, "level": a["level"], "conf": a["conf"], "basis": a["basis"],
                                    "alts": a["alternatives"], "axis": a["axis"]})
                    self.inf_pending[iu].append(iob)
            else:
                self.obs[uid].append(ob)
                self.generic.append(dict(ob, u=uid))
            n += 1
        return n

    # -- observations and moves
    def observations(self):
        recs = [r for r in self.recs if r.get("_day") is not None and SEED0 <= r["_t"] < T1 and is_candidate(r)]
        deferred = []
        for r in sorted(recs, key=lambda r: r["r"] == "ord"):
            used = 0
            t = r["r"]
            if t == "pos":
                nm = r.get("pl", "")
                g = self.place(r, "pl")
                if g is None and r.get("_why") == "unit name in place slot":
                    deferred.append(r)
                elif g:
                    used += self.add_obs(r, "u", g, "stated")
            elif t == "mv":
                if not r.get("to"):
                    r["_why"] = "mv without destination"
                to, fr = self.place(r, "to") if r.get("to") else None, None
                if r.get("fr"):
                    why0 = r.get("_why")
                    fr = self.place(r, "fr")
                    r["_why"] = why0
                if fr and to:
                    r0 = dict(r, _t=r["_t"] - timedelta(minutes=1))
                    used += self.add_obs(r0, "u", fr, "stated", "mv_from")
                if to:
                    used += self.add_obs(r, "u", to, "stated")
                    us = self.units(r, "u")
                    for uid, nm, meth, conf, nids, sub in us:
                        self.moves.append({"r": r, "u": uid, "as": nm, "fr": fr, "to": to, "k": "stated"})
            elif t == "eng":
                g = self.place(r, "pl")
                if g:
                    remote = bool(set(r.get("tac") or []) & {"arty", "air", "mortar"})   # bombardment: attacker is not at the target
                    used += (0 if remote else self.add_obs(r, "att", g, "stated")) + self.add_obs(r, "def", g, "stated")
            elif t == "dem":
                g = self.place(r, "pl")
                if g:
                    used += self.add_obs(r, "by", g, "stated")
            elif t == "ud":
                if r.get("loc"):
                    g = self.place(r, "loc")
                    if g:
                        used += self.add_obs(r, "u", g, "stated")
                else:
                    continue
            elif t == "ord":
                if r.get("act") not in POS_ACTS | ARROW_ACTS:
                    continue
                g = self.place(r, "pl")
                if g:
                    if r["act"] in POS_ACTS:
                        ts = r["_t"].strftime("%Y-%m-%dT%H:%M")
                        far = False
                        for uid, *_ in self.units(r, "to"):
                            last = self.last_obs(uid, ts, stated_only=True)
                            if last and hav(last["ll"], g["ll"]) > ORD_REACH:
                                far = True
                                break
                        if far:
                            r["_why"] = "order destination too far from last stated position"
                            self.unplaced["(order destination too far from last stated position)"] += 1
                        else:
                            used += self.add_obs(r, "to", g, "order")
                    if r["act"] in ARROW_ACTS:
                        for uid, nm, meth, conf, nids, sub in self.units(r, "to"):
                            self.moves.append({"r": r, "u": uid, "as": nm, "fr": None, "to": g, "k": "order"})
                            used += 1
            if used:
                self.used[t] += 1
                r["_used"] = True
            else:
                roles = {"eng": ("att", "def"), "dem": ("by",), "ord": ("to",)}.get(t, ("u",))
                if not any(self.units(r, ro) for ro in roles):
                    r["_why"] = r.get("_why") or "no unit resolved"
                    if r.get("_why") not in ("no unit resolved",) and not r.get("_why_unit"):
                        r["_why_unit"] = 1
                r["_why"] = r.get("_why") or "no placement"
        for u in self.obs:
            self.obs[u].sort(key=lambda o: (o["t"], o["k"] != "stated"))
        self.generic.sort(key=lambda o: o["t"])
        self.relative(deferred)
        self.merge_jacar_maps()
        self.merge_secondary_ja()
        self.merge_inferred()

    def merge_jacar_maps(self):
        """Add the JACAR progress-map points (k=stated / order, provenance in 'jm'). They are primary sources and are not dropped
        against the extraction; a point more than JACAR_CONFLICT_KM from another stated / order / secondary_ja position of the same
        unit on the same day is listed in coverage.jacar_maps.conflicts (both are kept; flag_jumps still applies). Stated points
        of conf high / med may set the J front."""
        st = self.jm_stats
        sj = {u: list(v) for u, v in self.sj_pending.items()}
        for uid, lst in self.jm_pending.items():
            for ob in sorted(lst, key=lambda o: o["t"]):
                day = ob["t"][:10]
                for o in self.obs.get(uid, []) + sj.get(uid, []):
                    if o["t"][:10] != day or o["k"] not in ("stated", "order", "secondary_ja") or o.get("jm"):
                        continue
                    d = hav(o["ll"], ob["ll"]) / 1000
                    if d > JACAR_CONFLICT_KM:
                        self.jm_conflicts.append({"unit": uid, "day": day, "jacar": ob["jm"]["row"], "jacar_ref": ob["id"], "jacar_place": ob["pl"],
                                                  "other_k": o["k"], "other_id": o["id"], "other_place": o["pl"], "km": round(d, 1)})
                        ob.setdefault("fl", []).append(f"{d:.0f} km from '{o['pl']}' ({o['k']} {o['id']}) on the same day")
                self.obs[uid].append(ob)
                st["imported"] += 1
                st["imported_" + ob["k"]] += 1
                st["imported_conf_" + ob["cf"]] += 1
                self.cited.update(ob["s"])
                if ob["k"] == "stated" and ob["cf"] in ("h", "m"):
                    self.generic.append(dict(ob, u=uid))
            self.obs[uid].sort(key=lambda o: (o["t"], o["k"] != "stated"))
        self.generic.sort(key=lambda o: o["t"])

    def merge_secondary_ja(self):
        """Add secondary_ja observations (Japanese Wikipedia, after Senshi Sosho). A separate provenance class: a stated or
        order observation of the same unit within 24 h wins (the row is dropped, counted); it beats inferred_enemy (see
        merge_inferred) and the modelled layer; only conf h ones may set the J front."""
        st = self.sj_stats
        for uid, lst in self.sj_pending.items():
            have = [datetime.strptime(o["t"], "%Y-%m-%dT%H:%M") for o in self.obs.get(uid, []) if o["k"] in ("stated", "order")]
            for ob in sorted(lst, key=lambda o: o["t"]):
                t = datetime.strptime(ob["t"], "%Y-%m-%dT%H:%M")
                if any(abs((t - x).total_seconds()) <= 86400 for x in have):
                    st["dropped_stated_or_order_within_24h"] += 1
                    ob["_dropped"] = 1
                    continue
                self.obs[uid].append(ob)
                st["kept"] += 1
                st["kept_conf_" + ob["cf"]] += 1
                self.cited.update(ob["s"])
                if ob["cf"] == "h":
                    self.generic.append(dict(ob, u=uid))
            self.obs[uid].sort(key=lambda o: (o["t"], o["k"] != "stated"))
        self.generic.sort(key=lambda o: o["t"])

    def merge_inferred(self):
        """Add inferred_enemy observations (units/enemy_attribution.csv). A separate provenance class: one never overrides a
        stated observation of the same unit within 24 h (it is dropped, counted); only conf h ones may set the J front."""
        self.inf_stats = Counter()
        for uid, lst in self.inf_pending.items():
            if uid not in self.R.units:
                self.inf_stats["unit_unknown"] += len(lst)
                continue
            stated = [datetime.strptime(o["t"], "%Y-%m-%dT%H:%M") for o in self.obs.get(uid, []) if o["k"] == "stated"]
            sjt = [datetime.strptime(o["t"], "%Y-%m-%dT%H:%M") for o in self.obs.get(uid, []) if o["k"] == "secondary_ja"]
            seen = set()
            for iob in sorted(lst, key=lambda o: o["t"]):
                key = (iob["t"], iob["pl"], iob["id"], iob["inf"]["surface"])
                t = datetime.strptime(iob["t"], "%Y-%m-%dT%H:%M")
                if key in seen:
                    continue
                seen.add(key)
                if any(abs((t - st).total_seconds()) <= 86400 for st in stated):
                    self.inf_stats["dropped_stated_within_24h"] += 1
                    continue
                if any(abs((t - st).total_seconds()) <= 86400 for st in sjt):
                    self.inf_stats["dropped_secondary_ja_within_24h"] += 1    # secondary_ja beats inferred_enemy
                    continue
                self.obs[uid].append(iob)
                self.inf_stats["kept"] += 1
                self.inf_stats["kept_conf_" + iob["inf"]["conf"]] += 1
                if iob["inf"]["conf"] == "h":
                    self.generic.append(dict(iob, u=uid))
            self.obs[uid].sort(key=lambda o: (o["t"], o["k"] != "stated"))
        self.generic.sort(key=lambda o: o["t"])

    def relative(self, deferred):
        """pos records whose place slot names another unit ('left of 4 Norfolk'): placed at that unit's position that day."""
        n_ok = 0
        for r in sorted(deferred, key=lambda r: r["_t"]):
            raw = r["pl"]
            ts = r["_t"].strftime("%Y-%m-%dT%H:%M")
            lim = (r["_t"] - STALE).strftime("%Y-%m-%dT%H:%M")
            ref = None
            for nm, res in self.R.record(dict(r, u=raw, r="pos"), "u"):
                for i in res.ids:
                    if i in self.R.units and not i.endswith("_GEN"):
                        o = self.last_obs(i, ts, stated_only=False, skip_sub=True)
                        if o and o["t"] >= lim:
                            ref = (i, o)
                            break
            if not ref:
                r["_why"] = "relative to a unit with no recent position"
                self.unplaced[f"{raw} [relative to a unit with no recent position]"] += 1
                continue
            i, o = ref
            g = {"ll": o["ll"], "acc": max(o["acc"], 1500) + 1000, "name": f"{raw} [= near {o['pl']}]", "gm": "relative:" + i, "conf": "l"}
            k = self.add_obs(r, "u", g, "rel")
            if k:
                r["_used"] = True
                self.used["pos(relative)"] += 1
                n_ok += 1
        for u in self.obs:
            self.obs[u].sort(key=lambda o: (o["t"], o["k"] != "stated"))
        self.generic.sort(key=lambda o: o["t"])
        self.rel_ok = n_ok

    def last_obs(self, uid, t, stated_only=False, skip_sub=False):
        best = None
        for o in self.obs.get(uid, []):
            if o["t"] <= t and not (stated_only and o["k"] != "stated") and not (skip_sub and o.get("sub")) \
                    and (best is None or o["t"] >= best["t"]):
                best = o
        return best

    # -- chronology check
    def flag_jumps(self):
        n = 0
        for uid, obs in self.obs.items():
            st = [o for o in obs if o["k"] in ("stated", "rel") and not o.get("sub") and o["r"] != "mv_from"]
            for i, o in enumerate(st):
                if i == 0:
                    continue
                p = st[i - 1]
                dt = max((datetime.strptime(o["t"], "%Y-%m-%dT%H:%M") - datetime.strptime(p["t"], "%Y-%m-%dT%H:%M")).total_seconds() / 86400, 0.5)
                d = hav(p["ll"], o["ll"]) / 1000
                if d - (o["acc"] + p["acc"]) / 1000 > JUMP_KM_DAY * dt:
                    nxt = st[i + 1] if i + 1 < len(st) else None
                    dtn = max((datetime.strptime(nxt["t"], "%Y-%m-%dT%H:%M") - datetime.strptime(o["t"], "%Y-%m-%dT%H:%M")).total_seconds() / 86400, 0.5) if nxt else 0
                    back_ok = nxt and hav(p["ll"], nxt["ll"]) / 1000 <= JUMP_KM_DAY * (dt + dtn)
                    tgt = o if not back_ok or hav(o["ll"], nxt["ll"]) / 1000 > JUMP_KM_DAY * dtn else o
                    # a lone outlier between two consistent neighbours is the outlier; otherwise the later one is flagged
                    tgt.setdefault("fl", []).append(f"jump: {d:.0f} km from '{p['pl']}' in {dt:.1f} d (more than {JUMP_KM_DAY:.0f} km/day): contradicts the unit's chronology")
                    tgt["jump"] = 1
                    n += 1
        self.n_jump = n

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
                    if o["pl"] != m["to"]["name"] and o["k"] == "stated" and not o.get("sub"):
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
                        "fr": [round(fr[0], 5), round(fr[1], 5)], "to": [round(m["to"]["ll"][0], 5), round(m["to"]["ll"][1], 5)],
                        "frn": how, "ton": m["to"]["name"], "k": m["k"], "kind": r.get("kind") or r.get("act"),
                        "mode": r.get("mode", ""), "tq": r["_tq"], "s": self.sid(r), "id": r["_id"]})
        out.sort(key=lambda x: x["t"])
        seen, ded = set(), []
        for a in out:
            key = (a["u"], a["t"], tuple(a["to"]))
            if key not in seen:
                seen.add(key)
                ded.append(a)
        return ded

    # -- positions
    def position(self, uid, t, parent_fallback=True, stale=STALE):
        """Latest observation <= STALE old for the unit (non-part observations preferred), else for its nearest
        located parent that day. -> (obs, via)"""
        ts, lim = t.strftime("%Y-%m-%dT%H:%M"), (t - stale).strftime("%Y-%m-%dT%H:%M")
        day = t.strftime("%Y-%m-%d")
        cur, via, hops = uid, None, 0
        while cur and hops < 4:
            o = self.last_obs(cur, ts, skip_sub=True)
            if not (o and o["t"] >= lim):
                o = self.last_obs(cur, ts)
                if not (o and o["t"] >= lim):
                    o = None
            if o:
                return o, via
            if not parent_fallback:
                break
            p = self.org.parent(cur, day)
            if not p or self.R.units[p]["echelon"] in ("div", "corps", "army", "command", "army_group"):
                return None, None
            cur, via, hops = p, p, hops + 1
        return None, None

    # -- fronts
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

    def steps(self, hours=2):
        t = T0
        while t <= T1:
            yield t
            t += timedelta(hours=hours)

    def bar(self, L, c, w=2500):
        a, b = L.at(max(0, c - 1500)), L.at(min(L.length, c + 1500))
        brg = math.degrees(math.atan2((b[1] - a[1]) * math.cos(math.radians(a[0])), b[0] - a[0]))
        p = L.at(c)
        return [[round(x, 5) for x in offset(p, brg - 90, w)], [round(x, 5) for x in offset(p, brg + 90, w)]]

    def front_ok(self, o):
        """Observations that may set a front: field units (not air, naval, service, area commands, HQ above division)."""
        if o["acc"] > FRONT_ACC or o.get("jump") or o["r"] == "mv_from":
            return False
        u = self.R.units.get(o["u"])
        if u is None:
            return o["u"].endswith("_GEN")
        return u["type"] not in FRONT_EXCL_TYPES and u["echelon"] not in FRONT_EXCL_ECH and o["u"] not in ("C_LOC", "C_SARAWAK")

    def fronts(self):
        proj = defaultdict(list)
        for o in self.generic:
            if not self.front_ok(o):
                continue
            for a, L in self.axes.items():
                d, c = L.project(o["ll"])
                if d <= AXIS_DIST:
                    proj[a].append((o, c))
        res = {}
        self.j_rejected = Counter()
        for a, L in self.axes.items():
            keys, prev, jmax = [], None, None
            pa = proj[a]
            ptr, cur = 0, {}
            for t in self.steps():
                ts = t.strftime("%Y-%m-%dT%H:%M")
                while ptr < len(pa) and pa[ptr][0]["t"] <= ts:
                    o, c = pa[ptr]
                    ptr += 1
                    if o["sd"] == "J" and (o["k"] == "stated" or o["k"] == "inferred_enemy" and o["inf"]["conf"] == "h"
                                           or o["k"] == "secondary_ja" and o["cf"] == "h"):
                        ot = datetime.strptime(o["t"], "%Y-%m-%dT%H:%M")
                        if jmax is None:
                            ok = c <= ENTRY.get(a, 60000)
                        else:   # speed limit: the front cannot jump further than 45 km/day (min 25 km) beyond the last accepted one
                            dtd = max((ot - jmax[2]).total_seconds() / 86400, 0)
                            ok = c <= jmax[0] + max(25000, J_KM_DAY * 1000 * dtd)
                        if not ok:
                            self.j_rejected[a] += 1
                        elif jmax is None or c > jmax[0]:
                            jmax = (c, o, ot)
                    if o["sd"] == "C":
                        cur[o["u"] if not o["u"].endswith("_GEN") else o["id"]] = (c, o)
                limit = (t - STALE).strftime("%Y-%m-%dT%H:%M")
                cand = [(c, o) for c, o in cur.values() if jmax is not None and o["t"] >= limit and jmax[0] - 500 <= c <= jmax[0] + C_NEAR]
                cfront = min(cand, key=lambda x: x[0]) if cand else None
                state = (jmax[0] if jmax else None, cfront[0] if cfront else None)
                if state == prev:
                    continue
                prev = state
                k = {"t": ts}
                for side, f in (("j", jmax), ("c", cfront)):
                    if f:
                        p = L.at(f[0])
                        k[side] = {"ch": round(f[0]), "ll": [round(p[0], 5), round(p[1], 5)], "at": nearest_town(p),
                                   "ms": self.ms_label(p), "by": f[1]["u"], "pl": f[1]["pl"], "ot": f[1]["t"], "s": f[1]["s"],
                                   "bar": self.bar(L, f[0])}
                        if f[1]["k"] == "inferred_enemy":
                            k[side]["inf"] = 1          # this front point rests on an inferred enemy attribution
                        if f[1]["k"] == "secondary_ja":
                            k[side]["sj"] = 1           # this front point rests on Japanese Wikipedia (secondary source)
                if jmax and cfront and cfront[0] > jmax[0]:
                    k["gap_km"] = round((cfront[0] - jmax[0]) / 1000, 1)
                keys.append(k)
            cum = [round(c) for c in L.ch]
            res[a] = {"name": self.axdef[a], "line": [[round(p[0], 5), round(p[1], 5)] for p in L.pts], "cum": cum,
                      "len_km": round(L.length / 1000), "keys": keys, "straight": self.ax_straight.get(a, a != "trunk"), "from_file": a in self.axes_from_file}
        return res

    # -- anchors: stated front lines
    def anchors(self):
        out = []
        p = os.path.join(HERE, "front_anchors.csv")
        if not os.path.exists(p):
            return out
        grp = defaultdict(list)
        for r in csv.DictReader(open(p)):
            grp[(r["id"], r["date"], r["side"], r["label"], r["src"])].append(r)
        for (id_, date, side, label, src), rows in grp.items():
            rows.sort(key=lambda r: int(r["order"]))
            ids = [x.strip() for x in src.split() if x.strip()]
            self.cited.update(ids)
            out.append({"id": id_, "from": f"{date}T{rows[0]['t0'] or '00:00'}", "to": f"{date}T{rows[0]['t1'] or '23:59'}",
                        "sd": side, "label": label, "s": ids, "note": rows[0]["note"],
                        "pts": [{"pl": r["place"], "ll": [float(r["lat"]), float(r["lon"])], "acc": int(r["acc_m"])} for r in rows]})
        return out

    # -- formations (sectors): hull of the located units of each formation, per day
    def sectors(self):
        units = self.R.units
        forms = [u for u, v in units.items() if v["echelon"] in SECT_ECH and u[0] in "CJ" and not u.endswith("_GEN")]
        out = []
        self.sect_wide = 0
        for day in DAYS:
            t = day.replace(hour=12)
            d = day.strftime("%Y-%m-%d")
            located = {}
            for uid in self.obs:
                o, via = self.position(uid, t, parent_fallback=False, stale=SECT_STALE)
                if o and o["acc"] <= 5000 and not o.get("jump"):
                    located[uid] = o
            members = defaultdict(list)
            for uid, o in located.items():
                for anc in self.org.chain(uid, d):
                    members[anc].append(uid)
            for f in forms:
                ms = members.get(f, [])
                if f in located and f not in ms:
                    ms = ms + [f]
                pts = [located[m]["ll"] for m in ms]
                if len({tuple(p) for p in pts}) < 2:
                    continue
                if len(pts) >= 3:
                    med = (statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts))
                    ms = [m for m in ms if hav(located[m]["ll"], med) <= SECT_TRIM]
                    pts = [located[m]["ll"] for m in ms]
                if len({tuple(p) for p in pts}) < 2:
                    continue
                if max(hav(a, b) for a in pts for b in pts) > SECT_MAXSPAN:
                    self.sect_wide += 1
                    continue
                u = units[f]
                mem = []
                for m in sorted(ms)[:14]:
                    mem.append([m, located[m]["pl"], located[m]["t"][5:16], located[m]["s"][:2]] + ([1] if located[m]["k"] == "inferred_enemy" else [2] if located[m]["k"] == "secondary_ja" else []))
                    self.cited.update(located[m]["s"][:2])
                row = {"d": d, "u": f, "name": u["short"], "sd": u["side"], "ech": u["echelon"], "lvl": SECT_ECH[u["echelon"]],
                       "n": len(ms), "poly": blob(pts, 2500), "mem": mem}
                if any(located[m]["k"] == "inferred_enemy" for m in ms):
                    row["inf"] = 1                          # hull includes a unit placed only by an inferred enemy attribution
                if any(located[m]["k"] == "secondary_ja" for m in ms):
                    row["sj"] = 1                           # hull includes a unit placed by Japanese Wikipedia (secondary source)
                out.append(row)
        return out

    # -- force ratio per front segment (axis)
    def force(self, front_keys, mod=None):
        combat = [u for u in self.R.units if self.str.is_combat(u)]
        tanks = [u for u, v in self.R.units.items() if v["est_tanks"] and v["echelon"] != "bde" and u not in combat]
        out = []
        for day in DAYS:
            t = day.replace(hour=18)
            d = day.strftime("%Y-%m-%d")
            island = t >= ISLAND_RATIO_FROM
            if island:
                row = self.force_island(t, d, combat, tanks, mod or {})
                if row:
                    out.append(row)
            for a, L in self.axes.items():
                if a == "singapore" and t >= ISLAND_FROM:
                    continue                        # 1-8 Feb: strait between the sides, no contact; from 9 Feb: area row
                key = None
                for k in front_keys[a]:
                    if k["t"] <= t.strftime("%Y-%m-%dT%H:%M"):
                        key = k
                if not key or not ("j" in key or "c" in key):
                    continue
                contact = key["j"]["ch"] if "j" in key else key["c"]["ch"]
                sides = {"J": {"lo": 0, "hi": 0, "tanks": 0, "units": []}, "C": {"lo": 0, "hi": 0, "tanks": 0, "units": []}}
                cutoff = []
                jf = key["j"]["ch"] if "j" in key else None
                located = set()
                for uid in combat + tanks:
                    o, via = self.position(uid, t)
                    if not o or o["acc"] > FRONT_ACC or o.get("jump"):
                        continue
                    if t >= ISLAND_FROM and on_island(o["ll"]):
                        continue                    # counted in the island area row, not on a mainland axis
                    dd, c = L.project(o["ll"])
                    if dd > AXIS_DIST or abs(c - contact) > WINDOW:
                        continue
                    sd = uid[0]
                    if sd == "C" and jf is not None and c < jf - 2000:
                        cutoff.append({"u": uid, "lbl": self.R.units[uid]["short"], "pos": o["pl"], "ot": o["t"], "km": round((c - contact) / 1000, 1)})
                        continue
                    located.add(uid)
                    ent = {"u": uid, "lbl": self.R.units[uid]["short"], "pos": o["pl"], "ot": o["t"], "via": via or "",
                           "s": o["s"][:2], "k": o["k"], "km": round((c - contact) / 1000, 1)}
                    if o["k"] == "inferred_enemy":
                        ent["inf"] = 1
                    if o["k"] == "secondary_ja":
                        ent["sj"] = 1
                    if self.str.is_combat(uid):
                        lo, hi, basis, src = self.str.band(uid, t)
                        ent.update(lo=round(lo), hi=round(hi), basis=basis)
                        if src:
                            ent["fs"] = [src]
                        sides[sd]["lo"] += lo
                        sides[sd]["hi"] += hi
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
                    s["units"] = s["units"][:24]
                rlo = J["lo"] / C["hi"] if C["hi"] and J["hi"] else None
                rhi = J["hi"] / C["lo"] if C["lo"] and J["hi"] else None
                gap = "no Japanese infantry located near the contact point" if not J["hi"] else \
                      "no Commonwealth infantry located near the contact point" if not C["hi"] else ""
                for e in J["units"] + C["units"]:
                    self.cited.update(e.get("s", []))
                if any(e.get("inf") for e in J["units"] + C["units"]) or key.get("j", {}).get("inf"):
                    infflag = {"inf": 1}
                else:
                    infflag = {}
                if any(e.get("sj") for e in J["units"] + C["units"]) or key.get("j", {}).get("sj"):
                    infflag["sj"] = 1
                out.append({**infflag, "axis": a, "date": d, "t": t.strftime("%Y-%m-%dT%H:%M"),
                            "contact": key.get("j", key.get("c"))["at"], "J": J, "C": C,
                            "ratio_lo": None if rlo is None else round(rlo, 2), "ratio_hi": None if rhi is None else round(rhi, 2),
                            "modelled": True, "gap": gap, "cutoff": cutoff[:10]})
        return out

    def force_island(self, t, d, combat, tanks, mod):
        """Singapore island from 9 Feb: one area count instead of a contact window on an axis (the island fighting has no
        single axis, and axis projection put the whole garrison 'behind' the J front). Every combat unit located on the
        island counts: its own observation (<= 3 days), else its MODELLED position that day (disposition / area / carry).
        A Japanese division located on the island brings its combat sub-units that are not located anywhere else
        ('with its division', assumed)."""
        ts = t.strftime("%Y-%m-%dT%H:%M")
        sides = {"J": {"lo": 0, "hi": 0, "tanks": 0, "units": []}, "C": {"lo": 0, "hi": 0, "tanks": 0, "units": []}}
        def modpos(uid):
            for g in mod.get(uid, []):
                if g["d0"] <= d <= g["d1"]:
                    return g
            return None
        where, elsewhere = {}, set()
        for uid in set(combat) | set(tanks) | {u for u in self.R.units if u[0] == "J" and self.R.units[u]["echelon"] == "div"}:
            if uid in self.ended and self.ended[uid][0] <= t:
                continue
            o, via = self.position(uid, t, parent_fallback=False)
            if o and (o["acc"] > FRONT_ACC or o.get("jump")):
                o = None
            src = "obs"
            if not o:
                o, src = modpos(uid), "mod"
            if not o:
                continue
            if on_island(o["ll"]):
                where[uid] = (o, src)
            else:
                elsewhere.add(uid)
        def add(uid, o, src, via=""):
            sd = uid[0]
            ent = {"u": uid, "lbl": self.R.units[uid]["short"], "pos": o.get("pl", ""), "ot": o.get("t", o.get("at", ts)), "via": via,
                   "s": (o.get("s") or [])[:2], "k": o["k"] if src == "obs" else "modelled (" + o["k"] + ")", "km": 0}
            if o.get("k") == "inferred_enemy":
                ent["inf"] = 1
            if o.get("k") == "secondary_ja":
                ent["sj"] = 1
            if self.str.is_combat(uid):
                lo, hi, basis, fs = self.str.band(uid, t)
                ent.update(lo=round(lo), hi=round(hi), basis=basis)
                if fs:
                    ent["fs"] = [fs]
                sides[sd]["lo"] += lo
                sides[sd]["hi"] += hi
            tk = int(float(self.R.units[uid]["est_tanks"] or 0))
            if tk and not (uid == "J_1TK" and "J_MUKAIDE" in where):
                ent["tanks"] = tk
                sides[sd]["tanks"] += tk
            sides[sd]["units"].append(ent)
        counted = set()
        for uid, (o, src) in sorted(where.items()):
            if uid in combat or uid in tanks:
                add(uid, o, src)
                counted.add(uid)
        # Japanese divisions on the island: bring their unlocated combat sub-units
        for div, (o, src) in sorted(where.items()):
            if div[0] != "J" or self.R.units[div]["echelon"] != "div":
                continue
            for uid in combat + tanks:
                if uid[0] != "J" or uid in counted or uid in elsewhere or uid in where:
                    continue
                if div in self.org.chain(uid, d):
                    if not self.obs.get(uid):
                        continue        # never located in the campaign (e.g. 124 Inf, detached to Borneo): not assumed present
                    if any(a in where or a in elsewhere for a in self.org.chain(uid, d) if a != div and self.R.units[a]["echelon"] != "div"):
                        continue        # its regiment has a position of its own
                    if uid == "J_1TK" and "J_MUKAIDE" in counted:
                        continue        # Mukaide Det is built round 1 Tank Regt: do not count its tanks twice
                    add(uid, dict(o, pl=(o.get("pl") or "") + " (with its division, assumed)"), src, via=div)
                    if all(x["k"] == "secondary_ja" for x in self.obs[uid]):
                        sides["J"]["units"][-1]["sj"] = 1   # known to be in Malaya only from Japanese Wikipedia (e.g. 114 Inf)
                    counted.add(uid)
        if not sides["J"]["units"] and not sides["C"]["units"]:
            return None
        J, C = sides["J"], sides["C"]
        for s_ in (J, C):
            s_["lo"], s_["hi"] = round(s_["lo"]), round(s_["hi"])
            s_["units"] = sorted(s_["units"], key=lambda e: -(e.get("hi") or 0))[:40]
        rlo = J["lo"] / C["hi"] if C["hi"] and J["hi"] else None
        rhi = J["hi"] / C["lo"] if C["lo"] and J["hi"] else None
        gap = "no Japanese infantry located on the island" if not J["hi"] else "no Commonwealth infantry located on the island" if not C["hi"] else ""
        for e in J["units"] + C["units"]:
            self.cited.update(e.get("s", []))
        row = {"axis": "singapore", "date": d, "t": ts, "contact": "whole island, area count", "area": 1, "J": J, "C": C,
               "ratio_lo": None if rlo is None else round(rlo, 2), "ratio_hi": None if rhi is None else round(rhi, 2),
               "modelled": True, "gap": gap, "cutoff": []}
        if any(e.get("inf") for e in J["units"] + C["units"]):
            row["inf"] = 1
        if any(e.get("sj") for e in J["units"] + C["units"]):
            row["sj"] = 1
        return row

    # -- modelled layer: last known / assigned position -----------------------------------------------------------
    def load_modelled_inputs(self):
        """Terminal events (a unit stated destroyed / surrendered stops being carried), landings, area table."""
        self.ended = {}
        for r in self.recs:
            if r.get("_day") is None:
                continue
            roles = []
            if r["r"] == "eng" and r.get("out") in ("surrendered", "overrun"):
                roles = [("def", f"eng out={r['out']}")]
            elif r["r"] == "loss" and r.get("nq") == "all" and r.get("cat") in ("destroyed", "captured", "killed_or_captured", "dead_or_ineffective"):
                roles = [("u", f"loss {r['cat']} (all)")]
            for role, why in roles:
                for uid, *_ in self.units(r, role):
                    t = r["_t"]
                    if uid not in self.ended or t < self.ended[uid][0]:
                        self.ended[uid] = (t, why, r["_id"], self.sid(r))
        self.landing = defaultdict(list)
        for r in csv.DictReader(open(os.path.join(ROOT, "units", "landings.csv"))):
            if not re.match(r"^\d{4}-\d\d-\d\d$", r["land_date"] or "") or r["unit_id"] not in self.R.units:
                continue
            for nm in re.sub(r"\(.*?\)", "", r["landing_place"]).split(";"):
                nm = nm.strip()
                m = self.P.map.get(nm)
                if m and m["lat"]:
                    self.landing[r["unit_id"]].append((datetime.strptime(r["land_date"], "%Y-%m-%d") + timedelta(hours=6), nm,
                                                       [float(m["lat"]), float(m["lon"])], max(int(float(m["acc_m"] or 3000)), 3000), r["src"], r["conf"]))
                    break
        self.sect = {}
        for uid, pid, acc, area, sids in SECT_ASSIGN:
            p = self.P.pl[pid]
            self.sect[uid] = {"ll": [float(p["lat"]), float(p["lon"])], "acc": acc, "area": area, "s": sids, "pl": p["name"]}
            self.cited.update(sids)
        self.has_stated = {u for u, v in self.obs.items() if any(o["k"] == "stated" and not o.get("sub") for o in v)}
        self.load_dispositions()

    def load_dispositions(self):
        """island_dispositions.csv (build_dispositions.py): where each unit stood on Singapore island, with dates.
        Rows are position anchors of kind 'disposition': they beat carry-forward and the area table, a newer stated
        observation beats them."""
        self.disp = defaultdict(list)
        path = os.path.join(HERE, "island_dispositions.csv")
        if not os.path.exists(path):
            return
        for i, r in enumerate(csv.DictReader(open(path)), 2):
            if r["unit_id"] not in self.R.units:
                continue
            r["_t"] = datetime.strptime(r["from_date"], "%Y-%m-%d") + timedelta(hours=12)
            r["_to"] = datetime.strptime(r["to_date"], "%Y-%m-%d") if r["to_date"] else None
            r["_row"] = i
            r["_s"] = [x.strip() for x in r["src"].split(";") if re.match(r"^[a-z0-9]+:\d+$", x.strip())]
            r["_oob"] = [x.strip() for x in r["src"].split(";") if ":L" in x]
            self.disp[r["unit_id"]].append(r)
        for v in self.disp.values():
            v.sort(key=lambda r: r["from_date"])
            for r in v:
                self.cited.update(r["_s"])

    def disp_owner(self, uid, chain):
        """The unit whose island_dispositions rows apply to uid: itself, else (battalions only; not columns or forces named
        for a mainland action) the nearest brigade / force / regiment above it. None if neither has rows."""
        if self.disp.get(uid):
            return uid
        if self.R.units[uid]["echelon"] == "bn":
            up = next((x for x in chain[1:5] if self.R.units[x]["echelon"] in ("bde", "force", "regt")), None)
            if up and self.disp.get(up):
                return up
        return None

    def disp_row(self, uid, chain, d):
        """(row, owner) valid on day d (a datetime at 12:00), else (None, None): a unit that has rows, none valid
        today, gets none (and so no area placement either, see has_disp)."""
        c = self.disp_owner(uid, chain)
        if not c:
            return None, None
        ok = [r for r in self.disp[c] if r["_t"] <= d and (r["_to"] is None or d.date() <= r["_to"].date())]
        return (ok[-1], c) if ok else (None, None)

    def has_disp(self, uid, chain):
        return self.disp_owner(uid, chain) is not None


    def jitter(self, uid, ll, rad):
        """Deterministic small offset so units in one area do not stack."""
        h = int.from_bytes(__import__("hashlib").md5(uid.encode()).digest()[:4], "big")
        return offset(ll, (h % 3600) / 10.0, rad * (0.3 + 0.7 * ((h >> 12) % 1000) / 1000.0))

    def jfront(self, a, ts, fkeys):
        j = None
        for k in fkeys.get(a, []):
            if k["t"] > ts:
                break
            j = k.get("j")
        return j

    def modelled(self, fkeys):
        """MODELLED positions for units with no observation in the last 3 days. Daily, evaluated at 12:00. Priority by
        anchor time (latest wins): own observation (carry-forward; re-anchored to the parent if the parent moved > 30 km;
        advanced along its axis for the Japanese, never ahead of the J front), area assignment (SECT_ASSIGN, from
        1 Feb 1942, assumed date), landing (landings.csv). Units with no stated observation are drawn only as formations."""
        self.load_modelled_inputs()
        units = self.R.units
        cand = [u for u, v in units.items() if u[0] in "CJ" and not u.endswith("_GEN") and v["type"] in MOD_TYPES
                and v["echelon"] not in MOD_SKIP_ECH and v["echelon"] not in MOD_SKIP_ECH_LOW]
        segs = defaultdict(list)
        self.mod_kinds = {}
        counts = {}
        rank = lambda u: MOD_FORM_ECH.get(units[u]["echelon"], 0)

        def own_obs(uid, ts):
            best = None
            for o in self.obs.get(uid, []):
                if o["t"] > ts:
                    break
                if o["r"] != "mv_from" and not o.get("jump") and not o.get("sub") and o["k"] == "stated":
                    best = o
            return best

        def recent(uid, ts, days=5):
            o = own_obs(uid, ts)
            return o if o and o["t"] >= (datetime.strptime(ts, "%Y-%m-%dT%H:%M") - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M") else None

        for day in DAYS:
            d = day.strftime("%Y-%m-%d")
            t = day.replace(hour=12)
            ts, te = t.strftime("%Y-%m-%dT%H:%M"), day.replace(hour=23, minute=59).strftime("%Y-%m-%dT%H:%M")
            placed = {}
            for uid in self.obs:
                o, _ = self.position(uid, day.replace(hour=23, minute=59), parent_fallback=False)
                if o:
                    placed[uid] = o["ll"]
            today = {}
            for uid in cand:
                if uid in placed:
                    continue
                if uid in JOHORE_FORCES and t >= ISLAND_FROM:
                    continue
                typ, ech, side = units[uid]["type"], units[uid]["echelon"], uid[0]
                o = own_obs(uid, te)
                anchors = []                       # (anchor time, kind, payload)
                if o:
                    anchors.append((datetime.strptime(o["t"], "%Y-%m-%dT%H:%M"), "own", o))
                chain = [uid] + self.org.chain(uid, d)
                drow, dvia = self.disp_row(uid, chain, t) if side == "C" else (None, None)
                if drow:
                    anchors.append((drow["_t"], "disp", (drow, dvia)))
                if side == "C" and t >= MOD_SECT_FROM and (t - MOD_SECT_FROM).days <= MOD_SECT_CAP and not self.has_disp(uid, chain):
                    hit = next((c for c in chain if c in self.sect), None) if uid not in SECT_SKIP else None
                    if hit:
                        anchors.append((MOD_SECT_FROM, "sect", hit))
                for lt in sorted(self.landing.get(uid, []), key=lambda x: x[0]):
                    if lt[0] <= t:
                        anchors.append((lt[0], "land", lt))
                if not anchors:
                    continue
                a_t, a_k, pay = max(anchors, key=lambda x: x[0])
                if uid in self.ended and self.ended[uid][0] >= a_t - timedelta(days=1) and self.ended[uid][0] <= t + timedelta(hours=12):
                    continue
                age = (t - a_t).total_seconds() / 86400
                if a_k not in ("sect", "disp") and age > MOD_CAP:
                    continue
                if a_k == "own" and uid not in self.has_stated:
                    continue
                if a_k in ("own",) and side == "C" and t >= ISLAND_FROM and pay["ll"][0] > CAUSEWAY_LAT:
                    continue                       # last seen in Johore before the withdrawal to the island: not carried across it
                if a_k not in ("own", "disp") and uid not in self.has_stated and ech not in MOD_NOOBS_ECH:
                    continue
                seg = None
                if a_k == "disp":
                    row, via = pay
                    ll = [float(row["lat"]), float(row["lon"])]
                    if via != uid:
                        ll = self.jitter(uid, ll, min(float(row["acc_m"]) * 0.4, 1000))
                    refs = "; ".join(row["_s"] + row["_oob"])
                    seg = {"ll": ll, "acc": int(float(row["acc_m"])), "k": "disposition", "cf": row["conf"] if row["conf"] in ("h", "m", "l") else "m",
                           "at": a_t.strftime("%Y-%m-%dT%H:%M"), "pl": row["place"],
                           "bs": f"{row['basis']} disposition from {row['from_date']}" + (f" to {row['to_date']}" if row["to_date"] else ", held until superseded")
                                 + (f" (via {units[via]['short']}'s disposition)" if via != uid else "") + f": {row['note']}. Source: {refs}",
                           "s": row["_s"], "id": f"island_dispositions.csv:{row['_row']}"}
                elif a_k == "sect":
                    S = self.sect[pay]
                    ll = S["ll"] if pay == uid and rank(uid) else self.jitter(uid, S["ll"], min(S["acc"] * 0.6, 3000))
                    via = "" if pay == uid else f" (via {units[pay]['short']})"
                    seg = {"ll": ll, "acc": S["acc"], "k": "sector", "cf": "m", "at": a_t.strftime("%Y-%m-%dT%H:%M"), "pl": S["pl"],
                           "bs": f"assigned to {S['area']}{via}, placed at {S['pl']}; effective 1 Feb 1942 (ASSUMED date: the despatch passages are undated)",
                           "s": S["s"], "id": ""}
                elif a_k == "land":
                    seg = {"ll": pay[2], "acc": pay[3], "k": "landing", "cf": "m", "at": a_t.strftime("%Y-%m-%dT%H:%M"), "pl": pay[1],
                           "bs": f"landed at {pay[1]} on {a_t:%d %b %Y} (units/landings.csv, {pay[4]}); no newer observation", "s": [], "id": "landings.csv"}
                    if side == "J":
                        seg = self.advance(uid, seg, a_t, t, fkeys) or seg
                else:   # own observation
                    o = pay
                    seg = {"ll": o["ll"], "acc": max(o["acc"], 1500), "k": "carry", "cf": "m", "at": o["t"], "pl": o["pl"],
                           "bs": f"last stated position {o['pl']} ({o['t'][:10]}), carried forward with no newer observation",
                           "s": o["s"], "id": o["id"]}
                    # the parent formation has moved on: re-anchor to the parent
                    for p in chain[1:4]:
                        if units[p]["echelon"] in ("corps", "army", "command", "army_group"):
                            break
                        po = recent(p, te)
                        if po:
                            pt = None
                            for q in self.obs.get(p, []):
                                if q["k"] == "stated" and not q.get("jump") and q["r"] != "mv_from" \
                                        and abs((datetime.strptime(q["t"], "%Y-%m-%dT%H:%M") - datetime.strptime(o["t"], "%Y-%m-%dT%H:%M")).total_seconds()) <= 3 * 86400:
                                    pt = q
                            ref = pt["ll"] if pt else o["ll"]
                            if po["t"] > o["t"] and hav(ref, po["ll"]) > MOD_PARENT_KM:
                                seg = {"ll": self.jitter(uid, po["ll"], 2500), "acc": max(po["acc"], 3000) + 5000, "k": "parent", "cf": "l",
                                       "at": po["t"], "pl": po["pl"],
                                       "bs": f"parent {units[p]['short']} moved {hav(ref, po['ll']) / 1000:.0f} km since this unit's last position ({o['pl']}, {o['t'][:10]}); "
                                             f"re-anchored to the parent at {po['pl']} ({po['t'][:10]})", "s": po["s"], "id": po["id"]}
                                break
                    if seg["k"] == "carry" and side == "J" and o["acc"] <= FRONT_ACC:
                        seg = self.advance(uid, seg, a_t, t, fkeys, o) or seg
                today[uid] = seg
            # formations with nothing of their own: centroid of the located units below them
            allpos = dict(placed)
            allpos.update({u: s["ll"] for u, s in today.items()})
            kids = defaultdict(list)
            for u, ll in allpos.items():
                for anc in self.org.chain(u, d):
                    kids[anc].append(u)
            for f in sorted([u for u in cand if rank(u) and u not in allpos], key=rank):
                pts = [allpos[k] for k in kids.get(f, []) if k in allpos]
                if not pts:
                    continue
                med = (statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts))
                pts = [p for p in pts if hav(p, med) <= SECT_TRIM]
                if not pts or (len(pts) < 2 and f[0] == "C"):
                    continue
                c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
                span = max(hav(c, p) for p in pts)
                if f in self.ended and self.ended[f][0] <= t:
                    continue
                today[f] = {"ll": [round(c[0], 5), round(c[1], 5)], "acc": max(3000, round(span)), "k": "centroid", "cf": "l", "at": ts, "pl": "centroid of its units",
                            "bs": f"no observation of its own; centroid of {len(pts)} located units below it (oob_timeline, {d}), spread {span / 1000:.0f} km", "s": [], "id": ""}
                allpos[f] = today[f]["ll"]
            for uid, sg in today.items():
                sg = dict(sg, ll=[round(sg["ll"][0], 5), round(sg["ll"][1], 5)], d0=d, d1=d)
                lst = segs[uid]
                prev = lst[-1] if lst else None
                same = prev and prev["k"] == sg["k"] and prev["ll"] == sg["ll"] and prev["at"] == sg["at"] and prev["bs"] == sg["bs"] \
                    and (datetime.strptime(d, "%Y-%m-%d") - datetime.strptime(prev["d1"], "%Y-%m-%d")).days == 1
                if same:
                    prev["d1"] = d
                else:
                    lst.append(sg)
            counts[d] = (set(placed), set(today))
            self.mod_kinds[d] = Counter(s["k"] for u, s in today.items() if u[0] == "C" and units[u]["echelon"] not in MOD_SKIP_ECH and s["ll"][0] < CAUSEWAY_LAT and s["ll"][1] > 103.6)
        for uid, lst in segs.items():
            for sg in lst:
                self.cited.update(sg["s"])
        self.mod_counts = counts
        return segs

    def advance(self, uid, seg, a_t, t, fkeys, o=None):
        """Japanese unit with no newer observation: moved along its axis at MOD_J_KMDAY, never ahead of the J front."""
        u = self.R.units[uid]
        if u["type"] in FRONT_EXCL_TYPES or u["echelon"] in FRONT_EXCL_ECH:
            return None
        ax = self.axis_of(seg["ll"])
        if not ax:
            return None
        a, dd, c = ax
        jf = self.jfront(a, t.strftime("%Y-%m-%dT%H:%M"), fkeys)
        if not jf or jf["ch"] <= c + 2000:
            return None
        days = max((t - a_t).total_seconds() / 86400, 0)
        nc = min(jf["ch"], c + MOD_J_KMDAY * days)
        if nc <= c + 1500:
            return None
        L = self.axes[a]
        p = L.at(nc)
        capped = nc >= jf["ch"] - 1
        return dict(seg, ll=[p[0], p[1]], acc=6000, k="advance", cf="l", pl=f"on the {AXN_SHORT.get(a, a)} axis",
                    bs=f"last position {seg['pl']} ({a_t:%d %b}); advanced {(nc - c) / 1000:.0f} km along the {AXN_SHORT.get(a, a)} axis at {MOD_J_KMDAY // 1000} km/day"
                       f"{', stopped at the J front (' + jf['at'] + ')' if capped else ''}; no newer observation")


def main():
    global AXES_FILE
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--seg", default=os.path.join(ROOT, "extract", "full", "seg"))
    ap.add_argument("--out", default=os.path.join(HERE, "campaign.json"))
    ap.add_argument("--axes", default=AXES_FILE, help="front_axes.json: {axis_id: {desc, pts: [[lat, lon], ...]}} overriding AXES_DEF per axis (optional)")
    ap.add_argument("--sents", default=os.path.join(HERE, "sentences.json"))
    ap.add_argument("--no-inferred", action="store_true", help="ignore units/enemy_attribution.csv (baseline without inferred enemy observations)")
    ap.add_argument("--no-jawiki", action="store_true", help="ignore sources/jawiki/j_unit_events.csv (baseline without the secondary_ja class)")
    ap.add_argument("--no-jacar-maps", action="store_true", help="ignore sources/jacar/*/positions.csv (JACAR progress-map positions)")
    a = ap.parse_args()
    AXES_FILE = a.axes
    if a.files:
        files = [f for g in a.files for f in sorted(glob.glob(g))]
    else:   # landed batches + supplementary passes, with superseded lines blanked (units/runs_io.py)
        sys.path.insert(0, os.path.join(ROOT, "units"))
        import runs_io
        if os.environ.get("CBI_SHADOW"):          # private copy of the superseded-line shadows (units/_runs is shared with other builders)
            runs_io.SHADOW = os.environ["CBI_SHADOW"]
        files, _sup = runs_io.materialise(runs_io.landed())
    recs = load_records(files)
    sents = load_sents(a.seg)
    dstats = Counter()
    assign_dates(recs, dstats)
    B = Builder(recs, sents, inferred={} if a.no_inferred else "auto", jawiki=not a.no_jawiki, jacar_maps=not a.no_jacar_maps)
    B.observations()
    B.flag_jumps()
    moves = B.build_moves()
    fr = B.fronts()
    fkeys = {k: v["keys"] for k, v in fr.items()}
    sectors = B.sectors()
    anchors = B.anchors()
    mod = B.modelled(fkeys)
    force = B.force(fkeys, mod)

    U = {}
    for uid, obs in B.obs.items():
        u = B.R.units[uid]
        keep = [o for o in obs if o["r"] != "mv_from" or True]
        U[uid] = {"sd": u["side"], "short": u["short"], "name": u["name"], "ech": u["echelon"], "type": u["type"],
                  "parent": u["parent"], "obs": keep}

    for uid in mod:
        if uid not in U:
            u = B.R.units[uid]
            U[uid] = {"sd": u["side"], "short": u["short"], "name": u["name"], "ech": u["echelon"], "type": u["type"],
                      "parent": u["parent"], "obs": []}

    # coverage per day: records dated that day (position-bearing types), used / dropped by reason; units placed at 18:00
    per_day = {}
    window = [r for r in recs if r.get("_day") is not None and SEED0 <= r["_t"] < T1]
    for day in DAYS:
        d = day.strftime("%Y-%m-%d")
        rs = [r for r in recs if r.get("_day") is not None and r["_day"].strftime("%Y-%m-%d") == d and is_candidate(r)]
        used = [r for r in rs if r.get("_used")]
        why = Counter(r.get("_why", "no placement") for r in rs if not r.get("_used"))
        t = day.replace(hour=18)
        cur = {"C": 0, "J": 0}
        curs = {"C": 0, "J": 0}
        kinds = {s: {"stated": 0, "inferred": 0, "inferred_enemy": 0, "secondary_ja": 0, "modelled": 0} for s in "CJ"}
        for u in B.obs:
            o, via = B.position(u, t, parent_fallback=False)
            if o:
                cur[u[0]] += 1
                kinds[u[0]]["stated" if o["k"] == "stated" else o["k"] if o["k"] in ("inferred_enemy", "secondary_ja") else "inferred"] += 1
                if o["t"][:10] == d:
                    curs[u[0]] += 1
        for u in B.mod_counts[d][1]:
            if u not in B.obs or B.position(u, t, parent_fallback=False)[0] is None:
                kinds[u[0]]["modelled"] += 1
        per_day[d] = {"placed_C": cur["C"], "placed_J": cur["J"], "today_C": curs["C"], "today_J": curs["J"],
                      "stated_C": kinds["C"]["stated"], "stated_J": kinds["J"]["stated"], "inferred_C": kinds["C"]["inferred"],
                      "inferred_J": kinds["J"]["inferred"], "inf_enemy_C": kinds["C"]["inferred_enemy"], "inf_enemy_J": kinds["J"]["inferred_enemy"], "secondary_ja_J": kinds["J"]["secondary_ja"], "modelled_C": kinds["C"]["modelled"], "modelled_J": kinds["J"]["modelled"],
                      "island_disposition_C": B.mod_kinds[d].get("disposition", 0), "island_area_C": B.mod_kinds[d].get("sector", 0),
                      "records": len(rs), "used": len(used), "dropped": len(rs) - len(used),
                      "why": dict(why.most_common(5)),
                      "undated": 0}
    undated = [r for r in recs if r.get("_day") is None and is_candidate(r)]
    acc = Counter()
    for ob in [o for v in B.obs.values() for o in v]:
        acc["<=500 m" if ob["acc"] <= 500 else "<=1.5 km" if ob["acc"] <= 1500 else "<=3 km" if ob["acc"] <= 3000 else "<=10 km"] += 1
    srcs = Counter()
    for r in window:
        if r.get("_used"):
            srcs[r["src"][:3] if r["src"].startswith("wig") else r["src"]] += 1
    cov = {
        "inputs": len(files), "records": len(recs), "records_in_window": len(window),
        "position_records_in_window": sum(1 for r in window if is_candidate(r)),
        "records_undated_excluded": len(undated), "records_date_inherited": sum(1 for r in window if r["_dq"] == "inherited"),
        "records_used": sum(1 for r in recs if r.get("_used")), "used_by_type": dict(B.used),
        "dropped_by_reason": dict(Counter(r.get("_why", "no placement") for r in window if is_candidate(r) and not r.get("_used")).most_common()),
        "generic_places_resolved_from_context": B.P.ctx_ok, "generic_places_dropped": B.P.ctx_fail,
        "relative_unit_places_resolved": B.rel_ok, "g_day_fixed": dstats["g_fixed"], "g_day_checked": dstats["g_checked"],
        "jump_flags": B.n_jump, "axes_from_front_axes_json": B.axes_from_file, "modelled_units": len(mod), "modelled_unit_days": sum((datetime.strptime(g["d1"], "%Y-%m-%d") - datetime.strptime(g["d0"], "%Y-%m-%d")).days + 1 for v in mod.values() for g in v), "sector_hulls_skipped_too_wide": B.sect_wide, "j_front_obs_rejected_speed_limit": dict(B.j_rejected), "units_with_positions": len(B.obs), "observations": sum(len(v) for v in B.obs.values()),
        "observations_stated": sum(1 for v in B.obs.values() for o in v if o["k"] == "stated"),
        "observations_order": sum(1 for v in B.obs.values() for o in v if o["k"] == "order"),
        "observations_relative": sum(1 for v in B.obs.values() for o in v if o["k"] == "rel"),
        "observations_inferred_enemy": sum(1 for v in B.obs.values() for o in v if o["k"] == "inferred_enemy"),
        "inferred_enemy": {"attribution_rows_attributed": len(B.inf_attr), **dict(B.inf_stats)},
        "observations_secondary_ja": sum(1 for v in B.obs.values() for o in v if o["k"] == "secondary_ja"),
        "secondary_ja": {"source": "sources/jawiki/j_unit_events.csv", "label": JAWIKI_LABEL,
                         "rows": len(B.sj_skipped) + sum(len(v) for v in B.sj_pending.values()),
                         "placed": sum(len(v) for v in B.sj_pending.values()), **dict(B.sj_stats),
                         "skipped": len(B.sj_skipped), "skipped_by_reason": dict(Counter(jawiki_cat(x["why"]) for x in B.sj_skipped).most_common()),
                         "skipped_rows": B.sj_skipped},
        "jacar_maps": {"source": "sources/jacar/*/positions.csv", "rows": B.jm_rows, **dict(B.jm_stats),
                       "skipped": len(B.jm_skipped), "skipped_by_reason": dict(Counter(x["cat"] for x in B.jm_skipped).most_common()),
                       "conflicts_over_%d_km" % JACAR_CONFLICT_KM: len(B.jm_conflicts), "conflicts": B.jm_conflicts, "skipped_rows": B.jm_skipped},
        "time_quality": dict(Counter(o["tq"] for v in B.obs.values() for o in v)), "obs_place_accuracy": dict(acc),
        "used_by_source": dict(srcs), "per_day": per_day, "moves": len(moves), "moves_dropped_too_long": B.long_moves,
        "unplaced_strings": B.unplaced.most_common(40),
    }
    out = {
        "meta": {"title": "Malaya 8 December 1941 - 15 February 1942: campaign state",
                 "t0": T0.strftime("%Y-%m-%dT%H:%M"), "t1": T1.strftime("%Y-%m-%dT%H:%M"),
                 "built": datetime.now().strftime("%Y-%m-%d %H:%M"), "doc": __doc__,
                 "assumptions": [
                     "Positions come from model-extracted records (sonnet-v0.3-full), not hand-checked: expect errors. Every dot cites its record id and source sentences.",
                     "JM-54 / JM-107 clock times read as Tokyo time (UTC+9) and shifted -1h30 to Malayan time: unverified, marked low confidence.",
                     "Untimed records placed at 12:00; parts of the day at default hours (dawn 06:30, morning 09:00, afternoon 15:00, evening 18:30, night 22:00).",
                     f"Undated records inherit the date of the preceding dated record in the same source if within {UNDATED_GAP} sentences; otherwise they are left out.",
                     "Kirby OCR days with a garbled digit ('gth': 3, 4 or 9) are re-read against the neighbouring dated records; changed ones are flagged g_fixed.",
                     f"Places vaguer than {MAX_ACC // 1000} km are not used; fronts and force windows use only places within {FRONT_ACC // 1000} km. 'The bridge', 'the town' etc. are read from the cited sentences (accuracy 2.5 km) or dropped.",
                     "MODELLED layer (hollow dotted rings, labels with '~'): a unit with no observation in the last 3 days is shown at its last known position (up to 10 days), at its parent's position if the parent has moved more than 30 km, at its Singapore island area from 1 Feb 1942 (assumed date), or at its landing place; Japanese units advance along their axis at 12 km/day, never ahead of the J front. Stated and order-inferred positions always win.",
                     f"A position that implies more than {JUMP_KM_DAY:.0f} km/day against the unit's other positions is flagged (orange ring) and kept out of fronts and force windows, not deleted.",
                     "Fronts are derived, not stated; axes are straight segments between towns except Tapah-Labis (traced road).",
                     "Command sectors are hulls of the located units of a formation on that day (parents by date from oob_timeline.csv); they are not stated boundaries.",
                     "Force ratios are MODELLED: stated strengths (+-15%) from strength_timeline.csv, else establishment (60-100%). From 9 Feb Singapore island is one area count (own position, else modelled position); a Japanese division on the island brings its combat sub-units not located elsewhere (assumed).",
                     "JAPANESE WIKIPEDIA (k=secondary_ja, solid red dot with a light pink outline, 'w' suffix): unit events from Japanese Wikipedia articles (CC BY-SA), which summarise Senshi Sosho (the Japanese official history); sources/jawiki/j_unit_events.csv. A SECONDARY source, quote-checked against the article but NOT hand-checked against Senshi Sosho itself. A stated or order observation of the same unit within 24 h wins; it beats inferred_enemy and the modelled layer; only conf h rows may advance the J front; fronts, force rows and sectors that use one carry a 'uses Japanese Wikipedia' flag. Date-only rows at 12:00 ('night' 22:00); places through the gazetteer, rows outside the theatre, multi-place or unidentified are skipped (coverage.secondary_ja.skipped_rows). The panel toggle hides them.",
                     "JACAR PROGRESS MAPS (sources/jacar/*/positions.csv): dated Japanese unit positions read off contemporary Japanese operations maps, imported as stated points (objective marks as order points); each carries its JACAR ref, frame and reading confidence in 'jm'. Clock times are Malayan time (Tokyo - 1h30). Low-confidence readings do not set the J front.",
                     "INFERRED ENEMY (k=inferred_enemy, red hollow dot, '?' suffix): a generic Japanese reference ('the enemy', 'the Japanese', 'enemy tanks') attributed to a formation by record date and place -> front axis -> units/j_axis_formations.csv (units/enemy_attribution.py). Not stated by any source; never overrides a stated observation of the same unit within 24 h; only conf h may advance the J front; fronts, force rows and sectors that use one carry an 'includes inferred enemy attribution' flag. The panel toggle hides them.",
                 ]},
        "units": U, "mod": mod, "moves": moves, "fronts": fr, "anchors": anchors, "sectors": sectors, "force": force,
        "force_doc": "MODELLED. Units within %d km of an axis and %d km of the contact point (J front, else C front) at 18:00 "
                     "each day, using each unit's latest position up to 3 days old (or its parent's that day). Infantry, cavalry, "
                     "armoured-car and mixed detachments only; tanks counted separately. Commonwealth units more than 2 km behind "
                     "the Japanese front are listed as cut off and not counted. Strength: latest stated value (+-15%%), else "
                     "establishment (60-100%%). Ratio band = J low / C high .. J high / C low. From 9 Feb 1942 Singapore island is one "
                     "area count: every combat unit located on the island (own position up to 3 days old, else its MODELLED position), and a "
                     "Japanese division on the island brings its combat sub-units that are not located elsewhere (assumed); mainland axes "
                     "then exclude island positions." % (AXIS_DIST // 1000, WINDOW // 1000),
        "coverage": cov,
    }
    cites = {k: (B.sents.get(k, "")[:420]) for k in sorted(B.cited)}
    json.dump(out, open(a.out, "w"), separators=(",", ":"))
    json.dump(cites, open(a.sents, "w"), separators=(",", ":"))
    print(f"wrote {a.out}: {len(U)} units, {cov['observations']} obs, {len(moves)} moves, "
          f"{sum(len(v['keys']) for v in fr.values())} front keys, {len(sectors)} sector-days, {len(force)} force rows, "
          f"{os.path.getsize(a.out) // 1024} KB; {a.sents}: {len(cites)} sentences, {os.path.getsize(a.sents) // 1024} KB")
    print(json.dumps({k: ({kk: vv for kk, vv in v.items() if kk not in ("skipped_rows", "conflicts")} if k in ("secondary_ja", "jacar_maps") else v)
                      for k, v in cov.items() if k not in ("unplaced_strings", "per_day")}, indent=1))


if __name__ == "__main__":
    main()
