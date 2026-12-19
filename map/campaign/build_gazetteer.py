"""Build map/campaign/gazetteer.csv: every place string in the input .jsonl files -> lat, lon, method, accuracy.

usage: python3 map/campaign/build_gazetteer.py extract/pilot/gold_*.jsonl [--out map/campaign/gazetteer.csv]

Methods (column `method`):
  hind       read by eye off the georeferenced HIND 1076 tiles (cache/maps/tiles, z12 crops with a lat/lon grid)
  modern     modern town coordinates from general knowledge, not checked against the period map
  ms_perak   milestone on the trunk road, Perak count (from Ipoh, increasing south), interpolated between printed
             milestones on HIND 1076 and Kirby Map 16's Slim River Bridge = MS 76 (geo.PERAK_ANCHORS)
  ms_kl      milestone counted from Kuala Lumpur; on the trunk road interpolated between printed milestones
             (geo.KL_ANCHORS), on other roads by traced map chainage from Kuala Lumpur
  road_offset  a stated distance along a traced road from a known point ("seven miles west of Gemas")
  offset     a stated distance and direction from a known point, straight line
  mid        midpoint of several places named together ("Klang and Port Swettenham"); accuracy includes the spread
  context    the string is generic ("the bridge", "the town"); resolved only for records citing the given sentences
  unresolved no position; note says why
Accuracy (acc_m) is an honest radius: where the unit could be given the text, not only where the point is.
A NOTE ON THE MILESTONE COUNT: the task brief said Kuala Lumpur is MS 0 for the Slim River milestones. It is not:
the HIND 1076 sheet prints MS 56 at Sungkai rising to MS 88 at Tanjong Malim, and Kirby Map 16 has Tanjong Malim
11 miles beyond MS 79, so the Slim River milestones count from Ipoh. South of Tanjong Malim (Selangor) the printed
count runs from Kuala Lumpur (MS 20 by Rawang, MS 27 by Serendah). Both counts are implemented.
"""
import argparse
import csv
import glob
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import MILE, KL_ANCHORS, PERAK_ANCHORS, MilestoneCount, hav, load_roads, midpoint, offset  # noqa: E402

PLACE_KEYS = ("pl", "fr", "via", "loc")

