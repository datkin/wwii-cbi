# 2/12th Frontier Force Regiment ("2nd Sikhs"), Malaya Dec 1941 – Feb 1942: Condon, *The Frontier Force Regiment* (1962), ch. XIX

Source: Brig. W. E. H. Condon, *The Frontier Force Regiment* (Gale & Polden, 1962), ch. XIX, "The 2nd Battalion in the Second World War:
Malaya". We used the archive.org (DLI) OCR text `cache/uploads/uk_ind/ia/dli.pahar.3213/1962 The Frontier Force Regiment by Condon s_djvu.txt`
(git-ignored). The book is probably still in copyright, so this folder holds structured data and short paraphrases only, with no transcript.
The battalion is "the 2nd Sikhs" throughout (12th FF Regt, 2nd Bn, formerly 15th Ludhiana Sikhs). In this repo it is `C_2_12FF`.

Pages cited are the book's **printed page numbers**. Condon gives clock times as "1.30 a.m.", "7 p.m.", and so on. The CSVs convert these to 24-hour form
(Malayan civil time, GMT+7:30) and keep the wording ("dawn", "dusk") where no time is given.

## Files

| File | Content |
|---|---|
| `events.csv` | 84 rows, Jun 41 and 8 Dec 41 – 15 Feb 42; same columns as `../2-1GR/events.csv`. Rows whose `unit` ends in "(context)" are brigade or neighbour events. |
| `strengths_casualties.csv` | 30 rows: every figure in the chapter for the battalion, its companies and parties, plus the Japanese figures Condon quotes. |
| `engagements.csv` | 18 rows: Kota Bharu (6), Machang, the carrier ambush, Pasir Gajah, Kuantan (5), Labis, Paloh, the jungle march, Bukit Timah Rd. |

Coverage: pp. 338–386 (the chapter begins on p. 338 and runs on to p. 392 on captivity, which we did not extract). The operational narrative is pp. 348–385.

## Page mapping and OCR quality

- Running heads hold the printed number: even pages read `NNN The 2nd Sikhs ...`, odd pages `The 2nd Sikhs ... NNN`. These match the folios,
  with **no offset**. Pages 345, 353 and 361 are sketch maps (garbled captions), each with a bare folio at its foot. Page 363's head is intact, but on p. 364
  the head ("364 Withdrawal from Kuantan Commences") runs into the body text.
- The text reads cleanly (about 99%). "194]" for "1941" in the heads is the only systematic slip.

## Source character

Condon says the narrative follows the account of the Adjutant, Capt Grimwood, for Kelantan and Kuantan (p. 370 n.). Lt-Col Hawkins wrote the account of the jungle march and the Singapore Island fighting (pp. 378–385), and
Compton Mackenzie's *Eastern Epic* is quoted for the Cumming VC action (p. 369). The narrative is company-grained, with clock times only at the key moments
(0130 on 8 Dec, 1900 on 8 Dec, 0200 and 0830 on 9 Dec, 1400/1900/2100/2300 on 3 Jan, 1630 on 21 Jan, 1100 on 1 Feb). Many dates for 13–16 Dec are relative
("the next three days"). Strength figures are few but well defined (140, 700, 220, about 60, under 12).

## (a) Timeline in brief

- **8 Dec, Kota Bharu.** At 0130 the battalion, less D Coy (on the frontier) and B Coy's Sikh platoon, was ordered from Chondong to the airfield (p. 349). **B Coy** counter-attacked the
  Sabak spit from first light. It was held by cross-fire from the lagoon ridge and pinned all day, and it lost about 30 men, many drowned, getting out after dark (pp. 350, 352).
  **A Coy** retook half of Smugglers Island; Capt Medappa was killed, and the follow-up with 1/13 FFR got lost in the mangroves (pp. 350–351). At dusk the Japanese crossed the
  Pengkalan Chepa against two thin C Coy platoons and assaulted the airfield. **Key ordered the withdrawal at 1900** (pp. 351–352).
