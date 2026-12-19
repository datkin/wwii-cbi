"""Small geodesy helpers for the campaign build: distances, polyline chainage, projection, milestone calibration."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MILE = 1609.344


def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def offset(p, bearing_deg, dist_m):
    la, lo = p
    dn = dist_m * math.cos(math.radians(bearing_deg)); de = dist_m * math.sin(math.radians(bearing_deg))
    return (la + dn / 110574.0, lo + de / (111320.0 * math.cos(math.radians(la))))


def midpoint(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


class Line:
    def __init__(self, pts):
        self.pts = [tuple(p) for p in pts]
        self.ch = [0.0]
        for a, b in zip(self.pts, self.pts[1:]):
            self.ch.append(self.ch[-1] + hav(a, b))
        self.length = self.ch[-1]

    def reversed(self):
        return Line(self.pts[::-1])

    def at(self, c):
        c = max(0.0, min(self.length, c))
        for i in range(len(self.pts) - 1):
            if self.ch[i + 1] >= c:
                t = (c - self.ch[i]) / ((self.ch[i + 1] - self.ch[i]) or 1e-9)
                a, b = self.pts[i], self.pts[i + 1]
                return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        return self.pts[-1]

    def project(self, p):
        """(distance from line in m, chainage in m) of the nearest point on the line."""
        best = (1e18, 0.0)
        for i, (a, b) in enumerate(zip(self.pts, self.pts[1:])):
            k = math.cos(math.radians(a[0]))
            ax, ay, bx, by, px, py = a[1] * k, a[0], b[1] * k, b[0], p[1] * k, p[0]
            dx, dy = bx - ax, by - ay
            L2 = dx * dx + dy * dy or 1e-18
            t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
            q = (ay + t * dy, (ax + t * dx) / k)
            d = hav(q, p)
            if d < best[0]:
                best = (d, self.ch[i] + t * (self.ch[i + 1] - self.ch[i]))
        return best

    def sub(self, c0, c1):
        pts = [self.at(c0)] + [p for p, c in zip(self.pts, self.ch) if c0 < c < c1] + [self.at(c1)]
        return pts


def load_roads(path=os.path.join(HERE, "roads.json")):
    R = json.load(open(path))
    lines = {k: Line(v["line"]) for k, v in R.items()}
    # composite trunk road, north to south: Tapah ... Tanjong Malim ... Kuala Lumpur ... Segamat ... Labis
    t = lines["trunk_perak"].pts + lines["trunk_selangor"].pts[1:] + lines["trunk_south"].pts[1:]
    lines["trunk"] = Line(t)
    lines["kl_north"] = lines["trunk_selangor"].reversed()   # chainage from Kuala Lumpur northwards
    return lines


class MilestoneCount:
    """Piecewise-linear map between printed milestone numbers and chainage along a traced road.

    anchors: list of (ms, lat, lon, source). The traced road is generalised at 1:253,440, so map chainage
    is shorter than road miles; calibrating on printed milestones absorbs that."""

    def __init__(self, line, anchors):
        self.line = line
        pts = sorted(((ms, line.project((la, lo))[1], src, line.project((la, lo))[0]) for ms, la, lo, src in anchors))
        self.anchors = pts

    def chainage(self, ms):
        a = self.anchors
        if ms <= a[0][0]:
            (m0, c0, *_), (m1, c1, *_) = a[0], a[1]
        elif ms >= a[-1][0]:
            (m0, c0, *_), (m1, c1, *_) = a[-2], a[-1]
        else:
            for (m0, c0, *_), (m1, c1, *_) in zip(a, a[1:]):
                if m0 <= ms <= m1:
                    break
        return c0 + (ms - m0) * (c1 - c0) / ((m1 - m0) or 1e-9)

    def ms_of(self, c):
        a = self.anchors
        for (m0, c0, *_), (m1, c1, *_) in zip(a, a[1:]):
            if c0 <= c <= c1:
                return m0 + (c - c0) * (m1 - m0) / ((c1 - c0) or 1e-9)
        (m0, c0, *_), (m1, c1, *_) = (a[0], a[1]) if c < a[0][1] else (a[-2], a[-1])
        return m0 + (c - c0) * (m1 - m0) / ((c1 - c0) or 1e-9)

    def point(self, ms):
        return self.line.at(self.chainage(ms))

    def metres_per_mile(self):
        a = self.anchors
        return (a[-1][1] - a[0][1]) / (a[-1][0] - a[0][0])


# Printed milestone positions read off the HIND 1076 tiles (red numerals beside the road; the position is the
# road point next to the numeral, read at 3x zoom, about +-150 m), plus Kirby Map 16's Slim River Bridge = MS 76.
PERAK_ANCHORS = [  # count from Ipoh, increasing southwards
    (56, 3.9726, 101.3258, "HIND 1076 3B label"), (60, 3.9225, 101.3490, "HIND 1076 3B label"),
    (65, 3.8775, 101.3883, "HIND 1076 3B label"), (68, 3.8474, 101.3958, "HIND 1076 3B label"),
    (72, 3.8451, 101.4273, "HIND 1076 3B label"), (76, 3.8508, 101.4800, "Kirby Map 16: Slim River Bridge = MS 76 (HIND label 76 is 0.7 km W)"),
    (80, 3.8080, 101.4900, "HIND 1076 3B label"), (84, 3.7578, 101.4949, "HIND 1076 3B label"),
    (88, 3.7178, 101.5207, "HIND 1076 3B label"),
]

# Where the tactical pilot (branch claude/tactical-sungkai, HIND 1035 3B/2 Sungkai at 1:63,360, georef RMS 21.6 m)
# measured the printed milestones (MS 54-84, all 31 read, snapped to the traced trunk road), they replace the
# HIND 1076 readings: milestones_sungkai_pilot.geojson. The count runs from Ipoh, increasing southwards
# (MS 54 S of Sungkai, Trolak bridge ~63.75, Slim road bridge at 76.16, MS 79 Kg S Bil).
def _pilot_perak(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), "milestones_sungkai_pilot.geojson")):
    if not os.path.exists(path):
        return None
    g = json.load(open(path))
    out = [(f["properties"]["ms"], f["geometry"]["coordinates"][1], f["geometry"]["coordinates"][0],
            f"HIND 1035 3B/2 tactical pilot ({f['properties']['conf']}; {f['properties'].get('note', '')[:60]})")
           for f in g["features"] if f["properties"].get("count") == "perak" and f["properties"].get("class") == "ms"]
    return sorted(out) or None


_PK = _pilot_perak()
if _PK:
    PERAK_ANCHORS = _PK + [x for x in PERAK_ANCHORS if x[0] > max(m for m, *_ in _PK)]

KL_ANCHORS = [  # count from Kuala Lumpur, increasing northwards on the trunk road
    (0, 3.1478, 101.6953, "Kuala Lumpur town centre (origin of the count; +-0.5 km)"),
    (8, 3.2450, 101.6600, "HIND 1076 3B label"), (12, 3.2828, 101.6447, "HIND 1076 3B label"),
    (16, 3.3034, 101.6050, "HIND 1076 3B label"), (20, 3.3380, 101.5810, "HIND 1076 3B label"),
    (24, 3.3728, 101.6077, "HIND 1076 3B label"), (27, 3.4097, 101.6283, "HIND 1076 3B label"),
    (36, 3.5360, 101.6320, "HIND 1076 3B label (read at 1x, +-300 m)"), (40, 3.5720, 101.6260, "HIND 1076 3B label (1x)"),
    (44, 3.6126, 101.5875, "HIND 1076 3B label (1x)"), (48, 3.6520, 101.5530, "HIND 1076 3B label (1x)"),
]