# name: (lat, lon, method, acc_m, note)
BASE = {
    "Tapah": (4.197, 101.262, "hind", 500, ""), "Bidor": (4.113, 101.285, "hind", 500, ""),
    "Sungkai": (3.995, 101.310, "hind", 500, ""), "Trolak": (3.895, 101.383, "hind", 400, "village; Kirby Map 16 puts Trolak at MS 63.5"),
    "Slim River station": (3.8275, 101.405, "hind", 400, "Slim River R.S. on HIND; Kirby Map 16 'Kg Slim and Slim River Station (MS 70)'"),
    "Slim River Bridge": (3.8508, 101.4800, "hind", 200, "trunk road crossing of S. Slim at 'Slim' village; Kirby Map 16 MS 76"),
    "Slim village": (3.853, 101.481, "hind", 500, "HIND 'Slim' (PS HB CH PTO) at the Slim River Bridge"),
    "Behrang": (3.756, 101.4957, "hind", 500, ""), "Tanjong Malim": (3.686, 101.520, "hind", 400, ""),
    "Kalumpang": (3.6486, 101.5516, "hind", 400, ""), "Kerling": (3.600, 101.598, "hind", 400, ""),
    "Kuala Kubu Bharu": (3.567, 101.655, "hind", 600, "HIND 'K Kubu Bahru'"), "Rasa": (3.500, 101.636, "hind", 400, ""),
    "Batang Kali": (3.470, 101.645, "hind", 500, ""), "Ulu Yam": (3.4548, 101.6358, "hind", 600, "Ulu Yam Lama"),
    "Serendah": (3.373, 101.610, "hind", 400, ""), "S. Choh": (3.352, 101.588, "hind", 600, "Simpang S. Choh on the trunk road (S. Choh village is 1.5 km W)"),
    "Rawang": (3.322, 101.577, "hind", 400, ""), "Kanching": (3.300, 101.625, "hind", 1500, "Kanching (Templer Park) defile on the Rawang-KL road, about MS 13-15"),
    "Kuang": (3.262, 101.553, "hind", 500, ""), "Batu Arang": (3.324, 101.465, "hind", 600, ""),
    "Batang Berjuntai": (3.365, 101.410, "hind", 600, ""), "Kapar": (3.137, 101.360, "hind", 600, ""),
    "Jeram": (3.219, 101.329, "hind", 600, ""), "Kepong": (3.223, 101.620, "hind", 600, ""),
    "Sungei Buloh": (3.204, 101.575, "hind", 600, "S. Buloh cross-roads"), "Batu Caves": (3.240, 101.684, "hind", 600, ""),
    "Kuala Lumpur": (3.148, 101.695, "hind", 1000, ""), "Batu Tiga": (3.062, 101.571, "hind", 600, ""),
    "Cheras": (3.052, 101.719, "hind", 800, ""), "Kajang": (2.993, 101.789, "hind", 600, ""),
    "Mantin": (2.829, 101.918, "hind", 600, ""), "Mantin Pass": (2.785, 101.922, "hind", 1000, "Setul Pass, the defile between Mantin and Seremban"),
    "Seremban": (2.733, 101.945, "hind", 800, ""), "Labu": (2.735, 101.815, "hind", 1500, "Labu R.S. / Kg Labu"),
    "Sepang": (2.690, 101.745, "hind", 600, ""), "Port Dickson": (2.522, 101.796, "hind", 600, ""),
    "Tampin": (2.478, 102.235, "hind", 600, ""), "Kendong": (2.510, 102.190, "hind", 1500, "Kg Kendong (the 'Kendong Gate' road junction)"),
    "Alor Gajah": (2.393, 102.215, "hind", 600, ""), "Jasin": (2.310, 102.394, "hind", 700, ""),
    "Gemas": (2.580, 102.600, "hind", 500, ""), "Batu Anam": (2.580, 102.706, "hind", 600, ""),
    "Buloh Kasap": (2.551, 102.765, "hind", 600, ""), "Segamat": (2.5084, 102.8124, "hind", 600, ""),
    "Jementah": (2.450, 102.700, "hind", 800, ""), "Ayer Kuning": (2.506, 102.493, "hind", 800, ""),
    "Labis": (2.393, 103.036, "hind", 800, ""), "Chaah": (2.264, 103.080, "hind", 1000, ""),
    "Kg Dingkil": (2.856, 101.678, "hind", 800, ""), "Salak": (2.753, 101.763, "hind", 1000, "Kg Salak"),
    "Tangkak": (2.280, 102.560, "hind", 1000, ""),
    "Kuala Selangor": (3.340, 101.252, "modern", 1500, "the JM-54 'SELANGOR'"), "Klang": (3.044, 101.446, "modern", 1000, ""),
    "Port Swettenham": (3.000, 101.392, "modern", 1500, "modern Port Klang"), "Morib": (2.753, 101.443, "modern", 1500, ""),
    "Telok Datok": (2.820, 101.500, "modern", 2000, ""), "Batu Laut": (2.700, 101.440, "modern", 3000, ""),
    "Puchong": (3.030, 101.620, "modern", 2000, ""), "Malacca": (2.196, 102.248, "modern", 1500, ""),
    "Muar": (2.045, 102.568, "modern", 1500, ""), "Batu Pahat": (1.850, 102.930, "modern", 1500, ""),
    "Kluang": (2.030, 103.320, "modern", 1500, ""), "Rengam": (1.880, 103.390, "modern", 2000, ""),
    "Kahang": (2.240, 103.530, "modern", 2000, ""), "Mersing": (2.430, 103.840, "modern", 1500, ""),
    "Endau": (2.650, 103.620, "modern", 2000, ""), "Johore Bahru": (1.460, 103.760, "modern", 1500, ""),
    "Pontian Kechil": (1.485, 103.390, "modern", 2000, ""), "Kota Tinggi": (1.730, 103.900, "modern", 2000, ""),
    "Singapore": (1.290, 103.850, "modern", 5000, "town"), "Kuala Pilah": (2.740, 102.250, "modern", 1500, ""),
    "Bentong": (3.520, 101.910, "modern", 1500, ""), "Raub": (3.790, 101.860, "modern", 1500, ""),
    "Jerantut": (3.940, 102.360, "modern", 2000, ""), "Temerloh": (3.450, 102.420, "modern", 2000, ""),
    "Kuantan": (3.810, 103.330, "modern", 2000, ""), "Ipoh": (4.597, 101.090, "modern", 1500, ""),
    "Taiping": (4.850, 100.740, "modern", 1500, ""), "Telok Anson": (4.025, 101.020, "modern", 1500, "modern Teluk Intan"),
    "Kota Bharu": (6.130, 102.240, "modern", 2000, ""), "Singora": (7.200, 100.600, "modern", 3000, "Songkhla"),
    "Tanah Merah": (5.810, 102.150, "modern", 2000, ""), "Kemaman": (4.230, 103.420, "modern", 2000, ""),
    "Yong Peng": (2.010, 103.060, "modern", 2000, ""), "Mount Ophir": (2.373, 102.607, "modern", 2000, "Gunung Ledang"),
    "Hutan Melintang": (3.880, 100.930, "modern", 3000, "JM-54 'MENINTAM' read as Hutan Melintang (Bernam estuary): a guess"),
    "Rantau": (2.580, 101.970, "modern", 4000, "JM-54 'RANSU (TN-?)' read as Rantau: a guess"),
    "Durian Tipus": (2.930, 102.070, "modern", 4000, ""), "The Gap": (3.690, 101.740, "modern", 2000, "the Gap below Fraser's Hill"),
    "Kluang airfield": (2.040, 103.310, "modern", 1500, ""),
}

