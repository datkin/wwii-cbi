#!/usr/bin/env bash
# Full-corpus segmentation for the round-3 extraction (Malaya, 8 Dec 1941 - 15 Feb 1942).
# Run from the repository root: bash extract/full/make_seg.sh
# Output: extract/full/seg/ (git-ignored, like extract/pilot/seg/; rebuild with this script).
# The sources in cache/ are downloaded data, so seg.py runs with python3 -I.
# Sentence numbers are global per source file (seg.py segments the whole file, then selects), so they
# are the numbers the pilot gold cites; extract/test_full_seg.py checks this.
set -euo pipefail
OUT=extract/full/seg
mkdir -p "$OUT"
seg() { python3 -I extract/seg.py "$@"; }

K=cache/kirby/kirby_vol1_djvu.txt
seg djvu $K --src kirby1 --lines 11492-14180 --out $OUT/kirby1_c11   # XI Invasion of Siam and Malaya; XII First week of disaster
seg djvu $K --src kirby1 --lines 14630-16394 --out $OUT/kirby1_c14   # XIV Loss of northern Malaya; XV Reinforcements
seg djvu $K --src kirby1 --lines 16745-18033 --out $OUT/kirby1_c17   # XVII Loss of central Malaya
seg djvu $K --src kirby1 --lines 18492-21162 --out $OUT/kirby1_c19   # XIX Loss of northern Johore; XX Withdrawal to Singapore Island
seg djvu $K --src kirby1 --lines 21821-25743 --out $OUT/kirby1_c22   # XXII Prelude; XXIII Battle for Singapore Island; XXIV Surrender

seg djvu cache/prasad/prasad_sea_1941-42_djvu.txt --src prasad --lines 8948-22498 --out $OUT/prasad_c07   # chapters VII-XI

seg gazette cache/gazette/38215.pdf --src perc --first-page 1245 --sents 998-3741 --out $OUT/perc_p2    # Parts II-III, paras 119-592
seg gazette cache/gazette/38183.pdf --src bp --sents 846-1083 --out $OUT/bp_ops                        # sections XI-XII, start of hostilities to 27 Dec
# Gap fill (extract/runs/supp-despatch/, DESPATCH_GAPS_NOTES.md): Percival Part I and Part IV + appendices; Brooke-Popham sections I-X and 27 Dec onwards + appendices.
seg gazette cache/gazette/38215.pdf --src perc --first-page 1245 --sents 1-997 --out $OUT/perc_p1       # Part I, pp. 1245-1267, paras before 119
seg gazette cache/gazette/38215.pdf --src perc --first-page 1245 --sents 3742-4636 --out $OUT/perc_p4   # Part IV + appendices, pp. 1327-1346
seg gazette cache/gazette/38183.pdf --src bp --first-page 535 --sents 1-845 --out $OUT/bp_p1            # sections I-X, pp. 535-555
seg gazette cache/gazette/38183.pdf --src bp --first-page 535 --sents 1084-1721 --out $OUT/bp_p3         # to 27 Dec onward, conclusions, appendices A-M, pp. 561-576

W=cache/wigmore
seg pdf $W/ch07.pdf --src wig07 --sents 1-126,289-371 --out $OUT/wig07   # Malaya only (not Pearl Harbor, Philippines, Washington)
for c in 08 09; do seg pdf $W/ch$c.pdf --src wig$c --out $OUT/wig$c; done
seg pdf $W/ch10.pdf --src wig10 --sents 276-645 --out $OUT/wig10         # from "In Malaya, intensive air attacks..." (not Hong Kong, Borneo)
for c in 11 12 13 14 15 16; do seg pdf $W/ch$c.pdf --src wig$c --out $OUT/wig$c; done
seg pdf $W/ch17.pdf --src wig17 --sents 1-506 --out $OUT/wig17           # to the surrender and evacuation (not escapes, Philippines)

seg jm sources/text/JM-54 --src jm54 --pages 10-123 --out $OUT/jm54_all     # all chapters (not the charge-out form, title, contents)
seg jm sources/text/JM-107 --src jm107 --pages 8-69 --out $OUT/jm107_all    # chapters 1-7 (not front matter, index)

# Maltby's air despatch (LG 38216, pp. 1347-1415; supplementary source, extract/runs/supp-maltby/). Pages 1413-1414 (Appendix A) are
# full-width tables and page 1415 (Appendix C) a full-width list: read with pdftotext -layout, one sentence per row / line.
# Not segmented: foreword and abbreviations (1-84), Sumatra withdrawal (1946-1981), Java (1982-2602), reflections and postscript (2603-2739, 2747-2792, 2794-2836, 2884-3002), printer's imprint (3131-).
seg gazette cache/gazette/38216.pdf --src maltby --first-page 1347 --table-pages 1413-1414 --list-pages 1415 \
    --sents 85-1945,2740-2746,2793-2793,2837-2883,3003-3130 --out $OUT/maltby_p
