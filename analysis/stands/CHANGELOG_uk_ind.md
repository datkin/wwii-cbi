# Stands table: changes from the 2/1 GR and 2/12 FF unit histories (2026-12-19)

Applies every A and B proposal, and the three C (new stand) candidates, in `sources/uk_ind/STANDS_NOTES.md` (Bellers 1956, *The 1st King
George V's Own Gurkha Rifles* vol. II, for 2/1 GR; Condon 1962, *The Frontier Force Regiment*, for 2/12 FF) to `stands.csv`, and one
correction to `units/strength_timeline.csv`. Not committed.

**Conventions.**
- Citation: `bellers:pNN` / `condon:pNNN` (printed page numbers; see `sources/uk_ind/2-1GR/README.md` and `2-12FF/README.md`). Every
  citation used in a changed field was also appended to that stand's `sources`.
- Times are Malayan local time (the unit histories use it; no conversion needed).
- "Add" proposals were appended to the existing text with "; "; nothing existing was removed except the two clauses the notes replace
  outright (S14 `cut_off_men`, S19 `c_losses`; shown in full) and the replaced values (S03 `end`, `def_men_lo`, `cut_off_men`; S19 `end`;
  S32 `end`; S21 `conf`). In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ …".
- `duration_h` recomputed wherever `end` changed, rounded to the nearest hour half-to-even, as in the existing column (e.g. S28 82.5 → 82,
  S04 27.5 → 28).
- The text is kept ASCII, like the rest of `stands.csv` (en dashes as "-", "32½" as "32 1/2").

**Options chosen** (where the notes offered a choice): S04 `end` kept at 00:00, the 04:30 rearguard fact in `notes`; S07 03:00 break in
`alt_ja` (01:30 start kept); S11 note only, `end` unchanged; S13 Bellers' 15 tanks in `alt_ja` as the high value; S01 both withdrawal
times in `alt_ja`; S19 `end` → 1942-01-04T03:00 (no sub-stand); S21 `conf` → m; S32 `end` → 17:00; S03 `end` → 19:30.

**Totals.** 65 field changes in 16 existing stands (S01, S02, S03, S04, S06, S07, S11, S13, S14, S18, S19, S20, S21, S32, S40, S45;
16 of them are the `sources` additions), plus 3 new stands (S50-S52, section 2). Three ends and durations change: S03 11 → 12 h, S19 60 → 67 h,
S32 116 → 120 h. One confidence change: S21 l → m. Unit ids added to `def_units`: C_2_1GR (S04, S07), C_2_2GR (S06, S07, S45), C_2_9GR
(S07), C_2_12FF (S20, S21, S40), C_5_11SIKH (S40); all already existed in `units/units.csv`, so no unit rows were added.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S03 | end | 1941-12-11T18:50 | 1941-12-11T19:30 | bellers:p75-77;bellers:p334 | C Coy 2/1 GR held 'for an hour' after A Coy and broke out 19:30; old 18:50 was the J sighting of the first British falling back (bellers:p75-77; bellers:p334) |
| 2 | S03 | duration_h | 11 | 12 |  | end changed (11.5 h, rounded half-even as in the column) |
| 3 | S03 | alt_ja | break: J Asun 17:20-17:40 (jacar:C14110762400@1001) vs Kirby… (kept) | + Bellers' outpost timings (18:15-19:30) fall inside JACAR Chichi-pachang 17:50-19:10 Malaya; both have an intact bridge with failed charges and an infantry crossing of the swamp under mortars, which supports Chichi-pachang = 2/1 GR Asun outpost (bellers:p74-76) | bellers:p74-76 |  |
| 4 | S03 | def_men_lo | 1600 | 1350 | bellers:p67;bellers:p78 | 2/1 GR '550-odd' in action, D Coy detached (bellers:p67; bellers:p78), + 1/14 Punjab ~800 |
| 5 | S03 | c_losses | 1/14 Punjab: only ~200 incl. brigadier rejoined (kirby1:3669… (kept) | + 2/1 GR: ~350 missing, 20-30 killed; 90 assembled 12 Dec; ~200 eventually rejoined; OC 23 Fd Coy killed (bellers:p75; bellers:p78-79) | bellers:p75;bellers:p78-79 |  |
| 6 | S03 | cut_off_men | most of 2 bns; ~1,400 dispersed (derived from 200 rejoining) | ~1,060 not back next day (1/14 Pjb ~600 of ~800, bellers:p74; 2/1 GR ~460 of 550, bellers:p78-79); ~350 of 2/1 GR never rejoined | bellers:p74;bellers:p78-79 | old: most of 2 bns; ~1,400 dispersed (derived from 200 rejoining) |
| 7 | S03 | notes | Classic tank shock vs untried Indian troops; delay role but … (kept) | + def_men_lo 1350 = 2/1 GR '550-odd' in action (D Coy detached; bellers:p67; bellers:p78) + 1/14 Punjab ~800; def_men_hi 1600 = establishment 2 bns. Bellers' 'Saeki Unit lost half its men and machines' (bellers:p81) rejected: JACAR Table 2 (27 k / 83 w of 581) stands. Bellers 12 medium + 24 light tanks, 36 AFVs + 45 lorries (bellers:p74), probably the whole regiment; att_tanks unchanged | bellers:p67;bellers:p78;bellers:p81;bellers:p74 |  |
| 8 | S03 | demolition | Asun bridge NOT blown: tanks rushed it, OC 23 Fd Coy killed … (kept) | + Boys AT rifle hit 3 tanks at the causeway; column waited for its infantry to clear the bridge (bellers:p75) | bellers:p75 |  |
| 9 | S04 | notes | Senshi Sosho (jawiki) and J give the British withdrawal at 1… (kept) | + 11 Div permission 20:30, orders to brigades ~22:30 (bellers:p83). 2/2 GR left the Bata 02:30 after the Iron Bridge was blown; 2/9 GR rearguard at M.S. 10 fought out 04:30 13 Dec with 27 casualties (bellers:p84): end kept at 00:00 (ordered withdrawal), last contact 04:30. 2/1 GR: 90-strong remnant in line E of the road 12-13 Dec (bellers:p82); 61 of 2/1 GR at Bt Penia with the Jat coy (bellers:p78; bellers:p85) | bellers:p83;bellers:p84;bellers:p82;bellers:p78;bellers:p85 |  |
| 10 | S04 | def_units | C_11DIV;C_15BDE;C_6BDE;C_28BDE;C_JATPJB;C_1LEIC;C_2ESURREY;C_2_16PJB;C_1_8PJB;C_2_2GR;C_2_9GR;C_155FD;C_22MTN;C_80ATK | C_11DIV;C_15BDE;C_6BDE;C_28BDE;C_JATPJB;C_1LEIC;C_2ESURREY;C_2_16PJB;C_1_8PJB;C_2_2GR;C_2_9GR;C_155FD;C_22MTN;C_80ATK;C_2_1GR | bellers:p82 | 90-strong 2/1 GR remnant in line E of the road 12-13 Dec (bellers:p82) |
| 11 | S04 | cut_off_men | several companies never got the order; left in small parties… (kept) | + 2/1 GR remnant (90) never received the withdrawal order and marched 24 mi round the enemy to the Kedah line by 18:00 13 Dec (bellers:p84-86); Bt Penia group left after dark 13 Dec and was ambushed (bellers:p334); Leicesters saved about a quarter of 800 (bellers:p85) | bellers:p84-86;bellers:p334;bellers:p85 |  |
| 12 | S06 | def_units | C_11DIV;C_6BDE;C_28BDE;C_2_9GR | C_11DIV;C_6BDE;C_28BDE;C_2_9GR;C_2_2GR | bellers:p83;bellers:p86 | 28 Bde intermediate line: 2/9 GR at Alor Star, 2/2 GR to the E (bellers:p83; bellers:p86) |
| 13 | S06 | notes | Senshi Sosho: Kawamura reached and occupied Alor Star ~09:30… (kept) | + 2/2 GR E of 2/9 GR on the 28 Bde intermediate line (bellers:p83; bellers:p86); end 18:00 confirmed: line being evacuated as the 2/1 GR party arrived 'just before 1800' (bellers:p86) | bellers:p83;bellers:p86 |  |
| 14 | S07 | alt_ja | (empty) | + break: Bellers, the blitz broke through the defile front at 03:00 and reached Gurun by 07:00; 28 Bde HQ attacked, BM killed (bellers:p91) vs Kirby/Prasad night attack 01:30 (start of the attack, kept) | bellers:p91 |  |
| 15 | S07 | def_units | C_11DIV;C_6BDE;C_28BDE;C_15BDE;C_88FD;C_1_8PJB;C_2ESURREY | C_11DIV;C_6BDE;C_28BDE;C_15BDE;C_88FD;C_1_8PJB;C_2ESURREY;C_2_1GR;C_2_2GR;C_2_9GR | bellers:p91 | 28 Bde battalions at Gurun (bellers:p91) |
| 16 | S07 | notes | (empty) | + 2/1 GR ~250 strong and not engaged (bellers:p91) | bellers:p91 |  |
| 17 | S07 | cut_off_men | 1 coy 2/9 GR (prasad:3632) (kept) | + the 2/9 GR coy rejoined with 70 men six days later (bellers:p93); Selby's rearguard column of ~1,000 came out through blown bridges between 14:00 15 Dec and 01:00 16 Dec (bellers:p92-94); 2/9 GR carrier and mortar platoons lost all their vehicles (bellers:p93) | bellers:p93;bellers:p92-94 |  |
| 18 | S11 | notes | Key 'held' example: prepared, good obs and artillery; ended … (kept) | + Stokes Force (5/14 Pjb, 2/1 GR, 7 Mtn Bty) on the W flank at Temoh; 5/14 attacked 02:00-05:00 3 Jan as rearguard after 15 Bde passed through at midnight (bellers:p106-108); end kept at 21:00 2 Jan (rearguard fight not a separate stand) | bellers:p106-108 |  |
| 19 | S13 | alt_ja | end: J tanks at Trolak 06:40 (Tokyo 08:10; jacar:C1411075930… (kept) | + tanks (high value): Bellers led by 15 medium tanks; at the 5/2 Punjab mine '7 tanks knocked out and two hours' delay'; start 03:45 (bellers:p116); JACAR 10 medium and Kirby 3 knocked out preferred | bellers:p116 |  |
| 20 | S14 | cut_off_men | 2/1 GR (~800 est) lost; many swept away crossing river (wig10:617-618) | 2/1 GR ~300 marching, 250 missing, ~100 of these escaped the field but almost none rejoined (bellers:p116; bellers:p122); many swept away crossing river (wig10:617-618) | bellers:p116;bellers:p122 | old clause: 2/1 GR (~800 est) lost |
| 21 | S14 | c_losses | 28 Bde reduced to a third; 2/1 GR lost; 2/2 GR + 2/9 GR 750 … (kept) | + 2/2 GR saved ~400, 2/9 GR ~300 after losing about half (bellers:p121); 2/1 GR strength on 6 Jan was 9 BO, 16 GO, 430 GOR (bellers:p116) | bellers:p121;bellers:p116 |  |
| 22 | S14 | notes | Spearhead: 1 tank coy + 1 bn 42 Inf in MT + engineers (kirby… (kept) | + 2/1 GR caught in column of route near M.S. 71 at ~07:30, 12 mi behind the front; the Div deploy order (received 06:45, passed on 06:50) put it on the road and 12 Bde had sent no warning (bellers:p117); a dozen tanks halted 10 min firing into the rubber and the battalion dispersed (bellers:p118); tanks halted by 155 Fd Regt near M.S. 79 (bellers:p121-122) | bellers:p117;bellers:p118;bellers:p121-122 |  |
| 23 | S45 | def_units | C_18DIV;C_53BDE;C_54BDE;C_55BDE;C_1CAMB | C_18DIV;C_53BDE;C_54BDE;C_55BDE;C_1CAMB;C_2_2GR | bellers:p138-140 | 2/2 GR with A Coy 2/1 GR under 53 Bde from 11:00 14 Feb (bellers:p138-140) |
| 24 | S45 | notes | Ends by capitulation, not tactical defeat; exclude from dura… (kept) | + 2/2 GR (with A Coy 2/1 GR) under 53 Bde from 11:00 14 Feb, filling the gap at the Thomson/Braddell Rd junction, move unopposed (bellers:p138-140); cease-fire ordered for 16:00 15 Feb, firing in this sector continued to 21:00 (bellers:p141) | bellers:p138-140;bellers:p141 |  |
| 25 | S01 | outcome_note | two strong points lost by 03:45; counter-attacks by 2/12 FF … (kept) | + Condon: withdrawal ordered 19:00 to a line through the KB pontoon bridge, reached 02:00 9 Dec (condon:p352) | condon:p352 |  |
| 26 | S01 | alt_ja | end: J airfield rushed from 19:30, completely taken 21:30 (T… (kept) | + withdrawal order: Kirby, Key ordered withdrawal from the beaches at midnight vs Condon 19:00 to a line through the KB pontoon bridge, reached 02:00 9 Dec (condon:p352); possibly different orders, both kept | condon:p352 |  |
| 27 | S01 | c_losses | 3/17 Dogras beach troops 'wiped out almost to a man' (perc:1… (kept) | + 2/12 FF: B Coy ~30 lost (many drowned) in the failed Sabak counter-attack; Capt Medappa (A Coy) and Sub Shiraz Khan (C Coy) killed (condon:p350-352) | condon:p350-352 |  |
| 28 | S01 | notes | prep: beaches heavily wired with concrete MG pill-boxes ~100… (kept) | + RAF evacuated airfield early afternoon (condon:p350); J crossed the Pengkalan Chepa at dusk against two 2/12 FF platoons on 1.5 mi of bank (condon:p351-352) | condon:p350;condon:p351-352 |  |
| 29 | S02 | outcome_note | right flank attacked 06:30 and infiltrated; Key withdrew by … (kept) | + dawn attack; further withdrawal ordered 08:30 (condon:p354); the 2/12 FF HQ party (~40) was surrounded at Kisna Dua and broke out by bayonet charge (condon:p355) | condon:p354;condon:p355 |  |
| 30 | S02 | cut_off_men | many small parties lost or cut off, rejoining 10 Dec (kirby1… (kept) | + 2/12 FF at 140 on 10 Dec, back to ~700 by 12 Dec (condon:p356): about 80% rejoined within 48 h | condon:p356 |  |
| 31 | S20 | def_units | C_8BDE;C_4_19HYD | C_8BDE;C_4_19HYD;C_2_12FF | condon:p356-358 | brigade rearguard throughout (condon:p356-358) |
| 32 | S20 | outcome_note | attacks on 12th and 13th driven back after heavy fighting; t… (kept) | + Condon: J patrols 12 Dec; main attack shortly after dawn 13 Dec repulsed, Baluch counter-attack through Machang; position left the same day (condon:p356; condon:p358) | condon:p356;condon:p358 |  |
| 33 | S21 | def_units | C_8BDE | C_8BDE;C_2_12FF | condon:p357 | Pasir Gajah action and entrainment (condon:p357) |
| 34 | S21 | notes | Little fighting; a planned rail evacuation. Kirby date 'roth… (kept) | + Pasir Gajah: dawn attack 16 Dec repulsed, 2/12 FF ~12 killed; 2/12 FF entrained at Kuala Krai 18 Dec (condon:p357); supports start 16 Dec | condon:p357 |  |
| 35 | S21 | conf | l | m |  | second source (Condon) confirms the 16 Dec contact and the rail evacuation |
| 36 | S18 | c_losses | Garhwalis ~300 strong after (kirby1:4700); 2 coys cut off (k… (kept) | + A Coy 2/12 FF destroyed: 27 survivors (7 + 20 who walked to Endau); its wounded and followers massacred at a road block 30 Dec (condon:p362-363) | condon:p362-363 |  |
| 37 | S18 | cut_off_men | 2 coys (~250 est) (kept) | + confirmed: A Coy 2/12 FF plus a scratch Garhwali coy (condon:p362) | condon:p362 |  |
| 38 | S18 | notes | Defence plan changed mid-battle by higher command (preserve … (kept) | + J crossed the Balok and Nior night 29/30 Dec; first contact Bukit Tinggi 30 Dec (condon:p360); ferry destroyed evening 31 Dec (condon:p363) | condon:p360;condon:p363 |  |
| 39 | S19 | end | 1942-01-03T20:00 | 1942-01-04T03:00 | condon:p365-367;condon:p369;condon:p371-372 | dusk assaults from ~19:00 (condon:p365-367); Bn HQ held to 21:00 (condon:p369); withdrawing parties ambushed at the Gambang road defile ~23:00 3 Jan and in the early hours of 4 Jan (condon:p371-372) |
| 40 | S19 | duration_h | 60 | 67 |  | end changed (67 h, rounded half-even as in the column) |
| 41 | S19 | outcome_note | J crossed river upstream and infiltrated towards airfield 1-… (kept) | + Condon: abandonment learnt the morning of 3 Jan (condon:p364); assault 2 'about one battalion' over the wire on a 200 yd front (condon:p367); D Coy ordered off the defile shortly before the ambush (condon:p370); Bn HQ held to 21:00, defile ambushes ~23:00 3 Jan to early 4 Jan (condon:p369; condon:p371-372) | condon:p364;condon:p367;condon:p370;condon:p369;condon:p371-372 |  |
| 42 | S19 | c_losses | 2/12 FF rearguard mostly lost: Cumming + 40 back (kirby1:4713); brigade at two-thirds strength by 6/7 Jan (kirby1:4714) | 2/12 FF total 220 all ranks after Kuantan (incl. D Coy, not engaged) (condon:p372-373); the 40 (kirby1:4713) are Sub Mehr Khan's party, which rejoined at Maran 5 Jan (condon:p371; condon:p373); Cumming was evacuated wounded by carrier (condon:p369); brigade at two-thirds strength by 6/7 Jan (kirby1:4714) | condon:p372-373;condon:p371;condon:p373;condon:p369 | old clause: 2/12 FF rearguard mostly lost: Cumming + 40 back (kirby1:4713) |
| 43 | S19 | j_losses | (empty) | + 42 dead counted at the Bde signal exchange (condon:p367); a Japanese general's claim of 1,000 casualties from shelling 31 Dec-2 Jan (hearsay, condon:p364) | condon:p367;condon:p364 |  |
| 44 | S32 | end | 1942-02-01T12:00 | 1942-02-01T17:00 | condon:p379;condon:p380 | contact at 11:00 cost 2/12 FF ~20 men (condon:p379); capitulation decided 'late into the afternoon' (condon:p380) |
| 45 | S32 | duration_h | 116 | 120 |  | end changed (120.5 h, rounded half-even as in the column) |
| 46 | S32 | notes | Failure of lateral coordination along railway; railway axis … (kept) | + start: 2/12 FF held a covering position N of Layang-Layang from the late afternoon of 26 Jan, which the Japanese bypassed (condon:p377); start kept at 27 Jan 16:30 | condon:p377 |  |
| 47 | S32 | c_losses | brigade lost; ~350 + HQ remained by end (strength_timeline C… (kept) | + 2/12 FF ~60 on 31 Jan, under 12 on 1 Feb; losses mainly straggling from exhaustion (condon:p378-380) | condon:p378-380 |  |
| 48 | S40 | def_units | C_4NORF;C_1_5SHERW;C_1CAMB;C_4SUFF;C_100LTSQN | C_4NORF;C_1_5SHERW;C_1CAMB;C_4SUFF;C_100LTSQN;C_5_11SIKH;C_2_12FF | condon:p383-384 | composite bn under Parkin, Massy Force 11 Feb and Tom Force 12 Feb (condon:p383-384) |
| 49 | S40 | notes | (empty) | + 5/11 Sikh + 2/12 FF composite bn under Parkin, in Massy Force 11 Feb and Tom Force 12 Feb (condon:p383-384); 2 tanks probed down Bukit Timah Rd ~midday 12 Feb and withdrew when fired on; Australian artillery shelled the forward coys 12 Feb and again 13 Feb (condon:p384) | condon:p383-384;condon:p384 |  |
| 50 | S03 | sources | kirby1:3653-3674;kirby1:3658;kirby1:3759;jm54:466-489;jm54:4… (kept) | + bellers:p74-76;bellers:p75;bellers:p78-79;bellers:p74;bellers:p67;bellers:p78;bellers:p81;bellers:p75-77;bellers:p334 |  | unit-history citations |
| 51 | S04 | sources | kirby1:3640-3660;kirby1:3685-3760;kirby1:3767;jm54:469-520;w… (kept) | + bellers:p83;bellers:p84;bellers:p82;bellers:p78;bellers:p85;bellers:p84-86;bellers:p334 |  | unit-history citations |
| 52 | S06 | sources | kirby1:3827-3845;prasad:3448;jawiki:J_KAWAMURA@1941-12-13 (kept) | + bellers:p83;bellers:p86 |  | unit-history citations |
| 53 | S07 | sources | kirby1:3845-3878;prasad:3449-3470;prasad:3597;prasad:3626;pr… (kept) | + bellers:p91;bellers:p93;bellers:p92-94 |  | unit-history citations |
| 54 | S11 | sources | kirby1:4308-4360;jm54:761-773;wig10:417-461;jawiki:J_5DIV (kept) | + bellers:p106-108 |  | unit-history citations |
| 55 | S13 | sources | kirby1:4745-4825;kirby1:4881-4896;wig10:599-621;jm54:831;jac… (kept) | + bellers:p116 |  | unit-history citations |
| 56 | S14 | sources | kirby1:4835-4881;wig10:599-621;jacar:C14110759300@0881-0882;… (kept) | + bellers:p116;bellers:p122;bellers:p121;bellers:p117;bellers:p118;bellers:p121-122 |  | unit-history citations |
| 57 | S45 | sources | kirby1:6863-6866;kirby1:7013;kirby1:7035-7053;kirby1:7089-70… (kept) | + bellers:p138-140;bellers:p141 |  | unit-history citations |
| 58 | S01 | sources | kirby1:3245-3247;kirby1:3360-3388;kirby1:3397;perc:1034-1037… (kept) | + condon:p352;condon:p350-352;condon:p350;condon:p351-352 |  | unit-history citations |
| 59 | S02 | sources | kirby1:3391-3397;prasad:2824-2850;jm54:646;bp:890-893;perc:1… (kept) | + condon:p354;condon:p355;condon:p356 |  | unit-history citations |
| 60 | S20 | sources | kirby1:3883-3887;wig09:9;bp:905;wig08:133;jacar:C14110756400… (kept) | + condon:p356;condon:p358;condon:p356-358 |  | unit-history citations |
| 61 | S21 | sources | kirby1:3885-3887;jm54:649-650;jacar:C14110756400@0755;jacar:… (kept) | + condon:p357 |  | unit-history citations |
| 62 | S18 | sources | kirby1:4668-4701;kirby1:4663-4667 (kept) | + condon:p362-363;condon:p362;condon:p360;condon:p363 |  | unit-history citations |
| 63 | S19 | sources | kirby1:4699-4714;C_2_12FF strength_timeline kirby1:4709 (kept) | + condon:p364;condon:p367;condon:p370;condon:p369;condon:p371-372;condon:p372-373;condon:p371;condon:p373;condon:p365-367 |  | unit-history citations |
| 64 | S32 | sources | kirby1:5714-5792;perc:2671;prasad:5531 (kept) | + condon:p377;condon:p378-380;condon:p379;condon:p380 |  | unit-history citations |
| 65 | S40 | sources | kirby1:6754-6763;kirby1:6782-6783;kirby1:6811-6837;jacar:C14… (kept) | + condon:p383-384;condon:p384 |  | unit-history citations |

## 2. New stands

| stand | name | start - end (h) | def_units | outcome | conf | lat/lon |
|---|---|---|---|---|---|---|
| S50 | Tapah rearguard (28 Bde) | 1942-01-03 11:00 - 16:00 (5) | C_28BDE;C_2_1GR;C_2_9GR;C_2_2GR;C_22MTN | held | m | 4.20, 101.26: Tapah from `map/campaign/places.csv` (HIND, ±500 m); M.S. 37 is in front of the town |
| S51 | Labis cutting ambush (22 Bde, D Coy 2/12 FF) | 1942-01-21 16:30 - 17:30 (1) | C_22BDE;C_2_12FF | held | m | 2.42, 102.98: **estimate**, ~7 km NW of the gazetteer's Labis (2.393, 103.036) along the road to Segamat, ±3 km (flagged in `notes`) |
| S52 | Paloh / Kluang railway (2/12 FF + Garhwali coys) | 1942-01-24 08:00 - 18:00 (10) | C_22BDE;C_2_12FF;C_2_18GARH;C_5FD | held | l | 2.20, 103.22: Paloh from `places.csv` ("typed from general knowledge, unchecked", ±4 km; flagged in `notes`) |

All three are filled from `STANDS_NOTES.md` and the matching rows of `sources/uk_ind/*/engagements.csv` and `events.csv` (GR05-GR06,
FF15-FF16). `att_units` is empty in all three (the histories do not name the Japanese unit); `att_tanks` is 0 (S50, S51 stated; S52 by
inference, noted). S51's 25-pr battery is not identified by Condon and is named in `notes`, not `def_units`. S52's times are approximate
('morning'; end coded 18:00).

## 3. `units/strength_timeline.csv`

| unit | date | change |
|---|---|---|
| C_2_12FF | 1942-01-03 | row of 40 kept; `note` + "= Sub Mehr Khan's party (rejoined at Maran 5 Jan), not the battalion: 2/12 FF was 220 all ranks after Kuantan (condon:p371; condon:p373; see 1942-01-04)" |
| C_2_12FF | 1942-01-04 | new row: men 220, after_loss, stated, condon:p372-373, conf h |

`strength_timeline.csv` is written by `units/build_strength.py`; both edits now live in `units/strength_manual.csv` (add/annotate rows), which the build applies, so a rebuild keeps them.

## 4. Proposals not applied

| stand | proposal | reason |
|---|---|---|
| S03 | change `j_losses` to Bellers' "Saeki Unit lost half its men and machines" | rejected, as the notes propose; recorded in `notes`, JACAR Table 2 kept |
| S03 | `att_tanks` | no change (notes); Bellers' 12 medium + 24 light in `notes` |
| S04 | `end` → 1941-12-13T04:30 | option not taken: `end` is the ordered withdrawal; 04:30 last contact in `notes` |
| S11 | `end` → 1942-01-03T05:00 or a sub-stand | option not taken; note only |
| S14 | `def_men_hi` | no change (notes) |
| S19 | keep 20:00 and make the Gambang defile ambush a sub-stand | option not taken; `end` moved to 03:00 4 Jan |
| S32 | `start` | kept at 27 Jan 16:30; the 26 Jan covering position (bypassed) in `notes` |