# The pattern table: (regex on the lower-cased string, spec). First match wins.
#   ("pt", base[, acc, note])  ("ms", count, ms, acc, note)  ("roff", road, base, miles, acc, note)
#   ("off", base, bearing, metres, acc, note)  ("mid", [bases], note)  ("unres", note)
P = []
def r(rx, *spec):
    P.append((rx, spec))

# --- milestones and the Slim River battlefield (Perak count) ---
r(r"^between milestones 61 and 62$", "ms", "perak", 61.5, 800, "")
r(r"^just north of milestone 61$", "ms", "perak", 60.8, 600, "")
r(r"^check position at milestone 65$", "ms", "perak", 65, 500, "")
r(r"^milestone (6\d|7\d|8\d)$", "ms", "perak", None, 600, "Slim River sector milestone: Perak count")
r(r"^milestone 22, just north of s\. choh village$", "ms", "kl", 22, 700, "")
r(r"^milestone 27 on the s\. buloh road$", "msroad", "buloh_road", 27, 2500, "KL count on the Sungei Buloh road; map chainage, no printed anchors read")
r(r"^milestone 20$", "msroad", "klang_road", 20, 2500, "KL count on the Klang road (2/9 Jat ambushed withdrawing from Klang to Batu Tiga); map chainage")
r(r"trolak bridge", "ms", "perak", 63.5, 500, "Kirby Map 16: Trolak bridge, MS 63.5")
r(r"^about three miles south of trolak$", "ms", "perak", 66.5, 1000, "Trolak MS 63.5 + 3")
r(r"^(?:the )?trolak sector$", "ms", "perak", 62.5, 3000, "12 Bde sector MS 59.5-65 (Kirby Map 16); centre")
r(r"^trolak$", "pt", "Trolak")
r(r"^(?:the )?slim river sector$", "ms", "perak", 72, 4000, "28 Bde sector MS 68-77 (Kirby Map 16); centre")
r(r"^trolak-slim river area$|^intermediate delaying position covering the slim river crossings$", "ms", "perak", 67, 7000, "the Trolak-Slim position, MS 60-77; centre")
r(r"cluny", "ms", "perak", 73, 1500, "Kirby Map 16: Cluny Estate at MS 73")
r(r"^about one mile north of kampong slim$", "ms", "perak", 69, 700, "Kg Slim MS 70 - 1")
r(r"^a hill near the road east of kampong slim$", "ms", "perak", 71, 1200, "")
r(r"^(?:near |the )?kampong slim(?: area)?$", "ms", "perak", 70, 1000, "Kirby Map 16: Kg Slim MS 70")
r(r"^harbours near slim river village$", "ms", "perak", 70, 2000, "")
r(r"^junction of the main road with the loop road near the slim river railway station$", "off", "Slim River station", 300, 700, 800, "loop road junction W of the station (HIND)")
r(r"^slim river railway station$|^2/2 gurkha near slim river$|^from the bridge over the bernam river to the slim river railway station$", "pt", "Slim River station", 2000, "")
r(r"^(?:the )?slim river bridge$|^the bridge at (?:the )?slim(?: river)?$", "pt", "Slim River Bridge")
r(r"^a point two miles south of slim$", "ms", "perak", 78, 800, "Slim River Bridge MS 76 + 2 (Kirby: two miles beyond the bridge)")
r(r"^about a mile from the slim river$", "ms", "perak", 68, 1000, "Kirby Map 16: 5/14 Punjab overrun at MS 68, 7.35 am")
r(r"^slim$|^the slim vicinity$", "pt", "Slim village", 1500, "JM-54 'SLIM'")
r(r"^slim river(?: area| position)?$|^slim river$|^the slim river$", "ms", "perak", 72, 5000, "Slim River area (MS 68-77)")
r(r"^slim river and kuala kubu$", "mid", ["Slim village", "Kuala Kubu Bharu"], "")
r(r"^the road north of tanjong malim$", "ms", "perak", 88, 2000, "")
r(r"^the bridge in southern tanjong malim$", "off", "Tanjong Malim", 160, 500, 500, "Bernam bridge at the south edge of the town")
r(r"^(?:up to |11th divisional headquarters at )?tanjong malim$", "pt", "Tanjong Malim")
r(r"^north of kuala kubu$", "off", "Kuala Kubu Bharu", 340, 2500, 3000, "")
r(r"^kuala kubu(?: balu)?$", "pt", "Kuala Kubu Bharu", 1000, "JM-54 'KUALA KUBU BALU'; Kirby's 'Kuala Kubu'")
r(r"^rasa$", "pt", "Rasa")
r(r"^batanikari$", "pt", "Batang Kali", 1500, "JM-54 'BATANIKARI [sic?]' read as Batang Kali (between Rasa and Serendah in the list)")
r(r"^ulu yam$", "pt", "Ulu Yam")
r(r"^seremdan$", "pt", "Serendah", 2000, "JM-54 'SEREMDAN [sic?]', fighting 9-10 Jan between Batang Kali and Rawang: Serendah, not Seremban")
r(r"^(?:the bridge across the )?serendah river$", "ms", "kl", 25, 1000, "Serendah river crossing just N of Serendah")
r(r"^approximately one mile behind serendah village$|^main serendah position$", "ms", "kl", 23, 1000, "Serendah (MS 24) - 1 mile")
r(r"^serendah$", "pt", "Serendah")
r(r"^s\. [cg]hoh$", "pt", "S. Choh")
r(r"^(?:the )?rawang(?: river)?$", "pt", "Rawang", 800, "")
r(r"^the kanchin pass$", "pt", "Kanching")
r(r"^the road junction six miles west of rawang and east of batu arang$", "off", "Rawang", 265, 6 * MILE * 0.85, 1500, "6 road miles W of Rawang; straight-line distance taken as 0.85 of road distance")
r(r"^the road junction on the socfin road, five miles west of rawang$", "off", "Rawang", 265, 5 * MILE * 0.85, 1500, "")
r(r"^the batu arang road junction on the batang berjuntai road$", "off", "Batu Arang", 330, 1500, 1500, "")
r(r"^(?:the )?batu arang(?: area)?$", "pt", "Batu Arang", 2500, "")
r(r"^socfin estate$", "off", "Batu Arang", 90, 3000, 3000, "Socfin estate between Batu Arang and Rawang (on the 'Socfin road'); a reading")
r(r"^(?:the )?batang berjun[lt]ai(?: position)?$|^bantang berjuntai$", "pt", "Batang Berjuntai", 1500, "")
r(r"^north of batang berjuntai$", "off", "Batang Berjuntai", 0, 2000, 2500, "")
r(r"^(?:the )?selangor river$", "pt", "Batang Berjuntai", 3000, "Ichikawa Det crossed the Selangor River beyond Batang Berjuntai")
r(r"^(?:the north bank of the )?sungei selangor$", "off", "Kuala Selangor", 0, 1500, 3000, "Selangor estuary at Kuala Selangor")
r(r"^the road junction north of the river$", "off", "Kuala Selangor", 0, 2500, 3000, "kirby 4738: north of the Selangor at Kuala Selangor")
r(r"^kuang(?: road junction)?$", "pt", "Kuang")
r(r"^s\. buloh cross-roads$", "pt", "Sungei Buloh")
r(r"^batu caves$", "pt", "Batu Caves")
r(r"^kuala.?lumpur$|^the federal capital$|^main road bridge in the capital town$", "pt", "Kuala Lumpur")
r(r"^kajian$|^kajang$|^the kajian area$", "pt", "Kajang", 1500, "JM-54 'KAJIAN' = Kajang")
r(r"^cheras$", "pt", "Cheras")
r(r"^kualapar and cheras$", "pt", "Cheras", 3000, "'KUALAPAR' unidentified; Cheras only")
r(r"^klang bridge$|^the bridge over the river at klang$|^the bridges of the klang river$", "pt", "Klang", 800, "Klang river bridge at Klang")
r(r"^a position about three miles north of klang$", "off", "Klang", 0, 3 * MILE, 2000, "")
r(r"^slightly to the north of klang$", "off", "Klang", 0, 1500, 2000, "")
r(r"^klang$", "pt", "Klang")
r(r"^klang and port swettenham$", "mid", ["Klang", "Port Swettenham"], "")
r(r"^port swettenham$|^near port swettenham$", "pt", "Port Swettenham")
r(r"^the port swettenham-kuala lumpur road$", "off", "Batu Tiga", 180, 3000, 8000, "'south of the Port Swettenham-KL road'; placed S of Batu Tiga")
r(r"^west of batu tiga$", "off", "Batu Tiga", 270, 2000, 2500, "")
r(r"^batu tiga$", "pt", "Batu Tiga")
r(r"^kapar$|^the road from kapar$", "pt", "Kapar", 1500, "")
r(r"^jeram$", "pt", "Jeram")
r(r"^(?:kuala )?selangor$", "pt", "Kuala Selangor", 1500, "JM-54 'SELANGOR' = Kuala Selangor")
r(r"^menintam$", "pt", "Hutan Melintang")
r(r"^morib$", "pt", "Morib")
r(r"^sepang$|^sepan$|^the sepang area$", "pt", "Sepang", 2000, "")
r(r"^the line of the sepang river$|^the seban river$", "pt", "Sepang", 5000, "the Sepang river line; JM-54 'SEBAN' read as Sepang")
r(r"^port dickson$|^positions covering port dickson$", "pt", "Port Dickson", 3000, "")
r(r"^port dickson and sepang$|^sepang and port dickson$", "mid", ["Port Dickson", "Sepang"], "")
r(r"^seremban and port dickson$|^seremban-port dickson$", "mid", ["Seremban", "Port Dickson"], "")
r(r"^seremban$|^the area of seremban$", "pt", "Seremban", 2000, "")
r(r"^(?:the )?mantin(?: \(setul\))? pass$", "pt", "Mantin Pass")
r(r"^mantin$", "pt", "Mantin")
r(r"^labu$|^the labu area west of seremban$", "pt", "Labu", 2500, "")
r(r"^kg\. dingkil and salak$", "mid", ["Kg Dingkil", "Salak"], "")
r(r"^tampi[an]$|^tungpin$|^fungpin$", "pt", "Tampin", 800, "'TUNGPIN'/'Tampia' = Tampin")
r(r"^kendong gate road junction$", "pt", "Kendong")
r(r"^the level crossing on kendong gate-alor gajah road$", "mid", ["Kendong", "Alor Gajah"], "")
r(r"^(?:the )?alor gajah(?: area)?$", "pt", "Alor Gajah", 2000, "")
r(r"^tampin and malacca$|^tampin-alor gajah-malacca$", "mid", ["Tampin", "Malacca"], "")
r(r"^malacca$|^a position covering malacca$|^the coast road thru the vicinity of malacca$", "pt", "Malacca", 3000, "")
r(r"^malacca-jasin area$", "mid", ["Malacca", "Jasin"], "")
r(r"^jasin$", "pt", "Jasin")
r(r"^ransu$", "pt", "Rantau")
r(r"^ayer kuning$", "pt", "Ayer Kuning")
# Gemas front
r(r"gemencheh|theka besar", "roff", "trunk", "Gemas", -7, 800, "Gemencheh bridge: 'about seven miles west of Gemas' (Wigmore); JM-54's THEKA BESAR bridge '10 kilo west of GEMAS' taken as the same bridge")
r(r"^a bridge over a small river some three miles west of 2/30th", "roff", "trunk", "Gemas", -7, 800, "the Gemencheh bridge (Kirby: three miles W of the 2/30th's position, itself 3-4 mi W of Gemas)")
r(r"^a point 15km\. west of gemas$", "roff", "trunk", "Gemas", -15 / 1.609344, 1500, "")
r(r"^on the trunk road three miles west of gemas$", "roff", "trunk", "Gemas", -3, 800, "")
r(r"^the road west of gemas$", "roff", "trunk", "Gemas", -3, 3000, "")
r(r"^(?:the trunk road near )?gemas$", "pt", "Gemas", 1500, "")
r(r"^the paya lang estate, north of the trunk road, and between gemas and batu anam$", "mid", ["Gemas", "Batu Anam"], "offset ~1 km N of the road")
r(r"^between batu anam and gemas$", "mid", ["Gemas", "Batu Anam"], "")
r(r"^27th brigade's position covering batu anam$", "roff", "trunk", "Batu Anam", -2, 2000, "")
r(r"^(?:the trunk road near )?batu anam$", "pt", "Batu Anam", 1500, "")
r(r"^between batu anam and buloh kasap$", "mid", ["Batu Anam", "Buloh Kasap"], "")
r(r"^buloh kasap", "pt", "Buloh Kasap")
r(r"^bridge over sungei muar four miles west of segamat on the road to jementah$", "off", "Segamat", 250, 4 * MILE * 0.85, 1500, "")
r(r"^the junction of the roads batu anam to jementah and segamat to jementah$", "off", "Jementah", 20, 2500, 2500, "")
r(r"^the segamat-malacca road$", "mid", ["Segamat", "Jementah"], "22 Bde astride the road W of Segamat")
r(r"^segamat$|^the segamat area$", "pt", "Segamat", 2000, "")
r(r"^jementah$", "pt", "Jementah")
r(r"^labis$", "pt", "Labis")
r(r"^the socfin estate at chaah near labis$", "pt", "Chaah", 3000, "")
r(r"^labis and yonpen", "mid", ["Labis", "Yong Peng"], "")
r(r"^kluang$|^the kluang aerodrome$", "pt", "Kluang", 2000, "")
r(r"^(?:the )?(?:kluang-rengam|rengam-kluang) area$", "mid", ["Kluang", "Rengam"], "")
r(r"^rengam$", "pt", "Rengam")
r(r"^kahang$", "pt", "Kahang")
r(r"^kluang and gemas$", "mid", ["Kluang", "Gemas"], "two places 70 km apart: not a position")
r(r"^(?:the main coast road at )?muar$|^west of river muar$|^the muar river$", "pt", "Muar", 3000, "")
r(r"^batu pahat$|^bara pahat$", "pt", "Batu Pahat", 2000, "")
r(r"^the area south of batu pahat$", "off", "Batu Pahat", 160, 8000, 8000, "")
r(r"^pontian kechil$", "pt", "Pontian Kechil")
r(r"^johore bahru$", "pt", "Johore Bahru")
r(r"^(?:the )?kota tinggi(?: area)?$", "pt", "Kota Tinggi", 3000, "")
r(r"^mersing$", "pt", "Mersing")
r(r"^endau$", "pt", "Endau")
r(r"^yonpen", "pt", "Yong Peng")
r(r"^bentong$", "pt", "Bentong")
r(r"^kuala pilah$", "pt", "Kuala Pilah")
r(r"^bentong, kuala pilah and tampin$", "unres", "route list, not a position")
r(r"^bentong-durian tipus$", "mid", ["Bentong", "Durian Tipus"], "")
r(r"^from the gap to raub$", "mid", ["The Gap", "Raub"], "")
r(r"^the crossings over the pahang at jerantut and temerloh$", "mid", ["Jerantut", "Temerloh"], "two crossings 55 km apart")
r(r"^kuantan$|^the northern area of kuantan$", "pt", "Kuantan", 3000, "")
r(r"^kemaman$", "pt", "Kemaman")
r(r"^ipoh$", "pt", "Ipoh")
r(r"^taiping$", "pt", "Taiping")
r(r"^telok anson$", "pt", "Telok Anson")
r(r"^tapar and bidor$", "mid", ["Tapah", "Bidor"], "JM-54 'TAPAR' = Tapah")
r(r"^bidor and selangor road$", "pt", "Bidor", 3000, "start of the Bidor-Selangor road")
r(r"^sungkei$|^the southern side of sungkei river$", "pt", "Sungkai", 1500, "JM-54 'SUNGKEI' = Sungkai")
r(r"^kota bharu$", "pt", "Kota Bharu")
r(r"^tanah merah$", "pt", "Tanah Merah")
r(r"^singora$", "pt", "Singora")
r(r"^singapore$", "pt", "Singapore")
r(r"^singapore island$|^johore$|^northern johore$|^southern johore$|^south johore$|^north western frontier of johore$|^the east coast$|^the west coast$|^the east and west coasts of johore$|^east and west coasts of johore", "unres", "region, not a position")
r(r"^johore south of and inclusive of the line|^the general line|^segamat-muar$|^batu anam.?-muar$|^the same general line$", "unres", "a line in an order (used for sectors, not positions)")
r(r"^kajang thru seremban and fungpin$|^kundang-kuang-s\. buloh-kuala lumpur$|^rawang, sungei buloh, and klang$|^puchong, kg\. dingkil|^telok datok, morib|^bentong, kuala pilah|^malacca, muar and gemas$|^tungpin, gemas and klung$|^the tampin-gemas road$", "unres", "route or list of places")
r(r"^bt\. rantau$", "off", "Batu Arang", 330, 6000, 4000, "Bukit Rantau (Rantau Panjang) NW of Batu Arang on HIND: a reading")
r(r"^the crossings over the rivers muar and segamat$", "pt", "Segamat", 4000, "")
r(r"^koris aerodrome$", "unres", "not identified")
r(r"^a point 6km\. southwest of batu anam$", "off", "Batu Anam", 225, 6000, 1500, "")
r(r"^kuala lumpur and port swettenham$|^the airfields at kuala lumpur and port swettenham$", "mid", ["Kuala Lumpur", "Port Swettenham"], "")
r(r"^kuala selangor and port swettenham$", "mid", ["Kuala Selangor", "Port Swettenham"], "")
r(r"^selangor and klang$", "mid", ["Kuala Selangor", "Klang"], "")
r(r"^the airfields at kluang and kahang$", "mid", ["Kluang", "Kahang"], "")
r(r"^(?:the )?malacca(?:-jasin)? area$", "pt", "Malacca", 6000, "")
r(r"^tampin area$", "pt", "Tampin", 3000, "")
r(r"^tangkak$", "pt", "Tangkak")
r(r"^between the slim river and slim$", "ms", "perak", 73, 1500, "2/1 GR's intended position (Kirby Map 16: Cluny Estate MS 73)")
r(r"^between the garhwals and the sikhs$", "mid", ["Segamat", "Jementah"], "2/12 FF between 2/18 Garhwal (near Jementah) and 5/11 Sikh (W of Segamat)")

