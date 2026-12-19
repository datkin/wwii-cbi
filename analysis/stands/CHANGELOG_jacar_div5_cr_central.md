# Stands table: changes from the 5th Division combat report, central Malaya (2026-12-19, stands v0.27)

Applies the proposals in `sources/jacar/div5_cr_central/STANDS_NOTES.md` (JACAR C14110571200 to C14110572600, 5th Division
『中部馬來攻略作戰戰鬪詳報』, 26 Dec 1941 - 12 Jan 1942, frames 0477-0791) to `stands.csv`, and annotates the report's casualty
table in `units/strength_manual.csv`. Not committed. The pass starts from v0.26 (`CHANGELOG_jacar_div5_cr_north.md`).

**Conventions.**
- **Citation.** `jacar:<ref>@<frame>`. Every citation used in a changed field was appended to that stand's `sources`, with no
  duplicates (also `jacar:C14110584600@1392` in S17, cited in its new `alt_ja` clause; the row had only the range `@1382-1392`).
- **Times.** Malaya time, with the report's Tokyo time in brackets ("T"). Malaya = Tokyo − 1:30 (`TOKYO_TIME_AUDIT.md`). No `start`,
  `end` or `duration_h` changed.
- **Japanese against Commonwealth.** Where the report differs from Kirby or Bellers, the existing value stays and the J value goes into
  `alt_ja` (S10 break-through, S12 Telok Anson, S13 tank loss, S15 bridges and crossing night, S50 tanks). S11 `j_losses` was
  **appended**, not replaced as proposed: the existing jawiki clause is also Japanese, and the annex is a whole-period figure.
- **Coded fields.** `flank_threat` is a coded field read by `analyse.py`, so the S11 flank-move text proposed for it went to `notes`.
  `def_atk_guns` is for AT weapons, so the S11 artillery estimate went to `notes` (as in the north pass).
- **Editing.** "Add" proposals were appended with "; ". Nothing was removed or rewritten in place. `stands.csv` was edited with the csv
  module (QUOTE_MINIMAL, `\n`); an unchanged file round-trips byte-identically (checked first). The text is ASCII ("Ando", "Omoto",
  "[?]" kept from the transcript).
- **Outcome.** No proposal touched `outcome`, and none changed.
- **Unit ids.** No unit id was created or renamed (by instruction). Ids added to stands: J_9BDE, J_41INF (S10), J_42INF (S50), J_6TK
  (S17); all exist in `units/units.csv`. The proposed **J_II_11 does not exist** and was not used (section 3, item 1).
- **Evidence.** Every number applied was checked in `transcript.md` at the cited frame: 0557, 0577, 0579, 0584-0592, 0598-0602, 0607-0608,
  0616, 0626 (S10, S11), 0629-0637, 0641-0646, 0656-0662, 0670-0673, 0682-0683, 0688 (S11, S12, S50), 0698-0701, 0783, 0790 (S13, S14),
  0672, 0680, 0710-0711, 0719, 0728-0738 (S15, S17), 0741, 0748-0751, 0758-0760, 0771 (S16, S17), 0779-0780, 0786 (S11, strength).

**Options chosen.**
- **Corrections to the proposal text, from the transcript.**
  - S10: Gopeng is reported taken "this evening" on 28 Dec (frame 0579) and "before dawn" on 29 Dec (0584); both are cited. The ~50 enemy
    destroyed W of Kampong Tunggal were by the Marudai bn (I/42), not Kawamura's 41 Inf (0586).
  - S10 att_units: the three Kawamura battalions are all 41 Inf (Miyamoto I/41, Omoto II/41 at 0557, Tomono), so J_9BDE;J_41INF as proposed.
  - S12: Telok Anson taken 10:40 T is at frame 0646 (Op Order 273), not 0641 (which says only "this morning"); both cited.
  - S15: on 7 Jan the ~10 "tanks"[?] came with the enemy that crossed near Kuala Selangor; the ~200 with 6 guns attacked from near
    Batang Berjuntai (0710). The proposal had merged the two.
  - S50: the armoured-vehicle fight was in the defile 4 km NW of Tapah *before* 12:50; the 12:50 (14:20 T) fight was against guns and
    mortars near the high ground (0658).
  - S50 demolition: the frames are 0670 (foot crossing), 0673 (bridging from 13:00 T) and 0682-0683 (complete 16:40 T).
  - Strength: the 5 Engr dead cell reads 19[?] but the column sums to 21 (2 + 16 KIA, 2 DOW, 1 illness), and only 21 makes the total row
    sum to 143; the note gives 21 and the cell reading.
- **S50 att_units** J_42INF only. The tank coy with the Marudai bn is "the tank company" (戦車中隊), regiment not stated (0657); the coy
  put under Kawamura on 1 Jan is "a medium-tank coy of the 2nd Echelon" (0630), and 1 Tk and 6 Tk coys were both with the division
  (0607). J_6TK was therefore not added (section 3, item 4). S11 `att_tanks` says "regiment not stated" for the same reason.
- **S17 att_units** J_6TK added: frames 0731-0732 name the 6th Tank Regt explicitly (1st and 4th coys to 9 Jan, a medium coy from 10 Jan).
  `att_tanks` was empty and is now filled, which moves S17 into "J tanks present" in `analyse.py` (section 5).
