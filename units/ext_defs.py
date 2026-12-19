"""Unit definitions added on top of the prototype units (units/units_proto.csv) -- one row per unit.

Each entry: (id, side, short, name, echelon, type, parent_at_start, est_men, est_tanks, src, note, regex)
The regex is matched (re.search) against the normalised, OCR-repaired name (lower case, "the" removed, "(less ...)" removed,
quotes removed). Entries are tried in order by units/build_aliases.py AFTER the prototype rules, so the prototype's mappings
never change; put the more specific pattern first.

parent_at_start: the formation the unit belonged to on 8 Dec 1941 (Commonwealth: Kirby App.10 / Percival App.B), or on its
arrival / first appearance in the sources for later units and for the Japanese order of battle.
"""


def B(n, words, pre=r"(?:r\.? |royal |bn\.? |battalion )?"):
    """Battalion named '<n>[th] [Bn] <words>'; n may contain a slash, e.g. '2/ ?9'."""
    return rf"(?<![\d/]){n}(?:st|nd|rd|th)?[ /.-]*{pre}(?:{words})"


def N(n, words):
    """Regiment/brigade/division/battery: '<n>[th] <words>'."""
    return rf"(?<![\d/]){n}(?:st|nd|rd|th)?[ .-]*(?:british |indian |australian |independent )?(?:{words})"


FD = r"field (?:artillery )?(?:regiment|regt)|fd\.? ?regt|field regt"
BDE = r"(?:indian |ind\.? |infantry |inf\.? |british |australian |aus\.? |a\.?i\.?f\.? |imperial force |independent |composite )*(?:brigade|bde)"
CO = r"(?:field |fd\.? )?(?:company|coy)"

