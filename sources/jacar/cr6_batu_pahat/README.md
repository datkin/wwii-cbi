# JACAR C14110710100 to C14110711600: I/4th Guards Infantry, *Combat report No. 6* (seaborne landing at Cape Siar and the rear block E of Batu Pahat, 15-27 Jan 1942)

## What it is

- **Title (cover, 0710100):** 『戰鬪詳報 第六號 自昭和十七年一月十五日 至昭和十七年一月二十七日 「マラッカ」ヨリ海上機動「バトパハ」南方地區上陸「バトパハ」東南方地區ノ戰鬪』 (roughly: Combat report No. 6, 15-27 Jan 1942: seaborne move from Malacca, landing S of Batu Pahat, fighting SE of Batu Pahat). The unit is **近衛歩兵第四聯隊第一大隊 (I Bn, 4th Guards Infantry Regiment)**, commander **Lt-Col Oka (岡中佐)**, of the Kunishi pursuit force (國司大佐, code name 錦). The cover is dated 27 Jan; the title page is 26 Jan[?]. The report was written by the battalion straight after the action: handwritten, in pen and brush.
- **Series:** this is the same series as `cr4_sungei_siput` and `cr5_klang` (combat reports Nos 4 and 5 of the same battalion).
- **Archive:** 16 JACAR items, C14110710100 to C14110711600. There are 96 PDF pages but **93 distinct frames, 1403-1495**. Three items repeat their first frame from the previous item: 710700 p.1 = 1414, 710900 p.1 = 1451, 711000 p.1 = 1452. The local PDFs are in `cache/uploads/jacar/cr6_batu_pahat/`. The frame is the JACAR image number at the foot of each page (= the URL suffix). The upper ink stamp (0643…) is ignored.
- **Contents (in frame order):**

  | frames | content |
  |---|---|
  | 1403-1407 | archive cover; redacted provenance sheet; title page (軍事極秘); contents |
  | 1408-1413 | situation before the action; the order to go by sea; terrain (Rengit mangrove, Cape Siar, coconut and swamp); food requisitioned; **Sketch Map 1** (1/25,000, all actions 15-26 Jan); enemy strength estimates |
  | 1414-1448 | course of the action, day by day, 16-26 Jan, with the battalion's **telegrams sent and received copied in** and **Sketch Maps 2-7** (Banang 16 Jan; position 17 Jan; enemy 19-21 Jan; Hill 160 22 Jan; withdrawal; final situation) |
  | 1449-1450 | attached units: AT platoon (2 Coy, 1st Indep AT Bn, 17 men); wireless sections; air support |
  | 1451-1452 | lessons |
  | 1453-1459 | annexes 1-4: gallantry accounts of Capt Saitō, 2/Lt Noguchi (AT Pl), 2/Lt Nakajima, Sgt-Maj Satō (radio patrol) |
  | 1460-1463 | tables: **personnel engaged and losses** (fold-out); **weapons and ammunition expended and lost**; **captures** |
  | 1464-1466 | appendices; copy of the Guards Division commander Nishimura's citation to I/4 Gds, 22 Feb 1942 |
  | 1467-1474 | orders received: Kunishi pursuit force orders 錦作命277 (15 Jan) and 304 (26 Jan) |
  | 1475-1492 | orders issued: battalion orders 岡作命180-189 (15-26 Jan) |
  | 1493-1495 | air-ground liaison log 17-26 Jan; blank back sheet |

## Files

- `page_map.csv`: 96 rows, one per PDF page. Repeated pages are marked.
- `transcript.md`: 93 frame headings. Japanese and then English for every frame. The narrative, orders, telegrams, tables and air log are in full. The sketch maps are described.
- `events.csv`: 43 rows. `time` = as written (Tokyo); `time_malaya` = Tokyo − 1:30.
- `forces.csv`: 24 rows. The Japanese rows are the seaborne force by sub-unit, the regiment's other battalions and 5 Div. The British rows are the Japanese estimates: Batu Pahat ~3,000, Koris ~1,000, Siar road 400-500, Api-Api ~100 with guns, Hill 160 ~1,000, AA guns ~20, and the "English troops landed at Singapore three weeks ago".
- `results.csv`: 61 rows. Per-action claims, the captured-materiel table, ammunition expenditure, own losses by action and in total, and the air drops.
- `orders.csv`: 12 orders: 錦作命277, 304; 岡作命180-189.
- `strength.csv`: 4 rows, from Table 1.
- `STANDS_NOTES.md` and `LEDGER_NOTES.md`: proposals. Nothing in `analysis/`, `units/` or `docs/` has been edited.

## Legibility and conventions

