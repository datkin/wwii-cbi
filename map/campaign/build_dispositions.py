#!/usr/bin/env python3
"""Writes island_dispositions.csv: where each Commonwealth battalion / brigade stood on Singapore island, 1-15 Feb 1942.

Rows are hand-transcribed from (a) sources/text/reconstructed/oob_1942-02-08.csv (8 Feb reconstruction: unit, sector,
location, with the source column citing Percival / Kirby / Wigmore / Prasad), (b) Wigmore ch. 14-17 and Percival's despatch
(sentence ids = extract/full/seg `<source>:<n>`, the same ids build_state.py cites). Coordinates were read off the HIND 1076
period sheet (z12 tiles, about 38 m/px, 1940s names) or taken from places.csv where that agreed; they are good to about
1-1.5 km at best (the sheet's printed names sit 1 km or so from modern positions), so acc_m is never below 1000 m.

basis:  stated   - the source puts the unit (or its sector / HQ) at a named place at that date
        assigned - the source gives the unit a sector (boundaries); the point is a centre chosen for that sector
        derived  - read from right/left order, an order that was issued, or inherited; low confidence
A row holds from from_date until to_date (blank: until the next row for that unit). Rows before 8 Feb carry the 8 Feb
disposition back to the date in from_date (1 Feb: all troops on the island since 31 Jan, area plan in force); this
is flagged in `note`. Re-run:  python3 map/campaign/build_dispositions.py
"""
import csv
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
YD = 0.9144

# name: (lat, lon, acc_m)
P = {
    "Lim Chu Kang - Sungei Buloh (Kranji to Sarimbun sector)": (1.4337, 103.7087, 3500),
    "Ama Keng (2/18 Bn, 22 Bde HQ just S)": (1.4011, 103.6995, 1500),
    "Sungei Murai - Sungei Berih coast (W of Choa Chu Kang road end)": (1.3856, 103.6778, 3000),
    "Choa Chu Kang village": (1.3731, 103.6818, 1500),
    "Tengah airfield": (1.3820, 103.7100, 2000),
    "44 Bde SW sector, right (Berih-Poyan basin)": (1.3650, 103.6720, 3000),
    "44 Bde SW sector, centre (W coast opposite Jurong)": (1.3467, 103.6663, 3000),
    "44 Bde SW sector, left (Tuas-Penjuru coast, facing S)": (1.3239, 103.6778, 3000),
    "Jurong (44 Bde HQ, SW sector)": (1.3456, 103.7035, 2000),
    "Bulim (Bulim line)": (1.3650, 103.7150, 2500),
    "Keat Hong (Kranji-Jurong line, right sector)": (1.3765, 103.7365, 1500),
    "Bukit Panjang village": (1.3808, 103.7625, 1200),
    "West Bukit Timah (reserve locality)": (1.3500, 103.7520, 2000),
    "Bukit Timah village": (1.3420, 103.7600, 1500),
    "Hillview Estate, Jurong road (8 Aus Div HQ)": (1.3456, 103.7476, 1200),
    "Jurong road near the headwaters of S. Jurong (Kranji-Jurong line, left)": (1.3445, 103.7150, 2500),
    "Singapore Dairy Farm (27 Bde HQ)": (1.3593, 103.7625, 1500),
    "Kampong Kranji (Kranji mouth)": (1.4331, 103.7533, 1500),
    "Causeway entrance, Woodlands": (1.4410, 103.7730, 1500),
    "Woodlands road - Kranji road junction": (1.4260, 103.7570, 1500),
    "Mandai Road village (Causeway sector reserve)": (1.4125, 103.7705, 1800),
    "Bukit Mandai (Mandai road - trunk road)": (1.4040, 103.7750, 1500),
    "Racecourse (Bukit Timah)": (1.3350, 103.7880, 1500),
    "Holland road - Ulu Pandan road junction": (1.3170, 103.7820, 2000),
    "Reformatory road - Ulu Pandan road junction": (1.3210, 103.7680, 1500),
    "Point 85, W of Sleepy Valley Estate (off Jurong road)": (1.3420, 103.7300, 2500),
    "Ayer Raja road": (1.3000, 103.7750, 1500),
    "Kampong Jawa (E bank of S. Jurong)": (1.3180, 103.7350, 1500),
    "Pasir Panjang village": (1.2905, 103.7870, 1500),
    "The Gap, Pasir Panjang ridge": (1.2915, 103.7805, 1200),
    "Buona Vista road (W of Tanglin Halt)": (1.3070, 103.7900, 1500),
    "Alexandra road switch line": (1.2870, 103.8010, 1200),
    "Mount Echo": (1.2965, 103.8075, 1000),
    "Keppel Golf Links": (1.2770, 103.8120, 1500),
    "Tanglin (AIF perimeter, Tanglin Barracks)": (1.3050, 103.8100, 2500),
    "Tyersall": (1.3150, 103.8130, 1500),
    "Farrer road": (1.3170, 103.8070, 1500),
    "Adam Park - Thomson road (55 Bde sector)": (1.3400, 103.8280, 2000),
    "Bukit Timah road at Adam road (54 Bde sector)": (1.3320, 103.8050, 2000),
    "MacRitchie Reservoir, east end": (1.3430, 103.8350, 1500),
    "Chinese cemetery N of Braddell road (53 Bde sector)": (1.3520, 103.8480, 2000),
    "Paya Lebar airstrip - Braddell road (11 Div sector)": (1.3450, 103.8560, 2500),
    "Kallang airfield - Paya Lebar airstrip (2 Malaya Bde sector)": (1.3330, 103.8800, 3000),
    "Bidadari": (1.3400, 103.8700, 1500),
    "Nee Soon": (1.4010, 103.8180, 1800),
    "Nee Soon - Sembawang": (1.4250, 103.8220, 3000),
    "Thomson road S of Nee Soon": (1.3850, 103.8200, 1500),
    "Sembawang airfield": (1.4320, 103.8230, 2500),
    "Naval Base": (1.4550, 103.8300, 2500),
    "Naval Base to Causeway (28 Bde sector)": (1.4500, 103.8050, 3500),
    "E of the Causeway, Johore Strait coast": (1.4460, 103.7800, 1500),
    "Sungei Seletar - Sembawang coast (11 Div right)": (1.4350, 103.8450, 2500),
    "Seletar - Punggol coast (55 Bde sector)": (1.4150, 103.8750, 3000),
    "Punggol - Serangoon coast to Changi (54 Bde sector)": (1.4050, 103.9150, 3500),
    "Island Golf Club - Ang Mo Kio (Upper Thomson road)": (1.3700, 103.8450, 2000),
    "Upper Thomson road at Peirce Reservoir": (1.3600, 103.8300, 2500),
    "Singapore Golf Course - Bukit Brown": (1.3335, 103.8160, 1500),
    "Changi": (1.3900, 103.9900, 2500),
    "Pulau Tekong Besar": (1.4100, 104.0500, 3000),
    "Pengerang": (1.3667, 104.1167, 4000),
    "Singapore Town": (1.2850, 103.8500, 3000),
    "Sime Road (Malaya Command ops HQ)": (1.3450, 103.8350, 1500),
    "Racecourse village (Tomforce, left)": (1.3300, 103.7950, 1500),
    "Bukit Timah road, 2 mi NW of Racecourse (Tomforce attack)": (1.3380, 103.7780, 1500),
}

