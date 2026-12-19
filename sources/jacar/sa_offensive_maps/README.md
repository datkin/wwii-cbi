# sa_offensive_maps: 陸軍南方進攻作戦要図 (War Ministry, Dec 1941 - Mar 1942) - PARTIAL

## What it is
- Cover (C14060143500, frame 1012): 陸軍南方進攻作戦要図 昭和一六、一二、八～一七、三、[一?] 陸軍省 - "Army southern
  offensive operation maps, 8 Dec 1941 - [1?] Mar 1942", War Ministry. Frame 1013 is an all-black board.
- C14060143600 (52 pp, frames 1014-1054): twelve printed sheets (陸軍省印刷, Dec 1941 - Feb/Mar 1942), each
  photographed in 2 or 4 parts behind a JACAR split-photography target page (targets carry no frame). Frames per sheet
  are printed on the sheet's first part. Series: Nansei zenpan 008 (南西 全般).
- Sheets: A 陸軍作戰要領圖 8-24 Dec (pp.2-5); B 附圖第一 Philippines/Guam (pp.7-8); C 附圖第二 香港島經過要圖 (p.9);
  D 第一圖 南方作戰一般要圖 23 Dec - 14 Jan (pp.11-14); E 第二圖 比島方面 24 Dec - 14 Jan (pp.16-19);
  **F 第三圖 馬來方面作戰經過要圖 23 Dec - 15 Jan, 1:2M (pp.21-24)**; G 第三圖 南方作戰一般要圖 15 Jan - Feb (pp.26-29);
  p.30 fragment; H 南方作戰一般要圖 15 Feb - 10 Mar with Burma inset (pp.32-35); I Bataan / Corregidor / Burma (pp.37-40);
  p.41 fragment; J 南方作戰一般要圖 as at Mar 1942 (pp.43-46); **K 第一圖 シンガポール要塞防備要圖 1:100k (pp.48-49)**;
  **L 第二圖 シンガポール要塞攻略經過要圖 1:100k (pp.51-52)**. These look like the map annexes of a War Ministry
  public/semi-public campaign summary (numbered 第一圖-第三圖 and 附圖, some marked 極秘 禁發表).

## Files
page_map.csv (all 54 pages), transcript.md (sheets F and L in full; K partly; others title level), positions.csv
(25 rows: 14 J rows sheet F, 8 J rows sheet L, 3 C rows sheet K).

## Legibility and conventions
Printed, good. Pencil notes (sheets B, D, J, L) are faint; the one on sheet L reads 十五日午后七時五十分 [rest illeg].
Uncertain: Lumut date 十二月三十[一?]日; Kuantan 十二月[三]十一日; Batu Pahat 一月十六日; W-crossing time 零時[四?]十分;
cover end date 一七、三、[一?]. Times as printed = Tokyo time; Malaya = Tokyo - 1:30. No unit names on any sheet read:
unit_id left blank. Likely ids (not entered): W crossing 9 Feb = J_5DIV + J_18DIV; Causeway crossing and Ubin = J_IGD.

## (a) Summary (Malaya/Singapore sheets)
- Sheet F gives the official dated trace 23 Dec - 15 Jan: Perak R. 26 Dec, Ipoh 28 Dec, Kampar 30 Dec - 2 Jan,
  Lumut seaborne move ~31 Dec to Utan Melintang/Telok Anson, Slim 7 Jan, Kuala Lumpur 11 Jan, Malacca/Muar 15 Jan
  (Muar night 15th), Batu Pahat landing 16 Jan [?]; E coast Kota Bharu moving 23 Dec, Kuantan 31 Dec [?], Endau/Mersing
  15 Jan.
- Sheet L gives the Singapore crossing timings: Ubin landing night 7 Feb; W crossing 9 Feb 00:[4?]0 Tokyo (8 Feb
  23:[1?]0 Malaya); Tengah 9 Feb 19:00 (17:30); Causeway crossing 9 Feb 22:45 (21:15); Bukit Timah taken evening 10 Feb;
  advanced early 11 Feb and surrender demanded; pencil 15th 19:50 (18:20).
- Sheet K is a 1:100k fortress-defence map (Feb 1942) on the same base, evidently drawn from the Oct 1941 target map
  (map_sg_dispositions) but now noting positions and obstacles "in the water and on land" and lights along the whole
  Johore-facing coast, and perimeter arcs round Bukit Timah, Mandai and the reservoirs.

## (b) For the campaign map / stands
- Sheet F dates can check stands.csv timings (Kampar, Slim, KL, Muar); sheet L the 8-11 Feb Singapore stands. No
  STANDS_NOTES.md written yet: comparison with stands.csv not done (budget). Note for the coordinator: the Causeway
  crossing time 9 Feb 22:45 Tokyo = 21:15 Malaya (Guards at Kranji/Woodlands, night 9/10 Feb).

## Coverage
Full: cover pages, all targets, sheet F (pp.21-24), sheet L (pp.51-52). Partly: sheet K (pp.48-49; W half notes and
boxed labels read at overview resolution; E-half small labels not read). Title level only: sheets A-E, G-J and
fragments pp.30, 41.

## Progress (for continuation)
- Last done: C14060143600 p.52 (frame 1054). Page_map covers all 54 pages.
- Remaining, in priority order: (1) sheet K pp.48-49 small labels (render 200 dpi, crop 1000-px regions);
  (2) Malaya portions of the general maps: sheet A pp.4-5 (8-24 Dec: Singora/Patani/Kota Bharu landings, Jitra),
  sheet D pp.11-14, sheet G pp.26-29 (Malaya 15 Jan - Feb), sheet H pp.32-35 (Singapore/Sumatra) - transcribe all
  dated annotations and add positions rows; (3) other-theatre sheets B, C, E, I, J and the pencil notes (sheets B p.7,
  D p.12, J pp.44-45); (4) STANDS_NOTES.md comparing sheet F/L dates with stands.csv (Tokyo vs Malaya time).
- Rendering: pages are A4 at 200 dpi = 2340x3309 (portrait parts) - a 2x2 montage at 620 px per part is enough to
  find labels; read labels from 900-1400 px crops of the 200-dpi render. Text is printed and clean, so zoom sparingly.