- **Overall:** the handwriting is a clear clerk's hand. About 90% of it reads with confidence. The tables are ruled and mostly clean. The worst passages are the telegrams copied into the narrative (1419-1430) and the order headers, where the figures are cramped.
- **Times are Tokyo time.** This is the army convention, and the report is consistent with it: the landing at "08:00" = 06:30 Malaya, just before dawn; the 22 Jan downpour at 15:30 = 14:00 Malaya, a typical hour for afternoon rain. No sunrise or sunset is stated, so this could not be checked directly.
- **Uncertain readings:**
  - HQ men in Table 1: 23[?] (the column sums to 334 if 23 is right).
  - The last line of the ammunition table, 「びち」[?] ×10.
  - Order 180 time 17:[1?]0; order 181 hour 1[?]:00; order 183 16:00[?]; order 185 11:00[?].
  - **Order 189 is dated the 24th**, but it reports Hill 160 evacuated and II Bn fighting ~100 vehicles at Senggarang, and the narrative puts the move off at 20:00 on the 26th. It is probably a slip for the **26th**. orders.csv gives 26 Jan with a note.
  - Place names read with less confidence: バンガ[?], チンバ[?] and セガデン[?] on Sketch Map 4.
- **Place names as written:**

  | as written | reading |
  |---|---|
  | 「バトパハ」 | Batu Pahat |
  | 「シアル」岬 | Cape Siar (Tanjong Siar) |
  | 「バナン」 | Banang (Bukit Banang) |
  | 「コリス」 | Koris (on the Batu Pahat-Ayer Hitam road) |
  | 「センガラン」 | Senggarang |
  | 「レンギット」 | Rengit |
  | 「スンゲイアヤムケチル」 | Sungei Ayam Kechil |
  | 「アピアピ」 | Api-Api (river mouth) |
  | 「ポンチアンケチル」 | Pontian Kechil |
  | 「一六〇高地」/「一二〇高地」 | Hill 160 / Hill 120 (spot heights on the Batu Pahat-Koris road, ~8 km SE of Batu Pahat) |

- **Inconsistencies in the document, kept as found:**
  - **Landing place.** The narrative says 1 km S of the tip of Cape Siar, 7 km SW of Batu Pahat. The battalion's telegram of 16 Jan says "4 km S of Senggarang", which is ~15 km SE of Batu Pahat and is where JM-54 puts it.
  - **Telegram 31** (19:00, 16 Jan) tells the regiment the battalion was "on the main road". The narrative and Sketch Map 3 put it at Sungei Ayam Kechil, ~4 km short of the road, from 15:30.
  - **Prisoners.** The captures table gives 2 officers + 78 men taken prisoner. The narrative names about 7 prisoners. The table may include men killed, or men counted at the end of the action after the British withdrawal. Treat the 80 as low confidence.
  - **Air-drop figures.** 8,640 rifle + 3,510 MG rounds in the air log; 8,600 / 3,600 in the narrative.
- **Citations:** `jacar:<ref>@<frame>`.

## (a) Summary

On 15 Jan, at 16:20, Col Kunishi ordered I/4 Gds (order 錦作命277) to go by sea from Malacca, land near Rengit and cut the British line of retreat on the coast road behind Batu Pahat. **3 and 4 Coys were left behind.** The seaborne force sailed at 21:30 on 15 Jan in 27 engineer small craft. It numbered **20 officers + 334 men = 354**: HQ; 1 and 2 Coys; the MG Coy; the battalion-gun platoon; signals; an AT platoon of 2 Coy, 1st Independent AT Bn; and medical. Rengit was mangrove with chest-deep mud, so the force turned north and landed unopposed near the S tip of **Cape Siar, 7 km SW of Batu Pahat**, at 08:00 on 16 Jan (06:30 Malaya). It was all ashore by 10:30.

- **16 Jan, Banang.** At 10:50-11:30, ~100 British with lorries were routed on the Siar-Batu Pahat road. The British losses were 10 dead and 5 white prisoners; a mortar, 3 MGs, 10 rifles and 5 vehicles were taken. The battalion then marched E by track to cut the Batu Pahat-Koris road. At 15:30 it stopped at **Sungei Ayam Kechil**, ~4 km short of the road, judging the enemy too strong at Koris and Batu Pahat, and dug in.
- **16-21 Jan, Sungei Ayam Kechil.** The battalion sat there for ten days. Its hidden patrols fought off British probes:
  - 18 Jan: ~15 enemy.
  - 19 Jan: ~50 enemy. Also, a reconnaissance in force met ~150 British with 2 tanks at Hill 160 (15+ killed).
  - 21 Jan: groups of ~150 + 80 + 50 were charged by a platoon (100 enemy dead claimed; own 3 killed, 2 wounded).