RECON = "oob_1942-02-08.csv"
rows = []


def R(units, frm, to, place, basis, src, conf, note="", frontage=None):
    if isinstance(units, str):
        units = [units]
    lat, lon, acc = P[place]
    for u in units:
        rows.append(dict(unit_id=u, from_date=frm, to_date=to, place=place, lat=lat, lon=lon, acc_m=acc,
                         frontage_m=round(frontage) if frontage else "", basis=basis, src=src, conf=conf, note=note))


PLAN = "8 Feb plan held back to 1 Feb (all troops on the island from 31 Jan)"
A, B, C = "stated", "assigned", "derived"
F1, F8 = "1942-02-01", "1942-02-08"

# ---------------------------------------------------------------- Western Area, 22 Aus Bde (NW sector), 8 Feb
R("C_2_20AIF", F1, "1942-02-09", "Lim Chu Kang - Sungei Buloh (Kranji to Sarimbun sector)", A, f"wig14:358 wig14:388 perc:3105 {RECON}:L91", "h",
  PLAN + "; right bn, Kranji to Sarimbun, 8,000 yd (Wig) / 7,000 (Kirby fold)", 8000 * YD)
R("C_2_18AIF", F1, "1942-02-09", "Ama Keng (2/18 Bn, 22 Bde HQ just S)", A, f"wig14:388 wig15:33 {RECON}:L89", "h",
  PLAN + "; centre bn, Sarimbun to Murai; bn HQ / perimeter at Ama Keng", 4000 * YD)
R("C_2_19AIF", F1, "1942-02-09", "Sungei Murai - Sungei Berih coast (W of Choa Chu Kang road end)", A, f"wig14:388 wig14:402 wig15:221 {RECON}:L90", "h",
  PLAN + "; left bn, Murai to Berih; overrun / dispersed by 9 Feb (wig15:404)", 4000 * YD)