- **9 Dec.** The new line was reached at 0200. It was attacked at dawn, and the Japanese had infiltrated so far that another withdrawal was ordered at **0830** (p. 354). The Bn HQ party,
  about 40, fought at the 3rd milestone and Kisna Dua and broke out by a bayonet charge (pp. 354–355). Cumming's mixed party was never told to withdraw. It fought at Kubang Krian, then
  slipped through the enemy disguised (pp. 355–356).
- **10–17 Dec, Kelantan withdrawal.** Strength was **140 on 10 Dec and about 700 on 12 Dec** (p. 356). The brigade held Machang (a dawn attack on 13 Dec was beaten off) and
  Pasir Gajah (a dawn attack on 16 Dec was beaten off, with about 12 killed). The battalion was brigade rearguard throughout, and the brigade entrained at Kuala Krai on 18 Dec (pp. 356–358).
- **24 Dec – 4 Jan, Kuantan.** A Coy went to the Garhwalis across the river (p. 360). On the night of 29/30 Dec the Japanese came down from the north. A Coy fought at Bukit Tinggi on the 30th and found
  its wounded and followers massacred at a road block (p. 362). At dawn on the 31st it was cut off in the town. It was shot up crossing the river-mouth log boom, and **27 men survived**
  (pp. 362–363). On **3 Jan**, as the brigade began its withdrawal, two Japanese dusk assaults, the second about a battalion, broke into the Bde HQ camp perimeter
  that the battalion was in the act of shortening. Bn HQ, about 40, held round the signal exchange (42 Japanese dead counted, p. 367). Cumming won the VC (pp. 368–369). The
  withdrawal columns then ran into an **ambush at a defile 4 miles down the Gambang road** at 2300 on 3 Jan and again in the early hours of 4 Jan. D Coy had been ordered off that defile shortly before (pp. 370–372).
  The battalion came out **220 all ranks** (p. 372).
- **5–22 Jan.** The battalion was at The Gap, then Segamat. On **21 Jan at 1630** D Coy's cutting ambush N of Labis worked (p. 375), but the brigade withdrew overnight, and D Coy, 105 all ranks,
  arrived at the rendezvous to find it already in Japanese hands. That was half the battalion (pp. 375–376).
- **22–26 Jan.** The battalion held at Kluang and Paloh, where on 24 Jan an advance down the railway was stopped by artillery (p. 377). It took up a covering position N of Layang-Layang on the 26th, and the Japanese bypassed it (p. 377).
- **27 Jan – 1 Feb.** The brigade made its jungle march at under 1/4 mph. The battalion fell to **about 60 by 31 Jan and under 12 by 1 Feb**, mostly through straggling. The brigade capitulated
  on the afternoon of 1 Feb, and six officers swam and boated to the island (pp. 377–381).
- **Singapore.** The battalion had 130 details plus 400 reinforcements and was amalgamated with 5/11 Sikhs (p. 382). It fought under Massy Force and then Tom Force on Bukit Timah Rd on
  11–13 Feb. Two tanks probing on the 12th withdrew when fired on, and friendly artillery hit the forward companies on both the 12th and the 13th (pp. 383–384).

## (b) Findings relevant to modelling

1. **Infantry without tanks held each position for about a day before it was infiltrated or turned.** Kota Bharu had no Japanese tanks or field guns ashore
   (p. 358 n.). The beaches and lagoon held from about 0100 to 1900 on 8 Dec (18 h), the covering line about 2.5 h after the dawn attack (0600–0830, 9 Dec), and Machang and Pasir Gajah each
   beat off a dawn attack and left on orders. Kuantan town lasted about 30 h (29/30 Dec to midday 31 Dec), and the airfield perimeter 2 days before an
   ordered withdrawal. In every case the enemy came round the flank or through the rear rather than breaking in frontally.
2. **The cut-off came on the withdrawal route, not in the position.** At Kuantan the Japanese laid a road block behind the forward companies on 30 Dec (p. 362) and a
   mined ambush at the Victory Camp junction on 3 Jan (p. 366), then ambushed the defile 4 miles back (p. 371). **A Coy, B Coy, Bn HQ and C Coy HQ
   were all destroyed after leaving their positions**, mostly at night on the road (p. 372). Labis did the same to D Coy without a fight (p. 376). Suggested rule:
   a unit withdrawing at night along a single road through jungle, after an infiltrating enemy has been in contact, risks an ambush per road segment.
