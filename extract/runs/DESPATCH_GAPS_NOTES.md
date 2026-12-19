# Despatch gap fill (Percival LG 38215, Brooke-Popham LG 38183) — notes

Run dir `extract/runs/supp-despatch/` (10 files), schema v0.3, added to `units/landed_supp.txt` as `supp-despatch/*.jsonl`. Not committed. `check.py`: 526 records, 0 errors, 153 warnings (almost all "name not verbatim in cited sentences": summary place names, OCR-garbled table cells, unit names read from page layout). `extract/test_full_seg.py` passes (2019 pilot ids identical).

## Segments (new lines in `extract/full/make_seg.sh`; the uploaded PDFs are byte-identical to `cache/gazette/`)
| seg | source pages | sentences | words |
|---|---|---|---|
| perc_p1 | Percival Part I, pp. 1245-1267 | s1-997 | 22.7k |
| perc_p4 | Part IV + Appendices A-K + index, pp. 1327-1346 | s3742-4636 | 17.4k |
| bp_p1 | Brooke-Popham sections I-X, pp. 535-555 | s1-845 | 21.3k |
| bp_p3 | sections XIII-XV, to 27 Dec, Appendices A-M, pp. 561-576 | s1084-1721 | 10.3k |
`perc_p2`/`bp_ops` untouched. bp_p1/bp_p3 use `--first-page 535` (printed pages); `bp_ops` has no first-page (pdf-page numbering) — page labels differ between the two, sentence ids are unaffected. No `--table-pages` used (it would renumber sentences after the table page); full-width tables were read with `pdftotext -layout` and recorded with `c:"m"` / `c:"l"`.

## Counts
percp1_01-03 (193), percp4_01-03 (179), bpp1_01-02 (81), bpp3_01-02 (73) = 526.
By type: x 233, oob 127, ord 57, pos 43, mv 26, ud 25, cmd 10, dem 4, air 1. perc: x 121, oob 127, ord 52, pos 39, mv 18, ud 9, cmd 4, dem 2. bp: x 112, ud 16, mv 8, cmd 6, ord 5, pos 4, dem 2, air 1.
Dates before 1941-09 or month-only dates cannot go in `d` (check.py allows 1941-09..1942-03 full days), so they are in `note`/`txt` (e.g. "date 1941-05"). Many pre-war x records therefore carry no `d`.

## Supply and strength figures found
| item | quantity | date | source id |
|---|---|---|---|
| Reserve scale ("Period before Relief") | 180 days (raised from 70 in 1939) | 1939-41 | perc s225, s649 |
| Reserve split | 180 d for Singapore and Penang garrisons; 60 d for northern troops held in Singapore; 60 d north of Perak R., 90 d Kelantan, 60 d Kuantan; balance at Kuala Lumpur, Ipoh, Jerantut | 1941 | perc s659-662 |
| Food reserves | about 180 days all types (civil minimum 180); BP: six months laid down; ~50,000 t rice stored as far north as Alor Star | 8 Dec | perc s678, s689; bp s530, s536 |
| Rice | imports 2 t per 1 t grown; consumption ~900,000 t/yr | 1941 | perc s684-686 |
| Heavy AA, Singapore | 60 guns of 104 authorised (2x4.5 in., 38x3.7 in., 20x3 in.) | 8 Dec | perc s413-414 |
| AA Malaya (approved/held) | heavy 176/70; light 100 (+144 field force)/78; 3-in. naval 24 (column reading uncertain, c:l) | 7 Dec | bp s1497-1498, s1518 |
| 25-pdr / LAA ammunition | "shortages" (no quantity); 25-pdrs issued only from Nov 1941 | 8 Dec | perc s668, s672 |
| Petrol | large reserves, Army in 60-gal drums, RAF main reserve underground tanks at Woodlands; RAF dump at Kluang aerodrome to be destroyed | 8 Dec / 23 Jan | perc s673-676, s4411 |
| Small-arms ammo | authorised 150 million rounds; forecast 57 million short on 1 Jan 1942; Australia 3 -> 8 million/month | Nov 1941 | bp s774-776 |
| Ordnance stores reserves; AA ammo | 90 days instead of 180; serious AA ammo deficiency | Dec 1940 | bp s487 |
| Tanks/armoured cars | no tanks; 84 Marmon-Herrington shipped by 24 Nov; 40 light tanks offered 14 Aug, withdrawn 13 Nov | 1941 | bp s766, s757-762 |
| Army strength | regulars 76,343 (Br 19,391, Aus 15,279, Ind 37,191, Asiatic 4,482), volunteers 10,552 (Br 2,430, Ind 727, Asiatic 7,395); 6 Br, 18 Ind, 6 Aus bns + 10 Vol, 1 JMF, 5 ISF | 7 Dec | bp s1488-1511 |
| Requirement v actual | Percival asked 48 bns; had 32 (BP: short 17 bns, 4 LAA regts, 2 tank regts) | Aug/Dec 1941 | perc s495, s991; bp s752 |
| Aircraft | 141 serviceable (Percival); Appendix K: 158 (7 Dec), 108 (12), 133 (17), 126 (19), 109 (22), 127 (24 Dec); reserves 88; need 336 I.E. | Dec 1941 | perc s949-957; bp s1667-1700, s1648 |
| Japanese air | 74 aircraft Indo-China end Oct -> 245 end Nov; 124 Thailand + 280 Indo-China on 11 Dec; ~300 v Malaya | 1941 | bp s798; perc s3808-3809 |
| Rail/transport | Kelantan single railway only; railhead Krai holds Kelantan reserves; superfluous forward M.T. | 1941 | bp s108; perc s372, s3955 |
| Shipping/convoys | 2-3 month voyages from UK; reinforcement convoys absorbed fighters from last week Dec | 1941 | perc s165; bp s1291 |
| Labour | Labour Companies not raised; Director of Labour early Jan; compulsion 20 Jan | 1941-42 | perc s162-164, s4140-4143 |