R("C_22AUSBDE", F1, "1942-02-08", "Ama Keng (2/18 Bn, 22 Bde HQ just S)", A, f"wig14:404 wig14:352 {RECON}:L85", "h",
  PLAN + "; bde HQ a little S of Ama Keng; front 16,000 yd Kranji to Berih", 16000 * YD)
R("C_JINDISF", F1, "1942-02-09", "Tengah airfield", A, f"wig14:405 {RECON}:L93", "h", PLAN + "; withdrawn 11:30 on 9 Feb (wig15:461)")
# 9-13 Feb changes
R("C_22AUSBDE", "1942-02-09", "1942-02-09", "Bulim (Bulim line)", A, "wig15:319 wig15:459 wig15:478", "m", "HQ ordered behind Bulim 06:00; Bulim line from midday")
R("C_2_18AIF", "1942-02-09", "1942-02-09", "Bulim (Bulim line)", A, "wig15:433 wig15:478", "m", "regrouped S of Tengah airfield, then astride the road forward of Bulim, ~330 men")
R("C_MERRETT", "1942-02-09", "1942-02-09", "Bulim (Bulim line)", A, "wig15:464 wig15:490", "m", "Merrett Force (2/19 coy + 2/20 remnant) at Bulim, left of the 2/29")
R("C_MERRETT", "1942-02-10", "1942-02-10", "Point 85, W of Sleepy Valley Estate (off Jurong road)", A, "wig16:262 wig16:315", "m", "ordered to Point 85 for the 10 Feb counter-attack; stopped in the bog W of Reformatory road")
R("C_MERRETT", "1942-02-11", "1942-02-12", "Reformatory road - Ulu Pandan road junction", A, "wig16:337", "m", "fell back to Reformatory road at dawn 11 Feb")
R(["C_22AUSBDE", "C_2_18AIF"], "1942-02-10", "1942-02-10", "Reformatory road - Ulu Pandan road junction", A, "wig16:61 wig16:63 wig16:393 perc:3354", "m",
  "after the Kranji-Jurong line was lost the 22 Bde was told to take Reformatory road; 2/18 W of it between Ulu Pandan and Bukit Timah roads")
R("C_22AUSBDE", "1942-02-11", "1942-02-12", "Holland road - Ulu Pandan road junction", A, "wig16:608 wig16:614 wig16:617", "m",
  "bde HQ moved to Ulu Pandan / Holland road junction; front on Reformatory road, 44 Bde continuing it S")
R("C_2_18AIF", "1942-02-11", "1942-02-11", "Reformatory road - Ulu Pandan road junction", A, "wig16:393 wig16:630", "m", "2/18 on the rise above Reformatory road")
R("C_2_18AIF", "1942-02-12", "1942-02-12", "Holland road - Ulu Pandan road junction", A, "wig16:756", "m", "allowed to redispose to guard the Holland / Buona Vista roads junction")
R(["C_22AUSBDE", "C_2_18AIF", "C_2_19AIF", "C_8AUSDIV", "C_27AUSBDE"], "1942-02-13", "", "Tanglin (AIF perimeter, Tanglin Barracks)", A,
  "wig17:25 wig17:26 wig17:29 wig17:32 wig17:50 perc:3500", "m", "oval AIF perimeter 7 mi round, Holland road axis, div HQ Tanglin Barracks; 2/19 rejoined by Anderson (wig17:27); 27 Bde reassembled (wig17:50)")
# Western Area HQ
R("C_8AUSDIV", F1, "1942-02-10", "Hillview Estate, Jurong road (8 Aus Div HQ)", A, f"wig14:361 {RECON}:L84", "h", PLAN + "; Bennett HQ Hillview Estate, 1,400 yd NW of Bukit Timah village")
# 2/29, ASRB, 27 Bde
R("C_27AUSBDE", F1, "1942-02-09", "Singapore Dairy Farm (27 Bde HQ)", A, f"wig14:384 {RECON}:L95", "h", PLAN + "; Causeway sector (4,000 yd) Causeway to Sungei Kranji; HQ Dairy Farm, E of trunk road, 7 mi back", 4000 * YD)
R("C_2_30AIF", F1, "1942-02-09", "Causeway entrance, Woodlands", A, f"wig14:374 {RECON}:L102", "h", PLAN)
R("C_2_26AIF", F1, "1942-02-09", "Kampong Kranji (Kranji mouth)", A, f"wig14:374 wig15:654 {RECON}:L100", "h", PLAN + "; covering the coast and the mouth of the Kranji")
R("C_2_29AIF", F1, "1942-02-08", "Mandai Road village (Causeway sector reserve)", C, f"wig14:353 wig14:375 {RECON}:L101", "l",
  PLAN + "; div reserve 'in the Causeway sector', rear protection; point is a guess inside the sector")
