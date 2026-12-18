"""Build front_axes.json (the eight front axes used by build_state.py) by concatenating the roads traced in roads.json.

Each axis is one continuous polyline ordered along the Japanese advance, resampled to ~300 m spacing.
usage: python3 -I map/campaign/make_front_axes.py map/campaign/roads.json map/campaign/front_axes.json
"""
import json
import math
import sys

STEP_KM = 0.3


def km(a, b):
    return math.hypot((b[1] - a[1]) * 111.32 * math.cos(math.radians((a[0] + b[0]) / 2)), (b[0] - a[0]) * 110.54)


def length(pts):
    return sum(km(a, b) for a, b in zip(pts, pts[1:]))


def nearest(line, p):
    return min(range(len(line)), key=lambda i: km(line[i], p))


def resample(pts, step=STEP_KM):
    out, carry = [pts[0]], 0.0
    for a, b in zip(pts, pts[1:]):
        d = km(a, b)
        t = step - carry
        while t <= d:
            f = t / d
            out.append([a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f])
            t += step
        carry = d - (t - step)
    if km(out[-1], pts[-1]) > 0.02:
        out.append(list(pts[-1]))
    return [[round(a, 5), round(b, 5)] for a, b in out]


def main():
    R = json.load(open(sys.argv[1]))
    L = {k: v["line"] for k, v in R.items() if not k.startswith("_")}
    # Segamat - Labis part of the Gemas - Labis road, for the kluang axis
    ts = L["trunk_south"]
    seg_labis = ts[nearest(ts, (2.5084, 102.8124)):]
    parts = {
        "trunk": ("West-coast trunk road, Sadao to Singapore, ordered north to south: Sadao - Bukit Kayu Hitam - Jitra - Alor Star - Gurun - "
                  "Sungei Patani - Bukit Mertajam - Prai - Nibong Tebal - Parit Buntar - Bagan Serai - Taiping - Kuala Kangsar - Sungei Siput - Chemor - "
                  "Ipoh - Kampar - Tapah - Slim River - Tanjong Malim - Rawang - Kuala Lumpur - Seremban - Tampin - Gemas - Segamat - Labis - Yong Peng - "
                  "Ayer Hitam - Kulai - Johore Bahru - Woodlands - Bukit Timah - Singapore. All traced on the HIND tiles; no straight segments "
                  "(Prai/Butterworth ferry not included, Butterworth lies 3 km off the line).",
                  ["trunk_north", "trunk_perak", "trunk_selangor", "trunk_south", "trunk_johore"]),
        "kroh": ("Kroh road Patani - Yala - Betong - Kroh - Grik - Lenggong - Kuala Kangsar, traced on the HIND tiles. The ink is weak "
                 "(mostly a track in the hills); doubtful between Kroh and Grik and Lenggong - Kuala Kangsar.", ["kroh_road"]),
        "kelantan": ("Kota Bharu - Pasir Mas - Tanah Merah - Kuala Krai traced on road ink; Kuala Krai - Gua Musang - Kuala Lipis - Jerantut - Temerloh "
                     "traced on the railway ink (no road there). All traced, no straight segments.", ["kelantan_road"]),
        "pahang": ("Kuantan - Maran - Temerloh - Bentong - Kuala Lumpur, traced on the HIND tiles. Maran - Temerloh is circuitous (x1.3) "
                   "but follows the printed road.", ["pahang_road"]),
        "east_coast": ("Kuantan - Pekan traced; Pekan - Endau STRAIGHT (96 km, no road in 1941: swamp and coast, Endau was reached by sea); "
                       "Endau - Mersing - Jemaluang - Kluang traced.", ["east_coast_road"]),
        "coast": ("West coast road Kuala Selangor - Kapar - Klang - Sepang - Port Dickson - Malacca - Muar - Bakri - Parit Sulong - Batu Pahat - "
                  "Senggarang - Pontian Kechil - Johore Bahru, all traced on the HIND tiles.", ["coast_road"]),
        "kluang": ("Segamat - Labis (traced, shared with the trunk) - Paloh - Kluang - Rengam - Kulai, all traced. The Paloh - Kluang road runs "
                   "beside the railway and its ink is faint. The Yong Peng - Kluang road is traced separately as yong_peng_kluang in roads.json "
                   "but is not part of this single polyline.", [seg_labis, "kluang_road"]),
        "singapore": ("Singapore Island: Ama Keng (Tanjong Murai landing) - Choa Chu Kang - Bukit Panjang - Bukit Timah - city, traced. "
                      "The Jurong Road and Kranji - Woodlands roads are traced separately as jurong_road and kranji_road in roads.json.",
                      ["singapore_west"]),
    }
    out = {"_doc": "Front axes for build_state.py: one continuous polyline [lat, lon] per axis in the direction of the Japanese advance, "
                   "concatenated from the roads in roads.json by make_front_axes.py and resampled to ~300 m. traced_km / straight_km "
                   "split the length by whether the segment follows printed road/railway ink or is a straight link."}
    for name, (desc, items) in parts.items():
        pts, tk, sk = [], 0.0, 0.0
        for it in items:
            if isinstance(it, str):
                line = L[it]
                tk += R[it]["km_traced"]; sk += R[it]["km_straight"]
            else:
                line = it
                tk += length(it)
            if pts and km(pts[-1], line[0]) < 3.0:
                line = line[1:]
            elif pts:
                print("WARNING gap", name, it if isinstance(it, str) else "slice", round(km(pts[-1], line[0]), 2), "km")
            pts += [list(p) for p in line]
        out[name] = {"desc": desc, "pts": resample(pts), "traced_km": round(tk, 1), "straight_km": round(sk, 1)}
        print(name, len(out[name]["pts"]), "pts", out[name]["traced_km"], "traced", out[name]["straight_km"], "straight",
              "path", round(length(out[name]["pts"]), 1))
    json.dump(out, open(sys.argv[2], "w"), indent=0, separators=(",", ":"))


if __name__ == "__main__":
    main()