# fmt: off
DEFS = [
# ---------------------------------------------------------------- Commonwealth: commands, forces, areas
("C_SINGFORT","C","Singapore Fortress","Singapore Fortress (renamed Southern Area, Jan-Feb 1942)","fortress","hq","C_MALAYA","","","kirby/app10_oob.md; percival/appB_oob.md","Maj-Gen F. Keith Simmons",
    r"singapore fortress|southern area|commander southern|fortress commander|fixed defences|fortress headquarters|garrison of singapore|singapore garrison|singapore area|commander,? singapore"),
("C_AADEF","C","AA Defences","A.A. Defences, Malaya Command","force","aa","C_MALAYA","","","percival/appB_oob.md; kirby/app10_oob.md","",
    r"anti-aircraft defences|a\.?a\.? defences|\ba a defences"),
("C_COASTDEF","C","Coast Defences","Coast Defences, Singapore Fortress","force","coast","C_SINGFORT","","","percival/appB_oob.md","fixed defences are folded into C_SINGFORT unless 'coast'",
    r"coast defences|changi fire command|faber fire command|fire command"),
("C_PENANG","C","Penang Fortress","Penang Fortress","fortress","hq","C_IIICORPS","","","kirby/app10_oob.md; percival/appB_oob.md","Brig C. A. Lyon",
    r"penang fortress|garrison of penang|penang garrison|military commander at penang|garrison at penang|^penang$|brigadier lyon|penang"),
("C_AFDEF","C","Airfield Def Tps","Airfield Defence Troops (Indian State Forces)","force","inf","C_IIICORPS","","","kirby/app10_oob.md","Bahawalpur, Hyderabad, Mysore ISF",
    r"airfield defence troops"),
("C_SARAWAK","C","OC Tps Sarawak","O.C. Troops Sarawak and Brunei","force","hq","C_MALAYA","","","kirby/app10_oob.md; percival/appB_oob.md","Lt-Col C. M. Lane; 2/15 Punjab + RA det",
    r"sarawak|brunei"),
("C_CHRISTMAS","C","Christmas Is.","O.C. Troops Christmas Island (R.A. detachment)","det","coast","C_MALAYA","","","kirby/app10_oob.md","",r"christmas is"),
("C_FMSVF","C","FMSVF","Federated Malay States Volunteer Force","force","vol","C_LOC","","","kirby/app10_oob.md (H.Q. F.M.S.V.F. under L. of C. Area)","Perak, Selangor, N.Sembilan, Pahang battalions",
    r"f\.?m\.?s\.?v\.?f|volunteer force|volunteers|fms volunteer|state volunteer|pahang volunteer|perak volunteer|johore volunteer|volunteer engineer|state engineers"),
("C_SSVF","C","SSVF","Straits Settlements Volunteer Force","force","vol","C_SINGFORT","","","percival/appB_oob.md; reconstructed/oob_1942-02-08.csv","Col Grimwood (Feb 1942); 1st, 2nd, 4th SSVF Bns",
    r"s\.?s\.?v\.?f|straits settlements volunteer"),
("C_JOHOREMF","C","Johore Mil Forces","Johore Military Forces","force","inf","C_MALAYA","","","wig/kirby (named in oob records)","Johore State forces",r"johore military forces"),
("C_DALFORCE","C","Dalforce","Dalforce (Chinese irregulars, Lt-Col J. D. Dalley)","force","irreg","C_MALAYA","2000","","reconstructed/oob_1942-02-08.csv","'initial 2,000 planned'; companies attached to Area commands",
    r"dalforce|chinese irregular|dalley"),
("C_WESTAREA","C","Western Area","Western Area, Singapore Island (8th Australian Division, Feb 1942)","force","hq","C_MALAYA","","","reconstructed/oob_1942-02-08.csv; kirby p.362","Maj-Gen H. G. Bennett; from c. 1942-01-31 reorganisation",
    r"western area|commander western"),
("C_NORTHAREA","C","Northern Area","Northern Area, Singapore Island (III Indian Corps, Feb 1942)","force","hq","C_MALAYA","","","reconstructed/oob_1942-02-08.csv","Lt-Gen Heath",r"northern area"),
("C_KROHCOL","C","Krohcol","Krohcol (Kroh road force, 3/16 Punjab + 5/14 Punjab etc.)","force","inf","C_IIICORPS","","","kirby/app10_oob.md notes 1-2","Lt-Col Moorhead; dated attachment, not a parent change",
    r"krohcol|kroh column|commander krohcol|moorhead"),
("C_LAYCOL","C","Laycol","Laycol (6 Bde column, Brig Lay)","force","inf","C_11DIV","","","extract (kirby/prasad)","",r"laycol"),
("C_BANCOL","C","Bancol","Bancol","force","inf","C_11DIV","","","extract","",r"bancol"),
("C_MASSY","C","Massy Force","Massy Force (55th Bde, Brig Massy-Beresford)","force","inf","C_18DIV","","","extract (kirby/prasad)","",r"massy ?force|massy-?beresford|massy"),
("C_TOM","C","Tomforce","Tomforce","force","inf","C_MALAYA","","","extract","",r"tom ?force|tom's force"),
("C_MERRETT","C","Merrett's Force","Merrett's Force","force","inf","C_8AUSDIV","","","extract","Maj R.O. Merrett (2/20 Bn, OC A Coy); composite 2/19-2/20 force, 9-11 Feb 1942; wounded night 10/11 Feb (awm52-2-20:p25-26)",r"merrett"),
("C_MURRAY","C","Murray Force","Murray Force","force","inf","C_MALAYA","","","extract","",r"murray force"),
("C_MACFORCE","C","Macforce","Macforce","force","inf","C_MALAYA","","","extract","",r"macforce"),
("C_HOLMES","C","Holmes Force","Holmes Force (Lt-Col Holme)","force","inf","C_MALAYA","","","extract","",r"holmes? ?force|lieut\.?-colonel holme|force under lieut.?-colonel holme"),
("C_WELLS","C","Wells Force","Wells Force","force","inf","C_MALAYA","","","extract","",r"wells? ?force"),
("C_ANDERSON","C","Anderson's Column","Anderson's column / force (2/19 Bn AIF at Muar)","force","inf","C_27AUSBDE","","","extract","Lt-Col C. G. W. Anderson, 2/19 Bn AIF",r"anderson"),
("C_NORGROUP","C","Norgroup","Norgroup (Northern group, Singapore)","force","inf","C_MALAYA","","","extract","",r"norgroup"),
("C_ZFORCE","C","Force Z","Force Z (Prince of Wales, Repulse and escort)","force","naval","C_ABDA","","","extract","naval; not a ground unit",r"force z|z force|force .?z.?"),
("C_KUANTANF","C","Kuantan Force","Kuantan Force (22nd Indian Bde area)","force","inf","C_IIICORPS","","","extract","Commander Kuantan Force",r"kuantan force|commander kuantan"),
("C_BATUPAHAT","C","Batu Pahat Force","Batu Pahat Force","force","inf","C_WESTFORCE","","","extract","",r"batu pahat force|commander batu pahat|brigade in batu pahat|garrison of batu pahat|batu pahat"),
("C_MUARFORCE","C","Muar Force","Muar Force","force","inf","C_WESTFORCE","","","extract","",r"muar force|commander muar force"),
("C_KELANTANF","C","Kelantan Force","Kelantan Force (8th Ind Bde, Brig Key)","force","inf","C_9DIV","","","extract","",r"kelantan force|commander,? kelantan"),
("C_ENDAUF","C","Endau Force","Endau Force","force","inf","C_EASTFORCE","","","extract","",r"endau force"),
("C_COVERING","C","Covering Force","Covering Force (Johore)","force","inf","C_MALAYA","","","extract","",r"covering force"),
("C_CMDRESERVE","C","Command Reserve","Command Reserve (Singapore, Feb 1942)","force","inf","C_MALAYA","","","reconstructed/oob_1942-02-08.csv","12th Bde, 5/2 Punjab, 15 Bde",r"command reserve"),
("C_CHANGI","C","Changi","Changi fire command / area","force","coast","C_SINGFORT","","","extract","",r"^changi$"),
("C_ARMOURTRAIN","C","Armoured train","Armoured train (FMS Railways)","det","armour","C_MALAYA","","","extract","",r"armoured train"),
# ---------------------------------------------------------------- Commonwealth: higher
("C_6BDE","C","6 Ind Bde","6th Indian Infantry Brigade","bde","hq","C_11DIV","","","kirby/app10_oob.md","Brig W. O. Lay",
    N("6",BDE)+r"|brigadier lay|6 brigade"),
("C_44BDE","C","44 Ind Bde","44th Indian Infantry Brigade","bde","hq","C_8AUSDIV","","","reconstructed/oob_1942-02-08.csv; prasad","arrived 22 Jan 1942; Brig Ballentine",
    N("44",BDE+r"(?: group)?")+r"|ballentine|44 (?:indian )?brigade"),
("C_54BDE","C","54 Bde","54th Infantry Brigade (18th Division)","bde","hq","C_18DIV","","","kirby/app21_18div.md","Brig E. H. W. Backhouse",N("54",BDE)),
("C_55BDE","C","55 Bde","55th Infantry Brigade (18th Division)","bde","hq","C_18DIV","","","kirby/app21_18div.md","Brig T. H. Massy-Beresford",N("55",r"(?:british )?"+BDE)),
("C_1MALAYBDE_ALIAS_X","C","","","","","","","","","","(?!x)x"),   # placeholder never matches (kept out of units.csv)
("C_2SSVFBDE","C","SSVF Bde","Straits Settlements Volunteer Force brigade","bde","vol","C_SSVF","","","reconstructed/oob_1942-02-08.csv","1st, 2nd, 4th SSVF Bns",r"ssvf bde|volunteer infantry brigades"),
("C_WESTFORCEDET","C","","","","","","","","","","(?!x)x"),
# ---------------------------------------------------------------- Commonwealth: battalions
("C_1MANCH","C","1 Manchester","1st Manchester Regiment (MG Bn)","bn","mg","C_2MALAYABDE","","","kirby/app10_oob.md","",B("1","manchester")),
("C_2GORDON","C","2 Gordons","2nd Gordon Highlanders","bn","inf","C_2MALAYABDE","","","kirby/app10_oob.md","",B("2","gordon")+r"|gordons"),
("C_1MALAY","C","1 Malay Regt","1st Malay Regiment","bn","inf","C_1MALAYABDE","","","kirby/app10_oob.md","",
    r"(?<![\d/])1(?:st)?[ /.]*mala(?:y|ya)[ ](?:regiment|regt|battalion|infantry(?! brigade))|\bi malaya battalion|1 malaya regiment|1 mala(?:y|ya) bn"),
("C_MALAYREGT","C","Malay Regt","Malay Regiment (battalion not specified)","regt","inf","C_1MALAYABDE","","","kirby/app10_oob.md","",r"malay(?:a)? regiment|malay battalions|malay regt"),
("C_2ESURREY","C","2 E Surrey","2nd East Surrey Regiment","bn","inf","C_6BDE","","","kirby/app10_oob.md","amalgamated into the British Battalion (C_BRITBN) Dec 1941",
    r"(?<![\d/])2(?:nd)?[ /.]*(?:east )?surrey|east surrey|surreys"),
("C_1LEIC","C","1 Leicesters","1st Leicestershire Regiment","bn","inf","C_15BDE","","","kirby/app10_oob.md","amalgamated into the British Battalion",
    r"(?<![\d/])[1i](?:st)?[ /.]*leicester|leicester|rst leicester"),
("C_1_8PJB","C","1/8 Punjab","1/8th Punjab Regiment","bn","inf","C_6BDE","","","kirby/app10_oob.md","",B("1/ ?8",r"punjab")),
("C_1_13FFR","C","1/13 FFR","1/13th Frontier Force Rifles","bn","inf","C_8BDE","","","kirby/app10_oob.md","",B("1/ ?13",r"frontier force|f\.?f\.?")),
("C_6_1PJB","C","6/1 Punjab","6/1st Punjab Regiment","bn","inf","C_44BDE","","","reconstructed/oob_1942-02-08.csv","",B("6/ ?1","punjab")),
("C_7_8PJB","C","7/8 Punjab","7/8th Punjab Regiment","bn","inf","C_44BDE","","","reconstructed/oob_1942-02-08.csv","",B("7/ ?8","punjab")),
("C_6_14PJB","C","6/14 Punjab","6/14th Punjab Regiment","bn","inf","C_44BDE","","","reconstructed/oob_1942-02-08.csv","",B("6/ ?14","punjab")),
("C_9_14PJB","C","9/14 Punjab","9/14th Punjab Regiment","bn","inf","C_44BDE","","","extract (prasad/wigmore)","not on the Feb OOB tree",B("9/ ?14","punjab")),
("C_1HYDISF","C","1 Hyderabad ISF","1st Hyderabad Infantry (Indian State Forces)","bn","inf","C_AFDEF","","","kirby/app10_oob.md","",r"hyderabad (?:state )?infantry|hyderabad i\.?s\.?f|1 hyderabad"),
("C_1MYSISF","C","1 Mysore ISF","1st Mysore Infantry (Indian State Forces)","bn","inf","C_AFDEF","","","kirby/app10_oob.md","",r"mysore"),
("C_JINDISF","C","Jind ISF","Jind Infantry (Indian State Forces)","bn","inf","C_SINGFORT","","","kirby/app10_oob.md","",r"jind"),
("C_KAPISF","C","Kapurthala ISF","Kapurthala Infantry (Indian State Forces)","bn","inf","C_SINGFORT","","","kirby/app10_oob.md","",r"kapurthala"),
("C_2_18AIF","C","2/18 Bn AIF","2/18th Battalion AIF","bn","inf","C_22AUSBDE","","","kirby/app10_oob.md","Lt-Col Varley",r"(?<![\d/])2/ ?18(?:th)?[ -]*(?:australian |a\.?i\.?f\.? |imperial force |bn\.? |battalion)+|(?<![\d/])2/ ?18(?:th)?$|2/ ?18(?:th)? aus"),
("C_2_19AIF","C","2/19 Bn AIF","2/19th Battalion AIF","bn","inf","C_22AUSBDE","","","kirby/app10_oob.md","Lt-Col Anderson (VC), Muar",r"(?<![\d/])2/ ?19(?:th)?(?![\d/])"),
("C_2_20AIF","C","2/20 Bn AIF","2/20th Battalion AIF","bn","inf","C_22AUSBDE","","","kirby/app10_oob.md","Lt-Col Assheton",r"(?<![\d/])2/ ?20(?:th)?(?![\d/])"),
("C_2_4MG","C","2/4 MG Bn AIF","2/4th Machine Gun Battalion AIF","bn","mg","C_8AUSDIV","","","reconstructed/oob_1942-02-08.csv","companies spread over Aus brigades",r"2/ ?4(?:th)?[ -]*(?:australian )?(?:machine|m\.?g)|(?<![\d/])2/ ?4(?:th)?$|machine-gun battalion"),
("C_ASRB","C","Aus Spec Reserve Bn","Australian Special Reserve Battalion","bn","inf","C_WESTAREA","440","","reconstructed/oob_1942-02-08.csv","Maj A. E. Saggers; formed from reinforcements, completed 8 Feb 1942",r"special reserve|saggers"),
("C_XBN","C","'X' Battalion","'X' Battalion (improvised, Lt-Col Boyes)","bn","inf","C_WESTAREA","","","reconstructed/oob_1942-02-08.csv","",r"(?:^|\b)x battalion|boyes"),
("C_2_15PJB","C","2/15 Punjab","2/15th Punjab Regiment","bn","inf","C_SARAWAK","","","kirby/app10_oob.md","Kuching, Sarawak",B("2/ ?15","punjab")),
("C_5_14_ALT","C","","","","","","","","","","(?!x)x"),
# 18th British Division
("C_5NORF","C","5 R Norfolk","5th Royal Norfolk Regiment","bn","inf","C_53BDE","","","kirby/app21_18div.md","",r"(?<![\d/])5(?:th)?[ /.]*(?:r\.? |royal )?norfolk|(?<![\d/])5/norfolk"),
("C_6NORF","C","6 R Norfolk","6th Royal Norfolk Regiment","bn","inf","C_53BDE","","","kirby/app21_18div.md","",r"(?<![\d/])6(?:th)?[ /.]*(?:r\.? |royal )?norfolk"),
("C_4NORF","C","4 R Norfolk","4th Royal Norfolk Regiment","bn","inf","C_54BDE","","","kirby/app21_18div.md","",r"(?<![\d/])4(?:th)?[ /.]*(?:r\.? |royal )?norfolk"),
("C_NORFOLKS","C","Norfolks","Norfolk battalion (number not stated)","bn","inf","C_53BDE","","","extract","",r"norfolks?$|(?:^|\b)norfolk$"),
("C_4SUFF","C","4 Suffolk","4th Suffolk Regiment","bn","inf","C_54BDE","","","kirby/app21_18div.md","",r"(?<![\d/])4(?:th)?[ /.]*suffolk"),
("C_5SUFF","C","5 Suffolk","5th Suffolk Regiment","bn","inf","C_54BDE","","","kirby/app21_18div.md","",r"(?<![\d/])5(?:th)?[ /.]*suffolk"),
("C_2CAMB","C","2 Cambs","2nd Cambridgeshire Regiment","bn","inf","C_53BDE","","","kirby/app21_18div.md","",r"(?<![\d/])2(?:nd)?[ /.]*cambridgeshire|(?<![\d/])2/cambridgeshire"),
("C_1CAMB","C","1 Cambs","1st Cambridgeshire Regiment","bn","inf","C_55BDE","","","kirby/app21_18div.md","",r"(?<![\d/])1(?:st)?[ /.]*cambridgeshire|cambridgeshire"),
("C_5BEDS","C","5 Beds & Herts","5th Bedfordshire and Hertfordshire Regiment","bn","inf","C_55BDE","","","kirby/app21_18div.md","",r"(?<![\d/])5(?:th)?[ /.]*(?:bedfordshire|bedfs|beds)"),
("C_1_5SHERW","C","1/5 Sherwood F","1/5th Sherwood Foresters","bn","inf","C_55BDE","","","kirby/app21_18div.md","",r"1/ ?5(?:th)?[ /.]*sherwood|sherwood forester"),
("C_9NF","C","9 R Northumb Fus","9th Royal Northumberland Fusiliers (MG Bn)","bn","mg","C_18DIV","","","kirby/app21_18div.md","landed 5 Feb 1942",r"northumberland fusiliers|northumb|9th r\.? ?n"),
("C_18RECON","C","18 Recce","18th Battalion Reconnaissance Corps","bn","recce","C_18DIV","","","kirby/app21_18div.md","",r"18(?:th)?[ -]*(?:bn\.? |battalion )?recon|18th battalion reconnaissance"),
("C_118FD","C","118 Fd","118th Field Regiment RA","regt","arty","C_18DIV","","","kirby/app21_18div.md","",N("118",FD)),
("C_135FD","C","135 Fd","135th Field Regiment RA (Hertfordshire Yeomanry)","regt","arty","C_18DIV","","","kirby/app21_18div.md; reconstructed/oob_1942-02-08.csv","24 guns",N("135",FD)),
("C_148FD","C","148 Fd","148th Field Regiment RA","regt","arty","C_18DIV","","","kirby/app21_18div.md","",N("148",FD)),
("C_125ATK","C","125 A/Tk","125th Anti-Tank Regiment RA","regt","arty","C_18DIV","","","kirby/app21_18div.md","",N("125",r"anti-?tank|a/?tk")),
("C_85ATK","C","85 A/Tk","85th Anti-Tank Regiment RA","regt","arty","C_IIICORPS","","","reconstructed/oob_1942-02-08.csv","",N("85",r"anti-?tank|a/?tk")),
("C_100LTSQN","C","100 Lt Tank Sqn","100th Light Tank Squadron","sqn","armour","C_IIICORPS","","","reconstructed/oob_1942-02-08.csv","",r"(?<![\d/])(?:100|rooth|1oo)(?:th)?[ .-]*(?:light )?tank"),
("C_5FD","C","5 Fd","5th Field Regiment RA","regt","arty","C_9DIV","","","kirby/app10_oob.md","",N("5",FD)),
("C_2_10FD","C","2/10 Fd","2/10th Field Regiment AIF","regt","arty","C_8AUSDIV","","","kirby/app10_oob.md","",r"2/ ?10(?:th)?[ -]*(?:field|fd)"),
("C_4ATKAUS","C","4 A/Tk AIF","4th Anti-Tank Regiment AIF","regt","arty","C_8AUSDIV","","","kirby/app10_oob.md","",r"4(?:th)?[ -]*(?:aus\w* )?anti-?tank"),
("C_21MTN","C","21 Mtn Bty","21st Mountain Battery","bty","arty","C_8BDE","","","kirby/app10_oob.md; bmh/9ind note 3","Kirby App.10: 8 Ind Bde '21st Mtn. Bty. (less one section)', one section with 22 Ind Bde; detached from 22 Mtn Regt (bmh/9ind note 3; App.10 '22nd Mtn. Regt. (less 21st Mtn. Bty.)'); parent was C_22MTN before the bmh cross-check",r"(?<![\d/])21(?:st)?[ -]*(?:indian )?mountain"),
("C_7COAST","C","7 Coast","7th Coast Regiment RA","regt","coast","C_SINGFORT","","","kirby/app10_oob.md","",N("7","coast")),
("C_9COAST","C","9 Coast","9th Coast Regiment RA","regt","coast","C_SINGFORT","","","kirby/app10_oob.md","",N("9","coast")),
("C_16DEF","C","16 Defence","16th Defence Regiment RA","regt","coast","C_SINGFORT","","","kirby/app10_oob.md","",N("16",r"defence")),
("C_11COAST","C","11 Coast","11th Coast Regiment (Penang)","regt","coast","C_PENANG","","","kirby/app10_oob.md","",N("11",r"coast")),
("C_3AA","C","3 HAA","3rd Heavy Anti-Aircraft Regiment RA","regt","aa","C_AADEF","","","kirby/app10_oob.md","",r"(?<![\d/])3(?:rd)?[ -]*(?:hy\.? |heavy )?a\.?a\.?[ -]*(?:regt|regiment)"),
("C_1HAA","C","1 HAA HKSRA","1st Heavy AA Regiment (HKSRA)","regt","aa","C_AADEF","","","kirby/app10_oob.md","",N("1",r"hy\.? a\.?a|heavy anti")),
("C_2HAA","C","2 HAA HKSRA","2nd Heavy AA Regiment (HKSRA)","regt","aa","C_AADEF","","","kirby/app10_oob.md","",N("2",r"hy\.? a\.?a|heavy anti")),
("C_3LAA","C","3 LAA HKSRA","3rd Light AA Regiment (HKSRA)","regt","aa","C_AADEF","","","kirby/app10_oob.md","",N("3",r"lt\.? a\.?a|light anti")),
("C_6HAA","C","6 HAA","6th Heavy Anti-Aircraft Regiment RA (arrived Jan 1942)","regt","aa","C_AADEF","","16","kirby1:4414","16 guns (kirby1:4414); added round 2",N("6",r"hy\.? a\.?a|heavy anti")),
("C_35LAA","C","35 LAA","35th Light Anti-Aircraft Regiment RA (arrived Jan 1942)","regt","aa","C_AADEF","","24","kirby1:4414","24 guns (kirby1:4414); added round 2",N("35",r"lt\.? a\.?a|light anti")),
("C_7MTNBTY","C","7 Mtn Bty","7th Indian Mountain Battery (Kedah covering detachment, Dec 1941)","bty","arty","C_11DIV","","","prasad:2990","with the Padang Besar forward covering detachment (prasad:2990) and 5/14 Punjab (prasad:3170); parent assumed 11 Div; added round 2",r"(?<![\d/])7(?:th)?[ -]*(?:indian )?mountain"),
("C_1AAIA","C","1 AA IA","1st AA Regiment Indian Artillery","regt","aa","C_AADEF","","","kirby/app10_oob.md","",r"1(?:st)? a\.?a\.? regt"),
("C_5SL","C","5 S/L","5th Searchlight Regiment RA","regt","aa","C_AADEF","","","kirby/app10_oob.md","",N("5",r"s/l|searchlight")),
("C_35FORT","C","35 Fortress Coy","35th Fortress Company RE","coy","eng","C_SINGFORT","","","kirby/app10_oob.md","",N("35",r"fortress")),
("C_41FORT","C","41 Fortress Coy","41st Fortress Company RE","coy","eng","C_SINGFORT","","","kirby/app10_oob.md","",N("41",r"fortress")),
("C_36FORT","C","36 Fortress Coy","36th Fortress Company","coy","eng","C_PENANG","","","kirby/app10_oob.md","",N("36",r"fortress")),
("C_17FDCOY","C","17 Fd Coy","17th Field Company S&M","coy","eng","C_6BDE","","","kirby/app10_oob.md","",N("17",CO)),
("C_19FDCOY","C","19 Fd Coy","19th Field Company S&M","coy","eng","C_8BDE","","","kirby/app10_oob.md","",N("19",CO)),
("C_22FDCOY","C","22 Fd Coy","22nd Field Company S&M","coy","eng","C_22BDE","","","kirby/app10_oob.md","",N("22",CO)),
("C_43FDPARK","C","43 Fd Park Coy","43rd Field Park Company S&M","coy","eng","C_11DIV","","","kirby/app10_oob.md","",N("43",r"(?:field |fd\.? )?park")),
("C_42FDPARK","C","42 Fd Park Coy","42nd Field Park Company S&M","coy","eng","C_9DIV","","","kirby/app10_oob.md","",N("42",r"(?:field |fd\.? )?park")),
("C_287FDCOY","C","287 Fd Coy","287th Field Company RE","coy","eng","C_18DIV","","","kirby/app21_18div.md","",N("287",CO)),
("C_288FDCOY","C","288 Fd Coy","288th Field Company RE","coy","eng","C_18DIV","","","kirby/app21_18div.md","",N("288",CO)),
("C_560FDCOY","C","560 Fd Coy","560th Field Company RE","coy","eng","C_18DIV","","","kirby/app21_18div.md","",N("560",CO)),
("C_2_10FDCOY","C","2/10 Fd Coy","2/10th Field Company AIF","coy","eng","C_8AUSDIV","","","kirby/app10_oob.md","",r"2/ ?10(?:th)?[ -]*(?:field |fd\.? )?(?:company|coy)"),
("C_2_12FDCOY","C","2/12 Fd Coy","2/12th Field Company AIF","coy","eng","C_8AUSDIV","","","kirby/app10_oob.md","",r"2/ ?12(?:th)?[ -]*(?:field |fd\.? )?(?:company|coy)"),
("C_27FDAMB","C","27 Fd Amb","27th Field Ambulance","coy","med","C_11DIV","","","extract","",r"27 field ambulance"),
("C_3_17DOGB","C","","","","","","","","","","(?!x)x"),
("C_15BDE_MTN","C","","","","","","","","","","(?!x)x"),
("C_RAAFWING","C","","","","","","","","","","(?!x)x"),
# Commonwealth air (ground-relevant only: named as `u`/`by`/`to` in ground-war records)
("C_AIRHQ","C","Air HQ FE","Air Headquarters Far East (AVM Pulford)","command","air","C_ABDA","","","extract","Air Marshal Pulford; named as issuer of orders",r"air headquarters|air marshal pulford|air officer commanding|pulford|a\.?o\.?c\.?$"),
("C_RAF","C","RAF","Royal Air Force (Far East)","command","air","C_AIRHQ","","","extract","",r"royal air force|^r\.?a\.?f\.?$|british air|air force|our air force|our aircraft"),
("C_RAAF","C","RAAF","Royal Australian Air Force","command","air","C_AIRHQ","","","extract","",r"royal australian air force|r\.?a\.?a\.?f\.?"),
("C_225BG","C","225 Bomber Group","225 (B) Group, Sumatra","group","air","C_AIRHQ","","","extract","",r"225 ?\(?b\)? group|225 bomber"),
("C_FLTSQN","C","RAF squadrons","RAF/RAAF squadrons (numbered squadron named in text)","sqn","air","C_AIRHQ","","","extract","one id for all numbered squadrons; the number is in the raw name",
    r"(?:no\.? ?)?\d+ ?\((?:f|b|fb)\) ?sq|(?:no\.? ?)?\d+ squadron|squadron r\.?a\.?a\.?f|sqn r\.?a\.?f|\bsquadron\b.*(?:r\.?a\.?f|r\.?a\.?a\.?f)"),
# ---------------------------------------------------------------- Japanese
("J_ARMYART","J","Army Arty","25th Army directly controlled artillery (Army Artillery Unit)","grp","arty","J_25ARMY","","","jm54:1135","3rd and 18th HFA, 2nd Ind Heavy Arty, 1st Air Brigade (JM-54 list)",
    r"army artillery|directly controlled army artillery|directly controlled artillery|army artillery unit|medium artillery unit"),
("J_ARMYAD","J","Army AA","25th Army Air Defense Unit (17th Field Air Defence Unit)","grp","aa","J_25ARMY","","","kirby/app15.md; jm54:1136","= 17th Field Air Defence Unit (第十七野戦防空隊) in the 16 Nov 1941 OOB: Fd AA Bns 33, 34, 35, 51; Ind Fd AA Coys 21, 26, 35 (jacar:C14060009300@0479; @0484)",r"army air defen[cs]e|17th field air defen|17th anti-aircraft headquarters|field anti-aircraft|army anti-aircraft|mobile anti-aircraft"),
("J_ARMYXING","J","Army Crossing Unit","25th Army Crossing Operations Unit (Johore Strait)","grp","eng","J_25ARMY","","","jm54:1137","engineers + bridging companies for the crossing",r"army crossing operations|crossing operations unit|engineer unit for crossing"),
("J_3AIR","J","3 Air Div","3rd Air Group / Air Division (Lt-Gen Sugawara)","div","air","J_SOUTHERN","","","prasad/appH_japanese_units.md","'3 Air Division' (Prasad); JM-54 '3rd Air Group/Corps'",r"3rd air (?:group|corps|division)|3 air div|air division|third air|air group|air corps"),
("J_15ARMY","J","15 Army","Japanese 15th Army","army","hq","J_SOUTHERN","","","jm54","Burma/Thailand",r"15th army|xv japanese army|xv army|15th cavalry corps(?! )|^15th army"),
("J_16ARMY","J","16 Army","Japanese 16th Army","army","hq","J_SOUTHERN","","","jm54:1397","received 2nd Tank Regt 4 Jan 1942 (JM-54)",r"16th army"),
("J_55DIV","J","55 Div","Japanese 55th Division","div","hq","J_15ARMY","","","kirby p.3184","143rd Inf Regt part of it",r"55th division"),
("J_56DIV","J","56 Div","Japanese 56th Division","div","hq","J_25ARMY","","","kirby/app15.md note 2","allotted to 25th Army but did not join; in 25 Army OOB from 27 Nov 1941 (pencil, IGHQ order 大陸命574; jacar:C14060009300@0478)",r"56th division"),
("J_38DIV","J","38 Div","Japanese 38th Division","div","hq","J_25ARMY","","","jm54:1402","newly arrived Feb 1942",r"38th division"),
("J_143INF","J","143 Inf","143rd Infantry Regiment (55th Division)","regt","inf","J_55DIV","","","kirby p.3184","",r"143rd (?:infantry )?regt|143rd regiment|143rd infantry"),
("J_23BDE","J","23 Inf Bde","23rd Infantry Brigade (Takumi Detachment)","bde","hq","J_18DIV","","","kirby/app15.md; prasad/appH","Maj-Gen H. Takumi; 55th + 56th Inf; Kota Bharu landing",
    r"23rd infantry (?:brigade|group)|23rd brigade|kota ?bharu detachment|takumi|23 inf"),
("J_35BDE","J","35 Inf Bde","35th Infantry Brigade (Kawaguchi Detachment; Borneo)","bde","hq","J_18DIV","","","kirby/app15.md; prasad/appH","Maj-Gen K. Kawaguchi; Kawaguchi Det = 35 Bde HQ + 124th Inf only, to Borneo (Miri 16 Dec 1941; ja.wikipedia 第18師団 / 英領ボルネオ作戦). The 114th Inf stayed with 18th Div and fought in Malaya (see J_114INF)",r"35th infantry brigade|kawaguchi"),
("J_124INF","J","124 Inf","124th Infantry Regiment (Borneo)","regt","inf","J_35BDE","","","kirby/app15.md","not in Malaya",r"124th (?:infantry )?reg"),
("J_3GDS","J","3 Gds","3rd Guards Infantry Regiment","regt","inf","J_IGD","","","kirby/app15.md; prasad/appH","Col Oinuma; guard duty in French Indo-China; one bn (III/3) crossed to Singapore",r"3rd guards?|3 gi\b|\biii/3rd guard|3rd konoye"),
("J_GDSINFGP","J","Gds Inf Gp","Guards Infantry Group Headquarters","bde","hq","J_IGD","","","kirby/app15.md","Maj-Gen Kobayashi",r"guards infantry group|infantry group headquarter|assault group"),
("J_MASAKI","J","Masaki Det","Masaki Detachment (Imperial Guards advance, 4 Gds nucleus)","det","mixed","J_IGD","","","jm54:582","Guards 4 Inf Regt + 1 FA bn + 1 engr coy + medical/water parts (jacar:C14110570400@0371); JM-54 \"5th Guards nucleus\" (jm54:582); under GOC 5 Div 15/18-25 Dec; direct Army control 12 Dec 1941",r"masaki"),
("J_5RECON","J","5 Recon","5th Reconnaissance Regiment","regt","recce","J_5DIV","","","kirby/app15.md","",r"5th reconnaissance|5th cavalry|reconnaissance regiment|reconnaissance unit|4/5 cavalry|5th recce"),
("J_SAEKI","J","Saeki Det","Saeki Detachment (JM-54 SAENI/SAINI/SAHEKI Unit: 5th Recon Regt nucleus + tank company)","det","recce","J_5DIV","","","jm54:458-473","VERIFIED: SAENI/SAINI (Jitra, 5th Recon Regt nucleus, 581 men: jm54 038:26-32, 040:5-12) and SAHEKI (Kluang/Zeraman, jm54 093:16, 094:4) = jm54 TOC 008:10 SAEKI Detachment; Kluang employment had 1 inf bn + art/eng coys (composition differs)",r"sa(?:e|h?e)(?:ni|ki|ini)|saini|saheki|saeki|seki unit"),
("J_5FA","J","5 FA","5th Field Artillery Regiment","regt","arty","J_5DIV","","","kirby/app15.md","",r"5th field artillery|5th artillery|iii/5th field|5th f\.?a"),
("J_5ENGR","J","5 Eng","5th Engineer Regiment","regt","eng","J_5DIV","","","kirby/app15.md","",r"5th engineer regiment|5th engineer|5th independent engineer"),
("J_5TRANS","J","5 Transport","5th Transport Regiment","regt","svc","J_5DIV","","","kirby/app15.md","",r"5th transport"),
("J_GDSRECON","J","Gds Recon","Guards Reconnaissance Regiment","regt","recce","J_IGD","","","kirby/app15.md","",r"guards? reconnaissance|konoye reconnaissance|reconnaissance regiment of the guards"),
("J_GDSART","J","Gds Arty","Guards Artillery (Field Artillery) Regiment","regt","arty","J_IGD","","","kirby/app15.md","",r"guards? (?:field )?artillery|konoye artillery"),
("J_GDSENG","J","Gds Eng","Guards Engineer Regiment","regt","eng","J_IGD","","","kirby/app15.md","",r"guards? engineer"),
("J_GDSTRANS","J","Gds Transport","Guards Transport Regiment","regt","svc","J_IGD","","","kirby/app15.md","",r"guards? transport"),
("J_18MTNART","J","18 Mtn Arty","18th Mountain Artillery Regiment","regt","arty","J_18DIV","","","kirby/app15.md","",r"18th mountain|18th division artillery|18th (?:field |mountain )?artillery"),
("J_12ENG","J","12 Eng","12th Engineer Regiment","regt","eng","J_18DIV","","","kirby/app15.md","",r"12th engineer|12th independent engineer"),
("J_18RECON","J","18 Cav/Recon","18th Division 22nd Cavalry / Reconnaissance Battalion","bn","recce","J_18DIV","","","kirby/app15.md","",r"22nd cavalry|18th recon|18 division recce|18th battalion reconnaissance|18th reconnaissance"),
("J_12TRANS","J","12 Transport","12th Transport Regiment","regt","svc","J_18DIV","","","kirby/app15.md","",r"12th transport"),
("J_2TK","J","2 Tk Regt","2nd Tank Regiment","regt","armour","J_3TKGP","","","kirby/app15.md note 3","transferred to 16th Army 29 Jan 1942 (less light tank company)",r"2nd tank (?:regiment|regt|unit)|second tank"),
("J_14TK","J","14 Tk Regt","14th Tank Regiment (light)","regt","armour","J_3TKGP","","45","kirby/app15.md note 3","45 light tanks; with the Guards Division from Feb 1942; in 3 Tk Gp by the 16 Nov 1941 OOB, mobilised by 23rd Army (jacar:C14060009300@0482)",r"14th tank|14th \(light\)|14th \(light \)"),
("J_1ATKBN","J","1 Ind AT Bn","1st Independent Anti-Tank Battalion","bn","atk","J_25ARMY","","","kirby/app15.md","",r"1st independent anti-?tank|1st anti-?tank gun|1 independent anti-?tank|independent anti-?tank gun unit|independent anti-tank"),
("J_ATKCOY","J","Ind AT Coys","Independent anti-tank companies/units (numbered)","coy","atk","J_25ARMY","","","kirby/app15.md","one id for all numbered independent AT companies/units; 16 Nov 1941 OOB: 8 Ind AT (速射砲) Coys 1, 2, 4, 5, 6, 7, 11, 12 (jacar:C14060009300@0478-0481)",r"independent anti-?tank|anti-tank gun (?:unit|company)|\d+th anti-tank gun|anti-tank company|anti-tank battalion|independent rapid firing gun"),
("J_3HFA","J","3 HFA","3rd Heavy Field Artillery Regiment","regt","arty","J_ARMYART","","","kirby/app15.md","",r"3rd heavy|3rd medium field|3rd (?:medium|heavy field) artillery"),
("J_18HFA","J","18 HFA","18th Heavy Field Artillery Regiment","regt","arty","J_ARMYART","","","kirby/app15.md","",r"18th heavy|18th medium field"),
("J_21HFA","J","21 HFA","21st Heavy Field Artillery Battalion","bn","arty","J_ARMYART","","","kirby/app15.md","",r"21st heavy|21st medium field"),
("J_3MTNART","J","3 Mtn Arty","3rd Independent Mountain Artillery Regiment","regt","arty","J_ARMYART","","","kirby/app15.md","",r"independent mountain|3rd independent mountain|mountain gun unit"),
("J_14HVYMORT","J","14 Ind Hvy Mortar","14th Independent Heavy Mortar Battalion (獨立臼砲第十四大隊)","bn","arty","J_25ARMY","648","","jacar:C14060009300@0479","est_men 648 from jacar:C14110547500 表第四; split from J_MORTAR 2026-12-19; Singapore island with 5 Div (jacar:C14110574900@1140)",r"(?<![\d/])14th (?:independent )?(?:heavy )?mortar"),
("J_MORTAR","J","Mortar Bns","Independent trench mortar battalions (3rd and 5th; 16th in later sources)","bn","arty","J_25ARMY","","","kirby/app15.md","one id for numbered mortar units; 16 Nov 1941 25 Army OOB (jacar:C14060009300@0480) and Kirby App.15 give the 3rd and 5th Mortar (trench mortar, horsed) Bns; the 16th Ind Mortar Unit (aliases) is not in the OOB; the 14th Ind Heavy Mortar Bn is J_14HVYMORT from 2026-12-19",r"mortar (?:battalion|unit)|independent mortar|trench mortar|16th independent mortar|artillery mortar"),
("J_2HVYART","J","2 Ind Hvy Arty","2nd Independent Heavy Artillery","regt","arty","J_ARMYART","","","jm54:1135","not in the 16 Nov 1941 25 Army OOB (jacar:C14060009300@0478-0481): later attachment or misidentification? see docs/review/2026-12-19-oob-check.md",r"2nd independent heavy"),
("J_1AIRBDE","J","1 Air Bde","1st Air Brigade","bde","air","J_3AIR","","","jm54:1135","listed under Army Artillery Unit in JM-54 tabulation",r"1st air brigade"),
("J_BALLOON1","J","1 Balloon Coy","1st Balloon Company (気球第一中隊), artillery observation","coy","arty","J_25ARMY","","","jacar:C14060009300@0480; kirby/app15.md","",r"balloon"),
("J_4ENG","J","4 Eng","4th Independent Engineer Regiment","regt","eng","J_25ARMY","","","kirby/app15.md","",r"4th independent engineer|4th engineer"),
("J_14ENG","J","14 Eng","14th Independent Engineer Regiment","regt","eng","J_25ARMY","","","jm54:607","minus 2 companies with 23rd Bde (Kota Bharu); not in the 16 Nov 1941 25 Army OOB (jacar:C14060009300@0478-0481): later attachment or misidentification? see docs/review/2026-12-19-oob-check.md",r"14th independent engineer"),
("J_20ENG","J","20 Eng","20th Independent Engineer Regiment","regt","eng","J_25ARMY","","","kirby/app25.md","Guards crossing Strait of Johore; not in the 16 Nov 1941 25 Army OOB (jacar:C14060009300@0478-0481): later attachment or misidentification? see docs/review/2026-12-19-oob-check.md",r"20th independent engineer"),
("J_23ENG","J","23 Eng","23rd Independent Engineer Regiment","regt","eng","J_25ARMY","","","kirby/app15.md; app25","boats; 18th Div crossing",r"23rd independent engineer|23rd engineer|23 independent engineer|1 company/23rd"),
("J_26ENG","J","26 Eng","26th Independent Engineer Regiment","regt","eng","J_25ARMY","","","kirby/app25.md","landing craft; small boats; not in the 16 Nov 1941 25 Army OOB (jacar:C14060009300@0478-0481): later attachment or misidentification? see docs/review/2026-12-19-oob-check.md",r"26th independent engineer"),
("J_5INDENG","J","5 Ind Eng","5th Independent Engineer Company/Regiment","coy","eng","J_25ARMY","","","kirby/app25.md","",r"5th independent engineer"),
("J_BRIDGE","J","Bridging cos","Bridging / river-crossing material companies (numbered)","coy","eng","J_25ARMY","","","kirby/app15.md","one id for 21st/22nd/27th bridging, 10th/15th/21st river-crossing companies; 16 Nov 1941 OOB: 6 coys (bridging materiel 21, 22, 27; river-crossing materiel 10, 15, 6 Div 21) (jacar:C14060009300@0480-0481)",
    r"bridg(?:e|ing)[ -](?:building )?material|river[ -]crossing (?:material )?(?:company|unit)|river crossing material|river-crossing|heavy bridging"),
("J_5RLY","J","5 Rly Regt","5th Railway Regiment (less one bn)","regt","eng","J_2RLY","","","jacar:C14060009300@0485","with 9 Rly Regt the two regiments of the 2nd Railway Unit (Kirby App.15)",r"(?<![\d/])5th railway"),
("J_2RLY","J","2 Rly Unit","2nd Railway Unit","regt","eng","J_25ARMY","","","kirby/app15.md","= 2nd Railway Unit (第二鐵道隊, renamed in pencil from 25 Army Railway Unit): 5 Rly Regt (less 1 bn), 9 Rly Regt, 1 Rly Materiel Depot, Station HQs 102/161, Special Rly Units 4/5 (jacar:C14060009300@0485)",r"2nd railway|railway unit|railroad regiment|railroad raiding|specially established railway|railway regiment"),
("J_9RLY","J","9 Rly Regt","9th Railway Regiment","regt","eng","J_2RLY","","","jm54:889; kirby/app18.md","under J_2RLY in the 16 Nov 1941 OOB (jacar:C14060009300@0485)",r"9th railway"),
("J_25SIG","J","25 Army Sig","25th Army Signal Unit","regt","sig","J_25ARMY","","","kirby/app15.md","16 Nov 1941 OOB: commanded by 1st Telegraph Regt cdr; 86 Ind Wire Coy, wireless pls 55/56/80, fixed wireless units 37, 51-54 (jacar:C14060009300@0487)",r"25th army signal|signal unit|wire communication|telegraph regiment"),
("J_ARMYHQ","J","25 Army HQ","25th Army Headquarters (staff)","hq","hq","J_25ARMY","","","kirby/app15.md","",r"25th army headquarters|army headquarter"),
("J_III_114","J","III/114","III/114th Battalion","bn","inf","J_114INF","867","","jacar:C14110616500@0627","18 Div left wing assault battalion, Pt 140 9 Feb, Gillman Barracks 15 Feb",r"iii/114|3rd battalion of the 114th"),
("J_PENANGDET","J","Penang Det","Penang Detachment (III/41 Inf minus 2 coys + others)","det","mixed","J_5DIV","","","jm54:553","under direct Army command from 25 Dec 1941; 5 Div report: an inf bn less ~2 coys, sketch names the Kobayashi Bn (?/41) (jacar:C14110570400@0373)",r"penang detachment|detachment at penang"),
("J_UBIN","J","Ubin Det","Ubin Island Detachment (Guards: recon regt + mountain arty coy)","det","mixed","J_IGD","","","jm54:1237","feint landing Pulau Ubin 5-7 Feb 1942",r"ubin"),
("J_TKBDE3","J","","","","","","","","","","(?!x)x"),
("J_SUGIURA","J","Sugiura Unit","Sugiura Unit (21st Bde, Maj-Gen Sugiura, Johore)","det","inf","J_5DIV","","","jm54:996","= 21st Infantry Brigade HQ + units",r"sugiura"),
("J_ICHIKAWA","J","","","","","","","","","","(?!x)x"),
("J_STRAITSBOAT","J","Boat column","Strait of Malacca Boat Column","det","eng","J_25ARMY","","","kirby/app26.md","seaborne move down west coast",r"boat column|strait of malacca boat"),
]
# fmt: on
DEFS = [d for d in DEFS if d[3]]

