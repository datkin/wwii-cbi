# Commonwealth defensive stands, Malaya and Singapore 1941-42 (calibration table, v0)

`stands.csv`: 48 stands, one row per position held, from Kota Bharu (8 Dec) to the Singapore perimeter (15 Feb).
`analyse.py` prints the tables below (`python3 analysis/stands/analyse.py`). Built 2026-12-19.

## Method

- **Unit of analysis.** A stand is one Commonwealth force (battalion to division) holding one position astride an axis, from first contact
  at that position (`start`) to the moment it was lost or left (`end`). Where a battle used successive positions on different days it is split:
  Jitra into Changlun-Asun (S03) and the main position (S04); Slim River into Trolak (S13) and Kampong Slim-bridge (S14); Muar into the river
  line (S25), Bakri (S26), Parit Sulong (S27) and Bukit Pelandok (S28); Batu Pahat (S29) and the Senggarang-Rengit road blocks (S30); the
  island into 12 stands. Gemencheh (S22) and Nithsdale (S31) are ambushes, kept because they are the clearest cases of a prepared position
  against a marching column. Johore Bahru (S48) is a zero-contact control.
- **Sources.** Kirby (*War against Japan* I) is the backbone: it is the only source that gives times, dispositions and outcomes for every
  stand in one consistent narrative. Wigmore was read for the Australian stands (Gemas, Sarimbun, Ayer Hitam) and for Japanese-side loss
  figures; JM-54 for the Japanese order of battle, times and their view of resistance; Prasad and Percival for strengths and losses where
  Kirby was silent; `sources/jawiki/j_unit_events.csv` (secondary, after *Senshi Sōsho*) for Japanese times and losses. Records in
  `extract/runs` and `search/q.py` were used to find the passages; every value cites sentence ids as `src:n` (the `n` of
  `extract/full/seg`, as in the search index) or `jawiki:<unit>@<date>`.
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
| held (position never lost to attack; later left by plan) | 3 |
| withdrew_ordered | 31 |
| broken | 7 |
| cut_off | 5 |
| surrendered | 2 (Layang Layang; Singapore perimeter at capitulation) |

`withdrew_ordered` is too broad for calibration. Reading the notes, it splits three ways (a suggested `end_cause` column for v1):

| end cause | stands |
|---|---|
| forced: front penetrated or about to go, withdrawal to save the force | S01, S02, S04, S05, S06, S08, S10, S16, S17, S18, S19, S35, S40, S43, S44 (15) |
| front intact, flank or rear threatened (coastal landing, infiltration, neighbour collapse) or fatigue | S09, S11, S12, S23, S24, S29 (6) |
| by plan or command decision, little or no pressure | S15, S21, S22, S31, S33, S36, S37, S46, S47, S48 (10) |

Together with the 15 that were broken, cut off or surrendered, this gives roughly: **forced or destroyed 30, held until the flank went 6, left
by plan 13** (the 3 `held` stands included).

## Duration (hours from first contact to loss or departure), n = 48

min 2, quartiles 12 / 30 / 50, max 174.

| bin | n |
|---|---|
| 0-6 h | 3 |
| 6-12 h | 6 |
| 12-24 h | 11 |
| 24-48 h | 15 |
| 48-96 h | 9 |
| > 96 h | 4 (Mersing 174, Batu Pahat 108, Batang Berjuntai 132, Layang Layang 116) |

The typical stand lasted one to two days. The long ones are stands the Japanese did not press (Mersing, Batang Berjuntai) or that the
defender was ordered to hold while being encircled (Batu Pahat, Layang Layang). A game turn of 12 h would resolve most stands in two to four
turns; 24 h turns would lose the distinction between a night break-in and a two-day defence.

## First look at relationships

Small samples: read these as hypotheses, not estimates.

**Tanks.** 17 stands had Japanese tanks present: 9 of them ended broken, cut off or surrendered, against 1 of the 12 with tanks stated
absent. Median duration 28 h with tanks against 18 h without, but that comparison is confounded: the no-tank stands include the short
planned ambushes and the quick beach and causeway actions. The decisive tank actions are night or dawn road charges against positions
with little AT defence and failed or no demolitions: Asun (S03), Gurun (S07), Trolak (S13), Kampong Slim (S14), Bukit Timah (S38). Where AT
guns were sited and in action, tanks were stopped: Dipang check position (S10), Gemas (S23, 6 tanks), Bakri (S26, 8 tanks), Nee Soon
(S42, 3), Racecourse (S40), and Jitra on the first night (S04). This points to an AT-cover test (sited AT guns/mines yes/no) with a large
effect, rather than a continuous tank odds ratio.