R("C_27AUSBDE", "1942-02-10", "1942-02-12", "Holland road - Ulu Pandan road junction", A, "wig16:71 wig16:72", "m", "bde HQ opened in the Holland road locality, out of touch with its battalions")
R("C_2_30AIF", "1942-02-10", "1942-02-10", "Bukit Mandai (Mandai road - trunk road)", A, "wig16:73 wig16:220 perc:3347", "h", "withdrawn night 9-10 Feb to Bukit Mandai, E of the Mandai road / trunk road junction")
R("C_2_26AIF", "1942-02-10", "1942-02-10", "Woodlands road - Kranji road junction", A, "wig15:605 wig15:607 perc:3347", "m", "withdrawn S of the Kranji / Woodlands road junction")
R("C_2_30AIF", "1942-02-11", "1942-02-11", "Upper Thomson road at Peirce Reservoir", C, "wig16:545 wig16:554", "l", "broke contact near Bukit Panjang; went E through the catchment to Upper Thomson road")
R("C_2_30AIF", "1942-02-12", "1942-02-12", "Island Golf Club - Ang Mo Kio (Upper Thomson road)", A, "wig16:775 wig16:776 wig17:6", "m", "with 53 Bde covering the Northern Area withdrawal")
R("C_2_26AIF", "1942-02-11", "1942-02-11", "Singapore Golf Course - Bukit Brown", A, "wig16:562 wig16:593", "m", "moved from the Golf Course to Bukit Brown for the night")
R("C_2_26AIF", "1942-02-12", "1942-02-12", "Tyersall", A, "wig16:594", "m", "ordered to Tyersall Park at first light")
R("C_2_29AIF", "1942-02-09", "1942-02-09", "Tengah airfield", A, "wig15:278 wig15:281 wig15:435", "h", "sent to the 22 Bde; at the airfield 07:45 with the Special Reserve Bn")
R("C_2_29AIF", "1942-02-10", "1942-02-10", "Bukit Panjang village", A, "wig16:15 wig16:29 wig16:274", "m", "astride the Choa Chu Kang road extending the 12 Bde line; withdrew by night")
R("C_2_29AIF", "1942-02-11", "1942-02-11", "Bukit Timah village", C, "wig16:430 wig16:437 wig16:449", "l", "part on the trunk road behind Bukit Timah, part with Tomforce at the Racecourse")
R("C_2_29AIF", "1942-02-12", "1942-02-12", "Tanglin (AIF perimeter, Tanglin Barracks)", A, "wig16:722", "m", "rested and refitted in the Tanglin area")
R("C_ASRB", F1, "1942-02-08", "West Bukit Timah (reserve locality)", C, f"wig14:464 wig14:511 {RECON}:L113", "l", PLAN + "; Western Area reserve, place not stated (guessed near area HQ)")
R("C_ASRB", "1942-02-09", "1942-02-09", "Tengah airfield", A, "wig15:278 wig15:281 wig15:338", "m", "ordered to the 22 Bde area, behind the 2/29")
R("C_ASRB", "1942-02-10", "1942-02-10", "West Bukit Timah (reserve locality)", A, "wig16:127 wig16:340 wig15:498", "m", "centre of the Kranji-Jurong line N of West Bukit Timah, astride the Jurong road")
# ---------------------------------------------------------------- 44 Ind Bde SW sector
R("C_44BDE", F1, "1942-02-09", "Jurong (44 Bde HQ, SW sector)", B, f"wig14:355 wig14:359 {RECON}:L103", "m", PLAN + "; SW sector Berih to Jurong, 21,000 yd (Wig) / ~15 mi (Prasad); HQ place not stated", 21000 * YD)
R("C_6_14PJB", F1, "1942-02-09", "44 Bde SW sector, right (Berih-Poyan basin)", B, f"wig14:406 wig14:407 wig15:259 {RECON}:L110", "m", PLAN + "; right, next to the 2/19 Bn")
R("C_6_1PJB", F1, "1942-02-09", "44 Bde SW sector, centre (W coast opposite Jurong)", B, f"wig14:407 {RECON}:L108", "m", PLAN + "; centre")
R("C_7_8PJB", F1, "1942-02-09", "44 Bde SW sector, left (Tuas-Penjuru coast, facing S)", B, f"wig14:407 {RECON}:L109", "m", PLAN + "; left, facing S")
R("C_44BDE", "1942-02-10", "1942-02-10", "Jurong road near the headwaters of S. Jurong (Kranji-Jurong line, left)", A, "wig15:532 wig16:9 wig16:129 perc:3351", "m",
  "withdrew to the Kranji-Jurong line by 22:00 on 9 Feb; 10 Feb morning positions (to be abandoned about midday)")