# patterns for names that are people, ships, places etc. and never units: (regex, tag)
NONUNIT = [
    (r"^(?:h\.?m\.?a?s?\.? ?)?(?:\"|')?(?:prince of wales|repulse|empress of asia|indomitable|athene|thanet|vampire|tenedos|kudat|"
     r"ayato maru|tosan maru|sakina maru)|maru\b|\bh\.?m\.?s\.?|destroyers?|cruisers?|transports?|convoys?|ships?|submarines?|"
     r"vessels?|boats?\b|craft|fairmile|flotilla|steamers?|barges?|eastern fleet|rear-admiral|admiral|naval force|navy", "ship/naval"),
    (r"aircraft|fighters?|hurricanes?|buffalo|vildebeest|hudson|blenheim|bombers?|aerodromes?|airfields?|squadrons? of (?:nine )?buffalo|"
     r"\bair force$|^air$|operational aircraft", "aircraft/airfield"),
    (r"prime minister|cabinet|chiefs of staff|war council|governor|government|council|deputation|civil(?:ian)?|director general|"
     r"crowd|population|staff members|high command|british orders|war office|mr\.? ", "civil/political"),
]

# ---------------------------------------------------------------------------------------------------------------------
# Extra aliases for ids that already exist in the prototype (tried after the prototype RULES, before DEFS):
# (regex, ids, conf, note, side)
ALIAS_EXT = [
    (r"combined surreys and leicesters|1 leicester/2 east surrey|surreys and leicesters", "C_BRITBN", "h", "", "C"),
    (r"(?<![\d/])2/ ?1(?:st)?[ .]*(?:g\.?r|gurkh)", "C_2_1GR", "h", "", "C"),
    (r"(?<![\d/])2/ ?2(?:nd)?[ .]*(?:g\.?r|gurkh)", "C_2_2GR", "h", "", "C"),
    (r"(?<![\d/])2/ ?9(?:th)?[ .]*(?:g\.?r|gurkh)", "C_2_9GR", "h", "", "C"),
    (r"(?<![\d/])2/ ?12(?:th)?[ .]*(?:f\.?f|frontier)", "C_2_12FF", "h", "", "C"),
    (r"(?<![\d/])2/ ?10(?:th)?[ .]*baluch|(?<![\d/])2 baluch|baluch companies|^baluch", "C_2_10BAL", "h", "", "C"),
    (r"(?<![\d/])5/ ?14(?:th)?(?![\d/])", "C_5_14PJB", "h", "", "C"),
    (r"(?<![\d/])3/ ?16(?:th)?(?![\d/])", "C_3_16PJB", "h", "", "C"),
    (r"(?<![\d/])2/ ?16(?:th)?(?![\d/])", "C_2_16PJB", "h", "", "C"),
    (r"(?<![\d/])5/ ?11(?:th)?(?![\d/])|^sikhs$", "C_5_11SIKH", "m", "bare '5/11' or 'the Sikhs' read as 5/11th Sikhs", "C"),
    (r"(?<![\d/])4/ ?19(?:th)?(?![\d/])", "C_4_19HYD", "h", "", "C"),
    (r"(?<![\d/])2/ ?17(?:th)?[ .]*dogra|2/17th dogra", "C_2_17DOG", "h", "", "C"),
    (r"(?<![\d/])5/ ?2(?:nd)?(?![\d/])", "C_5_2PJB", "h", "", "C"),
    (r"(?<![\d/])4/ ?9(?:th)?(?![\d/])", "C_4_9JAT", "h", "", "C"),
    (r"(?<![\d/])5/ ?18(?:th)?(?![\d/])|^9/18|9/18 royal garhwal", "C_5_18GARH", "m", "'9/18 Royal Garhwal' (Prasad, 31 Dec, Tanah Puteh ferry) is OCR; 5/18th was 45 Bde, not there: see 2/18", "C"),
    (r"(?<![\d/])2/ ?18(?:th)?[ .]*(?:r\.? |royal )?garh|(?<![\d/])2 garh", "C_2_18GARH", "h", "", "C"),
    (r"(?<![\d/])7/ ?6(?:th)?(?![\d/])", "C_7_6RAJ", "h", "", "C"),
    (r"(?<![\d/])2 ?(?:a|argyll)[ .]?(?:and|&)?[ .]?s\.?h|argylls?|a\. ?& ?s\. ?h", "C_2ASH", "h", "", "C"),
    (r"(?<![\d/])2(?:nd)?[ /.]*jat|(?<![\d/])1/ ?9(?:th)?[ .]*jat|^jat$|jat battalion|new jat", "C_JATPJB", "m", "2 Jat = 2/9th Jat (Kirby's 'Jat/Punjab Battalion')", "C"),
    (r"^(?:the )?jats$|^jats$|long-awaited jats|company of jats|companies of jats|jats", "C_JATPJB;C_4_9JAT", "l", "'the Jats': 2/9 or 4/9 Jat depending on week", "C"),
    (r"^garhwalis$|^garhwal|garhwal", "C_2_18GARH;C_5_18GARH", "l", "'the Garhwalis': 2/18 (22 Bde) or 5/18 (45 Bde) depending on place", "C"),
    (r"^rajputs and garhwalis$|^rajputs$|^rajputana", "C_7_6RAJ", "m", "", "C"),
    (r"^gurkhas?$|^the gurkhas$", "C_2_1GR;C_2_2GR;C_2_9GR", "l", "'the Gurkhas': one of the three 28 Bde battalions", "C"),
    (r"^dogras$", "C_3_17DOG;C_2_17DOG", "l", "", "C"),
    (r"^punjabis$", "C_5_2PJB", "m", "", "C"),
    (r"^leicesters$|^leicestershire", "C_1LEIC;C_BRITBN", "m", "1 Leicesters, later the British Battalion", "C"),
    (r"^norfolks$|norfolks$|inexperienced norfolk", "C_5NORF;C_6NORF;C_4NORF", "l", "Norfolk battalion not stated", "C"),
    (r"(?<![\d/])6(?:th)? " + BDE + r"$|^6 " + BDE, "C_6BDE", "h", "", "C"),
    (r"(?<![\d/])(?:12|12th) " + BDE, "C_12BDE", "h", "", "C"),
    (r"(?<![\d/])(?:12|15|28) ?(?:th)? brigade", "", "", "", "C"),   # (legacy rules own these; kept out)
    (r"^(?:the )?22(?:nd)? brigade$|^(?:the )?22(?:nd)? (?:brigade )?group$", "C_22BDE;C_22AUSBDE", "l", "22nd Indian (9 Div) or 22nd Australian; use the source: wig* = Australian", "C"),
    (r"(?<![\d/])(?:9|9th) (?:infantry )?brigade|^9th$", "J_9BDE", "m", "bare '9th Brigade' = 9th Infantry Bde (Kawamura)", "J"),
    (r"(?<![\d/])21(?:st)? brigade", "J_21BDE", "m", "bare 21st Brigade: Japanese", "J"),
    (r"(?<![\d/])11(?:th)? and 41st|^11th and 41st|^21st and 42nd|^114th and 124th|^55th and 56th|^56th and 114th", "", "", "", ""),
    (r"^25th army|(?:the )?25th army|xxv (?:japanese )?army|xxv army|25 army|army commander|army headquarters|army hq|army staff|^the army$|southern army commander", "J_25ARMY", "h", "", "J"),
    (r"southern army|general army of the southern area|commander-in-chief of the southern|south area army", "J_SOUTHERN", "h", "", "J"),
    (r"nishimura|konoye|guards division|imperial guards|^guards$|guard division|guards? infantry|^the guards|koyone", "J_IGD", "h", "", "J"),
    (r"matsui|^5th$|5th div|^5 division|5th division|the 5th and 18th|fifth division", "J_5DIV", "h", "", "J"),
    (r"mutaguchi|18th division|18th div|18 division|18th divisions|18th divtston|^18th$", "J_18DIV", "h", "", "J"),
    (r"yamashita|army commander|25th army commander|commander of the 25th|the commander-in-chief$", "J_25ARMY", "h", "", "J"),
    (r"terauchi|commander-in-chief of the southern|commander in chief of the southern", "J_SOUTHERN", "h", "", "J"),
    (r"kawamura|^9th infantry|9th brigade", "J_9BDE", "h", "", "J"),
    (r"kokushi|kunishi|4th guards|4 gi\b|4th konoye|4th (?:infantry|regiment)|4th regiment|4th guards|ii/4th|2nd battalion of the 4th", "J_4GDS", "h", "", "J"),
    (r"iwase|iwaguro|iwakuro|5th guards|5th konoye|5th regiment|his 5th regiment|5th (?:infantry )?regiment of the guards", "J_5GDS", "h", "", "J"),
    (r"watanabe|11th (?:infantry )?reg|11th regts|11th and|^11th$", "J_11INF", "h", "", "J"),
    (r"okabe|(?<![\d/])41st (?:infantry |inf\.? )?reg|^41st$|^41st infantry", "J_41INF", "h", "", "J"),
    (r"harada|21st (?:infantry )?reg|^21st$", "J_21INF", "h", "", "J"),
    (r"ando\b|(?<![\d/])42nd (?:infantry |inf\.? )?reg|^42nd|27st infantry", "J_42INF", "h", "", "J"),
    (r"koba\b|kiba|(?<![\d/])55th (?:infantry |inf\.? )?reg", "J_55INF", "h", "VERIFIED KIBA/KINIWA = Koba Det = 55th Inf (jm54 078:10, 093:6-14; prasad appH:100)", "J"),
    (r"wabimi|wami", "J_23BDE", "h", "VERIFIED WABIMI/WAMI = Takumi Det = 23 Bde on 56th Inf (jm54 051:10-25, 078:8)", "J"),
    (r"nasu|(?<![\d/])56th (?:infantry |inf\.? )?reg|^56th$", "J_56INF", "h", "", "J"),
    (r"114th|kohisa|rrgth|rr4th", "J_114INF", "h", "", "J"),
    (r"1st tank|^1 tank|1st tank unit", "J_1TK", "h", "", "J"),
    (r"3rd tank (?:corps|force|brigade|group)|tank group|tank force|tank brigade|3rd engineer/tank", "J_3TKGP", "h", "", "J"),
    (r"tank (?:company|companies|unit|regiment|battalion)|^(?:the )?tanks$|medium tanks", "J_TKBN5", "l", "tank element, regiment not stated", "J"),
    (r"nakamura|2nd independent|independent engineer(?:s)? regiment", "J_15ENG", "l", "independent engineer regiment not numbered", "J"),
    (r"15th independent engineer|15th engineer|15th regiment of the independent engineer|15th independent engineers", "J_15ENG", "h", "", "J"),
]
ALIAS_EXT = [a for a in ALIAS_EXT if a[1]]

