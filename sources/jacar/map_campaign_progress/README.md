# JACAR C14110769900-C14110770200: 大東亞戰爭開戰時作戰經過圖 (25th Army operation maps, Dec 1941-Jan 1942)

## What it is

- **Folder title:** 『大東亞戰爭開戰時作戰經過圖』 第二十五軍 (cover frame 0091; stamp 南西 マレー・ジャワ 405). Three separate sheets:
  - **Sheet A** (C14110770000, frames 0092-0097, 6 parts): 『第二十五軍上陸作戰經過概要』, hand-drawn small-scale map of the convoy
    and landings, 4-10 Dec 1941, Indochina–Thailand–Malaya. No scale.
  - **Sheet B** (C14110770100, frames 0098-0100, 3 parts): 『パリツトスロン附近殲滅戰經過要圖』, hand-drawn sketch of the Muar–Bakri–
    Parit Sulong battle, 15-24 Jan 1942. North arrow; scale left blank.
  - **Sheet C** (C14110770200, frames 0101-0104, 4 parts): 附圖第二 『第二十五軍作戰經過一覽圖（自上陸至「ジョホールバル」進出迄）』,
    operational overprint on the printed 1:1,000,000 馬來半島圖 (graticule 100-104°E), printed Nov 1942 by 富集團寫眞印刷班. As
    "附圖第二" it was an appendix map of a 25th Army report (probably the campaign summary; compare `sources/jacar/campaign_summary_to_31jan`).
- Local PDFs `cache/uploads/jacar/map_campaign_progress/` (17 PDF pages; 3 are split-photography targets).

## Files

`page_map.csv` (17), `transcript.md`, `events.csv` (39), `forces.csv` (9), `results.csv` (23), `positions.csv` (28),
`STANDS_NOTES.md`, `LEDGER_NOTES.md`.

## Legibility and conventions

Sheets A and B: good handwriting, small; Sheet C: printed base (good) with bold hand overprint. Uncertain readings: cover date
line; Uno Det landing times at Bandon (0900[?]) and Chumphon/Prachuap (0800); Patani and Kota Bharu landing times on A (first figure
blotted); the rendezvous code character 「墨」[?]; Repulse sinking time 14.00 vs 19.00 (14:00 fits); place names スリム, マチー,
トツクランジヤー, ペランドツクロ on B; 岡大隊 and 佐伯[部]隊 on C; Penang date 1?日. Dates on C carry day and month (日/月).
Times Tokyo; Malaya = Tokyo - 1:30.

## (a) Summary

- **A:** 27 transports leave the Hainan assembly point 07:00 4 Dec; track via 5-6 Dec to a rendezvous at 12:00 7 Dec; landings at
  Singora (5D main), Patani (Ando, 6 ships), Kota Bharu (Takumi, 3 ships), and Uno Det (15A) in southern Thailand (Nakhon 02:30,
  Chumphon/Prachuap 08:00, Bandon). Guards Div crosses the Cambodian frontier at noon 8 Dec. Air: 3rd Air Div 460 aircraft; Navy
  1st Southern Expeditionary Fleet with 158 aircraft; 22nd Air Flotilla raids Singapore "at midnight 8th"; Repulse and PoW sunk
  10 Dec. Legend: **sunrise 08:38, sunset 19:54 Tokyo time about 8 Dec** (07:08/18:24 Malaya).
- **B:** Guards (5Gi under Col Iwaguro) cross the Muar 11:00 15 Jan; I/5Gi east from Muar 16 Jan; II/5Gi and Ito Bn at Bakri
  18-21 Jan; **III/4Gi blocks Parit Sulong bridge on the evening of 20 Jan**; I/5Gi holds the Pelandok [?] defile facing Yong Peng
  20-24 Jan; Indian 45th Bde annihilated at Parit Sulong 21-22 Jan; 4Gi main body south of Parit Sulong.
- **C:** dated route trace landing to Johore Bahru (8 Dec-31 Jan), with counts of demolitions met and a results box:
  1,100 km manoeuvred, 92 engagements (bn or larger), 250 road bridges repaired, 55 days; own losses 1,793 killed and 2,772
  wounded; about 8,000 POW; about five enemy brigades destroyed; captured about 13 aircraft, 330 guns, 550 MGs, 5,000 rifles,
  50 tanks and armoured cars, 3,600 motor vehicles, 800 locomotives and wagons. Watanabe Det moved about 650 km by sea.

## (b) What it adds for the campaign map (map/campaign)

- A daily front trace for the whole army, by date markers: frontier 10 Dec, Jitra 12, Alor Star 13, Kroh 15, Penang 1? Dec,
  Kuala Krai 19, Watanabe west of Ipoh 27, Ipoh 28, Kuantan 31 Dec, Slim 7 Jan, Selangor coast landing 9 Jan, KL 11, Malacca 14,
  Muar 16, Mersing 20, Kluang 25, Johore Bahru 31 Jan (positions.csv).
- **Demolition density by stretch** (Japanese count): Kroh road 6; Kuala Kangsar area 4; south of Ipoh (Kampar) 10; south of
  Slim 4; Jemaluang–Kluang [?] 12; coast road south of Batu Pahat 3. Cross-bars are drawn on the roads of Johore elsewhere.
- Sheet B is the only Japanese sketch so far of the Muar–Parit Sulong battle with dated Guards battalion positions.

## (c) Conflicts with stands.csv

- S27 Parit Sulong (start 21 Jan 07:30 Malaya): J has the block (III/4Gi) in place on the evening of 20 Jan, consistent.
- S28 Bukit Pelandok (19 Jan 13:30 - 23 Jan): J shows I/5Gi there 20-24 Jan. Minor; see STANDS_NOTES.md.
- Kuantan: C dates the capture 31 Dec; the Malaya-progress map (`map_malaya_progress`) says "completely occupied 3 Jan". S18 ends
  1 Jan 00:00 and S19 covers the airfield: no change proposed, note only.

## Units

Ids used: J_5DIV, J_42INF, J_56INF, J_IGD, J_MASAKI, J_11INF (Watanabe), J_5GDS, J_III_4GDS, J_4GDS, J_55INF (Koba), J_25ARMY,
C_45BDE. units.csv names J_5GDS "(Iwase)" and J_55INF "(Kiba)": the documents read 岩畔 (Iwaguro) and 木庭 (Koba); flag for the
user. Not in units.csv: Uno Det (15A), Ito Bn, Oka Bn [?], Yoshida Det [?], 22nd Air Flotilla (J_22AIRFLOT exists: used in text only).

## Coverage

All 17 PDF pages done: covers/targets fully; map annotations transcribed in full; base-map printed place names on Sheet C are not
listed individually (printed gazetteer, not annotation).