# Generic strings resolved only by context: (src, s_lo, s_hi, regex, spec)
CTX = [
    ("kirby1", 4785, 4796, r"^the railway$|^the trunk road$", ("ms", "perak", 60, 800, "Hyderabad outpost at MS 60 (Kirby Map 16)")),
    ("prasad", 4231, 4234, r"^railway$", ("ms", "perak", 60, 800, "4/19 Hyderabad outpost at MS 60")),
    ("perc", 2109, 2109, r"down the railway", ("ms", "perak", 60, 1500, "the outpost at MS 60")),
    ("kirby1", 4759, 4759, r"^behind them$", ("ms", "perak", 63, 1000, "Argylls behind 5/2 Punjab: MS 62-64 (Kirby Map 16)")),
    ("prasad", 4271, 4271, r"^the next area$", ("ms", "perak", 62.5, 1000, "Argylls position MS 62-64 (Kirby Map 16)")),
    ("kirby1", 4838, 4840, r"^the estate road$", ("ms", "perak", 63, 1500, "Kirby Map 16: Argyll company 'L' on the estate road W of MS 63")),
    ("kirby1", 4841, 4842, r"^the check position$", ("ms", "perak", 65, 500, "check position MS 65")),
    ("kirby1", 4845, 4845, r"^the road$", ("ms", "perak", 70, 1500, "28 Bde's anti-tank troop near Kg Slim")),
    ("kirby1", 4848, 4849, r"^along the road$", ("ms", "perak", 71, 800, "Kirby Map 16: 2/1 GR overrun at MS 71, 8.05 am")),
    ("kirby1", 4850, 4850, r"^its position covering the railway$", ("pt", "Slim River station", 1500, "2/2 GR at Slim River station (Map 16)")),
    ("perc", 2115, 2117, r"^the road$", ("ms", "perak", 70, 2000, "battalions marching on the road near Kg Slim (MS 68-71)")),
    ("kirby1", 4853, 4861, r"^the bridge$", ("pt", "Slim River Bridge")),
    ("prasad", 4319, 4320, r"^the bridge$", ("pt", "Slim River Bridge")),
    ("prasad", 4705, 4707, r"^the bridge$", ("ms", "kl", 25, 1000, "Serendah river bridge")),
    ("kirby1", 5182, 5190, r"^the bridge$", ("roff", "trunk", "Gemas", -7, 800, "Gemencheh bridge")),
    ("wig11", 370, 453, r"^the bridge$", ("roff", "trunk", "Gemas", -7, 800, "Gemencheh bridge")),
    ("kirby1", 5182, 5182, r"^the road$", ("roff", "trunk", "Gemas", -4, 1500, "field battery covering the road behind the ambush")),
    ("prasad", 4755, 4756, r"^the town$|^the river$|^the right bank of the river$|^the two roads from the north$", ("pt", "Klang", 1500, "Klang")),
    ("kirby1", 5010, 5010, r"^the town$", ("pt", "Kuala Lumpur")),
    ("kirby1", 5191, 5192, r"^the town$", ("roff", "trunk", "Gemas", -1, 1500, "west of Gemas")),
    ("kirby1", 4738, 4740, r"^the river$", ("off", "Kuala Selangor", 0, 1500, 3000, "the Selangor at Kuala Selangor")),
    ("prasad", 4802, 4802, r"^the coast road$", ("mid", ["Port Dickson", "Sepang"], "L of C brigade west of the coast road, Sepang-Port Dickson")),
    ("kirby1", 4990, 4990, r"^the trunk road sector$", ("ms", "kl", 22, 5000, "28 Bde trunk road sector, Rawang-Serendah")),
    ("kirby1", 4990, 4990, r"^the central sector$", ("pt", "Kuang", 6000, "15 Bde central sector, Kuang-Batu Arang")),
    ("kirby1", 4990, 4990, r"^the coastal sector$", ("pt", "Klang", 8000, "coastal sector, Kuala Selangor-Klang")),
    ("kirby1", 5178, 5178, r"^the coastal sector$", ("pt", "Muar", 8000, "Westforce coastal sector (45 Bde)")),
    ("perc", 2099, 2099, r"^the trolak sector$", ("ms", "perak", 62.5, 3000, "")),
    ("kirby1", 4732, 4732, r"^these important bridges$", ("pt", "Batang Berjuntai", 1500, "bridges over the Selangor at Batang Berjuntai (kirby 4731)")),
    ("jm54", 930, 933, r"^the airfield$", ("pt", "Kuala Lumpur", 2000, "Kuala Lumpur airfield")),
    ("jm54", 815, 815, r"^the battle field$", ("ms", "perak", 60, 4000, "the Trolak front, 4 Jan")),
    ("jm54", 828, 829, r"^trolak$", ("pt", "Trolak")),
    ("jm54", 868, 868, r"^the coastal road$", ("pt", "Kuala Selangor", 8000, "coast road S from Kuala Selangor")),
]


