# 南方軍戦闘序列及軍隊区分 — Southern Army order of battle and troop assignment, 16 Nov 1941 (sa_oob_1941nov)

- **Title:** 南方軍戦闘序列及び軍隊区分 (石井資料第4号). **Issuer:** Imperial GHQ Army Dept (大本営陸軍部); copy held by the Defence Agency war history office. **Date:** Showa 16.11.16 (16 Nov 1941; read on cover, jacar:C14060008800@432).
- **Archive refs:** C14060008800 – C14060010100 (14 PDFs, 159 pp), frames 0432 – ~0590.
- **Status:** PAGE MAP ONLY (prioritised cut 2026-12-19); not transcribed. Only the cover was read; everything else is thumbnail-level.

## Structure (thumbnail-level)
Cover and masked frames (items 1–9); typeset OOB table pages (about items 10–129), with section-head text leaves marked by black corner tabs at roughly items 31–32, 35–36, 45–46, 65–66, 93, 105 (each section presumably one army/air army/formation group); wide folded charts with split-photography slips (items 132–159, A3 fold-outs, probably troop assignment/transport tables) and a small table (item 146). No contents page was identified; the headings must be read at higher resolution.

## Relevance
Basis OOB for the Southern Army at the start of operations, including 25th Army (Malaya), 15th Army, Southern Army air, and attached units; the gap to fill is canonical unit IDs for the Japanese side of the OOB build (punch list item 6) and the 25th Army assignment of troops.

## Suggested ranges for a later run
1. Items 8–12 (frames ~439–443): title/notes and first OOB tables; identify the section list.
2. The section covering 25th Army (find via section-head leaves, items 31–66) and the fold-out charts, items 132–159.

## Progress (2026-12-19, low-hanging-fruit pass)
- Read frames 0439-0443 (cover note: the 14th/15th/16th/25th Army OOBs and Southern Army air are separate volumes 別冊第一-第五;
  25th Army = **別冊第四 = C14060009300, frames 0476-0495**) and the section-head leaves of every later PDF (contact sheet).
- Transcribed 別冊第四 frames 0476-0494 in full → `oob_25army.csv` (128 rows: main OOB 0478-0481; 附表一 3rd Tank Gp 0482;
  附表二 17th Field Air Defence 0484; 附表三 2nd Railway Unit 0485-0486; 附表四 25th Army Signals 0487; 附表五 L of C 0488-0491
  with its sub-tables 5th Field Transport 0492-0493 and 15th Field Duty Unit 0494). Brackets = mobilising authority (note at 0477).
- `proposals_oob.md`: mapping to units.csv ids and proposed new ids (applied 2026-12-19; `oob_25army.csv` column `unit_id` links each row to its units.csv id).
- Not read: 0483 (near-blank), 0495 (struck-through table, replaced by the pencil on 0489); 別冊第五 Southern Army air
  (C14060009400, 0496-) and 別紙 attachments 0515-0560 (units transferred into the 25th Army OOB later; 0542 and 0553 name
  25th Army) — next targets for air units and post-Nov changes.
