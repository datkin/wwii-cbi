"""Build units/aliases.csv: every unit-name string in a set of extraction .jsonl files -> canonical id(s).

usage: python3 units/build_aliases.py extract/pilot/gold_*.jsonl > units/aliases.csv   (writes the file given by --out)

Method column:
  exact      the normalised string matches a rule anchored on a full unit name
  ocr        a rule matched only after OCR repair (gth->9th, gend->42nd, n Indian->11 Indian ...)
  pattern    a rule matched part of the string (e.g. "B Battery of 155 Field Regiment" -> 155 Fd; subunits map to the parent)
  person     a commander's name -> the formation he commanded that week
  context    the mapping holds only for the source/sentence range given (src, s_lo, s_hi)
  generic    side-level reference ("the enemy", "Japanese"): id J_GEN or C_GEN; positions count for the side, not a unit
  subunit    a company/squadron/party named without its parent: resolved per record from pu (resolve.py), else unresolved
  multi      several units in one string: ids joined by ';'
  unresolved no rule; listed by resolve.py
Confidence: h (name unambiguous), m (needs a reading: OCR, Japanese romanisation, composite names), l (guess, flagged in note).
"""
import argparse
import csv
import glob
import json
import re
import sys

UNIT_KEYS = {"u", "pu", "att", "def", "par"}
ROLE_BY_TYPE = {"ord": ("by", "to"), "dem": ("by",), "eq": ("by",), "air": ("tgt",)}

OCR = [(r"\bgth\b", "9th"), (r"\bgend\b", "42nd"), (r"\bgist\b", "41st"), (r"\b2rst\b", "21st"), (r"\b2st\b", "21st"),
       (r"\bllth\b", "11th"), (r"\bii indian\b", "11 indian"), (r"\bn indian\b", "11 indian"), (r"\bn divisional\b", "11 divisional"),
       (r"\both indian\b", "9th indian"), (r"\b2/tst\b", "2/1st"), (r"\b4/g9th\b", "4/9th"), (r"\b2/3o0th\b", "2/30th"), (r"\b2/goth\b", "2/30th"),
       (r"gavalry", "cavalry"), (r"gompany", "company"), (r"diviston", "division"), (r"infaniry", "infantry"),
       (r"mukatde", "mukaide"), (r"\.regiment", " regiment"), (r"companyand", "company and"), (r"\bci battery\b", "c battery"),
       (r"j///rrth battalion", "iii/11th battalion"), (r"\bg squadron\b", "c squadron"), (r"\bcg compan", "c company"), (r"\bist\b", "1st"),
       (r"\b2 and loyals\b", "2nd loyals"), (r"\band li and sutherland highlanders\b", "argyll and sutherland highlanders"), (r"\bthe 2/loyals\b", "2nd loyals")]


def norm(s):
    t = s.lower().strip().replace("\u2014", "-")
    t = re.sub(r"\s+", " ", t)
    return t


def ocr_fix(t):
    for a, b in OCR:
        t = re.sub(a, b, t)
    return t