**Flank threat.** No stand with a flank threat of `both` held; 3 of 7 ended cut off. Stands with a coastal-landing threat lasted longest
(median 41 h) and none was broken (6 ordered withdrawals, Machang held): the landing threatened the rear and the defender left in time (Kampar, Telok Anson,
Batang Berjuntai). Infiltration alone was the commonest threat (20) and produced most of the late, costly withdrawals. The two
cut-off-by-road-block stands (Parit Sulong S27, Senggarang S30) and the surrendered brigade (Layang Layang S32) all come after the higher
command ordered the force to stay put while its rear was being cut.

**Preparation.** `prepared` positions do not last longer here (median 12 h) because the class mixes ambushes, the island beaches and the
Jurong Line (abandoned under misread orders). The best-held positions (Kampar S11 81 h, Kota Bharu S01 23 h against a landing, Mersing,
Kuantan beaches) were prepared or fortified, and every `none`-prep stand bar one ended cut off or surrendered. Preparation looks like it
matters mainly through AT obstacles and depth, and the field to code next is "AT guns and mines sited and covering the road" (`def_atk_guns`
is only 15/48 filled).

**Night.** 6 of the 7 broken positions were broken at night (Gurun 01:30; Trolak 03:30; Muar river crossing night 15/16; Bukit Pelandok
counter-attack 04:00; Sarimbun 22:30; Bukit Timah 20:00-24:00); the exception, Asun, broke at 16:30 in rain and failing light. Night
favoured the attacker clearly.

**By month and axis.** December: 14 stands, 2 broken, none cut off; January: 22 stands, 3 broken, 4 cut off, 1 surrendered (Muar and
Batu Pahat on the coast axis, where the Guards combined frontal pressure with landings and road blocks); February (island): 12 stands,
median 12 h, short and confused. The coast axis has the highest cut-off share (3 of 8). The trunk road gives 17 stands, mostly ordered
withdrawals after 1-2 days.

**Defender state.** Fresh units (17) mostly withdrew in order (13); exhausted units (14) supply 5 of the 12 broken or cut-off outcomes.
The fresh failures are the untrained 45 Ind Bde at Muar (S25), 53 Bde at Bukit Pelandok (S28), 22 Aus Bde at Sarimbun (S34, odds ~5:1)
and the Bakri force (S26, fresh AIF battalions with shattered Indian ones).

**Odds.** Not computable yet. Attacker strength is filled in only 15/48 rows, and mostly as a regiment's establishment. The ratio figures
the sources do give: Jitra, an advanced guard of about 2 battalions and a tank company against a division (kirby1:3758; J lost 27 killed
and 83 wounded, wig08:356); Sarimbun ~5:1 (kirby1:6891); Slim River, a tank company plus 1 battalion breaking 2 brigades (kirby1:4882). Odds
were not what decided most stands. Tanks against no AT, night, and the rear being cut were.

## Losses (where stated)

- Commonwealth loss rates on bad outcomes are very high: 1/14 Punjab ~200 of 800 back after Asun; 15 Bde reduced to a quarter at Jitra;
  12 Bde 423 left after Slim River; 2/1 GR lost; Muar force ~900 out of ~4,000 back after Parit Sulong; 22 Ind Bde lost entire.
- Stands that ended in an ordered withdrawal cost little: 2/30 Bn at Gemas 81 casualties in two days; Ayer Hitam 16; Nithsdale 92;
  12 Bde at Chemor ~200.
- Japanese losses are rarely stated: Kota Bharu 800+ killed and wounded (jawiki, from *Senshi Sōsho* 24); Jitra 27 killed and 83 wounded;
  Muar-Parit Sulong a tank company plus the equivalent of a battalion (kirby1:5403); several 'heavy' without numbers.

## Conflicts between sources