R("C_6_1PJB", "1942-02-10", "1942-02-10", "Jurong road near the headwaters of S. Jurong (Kranji-Jurong line, left)", A, "wig16:129", "m", "on the Jurong road")
R("C_6_14PJB", "1942-02-10", "1942-02-10", "Kampong Jawa (E bank of S. Jurong)", A, "wig16:9 wig16:129", "m", "farther S, in touch with the 2 Malay Bn at Kampong Jawa")
R("C_7_8PJB", "1942-02-10", "1942-02-10", "Jurong road near the headwaters of S. Jurong (Kranji-Jurong line, left)", C, "wig16:129", "l", "in reserve behind the 6/1")
R(["C_44BDE", "C_6_1PJB", "C_6_14PJB", "C_7_8PJB"], "1942-02-11", "1942-02-12", "Ayer Raja road", A, "wig16:617 wig16:137 perc:3407", "m",
  "after the retirement from the Jurong road, the 44 Bde continued the 22 Bde line S to Ayer Raja road")
R(["C_44BDE", "C_6_1PJB", "C_6_14PJB", "C_7_8PJB"], "1942-02-12", "1942-02-12", "Buona Vista road (W of Tanglin Halt)", A, "wig16:770", "m", "railway bridge over Buona Vista road")
R(["C_44BDE", "C_6_1PJB", "C_6_14PJB", "C_7_8PJB"], "1942-02-13", "1942-02-13", "Buona Vista road (W of Tanglin Halt)", A, "wig17:28 wig16:693 perc:3479", "m", "perimeter sector astride Buona Vista road W of Tanglin Halt")
R(["C_44BDE", "C_6_1PJB", "C_6_14PJB", "C_7_8PJB"], "1942-02-14", "", "Mount Echo", A, "wig17:49 perc:3572", "m", "withdrawn down the railway to Alexandra road then Mount Echo, SE corner of the AIF perimeter")
# ---------------------------------------------------------------- 12 Ind Bde (Command Reserve) and 6/15 Bde
R(["C_12BDE", "C_2ASH", "C_4_19HYD", "C_5_2PJB"], F1, "1942-02-08", "Tyersall", A, f"perc:3115 wig14:256 {RECON}:L4 {RECON}:L5 {RECON}:L6", "h", PLAN + "; Command Reserve")
R(["C_12BDE", "C_2ASH"], "1942-02-09", "1942-02-10", "Keat Hong (Kranji-Jurong line, right sector)", A, "wig15:282 wig15:469 wig15:497 perc:3301", "h",
  "ordered to Keat Hong 08:30 9 Feb; Argylls N of the Choa Chu Kang road, W of Keat Hong")
