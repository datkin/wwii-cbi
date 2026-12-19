# JACAR C14110567800 to C14110569500: 5th Division combat report, Malaya landing (25 Nov - 8 Dec 1941)

## What it is

- **Title:** 『馬來上陸作戰戰鬪詳報』, 5th Division (松井兵團, GOC Lt-Gen Matsui Takurō). It covers the move from Shanghai via Sanya
  (Hainan), the landings at **Singora and Patani on 8 Dec 1941**, and the first day ashore up to Division Order No.185 (8 Dec 20:00).
  It ends before any contact with British troops.
- **Archive:** 防衛研究所 (NIDS) Malaya series. 18 JACAR items, C14110567800 to C14110569500: 236 PDF pages, frames 0001-0228.
  Local PDFs are in `cache/uploads/jacar/div5_cr_landing/`.
- **Structure:**
  - Cover and title: 567800-567900.
  - Situation before the fighting (enemy, own, embarkation): 568000.
  - Weather and terrain: 568100.
  - Enemy (Thai) and own strength: 568200.
  - Narrative 4 Nov - 8 Dec, with 25 Army Order No.1 and 5 Div Orders 172, 173 and 185 in full: 568300.
  - Situation after the fighting: 568400.
  - Lessons: 568500.
  - Appendices:
    - Embarkation and transport tables: 568700.
    - Landing plan, order of battle and tasks: 568800.
    - Supply and medical plan: 568900.
    - Army-Navy joint agreement memorandum with route and anchorage charts: 569000.
    - Signals agreements: 569100.
    - Signals order: 569200.
    - Stores and vehicle unloading plan: 569300.
    - Medical stores order: 569400.
    - **Casualty and weapons-loss tables: 569500.**
- **Split-photography slips:** A3 fold-outs are preceded by archive slips that carry no frame number. 8 pages are slips.

## Files

- `page_map.csv`: all 236 pages.
- `transcript.md`: page by page, Japanese and then English.
  - In full: the narrative, all orders, the landing plan and order of battle, the tasks table, the supply plan, the stores unloading plan,
    the key pages of the joint agreement (landing points, forces, timetable, speeds, air targets, anchoring times) and both loss tables.
  - Summarised: escort formations, charts, signals (569100 and the 569200 sketches) and medical stores tables.
- `events.csv`: 42 rows. Times are as written (Tokyo), with `time_malaya` = Tokyo − 1:30.
- `forces.csv`: 15 rows. `results.csv`: 24 rows (casualties by unit, weapons lost, captures).
- `orders.csv`: 10 rows. `strength.csv`: 16 rows (embarkation tables; these are **planned** figures).
- `logistics.csv`: 13 rows. `STANDS_NOTES.md`, `LEDGER_NOTES.md`: proposals for the coordinator.
- Page references are `ref@frame`. For split pages without a frame, the transcript gives the PDF page.

## Legibility and conventions

- The text is mostly neat handwriting, good to fair.
- Faint pages, read at 200 dpi with contrast raised; uncertain numerals are marked [?]:
  - 568300 frames 0035-0039 and 0051.
  - The A3 tables 0083-0095 and 0115-0117 (the 0115 notes column is partly torn).
- Specific uncertain readings:
  - The landing-signal time on 0060 reads 「〇三[?]五」 (03:05-03:35).
  - The 5 Div landing-start figure in the joint agreement (0130) looks like "0360". The division plan (0099) says 02:00.
  - Ryūjō Maru's usable space is "300[?]" tsubo.
  - Some names on 0121 and 0131.
  - Frames for 569100 pp.3-38 are inferred from the sequence.
- **Times are Tokyo time (UTC+9).** Malaya = Tokyo − 1:30. The text gives sunrise at Singora on 8 Dec as 08:17 and sunset as 20:02,
  which is about 06:47 / 18:32 local. Showa 16 = 1941.
- **Place names as written:**
  - 「シンゴラ」 Singora (Songkhla).
  - 「ハジャイ」 Hat Yai.
  - 「サダオ」 Sadao.
  - 「パタニ」 Patani.
  - 「ターペー」 Tepha.
  - 「ベトン」 Betong.
  - 「ビンナン・サタ」 Bannang Sata.
  - 「ホーン」山 Khao Hong.
  - 「クアンロン」: read as Khuan Lang[?]. The text puts it "25 km N of Sadao". The stores sketch (0222) has a 「クアンロ」 station south of
    Singora.
  - 「トンリー」[?].
  - 「パダンベサール」[?] Padang Besar.

## (a) Summary

**Preparation:**
- 5th Division left the Ningpo area in October and joined 25th Army.
- It embarked at Shanghai on 15-20 Nov and assembled at Sanya. The first flight was 17 transports plus a hospital ship.
- The force rehearsed at Sanya, and on 2 Dec X-day was fixed as 8 Dec.
- **Ships and loads:**
  - Main body: 10 ships, 11,622 men, of whom 5D was 8,180 men with 300 vehicles; 1 Tank Regt (less 1 coy) was 450 men with 40 tanks.
  - Andō Detachment: 6 ships, 7,166 men, ~231 vehicles and 10 light tanks.
  - All other vehicles were to follow in a second flight of about 37 ships from Camranh (0083, 0089-0095, 0129).