class Gaz:
    def __init__(self):
        self.L = load_roads()
        self.perak = MilestoneCount(self.L["trunk_perak"], PERAK_ANCHORS)
        self.kl = MilestoneCount(self.L["kl_north"], KL_ANCHORS)

    def base(self, k):
        la, lo, m, acc, note = BASE[k]
        return (la, lo), m, acc, note

    def spec(self, sp, raw):
        kind = sp[0]
        if kind == "pt":
            p, m, acc, note = self.base(sp[1])
            if len(sp) > 2:
                acc = sp[2]
            if len(sp) > 3 and sp[3]:
                note = sp[3] + ("; " + note if note else "")
            return p, m, acc, f"= {sp[1]}" + (f"; {note}" if note else ""), None
        if kind == "ms":
            _, count, ms, acc, note = sp
            if ms is None:
                ms = float(re.search(r"(\d+)", raw).group(1))
            p = (self.perak if count == "perak" else self.kl).point(ms)
            return p, "ms_" + count, acc, f"MS {ms:g} ({'Perak count from Ipoh' if count == 'perak' else 'count from Kuala Lumpur'})" + (f"; {note}" if note else ""), ms
        if kind == "msroad":
            _, road, ms, acc, note = sp
            line = self.L[road]
            mpm = self.kl.metres_per_mile()
            return line.at(ms * mpm), "ms_kl", acc, f"MS {ms} at {mpm:.0f} map-m per mile along {road}; {note}", ms
        if kind == "roff":
            _, road, base, miles, acc, note = sp
            line = self.L[road]
            p0, *_ = self.base(base)
            d, c = line.project(p0)
            mpm = self.perak.metres_per_mile()
            return line.at(c + miles * mpm), "road_offset", acc, f"{abs(miles):.1f} mi {'W' if miles < 0 else 'E'} of {base} along the traced trunk road; {note}", None
        if kind == "off":
            _, base, bearing, dist, acc, note = sp
            p0, m, acc0, _ = self.base(base)
            return offset(p0, bearing, dist), "offset", max(acc, acc0), f"{dist / 1000:.1f} km at {bearing} deg from {base}; {note}", None
        if kind == "mid":
            _, bases, note = sp
            pts = [self.base(b)[0] for b in bases]
            c = midpoint(pts)
            spread = max(hav(c, q) for q in pts)
            acc = int(spread + max(self.base(b)[2] for b in bases))
            return c, "mid", acc, "midpoint of " + ", ".join(bases) + (f"; {note}" if note else ""), None
        if kind == "unres":
            return None, "unresolved", "", sp[1], None
        raise ValueError(sp)

    def resolve(self, raw, src=None, s=None):
        t = re.sub(r"\s+", " ", raw.lower().strip().replace("\u2014", "-").replace("\u2013", "-"))
        t = re.sub(r"\s*\((?:tn-\?|sic\??)\)", "", t).strip()
        t = t.lstrip(".")
        for csrc, lo, hi, rx, sp in CTX:
            if src == csrc and s is not None and lo <= s <= hi and re.search(rx, t):
                return self.spec(sp, t), "context"
        for rx, sp in P:
            if re.search(rx, t):
                return self.spec(sp, t), None
        return (None, "unresolved", "", "no rule", None), None


