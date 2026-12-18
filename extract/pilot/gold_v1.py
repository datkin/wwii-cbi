#!/usr/bin/env python3
"""Migrate the pilot gold set to gold v1 (schema v0.2, round-2 prep). Idempotent: run it again and
nothing changes. Recorded in docs/design/2026-12-18-extraction-test.md ("Gold v1").

Steps, in order, applied to every gold_*.jsonl file in this directory:
 1. oob rel composed_of -> swap u/par, rel part_of (member part_of formation).
 2. oob rel reinforced_by -> attached (u is already the reinforcing unit).
 3. eq items: item weapon whose note quotes rifles -> rifle; gun_field whose note is a generic
    "guns"/"cannons" count -> gun.
 4. x kinds -> the closed v0.2 list (X_MAP); the one terrain record (jm54 s927) is deleted.
 5. Round-1 gold errors and other fixes (FIXES): oob records with no par split into members;
    the figurative Prasad loss deleted; Kirby air lost/kill redefined (lost = attacking aircraft
    lost, kill = casualties caused) with the air-combat losses moved to eq records; the Kirby
    4904-05 withdrawal programme split into its five stages.
 6. Additions (ADD), each with note == MARK, appended unless an identical record is present.
 7. dq recomputed on every dated record from the cited text with check.day_status
    (stated -> no dq, ocr -> "ocr", absent -> "ctx"); dq dropped on undated records.
 8. Files rewritten in check.py --normalize key order.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import check  # noqa: E402

MARK = "gold v1 addition (round-2 prep)"
X_MAP = {"mobility": "method", "jp_method": "method", "enemy_id": "intel", "equip_desc": "intel",
         "timing": "other", "destruction": "other", "occupation": "status", "summary": "status",
         "report": "status", "desertion": "status", "railway": "supply", "bottleneck": "supply",
         "sickness": "supply", "campaign_stats": "stats", "obstacles": "obstacle"}
ORDER = ["r", "src", "s", "id", "e", "d", "dq", "t", "t_end"]


def R(r, src, s, **kw):
    rec = {"r": r, "src": src, "s": s}
    rec.update(kw)
    rec.setdefault("b", "stated")
    rec.setdefault("c", "h")
    rec["note"] = MARK
    return rec


def K(r, s, **kw): return R(r, "kirby1", s, **kw)
def P(r, s, **kw): return R(r, "prasad", s, **kw)
def J(r, s, **kw): return R(r, "jm54", s, **kw)
def C(r, s, **kw): return R(r, "perc", s, **kw)
def W(r, s, **kw): return R(r, "wig11", s, **kw)


D1 = "1942-01-"
ADD = {
    "gold_kirby.jsonl": [
        K("ord", [4718, 4719], d=D1 + "01", by="Heath", to="Brigadier R. G. Moir", act="deny", pl="Kuala Selangor", ocr=1, raw="Ist January"),
        K("ord", [4721, 4723], d=D1 + "04", t="night 4/5", by="Heath", to="15th Brigade (less 3/16th Punjab)", act="move", pl="Tanjong Malim"),
        K("ord", [4721, 4723], d=D1 + "04", t="night 4/5", by="Heath", to="3/16th Punjab", act="move", pl="Rawang"),
        K("ord", [4738], d=D1 + "05", by="Moorhead", to="3/17th Dogra", act="counterattack", pl="north of Batang Berjuntai"),
        K("ord", [4742], by="Headquarters, Malaya Command", to="Rear-Admiral, Malaya", act="deny", pl="the west coast", c="m"),
        K("ord", [4816], d=D1 + "07", by="Stewart", to="Deakin", act="hold"),
        K("ord", [4816], d=D1 + "07", by="Stewart", to="2nd Argylls", act="block", pl="Trolak"),
        K("ord", [4839], d=D1 + "07", t="9 a.m.", by="Stewart", to="this detachment", act="delay", pl="the estate road"),
        K("ord", [4874], d=D1 + "07", by="Brigadier Selby", to="his two remaining battalions", act="hold", pl="the Kampong Slim area", until="dusk"),
        K("ord", [4874], d=D1 + "07", by="Brigadier Selby", to="his two remaining battalions", act="withdraw", pl="Tanjong Malim", via="the railway track"),
        K("ord", [4934], d=D1 + "08", by="the Supreme Commander", to="The brigade group remaining in the Mersing area", act="move", pl="the same general line"),
        K("ord", [4935], d=D1 + "08", by="the Supreme Commander", to="III Indian Corps", act="hold", pl="the east and west coasts of Johore", c="m"),
        K("ord", [4942], d=D1 + "09", by="Percival", to="III Corps", act="withdraw", pl="Johore"),
        K("ord", [4942], d=D1 + "09", by="Percival", to="8th Australian Division", act="hold", pl="northern Johore", c="m"),
        K("ord", [4942], d=D1 + "09", by="Percival", to="III Corps", act="hold", pl="southern Johore"),
        K("oob", [4942], d=D1 + "09", u="45th Indian Infantry Brigade", sd="C", par="8th Australian Division", rel="under_command"),
        K("oob", [4942], d=D1 + "09", u="oth Indian Division", sd="C", par="8th Australian Division", rel="under_command", ocr=1, raw="oth"),
        K("ord", [4943], d=D1 + "09", by="Percival", to="an Indian battalion from Fortress Command", act="relieve", pl="the Kota Tinggi area"),
        K("ord", [4943], d=D1 + "09", by="Percival", to="a brigade group found by III Corps", act="relieve", pl="the airfields at Kluang and Kahang"),
        K("ord", [4947], d=D1 + "10", to="11th Indian Division (15th and 28th Brigades)", act="rest", pl="Johore"),
        K("ord", [4951], by="Southern Army", to="the rest of 18th Division", act="move", pl="Endau", c="m"),
        K("oob", [4951], u="114th Infantry Regiment", sd="J", par="18th Division", rel="part_of"),
        K("ord", [4988, 4989], d=D1 + "08", by="Heath", to="11th Division", act="withdraw", pl="the area of Seremban"),
        K("ord", [5004], d=D1 + "10", to="the battalion", act="move", pl="Kajang", ocr=1, raw="roth"),
        K("mv", [5174], d=D1 + "14", u="the Mukatde Detachment", sd="J", kind="advance", ocr=1, raw="Mukatde"),
        K("ord", [5199], d=D1 + "15", by="General Matsui", to="9th Infantry Brigade", act="attack", pl="Batu Anam"),
        K("mv", [5199], d=D1 + "15", u="2st Infantry Brigade", sd="J", to="Segamat", via="Ayer Kuning", kind="advance", ocr=1, raw="2st"),
        K("oob", [5199], u="11th and 41st Infantry Regiments", sd="J", par="9th Infantry Brigade", rel="part_of"),
        K("oob", [5199], u="21st and gend Infantry Regiments", sd="J", par="2st Infantry Brigade", rel="part_of", ocr=1, raw="gend; 2st"),
        K("mv", [4733], d=D1 + "05", u="15th Brigade", sd="C", fr="Tanjong Malim", to="Rawang", kind="redeploy"),
        K("mv", [4740], d=D1 + "06", u="Moorhead", sd="C", to="the river", kind="withdraw"),
        K("dem", [4740], d=D1 + "06", obj="bridge", by="Moorhead", sd="C", eff="blown"),
        K("mv", [4841, 4842], d=D1 + "07", u="5/14th Punjab", sd="C", to="the check position", kind="redeploy"),
        K("mv", [4846], d=D1 + "07", t="8 a.m.", u="2/9th Gurkhas", sd="C", to="Kampong Slim", kind="redeploy"),
        K("mv", [5194], d=D1 + "15", t="evening", u="2/3o0th Battalion", sd="C", to="27th Brigade's position covering Batu Anam", kind="withdraw", ocr=1, raw="2/3o0th"),
        K("pos", [4731], d=D1 + "04", t="evening", u="The Japanese", sd="J", pl="the north bank of the Sungei Selangor", rel="at"),
        K("pos", [4732], d=D1 + "05", u="1st Independent Company", sd="C", pl="these important bridges", rel="near", post="cover"),
        K("pos", [4838], d=D1 + "07", u="the company of the Argylls", sd="C", pl="the estate road", rel="at"),
        K("pos", [4990], u="28th Brigade", sd="C", pl="the trunk road sector", rel="in_area"),
        K("pos", [4990], u="15th Brigade", sd="C", pl="the central sector", rel="in_area"),
        K("pos", [4990], u="the Jat/Punjab Battalion", sd="C", pl="the coastal sector", rel="in_area"),
        K("pos", [4990], u="3rd Cavalry", sd="C", pl="the coastal sector", rel="in_area"),
        K("pos", [5182], d=D1 + "14", u="a field battery", sd="C", pl="the road", rel="at", post="cover", c="m"),
        K("cmd", [4734], d=D1 + "05", u="the whole of the coastal area", sd="C", who="Brigadier Moorhead", ev="assumed"),
        K("cmd", [4734], d=D1 + "05", u="the whole of the coastal area", sd="C", who="Brigadier Moir", ev="relieved"),
        K("cmd", [4990], u="the coastal sector", sd="C", who="Brigadier Moir", ev="assumed"),
        K("cmd", [5198], d=D1 + "15", t="evening", u="the trunk road", sd="J", who="5th Diviston", ev="assumed", ocr=1, raw="Diviston", c="m"),
        K("oob", [4871], u="2/16th Punjab", sd="C", par="15th Brigade", rel="part_of"),
        K("oob", [4902], d=D1 + "05", u="45th Brigade", sd="C", par="III Corps", rel="under_command"),
        K("oob", [4914], u="53rd Brigade", sd="C", par="18th Division", rel="part_of"),
        K("oob", [4996], d=D1 + "10", u="the Jat/Punjab Battalion", sd="C", par="Lieut.-Colonel C. K. Tester", rel="under_command", ocr=1, raw="roth"),
        K("oob", [4996], d=D1 + "10", u="3rd Cavalry", sd="C", par="Lieut.-Colonel C. K. Tester", rel="under_command", ocr=1, raw="roth"),
        K("oob", [4996], d=D1 + "10", u="73rd Field Battery", sd="C", par="Lieut.-Colonel C. K. Tester", rel="under_command", ocr=1, raw="roth"),
        K("oob", [5176], u="8th Brigade", sd="C", par="9th Indian Division", rel="part_of"),
        K("oob", [5176], u="22nd Brigade", sd="C", par="9th Indian Division", rel="part_of"),
        K("oob", [5178], d=D1 + "14", u="one field artillery battery", sd="C", par="The 45th Indian Brigade", rel="support"),
        K("eng", [4730, 4731], id="k13", d=D1 + "04", att=["The Japanese in battalion strength"], **{"def": ["one squadron from 3rd Cavalry"]},
          pl="Kuala Selangor", rel="north_of", out="withdrew"),
        K("eng", [4738, 4739], id="k14", d=D1 + "05", t="night 5/6", att=["3/17th Dogra"], pl="the road junction north of the river", rel="at",
          out="withdrew", tac=["counterattack", "night"]),
        K("eng", [4729], id="k15", d="1942-01-02", att=["enemy"], pl="Kuala Selangor", rel="at", out="held", tac=["seaborne", "arty"]),
        K("eng", [5191, 5192], id="k16", d=D1 + "15", t="10 a.m.", att=["enemy troops"], **{"def": ["2/goth Battalion"]}, pl="the town",
          rel="west_of", out="held", tac=["counterattack"], ocr=1, raw="2/goth"),
        K("eng", [5195], id="k17", d=D1 + "17", t="afternoon", att=["the enemy"], **{"def": ["27th Australian Brigade"]}, out="unclear",
          tac=["counterattack"], c="m"),
        K("dem", [4749], obj="culvert", by="divisional headquarters", sd="C", eff="prepared"),
        K("eq", [4868], e="k7", d=D1 + "07", u="the two field batteries", sd="C", item="gun_field", nq="all", how="destroyed", c="m"),
        K("eq", [5193], u="the enemy", sd="J", item="tank", nq="some", how="destroyed", by="the Australians"),
        K("loss", [5000], e="k11", d=D1 + "10", t="night", u="Tester's force", sd="C", cat="casualties", nq="many"),
        K("air", [5191], d=D1 + "15", t="morning", sd="J", tgt="Gemas", eff="none_stated"),
        K("air", [5197], d=D1 + "15", sd="C", tgt="Japanese motor transport", pl="the Tampin—Gemas road", eff="damage"),
        K("eq", [4973], d=D1 + "12", u="Japanese fighters", sd="J", item="aircraft", n=6, nq="exact", how="destroyed", by="These squadrons"),
        K("eq", [4973], d=D1 + "12", u="Buffaloes", sd="C", item="aircraft", n=5, nq="exact", how="lost"),
        K("eq", [4976], d=D1 + "13", u="Twenty fighters", sd="C", item="aircraft", n=3, nq="exact", how="lost"),
    ],
    "gold_prasad.jsonl": [
        P("ord", [4603], d=D1 + "10", to="2/17 Dogra", act="move", pl="the east coast"),
        P("ord", [4603], d=D1 + "10", to="2 Garhwal", act="move", pl="the Segamat area"),
        P("pos", [4648], d="@4648", u="headquarters and CG company of 3 Cavalry", sd="C", pl="Kapar", rel="at"),
        P("pos", [4652], d="@4648", u="Armoured Car Company, FMSVF", sd="C", post="reserve"),
        *[P("pos", [4654, 4655], d="@4648", u=u, sd="C", pl="the Port Swettenham—Kuala Lumpur Road", rel="south_of")
          for u in ["One company of 3/17 Dogra", "the Independent Company of Roseforce", "one squadron of 3 Cavalry",
                    "88 Field Regiment", "272 Anti-Tank Battery"]],
        P("pos", [4656], d="@4648", u="Two companies of 2 Malaya Battalion", sd="C", pl="Port Dickson and Sepang", rel="at"),
        P("pos", [4657], d="@4648", u="one troop 16 Light Anti-Aircraft Battery", sd="C", pl="Kajang", rel="at"),
        P("ord", [4682], d="@4682", to="the Line of Communication troops", act="withdraw", pl="Sepang and Port Dickson"),
        P("ord", [4683], d="@4682", to="the 15th Indian Infantry Brigade", act="withdraw", pl="Alor Gajah"),
        P("ord", [4683], d="@4682", to="the Line of Communication troops", act="withdraw", pl="Malacca"),
        *[P("mv", [4700], d="@4700", t="afternoon", u=u, sd="C", to="Morib", kind="redeploy")
          for u in ["the detached company of 3/17 Dogra Regiment", "the Independent Company", "Roseforce", "464 Field Battery"]],
        P("oob", [4714], d="@4716", u="The 155th Field Regiment", sd="C", par="2/9 Gurkha Rifles", rel="support"),
        P("mv", [4718], d="@4716", u="Ci Battery of the 155th Field Regiment", sd="C", kind="withdraw", ocr=1, raw="Ci Battery"),
        P("pos", [4755], d="@4764", u="A and CG Companies of 2/9 Jat", sd="C", pl="the right bank of the river", rel="at"),
        P("pos", [4755], d="@4764", u="B and D Companies", sd="C", pl="the two roads from the north", rel="at"),
        P("pos", [4755], d="@4764", u="C Squadron of 3 Cavalry", sd="C", pl="the two roads from the north", rel="at"),
        P("pos", [4755], d="@4764", u="3 Negri Sembilan", sd="C", pl="the town", rel="south_of"),
        P("pos", [4756], d="@4764", u="B Company of 2 Selangor", sd="C", pl="the town", rel="at"),
        P("pos", [4756], d="@4764", u="73 Field Battery", sd="C", pl="the river", rel="south_of", post="cover"),
        P("ord", [4769, 4770], d=D1 + "10", by="Line of Communication Area Brigade", to="Testerforce", act="reinforce", pl="Batu Tiga"),
        P("ord", [4769, 4771], d=D1 + "10", by="Line of Communication Area Brigade", to="Jamesforce", act="hold", pl="Batu Tiga"),
        P("ord", [4769, 4771], d=D1 + "10", by="Line of Communication Area Brigade", to="Richforce", act="withdraw", via="Telok Datok, Morib, Batu Laut and Sepang"),
        P("ord", [4769, 4771], d=D1 + "10", by="Line of Communication Area Brigade", to="Testerforce", act="withdraw", via="Puchong, Kg. Dingkil, Telok Datok, Morib and Sepang"),
        P("ord", [4769, 4771], d=D1 + "10", by="Line of Communication Area Brigade", to="Roseforce", act="withdraw", pl="Tanah Merah"),
        P("ord", [4769, 4772], d=D1 + "10", by="Line of Communication Area Brigade", to="all troops other than Roseforce", act="move", pl="Port Dickson"),
        P("cmd", [4796], d=D1 + "14", u="the forward area", sd="C", who="Gordon Bennett", ev="assumed"),
        P("cmd", [4796, 4797], d=D1 + "14", t="8 P.M.", u="south and east Johore", sd="C", who="Heath", ev="assumed"),
        P("ord", [4821, 4822], by="General Percival", to="15 Field Company", act="move", pl="Johore"),
        P("ord", [4821, 4822], by="General Percival", to="Line of Communication Headquarters and all volunteer units", act="move", pl="Singapore"),
        P("ord", [4821, 4822, 4829], by="General Percival", to="the Independent Gompany", act="move", pl="Batu Pahat", ocr=1, raw="Gompany"),
        P("ord", [4821, 4822, 4829], by="General Percival", to="3 Cavalry", act="move", pl="Batu Pahat"),
        P("ord", [4821, 4829], by="General Percival", to="D Company of 2 Malaya Regiment", act="move", pl="Koris aerodrome"),
        P("ord", [4821, 4829], by="General Percival", to="the remainder of the 11th Indian Division", act="move", pl="Rengam-Kluang area"),
        P("ord", [4821, 4830], by="General Percival", to="2/9 Jat", act="hold", pl="The Kluang aerodrome"),
        P("oob", [4830], u="2/9 Jat", sd="C", par="the 22nd Australian Brigade", rel="under_command"),
        P("pos", [4840], d="@4840", u="a brigade of the 9th Indian Division", sd="C", pl="between Batu Anam and Gemas", rel="between"),
        P("pos", [4840], d="@4840", u="the other brigade of the 9th Indian Division", sd="C", pl="Jementah", rel="near"),
        P("cmd", [4844], d=D1 + "15", u="3/16 Punjab", sd="C", who="Brigadier Moorhead", ev="assumed"),
        P("ord", [4845], d=D1 + "15", by="The new divisional commander", act="rest"),
        P("pos", [4846], d=D1 + "15", t="afternoon", u="2/9 Jat", sd="C", pl="Kahang", rel="at"),
        P("pos", [4846], d=D1 + "15", u="5/14 Punjab and 1 Bahawalpur State Infantry", sd="C", pl="Kluang", rel="at", post="garrison"),
    ],
    "gold_jm54.jsonl": [
        J("mv", [800], d=D1 + "01", u="the Yoshida Detachment", sd="J", fr="IPOH", via="the KINTA River", mode="boat"),
        J("mv", [800], d=D1 + "02", t="dawn", u="the Yoshida Detachment", sd="J", to="TELOK ANSON", kind="landing", mode="boat"),
        J("mv", [801], d=D1 + "02", u="The main force of the WATANABE Detachment", sd="J", to="this position", kind="advance"),
        J("oob", [802], d=D1 + "03", u="the main force of the detachment", sd="J", par="the Watanabe Detachment Commander", rel="under_command"),
        J("pos", [802], d=D1 + "03", u="the main force of the detachment", sd="J", pl="SUNGKEI", rel="at"),
        J("dem", [809], d=D1 + "04", obj="road", by="The Ando Unit", sd="J", eff="repaired"),
        J("dem", [809], d=D1 + "04", obj="bridge", by="The Ando Unit", sd="J", eff="repaired"),
        J("eng", [810], id="j13", d=D1 + "04", t="1700", att=["The Watanabe Detachment"], **{"def": ["the enemy"]}, out="withdrew"),
        J("ord", [840], d=D1 + "08", by="the Army", act="pursue"),
        J("ord", [857, 862], d="@861", by="the Army", to="The remaining force of the division", act="follow"),
        J("ord", [878], d="1941-12-23", by="The WAMI Detachment", to="one infantry battalion", act="occupy", pl="KUANTAN"),
        J("mv", [878, 879], d="1941-12-23", u="one infantry battalion", sd="J", fr="TORENGATA", to="the northern area of KUANTAN", via="KEMAMAN", kind="advance"),
        J("eng", [878, 880], id="j14", d="1941-12-29", att=["the detachment"], **{"def": ["the enemy"]}, out="unclear", tac=["env"]),
        J("pos", [878, 881], d="1941-12-31", t="early morning", u="The WAMI Detachment", sd="J", pl="KUANTAN", rel="at"),
        J("eng", [881], id="j15", d="1942-01-03", t="night", att=["the main force of the 56th Infantry Regiment"], **{"def": ["the enemy"]},
          out="overrun", tac=["night"]),
        J("oob", [883], u="the main force of the 55th Infantry Regiment of the 18th Division", sd="J", par="The KINIWA [sic] Detachment", rel="part_of"),
        J("mv", [883, 884], d="1941-12-28", u="The KINIWA [sic] Detachment", sd="J", to="KOTA BHARU", kind="landing", mode="sea"),
        J("mv", [883, 884], d="1941-12-28", u="The KINIWA [sic] Detachment", sd="J", fr="KOTA BHARU", to="KUANTAN", kind="reinforce"),
        J("oob", [883, 885], u="The KINIWA [sic] Detachment", sd="J", par="the WAMI Detachment Commander", rel="under_command"),
        J("mv", [900], d=D1 + "06", u="The Army Command Post", sd="J", fr="TAIPING", to="IPOH"),
        J("pos", [910], u="the 6/15 Brigade", sd="C", pl="MALACCA", rel="at", b="estimated"),
        J("pos", [910], u="the 45th Independent Brigade", sd="C", pl="MUAR", rel="at", b="estimated"),
        J("pos", [911], u="The Advance Unit (55th Brigade) of the English Army's 18th Division", sd="C", pl="BATU PAHAT", rel="at", b="estimated"),
        J("pos", [912], u="the 22nd Brigade", sd="C", pl="MERSING", rel="at", b="estimated"),
        J("pos", [912], u="the 27th Brigade", sd="C", pl="KLUANG and GEMAS", rel="at", b="estimated"),
        J("oob", [911], u="55th Brigade", sd="C", par="the English Army's 18th Division", rel="part_of", b="estimated"),
        J("oob", [912], u="the 22nd Brigade", sd="C", par="The 8th Division of the Australian Army", rel="part_of", b="estimated"),
        J("oob", [913], u="the 8th Brigade", sd="C", par="The Indian Army 9th Division", rel="part_of", b="estimated"),
        J("oob", [913], u="the 22nd Brigade", sd="C", par="The Indian Army 9th Division", rel="part_of", b="estimated"),
        J("mv", [913], u="The Indian Army 9th Division", sd="C", to="JOHORE", kind="withdraw", b="estimated"),
        J("pos", [915], u="the enemy", sd="C", pl="MALACCA, MUAR and GEMAS", rel="along", b="estimated"),
        J("x", [918], kind="intel", sd="C", pl="SINGAPORE", txt="fifty P-40 type planes arrived", b="reported"),
        J("x", [919], kind="intel", sd="C", pl="SINGAPORE", txt="Boeing B-17 bombers arrived", b="reported"),
        J("ord", [930, 935], d="@933", by="The Army", to="The 5th Division", act="support"),
        J("dem", [944], d="@944", obj="airfield", pl="KUALA LUMPUR", by="the main body of the Division", sd="J", eff="repaired"),
        J("eng", [954], id="j16", d=D1 + "15", att=["the KOUDA Detachment", "the KAWAMURA Unit"], **{"def": ["the strong enemy force"]},
          pl="GEMAS", rel="at", out="held"),
        J("eng", [955], id="j17", d=D1 + "16", att=["The 5th Division"], **{"def": ["the enemy force"]}, out="held"),
        J("ord", [956], d=D1 + "16", by="the Division Commander", to="the main bodies of the 41st and the 42nd Regiment", act="move",
          pl="the south area", c="m"),
        J("eng", [958], id="j18", d=D1 + "19", t="dawn", att=["The 5th Division"], **{"def": ["the enemy front"]}, pl="GEMAS", rel="at", out="overrun"),
        J("mv", [959], d=D1 + "19", t="1300", u="The 42nd Regiment", sd="J", to="a fork in a road west of SEGAMA (TN-?)", kind="advance"),
        J("mv", [959, 960], d=D1 + "19", u="the 41st Regiment", sd="J", to="a point 6KM. Southwest of BATU ANAM", kind="advance"),
        J("mv", [961], d=D1 + "19", t="night", u="the enemy", sd="C", fr="GEMAS", kind="withdraw"),
        J("ord", [962], d=D1 + "20", by="the 5th Division Commander", to="the newly arrived commander of the 21st Infantry Group", act="relieve"),
        J("oob", [962], d=D1 + "20", u="the 21st Infantry Regiment", sd="J", par="the 21st Infantry Group", rel="part_of"),
        J("pos", [962, 963], d=D1 + "21", t="1800", u="the 21st Infantry Regiment", sd="J", pl="LABIS", rel="at"),
        J("eng", [962, 963], id="j19", att=["the 21st Infantry Regiment"], **{"def": ["an enemy force"]}, pl="LABIS and YONPEN (TN-?)",
          rel="between", out="withdrew", c="m"),
        J("pos", [962, 963], d=D1 + "24", t="0830", u="the 21st Infantry Regiment", sd="J", pl="YONPEN (TN-?)", rel="at"),
        J("mv", [968], u="The KOKUSHI Pursuit Unit", sd="J", to="the MUAR River", kind="pursue"),
        J("mv", [968], u="the IWASE Pursuit Unit", sd="J", to="the MUAR River", kind="pursue"),
        J("mv", [971], d=D1 + "15", t="1800", u="the 1st Battalion", sd="J", fr="MALACCA", to="the area south of BATU PAHAT", mode="boat"),
        J("mv", [972], d=D1 + "15", t="night", u="The main body", sd="J", to="the MUAR River", kind="advance"),
        J("eng", [973], id="j20", d=D1 + "15", t="1100", att=["The IWASE Pursuit Unit"], **{"def": ["an enemy force of approximately 600"]},
          pl="MACHI (TN-?)", rel="near", out="withdrew", c="m"),
        J("ud", [973], d=D1 + "15", u="an enemy force", sd="C", men=600, nq="approx", b="claimed"),
    ],
    "gold_jm54_totals.jsonl": [
        J("eq", [1082], u="", sd="C", item="rolling_stock", n=800, nq="approx", how="captured", b="claimed"),
        J("eq", [1353], d="1942-02-15", u="", sd="C", item="rolling_stock", n=1000, nq="approx", how="captured", b="claimed"),
        J("ud", [393, 401], d="@401", u="MALAYAN", sd="C", nq="few", b="estimated"),
    ],
    "gold_percival.jsonl": [
        C("mv", [2099], d=D1 + "04", t="dawn", u="the 12 Brigade Group", sd="C", to="the Trolak sector", kind="redeploy"),
        C("mv", [2099], d=D1 + "04", t="dawn", u="the 28 Brigade Group", sd="C", to="harbours near Slim River Village", kind="redeploy"),
        C("x", [2107], kind="obstacle", sd="C", txt="large concrete cylinders sent up to block the road against tanks"),
        C("eq", [2126], d=D1 + "07", u="", sd="C", item="vehicle", nq="many", how="lost"),
        C("ord", [2128], d=D1 + "08", by="the Supreme Commander South-West Pacific", to="3 Indian Corps", act="withdraw", pl="Johore"),
        C("air", [2138, 2139], d=D1 + "04", sd="J", tgt="the Kluang aerodrome"),
        C("air", [2138, 2139], d=D1 + "04", t="night", sd="J", tgt="objectives in the Singapore area"),
        C("ord", [2144, 2146], d=D1 + "09", by="Percival", to="one Brigade Group, A.I.F.", act="move", pl="the Segamat area"),
        C("oob", [2144, 2151], d=D1 + "09", u="9 Indian Division", sd="C", par="A.I.F.", rel="under_command"),
        C("ord", [2144, 2151], d=D1 + "09", by="Percival", to="3 Indian Corps", act="hold", pl="South Johore"),
        C("cmd", [2161], d=D1 + "10", u="Westforce", sd="C", who="Maj.-Gen. Gordon Bennett", ev="assumed"),
        C("oob", [2172, 2173], d=D1 + "10", u="II Indian Division", sd="C", par="3 Indian Corps", rel="part_of", ocr=1, raw="II"),
        C("oob", [2174], d=D1 + "10", u="22 Australian Brigade Group", sd="C", par="Eastforce", rel="part_of"),
        C("oob", [2174], d=D1 + "10", u="2/17 Dogra Battalion", sd="C", par="Eastforce", rel="attached"),
        C("cmd", [2174], d=D1 + "10", u="Eastforce", sd="C", who="Brigadier Taylor", ev="assumed"),
        C("oob", [2172, 2175], d=D1 + "10", u="3 Corps Troops", sd="C", par="3 Indian Corps", rel="part_of"),
        C("ord", [2176], d=D1 + "10", by="Percival", to="3 Indian Corps", act="hold",
          pl="Johore south of and inclusive of the line Endau—G. Beremban—Kluang—Batu Pahat"),
        C("ord", [2177], d=D1 + "10", by="Percival", to="The ii Indian Division, less 12 Indian Infantry Brigade", act="rest", ocr=1, raw="ii"),
        C("ord", [2182], d=D1 + "12", by="Percival", act="hold", pl="The crossings over the Rivers Muar and Segamat"),
        C("ord", [2183], d=D1 + "12", by="Percival", act="hold", pl="West of River Muar", c="m"),
        C("ord", [2185], d=D1 + "12", by="Percival", to="the 45 Indian Brigade Group", act="hold", pl="the main coast road at Muar"),
        C("ord", [2196], to="The 9 Indian Division", act="withdraw", via="Bentong—Durian Tipus", c="m"),
        *[C("ord", [2200], to=u, act="delay", pl=p) for u in ["the n Indian Division", "L. of C. Troops"]
          for p in ["Seremban and Port Dickson", "Tampin and Malacca"]],
        C("ord", [2201], to="the 9 Division", act="withdraw", pl="Kuala Pilah", c="m"),
        C("mv", [2202, 2204], d=D1 + "10", t="late afternoon", u="the 28 Brigade Group", sd="C", to="Tampin", mode="mt", kind="withdraw"),
        C("mv", [2205], d=D1 + "09", t="night", u="The 6/15 Brigade Group", sd="C", fr="the Batu Arang area", kind="withdraw"),
        C("mv", [2205, 2206], d=D1 + "11", u="The 6/15 Brigade Group", sd="C", to="the Labu area west of Seremban", kind="withdraw"),
        C("cmd", [2219], d=D1 + "14", t="2000", u="South Johore", sd="C", who="The Commander 3 Indian Corps", ev="assumed"),
        C("pos", [2222, 2223], d=D1 + "14", u="Headquarters 3 Indian Corps", sd="C", pl="Johore Bahru", rel="at"),
    ],
    "gold_wigmore.jsonl": [
        W("pos", [356], d=D1 + "14", u="2/ 18th Garhwals", sd="C", pl="the junction of the roads Batu Anam to Jementah and Segamat to Jementah", rel="near"),
        W("pos", [356], d=D1 + "14", u="2/12th Frontier Force Regiment", sd="C", pl="between the Garhwals and the Sikhs", rel="between"),
        W("loss", [644], d=D1 + "15", u="the enemy", sd="J", cat="casualties", nq="many"),
        W("ud", [648], u="The 5th Division", sd="J", cond="tired", post="rest"),
        W("oob", [649, 650], u="the 1st Tank Regiment", sd="J", par="the Mukaide Force", rel="part_of"),
        W("oob", [651], d=D1 + "15", u="the 11th Infantry Regiment", sd="J", par="the 9th Brigade", rel="part_of", c="m"),
        W("oob", [649, 651], d=D1 + "15", u="the Mukaide Force", sd="J", par="the 9th Brigade", rel="under_command"),
        W("loss", [649, 651], u="the Mukaide Force", sd="J", cat="casualties", nq="many"),
    ],
}


def fix_kirby(recs):
    out = []
    for r in recs:
        s = r["s"]
        if r["r"] == "oob" and "par" not in r and s == [4947]:
            r = {**r, "u": "15th and 28th Brigades", "par": "11th Indian Division", "rel": "part_of",
                 "note": "round-1 fix: was 11th Indian Division composed_of with no par"}
        elif r["r"] == "oob" and "par" not in r and s == [4733, 4734, 4735, 4736]:
            out += [{"r": "oob", "src": "kirby1", "s": [4733, 4736], "u": u, "sd": "C", "par": "15th Brigade", "rel": "part_of",
                     "b": "stated", "c": "h", "note": "fix: split from 15th Brigade composed_of (footnote)"}
                    for u in ["the British Battalion", "1/14th Punjab", "3/16th Punjab", "2/16th Punjab"]]
            continue
        elif r["r"] == "oob" and "par" not in r and s == [4735]:
            out += [{"r": "oob", "src": "kirby1", "s": [4735], "u": u, "sd": "C", "par": "Brigadier Moir's force", "rel": "part_of",
                     "b": "stated", "c": "h", "note": "fix: split from Brigadier Moir's force composed_of"}
                    for u in ["3rd Cavalry", "3/17th Dogras", "Jat/Punjab Battalion", "1st Independent Company", "88th Field Regiment",
                              "73rd Field Battery", "272nd Anti-Tank Battery", "Roseforce", "two F.M.S.V.F. battalions",
                              "a light battery", "armoured car squadron (F.M.S.V.F.)"]]
            continue
        elif r["r"] == "oob" and "par" not in r and s == [5188]:
            out += [{"r": "oob", "src": "kirby1", "s": [5188], "u": u, "sd": "C", "par": "45th Indian Infantry Brigade", "rel": "part_of",
                     **({"ocr": 1, "raw": "4/g9th"} if "g9" in u else {}), "b": "stated", "c": "h",
                     "note": "fix: split from 45th Indian Infantry Brigade composed_of"}
                    for u in ["7/6th Rajputana Rifles", "4/g9th Jats", "5/18th Royal Garhwal Rifles"]]
            continue
        elif r["r"] == "air" and s == [4971, 4972, 4973] and "kill" in r:
            r = {k: v for k, v in r.items() if k != "kill"}
            r.update(lost=6, note="three daylight raids; c.56 serviceable Buffaloes; lost = Japanese fighters destroyed "
                     "(the 5 Buffaloes are an eq record)")
        elif r["r"] == "air" and s == [4974, 4975, 4976, 4977, 4978] and "lost" in r:
            r = {k: v for k, v in r.items() if k != "lost"}
            r.update(kill=200, note="approximately eighty bombers with fighters; some 200 civilian casualties; convoy not sighted; "
                     "the 3 intercepting fighters lost are an eq record")
        elif r["r"] == "ord" and s == [4904, 4905] and "pl" not in r:
            stages = [("north of Kuala Kubu", "roth January", [4904]), ("Ulu Yam", "4th January", [4904]),
                      ("Serendah", "16th January", [4904]), ("Seremban—Port Dickson", "21st January", [4904, 4905]),
                      ("Tampin", "24th January", [4904, 4905])]
            out += [{"r": "ord", "src": "kirby1", "s": ss, "d": "1942-01-05", "by": "Heath", "to": "11th Division", "act": "withdraw",
                     "pl": p, "until": u, **({"ocr": 1, "raw": u} if u[0] in "r4" else {}), "b": "stated", "c": "h",
                     "note": "fix: tentative withdrawal programme split into stages" + ("; '4th' is OCR for 14th" if u[0] == "4" else "")}
                    for p, u, ss in stages]
            continue
        out.append(r)
    return out


def fix_prasad(recs):
    return [r for r in recs if not (r["r"] == "loss" and r["s"] == [4290] and r.get("c") == "l")]


FIXES = {"gold_kirby.jsonl": fix_kirby, "gold_prasad.jsonl": fix_prasad}


def migrate(r):
    if r["r"] == "oob" and r.get("rel") == "composed_of" and "par" in r:
        r = {**r, "u": r["par"], "par": r["u"], "rel": "part_of"}
    if r["r"] == "oob" and r.get("rel") == "reinforced_by":
        r = {**r, "rel": "attached"}
    if r["r"] == "eq" and r.get("item") == "weapon" and "Rifles" in r.get("note", ""):
        r = {**r, "item": "rifle"}
    if r["r"] == "eq" and r.get("item") == "gun_field" and any(w in r.get("note", "") for w in
                                                                ("several types", "Cannons", "number of guns")):
        r = {**r, "item": "gun"}
    if r["r"] == "x" and r.get("kind") in X_MAP:
        r = {**r, "kind": X_MAP[r["kind"]]}
    return r


def set_dq(r, sents):
    r = dict(r)
    r.pop("dq", None)
    if "d" in r:
        txt = " ".join(sents[r["src"]][n] for n in r["s"])
        st = check.day_status(r["d"], txt)
        if st != "stated":
            r["dq"] = "ocr" if st == "ocr" else "ctx"
    return r


def key_order(r):
    keys = [k for k in ORDER if k in r] + [k for k in r if k not in ORDER and k not in ("b", "c", "note")] \
        + [k for k in ("b", "c", "note") if k in r]
    return {k: r[k] for k in keys}


def same(a, b):
    ign = {"note", "dq"}
    return {k: v for k, v in a.items() if k not in ign} == {k: v for k, v in b.items() if k not in ign}


def main():
    sents = check.load_sents(HERE / "seg")
    for name in sorted(p.name for p in HERE.glob("gold_*.jsonl")):
        path = HERE / name
        recs = [json.loads(line) for line in path.open() if line.strip()]
        n0 = len(recs)
        recs = [migrate(r) for r in recs if not (r["r"] == "x" and r.get("kind") == "terrain")]
        recs = FIXES.get(name, lambda x: x)(recs)
        added = 0
        for a in ADD.get(name, []):
            a = dict(a)
            if isinstance(a.get("d"), str) and a["d"].startswith("@"):
                last = int(a["d"][1:])
                d = next((r["d"] for r in recs if r["s"][-1] == last and "d" in r and r.get("note") != MARK), None)
                a.pop("d")
                if d:
                    a["d"] = d
            a = key_order(set_dq(a, sents))
            if not any(same(a, r) for r in recs):
                recs.append(a)
                added += 1
        recs = [key_order(set_dq(r, sents)) for r in recs]
        with path.open("w") as f:
            for r in recs:
                f.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")
        print(f"{name}: {n0} -> {len(recs)} records ({added} added this run, "
              f"{sum(r.get('note') == MARK for r in recs)} marked additions in file)")


if __name__ == "__main__":
    main()