# (regex, ids, conf, note, side) -- tried in order on the normalised (and OCR-repaired) string; first match wins.
B = r"(?:indian |ind\.? )?(?:infantry |inf\.? )?(?:brigade|bde)"
RULES = [
    # composites and multi-unit strings first
    (r"^3 cavalry and 2/9 jat$", "C_3CAV;C_JATPJB", "h", "", "C"),
    (r"^2/9 gurkha rifles, 2/16 punjab and 3/17 dogra$", "C_2_9GR;C_2_16PJB;C_3_17DOG", "h", "", "C"),
    (r"^3 indian cavalry, independent company and one company malay regiment$", "C_3CAV;C_INDCOY;C_2MALAY", "m", "Malay Regt company: battalion not named", "C"),
    (r"^5/14 punjab and 1 bahawalpur", "C_5_14PJB;C_1BAHAW", "h", "", "C"),
    (r"^6/15 indian infantry brigade and 11 divisional artillery$", "C_6_15BDE;C_11DIV", "h", "11 Div artillery folded into the division", "C"),
    (r"^15th and 28th brigades$|^28th and 15th brigades$", "C_15BDE;C_28BDE", "h", "", "C"),
    (r"remnants of 12th brigade and 28th brigade", "C_12BDE;C_28BDE", "h", "", "C"),
    (r"^11th and 41st infantry regiments$", "J_11INF;J_41INF", "h", "", "J"),
    (r"main bodies of the 41st and the 42nd regiment", "J_41INF;J_42INF", "h", "", "J"),
    (r"^21st and 42nd infantry regiments$", "J_21INF;J_42INF", "h", "", "J"),
    (r"^11th indian division \(15th and 28th brigades\)$", "C_11DIV", "h", "", "C"),
    (r"^9th indian division \(8th and 22nd indian brigades\)$", "C_9DIV", "h", "", "C"),
    (r"company of the argylls on the estate road and the remnants of the hyderabads", "C_2ASH;C_4_19HYD", "h", "", "C"),
    (r"tank company and the main force of the detachment", "J_TKBN5;J_42INF", "m", "Ando Detachment context (jm54 833)", "J"),
    (r"rest of the tank battalion and the remaining two infantry battalions", "J_TKBN5;J_42INF", "m", "kirby 4883", "J"),
    (r"infantry, tank and engineer units", "J_42INF;J_TKBN5;J_15ENG", "m", "Ando Detachment assault group (jm54 828)", "J"),
    (r"one infantry battalion and one tank battalion", "J_42INF;J_TKBN5", "l", "", "J"),
    # Commonwealth battalions
    (r"\b2/1(?:st)? gurkha", "C_2_1GR", "h", "", "C"),
    (r"\b2/2(?:nd)? gurkha", "C_2_2GR", "h", "", "C"),
    (r"\b2/9(?:th)? gurkha", "C_2_9GR", "h", "", "C"),
    (r"jat/punjab", "C_JATPJB", "h", "", "C"),
    (r"\b2/9(?:th)? jat", "C_JATPJB", "m", "Prasad's '2/9 Jat' is Kirby's Jat/Punjab Battalion (same unit at Klang 10 Jan)", "C"),
    (r"\b4/9(?:th)? jat", "C_4_9JAT", "h", "", "C"),
    (r"\b5/2(?:nd)? punjab", "C_5_2PJB", "h", "", "C"),
    (r"^the punjabis$", "C_5_2PJB", "m", "kirby 4797ff: the battalion astride MS 61", "C"),
    (r"\b5/14(?:th)? punjab", "C_5_14PJB", "h", "", "C"),
    (r"\b1/14(?:th)? punjab", "C_1_14PJB", "h", "", "C"),
    (r"\b3/16(?:th)? punjab", "C_3_16PJB", "h", "", "C"),
    (r"\b2/16(?:th)? punjab", "C_2_16PJB", "h", "", "C"),
    (r"\b4/19(?:th)? hyderabad|^the hyderabads$|^hyderabads$", "C_4_19HYD", "h", "", "C"),
    (r"argyll|\ba ?& ?s\.? ?h|highlanders", "C_2ASH", "h", "", "C"),
    (r"british battalion", "C_BRITBN", "h", "", "C"),
    (r"\b3/17(?:th)? dogra", "C_3_17DOG", "h", "", "C"),
    (r"\b2/10(?:th)? baluch", "C_2_10BAL", "h", "", "C"),
    (r"\b5/11(?:th)? sikh", "C_5_11SIKH", "h", "", "C"),
    (r"\b5/18(?:th)? (?:royal )?garh", "C_5_18GARH", "h", "", "C"),
    (r"\b2/ ?18(?:th)? (?:r\.? |royal )?garh|^2 garhwal$", "C_2_18GARH", "m", "'2 Garhwal' read as 2/18th (22 Bde)", "C"),
    (r"\b2/12(?:th)? frontier", "C_2_12FF", "h", "", "C"),
    (r"\b7/6(?:th)? rajputana|rajputana rifles", "C_7_6RAJ", "h", "", "C"),
    (r"\b2/26", "C_2_26AIF", "h", "", "C"),
    (r"\b2/29", "C_2_29AIF", "h", "", "C"),
    (r"\b2/30", "C_2_30AIF", "h", "", "C"),
    (r"loyals|loyal regt", "C_2LOYALS", "h", "", "C"),
    (r"bahawalpur", "C_1BAHAW", "h", "", "C"),
    (r"\b3(?:rd)? (?:indian )?cavalry|\b3 cav\b|squadron of 3 cavalry|squadron 3rd cavalry|squadron from 3rd cavalry", "C_3CAV", "h", "", "C"),
    (r"\b2 selangor", "C_2SEL", "h", "", "C"),
    (r"\b3 selangor", "C_3SEL", "h", "", "C"),
    (r"negri sembilan", "C_3NS", "h", "", "C"),
    (r"armoured car", "C_FMSVF_AC", "h", "", "C"),
    (r"independent compan", "C_INDCOY", "h", "", "C"),
    (r"\b2 mala(?:y|ya) (?:battalion|regiment)", "C_2MALAY", "h", "", "C"),
    (r"roseforce", "C_ROSE", "h", "", "C"),
    (r"tester'?s force|testerforce|tester\b", "C_TESTER", "h", "", "C"),
    (r"westforce", "C_WESTFORCE", "h", "", "C"),
    (r"eastforce", "C_EASTFORCE", "h", "", "C"),
    (r"moir|line of communication|\bl\.? of c\.?|brigadier moir's force", "C_LOC", "h", "", "C"),
    # Commonwealth brigades and divisions
    (r"\b6/15", "C_6_15BDE", "h", "", "C"),
    (r"(?<![\d/])12(?:th)? " + B + "|three battalions of the 12 brigade", "C_12BDE", "h", "", "C"),
    (r"(?<![\d/])15(?:th)? " + B, "C_15BDE", "h", "", "C"),
    (r"(?<![\d/])28(?:th)? " + B + "|survivors of 28th brigade|remainder of the 28th brigade|one battalion of the 28 brigade", "C_28BDE", "h", "", "C"),
    (r"(?<![\d/])8(?:th)? " + B, "C_8BDE", "h", "", "C"),
    (r"(?<![\d/])22(?:nd)? australian", "C_22AUSBDE", "h", "", "C"),
    (r"(?<![\d/])22(?:nd)? indian", "C_22BDE", "h", "", "C"),
    (r"^the two forward brigades$", "C_12BDE;C_28BDE", "m", "prasad 4560 (8 Jan): 12 and 28 Bdes", "C"),
    (r"\b2/17 dogra", "C_2_17DOG", "h", "", "C"),
    (r"2nd malaya infantry brigade", "C_2MALAYABDE", "h", "", "C"),
    (r"1st malaya infantry brigade", "C_1MALAYABDE", "h", "", "C"),
    (r"jamesforce", "C_JAMES", "h", "", "C"),
    (r"richforce", "C_RICH", "h", "", "C"),
    (r"\b7 mountain battery", "C_22MTN", "m", "battery of 22 Mtn Regt", "C"),
    (r"^(?:australian|british|indian|malayan|regular army|volunteers|enemy forces|all troops)$", "C_GEN", "h", "national or army-wide total, side level", "C"),
    (r"(?<![\d/])27(?:th)? (?:australian )?brigade", "C_27AUSBDE", "h", "", "C"),
    (r"(?<![\d/])45(?:th)? (?:indian |independent |brigade)", "C_45BDE", "h", "", "C"),
    (r"(?<![\d/])53(?:rd)? (?:british )?(?:infantry )?brigade", "C_53BDE", "h", "", "C"),
    (r"advance unit \(55th brigade\)|18th division", "C_18DIV", "m", "Japanese intelligence: '55th Brigade' as advance unit of 18th Division", "C"),
    (r"(?<![\d/])11(?:th)? (?:indian )?division|indian army 11th division|\b11(?:th)? divisional|headquarters 11 indian division", "C_11DIV", "h", "", "C"),
    (r"(?<![\d/])9(?:th)? (?:indian )?division|indian army 9th division|^the 9 division$|other brigade of the 9th indian division|a brigade of the 9th indian division", "C_9DIV", "h", "", "C"),
    (r"8th australian|a\.i\.f|8th division of the australian|^the australians$|one brigade group, a\.i\.f\.", "C_8AUSDIV", "h", "", "C"),
    (r"\biii (?:indian )?corps|\b3(?:rd)? indian corps|\b3 corps", "C_IIICORPS", "h", "", "C"),
    # Commonwealth artillery, engineers, services
    (r"\b137(?:th)? field", "C_137FD", "h", "", "C"),
    (r"\b155(?:th)? field|155 field regt|battery of the 155th", "C_155FD", "h", "", "C"),
    (r"\b[83]8 field regiment", "C_88FD", "m", "'38 Field Regiment' read as 88 (OCR)", "C"),
    (r"\b278 field battery|\b122 field", "C_122FD", "h", "", "C"),
    (r"2/15th field regiment|major ball's", "C_2_15FD", "h", "", "C"),
    (r"\b2[23] mountain regiment", "C_22MTN", "m", "'23 Mountain Regiment' read as 22nd (no 23rd in the OOBs)", "C"),
    (r"80th anti-tank", "C_80ATK", "h", "", "C"),
    (r"\b215(?:th)? anti-tank|troop of 215", "C_215ATK", "h", "", "C"),
    (r"\b272 anti-tank", "C_272ATK", "h", "", "C"),
    (r"\b2 anti-tank battery", "C_2ATK", "l", "battery not in the OOBs", "C"),
    (r"\b16th anti-tank", "C_16ATK", "l", "battery not in the OOBs", "C"),
    (r"\b16(?:th)? light anti-aircraft", "C_16LAA", "h", "", "C"),
    (r"\b73(?:rd)? field battery", "C_73BTY", "h", "", "C"),
    (r"\b350(?:th)? field battery", "C_350BTY", "h", "", "C"),
    (r"\b352 field battery", "C_352BTY", "h", "", "C"),
    (r"\b464 field battery", "C_464BTY", "h", "", "C"),
    (r"\b23(?:rd)? field company", "C_23FDCOY", "h", "", "C"),
    (r"\b3rd field company", "C_3FDCOY", "h", "", "C"),
    (r"\b15 field company", "C_15FDCOY", "h", "", "C"),
    (r"36 field ambulance", "C_36FDAMB", "h", "", "C"),
    (r"11th divisional signals", "C_11DIV", "h", "", "C"),
    (r"perak flotilla", "C_PERAKFLOT", "h", "", "C"),
    (r"indian pioneer", "C_PIONEER", "h", "", "C"),
    (r"headquarters, malaya command", "C_MALAYA", "h", "", "C"),
    # Japanese
    (r"ichikawa|3rd battalion of the 11th|iii/11th", "J_III_11", "h", "", "J"),
    (r"watanabe", "J_11INF", "h", "", "J"),
    (r"(?<![\d/])11(?:th)? (?:infantry )?regiment|^11th infantry$|^the 11th regiment$|spearhead of the 11th regiment", "J_11INF", "h", "", "J"),
    (r"41st (?:infantry|regiment)|^41st infantry$", "J_41INF", "h", "", "J"),
    (r"42nd (?:infantry|regiment)|\bando\b", "J_42INF", "h", "", "J"),
    (r"21st infantry regiment", "J_21INF", "h", "", "J"),
    (r"21st infantry (?:brigade|group)", "J_21BDE", "h", "", "J"),
    (r"kawamura|(?<![\d/])9th (?:infantry )?brigade", "J_9BDE", "h", "", "J"),
    (r"yoshida|3rd battalion of the 4th infantry regiment", "J_III_4GDS", "h", "", "J"),
    (r"kokushi|4th infantry regiment of the imperial guard|^4 gi$|4th guards", "J_4GDS", "h", "", "J"),
    (r"iwase|^5 gi$|5th guards|9th guards", "J_5GDS", "m", "'gth Guards' read as 5th (OCR; kirby 4950 has 5th)", "J"),
    (r"mukaide|kouda|koura", "J_MUKAIDE", "m", "JM-54 KOUDA/KOURA taken as the Mukaide Detachment (same role, place and day at Gemas)", "J"),
    (r"1st tank regiment|1 company/1st tank regt|^1 tank regiment$", "J_1TK", "h", "", "J"),
    (r"6th tank", "J_6TK", "h", "", "J"),
    (r"3rd tank group", "J_3TKGP", "h", "", "J"),
    (r"15th (?:independent engineer|regiment of the independent engineer)", "J_15ENG", "h", "", "J"),
    (r"wami", "J_56INF", "m", "JM-54 'WAMI' read as Takumi (same characters); Takumi Det = 23 Bde + 56th Inf (Prasad App H)", "J"),
    (r"kiniwa|55th infantry regiment", "J_55INF", "m", "JM-54 'KINIWA' read as Koba Det (55th Inf)", "J"),
    (r"56th infantry regiment", "J_56INF", "h", "", "J"),
    (r"114th infantry", "J_114INF", "h", "", "J"),
    (r"konoye|imperial guards? division", "J_IGD", "h", "", "J"),
    (r"(?<![\d/])5(?:th)? division|main body of the japanese 5th division|headquarters 5th division|^(?:the )?headquarters of the division$|^(?:the )?main body of the division$", "J_5DIV", "h", "", "J"),
    (r"^18th division$", "J_18DIV", "h", "", "J"),
    (r"tank battalion|tank column|^the tanks$|leading tanks?|several tanks|four medium tanks|japanese tanks|enemy tanks|^the tank company$|^the tank unit$|^tanks$", "J_TKBN5", "m", "Slim River armour; Kirby: a tank battalion", "J"),
    (r"army command post|^the army headquarter$|^the command post$", "J_25ARMY", "h", "", "J"),
    (r"^the army$|^our army$", "J_25ARMY", "m", "JM-54 'the Army' = 25th Army", "J"),
    (r"^southern army$", "J_SOUTHERN", "h", "", "J"),
]
PERSONS = [
    (r"percival", "C_MALAYA", "h", "GOC Malaya"), (r"heath|commander 3 indian corps", "C_IIICORPS", "h", "GOC III Corps"),
    (r"\bparis\b", "C_11DIV", "h", "acting GOC 11 Div to 14 Jan"), (r"wavell|supreme commander", "C_ABDA", "h", ""),
    (r"gordon bennett|comdr\. westforce", "C_WESTFORCE", "h", "commanding Westforce"), (r"selby", "C_28BDE", "m", "commanding 28 Bde (from Paris's promotion)"),
    (r"^stewart$", "C_12BDE", "m", "Lt-Col Stewart commanding 12 Bde"), (r"deakin", "C_5_2PJB", "m", "CO 5/2 Punjab"),
    (r"duffy", "C_2_30AIF", "m", "OC B Coy 2/30 Bn"), (r"moorhead", "C_15BDE", "l", "Moorhead's command this week (15 Bde / coastal area) is ambiguous"),
    (r"yamashita", "J_25ARMY", "h", ""), (r"matsui|5th division commander|^the division commander$", "J_5DIV", "h", ""),
    (r"brigadier lay", "C_8BDE", "h", "took over 8 Bde"), (r"brigadier taylor", "C_EASTFORCE", "h", "commanding Eastforce (22 Aus Bde)"),
    (r"challen", "C_6_15BDE", "h", "took over 6/15 Bde"),
    (r"^the new divisional commander$", "C_11DIV", "m", "Key"), (r"^the detachment commander$|^the watanabe detachment commander$", "J_11INF", "l", ""),
    (r"^the wami detachment commander$", "J_56INF", "m", ""), (r"brigadier key|major-general key", "C_11DIV", "h", ""),
]
GENERIC_J = r"^(?:the )?(?:japanese|enemy|the enemy|an enemy force|enemy troops|enemy infantry|enemy soldiers|japanese troops|japanese fighters|japanese on bicycles|japanese motor transport|our|our forces|our troops|our army|a part of the army|a part of the enemy|it|the cyclists|the column|the on-rushing column|the main force|the main body|the spearhead of the japanese attack|the japanese in battalion strength|about 120 enemy|enemy infantry \(estimated at two companies\)|a column of tanks, with infantry in lorries|an enemy\.attack|their advanced guard|the leading tank|these squadrons|his troops in the forward areas|the strong enemy force|the enemy force|an enemy force of approximately 600|the powerful enemy|the enemy front|the enemy position|the main force of the enemy.*|the enemy which was equipped with guns and tanks|the flanking battalion on both sides|the main force of the detachment|the main force of the watanabe detachment|the detachment|this detachment|the heavy weapon unit|1st echelon|2nd echelon|1st line units|the infantry.*)$"
SUBUNIT = r"^(?:the )?(?:one infantry battalion|the spearhead of the detachment|battalion commander|the major party|\"?[a-d]\"? (?:company|squadron)|[a-d] and [a-d](?: companies)?|[a-d]|one company|the leading company|the next company|the two rear companies|their right forward company|the company defending the railway|the detached company of .*|his company|the party|this party|some parties|stragglers|the survivors|the remaining two|both brigades|each battalion|the battalion|the battalion's|his headquarters|his two remaining battalions|two battalions|two companies|one squadron|the brigade group remaining in the mersing area|the forward troops|the main force of the detachment|rear headquarters and b battery|the unprotected gun detachments|anti-tank gunners|sapper demolition party|two engineer platoons|the artillery unit|artillery units|the two field batteries|two field batteries|a field battery|one field artillery battery|an anti-tank battery|two troops of anti-tank guns|the only troop of anti-tank guns.*|a troop of .*|the 2 infantry companies of the koura|the tank company|the rest of the division|the remainder of the 11th indian division|the remaining force of the division|the rest of 18th division|divisional headquarters|headquarters a and b companies of 2/9 jat|1 .* of the 5th division|a part of the medical unit of the 5th division|1 company of the 15th regiment.*|1 company/6th tank regt)$"
CONTEXT = [  # (src, s_lo, s_hi, normalised string regex, ids, conf, note)
    ("kirby1", 4700, 5300, r"^(?:the )?22nd brigade$", "C_22BDE", "h", "Kirby 5176: 22nd (Indian) Brigade on the Segamat-Malacca road"),
    ("jm54", 900, 920, r"^the 22nd brigade$", "C_22AUSBDE", "h", "JM-54 912: 22nd Brigade of the 8th Australian Division at Mersing"),
    ("jm54", 900, 920, r"^the 27th brigade$", "C_27AUSBDE", "h", ""),
    ("jm54", 940, 960, r"^the tank unit$", "J_1TK", "m", "tanks with the Kouda (Mukaide) Detachment at Gemas"),
    ("jm54", 940, 960, r"tank", "J_1TK", "m", "tanks with the Kouda (Mukaide) Detachment at Gemas"),
    ("jm54", 960, 980, r"^the 1st battalion$", "J_I_4GDS", "h", "1st Bn of the Kokushi Pursuit Unit (4th Guards)"),
    ("jm54", 860, 880, r"^the 2nd battalion$|^the 22nd battalion$", "J_II_4GDS", "m", "seaborne battalion of the Kokushi Detachment; '22nd' read as 2nd"),
    ("kirby1", 5000, 5010, r"japanese battalion which was to attack klang from the sea", "J_II_4GDS", "m", ""),
    ("jm54", 860, 880, r"^the main force of the detachment$", "J_4GDS", "h", "Kokushi Detachment main force"),
    ("jm54", 940, 960, r"^the main force of the detachment$|^the 2 infantry companies of the koura$", "J_MUKAIDE", "m", ""),
    ("jm54", 820, 840, r"^the main force of the detachment$|^his company$|^the tank company$|^the flanking battalion on both sides$", "J_42INF", "m", "Ando Detachment (jm54 828-833)"),
    ("jm54", 830, 832, r"^his company$|^the tank company$", "J_TKBN5", "m", "tank company of the Ando Detachment"),
    ("jm54", 836, 850, r"^the detachment commander$|^the detachment$", "J_11INF", "m", ""),
    ("kirby1", 4951, 4951, r"^18th division$", "J_18DIV", "h", "parent of 114th Infantry Regiment"),
    ("jm54", 911, 911, r"^55th brigade$", "C_18DIV", "l", "Japanese intelligence; no 55th Brigade had landed"),
    ("wig11", 640, 660, r"^the 9th brigade$", "J_9BDE", "h", ""),
    ("kirby1", 4720, 4740, r"^the column$", "J_TKBN5", "m", ""),
    ("kirby1", 4790, 4900, r"^the column$|^the spearhead of the japanese attack$|^their advanced guard$", "J_TKBN5", "m", "Slim River tank column"),
    ("kirby1", 4990, 5010, r"^their advanced guard$", "J_4GDS", "m", "advanced guard of the coastal column at Klang"),
    ("kirby1", 5180, 5195, r"^the advanced guard of the mukaide detachment$|^one company$", "J_MUKAIDE", "h", ""),
    ("perc", 2100, 2130, r"^the tanks$", "J_TKBN5", "m", ""),
]


