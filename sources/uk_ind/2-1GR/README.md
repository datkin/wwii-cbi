# 2/1st Gurkha Rifles (28 Ind Bde, 11 Ind Div), Malaya Dec 1941 – Feb 1942: Bellers, *1st K.G.V's Own Gurkha Rifles* vol. 2 (1956)

Source: E. V. R. Bellers, *The History of the 1st King George V's Own Gurkha Rifles (The Malaun Regiment)*, vol. 2, 1920–1947
(Gale & Polden, 1956). We used the archive.org OCR text `cache/uploads/uk_ind/ia/1stgurkha-iflesvol2bellers/1stGurkhaRiflesVol2Bellers_djvu.txt`
(git-ignored). There are no page images (see `../README.md`). The book is probably still in copyright, so this folder holds
structured data and short paraphrases only. Quotations are kept to a few words, and there is no transcript.

Pages cited are the book's **printed page numbers**. Times are **as printed** (24-hour "hours"), which is Malayan civil time (GMT+7:30).
Japanese sources in this repo use Tokyo time, which is Malaya + 1:30.

## Files

| File | Content |
|---|---|
| `events.csv` | 108 rows, 9 Sep 41 – 16 Feb 42. Columns: date, time_local, unit, subunit, location, place_ms, event_type, enemy, description, page, confidence. Rows whose `unit` ends in "(context)" are other units' events that Bellers gives because they bear on 2/1 GR (for example 2/2 GR and 2/9 GR at Jitra and Slim, or the tank halts). |
| `strengths_casualties.csv` | 49 rows: every number Bellers gives for the battalion, its parties and sub-units, and a few for neighbours and the enemy. |
| `engagements.csv` | 7 rows: three fights at Asun (B Coy, A/C Coys, Bn HQ), the Bt Penia break-out, the two Tapah actions, and the Slim River tank strike. |

Coverage: ch. 5 (pp. 63–79, Asun), ch. 6 (pp. 80–105, Jitra, Gurun, Krian, Perak/Blanja), ch. 7 (pp. 106–127, Kampar/Temoh, Tapah,
Slim River, Johore), ch. 8 (pp. 128–143, Naval Base, the last four days, surrender), ch. 9 (pp. 144–155, captivity: skimmed for
numbers only), and App. 4 (pp. 334–339, stories of men who were cut off).

## Page mapping and OCR quality

- Running heads hold the printed page number: even pages read `NN 1st K.G.V's O. GURKHA RIFLES`, odd pages `CHAPTER-TITLE NN`.
  The number in the head matches the printed folio. We found **no offset**, and the bare folio at the foot of each chapter's first page agrees
  (63, 80, 106, 128, 144, 334).
- OCR slips in the heads: p. **81** is read as "51" (`FROM JITRA TO THE PERAK RIVER 51`); p. 83 as "R3"; p. 142 has its head with no number. The sketch maps
  fall on pp. 87, 95, 99, 101, 109, 111, 123 and 140 (facing). Their captions are garbled, and "SKETCH MAP 8" was mis-taken for a page head.
- The text is clean prose. About 99% reads with confidence. OCR damage is confined to the sketch-map captions and the odd split word.

## Source character

Bellers wrote the narrative from the accounts of survivors: Fulton's letter, Winkfield, Wylie, the GSO1 Harrison, and Maj Evans of 2/2 GR for
11–15 Feb. He also used Percival's despatch and post-war Japanese accounts. **No battalion war diary survived** (the battalion was lost twice),
so the hour-stamps come from these personal accounts. They are dense for Asun (11 Dec), the Jitra/Gurun retreat, Tapah and Slim River, and
the officers' accounts agree with each other closely. Bellers gives hours for the remnant's retreat, but his numbers are round ("90 strong", "about 300").
Bellers says (p. 70) that dawn is 0530 and dusk 1930 "throughout the campaign". This does not fit Malayan time: sunrise at Jitra is about 06:50.
Read "dawn" in the book as first light, around 06:00–06:30, and treat the note as Bellers' own convention.

## (a) Timeline in brief

- **9–10 Dec.** The battalion left Ipoh by train and reached Bukit Pinang near Alor Star. D Coy was detached to guard the airfield and so missed Asun (p. 67).
  On the evening of the 10th the battalion, less D Coy, went under 15 Bde to hold the Asun outpost at M.S. 15–16 (p. 69).
- **11 Dec, Asun.** There was no wire and no prepared position. B Coy was pushed forward to M.S. 18½ under 1/14 Punjab. At about 1700 a monsoon storm hid a tank and
  lorried-infantry column, which went straight through 1/14 Punjab and B Coy (pp. 72–74). At about **1815** the column reached the Asun causeway. Its demolition failed,
  and Maj Bate (23 Fd Coy) was killed trying to fire it. CHM Manbahadur's Boys rifle hit three tanks (p. 75). Infantry crossed the marsh under mortar fire, and the
  lines to both forward companies went dead at 1830. A Coy broke out at about 1845–1900 and C Coy at 1930. The HQ harbour beat off two infantry charges, then
  7 medium tanks fired into it for 15 minutes, and it was **broken up after about 30 minutes** (pp. 76–77). Of about **550 in action, 90 were assembled next day** and about **350 never came back** (pp. 78–79).
