# Commonwealth defensive stands, Malaya and Singapore 1941-42 (calibration table, v0.38)

`stands.csv`: 56 stands, one row per position held, from Kota Bharu (8 Dec) to the Singapore perimeter (15 Feb).
`analyse.py` prints the tables below (`python3 analysis/stands/analyse.py`). Built 2026-12-19; same day, v0.1 applied the JACAR
25th Army battle summaries and the 11 Inf 3rd Coy diary (`CHANGELOG_jacar.md`: 103 field changes, 1 new stand, 18 conflicts); v0.2 applied the 2/1 GR (Bellers) and 2/12 FF (Condon)
unit histories (`CHANGELOG_uk_ind.md`: 65 field changes in 16 stands, 3 new stands S50-S52); v0.3 applied the 2/29 Bn AIF war diary
(`CHANGELOG_awm52_2-29.md`: 54 field changes in 10 stands, no new stands; Jan-Feb part written from memory, see there); v0.4 applied the 2/30 Bn AIF
war diary (`CHANGELOG_awm52_2-30.md`: 39 field changes in 7 stands, 1 new stand S53 Mandai Rd 11 Feb); v0.5 applied the 2/19 Bn AIF war diary
(`CHANGELOG_awm52_2-19.md`: 32 field changes in 6 stands, no new stands, no time changed; C.2118 written up after 13 Feb, I.O. summaries a day late for 18-23 Jan); v0.6 applied the 2/18 Bn AIF war diary (`CHANGELOG_awm52_2-18.md`: 39 field changes in 7 stands,
no new stands; S31 start 00:00 → 00:15 and S41 end 20:00 → 23:00 from Varley's reconstruction, whose times 'cannot be guaranteed'); v0.7 applied the 2/26 Bn AIF
war diary (`CHANGELOG_awm52_2-26.md`: 37 field changes in 9 stands, 1 new stand S54 at 30 MP 29 Jan; S24 end 00:00 → 06:00 and S33 start 08:00 → 15:00 replace codings; contemporary Jan log, Feb log typed at Changi from daily notes); v0.8 applied the 2/20 Bn AIF war diary (`CHANGELOG_awm52_2-20.md`: 35 field changes in 7 stands, no new stands, no time changed; Jan-Feb narratives all written at Changi, weekly returns contemporary); v0.9 applied the HQ 27 Aus Bde war diary (`CHANGELOG_awm52_27bde.md`: 33 field changes in 10 stands, no new stand, no time changed; Jan log a fair copy compiled after the records burnt 22 Jan, Feb log reconstructed from recollections); v0.10 applied the 2/4 MG Bn AIF war diary (`CHANGELOG_awm52_2-4mg.md`: 32 field changes in 7 stands, no new stand (the Buona Vista Rd perimeter candidate declined), no time changed; the whole diary 'compiled from personal diaries and from memory', probably at Changi); v0.11 applied the HQ 22 Aus Bde war diary (`CHANGELOG_awm52_22bde.md`: 43 field changes in 8 stands, no new stand (the X Bn candidate is S39, the Holland Rd - Buona Vista perimeter declined), no time changed; S39 def_men 1700-1900 → 1950-2250 and S41 def_men_lo 1100 → 800 from the Bde's own strengths; Jan-Feb log a fair copy typed at Changi with the log's hours, App B Taylor's retrospective account). v0.12 applied the HQ 8 Aus Div GS war diary (`CHANGELOG_awm52_8divgs.md`: 34 field changes in 15 stands, no new stand, no time or outcome changed; the diary is a reconstruction after the original was burnt 15 Feb, so it was used for the divisional order chain, not for times; its 21:30 Sarimbun landing report is in the S34 `alt_ja` clause, flagged unreliable). v0.13 applied the 2/10 Fd Regt war diary (`CHANGELOG_awm52_2-10fd.md`: 32 field changes in 9 stands, no new stand, no time or outcome changed; C_2_10FD and C_88FD added to S48, C_135FD to S36; Jan-Feb typescripts a reconstruction signed at Changi 29 Mar 42, the 60 Bty Jan log and the barrage traces contemporary; the artillery side of the Kranji DF failure and of the Nithsdale barrage). v0.14 applied the 2/15 Fd Regt war diary (`CHANGELOG_awm52_2-15fd.md`: 54 field changes in 15 stands, no new stand, no time or outcome changed; C_2_15FD added to S24, S41 and S46, C_65BTY (65 Bty) to S25-S27; Jan-Feb narratives and battery diaries written up in captivity, troop round counts approx. and partly reconstructed; the gun losses by cause (12 of 19 through immobility) and the 8/9 Feb DF from the gun end); v0.15 applied the HQ RAA 8 Aus Div (CRA) war diary (`CHANGELOG_awm52_raa.md`: 48 field changes in 12 stands, no new stand, no time or outcome changed; the Jan-Feb log is a Changi reconstruction of Apr-May 42, the notes file pp.174-229 the contemporary part; artillery facts already in the fields consolidated with a citation, new are the A Tk layout and losses (`def_atk_guns` filled for S34-S36, S39, S41), the 23:00 11 Feb fire plan and its shorts, and the DF response times); v0.16 applied the 2/12 Fd Coy RAE war diary (`CHANGELOG_awm52_2-12fdcoy.md`: 28 field changes in 10 stands, no new stand, no time or outcome changed; C_2_12FDCOY added to S22, S23, S36 and S46; Jan-Feb log a fair copy made in captivity, Dec log contemporary; who fired the Gemas, Ayer Hitam, Kulai-Tebrau and Kranji demolitions and when, the 49.5 m bridge left standing when the Gordons withdrew early, the Kranji magazines not blown; the Segamat - Labis demolition belt went to the rule ledger and the logistics file, not to a stand). v0.17 applied the 2/10 Fd Coy RAE war diary (`CHANGELOG_awm52_2-10fdcoy.md`: 15 field changes in 5 stands, no new stand, no time or outcome changed; C_2_10FDCOY added to S31; Jan-Feb log reconstructed at Selarang after the surrender, with appendix charge tables; the Mersing bridge consolidated at 05:00 24 Jan, the Eastforce rearguard demolitions to the 3 M culvert, the company at Ama Keng and Bulim; a demolition failure-probability parameter proposed for R-BRG-1). v0.18 applied the HQ RAE 8 Aust Div (CRE) war diary (`CHANGELOG_awm52_rae.md`: 9 field changes in 4 stands, no new stand, no time or outcome changed, no unit added; Jan-Feb log written up at Changi from memory after the papers were burnt 10 Feb, Dec log contemporary; the Kranji ammunition dump of 23 magazines not blown, the Mersing charge in December, the 36 Coy RE A/Tk blocks, the engineers' silence on the Causeway; the rly bridge at 768146 overrun before firing went to R-BRG-1 and the logistics file). v0.19 applied the HQ 8 Div AASC war diary (`CHANGELOG_awm52_aasc.md`: 6 field changes in 3 stands, no new stand, no time or outcome changed, no unit added; Jan-Feb log a fair copy compiled at Changi ~Apr 42, Oct-Dec file contemporary; the supply state of 45 Bde at Bakri, the gun-ammunition demand at Gemas, the Jurong Rd jam of 9 Feb; the dumps, echelons and reserves went to the logistics file and to new rule-ledger rows R-SUP-1, R-LIFT-1 and R-AIR-2). v0.20 applied the 2/3 Res MT Coy war diary (`CHANGELOG_awm52_2-3mt.md`: 12 field changes in 5 stands, no new stand, no unit added; a fourth Australian diary for the 18 Jan Bakri tank attack, consolidated in S26 `alt_ja`; contemporary logs). v0.21 applied the Adm HQ AIF Malaya war diary (`CHANGELOG_awm52_adminhq.md`: no stand changed, 2 `conf l` ration-strength rows (2/29, 2/30, 10 Dec 41); rear-area supply, rail and labour evidence to the logistics file; contemporary Dec log). v0.22 applied the 8 Div Amm Sub Park war diary (`CHANGELOG_awm52_asp.md`: 5 field changes in 2 stands, no new stand, no unit added; Jan log two reconstructions, Feb written at Changi) and added a supply-model summary to the logistics file. v0.23 applied the addendum to the HQ 8 Div GS pass, the Changi syndicate reports of Oct 1942 (`CHANGELOG_awm52_8divgs.md`, section 'Addendum (v0.23)': 4 field changes in 2 stands (S27, S34), no new stand, no unit added; mainly rule-ledger and logistics evidence: J lorry lift, mortar ranges resolved, cut-off depth, bridge repair, J daily relief, wireless avoided). v0.24 applied the user's decisions on the 26-item AWM52 review list (`docs/review/2026-12-19-awm-decisions.md`; `CHANGELOG_review_2026-12-19.md`): S41 `held` → `withdrew_ordered` and start 12:00 → 05:00 11 Feb (35 → 42 h), S47 start 18:00 18 Jan → 11:00 21 Jan (174 → 109 h), C_2_26AIF and C_2_30AIF out of S48, C_JVE into S35; six `units.csv` fixes and four new unit ids (C_8DIVAASC, C_8DIVAMSP, C_2_3RESMT, C_JVE); a diary-reliability rule in Method. v0.25 applied the 5th Division landing combat report, 25 Nov - 8 Dec 1941 (JACAR C14110567800-C14110569500; `CHANGELOG_jacar_div5_cr_landing.md`: 10 field changes in 3 stands (S03, S05, S08; 3 of them `sources`), no new stand (the Sadao candidate deferred to the div5_cr_north pass), no time or outcome changed; planning and landing record with no contact with British troops: the Ando Det composition and Patani-Betong timing for S05 (1 tank coy / 10 light tanks vs Wigmore's 2 coys in `alt_ja`), 7 planned embarkation strengths in `strength_manual.csv`). v0.26 applied the 5th Division combat report for northern Malaya, 9-25 Dec 1941 (JACAR C14110569700-C14110571000; `CHANGELOG_jacar_div5_cr_north.md`: 38 field changes in 8 stands (S03-S09, S11; 8 of them `sources`), 2 new stands S55 Laycol at Ban Sadao 8/9 Dec (4 h) and S56 Titi Karangan 17 Dec (2 h, 2 A&SH), no time or outcome of an existing stand changed; the division's day-by-day account: S04 II/41 attack 11:50 (13:20 T, settling the 25th Army study's 12:20[?]), S05 `att_men_lo` 2600 → 870 and S08 2600 → 1730 (battalions actually in contact), J_11INF added to S06, J break-in times for Gurun and Krohcol in `alt_ja`; 5 Div losses 9-25 Dec by unit annotated in `strength_manual.csv`). v0.27 applied the 5th Division combat report for central Malaya, 26 Dec 1941 - 12 Jan 1942 (JACAR C14110571200-C14110572600; `CHANGELOG_jacar_div5_cr_central.md`: 33 field changes in 9 stands (S10-S17, S50; 9 of them `sources`), no new stand (five candidates folded into S10/S17 or declined), no time or outcome changed; J_9BDE and J_41INF added to S10, J_42INF to S50, J_6TK to S17 (S17 `att_tanks` filled, so it moves to 'J tanks present, no AT recorded'); the J Selangor crossing on the night of 8/9 Jan against Kirby's 9/10 in S15 `alt_ja`; the Ichikawa Det battalion number (II/11 here, J_III_11 in units.csv) left for the user; 5 Div losses 26 Dec - 12 Jan by unit annotated in `strength_manual.csv`). v0.28 applied the 5th Division combat report for southern Malaya, 13 Jan - 1 Feb 1942 (JACAR C14110572800-C14110574000; `CHANGELOG_jacar_div5_cr_south.md`: 37 field changes in 10 stands (S22-S24, S32, S33, S46, S48, S51, S52, S54; 10 of them `sources`), no new stand (three candidates declined: Buloh Kasap, MS 86-76, Kluang), no time or outcome changed; the only action-level J loss figure, ~20 killed and ~60 wounded and sick for the Mukaida Det at Gemencheh - Gemas, in S22; `att_units` filled for S48 (Harada force) and S52 (Kawamura, 11 Inf, not 41 Inf as proposed), J_42INF added to S23 and S33, J_41INF to S32; the J fuse-cutting at MS 102 matches the S51 failed demolition, and the J passage through Chamek and Niyor on 24 Jan sits badly with S52 'held' (outcome kept, for the user); 5 Div losses 13 Jan - 1 Feb by unit annotated in `strength_manual.csv`). v0.29 applied the 5th Division combat report for Singapore island, 2-15 Feb 1942 (JACAR C14110574200-C14110575400; `CHANGELOG_jacar_div5_cr_singapore.md`: 33 field changes in 6 stands (S34, S35, S37, S38, S40, S45; 6 of them `sources`), no new stand (the Kawamura landing and the Hills 130/160/138 night attack stay in S34 and S45; S53 Mandai Rd att_units deferred for a map check), no time or outcome changed; `att_units` broken down to regiments for S34-S45 (J_SUGIURA for 21 Bde, J_1TK/J_6TK not J_3TKGP), S37 `att_tanks` filled (III/21 'with tanks' at the Pengsiang bridge 10:00 10 Feb, so S37 moves to 'J tanks present, no AT recorded'); the J artillery fire plan for the crossing, the J dusk attack on Bukit Panjang begun early, the 12 Feb tank-led counter-attacks, the 13 Feb 'stalemate' against Kirby's 'quiet 13th' and the cemetery heights taken before dawn 15 Feb in `alt_ja`; 5 Div losses 2-15 Feb by unit (547 KIA, 564 dead, 1,272 wounded, against the 25th Army summary's 542 / 1,166) annotated in `strength_manual.csv`). v0.30 applied the I/4 Guards combat report No. 4, Sungei Siput - Chemor, 26-27 Dec 1941 (JACAR C14110707000-C14110708300; `CHANGELOG_jacar_cr4_sungei_siput.md`: 11 field changes in 1 stand (S09; 1 of them `sources`), no new stand (the Sungei Siput forward position S09a declined: no British unit identified), no outcome changed; S09 start 14:00 → 12:00 26 Dec (first contact at the S end of Sungei Siput; 32 → 34 h), J_I_4GDS added and `att_men_lo` 2600 → 548 (battalion engaged), the battalion's own losses (13 killed, 34 wounded) in `j_losses`, the J day-by-day account and enemy estimates in `alt_ja`; 1 engaged-strength row for J_I_4GDS in `strength_manual.csv`; the regimental orders are signed Col Masaki, not Kunishi (for the user). v0.31 applied the I/4 Guards combat report No. 5, Klang, 10-11 Jan 1942 (JACAR C14110708500-C14110709900; `CHANGELOG_jacar_cr5_klang.md`: 10 field changes in 2 stands (S15, S16; 2 of them `sources`), no new stand (the Yamaki patrol action N of Kapar too small), no time or outcome changed; S16 J_I_4GDS added, `att_men_lo/hi` filled 404 / 2600 (battalion engaged / regiment), the battalion's losses (8 killed, 18 wounded) in `j_losses`, the demolitions on the Kuala Selangor - Klang road filled, the J 3-'tank' counter-attack at 16:30 (Kirby's Tester disengagement time) and the railway-bridge block at 02:30 11 Jan in `alt_ja`; a second J source for the Selangor line left on the night of 8/9 Jan in S15 `alt_ja`; 1 engaged-strength row for J_I_4GDS in `strength_manual.csv`). v0.32 applied the I/4 Guards combat report No. 6, Batu Pahat, 15-27 Jan 1942 (JACAR C14110710100-C14110711600; `CHANGELOG_jacar_cr6_batu_pahat.md`: 14 field changes in 3 stands (S26, S29, S30; 3 of them `sources`), no new stand (the Hill 160 fight of 22 Jan, candidate S29a, declined: no British unit identified), no time or outcome changed; J_I_4GDS (the seaborne block landed at Cape Siar 16 Jan) and J_III_4GDS added to S29, J_II_4GDS to S30 (at Senggarang from 11:00 25 Jan); the block's own account (Hill 160, 22 Jan: the J side of 'road cut and reopened 22nd'), losses (6 killed, 17 wounded, 2 missing of 354) and claims in S29; the J view that Batu Pahat was left only on the evening of 26 Jan in S29 `alt_ja`; a 4 Gds telegram of 18 Jan reporting the attack at Bakri 'since early this morning' in S26 `alt_ja`; 1 engaged-strength row for J_I_4GDS in `strength_manual.csv`). v0.33 applied the 18th Division outline of the Malaya fighting, 8 Dec 1941 - 15 Feb 1942 (JACAR C14110723400-C14110724100; `CHANGELOG_jacar_div18_combat_report.md`: 24 field changes in 10 stands (S01, S18-S21, S31, S34, S43, S44, S47; 10 of them `sources`), no new stand (the Endau action of 19 Jan declined: no British unit identified), no time or outcome changed; an undated post-campaign summary with no losses or tables: J_114INF added to S44 (the wing that took Hill 226 on 14 Feb), the Koba Det halt N of the Mersing R. from the evening of 21 Jan and its 10:00 26 Jan attack in S47 `alt_ja` (the '16th' of the 25th Army summary read as the 26th), the Takumi Det hook at Kuantan in S18/S19 `outcome_note`, the Hill 270 / Hill 226 sequence for S43/S44 and the Kuala Krai time conflict (text 21:00 vs Map 1 and JM-54) in `alt_ja`; no strength rows). v0.34 applied the I/4 Guards combat report No. 7, Singapore island, 9-15 Feb 1942 (JACAR C14110711800-C14110713100; `CHANGELOG_jacar_cr7_singapore_island.md`: 25 field changes in 5 stands (S36, S42, S45, S49, S53; 5 of them `sources`), no new stand (the Hill 168 counter-attack of 10 Feb declined: no British unit identified), no time or outcome changed; J_GDSINFGP and J_I_4GDS added to S36, `att_units` filled for S53 (J_GDSINFGP: its orders judge the Mandai enemy 'Australian, withdrawing' at 10:30 11 Feb, against the coded 2/30 break 11:00-11:30), J_I_4GDS and J_III_4GDS added to S49 with the battalion's account of the Mental Hospital, Bidadari (300 prisoners claimed, perhaps Prasad's three 2/10 Baluch coys) and the Macpherson road, its losses (11 killed, 14[?] wounded of 577) and the 15 Feb tank-artillery attack overtaken by the ceasefire; the 14 Feb boundary order (Gds/5 Div boundary 'extended') against the 5 Div report's 'Army refused an extension' noted in S45/S49 for the user; S49 `att_men_lo` 3200 kept; 1 engaged-strength row for J_I_4GDS in `strength_manual.csv`). v0.35 applied the III/114th Infantry combat report, Singapore, 1-15 Feb 1942 (JACAR C14110616200-C14110617000; `CHANGELOG_jacar_singapore_attack_cr.md`: 30 field changes in 7 stands (S34, S37-S41, S44; 7 of them `sources`), no new stand (the Gillman Barracks fight of 15 Feb kept in S44 `alt_ja`, its defender not identified), no time or outcome changed; J_114INF added to S34 (the Pt 140 fight 07:50-09:50 9 Feb, filed in S34 by its time window, for the user), J_114INF and J_18MTNART to S37, J_23BDE and J_55INF to S41; the battalion's day-by-day losses in `j_losses` (S34, S37 filled, S41, S44), its enemy estimates and body counts (82, 218, 102, 214) in `alt_ja` only, its captures in `c_losses`; the Pt 200 night counter-attacks of 12 Feb ('mostly Australian', contact to 00:30 13 Feb, S41 end kept); 2 engaged-strength rows for the battalion under J_114INF (527 on 9 Feb, 494 on 13 Feb) in `strength_manual.csv`). v0.36 applied the J map of the Singapore island operation (Shingaporu-to koryakusen keika yozu, JACAR C14110793700; `CHANGELOG_jacar_map_sg_island_progress.md`: 2 field changes in 1 stand (S36; 1 of them `sources`), no new stand, no time or outcome changed, no unit added, no strength row; the Guards' crossing bar W of the Causeway timed 22:45 9 Feb Tokyo = 21:15 Malaya, with Kirby's 21:00 against the J landing report's 20:15, in S36 `alt_ja`; the coast-road bars dated 13-15 Feb support a later end for S43 (map check open, no change)). v0.37 applied the J campaign progress sketches, Sheets B (Parit Sulong, 15-24 Jan) and C (JACAR C14110770100, C14110770200; `CHANGELOG_jacar_map_campaign_progress.md`: 8 field changes in 4 stands (S25-S28; 4 of them `sources`), no new stand, no time or outcome changed, no unit added, no strength row; dated J positions in `alt_ja`: 5 Gds arrow 11:00 15 Jan at the Muar (S25, first `alt_ja`), Bakri fighting 18-21 Jan (S26), III/4 Gds at the Parit Sulong bridge from the evening of 20 Jan (S27), I/5 Gds at Pelandok 20-24 Jan (S28); the 25th Army losses to Johore Bahru (1,793 killed, 2,772 wounded) and the J_5GDS / J_55INF label readings left for the user); v0.38 applied the 47 approved JACAR review decisions (`docs/review/2026-12-19-jacar-decisions.md`; `CHANGELOG_jacar_review_2026-12-19.md`: 7 field changes in 4 stands (S04 `notes` + `sources`, S29 `alt_ja` + `sources`, S51 `att_units` J_SAEKI;J_42INF and `att_tanks` unknown, S54 `att_units` + J_21INF), no new stand, no time or outcome changed; new unit J_III_114 with its two strength rows re-pointed from J_114INF; Masaki added as 4 Gds commander from 8 Dec, Kunishi from 2 Jan; J_5GDS relabelled Iwakuro, J_MUKAIDE Mukoda, J_MASAKI 4 Gds nucleus; R-MORT-1 amended; `analyse.py` now buckets an `att_tanks` value starting 'unknown' as unknown).

## Method

- **Unit of analysis.** A stand is one Commonwealth force (battalion to division) holding one position astride an axis, from first contact
  at that position (`start`) to the moment it was lost or left (`end`). Where a battle used successive positions on different days it is split:
  Jitra into Changlun-Asun (S03) and the main position (S04); Slim River into Trolak (S13) and Kampong Slim-bridge (S14); Muar into the river
  line (S25), Bakri (S26), Parit Sulong (S27) and Bukit Pelandok (S28); Batu Pahat (S29) and the Senggarang-Rengit road blocks (S30); the
  island into 14 stands. Gemencheh (S22) and Nithsdale (S31) are ambushes, kept because they are the clearest cases of a prepared position
  against a marching column. Johore Bahru (S48) is a zero-contact control.
- **Sources.** Kirby (*War against Japan* I) is the backbone: it is the only source that gives times, dispositions and outcomes for every
  stand in one consistent narrative. Wigmore was read for the Australian stands (Gemas, Sarimbun, Ayer Hitam) and for Japanese-side loss
  figures; JM-54 for the Japanese order of battle, times and their view of resistance; Prasad and Percival for strengths and losses where
  Kirby was silent; `sources/jawiki/j_unit_events.csv` (secondary, after *Senshi Sōsho*) for Japanese times and losses. v0.1 adds the 25th Army
  battle summaries for Kota Bharu, Jitra, Slim River, Bakri-Parit Sulong and Singapore (JACAR, written June 1942, with loss tables)
  and the 11 Inf 3rd Coy field diary (`sources/jacar/`). v0.2 adds two Indian Army regimental histories, Bellers (2/1 GR) and
  Condon (2/12 FF), cited `bellers:pNN` / `condon:pNNN` by printed page (`sources/uk_ind/`). Records in
  `extract/runs` and `search/q.py` were used to find the passages; every value cites sentence ids as `src:n` (the `n` of
  `extract/full/seg`, as in the search index), `jawiki:<unit>@<date>` or `jacar:<JACAR item>@<archive frame>`.
- **Time.** All times are Malayan civil time, as in Kirby. Japanese documents (JACAR, JM-54, *Senshi Sōsho*) give Tokyo time;
  they are converted (Malaya = Tokyo − 1:30) and the Tokyo figure is kept in brackets. Before v0.1 three ends (S01, S03, S21) and
  several notes carried unconverted Tokyo times; see `TOKYO_TIME_AUDIT.md` for the rest of the project.
- **Diary reliability.** Diaries written up after the event
  mis-date by whole days (the 2/19 I.O. summary is +1 day for 18-23 Jan) and mis-time by hours (awm52-2-19 p.24, 22:30 corrected to
  20:30); weight the earliest dated document, and agreement between diaries, over any one narrative.
- **Japanese alternatives.** Where a Japanese value still differs from Kirby, Percival or Wigmore after conversion, the Commonwealth
  value stays and the Japanese one is in `alt_ja`.
- **Rules.** Values are left empty when the sources do not state them. Defender strengths are stated figures where they exist (in the
  basis column), otherwise establishment from `units/units.csv` (800 per Indian/British battalion, 900 per AIF battalion) marked
  `establishment`. Times given as 'morning', 'evening', 'after dark' are coded 08:00, 18:00, 20:00 and the row says so where it matters;
  duration is end minus start in hours, so it carries that error (± 4 h).
- **Coding.** `prep`: none (troops arrived into an unreconnoitred or unoccupied position), hasty (hours to a day, no wire/mines to speak of),
  prepared (one or more days, dug, some wire or mines), fortified (weeks of work: beach wire and pill-boxes). `def_state` is the source's
  word where there is one. `flank_threat` records what threatened the position's flanks or rear *before it ended*, not what the Japanese
  planned. `outcome` is how the position ended: `withdrew_ordered` covers every ordered withdrawal, including those after a heavy defeat at the
  front (Jitra), so read it with `outcome_note`. `night` = the decisive action (penetration or break-in) was at night.
- **Confidence.** h: Kirby plus a second source agree on the main facts; m: one source, or the end time is a guess; l: sketchy.

## Counts

| outcome | n |
|---|---|
| held (position never lost to attack; later left by plan) | 5 (S20, S42; v0.2 adds S50 Tapah rearguard, S51 Labis ambush, S52 Paloh; v0.24 moves S41 to `withdrew_ordered`) |
| withdrew_ordered | 36 (v0.4 adds S53 Mandai Rd; v0.7 adds S54 30 MP; v0.24 adds S41 Holland Road, parts of the arc lost to attack before the ordered withdrawal; v0.26 adds S55 Laycol at Ban Sadao and S56 Titi Karangan) |
| broken | 7 |
| cut_off | 5 |
| surrendered | 3 (Layang Layang; Singapore perimeter S45 and Paya Lebar S49 at capitulation) |

`withdrew_ordered` is too broad for calibration. Reading the notes, it splits three ways (a suggested `end_cause` column for v1):

| end cause | stands |
|---|---|
| forced: front penetrated or about to go, withdrawal to save the force | S01, S02, S04, S05, S06, S08, S10, S16, S17, S18, S19, S35, S40, S41, S43, S44, S55 (17; S41 added in v0.24; S55 in v0.26, a covering force enveloped at night) |
| front intact, flank or rear threatened (coastal landing, infiltration, neighbour collapse) or fatigue | S09, S11, S12, S23, S24, S29, S53 (7) |
| by plan or command decision, little or no pressure | S15, S21, S22, S31, S33, S36, S37, S46, S47, S48, S54, S56 (12; S56 in v0.26, a rearguard leaving at its set hour while in contact) |

Together with the 16 that were broken, cut off or surrendered, this gives roughly: **forced or destroyed 33, held until the flank went 7, left
by plan 17** (the 5 `held` stands included; v0.26 adds S55 to the first and S56 to the last).

## Duration (hours from first contact to loss or departure), n = 56

min 1, quartiles 10.25 / 27 / 49, max 132 (v0.25: n = 54, 11.75 / 28 / 51.25; v0.23: max 174; v0.6: n = 53, 12 / 28 / 51.5; v0.3: n = 52, 12 / 28 / 51.75; v0.2: 12 / 29 / 50.5; v0.1: n = 49, 12 / 30 / 52; the same 49 after the v0.2 field changes 12 / 30 / 51.5;
v0: n = 48, 12 / 30 / 50). v0.3 moved four durations, none across a bin edge: S26 Bakri 49 → 60, S27 Parit Sulong 33 → 26, S35 Tengah-Bulim 20 → 22, S38 Bukit Panjang 4 → 5. v0.4 moved two durations: S23 Gemas 6 → 7 (same bin) and S46 Ayer Hitam 11 → 13 (6-12 h → 12-24 h), and added S53 Mandai Rd (4 h, 0-6 h). v0.5 moved none. v0.6 moved one: S41 Holland Road 32 → 35 (same bin; S31's new start leaves it at 12 h). v0.7 moved two, both within 24-48 h: S24 Batu Anam 34 → 40, S33 Namazie 37 → 30, and added S54 30 MP (11 h, 6-12 h); without S54 the quartiles are unchanged. The three v0.2 new stands are short (S51 1 h, S50 5 h, S52 10 h). v0.24 moved two, neither across a bin edge and the quartiles unchanged: S47 Mersing 174 → 109 (start now first contact, 21 Jan; still > 96 h, no longer the longest) and S41 Holland Road 35 → 42 (start 05:00). v0.26 moved none and added two short stands, S55 Laycol at Ban Sadao (4 h, an upper bound: the end is the column back across the frontier) and S56 Titi Karangan (2 h), both 0-6 h; without them the quartiles are unchanged. v0.30 moved one: S09 Chemor 32 → 34 (start 12:00, J first contact at Sungei Siput; same bin, quartiles unchanged).

| bin | n |
|---|---|
| 0-6 h | 8 (v0.26 adds S55, S56) |
| 6-12 h | 7 |
| 12-24 h | 12 |
| 24-48 h | 15 |
| 48-96 h | 10 |
| > 96 h | 4 (Mersing 109, Batu Pahat 108, Batang Berjuntai 132, Layang Layang 120) |

The typical stand lasted one to two days. The long ones are stands the Japanese did not press (Mersing, Batang Berjuntai) or that the
defender was ordered to hold while being encircled (Batu Pahat, Layang Layang). A game turn of 12 h would resolve most stands in two to four
turns; 24 h turns would lose the distinction between a night break-in and a two-day defence.

## Headline, v0 → v0.1 (JACAR pass) → v0.2 (unit histories)

`analyse.py` prints these first ("## Headline").

| statistic | v0 (48 stands) | v0.1 (49 stands) | v0.2 (52 stands) | v0.3 (52 stands) | v0.4 (53 stands) | v0.5 (53 stands) | v0.6 (53 stands) | v0.7 (54 stands) | v0.15 (54 stands) | v0.24 (54 stands) | v0.26 (56 stands) | v0.27 (56 stands) | v0.28 (56 stands) | v0.29 (56 stands) | v0.30 (56 stands) | v0.31 (56 stands) | v0.32 (56 stands) | v0.33 (56 stands) | v0.34 (56 stands) | v0.35 (56 stands) | v0.36 (56 stands) | v0.37 (56 stands) | v0.38 (56 stands) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| outcomes | held 3, withdrew 31, broken 7, cut off 5, surrendered 2 | held 3, withdrew 31, broken 7, cut off 5, surrendered 3 | held 6, withdrew 31, broken 7, cut off 5, surrendered 3 | unchanged | held 6, withdrew 32, broken 7, cut off 5, surrendered 3 | unchanged | unchanged | held 6, withdrew 33, broken 7, cut off 5, surrendered 3 | unchanged | held 5, withdrew 34, broken 7, cut off 5, surrendered 3 | held 5, withdrew 36, broken 7, cut off 5, surrendered 3 | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged |
| duration, median (IQR) | 30 h (12-50) | 30 h (12-52); 30 h (12-50.5) without the new S49 | 29 h (12-50.5); 30 h (12-51.5) without the new S50-S52 | 28 h (12-51.75) | 28 h (12-51.5); 28 h (12-51.75) without the new S53 | unchanged | unchanged (quartiles 12 / 28 / 51.5) | 28 h (11.75-51.25); 28 h (12-51.5) without the new S54 | unchanged | unchanged (28 h, 11.75-51.25; max 174 → 132) | 27 h (10.25-49); 28 h (11.75-51.25) without the new S55-S56 | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged |
| J tanks present, AT guns recorded (`def_atk_guns` filled) | 13 stands, 6 broken/cut off/surrendered | 15 stands, 8 | 15 stands, 8 | 15 stands, 8 | 15 stands, 8 | 15 stands, 8 | 15 stands, 8 | 15 stands, 8 | 16 stands, 9 (S39 gained `def_atk_guns`) | unchanged | 17 stands, 9 (S55 Ban Sadao, withdrew) | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged |
| J tanks present, no AT guns recorded | 4 stands, 3 | 3 stands, 2 | 3 stands, 2 | 3 stands, 2 | 3 stands, 2 | 3 stands, 2 | 3 stands, 2 | 3 stands, 2 | 2 stands, 1 | unchanged | unchanged | 3 stands, 1 (S17 Rawang - Serendah: J tank coys now in `att_tanks`, withdrew) | unchanged | 4 stands, 1 (S37 Jurong Line: J tanks with III/21 at the Pengsiang bridge now in `att_tanks`, withdrew) | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged |
| J tanks absent | 12 stands, 1 | 12 stands, 1 | 15 stands, 1 | 15 stands, 1 | 15 stands, 1 | 15 stands, 1 | 15 stands, 1 | 15 stands, 1 | 15 stands, 1 | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | 14 stands, 1 (S51 `att_tanks` 0 → unknown: a medium tank coy with the Saeki force) |
| broken positions broken at night | 6 of 7 | 6 of 7 | 6 of 7 | 6 of 7 | 6 of 7 | 6 of 7 | 6 of 7 | 6 of 7 | 6 of 7 | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged |
| attacker strength known (`att_men_lo` or `_hi`) | 16 of 48 | 21 of 49 | 21 of 52 | 21 of 52 | 22 of 53 | 22 of 53 | 22 of 53 | 23 of 54 | 23 of 54 | unchanged | 25 of 56 (S55, S56) | unchanged | unchanged | unchanged | unchanged | 26 of 56 (S16 Klang: 404 / 2600) | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged | unchanged |

The JACAR pass corrected times more than it moved the distributions: three ends were Tokyo-time values (S01, S03, S21, each about
1-1.5 h too late) and the S01, S04 and S06 time conflicts were largely the time zone. The counts move only by the new stand S49
(surrendered) and by S27 gaining a `def_atk_guns` entry (25-pdrs in the AT role). The AT split is a crude proxy: `def_atk_guns`
records that AT weapons were present, not that they were sited and in action, and the new Japanese evidence is about exactly that
difference (see Tanks).

The unit-history pass (v0.2) again moved times more than distributions: three ends later (S03 Asun 18:50 → 19:30, C Coy 2/1 GR
broke out; S19 Kuantan 3 Jan 20:00 → 4 Jan 03:00, the Gambang defile ambushes; S32 Layang Layang 12:00 → 17:00), S21 to conf m, and
the 2/1 GR and 2/12 FF added to six stands' `def_units`. The headline shifts come from the three new stands, all `held`, all
without tanks and all short: `held` doubles (3 → 6), tanks-absent rises to 15 stands with still only 1 bad outcome, and the median
slips 30 → 29 h. Without them the distribution is unchanged (median 30 h).

The 2/29 Bn diary pass (v0.3) changed only times and text. Five times move to the diary's first contact or last act: S26 Bakri start
18 Jan 06:00 → 17 Jan 19:00 (mortared in the perimeter the evening before the tank attack), S27 Parit Sulong 21 Jan 00:00-22 Jan 09:00
→ 07:30-09:30, S35 Tengah-Bulim 9 Feb 10:00-10 Feb 06:00 → 07:15-05:35, S38 Bukit Panjang 20:00 → 19:15. The S26/S27 times rest on a
log written from memory (signed 1 Apr 42). Outcomes and the tank/AT split are unchanged; the median slips 29 → 28 h and the upper quartile
rises 50.5 → 51.75 h. The diary sides with Kirby against JACAR on the Bakri tank attack (18 Jan morning) and on tanks at Parit Sulong,
and puts road blocks behind 2/29 on 18 Jan.

The 2/30 Bn diary pass (v0.4) again changed times and text, plus one new stand. Starts move to the diary's first contact: S23 Gemas
09:00 → 08:00 (Narrative 1; log 09:15, 2/4 A-Tk 07:30) with the end 15:00 → 15:15 (contact broken), S46 Ayer Hitam 10:00 → 08:00, and
S22 Gemencheh 16:00 → 16:20 (the blow; first sighting ~16:00). S53, the 2/30 Bn fight at the Mandai Rd on 11 Feb (4 h, withdrew_ordered,
conf m), is the 14th island stand and the first where the diary says the Japanese pressed a 2/30 withdrawal. The median stays 28 h and the
upper quartile slips 51.75 → 51.5 h, all of it from the short new S53; outcomes other than the new `withdrew_ordered` and the tank/AT split are unchanged. Attacker
strength is now filled for S23 (one regiment to a brigade, coded 2,600-5,200) and S22 rises from a one-battalion coding to the ~1,200
men in view.

The 2/19 Bn diary pass (v0.5) changed text only: no time, duration, outcome or tank/AT coding moved, so every statistic above is
unchanged and only the `alt_ja` fill rises (20 → 21, S34). It adds a third Australian diary for the Bakri tank attack on the morning of
18 Jan (against J's night 19/20) and for tanks at Parit Sulong (against J's none), the 2/19 times for the 20 Jan road blocks (Mile 96 1/2,
met 12:30, carried 17:30), 2/19's corrected 20:30 for the first report of the crossing at Sarimbun (first written 22:30, as J and Kirby;
start kept), and 2/19 elements in S35 and S39 (with C_MERRETT in S35).

The 2/18 Bn diary pass (v0.6) moved two times and otherwise text. The diary was reconstructed by Varley after the unit's records were
destroyed ('times given cannot be guaranteed'), so both are flagged in `notes`: S31 Nithsdale start 00:00 (Kirby '~midnight') → 00:15,
the first J fire on 9 Pl (duration still 12 h), and S41 Holland Road end 20:00 (Kirby 'dusk') → 23:00, the 22 Aus Bde withdrawal
(32 → 35 h, same bin). Quartiles, outcomes and the tank/AT split are unchanged; `alt_ja` rises 21 → 23 (S31: J 'broke a stubborn
enemy' against the diary's claim of 600 J casualties for 98; S47: J dates at Mersing). The 2/18 times agree with J on the Sarimbun
crossing (~22:30) against 2/19's corrected 20:30. The proposed AIF perimeter stand (Buona Vista, 13-15 Feb) was not added: no assault fell
on the 2/18 front and the diary gives neither a first-contact time nor the Japanese unit; its facts are in S45 `notes`.

The 2/26 Bn diary pass (v0.7) replaced two codings with the contemporary January log's times and added one stand. S24 Batu Anam end
19 Jan 00:00 (coded from 'withdrawal decided evening 18 Jan') → 06:00, the battalion's withdrawal from Fort Rose (04:00-06:00, carriers
in contact at first light; 34 → 40 h), and S33 Namazie start 27 Jan 08:00 (a 'morning' coding) → 15:00, the first ground attack at
44 MP (37 → 30 h; D Coy 2/29 14:00 and J 14:30 recorded). S54, 27 Aus Bde at 30 MP on 29 Jan (Kirby's 'Kulai'; 11 h, withdrew_ordered,
conf m), is a full day's defence against about a battalion with every attack repulsed and an ordered night withdrawal; it adds an
attacker strength (867, the log's 'approx one Bn') and lowers the lower quartile to 11.75 h. Outcomes other than the new
`withdrew_ordered` and the tank/AT split are unchanged. The Kranji landing (S36) gains the 2/26 side: landing 20:00 (J 20:15, Kirby
21:00), no artillery DF, withdrawal keyed to a demolition blown 5 1/2 h late. A Farrer Rd - Tyersall perimeter stand (12-15 Feb) was not
added, for the same reasons as the 2/18 Buona Vista candidate; its facts are in S45 `notes`.

The 2/20 Bn diary pass (v0.8) changed text only: no time, duration, outcome or tank/AT coding moved, so every statistic above is
unchanged and only the `c_losses` fill rises (37 → 40: S35, S41, S47). All its January and February narratives were written at Changi
(Version A signed 17 Mar 42, Version B ~Apr 42, February unsigned); the weekly returns are contemporary. It adds the Mersing side of S47
(7 Pl ambush 21 Jan, the bridge approaches rushed 05:00 22 Jan, the bridge blown 04:00 24 Jan against 2/18's 23:00 23 Jan, embussed
23:30 25 Jan; end kept), Dalforce in S34 (2/20's 'definite' landings 22:00 against J's 5 Div 22:50, in `alt_ja`), 2/20 in S35 and S41, and
identifies Merrett as Maj R.O. Merrett of 2/20 (the C_MERRETT note in `units.csv` is wrong). S41 end 23:00 (from the 2/18 pass) was
kept; 2/20's ~21:30 withdrawal order is in `notes`.

The HQ 27 Aus Bde diary pass (v0.9) also changed text only, in ten stands (S23, S24, S33, S36, S38, S42, S46, S48, S53, S54): no time,
duration, outcome, tank/AT or flank coding moved and no field went from empty to filled, so `analyse.py` prints the same tables. The
January log is a fair copy compiled after the brigade's records burnt on 22 Jan; the February log says it was 'compiled entirely from
recollections'. Its value is the order chain as Brigade understood it: for S36 the 9 Feb sequence (11:00 request, 14:00 conditional
orders for a line on the railway, 16:00 and 22:30 Force HQ permission, 04:00 demolition and withdrawal), which has no trace of the 2/26
log's 24:00 order or Oakes's ~03:00 change of line (recorded, not resolved); for S53 the 11 Feb counter-attack whose artillery had been
taken away without notice. It also gives brigade casualty returns that differ from the battalion logs (S24 2/26 withdrawal: 2 killed
3 wounded against 'without casualties'; S54: 8 killed or missing and 28 wounded, between the 2/26 log and narrative), the lost
withdrawal-plan maps of 29 Jan (S54) and second-hand tank kills at Gemas (S23, 7-9 claimed). A 49 MP stand (2 Gordons, 26 Jan) was not
added because the two accounts disagree on whether the Gordons were ordered back; its facts are in S33 `notes`.

The 2/4 MG Bn diary pass (v0.10) changed text only, in seven stands (S34, S35, S36, S37, S41, S45, S53): no time, duration, outcome,
tank/AT or flank coding moved; C_2_4MG joins `def_units` in S35 and S37, and S37 `c_losses` goes from empty to filled (40 → 41). The
diary is a reconstruction 'from personal diaries and from memory', and every added value says so. It places the battalion's 15
platoons: all four D Coy platoons (~16 guns) on the 22 Bde beaches (S34, not the one platoon the 2/20 narrative names), A Coy and 7 Pl
at Tengah-Bulim (S35), 8 and 9 Pls with 27 Bde (S36, S53), C Coy with 44 Bde (S37). Its landing times, 15 Pl firing 20:15 and 13 Pl
21:00 on 8 Feb, are a second Australian source for a start before J's 22:30 (with 2/19's corrected 20:30; in `alt_ja`, start kept); at
Kranji its 21:30 matches the 27 Bde log. It shows a real attack on 44 Bde about 13:00 10 Feb (S37) and, on the 2/4 MG sub-sector of the
Holland Rd arc, an evening of 12 Feb that was not a hold (S41 `outcome` kept; question for the user in the changelog). A Buona Vista Rd
perimeter stand (13-15 Feb) was declined, like the 2/18 and 2/26 candidates: no assault on the position, no attacker named; its facts
are in S45 `notes`.