**The plan (568800):**
- The main body would go Singora - Alor Star - Taiping, and a part Patani - Kroh - Kuala Kangsar. The first objective was Ipoh and the
  Perak crossings.
- The **Kawamura force** was to take Singora airfield and bridges, form the disguised **Ichikawa detachment** (III/11i), and break the
  frontier south of Sadao.
- The **Saeki force** (5 Recon) was to seize Hat Yai and push a third of its strength to Sadao.
- A **railway column** (I/41i) was to go for Padang Besar.
- The **Andō Detachment** (42i plus a tank company) was to take Tepha and Patani airfields, then break through south of Betong.
- Landing was to start at X 02:00, with two lifts before dawn and everything ashore by dawn X+1.
- Air reconnaissance and bombing targets were **British columns moving north** on the Sadao and Betong roads (0145).

**The landing (568300, 568100):**

| Event | Tokyo | Malaya |
|---|---|---|
| Convoy anchors | 00:35 8 Dec | 23:05 7 Dec |
| Landing signal SEYO SEYO | 03:?5 | |
| Boats run in | 03:40-04:05 | |
| 41i lands | 04:12 | 02:42 |
| Andō lands N of Patani and Tepha | 04:30 | 03:00 |
| Div HQ lands | 07:20 | 05:50 |

- A north-east wind of over 7 m/s, waves of over 2 m and two or three lines of breakers capsized many craft.
- Tanks, vehicles and heavy stores could hardly be landed and were moved round to the **west-shore pier** inside the lagoon.
- At Patani the barges could beach only at high tide until troops and coolies dug a channel.
- **Thai forces resisted**, estimated at 2 infantry regiments (~6,000), ~1,000 artillery and tanks, and ~1,000 police.
  - Fighting went on at Khao Hong, on the Hat Yai road and at Patani until white flags came after 12:00 (Saeki) and at 14:20 (Kawamura).
- **Advance:**
  - Saeki took **Hat Yai at 13:50** and seized many vehicles and much rolling stock. By 18:00 its head was 7 km south of Hat Yai.
  - The Ichikawa column left at 09:20 in Thai lorries under the Thai flag.
  - Andō took Patani airfield at 14:00 and Tepha at 19:00. Its first raiding party left for the Betong road at 18:00.
- **Intelligence:** a British mechanised column with armoured cars passed **Sadao northbound about noon**, and the Kawamura force was
  ordered to intercept it.
- **Order No.185 (20:00):** advance on Ipoh on 9 Dec, with vehicles to follow as they land. Unloading at Singora was to be finished by
  noon on 9 Dec, more than a day behind the plan.

**Lessons (0076-0078):**
- The wrong maps were issued (Pahang).
- A transport was badly fitted and two were too slow.
- **Thai resistance cost time, let the British into southern Thailand and wrecked the plan to cross the frontier at one bound into
  Kedah.**

## (b) Losses (569500, frames 0227-0228)

**5th Division, 25 Nov - 8 Dec:**

| | Officers | Men | Total |
|---|---|---|---|
| Killed | 3 | 30 | 33 |
| Wounded | 4 | 41 | 45 |
| Died of disease | 2 | 12 | 14 |
| Missing | 1 | | 1 |

- The table gives **47 dead** in all.
- 42i (Andō, Patani): 18 killed, 37 wounded.
- 41i (Singora): 13 killed, including 3 officers.
- 11i: 1 killed, 4 wounded. 5 Recon: 2 wounded.
- The disease deaths are on the voyage (21i, 41i, 11i).
- **All battle losses were against Thai forces.**

**Weapons lost, 15 Nov - 8 Dec:**
- 5 rifles, 2 heavy MGs, 4,800 rifle rounds, 3,300 MG rounds and 48 AT rounds.
- No British captures are listed.
- The only captures recorded are 1 lorry and "many" vehicles and rolling stock at Hat Yai.

## (c) Use for the game

- **Landing throughput:**
  - Planned: a division ashore in about 1.5 days, with stores by dawn X+1.
  - Actual in a NE monsoon surf: men ashore within ~4 h of the signal, but vehicles and heavy stores were still landing 32+ h later.
  - At Patani, unloading was tide-limited.
  - These are candidate parameters for a landing rule. See LEDGER_NOTES.
- **Vehicle shortfall:**
  - Only 300 of 5D's vehicles came in the first flight.
  - Requisitioning at Singora failed, while Hat Yai yielded vehicles and rolling stock.
  - The raiding columns moved by bicycle, on foot, by captured train and in Thai lorries.
- **Starting strengths** for J_42INF, J_41INF, J_11INF, J_5RECON and J_1TK on 8 Dec come from the embarkation tables less the small
  landing losses.

## Coverage

- **All 236 pages were examined.**
- In full: 567800-568900, the key parts of 569000, 569200 pp.1-3, 569300 pp.1-2, and 569400-569500.
- Summarised: 569000 escort, chart and formation pages (0133-0143 and 0146-0170), 569100 (signals, 38 pp), the 569200 sketches, and the
  569300 tables and sketch.
- **No page was left unread.**
- The report contains **no British contact, no frontier crossing, no Sadao, Changlun or Jitra fighting, and no Krohcol action.** Those
  are in the later 5th Division reports (see `../div5_cr_north/`).