- **12–13 Dec, Jitra.** The 90-strong remnant dug in east of the road behind the Bata (p. 82). The withdrawal order never reached it, and at 0630 on the 13th it
  found the division gone (p. 85). It marched 24 miles across country on the wrong side of the enemy to the Kedah line, which it reached just before 1800 (p. 86).
- **14–16 Dec, Gurun.** By lorry and on foot it reached Chempadak, NE of Gurun. With D Coy back it numbered about 250, and it was not engaged (pp. 88–91). It joined Selby's
  rearguard column of about 1,000 at 1400 on the 15th. Bridges had been blown in front of the column, so it waded or filed across them; it reached the S. Lalang at 0100 on the 16th (pp. 92–94).
- **17–24 Dec.** The battalion reorganised at about 320 men (p. 96) and held the Krian. With a draft of 70 it rose to just over 400 (p. 98). It covered the Blanja
  pontoon bridge under bombing (3 bombers every 15–20 min), crossed after dark on the 23rd, and the bridge was breached (pp. 100–102).
- **30 Dec – 3 Jan, Temoh and Tapah.** It was with Stokes Force on Kampar's west flank and was not attacked (pp. 106–108). On **3 Jan at Tapah** a carrier ambush at a blown bridge
  killed about 60 of a Japanese working party, and the battalion stopped a company-plus attack on open killing ground. A pre-planned flank counter-attack routed
  the outflanking move, and the battalion withdrew on time at 1600 with **one man wounded** (pp. 110–112).
- **7 Jan, Slim River.** About 300 Gurkha ranks marched out at 0710 for Cluny Estate. Div HQ's deploy order had put them on the road at the worst moment
  (p. 117). Near M.S. 71, at about 0730, about a dozen tanks came up from behind through the marching column and halted for 10 minutes firing into the rubber, and the
  battalion dispersed into the jungle. The battalion had no AT weapons (pp. 117–120). **250 were missing**, and Fulton was mortally wounded (pp. 121–122).
- **10 Jan – 15 Feb.** Thirty-odd survivors became a platoon, and after a draft of 71 the "A Coy 2/1 GR" of 2/2 GR (p. 125). The company had 253 GOR all told, 146 of them forward (p. 126).
  It held beaches at Pontian and then the Naval Base, where on 6 Feb 10 were killed and 13 wounded by shells in a magazine (p. 130). From 14 Feb it filled a gap at Thomson/Braddell Rd under 53 Bde
  (pp. 138–140). The cease-fire was ordered for 1600 on 15 Feb, but firing went on until 2100 (p. 141).
- **Totals.** About 1,000 GOR went into captivity: about 350 taken at Asun, 250 after Slim, and 450 on Singapore including a draft of 200. After the war, **182 were
  missing (about 70 battle deaths) and 68 had been wounded** (p. 143).

## (b) Findings relevant to modelling

1. **Tank shock against infantry with no AT weapons ends a fight in minutes, not hours.** At Asun the HQ group lasted **about 30 min, 15 of them under tank fire** (p. 77).
   The forward companies broke within 45–75 min of the first contact (1815 to 1830/1930). At Slim the marching battalion
   ceased to exist as a unit within about **10 minutes** of the first tanks (p. 118). In both cases the infantry had already held off the infantry
   attacks: at HQ, two charges were repulsed, and at Tapah, with no tanks, the same battalion won its fight. The decisive variables are tanks and
   anti-tank means, not the infantry's morale.
2. **A single AT weapon at a defile buys time, not the position.** A Boys rifle at the Asun causeway hit 3 of 4 tanks and made the
   column wait for its infantry (p. 75). The demolition failed (p. 74), as it did again at the M.S. 13½ bridge (p. 81). At Slim a mine in the
   5/2 Punjab sub-area cost the enemy 2 hours and, in Bellers' account, 7 tanks (p. 116). Suggested rule: a failed demolition removes the delay, while an AT weapon
   adds one turn of delay but does not stop the attack.
3. **Being cut off was the main way the battalion was destroyed, and a large share of the dispersed men got back.** At Asun about 460 of 550 were absent the next day. Bellers records stragglers coming back over 1–3 weeks
   (+25 on 13 Dec, about 20 on the Krian on 18 Dec, +4 on 29 Dec). His total is about 200 rejoined, so about 110 came back in parties he does not record. About 350 never returned, and 39 of them were captured on Penang (pp. 78–79, 88, 97, 336).
   At Slim, 250 of about 300 went missing. "Nearly 100" got clear of the battlefield, but almost none caught up with the retreat (p. 122). The rejoin rate is high when the
   retreat pauses (Asun to the Krian, about 1 week) and near zero when it runs on (Slim to Singapore). Battle deaths were small by comparison: 20–30 at Asun, and about 70 for the whole campaign (pp. 79, 143).
