# JACAR C14110609900 to C14110613100: General Staff, *British Malaya Intelligence Record* (20 Sep 1941)

## What it is

- Title: 英領馬來情報記錄 (*Eiryō Marai jōhō kiroku*, British Malaya Intelligence Record). Parent item C14110609800
  (英領馬来情報記録 昭和16.9.20; NIDS 南西-マレー・ジャワ-77).
- Issuer: 參謀本部 (Army General Staff, Tokyo), dated 昭和十六年九月二十日 = 20 Sep 1941, marked 極秘 on the maps. The
  preface says it collects intelligence "up to the most recent date" and supplements and corrects the *Outline of the
  Military Geography of British Malaya* of 30 Apr 1940.
- Form: a printed (typeset) volume of about 82 numbered pages, with fold-out tables and fold-out maps. It was filmed as 33
  JACAR sub-items, 274 PDF pages, frames 0001-0253. JACAR "split-photography target" slips (分割撮影ターゲット), one before
  each oversize sheet, carry no frame number. C14110612500 p.1 repeats frame stamp 0217 (last frame of C14110612400).
  C14110610000 p.2 (frame 0003) is completely blacked out.
- Structure (from the contents, frames 0005-0006, and the contact sheets):
  1. 馬來軍備 (armed forces of Malaya): 兵力 (strength: command chart, fold-out tables of regulars and volunteers,
     quality, training, equipment), frames 0007-0029; 防備施設 (defence works) with sketches. Maps: Alor Star-area
     sketch (0400), 彼南島防備要圖 (Penang defences, Aug 1941, 0500), コタバル及トンパット附近要圖 (Kota Bharu/Tumpat, 0600),
     pillbox drawings (0052-0054), **英領馬來防備要圖 (British dispositions with strength ovals, Sep 1941, 0700)**,
     英領馬來情報記錄圖 (0800), Singapore town map (0900), Singapore naval base (13 Aug 1941, 1000), Singapore key
     installations (1100), landing-point sketches for Mersing, Rompin, Kuantan and others (1200-1400), and the airfield map
     (Sep 1941, 1500).
  2. 上陸點 (landing points): east coast text 0143-0149, west coast text 0150-0152, Malacca Strait chart extracts with
     "判決" (verdict) notes on landing suitability (1800, 1900).
  3. 道路 (roads): 0175-0186, road map (2300).
  4. 鐵道 (railways): capacity, with tables, 0198-0219; railway capacity map (2800).
  5. ジャングル (jungle), and whether roads can be built in it: 0220-0221; obstacle-zone map (2900: jungle, rubber,
     padi, mangrove).
  6. British map and unit symbols (3000) and semaphore (3100).
- The whole volume is listed page by page in `page_map.csv`. Summaries of pages not yet read come from 40-dpi contact
  sheets and are provisional.

## Files

- `page_map.csv`: all 274 PDF pages (`ref,pdf_page,frame,date,type,legibility,summary_en`). Frames are inferred from
  the JACAR start frame of each sub-item, skipping the target slips; they were checked against legible stamps on the
  pages that have been read.
- `transcript.md`: Japanese (diplomatic) then English, page by page.
- `forces.csv`: side C rows, i.e. what the General Staff believed about British forces. Columns are
  `side,unit,unit_en,unit_id,location,strength_or_equipment,role,date,page,conf`. `unit_id` is filled only where the
  unit is in `units/units.csv`.

## Legibility and conventions

- The type is clean, but the fold-out tables use small type. They were read from 300-dpi renders, with crops where
  needed. C14110610300 p.10 was read from an overview only, so small items there are marked [?].
- Uncertain readings: total of the 1939 regulars 約八、〇〇〇[?] and its Indian share 約一、三〇〇[?] (a stain lies across
  both); the calibres of the 9th Coast Regt guns 四十五加[?] and 三十七加[?] (probably the five 15-inch guns, which would be
  38 cm); the 1941 air total multiplier (二・〇[?]倍) and the expected end-1941 increase (合計二[?]三六機); the Bennett HQ
  place name 「コーランボ」[?]; Murray-Lyon's 在「アロスター」[?].
- Katakana names are kept as printed: ブルークポーハム = Brooke-Popham, ペルフォルド = Pulford, ラビングトン = Babington,
  エフ・ケイ・シモンス = F. K. Simmons, ムーレイ・リオン = Murray-Lyon.
- Calibres are given as the Japanese write them ("十五加" = 15 cm gun). The volume uses no times, so no Tokyo/Malaya
  time conversion is needed.

## (a) Summary (pages read so far)

The General Staff's picture of Malaya in September 1941, three months before the landings:

