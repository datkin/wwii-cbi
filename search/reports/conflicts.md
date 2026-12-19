# Conflicts: same unit, same day, placed > 30 km apart by records from different sources

`python3 search/q.py conflicts --from 1941-12-08 --to 1942-02-15 --km 30 --sents` - 25 cross-source (unit, day) conflicts; the table lists them by distance (weighted by echelon), then fills to 50 with 14 same-source conflicts (marked `same-src`). Each side is a `pos` / `mv` (destination) / `eng` record dated that day, or (`sent:` ids) a stated-date sentence naming exactly one unit and one place; place accuracy <= 10 km, whole units only (sub-unit resolutions excluded). Many are legitimate (unit moved during the day, `mv` destination vs earlier `pos`) - the point is to find mis-dated records, wrong place-map entries and OCR-garbled days. `s` are the cited sentence ids; `ctx` them with `python3 search/q.py ctx <src> <n>`.

| date | unit | km | record A | record B |
|---|---|---|---|---|
| 1941-12-09 | C_FLTSQN (RAF/RAAF squadrons (numbered squadron named in text)) | 579.7 | bpo01:37 mv 'Butterworth' bp[881] | supp-maltby/mal02:53 mv 'Tengah' maltby[912] |
| 1941-12-08 | C_FLTSQN (RAF/RAAF squadrons (numbered squadron named in text)) | 410.8 | bpo01:10 mv 'Patani' bp[861] | supp-maltby/mal02:15 mv 'Kuantan' maltby[848] |
| 1941-12-08 | C_RAF (Royal Air Force (Far East)) | 284.8 | bpo01:22 mv 'Kuantan' bp[867] | sent:prasad:2624 sent 'Kota Bharu' prasad[2624] |
| 1942-01-15 | C_11DIV (11th Indian Division) | 268.9 | pra05:167 pos 'Rengam' prasad[4849, 4850] | sent:kirby1:4340 sent 'Kuala Kubu Bharu' kirby1[4340] |
| 1941-12-28 | J_55INF (55th Infantry Regiment (Kiba [木庭] Detachment; JM-54 'KIBA'/'Kiniwa'; Prasad 'Koba')) | 284.8 | supp-jm54/supp01:31 mv 'KOTA BHARU' jm54[883, 884] | sent:kirby1:4663 sent 'Kuantan' kirby1[4663] |
| 1941-12-12 | C_8BDE (8th Indian Infantry Brigade) | 206.8 | kir02:160 eng 'the Machang position' kirby1[3879, 3883] | sent:wig09:6 sent 'Jitra' wig09[6] |
| 1941-12-12 | C_3_16PJB (3/16th Punjab) | 132.8 | kir01:116 pos 'the prepared defensive position on the Baling road three miles west of Kroh' kirby1[3341] | sent:prasad:3259 sent 'Patani' prasad[3259] |
| 1942-01-14 | C_28BDE (28th Indian Infantry Brigade) | 108.4 | per03:184 pos 'Pontian Kechil' perc[2222, 2226] | pra05:139 mv 'the Socfin Estate at Chaah near Labis' prasad[4833] |
| 1941-12-13 | C_FLTSQN (RAF/RAAF squadrons (numbered squadron named in text)) | 119.5 | kir02:174 pos 'Butterworth airfield' kirby1[3902] | supp-maltby/mal02:115 mv 'Ipoh' maltby[1064] |
| 1941-12-08 | C_11DIV (11th Indian Division) | 87.8 | sent:perc:1066 sent 'Kroh' perc[1066] | sent:prasad:2880 sent 'Jitra' prasad[2880] |
| 1942-01-31 | J_18DIV (18th Division) | 67.3 | jma03:44 mv 'the vicinity of KLUANG' jm54[1063] | kir07:56 pos 'the Sungei Skudai area' kirby1[6347] |
| 1942-01-24 | C_53BDE (53rd British Infantry Brigade) | 67.8 | kir05:212 mv 'Skudai' kirby1[5486] | pra05:422 mv 'Ayer Hitam' prasad[5200] |
| 1942-01-23 | C_5NORF (5th Royal Norfolk Regiment) | 62.7 | kir05:205 mv 'Pontian Kechil' kirby1[5482] | per04:84 mv 'Batu Pahat' perc[2559] |
| 1942-01-03 | C_12BDE (12th Indian Infantry Brigade) | 52.9 | per03:63 mv 'the Trolak sector of the Slim position' perc[2055] | pra04:19 pos 'Ct. Jong area' prasad[4193, 4194] |
| 1941-12-16 | C_2ASH (2nd Argyll and Sutherland Highlanders) | 56.6 | kir02:212 mv 'Titi Karangan' kirby1[4068, 4069] | sent:prasad:3810 sent 'Grik' prasad[3810] |
| 1942-01-21 | C_22BDE (22nd Indian Infantry Brigade) | 51.2 | kir05:140 pos 'Labis' kirby1[5354] | per04:51 mv 'the Kluang area' perc[2511] |
| 1942-01-30 | C_8BDE (8th Indian Infantry Brigade) | 50.3 | kir06:127 mv 'Kulai' kirby1[5826] | pra06:287 mv 'Singapore' prasad[5704, 5707] |
| 1941-12-16 | C_11DIV (11th Indian Division) | 45.6 | kir02:158 pos 'the Muda River' kirby1[3878] | pra02:287 mv 'behind line of R. Krian' prasad[3607, 3609, 3614] |
| 1942-01-22 | J_5DIV (5th Division (mechanized)) | 42.7 | jma02:395 pos 'the northside of YONPEN (TN-?)' jm54[1009] | kir05:181 pos 'Labis' kirby1[5452, 5453] |
| 1942-01-03 | C_28BDE (28th Indian Infantry Brigade) | 45.2 | per03:65 mv 'the Slim River Village area' perc[2057] | pra04:17 pos 'Tapah area' prasad[4193] |
| 1942-01-05 | C_15BDE (15th Indian Infantry Brigade) | 41.0 | kir04:26 mv 'Rawang' kirby1[4733] | sent:wig10:575 sent 'Tanjong Malim' wig10[575] |
| 1941-12-13 | C_11DIV (11th Indian Division) | 35.2 | kir02:115 pos 'the Sungei Kedah' kirby1[3827] | wgm02:57 mv 'Gurun' wig09[113, 117] |
| 1941-12-27 | C_28BDE (28th Indian Infantry Brigade) | 34.8 | pra03:247 eng 'Blanja front' prasad[4026] | wgm03:5 mv 'the right flank of Kampar' wig10[358] |
| 1941-12-19 | C_INDCOY (1st Independent Company) | 42.7 | kir02:264 mv 'Lenggong' kirby1[4154, 4155] | sent:perc:1607 sent 'Grik' perc[1607] |
| 1941-12-17 | C_2ASH (2nd Argyll and Sutherland Highlanders) | 34.5 | kir02:218 eng 'Titi Karangan' kirby1[4072, 4073] | pra03:1 mv 'the Terap—K. Selama area' prasad[3674] |
| 1941-12-10 | C_FLTSQN (RAF/RAAF squadrons (numbered squadron named in text)) | 525.3 same-src | supp-maltby/mal02:89 mv 'Taiping' maltby[997, 998] | supp-maltby/mal02:92 mv 'Singapore' maltby[999] |
| 1941-12-08 | J_25ARMY (25th Army) | 216.7 same-src | jma02:51 pos 'SINGORA' jm54[671] | sent:jm54:641 sent 'Kota Bharu' jm54[641] |
| 1941-12-08 | C_RAAF (Royal Australian Air Force) | 222.8 same-src | supp-maltby/mal02:6 eng 'Kota Bahru' maltby[833, 835, 836] | supp-maltby/mal02:32 mv 'Butterworth' maltby[869] |
| 1941-12-14 | J_SPBASE11 (11th Special Base Force (Saigon) and Camranh Bay Base Force) | 216.7 same-src | jmb02:22 pos 'Singora' jm107[415] | jmb02:24 pos 'Kota Bharu' jm107[415] |
| 1941-12-08 | J_ESC1 (1st Escort Unit (3rd Destroyer Squadron: Sendai + 12th/19th/20th Destroyer Divs; R.Adm Hashimoto)) | 136.9 same-src | jmb01:233 eng 'the Kota Bharu area' jm107[261] | jmb01:239 mv 'the Patani area' jm107[267] |
| 1942-01-16 | J_25ARMY (25th Army) | 76.6 same-src | jmb02:217 pos 'Segamat' jm107[587] | jmb02:218 pos 'Batu Pahat' jm107[587] |
| 1942-01-10 | C_3_16PJB (3/16th Punjab) | 65.4 same-src | pra05:46 pos 'Kuang road junction' prasad[4744] | pra05:48 mv 'Labu' prasad[4745] |
| 1942-01-08 | C_8BDE (8th Indian Infantry Brigade) | 54.9 same-src | pra04:342 pos 'the crossings over the Pahang at Jerantut' prasad[4658] | pra04:343 pos 'the crossings over the Pahang at Temerloh' prasad[4658] |
| 1942-01-16 | J_IGD (Imperial Guards (Konoye) Division) | 51.0 same-src | jma02:357 eng 'the vicinity of MUAR and MACHI (TN-?)' jm54[977] | jma02:358 mv 'a point southeast of BATU PAHAT' jm54[978] |
| 1942-01-20 | C_MUARFORCE (Muar Force) | 54.8 same-src | pra05:321 mv 'Yong Peng' prasad[5066] | sent:prasad:5066 sent 'Muar' prasad[5066] |
| 1941-12-17 | C_5_2PJB (5/2nd Punjab) | 46.7 same-src | pra02:333 mv 'Merbau Pulas' prasad[3661] | pra03:5 pos 'the crossings over the S$. Krian in the Mahang area' prasad[3676, 3677] |
| 1942-01-04 | C_15BDE (15th Indian Infantry Brigade) | 41.5 same-src | wgm03:52 pos 'Sungkai' wig10[460] | wgm03:97 mv 'the main Tanjong Malim position' wig10[557] |
| 1942-02-13 | C_SINGFORT (Singapore Fortress (renamed Southern Area, Jan-Feb 1942)) | 41.4 same-src | per06:109 pos 'Pulau Bukum' perc[3507] | per06:112 pos 'the Pengerang Area' perc[3507] |
| 1941-12-22 | C_5_2PJB (5/2nd Punjab) | 41.8 same-src | pra03:170 eng 'the Grik road' prasad[3839, 3840] | pra03:174 mv 'Salak North' prasad[3845] |

Units with most conflicting days: C_11DIV 4, C_FLTSQN 3, C_28BDE 3, C_8BDE 2, C_2ASH 2, C_RAF 1, J_55INF 1, C_3_16PJB 1, J_18DIV 1, C_53BDE 1
