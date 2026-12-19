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

### Additions from chunk 2 (pages 0021-0029 and the 防備要圖 map)

- **The map (C14110610700, Sep 1941) places only regulars** (its own note) and totals: NW (Perlis-Kedah-Penang) about
  30,000 "mainly Indian with Australians" (Perlis 5,000, Alor Star ?5,000, Sungei Patani 5,000, Penang 12,000, Baling
  3,000); NE (Kelantan-Trengganu) about 12,000 "70% Indian, 30% white, mainly Australian" (frontier 3,000, Kota Bharu
  ?9,000, Kuala Trengganu 300); Perak-Selangor about 10,000 (Taiping 1,000, Ipoh 500, Telok Anson 300, 2,000, 2,000
  Australian); Pahang coast about 2,000 Indian (Kuantan 1,500); Johore-Singapore about 18,000 (Singapore 13,000,
  Mersing 4,000 "mainly British", Malacca 500, Batu Pahat 200). Sum about 72,000, matching "regulars 60-70k".
- Against our OOB: the north-west figure (30k) is roughly 11 Ind Div plus the Penang garrison (`C_11DIV`, about 15-17k
  in Kedah, Penang Fortress about 2-3k [check `units/oob_timeline.csv`]); **Penang at 12,000 is a large overestimate**.
  Kelantan at 12,000 with Australians is wrong: 8 Ind Bde (`C_8BDE`, about 4-5k) held Kelantan and the Australians were
  in Johore. The Australians were placed in the north and in Selangor, and "mainly British" troops at Mersing, which
  inverts the real Johore picture (22 Aus Bde at Mersing). Singapore at 13,000 regulars is plausible for the fortress
  garrison. The 9th Indian Division is again missing; the map instead assumes a "north-eastern" command (estimated, at
  Kota Bharu) and a "southern" command under Smith at Kluang.
- Agents' July 1941 reports on the Jitra axis (C14110610400@0027-0028) are close to the real 11 Div layout in
  outline: camps at Jitra (500) and Tanah Merah (2,600 on the map; the note lists about 1,300), outposts at Kota Ayer
  (800) and Changlun (400), a platoon at Sintok, Kepala Batas airfield with 9 aircraft and 4 AA guns. "Small tanks" here
  are Bren carriers or armoured cars; 11 Div had no tanks.
- Indian division (C14110610300@0022-0024): 2 Indian divisions of about 15,000 each are assumed, one regular, one
  newly raised, with British battalion in each brigade (1 British + 2 Indian), a British field and an Indian mountain artillery battalion, and at least 100 AFVs in Malaya.
  This matches 11 Div's brigade pattern; it misses that 9 Div existed.

## Coverage

- Transcribed in full: C14110609900 p.1; C14110610000 pp.1-2; C14110610100 p.1; C14110610200 pp.1-2; C14110610300
  pp.1-20 (frames 0001-0024); C14110610400 pp.1-6 (frames 0025-0029, incl. the Alor Star sketch); C14110610700 p.9
  (frame 0062, legend). The weapons table (frame 0021) is complete but many numerals are marked [?].
- Partly transcribed: C14110610700 pp.5, 6, 7, 10 (strength ovals and main notes; some small notes not read); pp.1, 3,
  4, 8 from the contact sheet only.
- Classified only (page_map from contact sheets): C14110610500 (Penang map), C14110610600, and everything from
  C14110610800 to C14110613100.
- Written: forces.csv (side C rows), LEDGER_NOTES.md (demolitions, fieldworks, terrain, J belief). No events.csv or
  results.csv (no events). No STANDS_NOTES.md (no stand evidence; the Jitra camp figures could feed a Jitra prior).

## Progress (for continuation)

- **Last done:** C14110610400 p.6 (frame 0029) in full; C14110610700 pp.1-10 partly (see Coverage).
- **Next, in order:**
  1. Finish C14110610700: p.10 (frame 0063) lower right block 新嘉坡防備概要 (Singapore defences outline, small type,
     about x 2600-3309, y 900-2050 at 200 dpi) and the Singapore 13,000 breakdown (白人…/印度兵…); p.8 (frame 0061)
     Kuantan notes; pp.3-4 small notes (Kelantan coast wire/demolition note whose end is on p.6); p.7 lower ovals
     (confirm the two 2,000 placements). Read at 200 dpi, crops about 1700x2050 scaled to 900-1000 px wide.
  2. C14110610500 (Penang defence map, frames 0030-0036), then C14110610600 (0037-0054: Kota Bharu/Tumpat sketch and
     pillbox drawings, which feed LEDGER_NOTES §2).
  3. Then C14110610800 onward per the page_map.
- Method: as before; for the weapons-table type of page, 300 dpi in horizontal bands 1900x800 px read at native size.
  The fold-out map pieces read well at 200 dpi in quarter crops scaled to about 1000-1300 px.