- **S13 tank loss** (proposed for `j_losses`) went to `alt_ja`, because it conflicts with Kirby's 3+ and covers the whole period.
- **S15 end** kept at 00:00 10 Jan (Kirby); the J crossing on the night of 8/9 Jan is in `alt_ja` with the J alternative (~06:00 9 Jan).
- **S15 demolition** (10 folding boats sent to Rasa, not the Selangor): not applied; the proposal marked it low value and optional, and
  it concerns the Rasa crossing on the trunk road, not this stand.
- **Candidates C folded into existing stands:** Kampong Pulai (28 Dec) into S10 `notes` (before the stand's start); Kuala Kubu - Ulu Yam
  (9 Jan) into S17 `notes`; the fork 7 km W of Rawang (10 Jan) into S17 `alt_ja` (after the stand's end); the Left Flank Det jungle hook
  into S17 `notes` (after the end; a movement datum for the ledger, not a stand).

**Totals.**
- **Field changes:** 33, in 9 existing stands (S10, S11, S12, S13, S14, S15, S16, S17, S50). 24 are content changes and 9 are `sources`
  additions. Of the content changes, 2 change a value (S10 and S17 `att_units`), 10 fill an empty field (7 `alt_ja`, S50 `att_units`,
  S17 `att_tanks` and `demolition`), and 12 append. By field: 3 `att_units`, 9 `alt_ja` (7 new, 2 appended), 6 `notes`, 3 `demolition`,
  2 `att_tanks`, 1 `j_losses`.
- **New stands:** none. Five candidates: three folded into S10/S17, two not added (section 3, item 6).
- **Unchanged:** no time, duration or outcome. No unit id missing from `units.csv` was used.
- **Conflicts:** 7 recorded in `alt_ja` (section 2).
- **Strength:** 5 `annotate` rows in `strength_manual.csv`; 0 rows added to the timeline, 5 notes extended.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S10 | att_units | J_5DIV;J_TKBN5 | J_5DIV;J_9BDE;J_41INF;J_TKBN5 | jacar:C14110571700@0557;jacar:C14110571800@0584 |
| 2 | S10 | notes | Tanks failed to break through despite no AT guns at first.… (kept) | + J_9BDE and J_41INF added: Kawamura Force (9 Bde HQ with 41 Inf: Miyamoto bn I/41, Omoto bn II/41, Tomono bn) led the J advance (jacar:C14110571700@0557); the Omoto bn took Gopeng (reported the evening of 28 Dec, jacar:C14110571800@0579; 'before dawn' 29 Dec, jacar:C14110571800@0584) and the Tomono bn on bicycles beat an enemy with 2 large armoured cars S of Gopeng (jacar:C14110571800@0584); before this stand's start, at 12:00 (13:30 T) 28 Dec an enemy with 3 'tanks' [carriers/AC] and 4[?] guns counter-attacked a J bn near Kampong Pulai from the S and was repulsed, 1 armoured car burned by AT-gun fire (jacar:C14110571800@0577) | jacar:C14110571700@0557;jacar:C14110571800@0579;jacar:C14110571800@0584;jacar:C14110571800@0577 |
| 3 | S10 | alt_ja | (empty) | J (5 Div combat report): attack on an enemy with some guns on the hill ~3 km S of Gopeng from ~03:30 (05:00 T) 29 Dec (jacar:C14110571800@0584); 15:00 (16:30 T) the Marudai bn (I/42) destroyed ~50 retreating enemy 700 m W of Kampong Tunggal[?] (jacar:C14110571800@0586); Kawamura's front line broke through at Kampong Tunggal and reached ~MS 73 at 19:00 (20:30 T), then was held at Kampong Kuala Dipang by heavy artillery fire (jacar:C14110571800@0591); div artillery (2nd and 8th Btys) fired 17:30-18:45 (19:00-20:15 T) (jacar:C14110571800@0592); the J break-through time agrees with the British withdrawal through the bridgehead ~18:15-19:00 | jacar:C14110571800@0584;jacar:C14110571800@0586;jacar:C14110571800@0591;jacar:C14110571800@0592 |
| 4 | S10 | demolition | Dipang bridge: charges removed in error, refitted; failed fi… (kept) | + J: Kuala Dipang bridge repaired 18:30 30 Dec - 12:00 31 Dec (20:00-13:30 T), 17.5 h; the demolished bridge ~2 km S of it repaired by one engineer coy 11:30-19:30 31 Dec (13:00-21:00 T), 8 h (jacar:C14110571800@0616; jacar:C14110571900@0626) | jacar:C14110571800@0616;jacar:C14110571900@0626 |
| 5 | S11 | att_tanks | used from 1 Jan (jm54:767), number not stated… (kept) | + J: one medium-tank coy of the 2nd Echelon put under Kawamura Force 09:30 (11:00 T) 1 Jan until Kampar was taken (jacar:C14110571900@0630); with the Marudai bn (I/42) it occupied Kampar night 2/3 Jan (jacar:C14110571900@0657); regiment not stated | jacar:C14110571900@0630;jacar:C14110571900@0657 |
| 6 | S11 | j_losses | 'heavy losses at Kampar' (jawiki J_5DIV article summary, low… (kept) | + J (5 Div combat report annex, whole period 26 Dec - 12 Jan, not Kampar alone; divisional units only): 143 dead (KIA 10 offrs + 110 men, DOW 16, illness 7), ~351 wounded (14[?] offrs + 337[?] men), 1 missing; 41 Inf, which fought little else after Gopeng, 47 dead and 121 wounded men (officers illegible) (jacar:C14110572600@0786); engineers had over ten killed and wounded 'in an instant' at the demolished bridge ~2 km N of Kampar 1 Jan (jacar:C14110571900@0637) | jacar:C14110572600@0786;jacar:C14110571900@0637 |
| 7 | S11 | notes | Key 'held' example: prepared, good obs and artillery; ended … (kept) | + 5 Div combat report: J estimate of the Kampar artillery 4 batteries (apparently 3 guns each) with good OPs (jacar:C14110571900@0629); 'a strong position of several lines with countless wire entanglements' (jacar:C14110572400@0780); flank moves: Hanawa Det (II/42 less 1 coy) ordered 08:30 (10:00 T) 30 Dec by Op Order 263[?] down the Sungei Kinta in 40 folding boats from Tanjong Tualang to land at Pekan and cut the road S of Kampar (jacar:C14110571800@0598-0601; jacar:C14110571800@0608), still at the E edge of the forest facing the enemy on 1 Jan (jacar:C14110571900@0630); Watanabe Det (11 Inf) landed at Hutan Melintang night 1/2 Jan (jacar:C14110571900@0634); Guards Yoshida Det took Telok Anson 09:10 (10:40 T) 2 Jan (jacar:C14110571900@0641; jacar:C14110571900@0646); end: J has the enemy withdrawing after dark 2 Jan, the Kobayashi bn (III/42) taking the second line ~22:30 (midnight T) and the Marudai bn with the tank coy occupying Kampar (jacar:C14110571900@0656-0657), consistent with end 21:00 | jacar:C14110571900@0629;jacar:C14110572400@0780;jacar:C14110571800@0598-0601;jacar:C14110571800@0608;jacar:C14110571900@0630;jacar:C14110571900@0634;jacar:C14110571900@0641;jacar:C14110571900@0646;jacar:C14110571900@0656-0657 |
| 8 | S11 | alt_ja | (empty) | J lessons: at 11:00 (12:30 T) 2 Jan a front-line report that the leading bn had 'taken the enemy first line' made the division think it had reached the NW edge of Kampar; in fact that bn had not moved since the morning and only one coy of another bn held the high ground S of the railway ~1 km N of Kampar (jacar:C14110572400@0779); supports the stand's 'held' character until the ordered withdrawal | jacar:C14110572400@0779 |
| 9 | S12 | alt_ja | (empty) | J (5 Div combat report): Watanabe Det main body sailed from Lumut in 2 daihatsu, 3 shohatsu and ~60[?] native craft, was attacked at the Bernam mouth by patrol boats and 3 aircraft 19:30 (21:00 T) 1 Jan with 2 lightly wounded, and was signalled 22:10 (23:40 T) to land near Hutan Melintang instead of Kuala Selangor (jacar:C14110571900@0633); Guards (Yoshida Det) took Telok Anson 09:10 (10:40 T) 2 Jan (jacar:C14110571900@0646; Kirby: street fighting from 07:00); Watanabe main body left Hutan Melintang 20:30 (22:00 T) 2 Jan (jacar:C14110571900@0643); the enemy facing the Yoshida bn began withdrawing ~06:40 (08:10 T) 3 Jan; the Watanabe Det was then held by an enemy with guns behind a river ~10 km SE of Telok Anson ~10:30 (12:00 T) 3 Jan (jacar:C14110571900@0661-0662) | jacar:C14110571900@0633;jacar:C14110571900@0646;jacar:C14110571900@0643;jacar:C14110571900@0661-0662 |
| 10 | S12 | notes | Landing: 1.5 bns 11 Inf at Utan Melintang 19:30 1 Jan + III/… (kept) | + J_III_11 not added: the Ichikawa bn (an infantry bn less a coy under Maj Ichikawa) was with the Watanabe Det, sent up the Bernam 2 Jan and switched to Kuala Selangor 3 Jan (jacar:C14110571900@0643; jacar:C14110571900@0661); its number is in question (II/11 in the 5 Div central report, III/11 in units.csv; see CHANGELOG_jacar_div5_cr_central.md) | jacar:C14110571900@0643;jacar:C14110571900@0661 |
| 11 | S50 | att_units | (empty) | J_42INF | jacar:C14110571900@0657-0658;jacar:C14110572000@0688 |
| 12 | S50 | demolition | a second bridge blown after the M.S. 32 1/2 ambush; Tapah br… (kept) | + J: Ando Force drove off the enemy watching party at the demolished Tapah bridge 05:30 (07:00 T) 4 Jan and made it passable on foot in ~1 h (jacar:C14110571900@0670); full bridge 11:30 4 Jan - 15:10 5 Jan (13:00-16:40 T), ~27.5 h (jacar:C14110571900@0673; jacar:C14110572000@0682-0683) | jacar:C14110571900@0670;jacar:C14110571900@0673;jacar:C14110572000@0682-0683 |
| 13 | S50 | notes | New in the uk_ind pass (STANDS_NOTES.md, Bellers). A clean '… (kept) | + att_units J_42INF from the 5 Div combat report: Ando Force's Marudai bn (I/42) with a tank coy passed through at Kampar and led the pursuit to Tapah on 3 Jan (jacar:C14110571900@0657-0658; I/42 per jacar:C14110572000@0688); the tank coy's regiment is not stated, so J_6TK was not added | jacar:C14110571900@0657-0658;jacar:C14110572000@0688 |
| 14 | S50 | alt_ja | (empty) | J (5 Div combat report): the Marudai bn with a tank coy beat part of the enemy with armoured vehicles in the defile 4 km NW of Tapah, defeated enemy with guns and mortars near the high ground NW of Tapah 12:50 (14:20 T) and reached ~2 km NW of Tapah 14:10 (15:40 T) 3 Jan; enemy ~4 btys + mortars on the left bank of the Tapah river (jacar:C14110571900@0658); tanks: J has a tank coy with the leading bn vs att_tanks 0 (Bellers has none at the ambush or the killing ground); the J times fit Bellers' 14:45 killing ground and 16:00 withdrawal | jacar:C14110571900@0658 |
| 15 | S13 | alt_ja | end: J tanks at Trolak 06:40 (Tokyo 08:10; jacar:C1411075930… (kept) | + 5 Div combat report: the engineer platoon cleared mines, the tank obstacle and two wire belts before the tanks; at 03:30 (05:00 T) 10 medium tanks + 1 rifle coy (Kobayashi bn, III/42) + the engr pl broke 7 lines over 6 km (5 wired) in 3 h, Trolak ~06:40 (08:10 T) (jacar:C14110572000@0698-0699), agreeing with the 25th Army summary; j_losses: the 5 Div annex records 1 medium tank lost in the whole period 26 Dec - 12 Jan (jacar:C14110572600@0790) vs Kirby's 3+ tanks destroyed or disabled; disabled and recovered tanks may not count as lost | jacar:C14110572000@0698-0699;jacar:C14110572600@0790 |
| 16 | S14 | alt_ja | bridge taken: J 09:30 (Map 3, Tokyo 11:00) or held 'since' 1… (kept) | + 5 Div combat report: the medium-tank coy went on alone from Trolak and held the Slim bridge alone from 12:00 (13:30 T) until the Kobayashi bn (III/42), the Marudai bn and the light-tank coy came up after breaking 28 Bde, 'hastily manning its positions', and a covered mortar position near Slim River; claim: a position 30 km deep broken, 2 inf bdes, 3 arty regts (46 guns) and ~100 tanks[?] destroyed (jacar:C14110572000@0699-0701); the citations section credits Ando Force with destroying two brigades (jacar:C14110572500@0783) | jacar:C14110572000@0699-0701;jacar:C14110572500@0783 |
| 17 | S15 | notes | Unit id C_73BTY may not exist in units.csv; check. Mostly a … (kept) | + Ichikawa Det numbering: units.csv has J_III_11 = Ichikawa; the 5 Div central report's 11 Jan sketch labels the Ichikawa Det '1500/11 arrived (II/11i)' at Rawang and the Shiba bn III/11 (jacar:C14110572100@0771; jacar:C14110572000@0719); att_units not changed (see CHANGELOG_jacar_div5_cr_central.md section 3); the Ichikawa Det was formed 3 Jan on the Ichikawa bn and sent from Sabak by the coast road (jacar:C14110571900@0661); its advance guard beat ~60 enemy guarding a bridge ~10 km NW of Kuala Selangor 15:00 (16:30 T) 4 Jan, with ~2 coys of bicycle troops (jacar:C14110571900@0672) | jacar:C14110572100@0771;jacar:C14110572000@0719;jacar:C14110571900@0661;jacar:C14110571900@0672 |
| 18 | S15 | alt_ja | (empty) | J (5 Div combat report): Ichikawa Det surprised ~60 resting enemy ~8 km NE of [Kampong Bharu?] 03:00 (04:30 T) 5 Jan, then found both Batang Berjuntai bridges already blown (jacar:C14110572000@0680), vs Kirby bridges destroyed morning 6 Jan; 03:00 (04:30 T) 7 Jan the enemy crossed near Kuala Selangor and attacked along the road with ~10 tanks[?] while ~200 with 6 guns attacked from near Batang Berjuntai (jacar:C14110572000@0710); the J crossing was put back to the night of 8 Jan for lack of materials (jacar:C14110572000@0711) and prepared for ~22:30 (midnight T) 8 Jan (jacar:C14110572000@0719); it crossed upstream of the bridge 4 km NE of Batang Berjuntai and by the morning of 9 Jan was ~2 km SW of it; enemy ~200 with mortars, artillery silent; the enemy cut off at the crossing resisted, then fell back toward Batang Berjuntai, ~50 mopped up (jacar:C14110572100@0729-0730); bicycles ferried 10 Jan, main body left for Rawang 11:30 (13:00 T) 10 Jan (jacar:C14110572100@0738); end: J crossing night 8/9 Jan and opposed, vs Kirby 'J crossed unopposed night 9/10' (end kept at 00:00 10 Jan; J alternative ~06:00 9 Jan) | jacar:C14110572000@0680;jacar:C14110572000@0710;jacar:C14110572000@0711;jacar:C14110572000@0719;jacar:C14110572100@0729-0730;jacar:C14110572100@0738 |
| 19 | S16 | alt_ja | (empty) | 5 Div combat report (second-hand): part of the Guards reached the area N of Klang ~14:30 (16:00 T) 10 Jan and part of its seaborne force was landing near Morib at about the same time (Op Order 305, jacar:C14110572100@0741); air report 11 Jan: the Kokushi Det (4 Gds) main body moving E on foot and bicycle from ~4 km NE of Klang, its boat force landing near Port Swettenham 09:30 (11:00 T) (jacar:C14110572100@0748); ~12:30 (14:00 T) 11 Jan pursuing E through 'Kampong Dengkil'[?] ~30 km SE of Klang (Op Order 308, jacar:C14110572100@0751); Morib on 10 Jan and Port Swettenham on 11 Jan may be two landings or one place misreported (conf m); fits Kirby's II/4 Gds landing on the afternoon of 10 Jan | jacar:C14110572100@0741;jacar:C14110572100@0748;jacar:C14110572100@0751 |
| 20 | S17 | att_units | J_5DIV;J_11INF | J_5DIV;J_11INF;J_6TK | jacar:C14110572100@0731-0732 |
| 21 | S17 | att_tanks | (empty) | J: the 1st and 4th coys 6 Tk Regt were with the Watanabe Force to 9 Jan, then left for maintenance; one medium-tank coy 6 Tk Regt sent forward to it from early 10 Jan; number of tanks not stated (jacar:C14110572100@0731-0732) | jacar:C14110572100@0731-0732 |
| 22 | S17 | demolition | (empty) | J: 9 Jan, demolitions 2 km N and ~3 km S of Kerling repaired by one engineer coy each in 5 h and 6 h (jacar:C14110572100@0733-0734); Serendah bridge repaired by the 15 Ind Engr Regt, complete 07:00 (08:30 T) 11 Jan, ~24 h after it was blown (jacar:C14110572100@0760; jacar:C14110572100@0771); the bridge 7 km SE of Rawang 'thoroughly demolished': 1 coy of the 5 Engr Regt sent ahead by bicycle repaired it 11:00-20:00 (12:30-21:30 T) 11 Jan while troops went round by a bypass to the N; all demolitions to KL repaired by 21:30 (23:00 T) 11 Jan (jacar:C14110572100@0759-0760) | jacar:C14110572100@0733-0734;jacar:C14110572100@0760;jacar:C14110572100@0771;jacar:C14110572100@0759-0760 |
| 23 | S17 | notes | Thinly sourced in Kirby; Prasad/Wigmore detail not read. Can… (kept) | + att_units: J_6TK added (tank coys with the Watanabe Force, see att_tanks; jacar:C14110572100@0731-0732); J_III_11 not added (the Shiba bn is III/11 in the 5 Div central report, but units.csv labels J_III_11 Ichikawa; see CHANGELOG_jacar_div5_cr_central.md section 3); 5 Div day narrative 9 Jan: enemy ~150 withdrawing, blowing bridges and laying mines; Watanabe Force at Kerling 07:30 (09:00 T), Kuala Kubu 09:55 (11:25 T), Ulu Yam 15:30 (17:00 T), then held N of Sungei Tempayan by an enemy with guns until a night attack (jacar:C14110572100@0728-0729; jacar:C14110572100@0733); after this stand's end, the Left Flank Det (Tomono bn, 41 Inf less ~2 coys) jungle hook from Ulu Yam on 11 Jan reached the state boundary 16:00 (17:30 T) and was recalled (jacar:C14110572100@0748-0749; jacar:C14110572100@0758) | jacar:C14110572100@0731-0732;jacar:C14110572100@0728-0729;jacar:C14110572100@0733;jacar:C14110572100@0748-0749;jacar:C14110572100@0758 |
| 24 | S17 | alt_ja | (empty) | 5 Div combat report: Watanabe Force entered Sungei Tempayan by night attack 21:30 (23:00 T) 9 Jan (jacar:C14110572100@0733); night attack on Serendah 04:30 (06:00 T) 10 Jan (11 Inf 3 Coy diary: contact 05:50); at 11:50 (13:20 T) held at the S end of Serendah and a line ~700 m S of it by crossfire from an enemy with guns and tanks, then drove it off and pursued on Rawang (jacar:C14110572100@0737-0738); evening 10 Jan near Simpang Sungei Choh: 27 enemy dead counted, 5 POW, 6 tanks [AFV], 6 guns, 10 MG, 59 automatic rifles captured (jacar:C14110572100@0749-0750), more than the 11 Inf 3 Coy diary's 3 AFVs, 3 AT guns, 4 lorries for the same night pursuit (jacar:C14110584600@1392); after this stand's end: the Ichikawa Det fought an enemy of unknown strength with 5 mortars and 5 tanks at the fork 7 km W of Rawang from 16:00 (17:30 T) 10 Jan until it withdrew ~22:30 (midnight T) (jacar:C14110572100@0738); Rawang occupied 04:30 (06:00 T) 11 Jan and the Shiba bn (III/11) past the demolition 6 km SE of Rawang 08:30 (10:00 T) (jacar:C14110572100@0750); Watanabe Force into KL ~18:30 (~20:00 T) 11 Jan (jacar:C14110572100@0758; jacar:C14110572100@0771) | jacar:C14110572100@0733;jacar:C14110572100@0737-0738;jacar:C14110572100@0749-0750;jacar:C14110584600@1392;jacar:C14110572100@0738;jacar:C14110572100@0750;jacar:C14110572100@0758;jacar:C14110572100@0771 |
| 25 | S10 | sources | kirby1:4279-4300;wig10:431-435;prasad:4120-4122… (kept) | + jacar:C14110571700@0557;jacar:C14110571800@0579;jacar:C14110571800@0584;jacar:C14110571800@0577;jacar:C14110571800@0586;jacar:C14110571800@0591;jacar:C14110571800@0592;jacar:C14110571800@0616;jacar:C14110571900@0626 | |
| 26 | S11 | sources | kirby1:4308-4360;jm54:761-773;wig10:417-461;jawiki:J_5DIV;be… (kept) | + jacar:C14110571900@0630;jacar:C14110571900@0657;jacar:C14110572600@0786;jacar:C14110571900@0637;jacar:C14110571900@0629;jacar:C14110572400@0780;jacar:C14110571800@0598-0601;jacar:C14110571800@0608;jacar:C14110571900@0634;jacar:C14110571900@0641;jacar:C14110571900@0646;jacar:C14110571900@0656-0657;jacar:C14110572400@0779 | |
| 27 | S12 | sources | kirby1:4334-4361;wig10:451-458;jm54:769-795… (kept) | + jacar:C14110571900@0633;jacar:C14110571900@0646;jacar:C14110571900@0643;jacar:C14110571900@0661-0662;jacar:C14110571900@0661 | |
| 28 | S50 | sources | bellers:p108;bellers:p110-112… (kept) | + jacar:C14110571900@0670;jacar:C14110571900@0673;jacar:C14110572000@0682-0683;jacar:C14110571900@0657-0658;jacar:C14110572000@0688;jacar:C14110571900@0658 | |
| 29 | S13 | sources | kirby1:4745-4825;kirby1:4881-4896;wig10:599-621;jm54:831;jac… (kept) | + jacar:C14110572000@0698-0699;jacar:C14110572600@0790 | |
| 30 | S14 | sources | kirby1:4835-4881;wig10:599-621;jacar:C14110759300@0881-0882;… (kept) | + jacar:C14110572000@0699-0701;jacar:C14110572500@0783 | |
| 31 | S15 | sources | kirby1:4729-4741;kirby1:4990-4996… (kept) | + jacar:C14110572100@0771;jacar:C14110572000@0719;jacar:C14110571900@0661;jacar:C14110571900@0672;jacar:C14110572000@0680;jacar:C14110572000@0710;jacar:C14110572000@0711;jacar:C14110572100@0729-0730;jacar:C14110572100@0738 | |
| 32 | S16 | sources | kirby1:4995-5004;awm52-2-3mt:p5-6… (kept) | + jacar:C14110572100@0741;jacar:C14110572100@0748;jacar:C14110572100@0751 | |
| 33 | S17 | sources | kirby1:4990-4994;kirby1:5005;prasad:4639;jacar:C14110584600@… (kept) | + jacar:C14110572100@0731-0732;jacar:C14110572100@0733-0734;jacar:C14110572100@0760;jacar:C14110572100@0771;jacar:C14110572100@0759-0760;jacar:C14110572100@0728-0729;jacar:C14110572100@0733;jacar:C14110572100@0748-0749;jacar:C14110572100@0758;jacar:C14110572100@0737-0738;jacar:C14110572100@0749-0750;jacar:C14110584600@1392;jacar:C14110572100@0738;jacar:C14110572100@0750 | |

In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...". Value changes show both values in full.
The full text is in `stands.csv`.

## 2. Conflicts recorded in `alt_ja`

| stand | existing value (kept) | Japanese value | note |
|---|---|---|---|
| S12 | Kirby: Telok Anson street fighting from 07:00 2 Jan (III/4 Gds by river) | Guards took Telok Anson 09:10 (10:40 T) (jacar:C14110571900@0646) | not a contradiction: J gives the time the town was taken, Kirby the start of the fight |
| S13 | `j_losses`: 3+ tanks destroyed or disabled (Kirby) | 1 medium tank lost in the whole period 26 Dec - 12 Jan (5 Div annex, jacar:C14110572600@0790) | disabled-and-recovered tanks are probably not counted as 損耗; Bellers' 7 knocked out stays the high value |
| S15 | Batang Berjuntai bridges destroyed morning 6 Jan (kirby1:4740) | both bridges already blown when the Ichikawa Det arrived after 03:00 5 Jan (jacar:C14110572000@0680) | a day apart; the J may have met an earlier demolition (the S15 `demolition` field is unchanged) |
| S15 | `end` 00:00 10 Jan: "J crossed unopposed night 9/10" (Kirby) | crossed night 8/9 Jan (prepared for ~22:30, midnight T), opposed by ~200 with mortars, ~50 mopped up (jacar:C14110572000@0719; jacar:C14110572100@0729-0730) | section 3, item 2 |
| S17 | 11 Inf 3 Coy diary: contact at Serendah 05:50 10 Jan | 5 Div: night attack on Serendah 04:30 (06:00 T) (jacar:C14110572100@0737) | J against J; `start` (12:00 8 Jan) is not affected |
| S17 | `c_losses` J claim from the 3 Coy diary: 3 AFVs, 3 AT guns, 4 lorries | regiment-level count for the same night: 27 dead, 5 POW, 6 tanks [AFV], 6 guns, 10 MG, 59 automatic rifles (jacar:C14110572100@0749-0750) | J against J; `c_losses` kept |
| S50 | `att_tanks` 0 (Bellers sees none) | a tank coy with the leading Marudai bn; armoured vehicles met in the defile 4 km NW of Tapah (jacar:C14110571900@0658) | the J tanks may have stayed on the road behind the bridge demolitions; `att_tanks` kept |

## 3. Not applied / for the user

1. **Unit id: which battalion was the Ichikawa Detachment?** Unit ids were not changed, by instruction.
   - Question: J_III_11 in `units.csv` is "III/11 (Ichikawa)". This report labels the Ichikawa Det **II/11** and the Shiba bn **III/11**;
     `div5_cr_north` glossed Ichikawa as I/11 and Miyake's bn as III/11.
   - Evidence:
     - this report: 11 Jan sketch "1500/11 到着 (Ⅱ/11i)" for the Ichikawa Det at Rawang and "1800/11 通過 (Ⅲ/11i)" on the KL road where
       the narrative has the Shiba bn (jacar:C14110572100@0771; jacar:C14110572100@0750); "Shiba Bn (Ⅲ/11)" in the main text on 8 Jan
       (jacar:C14110572000@0719). The sketch label is a clear, deliberate annotation, not a faint gloss.
     - `div5_cr_north`: "Ichikawa battalion (I/11i)" (jacar:C14110570400@0374; jacar:C14110570500@0416) and "Miyake battalion (III/11i)"
       (jacar:C14110570500@0411; jacar:C14110570500@0415), both small glosses read with [?]; Maj Miyake CO III/11 in the main text
       (jacar:C14110570200@0283).
     - `div5_cr_landing`: III Bn (less 8, 9 Coys) 472 = Ichikawa Det (jacar:C14110568700@0093), the basis of the J_III_11 strength row.
     - JM-54 (gold jm54 845) is the source of the current label.
   - The readings cannot all be right. Miyake = III/11 (north) and Shiba = III/11 (central) can both hold if command changed between
     December and January; Ichikawa = I/11 (north gloss) and II/11 (central sketch) cannot.
   - Options:
     - (a) keep J_III_11 = Ichikawa until the 11 Inf order of battle is checked;
     - (b) add J_II_11 "II/11 (Ichikawa)", relabel J_III_11 "III/11 (Miyake; Shiba in Jan)", and move the Ichikawa alias;
     - (c) as (b) but with J_I_11, following the north glosses.
   - Recommendation: **(b)**, after one check of the 5 Div organisation table (frames 0257-0259, `div5_cr_north`) or the 11 Inf records.
     The central sketch is the only clear, non-gloss reading of the three, and Shiba = III/11 is in the main text.
   - Exact change if (b): in `units/ext_defs.py` / `units_proto.csv` rename J_III_11 to "III/11th Battalion (Miyake; Shiba Jan 1942)",
     add J_II_11 "II/11th Battalion (Ichikawa Detachment)", parent J_11INF, est. 867, move the "Ichikawa" alias, run
     `python3 units/rebuild.py`. Then: S15 `att_units` J_III_11 → J_II_11; S17 `att_units` add J_III_11 (Shiba bn on the trunk road 8 Jan,
     jacar:C14110572000@0719); the 8 Dec strength row (472, `jacar:C14110568700@0093`) needs re-reading, since the embarkation table says
     "III Bn" and the landing pass equated it with the Ichikawa Det. A caveat note was added to that row (section 4).
2. **S15 end: J night 8/9 vs Kirby night 9/10.**
   - Options:
     - (a) keep `end` 00:00 10 Jan (Kirby) with J in `alt_ja` (done);
     - (b) `end` → 1942-01-09T06:00 (the J "this morning" position ~2 km SW of the bridge; Tokyo ~07:30), `duration_h` 132 → 114.
   - Recommendation: (a) until Prasad's or Moir's account of the Selangor line is read. The J crossing date is consistent across
     three frames (0711, 0719, 0729), so (b) is likely if the British side agrees. S15 is the longest stand (the max, 132 h); (b) would make
     S32 (120 h) the max; the upper quartile would not move (S15 stays above it).
3. **向田 / J_MUKAIDE label.** The detachment written 向田 (Mukoda/Mukaida) in Army Op Order 102 and 5 Div Op Order 307
   (jacar:C14110572100@0762-0764; jacar:C14110572100@0768) is J_MUKAIDE in `units.csv`; JM-54's "Kouda" is another reading.
   Recommendation: keep the id; change the label to "Mukoda (向田) Det". Not done here (unit ids and labels outside scope). No stand cites it.
4. **J_6TK in S11 and S50.** The tank coy at Kampar and Tapah is not identified by regiment in this report (0630, 0657). If the user takes
   it as 6 Tk (the 6 Tk Regt less one coy came under the division on 30 Dec, jacar:C14110571800@0611), add J_6TK to S11 and S50 `att_units`.
   Not done.
5. **Captured "tanks (armoured vehicles)" 54[?].** The annex total (jacar:C14110572600@0787) is probably Bren/universal carriers. It was not
   put into any stand: it covers the whole period. Worth reconciling with the 25 Army Slim River summary (84 AFVs, S14 `c_losses`).
6. **New-stand candidates not added.**
   - **Tanjong Malim, 8 Jan** (enemy with 4 mortars 1 km N of the town, entered 16:00): the British unit, strength and end are not in the
     repo's text; one J sentence (jacar:C14110572000@0719). Falls between S14 and S17; could go into S17 `notes` if wanted.
   - **Fork 7 km W of Rawang, 10 Jan** (Ichikawa Det against 5 mortars and 5 tanks, 16:00-22:30): def_units unknown, probably part of the
     Kuala Selangor force falling back to Rawang. Recorded in S17 `alt_ja`. If wanted: S57 "fork W of Rawang (Selangor force rearguard)",
     1942-01-10T16:00 to 1942-01-10T22:30 (6.5 → 6 h), att J_III_11 (pending item 1), def unknown, outcome withdrew_ordered, conf l.
   - Kampong Pulai (28 Dec), Kuala Kubu - Ulu Yam (9 Jan) and the Left Flank Det hook were folded in (Options chosen). Next free id stays S57.
7. **S11 outcome / S14 outcome.** Nothing in the report argues for a change; none made.

## 4. `units/strength_manual.csv` and the strength timeline

The proposal gave nine new `loss` rows (kind dead/wounded, date 1942-01-12). They were **not** written as rows: `build_strength.py` would
have added them to `strength_timeline.csv` as strength figures (e.g. J_41INF "47 men" on 12 Jan), and J_5ENGR has no timeline row to
attach to. Following the north pass, five `action=annotate` rows were written, dated 1941-12-08, attaching to the existing 8 Dec
embarkation rows (src prefix `jacar`); each note states its own period. All figures were checked against the table in `transcript.md`
(frame 0786), with the column and row sums.

| unit_id | src | appended to the 1941-12-08 row's note |
|---|---|---|
| J_5DIV | jacar:C14110572600@0786 | 26 Dec - 12 Jan: 120 KIA (10 offrs), 16 DOW, 7 died of illness = 143 dead; ~351 wounded (14[?] offrs + 337[?] men); 1[?] missing; 5 FA 7 dead / 1 + 14 wounded; 5 Engr 21 dead by column sum (cell reads 19[?]) / 1 + 39 wounded; 5 Recon 1 offr wounded; 21 Bde, 21 Inf none; 1 medium tank lost (@0790); divisional units only by the table's columns |
| J_11INF | jacar:C14110572600@0786 | 27 dead (1 offr KIA), 42[?] men wounded, officers illegible |
| J_41INF | jacar:C14110572600@0786 | 47 dead (2 offrs KIA; 37 KIA, 6 DOW, 2 illness), 121 men wounded, officers illegible; mostly Kampar |
| J_42INF | jacar:C14110572600@0786 | 37 dead (3 offrs KIA; 26 KIA, 6 DOW, 2 illness), 3[?] offrs + 108 men wounded, 1[?] missing |
| J_III_11 | jacar:C14110572100@0771 | unit-number caveat: Ichikawa Det = II/11 in this report, Shiba bn = III/11; "= Ichikawa Det" in this row in doubt (section 3, item 1) |

The 11 Inf and 41 Inf wounded officers are illegible; the total (14[?]) implies 7 between them. J_5ENGR and J_5FA have no timeline row, so
their figures are in the J_5DIV note.

**Timeline rebuild.**
- `strength_timeline.csv` was rebuilt with the exact `build_strength.py` command from the brief, over the landed batches. It stays at 359 rows.
- `diff` against the copy saved before the rebuild shows exactly 5 changed lines: the `note` of J_11INF, J_41INF, J_42INF, J_5DIV and J_III_11
  at 1941-12-08 / `jacar:C14110568700@0089|0093|0095`, extended as above. No line was added or removed, and no number changed.
- `strength_unresolved.csv` is unchanged, and the build printed no "no row" warning.

## 5. Effect on `analyse.py`

| statistic | v0.26 | v0.27 |
|---|---|---|
| outcomes, durations, quartiles | held 5, withdrew 36, broken 7, cut off 5, surrendered 3; median 27 h (10.25 / 27 / 49) | unchanged |
| J tanks present, AT recorded | 17 stands, 9 bad outcomes | unchanged |
| J tanks present, no AT recorded | 2 stands, 1 | **3 stands, 1** (S17, withdrew) |
| J tanks: yes / unknown rows of the cross-table | 19 / 22 | 20 / 21 (S17 moves; median with tanks 28 h unchanged, mean 30 → 31 h) |
| attacker strength known | 25 of 56 | unchanged |
| fill: `att_units` / `att_tanks` / `demolition` / `alt_ja` | 51 / 34 / 31 / 29 of 56 | 52 / 35 / 32 / **36** of 56 |

- The only coded move is S17's `att_tanks` going from empty to filled (J text), so S17 counts as "J tanks present"; it has no
  `def_atk_guns`, so it joins the "no AT recorded" group with a `withdrew_ordered` outcome. No bad-outcome count changed.
- **`STANDS.md`:** version line (v0.26 → v0.27, one clause); a v0.27 column in the Headline table; one row in "Conflicts between sources"
  (S15 crossing night). The Tanks paragraph ("18 stands had Japanese tanks present"), the Odds and fill-rate paragraphs were not
  regenerated; previous passes left them at older values too.