# strings that are not units: places, people-in-office, vessels (see NONUNIT above) are handled in build_aliases.
ANAPH_WORDS = set("""the this that these those his its their our your my a an another other each both all some several many few one two three four five
six seven eight nine ten twelve fifteen twenty thirty forty fifty hundred small large strong whole main rest remainder remnants remnant part parts
balance entire leading forward rear advance advanced covering reserve right left centre center first second third last latter former same new old
improvised depleted composite combined amalgamated mobile mechanised mechanized motorized motorised armoured fighting other-ranks
force forces column columns unit units detachment detachments group groups party parties body troops troop men man brigade brigades battalion battalions
regiment regiments division divisions company companies platoon platoons squadron squadrons battery batteries section sections garrison garrisons
artillery infantry cavalry engineers engineer gunners artillerymen machine-gunners riflemen sappers tail head spearhead guard guards rearguard vanguard
outpost outposts post posts patrol patrols contingent wave echelon flank headquarters hq staff commander commanders commanding officer
attackers invaders defenders enemy japanese british australian indian australians indians chinese malay thai who which them they us we of in on at with and
or to from by for under over than as is was were be been it he she him her you i me carriers tanks vehicles guns aircraft ships elements element
division's brigade's battalion's army's divisional corps indian cloumn eastern western northern southern landing flights flight landed first-flight""".split())