- **Command.** GHQ Far East was set up in Nov 1940 under Brooke-Popham, with Malaya Command (Percival, at Fort Canning)
  under it. Under Malaya Command the record puts Singapore Fortress (Simmons), a "Northern Malaya force" under
  Murray-Lyon, the AIF under Gordon Bennett, a "Southern Malaya force" under a non-existent "Maj-Gen Smith" at Kluang,
  and an estimated North-eastern force at Kota Bharu. **III Corps (Heath, formed May 1941) and 9 Ind Div are missing.**
  (0009)
- **Army strength.** The total is put at **60,000-70,000**: a standing garrison of about 8,000 plus 50,000-60,000 men
  sent from India and Australia. By nationality: British 11,000, Indian 30,000-35,000, Australian 20,000-25,000 (8 Aus
  Div), Malay "some". The weight of the deployment is judged to lie at Singapore and on the northern frontier, with a
  considerable force held back in central Malaya. The organisation of the reinforcements is "not known in detail".
  (0011-0012)
- **Volunteers.** About 10,000 in 1939, about 20,000 in 1941 after the July 1940 conscription law. Their fighting
  value is low ("level of middle-school drill; 8 miles a day"). The record gives detailed 1939 orders of battle for the
  SSVF, the FMSVF (with battalion officer and other-rank figures), Johore, Kedah and Kelantan. (0013-0014)
- **Air.** In Sep 1941 about 17 squadrons with 200+ aircraft (48 bombers, 48 fighters, 48 reconnaissance, 18 flying
  boats, 24 torpedo bombers). About 100-odd are at the four Singapore airfields (Seletar 60, Tengah 40, Kallang 20,
  Sembawang 20) and a few dozen are in the north, at Penang and in central Malaya. The record notes a trend of moving
  north. More squadrons are expected by the end of 1941. The listed types include Spitfires and Hampdens (wrong) and
  Brewster F2A-2 (right). (0011-0012)
- **Navy.** 4-5 cruisers, 5-6 destroyers, 2 river gunboats, 7 minesweepers, 12 AA craft. (0011-0012)
- **Quality.** Officers and NCOs are "not good". Indian and white troops are now about half and half, with the
  commanders, technical arms and heavy-weapon crews almost all white. Most British troops will stay at Singapore, and
  few will take the field. The Australians are badly disciplined but brave. Indian troops have little will to fight
  Japan, include anti-British factions, and cannot be relied on for cohesion. There has been malaria among the Indian
  troops. (0015-0016)
- **Training.** Low standard and defensive. Training is in small units, with no large-formation exercises. The
  troops, especially the Indians, are being trained hard in jungle fighting. The Australians practised with anti-tank
  rifles. (0017)
- **Equipment.** Bren LMGs and Tommy guns; anti-tank weapons are mainly 13 mm rifles, with a few new 37 mm guns. Armour
  is "almost all Bren carriers, about 100-odd, far inferior to our tankettes", with a few light or medium tanks
  recently. The field artillery is mountain guns, mortars and old howitzers, not over 100 guns in Mar-Apr 1941. About
  100 AA guns are on Singapore Island, estimated from about 50 searchlights. (0018-0020)

## (b) Comparison with our OOB

Our references: `units/units.csv`, `units/oob_timeline.csv`, Kirby App. 10 via the house OOB. On 8 Dec 1941 Malaya
Command had about 88,600 men (British 19,600, Australian 15,200, Indian 37,000, locally enlisted 16,800; jawiki/Kirby).
`sources/jacar/25army/plan_summary.md` (§7) notes that the 25th Army plan "gives no estimate of British ground
strength" and turns on British air strength. This record is the General Staff estimate that sat behind that plan.

What the Japanese got right:
- The command structure at the top (Brooke-Popham, Percival replacing Bond, Pulford, Simmons, Bennett, Murray-Lyon)
  and Percival's HQ at Fort Canning. Murray-Lyon as the commander in the north matches `C_11DIV`.
- The pre-war garrison by name: 2 Loyals (`C_2LOYALS`), 1 Manchesters (`C_1MANCH`), 2 Gordons (`C_2GORDON`), the Malay
  Regt at Port Dickson (`C_1MALAY`), the 7th and 9th Coast Regts at Blakang Mati and Changi (`C_7COAST`, `C_9COAST`),
  and 3rd AA Regt (`C_3AA`). The volunteers (`C_SSVF`, `C_FMSVF`, `C_2SEL`, `C_3NS`, `C_JOHOREMF`) are given in close
  detail.