The HQ 22 Aus Bde diary pass (v0.11) changed text in eight stands (S31, S34, S35, S37, S39, S41, S45, S47) and three strength cells:
no time, duration, outcome, tank/AT or flank coding moved and no field went from empty to filled, so `analyse.py` prints the same
tables. The Jan-Feb log is a fair copy typed at Changi (by 26 Apr 42) that keeps the log's hours and grid references; App B is Brig
Taylor's retrospective, polemical account, used only for what he intended and what Div told him. The log adds the brigade-level
landing time on 8 Feb, 21:45-23:00 on the 2/20 front, consolidated into the S34 `alt_ja` clause with the four battalion times (start
22:30 kept), and the morning bombardment (air 07:00, artillery 07:45, intense 14:30) that settles the 2/18-against-2/20 question in
favour of 2/18 and JACAR; the order chain of 9-10 Feb (Taylor's 07:30 decision to re-form at Bulim, the GOC's 09:30 counter-attack
order given and cancelled, four Div orders in 16 h on 10 Feb); the X Bn narrative (S39: ~450-550 men, in position 00:15, no patrols
and no line, broken at 03:00; the strength replaces Wigmore's ~200 that the row had marked provisional); and the brigade's own
strengths (~500, 400, 600, 900 on 9, 11, 12, 13 Feb), from which S41 `def_men_lo` becomes 800. S47 start (18:00 18 Jan) and S41 start
(12:00 11 Feb) were kept because nothing shows they are codings; the log's first contacts (11:00 21 Jan; 05:00 11 Feb) are in `notes`
for the user to decide. The Holland Rd - Buona Vista perimeter (13-15 Feb) was declined again (no assault, no attacker named).

The HQ 8 Aus Div GS diary pass (v0.12) added text to fifteen stands (S22, S23, S26, S27, S33, S34, S35, S36, S37, S38, S39, S41,
S48, S53, S54) and one unit id (C_2_15FD to S35): no time, duration, outcome or coded field moved, so `analyse.py` prints the same
tables. The diary was rebuilt after the original was burnt on 15 Feb (January 'compiled from memory', February 'All times
approximate'), and its times are times of report at Div HQ, so it was used for what the brigade and battalion logs lack: the
divisional order chain. That chain shows a Div order of 14:00 9 Feb reaching 22 Bde at 00:01 10 Feb (~10 h), a final-perimeter O.O.
'NOT to be acted on' being executed within five hours, the 15:00 10 Feb three-brigade attack issued 'piecemeal' with 'no recces',
and a relieving brigade (53 Bde, 21-22 Jan) that never attacked; it records no 27 Bde withdrawal request or permission on 9/10 Feb
(S36, neither confirming nor contradicting the Bde's 22:30 'final permission'). Its 21:30 Sarimbun landing time, earlier than J and
most unit diaries, went into the S34 `alt_ja` clause as an unreliable sixth variant (start 22:30 kept); its X Bn of 600 and
Dalforce of ~3,000 went in as `conf l` strength rows beside the existing figures. The notes file (Changi treatises) went to the rule
ledger (ten rows, a new R-MORT-1, parameters proposed for R-C2-1 and R-BRG-1) and the logistics file, not to stand fields.

The 2/10 Fd Regt diary pass (v0.13) added text to nine stands (S31, S34, S35, S36, S37, S41, S45, S47, S48) and three unit ids
(C_2_10FD and C_88FD to S48, C_135FD to S36): no time, duration, outcome or coded field moved; S36 `air` went from empty to filled
(20 -> 21), the only change in `analyse.py`'s output. The Jan and Feb typescripts are a reconstruction signed by Kerr and Shand at
Changi on 29 Mar 42, with an editor's pencil queries; the 60 Bty Jan log and the Nithsdale barrage traces are contemporary, and every
added value says which it rests on. It gives the gunners' side of three stands. Nithsdale (S31): a 31-minute programme on ~100-yd
lifts, called 03:10 and ~900 rds, the third source for that figure. Kranji (S36): the 2/26 Verey-light DF call was not seen by
sentries or FOOs, and the first fire came from the one troop with a line to an LO, the rest on despatch-rider orders, which qualifies
2/26's 'no artillery DF' (strong R-C2-1 evidence). Holland Rd (S41): the standing DF that fell short and was lifted 600 yds, matching
2/20 and 2/4 MG's own-artillery casualties, and a 2,100-round shoot from 21 guns. Its three gun losses (2 bogged 9 Feb, 1 overturned
10 Feb) were all on the move, and it ended with ~9,000 rds of 25-pdr; these went to the logistics file and the rule ledger.

The 2/15 Fd Regt diary pass (v0.14) added text to fifteen stands (S22-S27, S33-S36, S38, S41, S46, S53, S54) and two unit ids
(C_2_15FD to S24, S41 and S46; C_65BTY, which is 65 Bty of this regiment, to S25, S26 and S27): no time, duration, outcome or coded
field moved; S25 `def_atk_guns` and S26 and S33 `att_arty_note` went from empty to filled (17 -> 18, 21 -> 23), the only changes in
`analyse.py`'s output. All the Jan-Feb text (regimental narrative, 29, 30 and 65 Bty diaries) was written up in captivity, Feb-Mar 42;
the troop round counts are approx. totals and partly reconstructed (29 Bty's mainland figures are phase totals split equally between
troops; the regimental 8/9 Feb figures for C, D and G Tps are exactly 75% of 30 Bty's 1-9 Feb totals), and every cited figure says so.
It gives the gun end of the Muar battle (65 Bty's 8 x 25-pdr, all lost 16-22 Jan, matching J's '8 field guns'; a counter-battery hit
after air observation at Bakri; firing on 22 Jan against J's 'artillery silenced' on the 21st, in S27 `alt_ja`) and of Sarimbun (S34:
29 Bty fired at once on a red flare, 30 Bty never received a general DF call; the 8 guns lost there consolidated with the HQ RAA list,
not double counted). Of the regiment's 19 guns lost in action, 12 were lost through immobility (bogged after rain, tractors destroyed);
that went to R-WEAR-1, and the fire rates to a new hypothesis row R-ARTY-1 and the logistics file.

The HQ RAA (CRA) diary pass (v0.15) added text to twelve stands (S23, S24, S33-S39, S41, S45, S54) and unit ids C_5FD (S34) and
C_4ATKAUS (S34, S36, S39): no time, duration or outcome moved. The Jan-Feb log was rebuilt at Changi in Apr-May 42 after the original
was burnt; the notes file (pp.174-229: the 4 A Tk losses table, Notes for GOC, Changi interviews with the British artillery) is the
contemporary part, and each clause names which it rests on. Most of its artillery facts were already in the fields from the 8 Div GS,
2/10 and 2/15 Fd Regt passes, so they were consolidated (the citation added to the existing clause: 2/15's 8 guns, 19 Bty's 2 guns,
the MLC shoot, 2/10's 2,100 rds into Bukit Timah village, the 'piecemeal' orders). New are the 2/4 A Tk layout and losses by battery
(`def_atk_guns` filled for S34, S35, S36, S39 and S41, 18 -> 23; S39 moves the tank split to 16 stands with AT, 9 broken, and 2 without, 1),
the 23:00 11 Feb fire plan and its 04:00-05:30 shorts (S41), the Kranji DF timeline (S36), 2/15's 4,800 rds on 8/9 Feb (S34) and RA
18 Div's ~450 rpg in the last three days (S45). One JACAR conflict went to `alt_ja` (S34: DF at ~21:30 against J's 22:30 crossing).
The 90-day ammunition ration and the capitulation stocks went to the logistics file, and evidence to R-ARTY-1, R-C2-1, R-WEAR-1,
R-CUT-1, R-BRG-1, R-AMB-1 and R-CBT-2; R-ARTY-1 got a proposed parameter (per-regiment stocks with a BOD refill link).

The 2/12 Fd Coy RAE diary pass (v0.16) added text to ten stands (S22, S23, S24, S27, S33, S36, S46, S48, S51, S54) and C_2_12FDCOY
to the `def_units` of S22, S23, S36 and S46 (firing parties only; no `def_men` changed): no time, duration, outcome or coded field moved;
`demolition` went from empty to filled in S23, S24, S33 and S54 (23 -> 27), the only change in `analyse.py`'s output. The Jan-Feb log is a
fair copy made in captivity (the company destroyed its records on 10-11 Feb) but gives each demolition to the minute; the Dec log is
contemporary. It names the firing parties and their times for Gemencheh (blown 'about 1600', with 2/30's 16:10-16:20), the Gemas
bridges (evening 15 Jan, so the Div HQ log's 04:00 'R. Gemas' bridge is probably the Londah Halt rly bridge, which 2/12 reports only on
17 Jan), the Sembrong bridge (blown by 20:30, so between 27 Bde's 20:00 and 2/30's 21:00), the Ayer Hitam - Kulai - Tebrau sequence and
the island (W/T towers by 19:30 9 Feb; the Woodlands oil depot 'drawing and firing' at 04:00 10 Feb, the 27 Bde log's 04:00). It turns
two failures into causes: the 49.5 m bridge (27 Bde's 'Gordons failed 49 MP culvert') stood because the covering party withdrew early,
and the Kranji magazines because the keys were in Singapore and the road was cut by burning oil. Of 30 route obstacles it fired, 28 went
at the first firing, one after a second firing and one prematurely. The Segamat - Labis belt (six road obstacles and a rly bridge,
22:00 20 Jan - 02:30 21 Jan) is the best match in the campaign between a demolition list and a Japanese delay (J: 'about six bridges',
cycles held 40 min, lorries ~6.5 h behind, repairs complete ~48 h after the last blow); it is not a defensive stand, so it went to
R-BRG-1 (a proposed belt parameter) and the logistics file.

The 2/10 Fd Coy RAE diary pass (v0.17) added text to five stands (S31, S34, S35, S47, S48) and C_2_10FDCOY to the `def_units` of
S31 (the 2 Sec firing parties under 2/18 orders; no `def_men` changed): no time, duration, outcome or coded field moved; S31 `demolition`
went from empty to filled (27 -> 28), the only change in `analyse.py`'s output. The diary was reconstructed at Selarang after the
surrender, but its appendices give charge weights, circuits and results. It is the firing unit for the Mersing bridge, at 05:00 24 Jan
(the 22 Bde log's hour; 2/20 has 04:00 and 2/18 23:00 23 Jan, kept as variants), which had stayed primed and tested hourly from 8 Dec.
It also fired the Kahang bridge (02:30 25 Jan, at 34-83% of the calculated charge) and the Kluang road belt ending at Lenggor. On the
Kota Tinggi road it fired every bridge from 68.4 M to the 3 M culvert at 05:30 31 Jan, the last mainland demolition, and the party crossed
the Causeway at 06:30. At Ama Keng (S34) the company, about 240 men with 4 Brens and 4 Tommy guns, fought as infantry under 2/18. It
was about two-thirds of the group in Oakie's 08:30 charge and lost 11 killed, 5 missing and 21 wounded by 11:15, and all its transport,
because the 02:15 order said vehicles were not to be moved. Pooled with 2/12 and counted the same way, 66 fired route obstacles give
~0.92 complete at the first firing, ~0.05 incomplete (wet guncotton, faulty No 33 detonators, detonators wired in parallel; two of
three were made good the same night) and ~0.03 premature. That went to R-BRG-1 as a proposed parameter. The Jemaluang - Kota Tinggi -
Tebrau belt is not a stand and went to the logistics file.

The HQ RAE (CRE) diary pass (v0.18) added text to four stands (S24, S36, S47, S48) and no unit: no time, duration, outcome or
coded field moved and no field went from empty to filled, so `analyse.py` prints the same tables. The Jan-Feb log was written up at
Changi from memory (the papers were burnt on 10 Feb) and is thin on times; the Dec log is contemporary. It gives the CRE's account of
the Kranji ammunition dump (S36), which was not blown: 23 concrete magazines, no order to prepare them until 14:00 9 Feb, the road
blocked by burning oil, the keys in Singapore and the site in enemy hands on arrival. That account agrees with the Div HQ log's 14:00
and 03:00 and with 2/12. Its December entries put the Mersing charge out on 7 Dec and back on 8 Dec, which agrees with the 2/10
appendix except for six hours, and its entries for 28 Dec and 8 Jan date the 36 Coy RE A/Tk blocks behind Gemas (S24). None of the
three AIF engineer diaries records the Causeway demolition (S48). Two tactical non-firings, the Kranji dump and the rly bridge at
768146 (45 Army Tps Coy RE, the firing party overrun), went to R-BRG-1 as evidence for the non-firing draw proposed in v0.17. The
labour figures (700 labourers, '10-15% efficient') went to R-WEAR-1, and the loss of touch with the companies after the 11 Feb move
went to R-C2-2.

The HQ 8 Div AASC diary pass (v0.19) added text to three stands (S23, S26, S37) and no unit: no time, duration, outcome or coded
field moved and no field went from empty to filled, so `analyse.py` prints the same tables. The Jan-Feb log is a fair copy compiled at
Changi about April 1942 (dates good to a day, few times); the Oct-Dec file is contemporary. For the stands it gives the supply side:
45 Bde, reported cut off on 16 Jan, was found well supplied on 17 Jan while a single unescorted lorry had got through (S26); Gemas
used 'large quantities of gun amm' and little SAA (S23); and the Jurong Rd was jammed by the evacuation of the rear echelons on the
evening of 9 Feb, the night before S37. Its main content went to the logistics file (a new section, Dumps, echelons and reserves: the
Bukit Siput order of 2 echelons + 5 days + 50,000 gal cut to 1 echelon + 2-3 days + 20,000-30,000 gal at each of two sites, the
Mengkibol dump that could not issue in its first days, 90 days at Jerom Choh, 28 days in the island depots and 7 with units, a ~5 lb
ration) and to three new hypothesis rows in the rule ledger, R-SUP-1 (dumps and echelons, with the service's collapse into delivery at
dumps from 11 Feb), R-LIFT-1 and R-AIR-2. Its claim that no ammunition demand went unmet agrees with the field regiments' accounts once
delivery is separated from issue: from 11 Feb the AASC handed ammunition over at dumps and the regiments fetched it.

The 2/3 Res MT Coy diary pass (v0.20) added text to five stands (S05, S14, S16, S17, S26) and no unit: no time, duration, outcome or
coded field moved and no field went from empty to filled, so `analyse.py` prints the same tables. The logs are contemporary (typed
daily and initialled) and see the fighting from behind. The one change of substance is in S26 `alt_ja`: the company's D Sec, in harbour
at 82 MS, logged 'A Japanese Tank attack close by ... 9 of these tanks were destroyed' at 04:00 18 Jan, so four Australian unit diaries
(2/29, 2/4 A-Tk, 2/19, 2/3 Res MT) now put the Bakri tank attack on the morning of 18 Jan against J's night 19/20 Jan; the separate
2/29 and 2/19 clauses were folded into one, with 2/29's 8 tanks against the others' 9. The 8 Dec bombing at the Ledge went to S05
`notes`, not `air`, because it fell two days before the stand. The rest went to the logistics file and the rule ledger: convoy rates
(~18 mph planned, ~19 by day), 851 men in 30 lorries in 3 1/4 h, night lifts of ~25 miles taking 12 1/2 h, one vehicle lost to each of
cliff, mine, own demolition (Seremban bridge, 12 Jan) and air, and about ten air attacks in six weeks for one lorry destroyed
(proposed parameters in R-LIFT-1 and R-AIR-2).

The Adm HQ AIF Malaya diary pass (v0.21) changed no stand: the December log is a rear headquarters' and no stand falls in its period
and area, so `stands.csv` and the `analyse.py` output are unchanged. It added two `conf l` strength rows, the ration strengths fed at
Kluang on 10 Dec (2/29 Bn 850, less its rear company at Segamat; 2/30 Bn 991, including attached), which are feeding figures, not
battalion strengths. The rest went to the logistics file and the rule ledger: before contact the Segamat area held ~11 days' reserve
and 138,000 gal of petrol; 3rd-line ammunition was 'on wheels' at Johore Bahru from 9 Dec and a 156-ton dump from 16 Dec; rail was the
3rd-line carrier, and its throughput was set by labour at the railhead (about 290 wagons evacuated in five days, a 25-wagon train taking
12 1/2 h to unload); and air raids delayed the railway by hours without destroying wagons (R-SUP-1, R-LIFT-1, R-AIR-2).

The 8 Div Amm Sub Park diary pass (v0.22) added text to two stands (S25, S37) and no unit: no time, duration, outcome or coded field
moved and no field went from empty to filled, so `analyse.py` prints the same tables. Its January log survives only as two
reconstructions that differ by 1-4 days; the February pages were written at Changi. S37 gains the 6 h shelling of the Sub Park's A Sec
with 44 Ind Bde on the Jurong Rd on 8 Feb (4 vehicles lost), folded into the HQ AASC clause on the same road, and the 10 vehicles
abandoned there on the evening of 9 Feb; S25 gains Sgt Kassulke's ammunition delivery at Muar under fire on 15 Jan. The rest went to
the logistics file and the rule ledger: the driver limit (40 drivers for 34 lorries with 15 idle on 24 Jan, one driver a lorry against
the two the OC wanted; proposed parameter in R-LIFT-1), the lorry-borne ammunition point at Sedenak 24-30 Jan, and the Sub Park's end as
a 3rd-line carrier on 12 Feb (R-SUP-1). This pass also opened `logistics-evidence.md` with a "Summary for the supply model": 13
candidate parameters, all hypotheses, drawn from the four logistics passes (v0.19-v0.22) and the earlier evidence.

The HQ 8 Div GS addendum pass (v0.23) read the Changi syndicate reports of October 1942: treatises written from memory, generalisations
rather than logs. Only two give a fact about one stand: S34 gains the 2/4 MG syndicate's two MMG platoons in action 21:30-02:30 at
ranges down to 20 yd and not overrun (the same two platoons and the same ~5 h as the 2/4 MG diary, about an hour later at each end; start
kept), and S27 the 'approx 120 A.I.F. and [?] Indian wounded' shot at Parit Sulong, as a memory figure. No time, duration, outcome
or coded field moved, so `analyse.py` prints the same tables. The rest went to the rule ledger and the logistics file: the J loaded
~60 men with bicycles on a 3-ton lorry (up to ~80 on short hauls, from reports) against the C 15-20 (R-LIFT-1); the mortar ranges are
resolved (J 4-in ~4,000 yd against the C 3-in 1,500-1,600 yd; R-MORT-1); the J cut the road 1-2 mi beyond first contact (R-CUT-1);
five bridges blown in one night were overcome by morning, single blown spans jacked up and packed with timber (R-BRG-1); J front-line
troops were relieved every 24 h, C troops fought 15-18 h a day for up to a week (R-WEAR-1); and C commanders avoided wireless for fear
of D/F while the J cut lines as a drill (R-C2-1).

## First look at relationships

Small samples: read these as hypotheses, not estimates.

**Tanks.** 18 stands had Japanese tanks present: 10 of them ended broken, cut off or surrendered (v0: 9 of 17), against 1 of the 15
with tanks stated absent (v0.1: 12; the 3 new stands, all held). Median duration 28 h with tanks against 13 h without (v0.1: 18 h), but that comparison is confounded: the no-tank stands include the short
planned ambushes and the quick beach and causeway actions. The decisive tank actions are night or dawn road charges against positions
with little AT defence and failed or no demolitions: Asun (S03), Gurun (S07), Trolak (S13), Kampong Slim (S14), Bukit Timah (S38). Where AT
guns were sited and in action, tanks were stopped: Dipang check position (S10), Gemas (S23, 6 tanks), Bakri (S26, 8 tanks), Nee Soon
(S42, 3), Racecourse (S40), and Jitra on the first night (S04). This points to an AT-cover test (sited AT guns/mines yes/no) with a large
effect, rather than a continuous tank odds ratio. The Japanese summaries support it from the other side and sharpen it:
- **Asun (S03):** British AT guns were on the road but their crews were sheltering from a squall; tanks went through the whole depth
  in about 20 minutes for 1 killed and 4 wounded (jacar:C14110762700@1010). AT present but not manned counts as no AT.
- **Jitra (S04):** the tanks stopped at an AT ditch, minefield and pill-boxes; the position was broken by a 581-man infantry night
  attack, not by tanks (jacar:C14110762400@1004-1005).
- **Slim River (S13):** the Japanese would not attack by day, waited 13 h, and engineers removed the concrete obstacle, wire and mines
  before 10 medium tanks went 6 km through 7 lines in 3 h 10 min (jacar:C14110759300@0880-0882). Obstacles cleared at night defeat AT cover.
- **Bakri (S26):** one light company sent alone against AT guns sited on the road was "wiped out"; 14 Tk Regt lost 25 killed
  (jacar:C14110760300@0909, 0912). The Japanese lesson was "never less than a regiment, with a second wave".
So the test is AT weapons *sited, manned and with their obstacles intact*, which `def_atk_guns` does not yet code.

**Flank threat.** No stand with a flank threat of `both` held; 3 of 8 ended cut off (S17 Rawang-Serendah moved to `both`: the diary
has a company cutting the road behind Serendah). Stands with a coastal-landing threat lasted longest
(median 40 h) and none was broken (5 ordered withdrawals, Machang held): the landing threatened the rear and the defender left in time (Kampar, Telok Anson,
Batang Berjuntai). Infiltration alone was the commonest threat (24, with S50 Tapah and S53 Mandai Rd; S13 Trolak, where J sent two battalions round both flanks through jungle, moved from `none`) and produced most of the late, costly withdrawals. The two
cut-off-by-road-block stands (Parit Sulong S27, Senggarang S30) and the surrendered brigade (Layang Layang S32) all come after the higher
command ordered the force to stay put while its rear was being cut.

**Preparation.** `prepared` positions do not last longer here (median 12 h) because the class mixes ambushes, the island beaches and the
Jurong Line (abandoned under misread orders). The best-held positions (Kampar S11 81 h, Kota Bharu S01 23 h against a landing, Mersing,
Kuantan beaches) were prepared or fortified, and every `none`-prep stand bar one ended cut off or surrendered. Preparation looks like it
matters mainly through AT obstacles and depth, and the field to code next is "AT guns and mines sited and covering the road" (`def_atk_guns`
is only 17/54 filled).

**Night.** 6 of the 7 broken positions were broken at night (Gurun 01:30; Trolak 03:30; Muar river crossing night 15/16; Bukit Pelandok
counter-attack 04:00; Sarimbun 22:30; Bukit Timah 20:00-24:00); the exception, Asun, broke at 16:30 (Kirby) or 17:20-17:40 (J) in rain
and failing light. Jitra (S04) was also broken in at night (02:40-03:30, J), though the withdrawal came by day. The Japanese
lessons say it outright: attack at night, between the second half of the night and dawn. Night
favoured the attacker clearly.

**By month and axis.** December: 16 stands (S55, S56 added in v0.26), 2 broken, none cut off; January: 26 stands (S54 added in v0.7), 3 broken, 4 cut off, 1 surrendered, 3 held (the v0.2 stands S50-S52) (Muar and
Batu Pahat on the coast axis, where the Guards combined frontal pressure with landings and road blocks); February (island): 14 stands,
median 12 h, short and confused. The coast axis has the highest cut-off share (3 of 8). The trunk road gives 20 stands, mostly ordered
withdrawals after 1-2 days.

**Defender state.** Fresh units (17) mostly withdrew in order (13); exhausted units (15, S54 added in v0.7) supply 5 of the 12 broken or cut-off outcomes.
The fresh failures are the untrained 45 Ind Bde at Muar (S25), 53 Bde at Bukit Pelandok (S28), 22 Aus Bde at Sarimbun (S34, odds ~5:1)
and the Bakri force (S26, fresh AIF battalions with shattered Indian ones).

**Odds.** Still not computable as a series. Attacker strength is filled in 23/54 rows (v0.3: 21/52; v0.1: 21/49; v0: 16/48; v0.4 adds S23 coded from the 2/30 estimates, v0.7 S54 from the 2/26 log), mostly as battalions × 800. The
JACAR loss and strength tables give the first primary figures: Kota Bharu 5,318 attacking 2,400-4,000 (J loss 858, 16%); Jitra
broken at night by the 581-man Saeki Detachment against ~5,400 (about 1:9; J loss 110, 19%); Bakri 2,400-4,245 against 3,000-4,000
(J loss over the whole Muar-Parit Sulong battle 601 of 5,694, 10.6%). The ratio figures
the sources do give: Jitra, an advanced guard of about 2 battalions and a tank company against a division (kirby1:3758; J lost 27 killed
and 83 wounded, wig08:356); Sarimbun ~5:1 (kirby1:6891); Slim River, a tank company plus 1 battalion breaking 2 brigades (kirby1:4882). Odds
were not what decided most stands. Tanks against no AT, night, and the rear being cut were.

## Losses (where stated)

- Commonwealth loss rates on bad outcomes are very high: 1/14 Punjab ~200 of 800 back after Asun, and 2/1 GR ~460 of 550 not back
  next day, ~350 never rejoining (Bellers); 15 Bde reduced to a quarter at Jitra; 12 Bde 423 left after Slim River; 2/1 GR there
  ~300 marching, 250 missing, almost none rejoining (Bellers); 2/12 FF 220 all ranks after Kuantan (Condon: Kirby's '40 back' is one
  party); Muar force ~900 out of ~4,000 back after Parit Sulong; 22 Ind Bde lost entire.
- Stands that ended in an ordered withdrawal cost little: 2/30 Bn at Gemas 81 casualties in two days; Ayer Hitam 16; Nithsdale 92; Tapah rearguard (S50) 1 wounded;
  12 Bde at Chemor ~200.
- Japanese losses, now from the 25th Army loss tables: Kota Bharu 320 killed and 538 wounded of 5,318 (8-11 Dec; at least 137 of them in
  boat and shipping units); Jitra, Saeki Detachment 27 killed and 83 wounded of 581, almost all to shellfire (Asun alone 1 and 4);
  Muar-Bakri-Parit Sulong, Guards Division 348 killed and 253 wounded of 5,694 (17-22 Jan; Kirby's "a tank company plus a battalion"
  agrees); Singapore island 1,714 killed and 3,378 wounded, about 2/5 before landing, by division only. Slim River: not stated.
  11 Inf 3rd Coy lost 5 killed and 15 wounded on 12 Feb, 18 of the 20 to shell splinters.

## Conflicts between sources

| stand | conflict |
|---|---|
| S01 Kota Bharu | **resolved (v0.1):** JM-54's 02:15 and *Senshi Sōsho*'s 01:35 are Tokyo time (00:45, 00:05 Malaya); J beaching 00:30-00:50 fits Percival 00:25 and Wigmore ~00:30. Remaining: airfield taken 21:30 (J) vs shortly after ~22:00 (Kirby) |
| S04 Jitra | British withdrawal 17:30 Tokyo = **16:00** 12 Dec (*Senshi Sōsho* and the 25th Army summary: the front giving way) vs orders at 22:00 for withdrawal from midnight (kirby1:3741-3742); JM-54 credits 11 Div with 5,400 men, ~90 'tanks' (carriers/armoured cars) and ~54 AT guns (jm54:469-471) |
| S12 Telok Anson | 12 Bde at nightfall 2 Jan 'some seven miles east of Telok Anson' (kirby1:4357) vs 'two miles west of' Changkat Jong (wig10:458) |
| S15 Batang Berjuntai (v0.27) | J (5 Div combat report): the Ichikawa Det crossed the Sungei Selangor upstream of Batang Berjuntai on the night of 8/9 Jan against ~200 with mortars (jacar:C14110572000@0719; jacar:C14110572100@0729-0730) vs Kirby 'crossed unopposed night 9/10'; `end` kept at 00:00 10 Jan, J in `alt_ja` |
| S23 Gemas | Kirby 'several tanks' destroyed and ~80 casualties; Wigmore 6 tanks and 81 casualties (17 killed, 9 missing, 55 wounded) |
| S22 Gemencheh (v0.28) | J (5 Div southern combat report): the Mukaida Det had ~20 killed and ~60 wounded and sick from the evening of 14 Jan to 15 Jan (jacar:C14110573300@0835) vs 2/30 claims of 350-800 for the ambush alone; the J figure covers S22 and the morning of S23 |
| S52 Paloh (v0.28) | J (5 Div southern combat report): the Kawamura force destroyed the enemy at Paloh on the night of 23 Jan and its leading bn entered Chamek 09:30 and Niyor 15:00 24 Jan (jacar:C14110573400@0911; jacar:C14110573500@0918), with no check S of Paloh, vs Condon's 2/12 FF holding and containing the J there on 24 Jan (`held`); outcome kept, question in `CHANGELOG_jacar_div5_cr_south.md` |
| S34/S37/S40/S45 Sarimbun - Jurong - Racecourse - Sime Rd (v0.29) | J (5 Div Singapore combat report): 5 Div artillery opened fire for effect 13:30 8 Feb vs the 25th Army summary's 12:30-13:30 (S34); 5 Div's own loss table 547 KIA, 1,272 wounded (divisional units) vs the summary's 542 / 1,166 for 5 Div incl. attached units (S34, S45 `j_losses`); Pengsiang bridge secured with tanks 10:00 10 Feb vs the summary's 14:30 for the river line (S37); 13 Feb 'stalemate' under ever more violent artillery and mortar fire, Club House 06:30, vs Kirby's 'quiet 13th', and the cemetery heights (Hill 160 22:30 14 Feb, Pt 138 03:50 15 Feb) taken before the surrender vs 'still held' (S45; outcome kept). All in `alt_ja`, fields kept |
| S09 Chemor (v0.30) | J (I/4 Gds combat report No. 4): first contact at the S end of Sungei Siput 12:00 26 Dec (start moved from 14:00, Kirby 'afternoon'); enemy ≥1,200-1,300 with 7-8 field guns (battalion) vs ~600 with 4 guns (regimental order 30, 27 Dec) vs `def_men_hi` 2,400; J losses 47 of 548 vs Kirby 'at heavy cost'; J 'tanks' (3 claimed by AT guns) probably carriers. In `alt_ja`, fields kept |
| S16 Klang (v0.31) | J (I/4 Gds combat report No. 5): enemy ~1,000 with 'many tanks' N of Klang; point contact 15:00 10 Jan (start kept 12:00); J claims 'several hundred' casualties and ~1,000 'destroyed' (division commendation) against 4 POW in its own table and Kirby's ~200 survivors of Tester's force reaching Batu Tiga. In `alt_ja`, fields kept |
| S26/S29/S30 Bakri - Batu Pahat - Senggarang (v0.32) | J (I/4 Gds combat report No. 6): a 4 Gds telegram received 11:00 18 Jan has the attack at Bakri under way 'since early this morning' (S26: with Kirby and the Australian diaries, against the J summary's 19/20 Jan); the isolated battalion judged Batu Pahat left only on the evening of 26 Jan vs Kirby 20:30 25 Jan - 04:00 26 Jan (S29, end kept); II/4 Gds in action at Senggarang from 11:00 25 Jan vs Kirby's 08:00 ambush (S30, start kept); JM-54 names the seaborne battalion '2nd' vs the unit's own report I/4 Gds (changelog only). In `alt_ja`, fields kept |
| S21/S43/S44/S47 Kuala Krai - Pasir Panjang - Mersing (v0.33) | J (18 Div outline): Kuala Krai taken 21:00 19 Dec (text, 22:30 T) vs JM-54 19:30 (S21, end kept; Map 1 '2100' agrees with JM-54 if in Tokyo time); right wing (56 Inf) on Hill 270 by the evening of 13 Feb, Hill 226 taken by 114 Inf on 14 Feb against ~1,000 with tanks (S43/S44, Hill identifications open); Koba Det halted N of the Mersing R. from the evening of 21 Jan and attacked 10:00 26 Jan, after the coded end 00:00 26 Jan (S47, end kept). In `alt_ja`, fields kept |
| S36/S49/S53 Kranji - Paya Lebar - Mandai (v0.34) | J (I/4 Gds combat report No. 7): the second crossing wave held on the Johore shore until 02:30 10 Feb for lack of boats (S36: the J side of the 'slackening'); Gds Inf Gp orders judge the Mandai defenders 'Australian, withdrawing' at 10:30 11 Feb (S53, against 2/30's 11:00-11:30); 300 prisoners at Bidadari 06:30-09:00 14 Feb vs Prasad's three 2/10 Baluch coys captured on the night of 13/14 (S49, perhaps the same event); Guards ceasefire by telephone 18:50 15 Feb vs end 20:30 (S49, end kept); Gds/5 Div boundary 'extended' 14 Feb (Gds order 206) vs 'Army refused an extension' (5 Div report) (S45/S49 notes, for the user). In `alt_ja` or `notes`, fields kept |
| S34/S37/S41/S44 Pt 140 - Jurong Rd - Pt 200 - Gillman Barracks (v0.35) | J (III/114i combat report): ~400 Australian and Indian at Pt 140 9 Feb, 82 bodies (S34); ~1,000 on the Jurong Rd 10 Feb, 218 bodies, 30 PW, resistance to ~16:00 vs end 15:00 (S37, end kept); ~700 on 11 Feb and ~1,000 on 12 Feb, 102 and 214 bodies, contact on Pt 200 to 00:30 13 Feb vs end 23:00 (S41, end kept); ~200 'British and Australian' at Gillman Barracks 15:30-17:50 15 Feb, after the coded end 14:30 and unidentified (S44). Body counts kept out of `c_losses`. In `alt_ja`, fields kept |
| S36 Kranji - Causeway (v0.36) | J map (C14110793700): Guards main-body crossing 22:45 9 Feb T = 21:15 Malaya, vs the J divisional landing report 20:15 (0954) and Kirby 21:00; two J records an hour apart. In `alt_ja`, start kept 21:00 |
| S25-S28 Muar - Bakri - Parit Sulong - Pelandok (v0.37) | J map Sheet B (dates only): Bakri fighting 18-21 Jan vs coded end 07:00 20 Jan (S26); III/4 Gds block at the Parit Sulong bridge from the evening of 20 Jan vs start 07:30 21 Jan (S27); I/5 Gds at Pelandok to 24 Jan vs end 00:00 23 Jan (S28, as the J account already there). In `alt_ja`, fields kept |
| S30 Senggarang | evacuated by sea: ~2,700 (kirby1:5652) vs ~2,000 (perc:2653) |
| S06/S07 | Senshi Sōsho: Kawamura occupied Alor Star ~11:00 Tokyo (~09:30) 13 Dec, while Kirby has the river line held all day; reconcilable (town N of river) |
| S20, S26, S28, S43 and others | Japanese dates or times that differ after conversion (Machang taken 13 Dec; Bakri tank attack night 19/20 and road block 20 Jan; Pelandok; Hill 226 on 14 Feb): in `alt_ja`, listed in `CHANGELOG_jacar.md` section 2 (18 stands) |
| S11 Kampar | J tanks used from 1 Jan (jm54:767) vs Wigmore 'supported by tanks' throughout; J heavy losses only in the jawiki division summary (low confidence) |
| S01 Kota Bharu (v0.2) | withdrawal from the beaches: Kirby, Key's order at midnight vs Condon, 19:00 to a line through the KB pontoon bridge, reached 02:00 9 Dec (condon:p352); possibly two orders, both in `alt_ja` |
| S03 Asun (v0.2) | Bellers' 'Saeki Unit lost half its men and machines' (bellers:p81) rejected for JACAR Table 2 (27 k, 83 w of 581); Bellers' 12 medium + 24 light tanks (bellers:p74) probably the whole regiment, not the Asun force |
| S07 Gurun (v0.2) | break-through: Bellers 03:00 at the defile front, Gurun by 07:00 (bellers:p91) vs the 01:30 night attack (kept as the start of the attack); in `alt_ja` |
| S13 Trolak (v0.2) | Bellers 15 medium tanks, 7 knocked out at the 5/2 Punjab mine (bellers:p116) vs JACAR 10 medium, Kirby 3 knocked out; Bellers in `alt_ja` as the high value |
| S19 Kuantan (v0.2) | Kirby 'Cumming + 40 back' vs Condon 220 all ranks after Kuantan (the 40 are Sub Mehr Khan's party; condon:p371-373); Condon used, `strength_timeline.csv` corrected |
| S26/S27 Bakri - Parit Sulong (v0.3) | 2/29 diary: tank attack 06:45-07:15 18 Jan, 8 tanks (with Kirby and the 2/4 A-Tk diary, against J's night 19/20); road blocks behind 2/29 from 10:00 18 Jan (Kirby dawn 19th, J 20th); three tank attacks at Parit Sulong 21 Jan (with Kirby, against J's none). Diary in `alt_ja`, fields kept; the Jan-Feb log was written from memory |
| S26/S27/S34 Bakri - Parit Sulong - Sarimbun (v0.5) | 2/19 diary: 45 Bde briefing 09:45 18 Jan already knew of 9 tanks destroyed by 2/29 (a third Australian diary against J's night 19/20); tanks at Parit Sulong 21-22 Jan, 'total for the force 11' claimed (against J's none); Sarimbun: first report of the crossing 20:30, corrected in the same ink from 22:30 (J 22:30, Kirby 22:30; start kept). Within the diaries: Capt Maher (2/29) wounded 08:00 22 Jan (2/19) vs killed 22:00 21 Jan (2/29); night tank attack 22:00 (2/19) vs 19:30/20:30 (2/29); I.O. summaries date 18-23 Jan a day late |
| S31/S34/S47 Nithsdale - Sarimbun - Mersing (v0.6) | 2/18 diary: Nithsdale claim of 600 J casualties for 98 own vs J Koba Det 'broke a stubbornly resisting enemy' 6 km N of Jemaluang (Kirby 'so mauled'); Sarimbun bombardment from 07:00 vs J fire for effect from 07:30; Mersing: 2/20 in contact N of the river 21 Jan vs J at the NW side of Mersing 24 Jan (probably different events). Diary in `alt_ja`, fields kept; diary reconstructed, times not guaranteed. Within the diary: cease-fire ORs 330 (p.34) vs 339 (p.35) |
| S34/S47 Sarimbun - Mersing (v0.8) | 2/20 diary (written at Changi): Mersing contact 21 Jan and the bridge approaches rushed 05:00 22 Jan vs J Koba Det at the NW side of Mersing 24 Jan; Sarimbun 'definite reports of enemy landings in strength' 22:00 vs J 5 Div ashore 22:50 (start 22:30 kept). Diary in `alt_ja`, fields kept. Between diaries: Mersing Br blown 04:00 24 Jan (2/20) vs 23:00 23 Jan (2/18); Assheton killed 11:30 (2/20) vs after ~12:00 (2/18); Merrett's party ~50 (2/20) vs ~25 (2/18), on 2/29's left (2/20, Wigmore) vs right (2/19 App D) |
| S24/S33/S36 Fort Rose - Simpang Rengam - Kranji (v0.7) | 2/26 diary: Fort Rose surrounded but not attacked until it left 04:00-06:00 19 Jan vs J withdrawal from the afternoon of 18 Jan (fits 1/13 FFR on its right); Simpang Rengam first ground attack 15:00 27 Jan vs J broke in 14:30 (and D Coy 2/29 14:00, from memory), J's night attack at milestone 49 vs a quiet night in the log; Kranji landing 20:00 (2/26 log) / 21:00 (2/30 log) vs J 20:15 and Kirby 21:00 (start kept). Diary in `alt_ja`, fields kept. Within the diary: 29 Jan losses 6 killed 25 wounded (log) vs 12 killed 51 wounded (narrative); Shell depot blown 04:30 (2/26) vs oil tanks ~05:30 (2/30) |
| S24/S33/S36/S54 Fort Rose - Kranji (v0.9) | HQ 27 Bde diary: no JACAR conflict entered (its 14:30 first attack at Simpang Rengam agrees with J; its 21:30 first Kranji entry is a report time in a reconstruction). Between diaries: 2/26 withdrawal 19 Jan 2 killed 3 wounded (Bde) vs 'without casualties' (2/26); 29 Jan 2/26 losses 8 killed or missing 28 wounded (Bde) vs 6/25 (2/26 log) and 12/51 (narrative); 9/10 Feb no 24:00 order and no Oakes 03:00 change in the Bde log, Bde's line on the railway well N of the line 2/26 took; demolition 04:00 (Bde) / 04:30 (2/26) / ~05:30 (2/30); Oakes took over 08:30 8 Feb (Bde) vs 07:45 9 Feb (2/26); Gordons withdrawal from 49 MP 26 Jan ordered 18:30 (Gordons) vs unauthorised 19:00 (Bde) |
| S34/S36/S53 Sarimbun - Kranji - Mandai (v0.10) | 2/4 MG diary (from memory): Sarimbun barrage lifted 20:00/21:00, 15 Pl fired 20:15 and 13 Pl 21:00, 'about five hours' to 01:00/01:15, vs J crossing 22:30 (start kept; with 2/19 20:30, 2/20 22:00, 2/18 ~22:30); Kranji attack and landings 21:30 (matches 27 Bde) vs J 20:15 (start kept). Diary in `alt_ja`, fields kept. Between diaries: 27 Bde's order to 2/26 delivered 02:30 10 Feb 'hold ... then withdraw to pipeline', a third version beside the 2/26 log's 24:00 line and the Bde log's rly line; Mandai 11 Feb 8 Pl action 12:00 vs 2/30's 10:40-11:30 |
| S31/S34/S35/S41/S47 Nithsdale - Sarimbun - Bulim - Holland Rd - Mersing (v0.11) | 22 Bde log (fair copy typed at Changi): Sarimbun landings 21:45-23:00 on the 2/20 front vs J crossing 22:30 (in the consolidated S34 `alt_ja` clause, start kept); bombardment from 07:00/07:45 agrees with J's 07:30; Mersing contact 11:00 21 Jan vs J 24 Jan (S47 `alt_ja`). Between sources: 9 Feb counter-attack order 09:30-10:00 and cancelled 'shortly after' (Bde) vs 08:45 and 12:10 (2/29); Bulim armd-car ambush 06:30 (Bde) vs ~05:35 (2/18); Nithsdale 92 casualties (Bde, Kirby) vs 98 (2/18); Merrett's force pulled back 06:00 across Reformatory Rd (Bde) vs 05:45 under fire (2/19); X Bn ~450-550 (Bde App A) vs ~200 (Wigmore, replaced in S39) |
| S22/S34/S35/S36/S37/S39/S41 Gemencheh - Sarimbun - Holland Rd (v0.12) | HQ 8 Div GS log (reconstruction, times of report): Sarimbun landings reported 22:40 'at approx 2130' vs J crossing 22:30 (in the consolidated S34 `alt_ja` clause, start kept); Gemencheh '2/30 bn heavily engaged' 11:30 14 Jan, ~5 h before the ambush (S22 `notes`, not used); Bt Panjang tanks 22:00 10 Feb agree with J 21:30. Between sources: 9 Feb counter-attack order by telephone 09:30 (Div) vs Capt Butler 09:30 (Bde) and 08:45 (2/29); Bulim order 14:00 (Div) vs 15:00 phone and 00:01 written (Bde); three-brigade attack 15:00 (Div) vs 15:30 (Bde); X Bn 600 (Div) vs ~450-550 (Bde App A) and ~200 (Wigmore); Oakes appointed 11:30 7 Feb (Div) vs take-over 08:30 8 Feb (Bde) and 07:45 9 Feb (2/26); Taylor relieved 10:00 12 Feb (Div) vs hand-over 07:00 (Bde); no 27 Bde withdrawal permission in the Div log vs 22:30 'final permission' (Bde) |
| S31/S36/S41/S48 Nithsdale - Kranji - Holland Rd - Causeway (v0.13) | 2/10 Fd Regt diary (Jan-Feb typescripts a reconstruction signed at Changi 29 Mar 42): Kranji 'At approx 2100 hrs enemy assault ... began' and the DF report at 30 Bn HQ 21:00, with Kirby's 21:00, vs J landing 20:15 (S36 `alt_ja`, start kept). Between sources: Nithsdale barrage called 03:10 (60 Bty contemporary log) vs the Bde's 03:00 and 2/18's 03:15, all three ~900 rds; Kranji: DF fired all night with G Tp from 02:00 (2/10) vs 'no response to DF calls' 01:00 (27 Bde log) and 'no artillery DF' (2/26); G Tp out of 4.5-in rounds by 03:00 (2/10 typescript) vs withdrawn 04:30 running low (2/10 second account) vs 4-5 rpg left (2/30); the 11/12 Feb standing DF from 22:00, 3 rds a burst (2/10) vs 23:00, 5 rds (22 Bde log); Causeway blown 08:00 (2/10) vs 08:15 (Kirby), 07:30 (2/30) |
| S23/S25/S26/S27/S34/S54 Gemas - Muar - Bakri - Parit Sulong - Sarimbun - Kulai (v0.14) | 2/15 Fd Regt diary (written up in captivity): 65 Bty firing E ~40 / F ~150 rds and engaging tanks on 22 Jan vs J 'British artillery silenced' evening 21 Jan (S27 `alt_ja`, outcome kept). Between sources: CB hit on a 65 Bty gun 01:00 19 Jan (65 Bty) vs 24:00 19/20 Jan (2/19), same gun or two (S26); 29 Bty fired at once on a red flare ~22:00 8 Feb vs 2/19 'no artillery fire came' (S34); 8/9 Feb withdrawal order 03:00 / ~04:00 / ~05:00 within the one diary; 29 Bty fired all day 29 Jan vs 27 Bde 'unable to fire owing to air activity' (S54); 65 Bty rounds on 21-22 Jan vs 2/19's 100 rds left at 12:00 21 Jan (S27); Muar battery left 20:30 16 Jan vs the 17:00 end (S25, question for the user) |
| S23/S24 Gemas - Fort Rose (v0.4) | J 11 Inf 3 Coy has the enemy ~4 km W of Gemas at 12:55 16 Jan, a day after the 2/30 diary has the battalion gone (15:15 15 Jan); J '3 counter-attacks repulsed' 16-17 Jan vs two 2/30 patrol clashes. Diary in `alt_ja`, fields kept. Within the diary: Gemencheh blow 16:10 (log) / 16:15 / ~16:20 (narrative), first tank 09:15 (log) / ~08:00 (narrative) / 07:30 (2/4 A-Tk); narrative times used |
| S23/S24/S36/S46 Gemas - Londah Halt - Sembrong - Kranji (v0.16) | 2/12 Fd Coy diary (Jan-Feb a fair copy made in captivity): no JACAR conflict entered. Between sources: Londah Halt rly bridge demolished 04:00 15 Jan (27 Bde) vs no news at 24:00 15 Jan and 'complete demo' first reported 16:00 17 Jan (2/12); Sembrong bridge blown by 20:30 (2/12) vs 20:00 (27 Bde), 20:30 (2/30 log) and ~21:00 (2/30 Narrative 2; end kept); Yew Tee oil tanks burning across the road ~15:30 9 Feb (2/12) vs 19:30 (2/26, 27 Bde); Woodlands oil depot 04:00 (2/12, 27 Bde) vs 04:30 (2/26), ~05:30 (2/30), 09:30 (Div HQ) |
| S31/S34/S35/S47 Nithsdale - Ama Keng - Bulim - Mersing (v0.17) | 2/10 Fd Coy diary (reconstructed after the surrender): no JACAR conflict entered. Between sources: Mersing bridge 05:00 24 Jan (2/10, 22 Bde) vs 04:00 (2/20) and 23:00 23 Jan (2/18; S47, variants kept); 76 M bridge 20:00 25 Jan (2/10) vs 26 Jan (2/20, 22 Bde); Mt Austin bridge 16:00 (2/10) vs 14:10 29 Jan (22 Bde); Kota Tinggi bridge 01:45 (log) vs 01:15 (App 9); engineers under 2/18 at Ama Keng from 02:15 (2/10, ~240) vs 01:30 (2/18, ~200) (S34); Bulim line neighbour A Coy 2/19 on the left (2/10) vs the company on the left of 2/29 (22 Bde) (S35); Holland Rd minefield laid by 2/10 (2/10, 22 Bde) vs 2/12 (2/18) |
| S24/S36/S47 Batu Anam - Kranji - Mersing (v0.18) | HQ RAE diary (Jan-Feb written up at Changi from memory; Dec contemporary): no JACAR conflict entered. Between sources: Mersing charge primers back 03:00 8 Dec (2/10 App 4) vs the Adjt leaving 09:00 8 Dec 'to fix about arming' (HQ RAE) (S47); Kranji dump order 14:00 9 Feb (HQ RAE, Div HQ) vs 'the afternoon' (2/12), the 2/12 party stopped ~15:30 (S36); CRE conference bombed at 11:00 (2/10) vs a conference called for 13:00 (HQ RAE) |
| S23/S26/S37 Gemas - Bakri - Jurong Rd (v0.19) | HQ AASC diary (Jan-Feb a fair copy compiled at Changi ~Apr 42): no JACAR conflict entered. Between sources: 'At no time ... did any demands for amm fail to be met' (AASC) vs the AASC 'ceased to function' 11-12 Feb (2/15 Fd Regt) and regiments drawing from the BOD in their own vehicles (2/10 Fd Regt, HQ RAA 11 Feb): both hold if the AASC issued at dumps from 11 Feb; the Amm Sub Park ceased as a 3rd-line carrier at a conference at 20:00 11 Feb (AASC) |
| S05/S14/S16/S17/S26 Krohcol - Slim River - Klang - Rawang - Bakri (v0.20) | 2/3 Res MT Coy diary (contemporary): Bakri tank attack 04:00 18 Jan, 9 tanks, at the D Sec harbour at 82 MS (a fourth Australian diary against J's night 19/20; time least exact, start kept); 2/29 lifted to Bakri 09:30 17 Jan. Between sources: the HQ AASC diary has the company loaded for Java by 5 Feb, the Div HQ log has it lifting 2/29 to Tengah 8-9 Feb (logistics file) |
| S25/S37 Muar - Jurong Line (v0.22) | 8 Div Amm Sub Park diary (Jan reconstructions, Feb written at Changi): no JACAR conflict. Between sources: Sub Park told it would 'cease to function' 12 Feb vs the AASC's decision 20:00 11 Feb; Kluang aerodrome petrol cleared 22 Jan (AASC) vs 23 Jan (Sub Park); the Sedenak AP at the 22 MP with 21 + 8 vehicles (reconstruction 1) vs the 24 Mile Peg with 24 (App II, resume) |
| S34 Sarimbun (v0.23) | 2/4 MG syndicate report (Changi Oct 1942, from memory): two MMG pls in action 21:30 8 Feb - 02:30 9 Feb vs the 2/4 MG diary's 20:15/21:00 to 01:00/01:15 (same pls, ~5 h each) and J crossing 22:30; in `outcome_note`, start kept |

## Gaps (what the next pass needs)

Fill rate by field (of 54; v0.1 of 49 in brackets): def_men_lo 17 (16), def_men_hi 34 (31), def_atk_guns 23 (17; S25 added in v0.14, S34, S35, S36, S39 and S41 in v0.15), att_men_lo 20 (18),
att_men_hi 21 (20), att_tanks 33 (30), att_arty_note 23 (18; S26 and S33 added in v0.14), air 21 (18; S36 added in v0.13), demolition 28 (21; S23, S24, S33 and S54 added in v0.16, S31 in v0.17), c_losses 41 (29; S24, S33, S36 and S54 added in v0.7, S35, S41 and S47 in v0.8, S37 in v0.10), j_losses 29 (21; S35 added in v0.3, S53 in v0.4, S33 and S54 in v0.7),
cut_off_men 20 (17), alt_ja 24 (18; S34 added in v0.5, S31 and S47 in v0.6, S33 in v0.7). The three v0.2 stands and S53 (v0.4) have no `att_units` (the sources do not name the Japanese unit).

1. **Japanese strength and losses per stand.** The main gap, now partly filled for Kota Bharu, Jitra and Bakri-Parit Sulong from the
   25th Army summaries (loss tables by unit); the island losses are by division only, and Slim River has none. JM-54 names the attacking units but rarely numbers; *Senshi Sōsho* vols 1 and 24
   (via jawiki, or the scans) give regiment-level casualties for Kota Bharu and would for Kampar, Slim River, Muar and the island. Without
   them odds and the loss-exchange ratio cannot be fitted.
2. **AT defence actually in action** (guns sited, mines laid, demolitions ready) for each stand. Kirby gives it for the famous stands only;
   the 80th and 2/4th Anti-Tank Regiment war diaries (or Prasad's battery-level text) would fill it.
3. **Defender strength at the start** of each stand, not establishment: Prasad and the unit war diaries give rifle strengths; the
   `strength_timeline.csv` rows are mostly after-action.
4. **Number of tanks** in each tank attack (only Gemas, Slim River, Bukit Timah, Gopeng, Gurun are counted).
5. **Air**: whether J close air support was used at the stand (18/48 mentioned).
6. Stands still missing or thin: Krohcol at Betong/Kroh 12-15 Dec; Kuala Kangsar and Perak river (unopposed); Kampar Sahum road; Slim
   River detail from Prasad; Rawang/Serendah 8-10 Jan (S17, l; the 11 Inf diary now times Serendah, a split candidate); Niyor and Kluang 24-25 Jan (counter-attacks rather than stands; Paloh 24 Jan added as S52, conf l); Kulai 29 Jan (added as S54 in v0.7, from 2/26 only);
   island: 2/26 Bn Kranji detail (in S36 since v0.7), 11 Div Mandai 10-11 Feb (2/30 Bn's 11 Feb fight added as S53; the 11 Div side still missing), Opium Hill (Malay Regt) from Wigmore/Prasad, the Thomson Road battalions.
7. Japanese-side view of each stand's end (when they judged the position taken), to check end times: JM-54 gives it for about a third of
   the stands, the JACAR summaries for most of the stands they cover. Remember they are in Tokyo time.
8. An `at_cover` column (AT weapons sited, manned, obstacles intact: y/n/partial) to replace the `def_atk_guns` proxy; Asun, Jitra,
   Slim River and Bakri now have the Japanese side of it.

## Implications for the combat model (first pass)

- Resolve each stand as a hazard per turn, not a single roll: the duration distribution (median ~30 h, long right tail) fits a per-12-h
  loss chance of roughly 0.2-0.35 for a typical brigade, scaled up by tanks-without-AT, night attacks and exhaustion, and down by
  preparation and AT cover.
- Separate the **end mode** from the timing: when a position falls, the mode (orderly withdrawal / broken / cut off) depends mainly on
  whether the rear is already cut (flank_threat realised, road block behind), not on frontal odds. All 5 cut-off outcomes had a road block,
  captured bridge or tanks behind the position.
- Make the player's choice to stay or go meaningful: on this record, the disasters (Asun, Batu Pahat-Senggarang, Bakri-Parit Sulong, Layang
  Layang) come from orders to hold that ran past the moment of a safe withdrawal, and the clean ordered withdrawals cost a tenth as much.
- Road blocks behind a road-bound force (JACAR Bakri): three single-battalion Japanese blocks were set within ~36 h of first contact;
  the inner one was forced after ~32-36 h at the cost of a day's fighting, the outer two (Parit Sulong bridge ~42 h, Pelandok ~4 days)
  were never passed. A second block behind the first is effectively impassable to a trapped brigade.
- AT cover as a state, not a count: obstacles can be cleared by engineers in a night (Slim River) and guns can be unmanned (Asun), so
  AT cover should be something the attacker can remove with time and the defender can lose to surprise.
