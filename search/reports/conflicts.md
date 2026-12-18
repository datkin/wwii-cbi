# Conflicts: same unit, same day, placed > 30 km apart by records from different sources

`python3 search/q.py conflicts --from 1941-12-08 --to 1942-02-15 --km 30 --sents` - 46 cross-source (unit, day) conflicts; the table lists them by distance (weighted by echelon), then fills to 50 with 4 same-source conflicts (marked `same-src`). Each side is a `pos` / `mv` (destination) / `eng` record dated that day, or (`sent:` ids) a stated-date sentence naming exactly one unit and one place; place accuracy <= 10 km, whole units only (sub-unit resolutions excluded). Many are legitimate (unit moved during the day, `mv` destination vs earlier `pos`) - the point is to find mis-dated records, wrong place-map entries and OCR-garbled days. `s` are the cited sentence ids; `ctx` them with `python3 search/q.py ctx <src> <n>`.

| date | unit | km | record A | record B |
|---|---|---|---|---|
| 1941-12-21 | C_5_2PJB (5/2nd Punjab) | 497.7 | per02:61 eng 'the Causeway' perc[1613] | pra03:161 pos 'the Chenderoh dam' prasad[3830, 3831] |
| 1942-01-08 | J_5DIV (5th Division (mechanized)) | 384.7 | jma02:229 mv 'SLIM' jm54[852] | wgm04:20 mv 'Singora' wig11[234] |
| 1942-02-14 | C_11DIV (11th Indian Division) | 352.9 | kir08:242 mv 'the gap' kirby1[7035, 7036] | wgm12:12 eng 'the Woodleigh Pumping Station' wig17[141, 142] |
| 1942-02-13 | J_18DIV (18th Division) | 350.8 | per06:96 eng 'the Pasir Panjang Ridge' perc[3494, 3495, 3496] | pra08:197 pos 'the Gap' prasad[6508, 6511] |
| 1942-01-23 | C_5NORF (5th Royal Norfolk Regiment) | 341.0 | kir05:198 eng 'Milestone 72' kirby1[5473, 5474] | pra05:444 mv 'Pontian Kechil' prasad[5220] |
| 1941-12-08 | C_RAF (Royal Air Force (Far East)) | 284.8 | bpo01:22 mv 'Kuantan' bp[867] | sent:prasad:2624 sent 'Kota Bharu' prasad[2624] |
| 1942-01-27 | C_2_18AIF (2/18th Battalion AIF) | 320.3 | kir06:21 mv 'Jemaluang' kirby1[5694, 5696] | pra06:123 eng 'Milestone 74' prasad[5453, 5454, 5455, 5458, 5459] |
| 1942-01-15 | C_11DIV (11th Indian Division) | 268.9 | pra05:167 pos 'Rengam' prasad[4849, 4850] | sent:kirby1:4340 sent 'Kuala Kubu Bharu' kirby1[4340] |
| 1941-12-28 | J_55INF (55th Infantry Regiment (Koba / JM-54 'Kiniwa' Detachment)) | 284.8 | supp-jm54/supp01:31 mv 'KOTA BHARU' jm54[883, 884] | sent:kirby1:4663 sent 'Kuantan' kirby1[4663] |
| 1942-01-22 | C_5NORF (5th Royal Norfolk Regiment) | 290.9 | pra05:438 eng 'Milestone 71' prasad[5217] | wgm06:99 eng 'the road to Ayer Hitam' wig13[243, 245] |
| 1942-01-22 | C_BRITBN (The British Battalion (1 Leicesters + 2 East Surreys)) | 290.9 | pra05:438 eng 'Milestone 71' prasad[5217] | wgm06:99 eng 'the road to Ayer Hitam' wig13[243, 245] |
| 1942-01-23 | C_BRITBN (The British Battalion (1 Leicesters + 2 East Surreys)) | 280.1 | kir05:199 mv 'Batu Pahat' kirby1[5475] | pra05:441 eng 'Milestone 72' prasad[5219] |
| 1942-01-08 | J_25ARMY (25th Army) | 216.7 | jmb02:127 pos 'Singora' jm107[493] | sent:jm54:641 sent 'Kota Bharu' jm54[641] |
| 1941-12-12 | C_8BDE (8th Indian Infantry Brigade) | 206.8 | kir02:160 eng 'the Machang position' kirby1[3879, 3883] | sent:wig09:6 sent 'Jitra' wig09[6] |
| 1941-12-08 | C_8BDE (8th Indian Infantry Brigade) | 203.1 | kir01:64 eng 'Kota Bharu' kirby1[3246, 3247] | pra01:115 mv 'the general fine Kedai Lalat—Sungei Raja Gali' prasad[2789, 2796] |
| 1941-12-09 | C_8BDE (8th Indian Infantry Brigade) | 202.8 | bpo01:45 pos 'Kota Bharu' bp[890] | kir01:172 mv 'Chondong' kirby1[3395, 3396] |
| 1942-01-10 | J_IGD (Imperial Guards (Konoye) Division) | 180.7 | kir04:195 pos 'Ipoh' kirby1[4950] | wgm04:27 mv 'near Port Swettenham' wig11[245] |
| 1942-01-14 | C_2_30AIF (2/30th Australian Battalion) | 201.3 | kir04:294 pos 'Gemas' kirby1[5181] | pra05:191 pos 'Milestone 62' prasad[4914] |
| 1942-01-22 | C_8BDE (8th Indian Infantry Brigade) | 176.2 | per04:53 pos 'Labis' perc[2512] | pra05:416 mv 'the river Bakok' prasad[5196] |
| 1941-12-12 | C_3_16PJB (3/16th Punjab) | 132.8 | kir01:116 pos 'the prepared defensive position on the Baling road three miles west of Kroh' kirby1[3341] | sent:prasad:3259 sent 'Patani' prasad[3259] |
| 1942-01-23 | C_8AUSDIV (8th Australian Division (A.I.F. Malaya)) | 110.5 | pra06:4 mv 'Singapore' prasad[5274] | sent:wig09:348 sent 'Jemaluang' wig09[348] |
| 1942-01-26 | C_2_18AIF (2/18th Battalion AIF) | 119.2 | kir06:19 eng 'the Nithsdale Estate' kirby1[5691, 5693, 5694, 5695] | wgm07:44 pos 'west of the road from Mersing, near a height known as Gibraltar Hill' wig13[459] |
| 1942-01-14 | C_28BDE (28th Indian Infantry Brigade) | 108.4 | per03:184 pos 'Pontian Kechil' perc[2222, 2226] | pra05:139 mv 'the Socfin Estate at Chaah near Labis' prasad[4833] |
| 1941-12-08 | C_11DIV (11th Indian Division) | 87.8 | sent:perc:1066 sent 'Kroh' perc[1066] | sent:prasad:2880 sent 'Jitra' prasad[2880] |
| 1942-01-31 | J_18DIV (18th Division) | 67.3 | jma03:44 mv 'the vicinity of KLUANG' jm54[1063] | kir07:56 pos 'the Sungei Skudai area' kirby1[6347] |
| 1941-12-21 | C_2ASH (2nd Argyll and Sutherland Highlanders) | 76.8 | per02:58 eng 'the Kota Tampan area' perc[1611] | pra03:168 mv 'Kati' prasad[3836, 3837] |
| 1942-01-24 | C_53BDE (53rd British Infantry Brigade) | 67.8 | kir05:212 mv 'Skudai' kirby1[5486] | pra05:422 mv 'Ayer Hitam' prasad[5200] |
| 1942-01-25 | C_8BDE (8th Indian Infantry Brigade) | 58.3 | per04:118 pos 'the Kluang area' perc[2593] | pra06:67 mv 'a rubber estate at Sayong Halt' prasad[5372, 5377] |
| 1942-01-21 | C_27AUSBDE (27th Australian Infantry Brigade) | 54.8 | kir05:142 pos 'the important road junction at Yong Peng' kirby1[5354] | wgm05:170 pos 'the junction at Yong Peng of the road from Muar' wig12[595] |
| 1942-01-03 | C_12BDE (12th Indian Infantry Brigade) | 52.9 | per03:63 mv 'the Trolak sector of the Slim position' perc[2055] | pra04:19 pos 'Ct. Jong area' prasad[4193, 4194] |
| 1941-12-16 | C_2ASH (2nd Argyll and Sutherland Highlanders) | 56.6 | kir02:212 mv 'Titi Karangan' kirby1[4068, 4069] | sent:prasad:3810 sent 'Grik' prasad[3810] |
| 1942-01-18 | J_IGD (Imperial Guards (Konoye) Division) | 48.1 | per03:272 pos 'the Muar area' perc[2443] | wgm06:94 eng 'Batu Pahat' wig13[241] |
| 1942-01-21 | C_22BDE (22nd Indian Infantry Brigade) | 51.2 | kir05:140 pos 'Labis' kirby1[5354] | per04:51 mv 'the Kluang area' perc[2511] |
| 1942-01-30 | C_8BDE (8th Indian Infantry Brigade) | 50.3 | kir06:127 mv 'Kulai' kirby1[5826] | pra06:287 mv 'Singapore' prasad[5704, 5707] |
| 1941-12-16 | C_11DIV (11th Indian Division) | 45.6 | kir02:158 pos 'the Muda River' kirby1[3878] | pra02:287 mv 'behind line of R. Krian' prasad[3607, 3609, 3614] |
| 1942-01-22 | J_5DIV (5th Division (mechanized)) | 42.7 | jma02:395 pos 'the northside of YONPEN (TN-?)' jm54[1009] | kir05:181 pos 'Labis' kirby1[5452, 5453] |
| 1942-01-03 | C_28BDE (28th Indian Infantry Brigade) | 45.6 | per03:65 mv 'the Slim River Village area' perc[2057] | pra04:17 pos 'Tapah area' prasad[4193] |
| 1941-12-09 | C_4_19HYD (4/19th Hyderabad) | 46.7 | kir01:171 pos 'Ketereh' kirby1[3395] | pra01:152 mv 'Kuala Krai' prasad[2842] |
| 1942-01-05 | C_15BDE (15th Indian Infantry Brigade) | 41.0 | kir04:26 mv 'Rawang' kirby1[4733] | sent:wig10:575 sent 'Tanjong Malim' wig10[575] |
| 1941-12-19 | C_2ASH (2nd Argyll and Sutherland Highlanders) | 42.7 | kir02:258 mv 'the Grik road' kirby1[4152] | wgm02:126 pos 'the road between Sumpitan and Lenggong' wig09[273] |
| 1941-12-22 | C_12BDE (12th Indian Infantry Brigade) | 37.8 | bpo01:151 mv 'South of Kuala Kangsar' bp[1067] | pra03:80 eng 'Kati' prasad[3752] |
| 1941-12-13 | C_11DIV (11th Indian Division) | 35.2 | kir02:115 pos 'the Sungei Kedah' kirby1[3827] | wgm02:57 mv 'Gurun' wig09[113, 117] |
| 1941-12-13 | C_5_14PJB (5/14th Punjab) | 40.2 | kir02:103 mv 'Betong' kirby1[3817, 3818] | pra03:112 eng 'the Grik road positions' prasad[3777] |
| 1941-12-23 | C_28BDE (28th Indian Infantry Brigade) | 35.7 | pra03:211 pos 'the area west of Batu Gajah' prasad[3969] | wgm02:147 pos 'Siputeh' wig09[299] |
| 1941-12-27 | C_28BDE (28th Indian Infantry Brigade) | 34.8 | pra03:247 eng 'Blanja front' prasad[4026] | wgm03:5 mv 'the right flank of Kampar' wig10[358] |
| 1941-12-17 | C_2ASH (2nd Argyll and Sutherland Highlanders) | 34.5 | kir02:218 eng 'Titi Karangan' kirby1[4072, 4073] | pra03:1 mv 'the Terap—K. Selama area' prasad[3674] |
| 1941-12-22 | C_5_2PJB (5/2nd Punjab) | 304.3 same-src | pra03:170 eng 'the Grik road' prasad[3839, 3840] | pra03:174 mv 'Salak North' prasad[3845] |
| 1941-12-14 | J_SPBASE11 (11th Special Base Force (Saigon) and Camranh Bay Base Force) | 216.7 same-src | jmb02:22 pos 'Singora' jm107[415] | jmb02:24 pos 'Kota Bharu' jm107[415] |
| 1941-12-09 | C_3_17DOG (3/17th Dogras) | 203.6 same-src | pra01:158 mv 'Chongdong' prasad[2846] | pra01:163 pos 'Peringat' prasad[2848, 2849] |
| 1941-12-08 | J_ESC1 (1st Escort Unit (3rd Destroyer Squadron: Sendai + 12th/19th/20th Destroyer Divs; R.Adm Hashimoto)) | 136.9 same-src | jmb01:233 eng 'the Kota Bharu area' jm107[261] | jmb01:239 mv 'the Patani area' jm107[267] |

Units with most conflicting days: C_8BDE 6, C_11DIV 5, C_28BDE 4, C_2ASH 4, J_5DIV 2, J_18DIV 2, C_5NORF 2, C_2_18AIF 2, C_BRITBN 2, J_IGD 2