R("C_4_19HYD", "1942-02-09", "1942-02-09", "Keat Hong (Kranji-Jurong line, right sector)", A, "wig15:497", "m", "S of the Choa Chu Kang road toward West Bukit Timah")
R("C_4_19HYD", "1942-02-10", "1942-02-10", "Bukit Panjang village", A, "wig16:26 wig16:113", "m", "withdrawn 02:00 then held on the Choa Chu Kang road between Bukit Panjang and the Kranji-Jurong line")
R(["C_15BDE", "C_6_15BDE"], F1, "1942-02-04", "Sungei Seletar - Sembawang coast (11 Div right)", C, "prasad:5863 prasad:5864 prasad:5866", "l", "15 Bde on the right of the 11 Div sector until 53 Bde relieved it 'after a few days' (prasad:5867; date assumed)")
R(["C_15BDE", "C_6_15BDE", "C_BRITBN", "C_JATPJB", "C_3_16PJB"], "1942-02-05", "1942-02-08", "Bidadari", A, f"prasad:5867 {RECON}:L59 {RECON}:L60 {RECON}:L61 {RECON}:L62", "h", "Corps reserve at Bidadari (date of the move assumed 5 Feb)")
R(["C_15BDE", "C_6_15BDE", "C_BRITBN", "C_JATPJB", "C_3_16PJB"], "1942-02-09", "1942-02-09", "Racecourse (Bukit Timah)", A, "wig15:501 wig15:506 perc:3311 perc:3335", "m", "6/15 Bde to the Racecourse, under Bennett")
R(["C_15BDE", "C_6_15BDE", "C_BRITBN", "C_JATPJB", "C_3_16PJB"], "1942-02-10", "1942-02-10", "Jurong road near the headwaters of S. Jurong (Kranji-Jurong line, left)", A, "wig16:6 wig16:128 perc:3351 wig16:264", "m", "on the Jurong road, ~4 mi W of Bukit Timah, right of the 44 Bde (it fell back toward Bukit Timah later in the day, wig16:138)")
R(["C_15BDE", "C_6_15BDE", "C_BRITBN", "C_JATPJB", "C_3_16PJB"], "1942-02-11", "1942-02-12", "Reformatory road - Ulu Pandan road junction", A, "wig16:358 perc:3405", "m", "withdrawn across country to Reformatory road")
# ---------------------------------------------------------------- Northern Area, 11 Ind Div
R("C_8BDE", F1, "1942-02-10", "Nee Soon - Sembawang", A, f"prasad:5864 prasad:5866 {RECON}:L37", "h", PLAN + "; 11 Div centre / reserve, Nee Soon-Sembawang")
R(["C_2_10BAL", "C_1_13FFR", "C_2_18GARH"], F1, "1942-02-10", "Nee Soon - Sembawang", A, f"{RECON}:L38 {RECON}:L39 {RECON}:L40", "h", PLAN + "; bns' own places not stated")
R(["C_28BDE"], F1, "1942-02-10", "Naval Base to Causeway (28 Bde sector)", A, f"prasad:5866 {RECON}:L42", "h", PLAN + "; left, Naval Base area up to ~200 yd from the Causeway")
R("C_2_2GR", F1, "1942-02-10", "E of the Causeway, Johore Strait coast", A, f"{RECON}:L48", "m", PLAN + "; extreme left near the Causeway")
R("C_5_14PJB", F1, "1942-02-10", "Naval Base", A, f"{RECON}:L47", "m", PLAN + "; Naval Base area, in reserve from 3-4 Feb (identity with Prasad's 1/14 Punjab uncertain)")
R("C_2_9GR", F1, "1942-02-10", "Naval Base to Causeway (28 Bde sector)", C, f"{RECON}:L49", "l", PLAN + "; right flank of the bde from 3-4 Feb")
R("C_2_1GR", F1, "1942-02-10", "Naval Base to Causeway (28 Bde sector)", C, f"{RECON}:L50", "l", PLAN + "; remnant (nil after Slim River); parent bde sector")
R(["C_53BDE"], "1942-02-05", "1942-02-10", "Sungei Seletar - Sembawang coast (11 Div right)", A, f"prasad:5867 {RECON}:L51", "m", "right of the 11 Div sector; relieved 15 Bde 'after a few days' (date assumed 5 Feb)")
R(["C_8BDE", "C_2_10BAL", "C_1_13FFR", "C_2_18GARH"], "1942-02-11", "1942-02-11", "Nee Soon", A, "wig16:597 wig16:646 perc:3434 perc:3468", "m", "8 Bde line S across the E-W road to Nee Soon")
R("C_28BDE", "1942-02-11", "1942-02-11", "Thomson road S of Nee Soon", A, "wig16:598", "m", "into reserve beside Thomson road S of Nee Soon")
R(["C_28BDE", "C_2_2GR", "C_5_14PJB", "C_2_9GR", "C_2_1GR"], "1942-02-12", "1942-02-12", "Thomson road S of Nee Soon", C, "wig16:598 wig16:775", "l", "reserve beside Thomson road; withdrawing to the perimeter sectors")
R(["C_8BDE", "C_2_10BAL", "C_1_13FFR", "C_2_18GARH"], "1942-02-12", "1942-02-12", "Nee Soon", A, "wig16:646 wig16:774 wig16:775", "m", "2/10 Baluch held the Nee Soon road junction until the withdrawal")
R(["C_8BDE", "C_28BDE", "C_2_10BAL", "C_1_13FFR", "C_2_18GARH", "C_2_2GR", "C_5_14PJB", "C_2_9GR", "C_2_1GR", "C_11DIV"], "1942-02-13", "", "Paya Lebar airstrip - Braddell road (11 Div sector)", A,
  "wig17:28 wig16:693 perc:3479", "m", "perimeter sector: airstrip to a mile W of Woodleigh on Braddell road (11 Div); brigade split within it not stated")
