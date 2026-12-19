# Stands table: changes from the JACAR battle summaries (2026-12-19)

Applies the "stand calibration" proposals in `sources/jacar/{jitra,kotabharu,slimriver,bakri,singapore_summary}/README.md`
and the 11th Infantry 3rd Company diary (`sources/jacar/11inf_3coy_1942/`) to `stands.csv`. Not committed.

**Conventions.**
- Times in `stands.csv` are Malayan civil time, as in Kirby. Japanese documents give Tokyo time (Kota Bharu Table 1 says so:
  「時刻ハ日本標準時刻トス」); every Japanese time was converted, Malaya = Tokyo − 1:30, and the Tokyo figure kept in brackets.
- Citation: `jacar:<JACAR item>@<archive frame>` (e.g. `jacar:C14110762400@0999` = JACAR C14110762400 p.0999), in the same
  `src:n` style as `kirby1:3758` and `jawiki:<unit>@<date>`. The diary is cited by its segment item and archive page.
- Rule for conflicts: where a Japanese value differs from Kirby, Percival or Wigmore after the time-zone conversion, the existing
  value stays and the Japanese one goes into the new column `alt_ja` (listed in section 2). Where the existing value was itself a
  Japanese time left in Tokyo time (the ends of S01, S03 and S21, and times in four outcome notes and five notes), it was converted: that is a correction, not a conflict.
- New column: `alt_ja` (Japanese-source alternatives and conflicts), last column of the table.