## 8 Dec dispositions found
- Percival s531-577 (end-May state at s261-296): 3 Indian Corps (9 Div two brigade groups East Coast; 11 Div; Penang; L of C; FMSVF; Corps Troops), Johore/Malacca (AIF two brigade groups + Johore forces), Singapore Fortress, AA Defences (4 heavy AA regts, 1 LAA less one battery, 1 S/L), Command Reserve (12 Ind Bde Gp), Kuching/Miri/Christmas Is. Full order of battle (Appendix B, "H" in OCR, p.1340): 93 `oob` records (percp4_02), read from page layout.
- Local layout: Kelantan force east of the river, bulk at Kota Bharu and Gong Kedah, reserves Chondong/Peringat, railhead Krai (s367-372); Kuantan (one bn on beaches, one on river/aerodrome); Mersing/Endau/Jemaluang; Jitra line; The Ledge.
- Plans: Operation MATADOR (limits, 24 h start needed, 5 Dec authority; BP decision not to order it on 6 and 7 Dec evening); beach-first order; denial schemes.
- BP Appendix J: 15 squadron-at-airfield `ud` records for 7 Dec (Alor Star, Sungei Patani, Kota Bharu, Gong Kedah, Kuantan, Tengah, Kallang, Sembawang, Seletar), Appendix C ships.

## Skipped (not extracted)
Percival Part I: topography and climate (s1-66), form of government and higher organisation (s67-124), political/Chinese/Malay/Indian/European community descriptions (s750-800), recreation, press and censorship, welfare, furlough, married families, Red Cross, NAAFI (s710-745, s870-888), most training narrative. Percival Part IV: criticism, strategy and tactics essays, morale, local forces, higher command and conclusions (assessments), App. A deductions (1937 appreciation), App. H public announcement, indexes (s4524-4636). BP: Burma and Hong Kong sections (s143-313, s1084-1166), China/Siam/Indo-China diplomacy (s598-648), conferences A.D.A./A.D.B. (covered by Maltby), press, civil-service relations, Appendices A-B (directive and instructions), G-H (Burma and Hong Kong orders of battle), M (order of the day). Appendix D (Nov 1940 army strength) only briefly.

## Problems
- Tables on Percival p.1340 (order of battle) and BP pp.570-575 (Appendices E, F, J, K) are scrambled in the text layer; values were read from `pdftotext -layout` and cited to the nearest scrambled sentence (many ids approximate; unit names often "not verbatim"). Appendix F AA columns (holdings/en route/not shipped) are ambiguous.
- Percival's ships table (s912-921) is OCR-jumbled; counts are c:m.
- Percival s957 prints 566 aircraft (Maltby/BP print 582/566 variously; BP s652-653 says 566 was the appreciation figure, 582 the conference figure).
- Percival "ii/n Indian Division" OCR variants copied as printed.
- Almost no quantities for 25-pdr ammunition or petrol were stated in either despatch; only qualitative statements.
- Pre-September 1941 dates are in notes, not `d`, so the timeline builder will not see them.
- `bp_p1` pages in chunk headers are printed pages (535+) while `bp_ops` uses 1-42.