def collect(files):
    occ = {}
    for f in files:
        for ln in open(f):
            ln = ln.strip()
            if not ln:
                continue
            r = json.loads(ln)
            keys = set(UNIT_KEYS) | set(ROLE_BY_TYPE.get(r["r"], ()))
            if r["r"] == "cmd":
                keys |= {"who"}
            for k in keys:
                v = r.get(k)
                if v is None:
                    continue
                for x in (v if isinstance(v, list) else [v]):
                    if not isinstance(x, str):
                        continue
                    o = occ.setdefault(x, {"n": 0, "sides": set(), "ctx": set(), "keys": set()})
                    o["n"] += 1; o["keys"].add(k)
                    if r.get("sd"): o["sides"].add(r["sd"])
                    o["ctx"].add((r["src"], r["s"][-1]))
    return occ


def classify(name, sides, ctxs):
    rows = []
    t0 = norm(name)
    meth_ocr = "ocr" if ocr_fix(t0) != t0 else None
    # drop "(less X)", "less X", "except X": the excluded part must not decide the match
    t0 = re.sub(r"[,(]?\s*\b(?:less|except|lacking|minus)\b[^)]*\)?", "", t0).strip()
    t = ocr_fix(t0); t = re.sub(r"^the ", "", t) if not re.match(GENERIC_J, t) else t
    for src, lo, hi, rx, ids, conf, note in CONTEXT:
        if re.search(rx, t0) or re.search(rx, t):
            hits = [c for c in ctxs if c[0] == src and lo <= c[1] <= hi]
            if hits:
                rows.append((src, lo, hi, ids, "context", conf, note))
    if name == "":
        return rows + [("", "", "", "", "unresolved", "", "empty name (allowed by schema when unnamed)")]
    tt = ocr_fix(t0)
    hit = lambda rx: re.search(rx, t) or re.search(rx, tt)
    for rx, ids, conf, note in PERSONS:
        if hit(rx):
            return rows + [("", "", "", ids, "person", conf, note)]
    side = next(iter(sides)) if len(sides) == 1 else ""
    for rx, ids, conf, note, sd in RULES:
        if side and sd != side and not (side == "J" and ids.startswith("C_") and "enemy" in t):
            continue
        if hit(rx):
            m = "multi" if ";" in ids else (meth_ocr or ("exact" if (re.fullmatch(rx.strip("^$"), t) or re.fullmatch(rx.strip("^$"), tt)) else "pattern"))
            return rows + [("", "", "", ids, m, conf if m != "ocr" or conf == "l" else "m", note)]
    if re.match(SUBUNIT, t) or re.match(SUBUNIT, t0):
        return rows + [("", "", "", "", "subunit", "", "resolved per record from pu, else unresolved")]
    if re.match(GENERIC_J, t0) or re.match(GENERIC_J, t):
        if "japanese" in t:
            side = "J"
        if side in ("J", "C"):
            return rows + [("", "", "", side + "_GEN", "generic", "h", "side-level reference")]
        return rows + [("", "", "", "SIDE_GEN", "generic", "m", "side-level reference; side taken from the record (sd, or the opposite of the other party)")]
    if re.search(r"sector|area|johore|airfield|aerodrome|singapore|singora|gemas|road|jungle|position|conference|fighters|buffaloes|rifle", t):
        return rows + [("", "", "", "", "unresolved", "", "not a unit (area, place or object in a unit field)")]
    return rows + [("", "", "", "", "unresolved", "", "")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="units/aliases.csv")
    a = ap.parse_args()
    files = [f for g in a.files for f in sorted(glob.glob(g))]
    occ = collect(files)
    w = csv.writer(open(a.out, "w", newline=""))
    w.writerow(["name", "src", "s_lo", "s_hi", "ids", "method", "conf", "n", "note"])
    stats = {}
    for name in sorted(occ):
        o = occ[name]
        for src, lo, hi, ids, m, conf, note in classify(name, o["sides"], o["ctx"]):
            w.writerow([name, src, lo, hi, ids, m, conf, o["n"], note])
            stats[m] = stats.get(m, 0) + 1
    print(len(occ), "names;", stats, file=sys.stderr)


if __name__ == "__main__":
    main()