**Totals.** 103 field changes in 25 existing stands, plus 1 new stand (S49: its duration row and the 'new row' entry, the last two
rows of the table; append-mode changes show only the added text), 18 stands with a recorded conflict in `alt_ja` (17 existing + S49), and JACAR citations added to the
`sources` field of every changed stand. Three ends and durations change: S01 23 → 22 h, S03 12 → 11 h, S21 85 → 84 h.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S01 | end | 1941-12-08T23:00 | 1941-12-08T22:00 | kirby1:3383-3386;jacar:C14110756400@0755;jacar:C14110756600@0768-0769 | old 23:00 was the Japanese 'airfield completely taken' time in Tokyo time (J 23:00 = 21:30 Malaya). Kirby: petrol fired ~22:00, enemy on the airfield shortly afterwards; Kirby's ~22:00 kept, J 21:30 in alt_ja |
| 2 | S01 | duration_h | 23 | 22 |  | end changed (21.58 h, rounded) |
| 3 | S01 | att_men_hi | 5500 | 5318 | jacar:C14110756600@0763 | J Table 2: 5,318 took part 8-11 Dec (text 5,310); old 5,500 unsourced round figure |
| 4 | S01 | att_arty_note | naval gunfire on pill-boxes before landing; mountain arty bn in detachment but most heavy weapons not landed (jm54:432) | naval gunfire on pill-boxes before landing; one mountain battery only (2/18 Mtn Arty, 100 men) (jacar:C14110756100@0745;jacar:C14110756600@0763); JM-54: mountain arty bn in detachment but most heavy weapons not landed (jm54:432) | jacar:C14110756100@0745;jacar:C14110756600@0763 | J order of battle and Table 2 name one battery, not a battalion; JM-54 kept as the alternative |
| 5 | S01 | air | C: RAAF Hudsons attack transports, 1 transport burnt (Awazi… (kept) | + J: 2-3 aircraft every ~20 min from 01:20, heavier after 03:40; Awajisan Maru >10 hits, on fire 04:00; Ayatosan 6 hits, Sakura 2; 8 aircraft claimed; Japanese air cover from 08:30 (jacar:C14110756400@0753-0754;jacar:C14110756600@0775; Tokyo 02:50, 05:10, 05:30, 10:00) | jacar:C14110756400@0753-0754;jacar:C14110756600@0775 | J timing of the air attacks, converted |
| 6 | S01 | c_losses | 3/17 Dogras beach troops 'wiped out almost to a man' (perc:… (kept) | + J: airfield ~80 POW and ~50 dead; 91 POW in all (jacar:C14110756500@0756;jacar:C14110756600@0758;jacar:C14110756600@0769) | jacar:C14110756500@0756;jacar:C14110756600@0758;jacar:C14110756600@0769 | J counts |
| 7 | S01 | j_losses | 800+ killed and wounded (Senshi Sosho 24 p.399 via jawiki J_56INF 1941-12-08); 1 transport burnt, 2 damaged (jm54:633-634) | 320 killed + 538 wounded = 858 (16.1% of 5,318), 8-11 Dec, J Table 2 (jacar:C14110756600@0763); >=52 k/85 w in boat, anchorage and shipping units; >10 boats lost (jacar:C14110756100@0746;jacar:C14110756400@0753); Senshi Sosho 800+ k&w (p.399 via jawiki J_56INF 1941-12-08); 1 transport burnt, 2 damaged (jm54:633-634) | jacar:C14110756600@0763;jacar:C14110756100@0746;jacar:C14110756400@0753 | primary loss table replaces the secondary 800+ (which agrees) |
| 8 | S01 | outcome_note | …J battalion took airfield 21:00-23:00… | …J battalion rushed the airfield 19:30-21:30 (Tokyo 21:00-23:00; jacar:C14110756400@0755;jacar:C14110756600@0768-0769)… | jacar:C14110756400@0755;jacar:C14110756600@0768-0769 | Tokyo-time value converted (Malaya = Tokyo - 1:30) |
| 9 | S01 | notes | …JM-54 says first landing 02:15, Percival 00:25 for contact.… | …J beaching ~00:30-00:50 (Tokyo ~02:00-02:20; jacar:C14110756400@0752-0753;jacar:C14110756600@0766): JM-54's 'first landing 02:15' and Senshi Sosho's '01:35' are Tokyo time (00:45, 00:05 Malaya), so no conflict with Percival's 00:25.… | jacar:C14110756400@0752-0753;jacar:C14110756600@0766;jacar:C14110756600@0761 | resolves the S01 time conflict: J Table 1 states the times are JST |
| 10 | S02 | outcome_note | …Japanese entered Kota Bharu by 14:00 (jm54:646)… | …Japanese entered Kota Bharu by 12:30 (Tokyo 14:00; jm54:646; jacar:C14110756400@0755)… | jacar:C14110756400@0755 | Tokyo-time value converted (Malaya = Tokyo - 1:30) |
| 11 | S02 | c_losses | (empty) | J: ~300 enemy 'destroyed' at the SE edge of the town ~09:30 (Tokyo ~11:00) (jacar:C14110756400@0755;jacar:C14110756600@0779) | jacar:C14110756400@0755;jacar:C14110756600@0779 | J count; field was empty |
| 12 | S03 | end | 1941-12-11T20:20 | 1941-12-11T18:50 | jacar:C14110762400@1003;jacar:C14110762700@1012 | Tokyo-time value converted (Malaya = Tokyo - 1:30): old 20:20 was the J time (Tokyo) at which the enemy began to fall back from the advanced position (Chichi-pachang), which is probably the Gurkha outpost at Asun in Kirby; Kirby gives no end time |
| 13 | S03 | duration_h | 12 | 11 |  | end changed (10.83 h, rounded) |
| 14 | S03 | att_tanks | 1 coy (medium tanks + tankettes) | 1 coy (3/1 Tk Regt, 4 off + 92 men; medium tanks + tankettes) with 5 Recon Regt light armoured cars; number not stated (jacar:C14110762400@1001;jacar:C14110762700@1009;jacar:C14110762700@1017) | jacar:C14110762400@1001;jacar:C14110762700@1009;jacar:C14110762700@1017 | J names the company and its strength |
| 15 | S03 | def_atk_guns | 2 Breda (24 Mtn Bty, AT role) + 1 section 2 AT Bty; anti-ta… (kept) | + J: AT guns sited on the road but crews sheltering from rain in the rubber; 15 QF guns taken in the Asun area (map) (jacar:C14110762400@1000;jacar:C14110762700@1012) | jacar:C14110762400@1000;jacar:C14110762700@1012 | AT present but not manned |
| 16 | S03 | prep | hasty; outpost at Asun with bridge prepared for demolition … (kept) | + J: about 8 demolition sites in the Chichi-pachang defile, unfired, cleared under fire (jacar:C14110762400@1002) | jacar:C14110762400@1002 | J places the unfired charges in the defile at the advanced position |
| 17 | S03 | j_losses | (empty) | Asun breakthrough 1 killed, 4 wounded (jacar:C14110762700@1010); Chichi-pachang not separated (in S04's total) | jacar:C14110762700@1010 | J figure; field was empty |
| 18 | S03 | c_losses | 1/14 Punjab: only ~200 incl. brigadier rejoined (kirby1:366… (kept) | + J Asun spoils: 100 lorries, 40 light armoured cars, 20 motorcycles, 15 QF guns, 30 LMG, 100 rifles (jacar:C14110762700@1012) | jacar:C14110762700@1012 | J Map 1 count |
| 19 | S03 | outcome_note | …J says enemy retreating 20:20… | …J: Punjabi column broken in ~20 min 17:20-17:40 (Tokyo 18:50-19:10); enemy falling back from the advanced position (Chichi-pachang) from 18:50 (Tokyo 20:20) (jacar:C14110762400@1001-1003;jacar:C14110762700@1012)… | jacar:C14110762400@1001-1003;jacar:C14110762700@1012 | Tokyo-time value converted (Malaya = Tokyo - 1:30) |
| 20 | S03 | notes | Classic tank shock vs untried Indian troops; delay role but… (kept) | + att_men 581 = Saeki Det, J Table 2 (29 off + 552 OR; jacar:C14110762700@1017); II/41 Inf not counted. | jacar:C14110762700@1017 | confirms the existing value with the primary table |
| 21 | S04 | att_men_lo | 1200 | 581 | jacar:C14110762400@1004-1005;jacar:C14110762700@1017 | J: the Saeki Det (581, Table 2) alone made the night attack and held the toe-hold until II/41 Inf attacked ~10:50 12 Dec; old 1,200 was an estimate; Kirby's 'about 2 bns + tank coy' (hi 2,000) kept |
| 22 | S04 | att_arty_note | 1 field arty coy, 41 Inf regimental guns; C had 20+ guns fi… (kept) | + J: mountain battery fought from the road; 41 Inf guns from ~07:30 (Tokyo 09:00); British 20-odd guns concealed in rubber, not neutralisable by day; J losses 'almost all from shells' (jacar:C14110762400@1003-1005;jacar:C14110762700@1008) | jacar:C14110762400@1003-1005;jacar:C14110762700@1008 | J detail |
| 23 | S04 | def_atk_guns | 80 ATk Regt less 1 bty (perc:1136 gives regiment 36 guns) m… (kept) | + J: 25 QF guns captured 11-12 Dec incl. Asun (jacar:C14110762700@1016); AT ditch (water-filled), AT minefield, tank pits and 2 concrete pill-boxes on Map 1 (jacar:C14110762500@1006;jacar:C14110762700@1012-1013) | jacar:C14110762500@1006;jacar:C14110762700@1012-1013;jacar:C14110762700@1016 | J detail of AT cover |
| 24 | S04 | def_men_basis | JM-54 estimate 5,400 (jm54:470); establishment 9 bns x 800 … (kept) | + J gives the same ~5,400 / 9 bns (jacar:C14110762400@1001) | jacar:C14110762400@1001 | second, primary citation |
| 25 | S04 | prep | prepared; partly dug, wire and AT mines laid hastily, many … (kept) | + J: begun ~6 months earlier, several lines in depth, company localities with trenches and wire (jacar:C14110762500@1006;jacar:C14110762600@1007) | jacar:C14110762500@1006;jacar:C14110762600@1007 | J description (see alt_ja) |
| 26 | S04 | j_losses | 27 killed, 83 wounded (wig08:356, from Japanese records) | 27 killed, 83 wounded, Saeki Det 11-12 Dec (J Table 2, jacar:C14110762700@1017 = wig08:356), of which Asun 1 k/4 w (S03), so S04 + Chichi-pachang 26 k/79 w; II/41 Inf losses not stated (lower bound) | jacar:C14110762700@1010;jacar:C14110762700@1017 | primary table; split from S03 |
| 27 | S04 | c_losses | 15 Bde reduced to ~a quarter (~600); 6 Bde seriously deplet… (kept) | + J: 61 POW; enemy dead 500-1,000 (POW estimate); 1,200-1,300 Indian soldiers surrendered afterwards; 17 field/mtn guns, 52 armoured vehicles, 116 motor vehicles captured incl. Asun (jacar:C14110762500@1006;jacar:C14110762700@1016) | jacar:C14110762500@1006;jacar:C14110762700@1016 | J counts |
| 28 | S04 | outcome_note | night tank probe stopped by 215 AT Bty; 03:00 and 06:00 12 … (kept) | + J: night break-in by 1st Coy 5 Recon 02:40-03:30 (Tokyo 04:10-05:00); II/41 attack ~10:50 (Tokyo 12:20[?]); ~300 British counter-attacked 12:10 (Tokyo 13:40); British general withdrawal 16:00 (Tokyo 17:30) (jacar:C14110762400@1004-1005) | jacar:C14110762400@1004-1005 | J timings, converted |
| 29 | S04 | notes | …Senshi Sosho (jawiki) gives British withdrawal 17:30 12 Dec; Kirby midnight.… | …Senshi Sosho (jawiki) and J give the British withdrawal at 17:30 Tokyo = 16:00 12 Dec (jacar:C14110762400@1005); Kirby midnight.… | jacar:C14110762400@1005 | Tokyo-time value converted (Malaya = Tokyo - 1:30); the residual conflict is in alt_ja |
| 30 | S21 | end | 1941-12-19T21:00 | 1941-12-19T19:30 | jm54:649-650;jacar:C14110756400@0755;jacar:C14110756500@0756 | Tokyo-time value converted (Malaya = Tokyo - 1:30): JM-54 and J both give 21:00 19 Dec, J's table states JST |
| 31 | S21 | duration_h | 85 | 84 |  | end changed (83.50 h, rounded) |
| 32 | S21 | outcome_note | …town fully occupied 21:00 19th… | …town fully occupied 19:30 19th (Tokyo 21:00; jacar:C14110756400@0755;jacar:C14110756500@0756)… | jacar:C14110756400@0755;jacar:C14110756500@0756 | Tokyo-time value converted (Malaya = Tokyo - 1:30) |
| 33 | S21 | def_men_hi | (empty) | 2000 | jacar:C14110756400@0755;jacar:C14110756500@0756 | J: about 2,000 held Kuala Krai; field was empty |
| 34 | S21 | def_men_basis | (empty) | J estimate ~2,000 (jacar:C14110756400@0755;jacar:C14110756500@0756) | jacar:C14110756400@0755;jacar:C14110756500@0756 | basis of the new value |
| 35 | S13 | att_units | …J_TKBN5… | …J_6TK… | jacar:C14110759000@0875;jacar:C14110759100@0877;jacar:C14110759300@0879 | J names the tank unit: 1 and 4 Coys, 6th Tank Regt (Maj. Shimada) |
| 36 | S13 | att_tanks | 1 company in the spearhead; 30+ counted by Punjabis (kirby1:4813, 4882) | 2 coys 6 Tk Regt: 10 medium (4/6 Tk) in the first thrust, light coy (1/6 Tk) following, number not stated (jacar:C14110759300@0880-0882); 30+ counted by Punjabis (kirby1:4813, 4882) | jacar:C14110759300@0880-0882 | J count of tanks in contact; Kirby's 30+ kept alongside |
| 37 | S13 | flank_threat | none | infiltration | jacar:C14110759000@0876;jacar:C14110759300@0882;jacar:C14110759500@0889-0890 | J: Maruya (II/42) and Hanawa battalions worked round both flanks through jungle from 6 Jan and blocked the road S of Trolak 04:00 and SE of it 06:30 7 Jan (Tokyo 05:30, 08:00), before the position fell; old 'none' |
| 38 | S13 | def_atk_guns | 1 troop 215 AT Bty (2 guns firing per kirby1:4808); 24 AT m… (kept) | + J: 6 concrete posts + 2 wire belts 30 m in front of the first line, cleared by 6 engineers 02:30 (Tokyo 04:00) before the tanks; mines at Trolak bridge lifted under fire (jacar:C14110759300@0880-0882) | jacar:C14110759300@0880-0882 | AT obstacles removed before the tank attack |
| 39 | S13 | prep | prepared; dug and wired by morning 6 Jan, 1-2 days; disused… (kept) | + J: 7 lines in 6 km, 5 wired (jacar:C14110759300@0880;jacar:C14110759300@0882) | jacar:C14110759300@0880;jacar:C14110759300@0882 | J detail |
| 40 | S13 | c_losses | 12 Bde 'virtually ceased to exist'; 8 Jan: 14 officers and … (kept) | + J (S13+S14 together): ~300 dead counted, ~1,000 POW (jacar:C14110759400@0883;jacar:C14110759500@0889) | jacar:C14110759400@0883;jacar:C14110759500@0889 | J counts |
| 41 | S13 | outcome_note | 5 Jan probe down railway repulsed (60 J dead); 03:30 7 Jan … (kept) | + J: tanks went 6 km through 7 lines in 3 h 10 min, at Trolak 06:40 (Tokyo 08:10) (jacar:C14110759300@0881-0882) | jacar:C14110759300@0881-0882 | J timing, converted |
| 42 | S14 | att_units | …J_TKBN5… | …J_6TK… | jacar:C14110759300@0882 | J names the tank unit |
| 43 | S14 | att_tanks | tank company (spearhead, without infantry) | 10 medium tanks (4/6 Tk) without infantry until after ~12:00; light coy (1/6 Tk) joined later (jacar:C14110759300@0881-0882) | jacar:C14110759300@0881-0882 | J count; consistent with 'tank company without infantry' |
| 44 | S14 | def_atk_guns | 1 troop AT (overrun before action, kirby1:4845); Bofors tro… (kept) | + J: no AT fire mentioned; 68 AT guns and 6 AA guns captured (S13+S14) (jacar:C14110759400@0883-0884) | jacar:C14110759400@0883-0884 | J detail |
| 45 | S14 | c_losses | 28 Bde reduced to a third; 2/1 GR lost; 2/2 GR + 2/9 GR 750… (kept) | + J materiel (S13+S14): 84 AFVs, 37 field guns, 93 mortars, 150 MGs, 2,066 rifles, 600 lorries (jacar:C14110759400@0883-0884) | jacar:C14110759400@0883-0884 | J counts |
| 46 | S14 | outcome_note | tanks caught 5/14 Punjab, 2/1 GR in column of route and two… (kept) | + J: Kobayashi Bn + light tanks broke a covered mortar position at Slim River 13:30 (Tokyo 15:00) (jacar:C14110759300@0882) | jacar:C14110759300@0882 | J timing, converted |
| 47 | S17 | flank_threat | coastal_landing | both | jacar:C14110584600@1390-1392;perc:2202 | J (11 Inf 3 Coy diary): 5th Coy II/11 got behind the Serendah position and cut the road at Simpang Sungei Choh; Percival: 'quickly enveloped both flanks'; the coastal landing (Port Swettenham) stays, so 'both' as at Kampar (S11) |
| 48 | S17 | def_men_basis | 28 Bde ~1 bn strength (prasad:4639) (kept) | + J company estimate ~500 holding the Serendah river line 10 Jan (jacar:C14110584600@1387) | jacar:C14110584600@1387 | J estimate |
| 49 | S17 | outcome_note | repeated attempts to break through frustrated; broke contac… (kept) | + J (11 Inf 3 Coy diary): contact at Serendah 05:50 (Tokyo 07:20), bridge blown ~07:00-07:30, village occupied 15:10 (Tokyo 16:40) after a road block behind it; the trapped column destroyed in a night pursuit 18:30-21:30 (jacar:C14110584600@1382-1392) | jacar:C14110584600@1382-1392 | J timings, converted; consistent with Kirby's 'after 16:00' and the Dogra/Punjab losses that night |
| 50 | S17 | c_losses | HQ + 2 coys 3/17 Dogras and all of 1/14 Punjab overrun and … (kept) | + J claim: 3 AFVs, 3 AT guns, 4 lorries captured, 'several hundred' caught (jacar:C14110584600@1392) | jacar:C14110584600@1392 | J claim |
| 51 | S17 | notes | Thinly sourced in Kirby; Prasad/Wigmore detail not read. Ca… (kept) | + Serendah (28 Bde, 10 Jan; prasad:4709-4712, perc:2202, diary) is the best-documented part: split candidate. |  | pointer |
| 52 | S24 | att_units | J_5DIV (kept) | + J_9BDE | jacar:C14110584700@1440-1441;jacar:C14110584700@1450-1452 | J: Kawamura Force (9 Bde) made the attack |
| 53 | S24 | outcome_note | J attacked centre and left 17 Jan and gained some ground de… (kept) | + J (diary, from orders and reports): Kawamura Force against 'several lines E of Gemas river'; 3 counter-attacks repulsed on the Hanawa Bn front 16-17 Jan; enemy began to withdraw under attack in the afternoon of 18 Jan, pursuit from 14:30 (Tokyo 16:00) (jacar:C14110584700@1450-1455) | jacar:C14110584700@1450-1455 | J detail, converted |
| 54 | S06 | notes | …~11:00 13 Dec… | …~09:30 13 Dec (Tokyo ~11:00)… | jawiki:J_KAWAMURA@1941-12-13 | Tokyo-time value converted (Malaya = Tokyo - 1:30) (Senshi Sosho times are JST, as checked at Jitra and Kota Bharu) |
| 55 | S09 | notes | …Ipoh taken by 03:00 29 Dec… | …Ipoh taken by 01:30 29 Dec (Tokyo 03:00)… | jawiki:J_4GDS@1941-12-29 | Tokyo-time value converted (Malaya = Tokyo - 1:30) |
| 56 | S23 | notes | …broke into Gemas 22:00 15 Jan… | …broke into Gemas 20:30 15 Jan (Tokyo 22:00)… | jawiki:J_5DIV@1942-01-15 | Tokyo-time value converted (Malaya = Tokyo - 1:30) |
| 57 | S25 | def_men_basis | establishment 3 bns x 800; newly arrived, half-trained; 2 b… (kept) | + J Map 1: ~1,500 at Simpang Jeram and ~700-800 near Muar on 16 Jan (jacar:C14110760300@0907) | jacar:C14110760300@0907 | J estimate supports 2,400 |
| 58 | S25 | outcome_note | forward Rajputana coys overrun morning 15th; small coastal … (kept) | + J: 5 Gds crossed upstream near Serom 09:30 (Tokyo 11:00) 15 Jan; line collapsed night of 16th (jacar:C14110760100@0895;jacar:C14110760300@0907) | jacar:C14110760100@0895;jacar:C14110760300@0907 | J timing, converted |
| 59 | S26 | att_units | J_5GDS;J_4GDS;J_IGD | J_5GDS;J_4GDS;J_IGD;J_14TK;J_6TK;J_GDSART | jacar:C14110760100@0897-0899;jacar:C14110760100@0902;jacar:C14110760300@0906 | J names the battalions, the 3/14 Tk light company, a 6 Tk company and the Guards artillery |
| 60 | S26 | att_men_lo | (empty) | 2400 | jacar:C14110760100@0897-0899 | J: 3 bns in the Bakri fight (II/4 Ito, II/5, III/5) x 800 establishment |
| 61 | S26 | att_men_hi | (empty) | 4245 | jacar:C14110760300@0912 | J Table 2: 4 Gds 1,750 + 5 Gds 2,495 engaged 17-22 Jan; includes the blocking bns, so an upper bound |
| 62 | S26 | att_tanks | light tanks, 8 destroyed in dawn attack 18th (kirby1:5280) (kept) | + J: one light coy (3/14 Tk Regt, Gotanda) 'wiped out' inside the T-junction position; 14 Tk Regt 25 killed, 5 wounded (jacar:C14110760100@0899;jacar:C14110760300@0906;jacar:C14110760300@0909;jacar:C14110760300@0912) | jacar:C14110760100@0899;jacar:C14110760300@0906;jacar:C14110760300@0909;jacar:C14110760300@0912 | J identifies the company and its loss |
| 63 | S26 | def_atk_guns | 1 troop 2/4 AT Regt (2-pdrs) with 2/29 (kirby1:5268) (kept) | + J: force had 8 x 2-pdr and 8 x 25-pdr; AT guns dense in the first line, sparse behind; road block of branches; 9 AT guns captured (S25-S27) (jacar:C14110760100@0896-0897;jacar:C14110760300@0909;jacar:C14110760300@0911) | jacar:C14110760100@0896-0897;jacar:C14110760300@0909;jacar:C14110760300@0911 | J detail |
| 64 | S26 | def_men_lo | (empty) | 3000 | jacar:C14110760100@0896-0897 | J estimate of the whole force (~3,000); hi 4,000 (Prasad) kept |
| 65 | S26 | def_men_basis | Muar force total 4,000 (prasad:5092); 2/19 ~700 (wig12:168)… (kept) | + J: ~3,000 with 8 x 25-pdr and 8 x 2-pdr, ~1,000 at the T-junction W of Bakri (jacar:C14110760100@0896-0897) | jacar:C14110760100@0896-0897 | basis of the new value |
| 66 | S26 | c_losses | Jats severe casualties, CO + adjutant killed (kirby1:5332);… (kept) | + J (S25-S27, 17-22 Jan): >=2,000 killed and wounded, 398 POW, brigade commander killed; 8 field guns, 9 AT guns, 19 carriers/tanks, 178 lorries captured (jacar:C14110760200@0903;jacar:C14110760300@0911) | jacar:C14110760200@0903;jacar:C14110760300@0911 | J counts |
| 67 | S26 | j_losses | 8 tanks destroyed 18 Jan (kirby1:5280); total 16-22 Jan: a tank company + infantry equivalent to a battalion (kirby1:5403) | 8 tanks destroyed 18 Jan (kirby1:5280); Guards Div 17-22 Jan (S25-S28 together): 348 killed (26 off.) + 253 wounded = 601 of 5,694 engaged, of which 5 Gds 374, 4 Gds 183, 14 Tk 30 (J Table 2, jacar:C14110760300@0912); Kirby 'a tank company + infantry equivalent to a battalion' (kirby1:5403) | jacar:C14110760300@0912 | primary loss table; agrees with Kirby's estimate |
| 68 | S26 | air | J: bomb hit 45 Bde HQ 10:00 19 Jan, signal section killed (… (kept) | + J: British air attacks on II/5 Gds' road block (jacar:C14110760100@0898) | jacar:C14110760100@0898 | J detail |
| 69 | S26 | notes | Senshi Sosho: Kokushi unit broke off after hard fighting at… (kept) | + att_men: lo = 3 bns in the Bakri fight at 800; hi = 4 and 5 Gds engaged (Table 2), including the blocking bns. |  | basis |
| 70 | S27 | att_units | J_5GDS;J_IGD | J_4GDS;J_5GDS;J_IGD;J_GDSART | jacar:C14110760100@0900-0902;jacar:C14110760300@0907 | J: III/4 Gds (Yoshida) at the bridge, Kojima Bn (5 Gds[?]) in pursuit, Kimura arty bn + 15-cm platoon |
| 71 | S27 | att_men_lo | (empty) | 1600 | jacar:C14110760100@0900-0902;jacar:C14110760300@0912 | J: two bns; ~800 each |
| 72 | S27 | att_men_hi | (empty) | 2000 | jacar:C14110760100@0900-0902;jacar:C14110760300@0912 | J: two bns; up to ~1,000 each (Guards bns ~850 engaged, Table 2) |
| 73 | S27 | def_atk_guns | (empty) | J: no AT guns; 25-pdrs used in the AT role, one sited at the rear of the perimeter to enfilade the road (jacar:C14110760300@0910) | jacar:C14110760300@0910 | J Map 3; field was empty |
| 74 | S27 | outcome_note | attacks on bridge failed 21-22 Jan; J demanded surrender; A… (kept) | + J: III/4 Gds seized the Parit Sulong bridge 14:30 20 Jan (Tokyo 16:00); the block held ~42 h and was never broken; British artillery silenced evening 21st (jacar:C14110760100@0900-0902) | jacar:C14110760100@0900-0902 | J timing, converted |
| 75 | S27 | j_losses | total 16-22 Jan: a tank company and ~1 bn of infantry (kirby1:5403) | total 16-22 Jan: a tank company and ~1 bn of infantry (kirby1:5403); J Table 2 (whole battle, S25-S28): 348 killed, 253 wounded (jacar:C14110760300@0912) | jacar:C14110760300@0912 | primary loss table |
| 76 | S27 | air | J: low-flying aircraft (kirby1:5388) (kept) | + J: Japanese bombing several times; 2 British sorties on J HQ and guns; British supply drop 22nd (jacar:C14110760100@0902) | jacar:C14110760100@0902 | J detail |
| 77 | S27 | notes | Senshi Sosho: 'almost destroyed' 22nd. Sustained cut-off wi… (kept) | + att_men: two Guards bns at 800-1,000. |  | basis |
| 78 | S28 | att_men_lo | (empty) | 800 | jacar:C14110760100@0901;jacar:C14110760300@0912 | J: one bn, I/5 Gds (Yamamoto) |
| 79 | S28 | att_men_hi | (empty) | 1000 | jacar:C14110760100@0901;jacar:C14110760300@0912 | J: one bn, I/5 Gds (Yamamoto) |
| 80 | S28 | notes | Defile lost within hours; the position behind (causeway) th… (kept) | + J: the block was I/5 Gds (Yamamoto Bn), one battalion (jacar:C14110760100@0901). | jacar:C14110760100@0901 | attacker |
| 81 | S34 | att_men_lo | (empty) | 5600 | jacar:C14110761400@0955 | J: 18 Div first crossing 7 bns (Takumi 4 + Okubo[?] 3) x 800; 5 Div not stated |
| 82 | S34 | att_men_hi | (empty) | 10400 | wig15:261 | Wigmore's 13 assault bns for both divisions x 800 (already in notes); J consistent |
| 83 | S34 | att_arty_note | full artillery of 5 and 18 Divs concentrated; mortars from … (kept) | + J: ~50 heavy guns massed; Army arty fire for effect from 07:30 8 Feb (Tokyo 09:00), div arty from 12:30-13:30; 4 units of fire for the preparation; ~180 motor boats, 20 rafts, 30 small landing craft (jacar:C14110760900@0918;jacar:C14110761200@0931;jacar:C14110761300@0942;jacar:C14110761400@0948) | jacar:C14110760900@0918;jacar:C14110761200@0931;jacar:C14110761300@0942;jacar:C14110761400@0948 | J detail, converted |
| 84 | S34 | air | J: bombing and MG attacks on forward defences 8 Feb (kirby1… (kept) | + J: no British aircraft over the strait on the 8th; 9th: a Hurricane down 07:40 and 2 of 7 fighters 08:30 (Tokyo 09:10, 10:00) (jacar:C14110761400@0949;jacar:C14110761400@0967) | jacar:C14110761400@0949;jacar:C14110761400@0967 | J detail, converted |
| 85 | S34 | j_losses | (empty) | not separable: J light losses on the 5 Div front, 'fairly heavy' on the 18 Div front, water's-edge losses from flanking fire; ~2/5 of the island battle's 5,092 k&w came before landing (jacar:C14110761100@0927;jacar:C14110761700@0973;jacar:C14110761700@0978) | jacar:C14110761100@0927;jacar:C14110761700@0973;jacar:C14110761700@0978 | qualitative J statement; field was empty |
| 86 | S34 | outcome_note | MGs took heavy toll of first flight; landings succeeded alo… (kept) | + J: 18 Div first wave ashore 22:40, 5 Div 22:50 (Tokyo 00:10, 00:20); fighting units completely across by dawn; 18 Div ~3 km deep by dawn (jacar:C14110761400@0953;jacar:C14110761400@0955-0956;jacar:C14110761700@0978) | jacar:C14110761400@0953;jacar:C14110761400@0955-0956;jacar:C14110761700@0978 | J timing, converted |
| 87 | S34 | notes | Odds ~5:1 (kirby1:6891); J had 13 bns in assault + 5 reserv… (kept) | + att_men: lo = 18 Div's 7 first-crossing bns (J); hi = 13 assault bns (Wigmore), at 800. |  | basis |
| 88 | S35 | outcome_note | planned 13:00 counter-attack cancelled; Taylor withdrew on … (kept) | + J: 5 Div took Tengah airfield the evening of 9 Feb; 18 Div SW of Tengah (jacar:C14110761400@0953;jacar:C14110761400@0956) | jacar:C14110761400@0953;jacar:C14110761400@0956 | J side |
| 89 | S36 | att_men_hi | (empty) | 4000 | jacar:C14110761400@0954 | J: Kobayashi infantry group (4 Gds + III/3 Gds[?] + II/5 Gds), ~5 bns x 800 |
| 90 | S36 | outcome_note | assault 21:00 by a 4 Gds bn; many landing craft lost in man… (kept) | + J: oil fired on the water at the landing; allotted boats had not arrived and the Guards had to reorganise; heights N of Mandai 08:15 10 Feb (Tokyo 09:45) (jacar:C14110761400@0954-0955) | jacar:C14110761400@0954-0955 | J side: the pressure was real |
| 91 | S36 | notes | Yamashita was considering diverting the Guards; withdrawal … (kept) | + J: Guards' whole island battle 211 k, 468 w, not split by stand (jacar:C14110761700@0973). | jacar:C14110761700@0973 | context |
| 92 | S40 | outcome_note | Tomforce counter-attack 11th made little progress; 12th tan… (kept) | + J (11 Inf 3 Coy, probably this sector W of the racecourse): Hill 130 taken from ~200 in a night attack from 00:30 12 Feb (Tokyo 02:00); British tank-led counter-attacks behind an artillery concentration ~08:30-09:00 (Tokyo ~10:00-10:30) beaten off by AT and regimental guns and grenade dischargers; enemy withdrawing by stages from 09:40 (Tokyo 11:10) (jacar:C14110585100@1611-1615); Kawamura unit at the N side of the racecourse evening 11th (jacar:C14110761400@0960) | jacar:C14110585100@1611-1615;jacar:C14110761400@0960 | J side, converted; consistent with Kirby's noon withdrawal |
| 93 | S40 | j_losses | 'severe casualties' admitted (kirby1:6762) (kept) | + 11 Inf 3 Coy alone (lower bound): 5 killed, 15 wounded on 12 Feb, 18 of 20 by shell splinters (jacar:C14110585100@1618-1620) | jacar:C14110585100@1618-1620 | company figure |
| 94 | S41 | att_arty_note | 18 Div now supported by artillery (kirby1:6857) (kept) | + J: on 11-12 Feb only one mountain artillery bn of 18 Div was across; main artillery concentrated before dawn 13 Feb; 18 Div 'short even of infantry ammunition' (jacar:C14110761400@0950;jacar:C14110761400@0961;jacar:C14110761700@0978) | jacar:C14110761400@0950;jacar:C14110761400@0961;jacar:C14110761700@0978 | J detail |
| 95 | S41 | outcome_note | repeated attacks by 56 and 114 Regts repulsed with bayonet;… (kept) | + J: 18 Div paused for artillery and ammunition; its concentration area shelled all night from the 11th (jacar:C14110761400@0950;jacar:C14110761400@0961) | jacar:C14110761400@0950;jacar:C14110761400@0961 | attacker-supply factor |
| 96 | S42 | att_units | J_IGD (kept) | + J_14TK | jacar:C14110760900@0919;jacar:C14110761400@0957 | J: infantry-tank cooperation; 14 Tk Regt with the Guards |
| 97 | S42 | outcome_note | determined tank attack on the road junction repulsed; Guard… (kept) | + J: Yamamoto Det + Nakajima bn + Kita unit with tanks; Nee Soon taken the afternoon of 13 Feb (jacar:C14110761400@0957) | jacar:C14110761400@0957 | J side |
| 98 | S43 | att_units | J_18DIV | J_18DIV;J_56INF;J_114INF | jacar:C14110761400@0962 | J: right wing Takumi (56 Inf core), left wing 114 Inf |
| 99 | S44 | att_units | J_18DIV | J_18DIV;J_55INF | jacar:C14110761400@0962 | J: left wing Col Koba (55 Inf core) towards Keppel |
| 100 | S44 | outcome_note | heavy attack 08:30; tank-supported attack 16:00 penetrated … (kept) | + J: Hill 150 taken the afternoon of 15 Feb after 'a day and a night' against pill-boxes and houses; accurate British artillery, 'many casualties' (jacar:C14110761400@0962) | jacar:C14110761400@0962 | J side; consistent |
| 101 | S45 | outcome_note | quiet 13th; 14th Point 105 lost on Thomson Rd, Sime Rd tank… (kept) | + J: from dusk 14 Feb a combined inf-tank-arty-engineer attack took the cemetery heights (Hills 160/138), clearing mines and wire; white flag on the Sugiura (Bukit Timah road) front 11:30-12:30 15 Feb (Tokyo 13:00-14:00) (jacar:C14110761400@0960;jacar:C14110761500@0970) | jacar:C14110761400@0960;jacar:C14110761500@0970 | J side, converted |
| 102 | S45 | prep | hasty; perimeter occupied night 12/13 (kept) | + J: mines and wire (jacar:C14110761400@0960) | jacar:C14110761400@0960 | J detail |
| 103 | S45 | notes | Ends by capitulation, not tactical defeat; exclude from dur… (kept) | + J: British ceasefire 'by 22:00 Japanese time' = 20:30, matching end (jacar:C14110761800@0983;jacar:C14110761800@0986). | jacar:C14110761800@0983;jacar:C14110761800@0986 | confirms end |
| 104 | S49 | duration_h | (empty) | 56 |  | new stand (55.75 h, rounded) |
| 105 | S49 | (new row) |  | new row (see below) | kirby1:6847;kirby1:6864;kirby1:7041-7043;prasad:6466-6474;prasad:6562-6576;prasad:6617-6623;jacar:C14110761400@0958-0960 | meets the STANDS.md criteria: an identified Commonwealth force (2 Malaya Bde and 8 Bde/11 Div) holding a position astride the Paya Lebar/Serangoon axis, first contact and end stated |

**S49 (new row).** Paya Lebar - Kallang east perimeter (2 Malaya Bde, 8 Bde / 11 Div), 13 Feb 12:45 to 15 Feb 20:30 (56 h, censored by
the capitulation like S45), outcome `surrendered`, conf l. Defender and times from Kirby (kirby1:6847, 6864, 7041-7043) and Prasad
(prasad:6466-6474, 6562-6576, 6617-6623); attacker (Kunishi Det, 4 bns + tanks + Nomura/Kimura artillery) and its first contact
(14:30, Tokyo 16:00) from the Singapore summary (jacar:C14110761400@0958-0960). It meets the STANDS.md definition: an identified
Commonwealth force holding a position astride an axis, with first contact and end stated.

Citations added to `sources`:

- S01: jacar:C14110756100@0745-0746;jacar:C14110756300@0749;jacar:C14110756400@0752-0755;jacar:C14110756500@0756;jacar:C14110756600@0758;jacar:C14110756600@0761;jacar:C14110756600@0763;jacar:C14110756600@0766;jacar:C14110756600@0768-0769;jacar:C14110756600@0775;kirby1:3383-3386
- S02: jacar:C14110756400@0755;jacar:C14110756600@0776-0779
- S03: jacar:C14110762400@1000-1003;jacar:C14110762700@1009-1010;jacar:C14110762700@1012;jacar:C14110762700@1017
- S04: jacar:C14110762400@1001;jacar:C14110762400@1003-1005;jacar:C14110762500@1006;jacar:C14110762600@1007;jacar:C14110762700@1008;jacar:C14110762700@1010;jacar:C14110762700@1012-1013;jacar:C14110762700@1016-1017
- S20: jacar:C14110756400@0755
- S21: jacar:C14110756400@0755;jacar:C14110756500@0756
- S13: jacar:C14110759000@0875-0876;jacar:C14110759100@0877;jacar:C14110759300@0879-0882;jacar:C14110759400@0883;jacar:C14110759500@0889-0890
- S14: jacar:C14110759300@0881-0882;jacar:C14110759400@0883-0884;jacar:C14110759500@0890
- S17: jacar:C14110584600@1382-1392;perc:2202;prasad:4709-4712
- S24: jacar:C14110584700@1440-1441;jacar:C14110584700@1450-1455
- S25: jacar:C14110760100@0895;jacar:C14110760300@0907
- S26: jacar:C14110760100@0896-0899;jacar:C14110760100@0902;jacar:C14110760200@0903;jacar:C14110760300@0904-0906;jacar:C14110760300@0909;jacar:C14110760300@0911-0912
- S27: jacar:C14110760100@0900-0902;jacar:C14110760300@0907;jacar:C14110760300@0910;jacar:C14110760300@0912
- S28: jacar:C14110760100@0901;jacar:C14110760300@0907;jacar:C14110760300@0912
- S34: jacar:C14110760900@0918;jacar:C14110761100@0927;jacar:C14110761200@0931;jacar:C14110761300@0942;jacar:C14110761400@0948-0949;jacar:C14110761400@0953;jacar:C14110761400@0955-0956;jacar:C14110761400@0967;jacar:C14110761700@0973;jacar:C14110761700@0978
- S35: jacar:C14110761400@0953;jacar:C14110761400@0956
- S36: jacar:C14110761400@0954-0955;jacar:C14110761700@0973
- S37: jacar:C14110761400@0960
- S40: jacar:C14110585100@1611-1620;jacar:C14110761400@0960
- S41: jacar:C14110761400@0950;jacar:C14110761400@0961;jacar:C14110761700@0978
- S42: jacar:C14110760900@0919;jacar:C14110761400@0957
- S43: jacar:C14110761400@0962
- S44: jacar:C14110761400@0962
- S45: jacar:C14110761400@0960;jacar:C14110761500@0970;jacar:C14110761800@0983;jacar:C14110761800@0986;jacar:C14110585100@1632

## 2. Conflicts recorded (`alt_ja`), existing value kept

| stand | Japanese alternative vs existing | why not applied |
|---|---|---|
| S01 | end: J airfield rushed from 19:30, completely taken 21:30 (Tokyo 21:00/23:00; jacar:C14110756400@0755;jacar:C14110756600@0768-0769) vs Kirby enemy on airfield shortly after ~22:00 (kirby1:3384-3386); prep: J pill-boxes 400-500 m apart (jacar:C14110756300@0749) vs Wigmore ~1,000 yd (wig07:95) | conflict after conversion is ~30-60 min, not a time-zone artefact; Kirby kept |
| S02 | start: J advance party left the airfield in captured lorries 05:00 (Tokyo 06:30; jacar:C14110756400@0755;jacar:C14110756600@0776) vs Kirby attack on right flank 06:30; J town taken 12:30, i.e. the line went ~6 h after contact, the ordered withdrawal (end) late evening | J break time differs from the Kirby-based end, which is the ordered withdrawal; kept |
| S03 | break: J Asun 17:20-17:40 (jacar:C14110762400@1001) vs Kirby tank column 16:30 (kirby1:3663); place: J 'Asun' = Kirby's Punjabi column near Nangka, J 'Chichi-pachang' (8 unfired charges) = probably Kirby's Asun outpost (2/1 GR, bridge not blown) | 50-min difference after conversion; Kirby kept |
| S04 | end: J front gave way / general withdrawal 16:00 12 Dec (Tokyo 17:30; jacar:C14110762400@1005;jacar:C14110762700@1012) vs Kirby orders at 22:00 for withdrawal from midnight (kirby1:3741-3742): ~19.5 h to the break on J; prep: J a deep, months-old position vs Kirby's waterlogged and unfinished one | different events (front giving way vs ordered withdrawal) remain after conversion; Kirby kept |
| S20 | end/outcome: J took Tanah Merah airfield 07:30 and Machang 09:30 on 13 Dec (Tokyo 09:00, 11:00; jacar:C14110756400@0755) vs Kirby attacks on 12th and 13th driven back, then planned withdrawal (kirby1:3883-3887); J 'Machang' may be the village, not the covering position | date conflict not settled by another source; 'held' kept |
| S13 | end: J tanks at Trolak 06:40 (Tokyo 08:10; jacar:C14110759300@0882) vs Kirby through the Argyll blocks by 07:00; j_losses: J gives none (Kirby 3+ tanks, ~60 dead 5 Jan) | 20-min difference; Kirby kept |
| S14 | bridge taken: J 09:30 (Map 3, Tokyo 11:00) or held 'since' 12:00 (text, Tokyo 13:30) (jacar:C14110759300@0882;jacar:C14110759500@0890) vs Kirby 08:40 (kirby1:4852-4857); start: J medium coy left Trolak 06:30 (Tokyo 08:00) | 50 min to 3 h 20 min difference after conversion; Kirby kept |
| S24 | end: J has the withdrawal beginning in the afternoon of 18 Jan (jacar:C14110584700@1454-1455) vs Kirby withdrawal decided evening 18th (end coded 19 Jan 00:00) | second-hand in the diary; Kirby kept |
| S26 | tank attack: J night 19/20 Jan (jacar:C14110760100@0899) vs Kirby dawn 18 Jan (kirby1:5279-5280); inner road block E of Bakri: J set 08:30 20 Jan (Tokyo 10:00, printed date; jacar:C14110760100@0898) vs Kirby dawn 19 Jan (kirby1:5324); prep: J 'strong position in depth', covered MG nests, obstacle blocks in several lines (jacar:C14110760200@0903;jacar:C14110760300@0904) vs hasty; flank: J 'triple cutting of the line of retreat' incl. coast-road bns (jacar:C14110760300@0905), arguably 'both' | date conflicts are of days, not a time-zone artefact; Kirby kept |
| S27 | prep: J all-round company perimeters ~80 m across with outposts, i.e. hasty (jacar:C14110760300@0910) vs none; tanks: J mentions no Japanese tanks at Parit Sulong (jacar:C14110760100@0901-0902) vs Kirby 'a number' lost (kirby1:5388) | coding conflicts; Kirby kept |
| S28 | start/defender: J took the hillside W of Pelandok from ~800 enemy before dawn 20 Jan (jacar:C14110760100@0901) vs Kirby defile lost 13:30 19 Jan (kirby1:5297-5313); end: J held the block 20-24 Jan (jacar:C14110760100@0901;jacar:C14110760300@0907) vs end coded 23 Jan 00:00 | date conflicts; Kirby kept |
| S36 | start: J landing 20:15 (Tokyo 21:45; jacar:C14110761400@0954) vs Kirby assault 21:00 (kirby1:6505-6546) | 45-min difference after conversion; Kirby kept |
| S37 | end: J 5 Div reached the Pengsin[?] river line 14:30 (Tokyo 16:00) and broke in at dusk (~19:00) (jacar:C14110761400@0960) vs 15:00; pressure: 18 Div claims ~2,000 enemy defeated E of Tesiga[?] from 11:30 (Tokyo 13:00) (jacar:C14110761400@0960) vs Kirby 'abandoned without a major attack' | conflict on time and pressure; Kirby kept |
| S41 | arty: J one mountain arty bn of 18 Div ashore (jacar:C14110761400@0961) vs Kirby '18 Div now supported by artillery' (kirby1:6857) | degree conflict; both kept |
| S42 | start: J Yamamoto Det attacked W of Nee Soon from early 11 Feb (jacar:C14110761400@0957) vs 15:00 12 Feb | a day's difference; Kirby kept |
| S43 | start: J main assault 11:30 (Tokyo 13:00) after artillery concentrated before dawn (jacar:C14110761400@0962) vs 08:00; end: J took the Hill 226 'fortress' on 14 Feb after breaking a ~1,000-strong counter-attack with tanks (jacar:C14110761400@0962) vs 20:00 13 Feb (map check: is Hill 226 Point 226/Bukit Chandu?); J claims ~1,500 defeated on the 13th | conflict; Kirby kept |
| S45 | 13 Feb: J (11 Inf 3 Coy diary) II/11 held up on the N-S line S of the reservoir, artillery duel 'as fierce as 12 Feb' (jacar:C14110585100@1632) vs 'quiet 13th' | conflict on intensity; Kirby kept |
| S49 | start: J first contact 14:30 13 Feb (Tokyo 16:00; jacar:C14110761400@0958) vs Prasad J patrols 12:45 (prasad:6472) | new stand; the earlier British time used as first contact |

The two named in the brief: **Bakri** (J dates the tank attack night 19/20 Jan and the inner road block 20 Jan; Kirby has the
tank attack at dawn 18 Jan and the block at dawn 19 Jan) and **Machang** (J has Machang taken 09:30 13 Dec; Kirby has attacks on
the 12th and 13th repulsed and a planned withdrawal, coded "held" to 14 Dec 00:00). No other source settles either, so both stay
as conflicts. Resolved by the conversion, and removed from the STANDS.md conflict table: **S01** first landing (JM-54 02:15 and
*Senshi Sōsho* 01:35 are Tokyo time); **S06** Kawamura at Alor Star (~11:00 Tokyo = ~09:30). **S04** is narrowed: the
*Senshi Sōsho* / J 17:30 is 16:00 Malaya, the hour the front gave way, against Kirby's ordered withdrawal from midnight.

## 3. Candidates not added, and proposals not applied

New stands not added:

| candidate | why not |
|---|---|
| S03b Chichi-pachang (Jitra advanced position), 17:50-18:50, 11 Dec | The defender is not identified separately. J's "Asun" (tanks through a column sheltering from rain) matches Kirby's Punjabi column near Nangka, so J's Chichi-pachang (defile, ~8 unfired charges, guns) is most likely Kirby's Asun outpost (2/1 GR), which S03 already covers; S03's end was set to J's 18:50 instead. Revisit if a map places Chichi-pachang south of Asun. |
| Serendah, 28 Bde, 10 Jan (split of S17) | Meets the criteria (28 Bde Group; contact 05:50 diary / 08:00 Prasad; village lost 15:10; road cut behind), but splitting S17 also needs Rawang and Sungei Buloh times from Prasad (prasad:4639-4712), not yet read. S17 was enriched instead. |
| Hill 90 / Hill 80 SE of the reservoirs (Guards, 13-14 Feb) | Commonwealth defender not identified (J 0958). |
| Kota Bharu airfield as a stand separate from the beaches (8 Dec night) | J treats it as a separate night rush (19:30-21:30) by one battalion against ~300; the British garrison (1 Hyderabad) is identified, but Kirby treats beaches and airfield as one action. Candidate for v1 if `end_cause` is added. |
| Hill 130 / golf course counter-attack, 12 Feb (11 Inf diary) | A counter-attack within S40's sector, not a separate position held. Recorded in S40. |
| Japanese road blocks behind Bakri (E of Bakri, Parit Sulong bridge, Pelandok) | Japanese blocking positions, not Commonwealth stands; their hold times (32-36 h, ~42 h, ~4 days) belong to R-CUT-1 and are in the rule ledger. |

Proposals not applied (not specific enough, or a coding change better left to the v1 coding pass):

| stand | proposal | reason |
|---|---|---|
| S01 | att_men_lo 1,300 (first trip) | unchanged already |
| S04 | att_men_hi ~1,600 | II/41 Inf strength not stated; Kirby-based 2,000 kept |
| S04 | new `at_cover` column / `j_end` column | `at_cover` needs coding for all 49 rows; `j_end` is in `alt_ja` |
| S13 | flank_threat `both` | coded `infiltration` instead: the threat was two jungle flank marches, not a landing; the table uses `both` for infiltration plus a landing (S11, S29, S30) |
| S14 | att_men (tank crews ~40, then III/42 ~800) | J gives no numbers |
| S26 | prep `prepared`, flank_threat `both` | coding conflicts with the Kirby-based coding; in `alt_ja` |
| S27 | prep `hasty`; def_men 1,200-2,000 | coding conflict (alt_ja); def_men would be derived from Kirby's escape figures, not stated |
| S28 | end 24 Jan | J's 24th is when the Japanese block ended, not the British stand; in `alt_ja` |
| S39 | add J_55INF | J's ~3,000 counter-attackers are probably Tomforce (S40), not 15 Bde/X Bn: attribution uncertain |
| S45 | def_atk_guns "mines and wire" | mines and wire are not AT guns; put in `prep` so the tanks-vs-AT count is not inflated |
| island | division-level J losses (1,714 k, 3,378 w) split by stand | would have to be apportioned; given in S34/S36 notes as battle totals only |