3. **Dispersal is largely temporary when the enemy does not pursue.** The battalion fell to **140 on 10 Dec and recovered to about 700 by 12 Dec** (p. 356), so about 80%
   were stragglers who came back within 48 h. When the retreat kept moving, almost no one came back: after Kuantan only Mehr Khan's 40 rejoined, and the 20 from Endau
   took three weeks. This parallels 2/1 GR (`../2-1GR/README.md` finding 3).
4. **Exhaustion and straggling, not combat, destroyed the battalion on the jungle march.** It went from about 220 on 4 Jan to about 60 on 31 Jan and under 12 on 1 Feb, with D Coy, 105, lost at Labis in between. The only
   firefight cost about 20 men, at 1100 on 1 Feb (pp. 378–380). Pace in jungle was under 1/4 mph (p. 377).
5. **Small dusk assaults on a perimeter being thinned out.** On 3 Jan the attack hit as the Garhwalis and gunners left and while 2/12 was shortening its perimeter
   (pp. 365–367). The enemy aimed to cause chaos and reach the airfield, not to destroy the posts (p. 367), so the parties that stood
   (B Coy as an island, Bn HQ at the signal exchange) survived the assault and were lost later on the road.
6. **Prepared ambushes worked** (Labis, 21 Jan; the carrier ambush in Kelantan), but **failed demolitions are routine**: the Labis culvert did not fire (p. 375), as at
   Asun (2/1 GR). Friendly artillery fell on the battalion twice in two days on Singapore Island (p. 384).

## (c) Conflicts with stands.csv and other sources

- **S01 Kota Bharu.** Condon dates the landing to "about 1 a.m." (p. 348), close to the stand's 00:25 and to JACAR's beaching at 00:30–00:50 Malaya. Key's withdrawal
  order came at **1900**, to a line through the KB pontoon bridge (p. 352). The stand's outcome note has the order at midnight, after the airfield was abandoned at about 20:00. Condon has the RAF
  leaving the airfield "early in the afternoon" (p. 350), while the stand has demolitions from about 16:00.
- **S02.** The dawn attack came on 9 Dec, with the further withdrawal at 0830 (p. 354). That fits JACAR's town entry at 12:30 Malaya (`../../jacar/kotabharu/`).
- **S19 Kuantan airfield.** Kirby (via stands.csv and `units/strength_timeline.csv`, 2/12 FF = 40 on 3 Jan) has "Cumming and 40 men fought their way back". In Condon,
  Cumming was evacuated wounded in his carrier, and the **40 are Sub Mehr Khan's party**, which rejoined at Maran on 5 Jan. The battalion's total after Kuantan was **220** (pp. 369–373),
  counting D Coy (not engaged) and B Echelon. stands.csv `cut_off_men` "~400 est" is plausible: A Coy had been lost before this stand, and the rest that was cut off was B Coy, Bn HQ,
  most of C Coy and HQ Coy. Condon has the decision to abandon the airfield on the **morning of 3 Jan** (p. 364), against "abandonment ordered 2 Jan". The assault began at about **1900** (p. 365),
  not 2000, and the ambushes ran to about 2300 on 3 Jan and the early hours of 4 Jan.
- **S18.** Condon's start (night of 29/30 Dec, across the Balok and Nior) and the loss of two companies (A Coy 2/12 and a Garhwali company) agree with Kirby's "2 coys cut off".
- **S32 Layang Layang.** The capitulation came in the late afternoon of 1 Feb (p. 380), against the stand's `end` of 12:00.
- **S40.** The composite 5/11 Sikh–2/12 FF battalion was in Massy Force and then Tom Force (pp. 383–384), but it is missing from the stand's `def_units`.
- Condon cites a "400 casualties" figure for the Gemas ambush (p. 374) from secondary sources; we did not use it.

Proposed stand edits are in `../STANDS_NOTES.md`.