| stand | conflict |
|---|---|
| S01 Kota Bharu | first landing 00:25 (Percival 1036), ~00:30 (Wigmore 103), 02:15 (JM-54 429); first wave 01:35 from ships (Senshi Sōsho) |
| S04 Jitra | British withdrawal 17:30 12 Dec (*Senshi Sōsho* via jawiki) vs orders at 22:00 for withdrawal from midnight (kirby1:3741-3742); JM-54 credits 11 Div with 5,400 men, ~90 'tanks' (carriers/armoured cars) and ~54 AT guns (jm54:469-471) |
| S12 Telok Anson | 12 Bde at nightfall 2 Jan 'some seven miles east of Telok Anson' (kirby1:4357) vs 'two miles west of' Changkat Jong (wig10:458) |
| S23 Gemas | Kirby 'several tanks' destroyed and ~80 casualties; Wigmore 6 tanks and 81 casualties (17 killed, 9 missing, 55 wounded) |
| S30 Senggarang | evacuated by sea: ~2,700 (kirby1:5652) vs ~2,000 (perc:2653) |
| S06/S07 | Senshi Sōsho: Kawamura occupied Alor Star ~11:00 13 Dec, while Kirby has the river line held all day; reconcilable (town N of river) |
| S11 Kampar | J tanks used from 1 Jan (jm54:767) vs Wigmore 'supported by tanks' throughout; J heavy losses only in the jawiki division summary (low confidence) |

## Gaps (what the next pass needs)

Fill rate by field (of 48): def_men_lo 15, def_men_hi 30, def_atk_guns 15, att_men_lo 13, att_men_hi 15, att_tanks 29, att_arty_note 17,
air 18, demolition 21, c_losses 27, j_losses 19, cut_off_men 17.

1. **Japanese strength and losses per stand.** The main gap. JM-54 names the attacking units but rarely numbers; *Senshi Sōsho* vols 1 and 24
   (via jawiki, or the scans) give regiment-level casualties for Kota Bharu and would for Kampar, Slim River, Muar and the island. Without
   them odds and the loss-exchange ratio cannot be fitted.
2. **AT defence actually in action** (guns sited, mines laid, demolitions ready) for each stand. Kirby gives it for the famous stands only;
   the 80th and 2/4th Anti-Tank Regiment war diaries (or Prasad's battery-level text) would fill it.
3. **Defender strength at the start** of each stand, not establishment: Prasad and the unit war diaries give rifle strengths; the
   `strength_timeline.csv` rows are mostly after-action.
4. **Number of tanks** in each tank attack (only Gemas, Slim River, Bukit Timah, Gopeng, Gurun are counted).
5. **Air**: whether J close air support was used at the stand (18/48 mentioned).
6. Stands still missing or thin: Krohcol at Betong/Kroh 12-15 Dec; Kuala Kangsar and Perak river (unopposed); Kampar Sahum road; Slim
   River detail from Prasad; Rawang/Serendah 8-10 Jan (S17, l); Niyor and Kluang 24-25 Jan (counter-attacks rather than stands); Kulai 29 Jan;
   island: 2/26 Bn Kranji detail, 11 Div Mandai 10-11 Feb, Opium Hill (Malay Regt) from Wigmore/Prasad, the Thomson Road battalions.
7. Japanese-side view of each stand's end (when they judged the position taken), to check end times: JM-54 gives it for about a third of
   the stands.

## Implications for the combat model (first pass)

- Resolve each stand as a hazard per turn, not a single roll: the duration distribution (median ~30 h, long right tail) fits a per-12-h
  loss chance of roughly 0.2-0.35 for a typical brigade, scaled up by tanks-without-AT, night attacks and exhaustion, and down by
  preparation and AT cover.
- Separate the **end mode** from the timing: when a position falls, the mode (orderly withdrawal / broken / cut off) depends mainly on
  whether the rear is already cut (flank_threat realised, road block behind), not on frontal odds. All 5 cut-off outcomes had a road block,
  captured bridge or tanks behind the position.
- Make the player's choice to stay or go meaningful: on this record, the disasters (Asun, Batu Pahat-Senggarang, Bakri-Parit Sulong, Layang
  Layang) come from orders to hold that ran past the moment of a safe withdrawal, and the clean ordered withdrawals cost a tenth as much.