EXTRA_DEFS = [
# bmh cross-check (units/BMH_CROSSCHECK.md): field batteries named in the narrative but missing
("C_6381BTY","C","63/81 Fd Bty","63rd/81st Field Battery (5th Fd Regt RA)","bty","arty","C_5FD","","","bmh/9ind (divisional troops, 5th Fd Regt: H.Q., 63rd/81st & 73rd Fd Btys); prasad:4370, 4387","with H.Q. 5 Fd Regt supporting 22 Ind Bde at Kuantan from 6 Dec 1941 (prasad:4387)",
    r"(?<![\d/])63(?:rd)?/ ?81(?:st)?[ -]*(?:field |fd\.? )?(?:battery|bty)"),
("C_351BTY","C","351 Fd Bty","351st Field Battery (88th Fd Regt RA)","bty","arty","C_88FD","","","bmh/9ind (divisional troops, 88th Fd Regt: H.Q., 351st & 352nd Fd Btys); prasad:3736, 4076","was aliased to 137 Fd Regt before the bmh cross-check; 88 Fd Regt was with 28 Bde/11 Div in Dec (prasad:3725), matching prasad:3736 (with 2/9 GR) and 4076 (Kampar)",
    r"(?<![\d/])351(?:st)?[ -]*(?:field |fd\.? )?(?:battery|bty)"),
("C_COASTAL","C","Coastal area","Selangor coastal area force (Brig Moorhead from 5 Jan 1942)","force","inf","C_LOC","","","kirby1:4734","Kuala Selangor, Batang Berjuntai, Rawang",r"coastal area|coastal force"),
("C_EASTFLEET","C","Eastern Fleet","Eastern Fleet / RN Far East (naval; not a ground unit)","fleet","naval","C_FEC","","","bp:914; perc:1229","Phillips (killed 10 Dec 1941) then Layton",r"eastern fleet|rear-admiral malaya|commander-in-chief,? eastern fleet"),
("C_RNSING","C","RN Singapore","Senior Naval Officer, Singapore","command","naval","C_FEC","","","perc:1754","Rear-Admiral Spooner from 5 Jan 1942",r"senior naval officer|rear-admiral spooner|spooner"),
("C_FEC","C","Far East Command","C-in-C Far East (Brooke-Popham, then Pownall; then ABDA)","command","hq","C_ABDA","","","bp; perc:1755","",r"commander-in-chief,? far east|c-in-c far east|general headquarters,? far east|far east command|commander-in-chief far east|brooke-popham|pownall"),
]
DEFS = DEFS + EXTRA_DEFS