- **Air resupply.** The battalion was supplied by air: rifle and MG ammunition on 19 Jan, wireless batteries on 21 Jan, biscuit on 22 Jan. It also lived on local requisition.
- **22 Jan, Hill 160.** On the regiment's order to cut the road, the battalion attacked Hill 160 on the Batu Pahat-Koris road (8 km SE of Batu Pahat), held by **~1,000 British**:
  - 12:00 (10:30 Malaya): attack. It took Hills 160 and 120 and cut the road by fire.
  - From 14:00: heavy artillery and mortar fire.
  - 16:00: counter-attack by ~200 infantry with tanks. The **AT gun knocked out 3 tanks**, a 10 cm gun position was overrun, and Capt Saitō was killed.
  - 18:30: broke out in the rain, back at the old position by 02:00.
  - Day's losses: 3 killed (1 officer), 13 wounded (1 officer). British casualties were claimed as 200+.
- **23-26 Jan.** The battalion held its position and kept an officer patrol with a radio in the British rear. II/4 Gds (with I Bn's 3 and 4 Coys) reached **Senggarang at 12:30 on 25 Jan** (11:00 Malaya), while III/4 attacked Batu Pahat. On the evening of the 26th the British pulled out of Batu Pahat and Hill 160. The battalion moved off at 20:00-22:00 on 26 Jan and joined the regiment N of Koris at dawn on 27 Jan.

**Totals (Table 1 and the materiel tables):**

| | |
|---|---|
| Own losses, 16-27 Jan | **6 killed (1 officer), 17 wounded (1 officer), 2 missing** of 354 (7%) |
| Prisoners claimed | 2 officers + 78 men [see Inconsistencies] |
| Materiel captured | 99 rifles, 4 MGs, 1 heavy gun, 5 vehicles, 1 tank, 2,100 rounds, 50 shells, 70 bayonets, 60 grenades |
| Ammunition expended | 24 bn-gun HE; 2,500 HMG AP + 10 ball + 123 tracer; 6,000 rifle; 70 grenade-discharger HE; 32 hand grenades |
| Weapons lost | 1 HMG (repairable) |

**Findings:**
1. **The seaborne battalion behind Batu Pahat was I/4 Gds, not II/4.** JM-54 (091.txt: "the 2nd Battalion landed in the vicinity of Senggarang … at 0800 hours of the 16th … completely encircled … for a week") has the right hour and duration but the wrong battalion and probably the wrong landing place. II/4 Gds is the battalion that arrived at Senggarang on 25 Jan.
2. **The block did not cut the road for most of the period.** From 16 to 21 Jan the battalion held a perimeter ~4 km off the Batu Pahat-Ayer Hitam road. It cut the road only on 22 Jan, for about six hours. This fits Kirby's "road to Ayer Hitam cut and reopened 22nd" (S29). The battalion's own telegram claiming it was on the road (16 Jan) was optimistic.
3. **The battalion was small and its losses were light.** 354 all ranks, 25 casualties in 11 days. 16 of the 25 fell in the single Hill 160 attack. The dug-in perimeter cost almost nothing.
4. **An isolated battalion was kept going by air drop.** About 12,000 rounds (8,640 rifle + 3,510 MG, 8 boxes) were dropped on day 4. Its whole expenditure over 11 days was ~6,000 rifle and ~2,600 MG rounds.
5. **The AT platoon (17 men) was decisive against the tanks.** It knocked out 3 tanks at Hill 160 on 22 Jan. One tank was taken.
6. **The British near Batu Pahat had artillery (a 10 cm/4.5-in or 25-pdr position on the Koris road), mortars, a few tanks/carriers and ~20 AA guns.** The Japanese estimates of their strength: Batu Pahat 3,000, Koris 1,000, Hill 160 ~1,000.
7. **The timing of the British withdrawal is given as the evening of the 26th.** S29 has 20:30 on the 25th. The battalion saw only the Koris road side, and Hill 160 may have been held a day longer.

## Coverage

All 93 frames are transcribed. Operational text, orders, telegrams, tables and the air log are in full. The gallantry annexes are in full. The divider sheets (1460, 1464, 1465, 1467, 1475, 1493), the redacted provenance sheet (1404) and the blank back sheet (1495) get one line. Nothing was left unread.

## Progress (for continuation)

- **Done:** page_map, transcript (all 93 frames), events, forces, results, orders, strength, README, STANDS_NOTES, LEDGER_NOTES.
- **Still to transcribe in full:** nothing known. All pages, including the gallantry annexes (1453-1459) and Tables 1-3 (1461-1463), were transcribed in full. No separate casualty name list exists in this item.
- The divider sheets (1460, 1464, 1465, 1467, 1475, 1493) carry only a title, which is transcribed. 1404 is redacted. 1495 is blank.