R("C_53BDE", "1942-02-11", "1942-02-11", "Sembawang airfield", A, "wig16:597", "m", "readjusted to face NW covering Sembawang airfield")
R("C_53BDE", "1942-02-12", "1942-02-12", "Thomson road S of Nee Soon", A, "wig16:775 perc:3469", "m", "astride Thomson road a little S of Nee Soon, covering the withdrawal")
R("C_53BDE", "1942-02-13", "", "Chinese cemetery N of Braddell road (53 Bde sector)", A, "wig17:28 wig17:6", "m", "perimeter sector, Chinese cemetery area N of Braddell road")
# ---------------------------------------------------------------- 18 Div
R("C_55BDE", F1, "1942-02-12", "Seletar - Punggol coast (55 Bde sector)", C, f"prasad:5863 prasad:5864 {RECON}:L80", "l", PLAN + "; left of the 18 Div sector (Changi to Seletar); 'right/left' read as E/W; Prasad's '5th Bde' read as 55th")
R(["C_1CAMB", "C_1_5SHERW"], F1, "1942-02-10", "Seletar - Punggol coast (55 Bde sector)", C, f"{RECON}:L82 {RECON}:L83", "l", PLAN + "; battalions of 55 Bde, own places not stated")
R("C_5BEDS", F1, "1942-02-10", "Seletar - Punggol coast (55 Bde sector)", C, f"{RECON}:L81", "l", PLAN + "; battalion of 55 Bde")
R("C_5BEDS", "1942-02-11", "1942-02-13", "Ayer Raja road", A, "wig16:618 wig17:46", "m", "with 1 Malaya Bde, Pasir Panjang line (less two companies)")
R("C_5BEDS", "1942-02-14", "", "Keppel Golf Links", A, "wig17:288", "m", "withdrew with the Loyals and Malay Bn to the Keppel Golf Links line")
R(["C_54BDE", "C_4NORF", "C_4SUFF", "C_5SUFF"], F1, "1942-02-12", "Punggol - Serangoon coast to Changi (54 Bde sector)", C, f"prasad:5863 {RECON}:L72", "l", PLAN + "; right of the 18 Div sector")
R(["C_1_5SHERW", "C_18RECON", "C_TOM"], "1942-02-11", "1942-02-11", "Bukit Timah road, 2 mi NW of Racecourse (Tomforce attack)", A, "perc:3400 wig16:456 wig16:437", "m", "Tomforce moved up the Bukit Timah road at 06:30 to retake the village (positions are approximate)")
R(["C_1_5SHERW", "C_18RECON", "C_TOM"], "1942-02-12", "1942-02-12", "Racecourse village (Tomforce, left)", A, "wig16:449 perc:3428", "m", "withdrew in the afternoon of 11 Feb to cover the Racecourse and Racecourse village; line Adam / Farrer roads by the 12th (wig16:659)")
R("C_MASSY", "1942-02-11", "1942-02-12", "MacRitchie Reservoir, east end", A, "wig16:472 wig16:606 perc:3423", "h", "Massy Force at the E end of MacRitchie, then reservoir to the N end of the Racecourse")
R(["C_55BDE", "C_MASSY", "C_1CAMB", "C_1_5SHERW"], "1942-02-13", "", "Adam Park - Thomson road (55 Bde sector)", A, "wig17:28 wig16:693 perc:3456", "m", "perimeter: Thomson road to Adam Park, 55 Bde incl. Massy Force")
R(["C_54BDE", "C_4NORF", "C_4SUFF", "C_5SUFF", "C_18RECON", "C_TOM"], "1942-02-13", "", "Bukit Timah road at Adam road (54 Bde sector)", A, "wig17:28 wig16:693", "m", "perimeter: astride Bukit Timah road, 54 Bde and Tomforce remnants")
# ---------------------------------------------------------------- Southern Area
R(["C_1MALAYABDE", "C_2LOYALS", "C_1MALAY", "C_MALAYREGT"], F1, "1942-02-09", "Pasir Panjang village", B, f"prasad:5873 prasad:5877 wig14:252 {RECON}:L9 {RECON}:L10 {RECON}:L11", "m",
  PLAN + "; right: W of Singapore Town to the Sungei Jurong; bn places not stated")