def collect(files):
    occ = {}
    for f in files:
        for ln in open(f):
            if not ln.strip():
                continue
            rec = json.loads(ln)
            keys = list(PLACE_KEYS) + (["to"] if rec["r"] == "mv" else [])
            for k in keys:
                v = rec.get(k)
                if isinstance(v, str) and v:
                    occ.setdefault(v, []).append((rec["src"], rec["s"][-1], rec["s"]))
    return occ


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "gazetteer.csv"))
    a = ap.parse_args()
    files = [f for g in a.files for f in sorted(glob.glob(g))]
    G = Gaz()
    occ = collect(files)
    rows = []
    for raw in sorted(occ, key=str.lower):
        seen = set()
        generic = None
        for src, s, ss in occ[raw]:
            (p, m, acc, note, ms), how = G.resolve(raw, src, s)
            if how == "context":
                ctx = next((c for c in CTX if c[0] == src and c[1] <= s <= c[2]), None)
                key = (src, ctx[1], ctx[2])
                if key in seen:
                    continue
                seen.add(key)
                rows.append([raw, src, ctx[1], ctx[2], *((f"{p[0]:.5f}", f"{p[1]:.5f}") if p else ("", "")), "context:" + m, acc, "" if ms is None else ms, note, len(occ[raw])])
            else:
                generic = (p, m, acc, note, ms)
        if generic is not None:
            p, m, acc, note, ms = generic
            if m == "unresolved" and note == "no rule" and seen:
                continue   # context-only strings: no generic row needed
            rows.append([raw, "", "", "", *((f"{p[0]:.5f}", f"{p[1]:.5f}") if p else ("", "")), m, acc, "" if ms is None else ms, note, len(occ[raw])])
    with open(a.out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["place", "src", "s_lo", "s_hi", "lat", "lon", "method", "acc_m", "ms", "note", "n"])
        w.writerows(rows)
    # milestone table for the map layer
    ms_rows = []
    for count, M, rng in (("perak", G.perak, range(54, 92)), ("kl", G.kl, range(0, 53))):
        for ms in rng:
            la, lo = M.point(ms)
            anchor = next((src for m, c, src, d in M.anchors if m == ms), "")
            ms_rows.append([count, ms, f"{la:.5f}", f"{lo:.5f}", "anchor: " + anchor if anchor else "interpolated"])
    with open(os.path.join(os.path.dirname(a.out), "milestones.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["count", "ms", "lat", "lon", "basis"]); w.writerows(ms_rows)
    from collections import Counter
    c = Counter(r[6].split(":")[-1] for r in rows)
    print(len(rows), "gazetteer rows;", dict(c), file=sys.stderr)
    for r_ in rows:
        if r_[6] == "unresolved":
            print("  unresolved:", r_[0], "|", r_[9], file=sys.stderr)


if __name__ == "__main__":
    main()
