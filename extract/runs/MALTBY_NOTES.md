# Maltby air despatch (LG 38216, pp. 1347-1416) — extraction notes

Run dir: `extract/runs/supp-maltby/` (`mal01`-`mal05.jsonl`), source id `maltby`, schema v0.3. Added to `units/landed_supp.txt` as `supp-maltby/*.jsonl`. Not committed.

## Counts
644 records, `check.py` 0 errors, ~176 warnings in total (mal01 34, mal02 43, mal03 71, mal04 22, mal05 6).
By type: x 240, air 94, pos 67, ud 62, mv 56, ord 52, eq 29, oob 16, cmd 14, dem 7, eng 6, loss 1.
Warnings are mostly names not verbatim in the cited sentences (summary unit names, "Kota Bahru" vs printed "Kota Bharu", OCR-garbled "No. i" / "No 36(TB)") and a few dq oddities; reviewed, left.

## OCR quality
Moderate. Text layer is usable. Typical errors: "i" for 1, "gth"/"loth"/"I3th"/"zqth" for dates, "STH December" for 8th, merged words, stray dots and quotes. Names were copied as printed. Page 70 is a blank imprint page.

## Segmentation
`extract/full/seg/maltby_p.*` (36 chunks, 2044 sentences). Built via new line in `extract/full/make_seg.sh`. `seg.py` was extended with opt-in `--table-pages` / `--list-pages`, which read pp. 1413-1415 with `pdftotext -layout` (one sentence per row; " // " joins lines, " | " joins cells). The default behaviour is unchanged; `test_full_seg.py` passes (2019 pilot sentence ids identical).
Inline tables inside the two-column text stayed scrambled (24 Dec order of battle, s1147-1191; 30 Jan Sumatra bomber strengths, s1780-1815). I read those from `pdftotext -layout` and recorded them with `c:"m"`.

## Covered
Sections I (pre-war air dispositions), II (Malaya 8 Dec-15 Feb), III (Sumatra, to s1945, light), the Incidents paragraphs (s2837-2883), s2740-2746 and s2793 (Japanese strength), Appendices A (station table, radar table) and C (R.A.F. order of battle 22 Nov 1941).
## Skipped
Foreword and abbreviations (s1-84); Hong Kong/Borneo/Burma/Indian Ocean material (s256-334, only the No. 60/67 squadron moves and Sumatra reconnaissance taken); Sumatra withdrawal (s1946-1981); Section IV Java (s1982-2602); Section V reflections (s2603-2836, except the above); postscript and commendations (s2884-3002); imprint (s3131+).

## Airfields with dates (all 1941-42)
- 8 Dec: Kota Bahru evacuated (denial scheme); Sungei Patani abandoned; raids on Gong Kedah, Machang, Penang, Butterworth.
- 9 Dec: Alor Star evacuated by No. 62 (early); Kuantan evacuated after noon raid, then refuelling A.L.G. only.
- 10 Dec: Butterworth evacuated.
- 20 Dec: enemy using NW aerodromes. 23 Dec: fighters withdrawn to Singapore; Norgroup disbanded.
- 31 Dec: Gong Kedah occupied by the enemy. 4 Jan: Ipoh occupied. 9 Jan: Kuantan occupied.
- 25 Jan: Kahang, Kluang, Batu Pahat demolished. 30 Jan: Singapore landing strips blown.
- 4-5 Feb: Seletar, Sembawang, Tengah under shell fire. 10 Feb: last aircraft left Singapore (Kallang the last airfield).
- Appendix A has 8 Dec state of 27 airfields (runway lengths, squadrons accommodated, A.A. guns, troops, bomb stocks) as `x` with `pl`; radar sites as `x` kind intel; Appendix C gives 15 squadrons with serviceable aircraft at 22 Nov 1941 as `ud`.

## Problems
- Appendix A rows are interleaved within a row (two-line cells); readable but approximate, `c:"m"`.
- Percival's note at s1046-1053 was not extracted as an assessment.
- Sumatra material is only lightly covered; do not use for Sumatra air-war statistics.
- Several Sumatra and Singapore aircraft counts are approximate (`b:approx`).

## Coverage of existing despatches (not re-extracted)
- Percival LG 38215 (pp. 1245-1346; 4636 sentences). `perc_p2` covers s998-3741, pp. 1267-1327 (Parts II-III, paras 119-592), with no page gaps inside. NOT covered: Part I (s1-997, pp. 1245-1267, ~22.7k words: topography, defence plan, intelligence, administration, civil defence, air and naval situation) and Part IV + appendices A, C-K + indexes (s3742-4636, pp. 1327-1346, ~17.4k words: comparison of forces, strategy, tactics, morale, conclusions, Appendix C Malaya Command order of 23 Dec, Appendix K Op. Instruction 40). Section XX and Appendices B/H are OCR-garbled headings that the segmenter does not show.
- Brooke-Popham LG 38183 (pp. 535-576; 1721 sentences). `bp_ops` covers s846-1083, pp. 555-561 (sections XI-XII). NOT covered: s1-845 (pp. 535-555, sections I-X, ~21.3k words) and s1084-1721 (pp. 561-576, ~10.3k words: post-27 Dec, conclusions, Appendices A-M including the directive to C-in-C Far East s1374, instructions to general officers s1402).