- The Indian share of the army: they put 30-35k, against 37,000 in fact.
- The Australian presence as 8 Aus Div (`C_8AUSDIV`) and the Australians' anti-tank-rifle training.
- The weight of the deployment on Singapore and the northern frontier, with a reserve in central Malaya. This matches
  11 Div in Kedah and Perak, 9 Div on the east coast and in the centre, and 8 Aus Div in Johore.
- The British had no tanks: "almost all Bren carriers". This is right for December. The "few light/medium tanks
  recently arrived" are not borne out.
- RAF dispositions concentrated at Singapore and moving north.

What they got wrong or missed:
- **Total strength was underestimated by about 20-30%:** 60-70k against 88.6k. They put British troops at 11k against
  19.6k and Australians at 20-25k against 15.2k, so the Australians are overestimated. Locally enlisted troops are
  "Malay some" plus volunteers of 20k, against 16.8k. That the British would be stronger than the Japanese assault
  forces (the jawiki "twice the Japanese" figure) is not visible in this estimate.
- **No III Corps and no 9th Indian Division.** Two Indian divisions (`C_11DIV`, `C_9DIV`) under `C_IIICORPS` were in
  place by Sep 1941. The record shows only regional "forces" and admits that the organisation of the reinforcements is
  unknown. The "Southern Malaya force under Maj-Gen Smith at Kluang" has no counterpart.
- The **air force is overestimated**: 200+ first-line aircraft against about 158 on 8 Dec (Kirby). It wrongly includes
  Spitfires, Hurricanes (not until Jan 1942) and Hampdens, and assigns 24 torpedo bombers to "Consolidated". The forecast
  of an end-1941 build-up was never met. Since plan 甲/乙 hinged on air strength, this overestimate pushed toward
  caution.
- Quality judgements (Indian troops unreliable, Australians poorly disciplined, low training, defensive spirit) were
  partly borne out at Jitra and Slim River. But they understate the Australians' performance at Gemas and Muar, and
  the "most British troops will stay at Singapore" judgement is contradicted by 2 A&SH, 2 East Surreys and others in
  the field.
- Field artillery: "mountain guns, mortars, old howitzers, ≤100 guns" understates the 25-pdr regiments (`C_155FD`,
  `C_88FD`, `C_122FD`, etc.).

For the game: this is the Japanese **prior** on British strength. If the game has fog of war or a Japanese AI belief
state, these figures are good initial beliefs: army 60-70k; air 200 a/c with 100+ at Singapore; no tanks; AT weapons
are 13 mm rifles. They are not usable as C strengths.

## Coverage

- Transcribed in full: C14110609900 p.1; C14110610000 pp.1-2; C14110610100 p.1; C14110610200 pp.1-2; C14110610300
  pp.1-16 (frames 0001-0020, the two target slips noted). That is 24 PDF pages.
- Classified only (page_map from contact sheets): everything else, from C14110610300 p.17 (frame 0021) to C14110613100
  p.5.
- Not yet written: events.csv and results.csv (this item has no events or results so far), STANDS_NOTES.md and
  LEDGER_NOTES.md (no stand evidence so far; the railway, road and jungle sections will feed LEDGER_NOTES).

## Progress (for continuation)

- **Last done:** C14110610300 p.16 (frame 0020, vol. p.10, ending "ヘ、…兵器附表ノ如シ").
- **Next:** C14110610300 p.17 (frame 0021) is a large table of British weapons seen or expected. Render it at 300 dpi
  and crop it in quarters; the page is portrait, about 4 columns of small type. Then pp.18-20 (frames 0022-0024: defence
  works, with a table on p.20), and C14110610400 (frames 0025-0029, with the Alor Star-area sketch).
- **Then:** the maps. **C14110610700 (英領馬來防備要圖, frames 0055-0063) has the strength ovals 約30,000 / 12,000 /
  10,000 / 2,000 / 18,000.** It is the map behind "現在配備ハ附圖ノ如シ"; add rows to forces.csv from it (priority).
  C14110611500 (airfield list), the landing-point text (0143-0152), the roads (0175-0186) and the railways (0198-0219)
  feed LEDGER_NOTES (R-SUP, R-LIFT, terrain).
- Method that worked: `pdftoppm -r 170`, chop the bottom 12% (the JACAR footer), `-trim`, scale to 1000 px tall, and
  put 3 pages side by side at 1800 px wide. Fold-out pieces are landscape and about 4800 px wide at 300 dpi. View one
  overview at 1500 px first, then crop at about 1000 px wide only where needed.
- Frame rule: each sub-item starts at the frame in its JACAR URL (`_00NN_01`); the target slips have no frame; the
  pieces of a fold-out carry the stamps of both frames (e.g. "0012 0011").