# context rows (src, s_lo, s_hi, regex on the normalised name, ids, conf, note); same form as build_aliases.CONTEXT
CONTEXT_EXT = [
    ("wig08", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig09", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig10", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig11", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig12", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig13", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig07", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed"),
    ("wig14", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed (round 4: wig14/15/17 added)"),
    ("wig15", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed (round 4: wig14/15/17 added)"),
    ("wig17", 0, 99999, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22AUSBDE", "m", "Wigmore: the Australian 22nd Brigade unless 'Indian' is printed (round 4: wig14/15/17 added)"),
    ("kirby1", 5700, 5800, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22BDE", "h", "Kirby 5770ff: 22nd Indian Bde destroyed near Layang Layang"),
    ("prasad", 5400, 5600, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22BDE", "h", "Prasad Johore: 22nd Indian Bde"),
    ("perc", 2000, 3000, r"^(?:the )?22(?:nd)? brigade$|^22 brigade$", "C_22BDE", "m", "Percival 22 Indian Bde in Johore/Kuantan"),
]

# ------------------------------------------------------------------------------------------------ round-1 additions (2)
DEFS += [
("C_65BTY","C","65 Bty","65th Field Battery, 2/15th Field Regiment AIF (25-pdr)","bty","arty","C_2_15FD","","","wig12:113","formed 30 Dec 41 from B Tp 29 Bty and D Tp 30 Bty (awm52-2-15fd:p184); under 45 Ind Bde at Muar, Bakri and Parit Sulong 15-22 Jan 1942; supported 2/29th Bn at Bakri 17-19 Jan 1942",r"65th (?:australian )?battery|65 battery"),
("J_5FTRANS","J","5 Fd Transport","5th Field Transport Unit (8 ind MT bns 35, 42, 45, 55, 57, 59, 60, 61; 11 ind MT coys; 28 MT Regt)","grp","svc","J_LOCTPS","","","jacar:C14060009300@0488; @0492-0493","the army motor transport pool; 42 Ind MT Bn 1 Coy daily returns in sources/jacar/mt42_1coy_*",r"(?<![\d/])5th field transport|independent motor transport battalion|(?<![\d/])28th motor transport"),
("J_LOCTPS","J","25 Army L of C","25th Army line-of-communication, duty and service units (motor transport, land/sea duty, construction, airfield, anchorage, hospital, ordnance...)","grp","svc","J_25ARMY","","","kirby/app15.md B; jm54:269","36,719 men (Kirby App.15 B); 16 Nov 1941 OOB 附表第五 (jacar:C14060009300@0488-0494): 5 Fd Transport Unit (J_5FTRANS), 15 Fd Duty Unit, L of C sectors 41/47/58/78, 16 L of C Medical Unit (hospitals 68, 93, 94, 104, 106, 107), 15 Patient Transport Unit, field road units 20/33/34, 11 Fd Survey, 23 Fd Ordnance/MT/Freight depots",
    r"duty unit|duty company|motor transport|land duty|sea ?duty|construction duty|water purification|military police|field hospital|medical unit|ordnance|balloon|airfield (?:company|battalion)|meteorolog|anchorage|shipping|salvage|water supply|signal group|independent transport|field air|air signal|mobile workshop"),
("J_21CAV","J","21 Cav","21st Cavalry Regiment (6th Division)","regt","recce","J_25ARMY","","","jm54:1132-1137","attached to 5th Division, then Army Crossing Operations Unit; not in the 16 Nov 1941 25 Army OOB (jacar:C14060009300@0478-0481): later attachment or misidentification? see docs/review/2026-12-19-oob-check.md",r"21st cavalry|21 cavalry"),
("J_15CAV","J","15 Cav","15th Cavalry Regiment","regt","recce","J_25ARMY","","","jm54:1133-1137","attached to 18th Division, then Army Crossing Operations Unit; not in the 16 Nov 1941 25 Army OOB (jacar:C14060009300@0478-0481): later attachment or misidentification? see docs/review/2026-12-19-oob-check.md",r"15th cavalry"),
("J_GUNINF","J","Gun Inf Bn","Infantry gun battalion / unit (regimental gun units)","bn","arty","J_25ARMY","","","extract (kirby/jm54)","",r"gun infantry battalion|infantry gun unit|infantry gun"),
]
ALIAS_EXT += [
    (r"(?<![\d/])[1i](?:st)?[ ]*malaya(?:n)? (?:infantry )?(?:brigade|bde)|^rst malaya|^1 malaya infantry|^the 1 malaya", "C_1MALAYABDE", "h", "", "C"),
    (r"(?<![\d/])2(?:nd)?[ ]*malaya(?:n)? (?:infantry )?(?:brigade|bde)", "C_2MALAYABDE", "h", "", "C"),
    (r"(?<![\d/])2(?:nd)?[ ]*malay(?:a)? (?:battalion|regt|regiment)", "C_2MALAY", "h", "", "C"),
    (r"^(?:the )?44th indian and 1st malaya|44th indian and rst malaya", "C_44BDE;C_1MALAYABDE", "h", "", "C"),
    (r"^(?:the )?malaya command|headquarters,? malaya command|^malaya cmd|^general headquarters malaya|^h\.?q\.? malaya", "C_MALAYA", "h", "", "C"),
    (r"(?<![\d/])18(?:th)?[ ]*(?:british )?division|18th british|18 british|british 18th|18th divis", "C_18DIV", "h", "British 18th Division (a Japanese 18th Division has sd J)", "C"),
    (r"(?<![\d/])1[78](?:th)? indian division|17th indian", "C_17DIV", "h", "", "C"),
    (r"(?<![\d/])88(?:th)? (?:field|fd)", "C_88FD", "h", "", "C"),
    (r"(?<![\d/])80(?:th)? (?:british )?(?:anti-?tank|a/?tk)|^80 a", "C_80ATK", "h", "", "C"),
    (r"(?<![\d/])273(?:rd)? (?:battery|anti)|273 battery", "C_80ATK", "m", "273 Bty of 80th A/Tk Regt", "C"),
    (r"(?<![\d/])(?:2[0-9]{2}|1[0-9]{2}) (?:british )?anti-?tank (?:regiment|battery)", "", "", "", ""),
    (r"(?<![\d/])(?:7|10|4|24)(?:th)? (?:indian )?mountain (?:battery|bty)|(?<![\d/])(?:7|10|4|24)[ ]mountain", "C_22MTN", "m", "mountain battery of 22 Mountain Regt (battery numbers 4/7/10 as printed)", "C"),
    (r"(?<![\d/])(?:349|350)(?:th|st)? (?:field )?batter", "C_137FD", "m", "349/350 Btys = 137th Field Regt (350 has its own id); 351 Bty is 88th Fd Regt (bmh/9ind), see C_351BTY", "C"),
    (r"(?<![\d/])(?:3|3rd) field (?:company|coy)|(?<![\d/])3rd field", "C_3FDCOY", "h", "", "C"),
    (r"(?<![\d/])23(?:rd)? (?:indian )?field (?:company|gompany|coy)", "C_23FDCOY", "h", "", "C"),
    (r"(?<![\d/])36 field|36th field", "C_36FDAMB", "m", "", "C"),
    (r"(?<![\d/])16(?:th)? (?:light )?a\.?a\.? (?:battery|bty)|16 light a", "C_16LAA", "h", "", "C"),
    (r"rose ?force", "C_ROSE", "h", "", "C"),
    (r"(?<![\d/])45(?:th)?[ ](?:indian |infantry |brigade|independent |british )", "C_45BDE", "h", "", "C"),
    (r"(?<![\d/])27(?:th)? (?:australian )?(?:imperial force |infantry |a\.?i\.?f\.? )*(?:brigade|bde)", "C_27AUSBDE", "h", "", "C"),
    (r"(?<![\d/])22(?:nd)? (?:australian )?(?:imperial force |infantry |a\.?i\.?f\.? )*(?:brigade|bde)(?: of the australian)?", "C_22AUSBDE", "m", "reads 'Australian'/'AIF' printed", "C"),
    (r"(?<![\d/])8(?:th)? (?:indian )?(?:infantry )?(?:brigade|bde)", "C_8BDE", "h", "", "C"),
    (r"^16 punjab regiment|16th punjab", "C_2_16PJB;C_3_16PJB", "l", "'16 Punjab Regiment': 2/16 or 3/16", "C"),
    (r"(?<![\d/])2/ ?10(?:th)?[ -]*(?:australian )?(?:field |fd\.? )?(?:company|coy)", "C_2_10FDCOY", "h", "", "C"),
    (r"(?<![\d/])2/ ?12(?:th)?[ -]*(?:australian )?(?:field |fd\.? )?(?:company|coy)", "C_2_12FDCOY", "h", "", "C"),
    (r"(?<![\d/])2/ ?12(?:th)?(?![\d/])", "C_2_12FF", "h", "", "C"),
    (r"(?<![\d/])1/ ?18(?:th)? punjab", "C_1_14PJB", "l", "'1/18 Punjab': OCR; probably 1/14 Punjab", "C"),
    (r"(?<![\d/])2/ ?9 punjab", "C_JATPJB", "l", "'2/9 Punjab': Jat/Punjab Battalion (Prasad)", "C"),
    (r"(?<![\d/])3[ ]*dogra|(?<![\d/])3/ ?17", "C_3_17DOG", "h", "", "C"),
    (r"(?<![\d/])1/ ?5(?:th)?$|^1/5th$", "C_1_5SHERW", "l", "", "C"),
    (r"^(?:the )?2nd battalion$|^2nd$", "", "", "", ""),
    (r"(?<![\d/])(?:2nd )?(?:malay(?:a)?|loyal)", "", "", "", ""),
    (r"(?<![\d/])2 ?loyal|2/ ?loyal", "C_2LOYALS", "h", "", "C"),
    (r"rose force", "C_ROSE", "h", "", "C"),
    (r"(?<![\d/])6/ ?14(?![\d/])", "C_6_14PJB", "h", "", "C"),
    (r"(?<![\d/])7/ ?8(?![\d/])", "C_7_8PJB", "h", "", "C"),
    (r"(?<![\d/])9/ ?14(?![\d/])", "C_9_14PJB", "h", "", "C"),
    (r"(?<![\d/])6/ ?1(?![\d/])", "C_6_1PJB", "h", "", "C"),
    (r"(?<![\d/])1/ ?8(?![\d/])", "C_1_8PJB", "h", "", "C"),
    (r"(?<![\d/])1/ ?13(?![\d/])", "C_1_13FFR", "h", "", "C"),
    (r"(?<![\d/])2/ ?19(?![\d/])|(?<![\d/])2/ ?20(?![\d/])|(?<![\d/])2/ ?18(?![\d/])", "", "", "", ""),
    (r"(?<![\d/])5th duke of connaught|11th sikh", "C_5_11SIKH", "h", "", "C"),
    (r"(?<![\d/])5/ ?ic sikhs|5/ic", "C_5_11SIKH", "m", "OCR '5/ic' = 5/11", "C"),
    (r"(?<![\d/])(?:25|26|27)th (?:independent )?(?:mobile )?anti-?aircraft|51st mobile|17th anti-aircraft|34th anti-aircraft", "J_ARMYAD", "h", "", "J"),
    (r"(?<![\d/])1st (?:independent )?(?:anti-?tank|tank unit)|1st independent anti", "J_1ATKBN", "h", "", "J"),
]
ALIAS_EXT = [a for a in ALIAS_EXT if a[1]]
DEFS += [("C_17DIV","C","17 Ind Div","17th Indian Division (parent formation of 44 Ind Bde ad hoc)","div","hq","C_MALAYA","","","extract (prasad)","not in Malaya (Burma); named as the parent of 45th Bde in Prasad",r"(?!x)x")]
NONUNIT += [
    (r"auchinleck|churchill|chiefs of staff|wavell's|middle east command|war cabinet|\bcorps$|^army$|^reserves$|^others$", "high command / political / bare word"),
    (r"thai gendarme|marechaussee|thailand armed constabulary|constabulary|gendarme|police|civil population|public works department", "foreign or civil force"),
    (r"george ?town|sungei patani|gong kedah|kayu hitam|labuari|beverley|newton|^surrey$|ponggor|town$", "place name"),
    (r"reinforcements|hurricane|indomitable|/ndomitable|crutser|cruiser squadron", "reinforcement / ship / aircraft"),
    (r"howitzer|centimeter|machine[- ]?gun$|\bguns?$|mortars?$|tanks? followed|bicycles|cycles$", "weapon / vehicle"),
]

ALIAS_EXT += [
    (r"(?<![\d/])22(?:nd)? mountain", "C_22MTN", "h", "", "C"),
    (r"^(?:the )?punjabis?\b", "C_5_2PJB", "m", "'the Punjabis' = 5/2nd Punjab (Kirby 4797ff)", "C"),
    (r"^(?:the )?hyderabads?\b", "C_4_19HYD", "m", "", "C"),
    (r"argyl[il]s|argyll", "C_2ASH", "h", "", "C"),
    (r"(?<![\d/])(?:13|15)(?:th)? (?:anti-?tank|a/?tk) batter", "C_4ATKAUS", "m", "13/15/16 A/Tk Btys: 4th A/Tk Regt AIF", "C"),
    (r"(?<![\d/])272(?:nd)? (?:anti-?tank )?batter", "C_272ATK", "h", "", "C"),
    (r"(?<![\d/])2(?:nd)? anti-?tank batter|section of (?:and|2nd) anti-tank", "C_2ATK", "m", "", "C"),
    (r"^(?:the )?(?:ist|1st) and 2nd malay (?:infantry )?brigades", "C_1MALAYABDE;C_2MALAYABDE", "h", "", "C"),
    (r"^3rd hussars|(?<![\d/])3rd hussars", "C_3HUSSARS", "m", "", "C"),
    (r"(?<![\d/])2/ ?i6th and 3/ ?i6th|2nd/i6th and 3rd/i6th", "C_2_16PJB;C_3_16PJB", "h", "composite battalion", "C"),
    (r"^(?:the )?kroh forces?$", "C_KROHCOL", "m", "", "C"),
    (r"^(?:the )?(?:1st |first )?hussars", "C_3HUSSARS", "l", "", "C"),
    (r"fortress command", "C_SINGFORT", "m", "", "C"),
    (r"^(?:the )?(?:5|v)th duke", "C_5_11SIKH", "m", "", "C"),
    (r"(?<![\d/])3 ?m\.?r\.?c|mixed reinforcement camp", "C_3MRC", "m", "", "C"),
]
ALIAS_EXT = [a for a in ALIAS_EXT if a[1]]
DEFS += [("C_3HUSSARS","C","3 Hussars","3rd Hussars (light tanks / carriers, Indian Army)","bn","armour","C_MALAYA","","","extract (prasad/kirby)","",r"(?!x)x"),
         ("C_3MRC","C","3 MRC","3 Mixed Reinforcement Camp","coy","svc","C_MALAYA","","","extract","",r"(?!x)x")]

# =====================================================================================================================
# Round 3: Japanese Monograph 107 (Japanese NAVY: Malay Force task organisation, convoys, landings). jm107 = batches jmb01, jmb02.
# Naval treatment: formations that carry, escort or support the landings are units (side J, type naval; echelon fleet/force/grp);
# destroyer / submarine / minesweeper / subchaser DIVISIONS are folded into the naval parent they served under in the first
# task-organisation chart that names them (conf l: they moved between parents, see jm107 charts 1a-6); individual ships are nonunit.
# All naval aliases are CONTEXT rows restricted to src jm107, so they cannot touch the Commonwealth / JM-54 name tables.
# =====================================================================================================================
_NIL = r"(?!x)x"
J3 = "jm107 (JM-107, Japanese Navy)"
DEFS += [
("J_SOUTHFORCE","J","Southern Force","Southern Force (Combined Fleet detachment, V.Adm Kondo; naval force for the joint Southern Operations)","fleet","naval","","","",J3+" s107-108","Kondo; 2nd Fleet main body; not under 25th Army (Navy/Army are co-equal commands)",_NIL),
("J_SOUTHMAIN","J","So Force Main Body","Main Body, Southern Force (4th Cruiser Div, 2nd SubDiv 3rd BatDiv, 4th/6th/8th Destroyer Divs; heavy cover at sea)","force","naval","J_SOUTHFORCE","","",J3+" s188-189, 240, Chart 1a, 3a","V.Adm Kondo (C in C 2nd Fleet); sailed Mako 4 Dec",_NIL),
("J_MALAYFORCE","J","Malay Force","Malay Force = Southern Expeditionary Fleet (V.Adm Ozawa, flag Chokai)","fleet","naval","J_SOUTHFORCE","","",J3+" s111-112","Naval force of the Malaya operation; same_as 'Malay Force' (s111-112)",_NIL),
("J_ESCORTGP","J","Escort Group","Escort Group, Malay Force (V.Adm Kurita, C in C Cruiser Div 7)","force","naval","J_MALAYFORCE","","",J3+" Chart 1a/3a/4a/5a","Convoy escort and close cover: Main Force + 1st and 2nd Escort Units",_NIL),
("J_ESCMAIN","J","Esc Gp Main Force","Main Force of the Escort Group (7th Cruiser Div: Kumano, Suzuya, Mikuma, Mogami; 11th Destroyer Div; later 19th Dest Div)","force","naval","J_ESCORTGP","","",J3+" Chart 1a/3a/4a/5a","Kurita; close cover of the landing convoys; 7th CruDiv",_NIL),
("J_ESC1","J","1st Escort Unit","1st Escort Unit (3rd Destroyer Squadron: Sendai + 12th/19th/20th Destroyer Divs; R.Adm Hashimoto)","force","naval","J_ESCORTGP","","",J3+" Chart 1a, s191, 368, 439-440","Direct escort of the Phase I/II/III Singora-Patani-Kota Bharu convoys and of the 18th Div convoys (Jan); 14 warships on 13 Dec (s412), 22 planned for Operation S (s523)",_NIL),
("J_ESC2","J","2nd Escort Unit","2nd Escort Unit (5th Destroyer Squadron: Natori + 5th/8th/22nd Destroyer Divs, Kashii, Shimushu; R.Adm Hara)","force","naval","J_ESCORTGP","","",J3+" Chart 1a, 3a, 4a, s479","Escort of the 56-transport convoy Pescadores-Singora 31 Dec-8 Jan (s488, 493) and of the 15th Army convoy; earlier Uno Det and Borneo convoys",_NIL),
("J_22AIRFLOT","J","22 Air Flot","22nd Air Flotilla (Navy land-based air; the '1st Air Group/Unit'; R.Adm Matsunaga)","force","naval","J_MALAYFORCE","","",J3+" Chart 1b/3a/4b/5b, s515","about 80 land-based bombers + 20 fighters at Saigon Jan 1942 (s515); Genzan, Mihoro, Kanoya Air Groups; sank Prince of Wales and Repulse 10 Dec",_NIL),
("J_GENZAN","J","Genzan Air Gp","Genzan Air Group (Navy, 36 medium bombers: 3 squadrons)","grp","naval","J_22AIRFLOT","27","","jm107 s326-329","1st/2d sqn torpedo bombers, 3d sqn 500kg bombs (9+8+9 aircraft on 10 Dec)",_NIL),
("J_MIHORO","J","Mihoro Air Gp","Mihoro Air Group (Navy, 32 medium bombers: 4 squadrons)","grp","naval","J_22AIRFLOT","","","jm107 s330-334","5th-8th squadrons, 8 aircraft each on 10 Dec",_NIL),
("J_KANOYA","J","Kanoya Air Gp","Kanoya Air Attack Group (Navy; detachment of 21st Air Flotilla, 27 torpedo bombers)","grp","naval","J_22AIRFLOT","27","","jm107 s197, 335-338","1st-3d squadrons of 9 Type 1 torpedo bombers each",_NIL),
("J_12SEAPLANE","J","12 Seaplane Div","12th Seaplane Tender Division (the '2d Air Group/Unit'; Kamikawa, Sagara, Sanyo Maru; R.Adm Imamura)","grp","naval","J_MALAYFORCE","","",J3+" Chart 1b/3a/4b/5b","Reconnaissance seaplanes; Anambas seaplane base planned",_NIL),
("J_CARDIV4","J","4 Carrier Div","4th Carrier Division (Ryujo; the '3d Air Unit'; R.Adm Kakuda), added to Malay Force Jan 1942","grp","naval","J_MALAYFORCE","","",J3+" s529, Chart 5b","Ryujo with 38 planes; Endau/Anambas support",_NIL),
("J_BASEFORCE9","J","9 Base Force","9th Base Force (R.Adm Hiraoka; port, anchorage and anti-submarine services of the landings; Anambas, Singora, Penang base parties)","force","naval","J_MALAYFORCE","","",J3+" Chart 1b/2b/3a/5c/6","includes AM (minesweeper) Gps, 91st Guard/Comm units, Singora and Penang base forces; Anambas Base Invasion Force (s524)",_NIL),
("J_SPBASE11","J","11 Sp Base Force","11th Special Base Force (Saigon) and Camranh Bay Base Force","force","naval","J_MALAYFORCE","","",J3+" s415, Chart 3b","anti-submarine patrols 14-15 Dec with 9th Base Force",_NIL),
("J_SUBFORCE","J","Submarine Force","Submarine Force, Malay Force (R.Adm Yoshitomi; 4th and 5th Submarine Squadrons: SubDivs 13, 18, 19, 21, 29, 30)","force","naval","J_MALAYFORCE","","",J3+" Chart 1b/3b/4b/5c","12 submarines on station South China Sea / east of Malaya at the landings (s231)",_NIL),
("J_SUBRON4","J","SubRon 4","4th Submarine Squadron (Kinu; SubDivs 13, 18, 19, 21)","grp","naval","J_SUBFORCE","","",J3+" Chart 1b, s207","",_NIL),
("J_SUBRON5","J","SubRon 5","5th Submarine Squadron (Yura; SubDivs 29, 30)","grp","naval","J_SUBFORCE","","",J3+" Chart 1b, s210, 254","",_NIL),
("J_MINELAY","J","Minelaying Unit","Minelaying Unit (converted minelayers Tatsumiya Maru, Chosa Maru; CM Div 17)","grp","naval","J_MALAYFORCE","","",J3+" Chart 1c, s181","laid mines off Api Point / east of Tioman 1-3 Dec",_NIL),
("J_BORNEOBASE","J","Borneo Base Force","Borneo Base Force (Yokosuka 2nd Special Naval Landing Force + 4th Construction Party)","force","naval","J_MALAYFORCE","","",J3+" Chart 2c, 3b","Borneo (Miri, Seria, Kuching) with the Army's Kawaguchi Detachment",_NIL),
("J_YOK2SNLF","J","Yok 2 SNLF","Yokosuka 2nd Special Naval Landing Force (naval infantry)","bn","naval","J_BORNEOBASE","","",J3+" Chart 2c, 3b","naval landing troops; Borneo, not Malaya",_NIL),
("J_UNODET","J","Uno Det","Uno Detachment, 15th Army (3 inf bns of 55th Div, 1 arty coy, 1 signal unit)","det","inf","J_55DIV","","","jm107 s185, 242","landed Nakhon, Prachuap, Chumphon, Bandon 8 Dec (Thailand, not Malaya); the 143rd Inf Regt is the 55th Div regiment in Malaya sources (kirby p.3184), identity not stated in JM-107",_NIL),
("J_33DIV","J","33 Div","Japanese 33rd Division","div","hq","J_15ARMY","","","jm107 s121","assigned to 15th Army (Thailand/Burma) by the Army-Navy Agreement of 10 Nov 1941; not in Malaya",_NIL),
]


def _cx(rx, ids, conf="m", note=""):
    return ("jm107", 0, 99999, rx, ids, conf, note)


def _dd(*ns):   # destroyer / subchaser / minesweeper / submarine / carrier-div number forms
    return "|".join(rf"(?<![\d])0*{n}(?:st|nd|rd|th|d)? (?:destroyer|dd|sc|subchaser|minesweeper|am|sub(?:marine)?|car(?:rier)?|cru(?:iser)?|bat(?:tleship)?)\.? ?(?:div|division)|(?:desdiv|dd div|crudiv|cardiv|subdiv|amdiv|am div|sc div|batdiv) ?{n}(?!\d)" for n in ns)


CONTEXT_EXT += [
    # --- Army units and detachments named in the Navy's text (round 3)
    _cx(r"uno det", "J_UNODET", "h", "JM-107: Uno Det, 15th Army (3 inf bns of 55th Div) landed Thailand 8 Dec"),
    _cx(r"3 inf bns of 55th div", "J_UNODET", "h", "JM-107 s185: part of Uno Det (15th Army)"),
    _cx(r"^(?:the )?18th div(?:ision)?(?: aboard|$)|18th division$|^(?:the )?main force of the 18th division|main body of the 18th division|^the 18th division", "J_18DIV", "h", "JM-107: Japanese 18th Division (Takumi Det's parent; Kuantan/Endau follow-up convoys)"),
    _cx(r"^55th division$", "J_55DIV", "h", ""),
    _cx(r"^33d division$", "J_33DIV", "h", ""),
    _cx(r"^(?:the )?army force$", "J_25ARMY", "m", "JM-107 s109: 'the Army force' = 25th Army + 3d Air Group under Yamashita"),
    _cx(r"four \(4\) tank regiments|four tank companies|3 tk cos|1 tk co$", "J_3TKGP", "m", "tank units of the 3rd Tank Group (regiment numbers not given in JM-107)"),
    _cx(r"hq,? 23d brig", "J_23BDE", "h", "Takumi Det = 23rd Inf Bde"),
    # --- Naval: parenthetical chart labels and composite names first (first match wins within a name)
    _cx(r"^the heavy cruiser chokai, 7th cruiser|chokai.*(?:12th destroyer|desdiv 12)|^the 4th car div", "J_MALAYFORCE", "m", "units directly attached to the Malay Force (Chokai + 12th DesDiv) / the whole escort fleet"),
    _cx(r"submarine force|^sub force|4th and 5th submarine sq|subgp of the so force", "J_SUBFORCE", "m", "Submarine Force, Malay Force (SubRon 4 + 5)"),
    _cx(r"minelaying unit|minelayer unit|converted cm div 17", "J_MINELAY", "m", ""),
    _cx(r"1st and 2d escort units", "J_ESC1;J_ESC2", "m", ""),
    _cx(r"3d battleship div|batdiv 3", "J_SOUTHMAIN", "h", "Main Body, Southern Force (Chart 1a)"),
    _cx(r"army and navy air forces", "J_3AIR;J_22AIRFLOT", "l", "JM-107 s90: Japanese Army and Navy air forces in French Indo-China"),
    _cx(r"^unit directly under the cmdr$", "J_MALAYFORCE", "m", "Chart 1a (Chokai, DesDiv 20 directly under C in C)"),
    _cx(r"chokai \(ca\) and desdiv 12|ff chokai \(ca\), desdiv 12|^unit directly under the cmdr \((?:v\. adm j\. ozawa, )?c in c|^unit directly under the cmdr \(c in c|attached unit", "J_MALAYFORCE", "m", "units directly under C in C, Southern Expeditionary Fleet (Chart 1a/3a/4a/5a)"),
    _cx(r"unit directly under the cmdr \(cmdr of (?:the )?base force 9\)", "J_BASEFORCE9", "m", "Chart 6/7"),
    _cx(r"subdiv 1 of crudiv 4|subdiv 1, crudiv 4|subdiv 2, batdiv 3|main body, so force|main body of so force|main body of the southern force|main body of the so force|4th cruiser division|cruiser division 4|crudiv 4", "J_SOUTHMAIN", "h", "Main Body, Southern Force (Chart 1a, 3a; s240)"),
    _cx(r"^(?:the )?\"?southern force\"?$|^so force$|subgp of the so force|^elements? of 2d and 3d fleets|southern force\b(?! main)", "J_SOUTHFORCE", "m", "Southern Force (Kondo)"),
    _cx(r"malay force|southern expeditionary fleet|so exped fleet|^(?:the )?naval force$|^(?:the )?naval air fleet$", "J_MALAYFORCE", "m", "Malay Force = Southern Expeditionary Fleet (s111-112)"),
    _cx(r"escort group: main force|main force of (?:the )?escort g|^main force \(|main force of escort|7th cruiser division|cruiser division 7|crudiv 7", "J_ESCMAIN", "h", "Main Force of the Escort Group = 7th Cruiser Div + 11th DesDiv (Chart 1a)"),
    _cx(r"2d escort gp|2d escort g[pr]oup: 1st escort unit", "J_ESC2", "m", "Chart 4a: '2d Escort Gp (Cmdr DesRon 5)' = the convoy escort of the 2d wave"),
    _cx(r"escort group: 1st escort unit|1st escort g[pr]|(?:the )?1st escort unit|desron 3\b|3d destroyer squadron|1st minesweeper div|1st am div|am div 1\b|am unit|support for am unit|direct escort unit|sc div 11\b|11th subchaser|^(?:the )?escort unit$|the minesweepers|minesweepers nos|two minesweepers|^am gp$|11th sc div", "J_ESC1", "m", "1st Escort Unit (Chart 1a/2a/5a); the same unit's AM and SC divisions; 'the Escort Unit' at Patani 8 Dec = 1st (l)"),
    _cx(r"escort group: 2d escort unit|(?:the )?2d escort unit|(?:the )?newly organized 2d|desron 5\b|5th destroyer squadron", "J_ESC2", "h", "2nd Escort Unit (DesRon 5, Hara)"),
    _cx(r"^(?:the )?(?:naval )?escort force$|^(?:the )?escort (?:gp|group)$|^escort group \(", "J_ESCORTGP", "m", "Escort Group (Kurita) [or the whole naval escort of the convoys]"),
    _cx(r"22d air flot|1st air g[pr]|1st air unit|naval land-based air|land-based air units|22d flot|det, 21st air flot|element of 23d air flot|23d air flot|naval air force", "J_22AIRFLOT", "m", "22nd Air Flotilla = Navy 1st Air Group/Unit"),
    _cx(r"2d air g[pr]|2d air unit|12th seaplane|seaplane units?$|a seaplane unit|av div 12|1st subdiv of 12th|subdiv 1 of 12th", "J_12SEAPLANE", "m", "12th Seaplane Tender Div = 2d Air Group/Unit"),
    _cx(r"3d air unit|car ?div 4|carrier division|4th car", "J_CARDIV4", "m", "4th Carrier Div (Ryujo) = 3d Air Unit"),
    _cx(r"genzan air|^genzan", "J_GENZAN", "h", ""), _cx(r"mihoro air|^mihoro", "J_MIHORO", "h", ""), _cx(r"kanoya air|kanoya", "J_KANOYA", "h", ""),
    _cx(r"borneo base force|yokosuka 2d sp naval landing|yokosuka sp naval landing force 2", "J_BORNEOBASE", "m", "Borneo Base Force = Yokosuka 2d SNLF (s392, Chart 3b)"),
    _cx(r"11th sp(?:ecial)? base force|sp base force 11|saigon base force|camranh bay base force|sub base unit 11", "J_SPBASE11", "m", ""),
    _cx(r"base force 9|9th base force|singora base force|penang base force|anambas base force|base force \(r\. adm k\. hiraoka|(?:^|\b)base force$|gd unit 91|comm unit 91|supply unit|sc div 91|am gp [12]|am div 4[14]|41st and 44th minesweeper|^am gp|support for am", "J_BASEFORCE9", "m", "9th Base Force and the units under its commander (Chart 1b, 2b, 5c, 6, 7)"),
    _cx(r"subron 4|sub sq 4|4th submarine sq", "J_SUBRON4", "m", ""),
    _cx(r"subron 5|5th submarine sq", "J_SUBRON5", "h", ""),
    _cx(r"subdiv (?:13|18|19|21)\b|13th submarine div", "J_SUBRON4", "m", "SubDivs 13, 18, 19, 21 = 4th Submarine Sq (Chart 1b)"),
    _cx(r"subdiv (?:29|30)\b", "J_SUBRON5", "m", "SubDivs 29, 30 = 5th Submarine Sq (Chart 1b)"),
    _cx(_dd(4, 6, 8) + r"|^(?:the )?4th and 6th destroyer", "J_SOUTHMAIN", "l", "DesDiv 4/6/8: Main Body of Southern Force (Chart 1a); 4th and 8th Div were later attached to the escort units"),
    _cx(_dd(5, 22), "J_ESC2", "m", "DesDiv 5 and 22 are the 2d Escort Unit's divisions (Chart 3a, 4a)"),
    _cx(_dd(11), "J_ESCMAIN", "l", "DesDiv 11: Main Force of the Escort Group (Chart 1a); Fubuki of DesDiv 11 served the 2d Unit (3a)"),
    _cx(_dd(12, 19, 20), "J_ESC1", "l", "DesDiv 12, 19, 20: 3rd Destroyer Sq = 1st Escort Unit (Chart 1a)"),
    _cx(_dd(3), "J_MALAYFORCE", "l", "DesDiv 3 (Shiokaze): directly under C in C (Chart 3a)"),
]
CONTEXT_EXT = [c for c in CONTEXT_EXT if c[4]]
# individual ships, planes, convoys and anonymous boats: not units
NONUNIT += [
    (r"\((?:cl-t|cl|ca|dd|bb|pf|ar|af|cm|ak|xav|xcm|xfg|xyn|xag|xapv|xaov|xpg|xam|xas|xcl|xfn)\)|^ff \w+|^(?:the )?(?:frigate|light cruiser|heavy cruiser|cruiser|destroyer|submarine|training cruiser|minelayer|converted gunboat|supply ship|carrier|battleship|minesweeper|subchaser|converted subchaser)\b|"
     r"^(?:the )?(?:i-\d+|ro-\d+)|^(?:the )?(?:kashii|shimushu|sendai|yura|kinu|natori|chokai|mogami|mikuma|kumano|suzuya|atago|takao|kongo|ryujo|hatsutaka|hatsutake|fubuki|hakaze|shikinami|uranami|amagiri|asagiri|yugiri|ayanami|isonami|sagiri|hatsuyuki|shirayuki|shirakumo|murakumo|shinonome|asakaze|harukaze|matsukaze|hatakaze|oshio|asashio|arashio|michishio|satsuki|minatsuki|fumitsuki|nagatsuki|shiokaze|arashi|nowaki|hagikaze|maikaze|maya|hibiki|akatsuki)\b",
     "individual Japanese warship (JM-107): ships are not tracked as units; the division/squadron they belonged to is"),
    (r"^(?:the )?(?:seven |three |two |four |\d+ )?(?:army )?transports?\b|\bconvoys?$|^planes?$|reconnaissance planes?|^surface units|^one sub$|motor launches|landing barge|picket boats|fishboats|^no\. ?\d+ (?:and no\. ?\d+)?|^sc no\. ?\d|^those ships|^ships? remaining|^(?:the )?invasion fleet|^(?:the )?minesweeper units?$|^(?:the )?minesweepers$|^no\. 7 and no\. 12",
     "anonymous Japanese vessels / aircraft / convoys (JM-107)"),
    (r"phase i+ landing force|elements of the invasion force", "convoy / landing group of Army troops embarked in Navy transports (JM-107): contents and dates in units/landings.csv"),
    (r"^(?:a large number of )?ground troops$|^the enemy main force$|^(?:the )?british air force$", "British forces named in JM-107 (no Commonwealth unit id)"),
    (r"^\d+ (?:inf bns?|arty btr(?:y|ies)|arty co|sig unit|tk cos?)|^(?:six|three|four|two|one|\d+) (?:inf|arty|tk) |air base unit|^service unit|eleven \(11\) attached|one heavy artillery battalion",
     "unnamed army contingent given as a count only (JM-107 s184; see units/landings.csv)"),
]

CONTEXT_EXT += [
    ("jm107", 326, 329, r"^(?:the )?(?:1st|2d|3d) squadron$", "J_GENZAN", "m", "squadron of the Genzan Air Group (s326-329)"),
    ("jm107", 330, 334, r"^(?:the )?[5-8]th squadron$", "J_MIHORO", "m", "squadron of the Mihoro Air Group (s330-334)"),
    ("jm107", 335, 338, r"^(?:the )?(?:1st|2d|3d) squadron$", "J_KANOYA", "m", "squadron of the Kanoya Air Attack Group (s335-338)"),
    ("jm107", 630, 650, r"^unit directly under the cmdr$", "J_BASEFORCE9", "m", "Chart 6/7: units directly under the commander of Base Force 9"),
    _cx(r"^an army group$", "J_25ARMY", "l", "JM-107 s135: Army group to land on the east coast (the 25th Army)"),
    _cx(r"units advancing along the west coast", "J_25ARMY", "m", "main body of the 25th Army on the west coast (s587)"),
    _cx(r"those along the east coast", "J_23BDE", "l", "east-coast column (Takumi Det) (s587)"),
    _cx(r"main body of the escort group", "J_ESCMAIN", "m", "s609"),
    _cx(r"^const party 4", "J_BORNEOBASE", "m", "Chart 2c"),
]
NONUNIT += [(r"^one subchaser|seaplane from the sendai|attack planes and search planes", "anonymous vessel / aircraft / formation in JM-107")]

# ------------------------------------------------------------------------------------------------ AWM52 review 2026-12-19 (items 8, 9)
DEFS += [
("C_8DIVAASC","C","8 Div AASC","HQ AASC 8 Aust Div (CASC Westforce)","hq","svc","C_8AUSDIV","","","awm52-aasc","",_NIL),
("C_8DIVAMSP","C","8 Div Amn Sub Park","8 Div Ammunition Sub Park (1 Aust Corps Amn Park)","coy","svc","C_8DIVAASC","","","awm52-asp","",_NIL),
("C_2_3RESMT","C","2/3 Res MT Coy","2/3 Reserve MT Company AASC","coy","svc","C_IIICORPS","","","awm52-2-3mt","worked for III Corps to 15 Jan 1942, then AIF/Westforce",_NIL),
("C_JVE","C","JVE","Johore Volunteer Engineers","coy","eng","C_MALAYA","","","awm52-22bde:p118","parent not verified",_NIL),
]