R("C_2MALAY", F1, "1942-02-09", "Kampong Jawa (E bank of S. Jurong)", C, f"{RECON}:L12 wig16:9", "l", PLAN + "; 'right' end of the sector at the Sungei Jurong; stated at Kampong Jawa on 10 Feb")
R(["C_2MALAY"], "1942-02-10", "1942-02-10", "Kampong Jawa (E bank of S. Jurong)", A, "wig16:9 wig16:129", "m", "left of the 44 Bde at Kampong Jawa")
R(["C_1MALAYABDE", "C_2LOYALS", "C_1MALAY", "C_MALAYREGT"], "1942-02-10", "1942-02-10", "Pasir Panjang village", A, "wig16:141", "m", "bde right flank uncovered: 2 Malay withdrawn to Pasir Panjang later on the 10th, outposts at the Pandan bridge")
R(["C_1MALAYABDE", "C_2LOYALS", "C_1MALAY", "C_MALAYREGT", "C_2MALAY"], "1942-02-11", "1942-02-12", "Ayer Raja road", A, "wig16:617 wig16:618", "m", "Ayer Raja road to the coast at Pasir Panjang")
R(["C_1MALAYABDE", "C_2LOYALS", "C_1MALAY", "C_MALAYREGT", "C_2MALAY"], "1942-02-13", "1942-02-13", "The Gap, Pasir Panjang ridge", A, "wig17:28 wig17:45 wig17:46 perc:3494", "m", "Pasir Panjang ridge; night withdrawal to the Alexandra switch line")
R(["C_1MALAYABDE", "C_2LOYALS", "C_1MALAY", "C_MALAYREGT", "C_2MALAY"], "1942-02-14", "", "Keppel Golf Links", A, "wig17:47 wig17:288", "m", "Alexandra switch line, then the Keppel Golf Links line")
R(["C_2MALAYABDE"], F1, "1942-02-12", "Changi", A, f"prasad:5877 {RECON}:L14", "h", PLAN + "; left: Changi, Pengerang, Tekong")
R(["C_5_11SIKH", "C_1MANCH"], F1, "1942-02-12", "Changi", A, f"{RECON}:L17 {RECON}:L15", "m", PLAN)
R("C_2_12FF", F1, "1942-02-12", "Changi", C, f"{RECON}:L17", "l", PLAN + "; the amalgamated 5/11 Sikhs + 2/12 FF element of 150 (6 Feb)")
R("C_2_17DOG", F1, "", "Pulau Tekong Besar", A, f"perc:3124 {RECON}:L18", "h", PLAN)
R("C_1MYSISF", F1, "", "Pengerang", A, f"perc:3123 {RECON}:L19", "m", PLAN + "; 'one ISF battalion' (Mysore per Kirby fold)")
R(["C_2MALAYABDE", "C_5_11SIKH", "C_1MANCH"], "1942-02-13", "", "Kallang airfield - Paya Lebar airstrip (2 Malaya Bde sector)", A, "wig17:28 wig16:693 wig16:778", "m", "Changi area evacuated; perimeter sector Kallang airfield to Paya Lebar airstrip")
R("C_2GORDON", F1, "1942-02-10", "Changi", A, f"{RECON}:L16 wig16:465", "m", PLAN)
R("C_2GORDON", "1942-02-11", "1942-02-12", "Tanglin (AIF perimeter, Tanglin Barracks)", A, "perc:3411 wig16:465", "m", "ordered from Changi to the Tanglin area under Bennett")
R("C_2GORDON", "1942-02-13", "", "Farrer road", A, "wig17:28 wig17:52", "m", "Farrer road sector, the only non-Australian unit in the AIF perimeter")
R(["C_SSVF", "C_2SSVFBDE"], F1, "", "Singapore Town", A, f"prasad:5877 {RECON}:L21 {RECON}:L24", "m", PLAN + "; centre: Singapore Town area, static")
R("C_MALAYA", F1, "", "Sime Road (Malaya Command ops HQ)", A, f"wig14:277 {RECON}:L2", "h", "operational HQ Sime Road")


def main():
    sents = {}
    for f in glob.glob(os.path.join(ROOT, "extract", "full", "seg", "*.sents.jsonl")):
        s = os.path.basename(f).split(".")[0].rsplit("_", 1)[0]
        for ln in open(f):
            r = json.loads(ln)
            sents[f"{s}:{r['n']}"] = 1
    units = {r["id"] for r in csv.DictReader(open(os.path.join(ROOT, "units", "units.csv")))}
    bad = []
    seen = set()
    out = []
    for r in rows:
        if r["unit_id"] not in units:
            bad.append(("unit", r["unit_id"]))
        for t in r["src"].split():
            if ":L" in t:
                continue
            if t not in sents:
                bad.append(("sentence", t))
        key = (r["unit_id"], r["from_date"])
        if key in seen:
            bad.append(("dup", key))
        seen.add(key)
        out.append(r)
    if bad:
        raise SystemExit("bad rows: %s" % sorted(set(map(str, bad))))
    out.sort(key=lambda r: (r["unit_id"], r["from_date"]))
    cols = ["unit_id", "from_date", "to_date", "place", "lat", "lon", "acc_m", "frontage_m", "basis", "src", "conf", "note"]
    with open(os.path.join(HERE, "island_dispositions.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, cols)
        w.writeheader()
        for r in out:
            r = dict(r, src=r["src"].replace(" ", "; "))
            w.writerow(r)
    print(len(out), "rows,", len({r["unit_id"] for r in out}), "units")


if __name__ == "__main__":
    main()