4. **Distance covered when cut off and on foot.** By 1800 on 13 Dec the remnant had covered 24 miles from Asun to the Kedah line (p. 86). It then covered a further 24 to Chempadak by dusk on the 14th, the last 2 by lorry (pp. 86–88).
   Bellers' total is 64 miles in 4½ days, including the fight and three positions dug (p. 96). Selby's column made about 10 road miles in 11 h at night through blown bridges, about 1 mph (pp. 92–94). Escapers covered 200 miles in
   15 days (Budhilal, p. 334) and 200 miles in about 25 days (Dalbahadur's party, which shrank from 56 to 15; pp. 124, 336). Road congestion on the 16 Dec retreat was 4 miles in 4 h (p. 96).
5. **Orders that came late, or not at all, caused more of the cut-offs than the enemy's attacks did.** 2/1 GR never received the Jitra withdrawal order, though three messengers tried (p. 84).
   At Gurun the order came 3 h after the neighbouring battalion had left (p. 92). At Slim the 28 Bde deploy order put the battalion on the road at the moment the tanks
   arrived, and 12 Bde had sent no warning (p. 117). For a game, a chance of losing communications per bound, applied to the units in contact, would model this.
6. **Bombing was a nuisance, not a killer.** Blanja saw a whole day of bombing every 15–20 min with no battalion casualties (p. 100). The next day cost 1 killed and 3 wounded, with no tools to dig (p. 102). The
   costly cases were bombs on a crowded conference (2/2 GR, 11 killed and 26 wounded, p. 97) and shells into a magazine on 6 Feb (10 killed and 13 wounded, p. 130).
7. **Prepared ambushes at blown bridges paid off well** (Tapah: about 60 killed for no loss, p. 110). This argues for a "rearguard ambush" action in the game.

## (c) Conflicts with stands.csv and other sources

- **S03 Asun, timing.** Bellers' outpost fight (Japanese at the causeway at 1815, lines cut at 1830, HQ attacked at 1845, C Coy out at 1930) falls inside the
  JACAR **Chichi-pachang** fight, which converts to 17:50–19:10 Malaya time (`../../jacar/jitra/README.md`). Both have an intact bridge with failed charges, infantry wading a
  swamp under mortar cover, and trucks burning. This supports stands.csv's guess that the Japanese "Chichi-pachang" is the 2/1 GR outpost. It also shows that Bellers' times are Malaya
  local. The stand's `end` of 18:50 is too early for the Gurkha companies (19:15–19:30).
- **S03, tanks.** Bellers gives **12 medium + 24 light tanks** and a lorried battalion, 36 AFVs and 45 lorries, attributed to post-war Japanese accounts (pp. 73–74).
  JACAR has one tank company with the 5th Recon Regt's armoured cars (581 men). Bellers' count is probably the whole tank regiment.
- **S03/S04, Japanese losses.** Bellers repeats a claim that the Saeki Unit "lost half its men and machines" (p. 81). JACAR Table 2 gives 27 killed and 83
  wounded out of 581 (19%) for 11–12 Dec. The JACAR figure should be kept.
- **S04 Jitra, end.** Permission to withdraw came at 2030 and orders reached brigades at about 2230 (p. 83). 2/2 GR left the Bata at 0230, and the 2/9 GR rearguard at M.S. 10
  got out at 0430 (p. 84). The British withdrawal under contact therefore ran until about 0430 on 13 Dec, while the stand's `end` is 00:00.
- **S07 Gurun.** The breakthrough came at **0300** and reached Gurun at 0700 (p. 91). The stand gives 01:30 (the Kirby night attack). The two may be different moments: the attack began at 01:30 and the defile broke at 03:00.
- **S14 Slim River.** stands.csv `cut_off_men` gives "2/1 GR (~800 est) lost". Bellers has about **300 marching**, 250 missing and about 130 in the rear echelons (pp. 116, 122).
  Bellers has 15 medium tanks leading and 7 knocked out at 5/2 Punjab (p. 116). JACAR (`../../jacar/slimriver/`) has 10 medium tanks in the first thrust, and Kirby has 3 tanks knocked out.
  Bellers' blitz starts at 0345, against Kirby's 0330, and is halted by 155 Fd Regt near **M.S. 79** (pp. 121–122).
- **units/strength_timeline.csv.** It has 2/1 GR at 300 on 16 Dec (Prasad). Bellers gives about 250 on 15 Dec and about 320 on 17 Dec, so the two agree.

Proposed stand edits are in `../STANDS_NOTES.md`.
