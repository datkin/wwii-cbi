# 2/4th Australian Machine Gun Battalion, war diary, Dec 1941 – Feb 1942 (AWM52 8/5/4/8)

Source: AWM2020.71.8901, 47 pp, `cache/uploads/awm52/2-4MGBn/AWM2020.71.8901.pdf` (git-ignored, 169 MB), from
<https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/AWM2020.71.8901/bundled/AWM2020.71.8901.pdf> (item page
<https://www.awm.gov.au/collection/C2758491>). High-resolution colour scan with a small page box. The text pages were rendered with
`pdftoppm -scale-to 2400 -jpeg`, converted to greyscale, autocontrasted, gamma 1.5, and read as two overlapping halves (date/time/action
and remarks). Page numbers below are PDF pages; citation form `awm52-2-4mg:pNN`. Times are Malayan (GMT+7:30). Japanese sources in this
repo use Tokyo time, which is Malaya + 1:30.

Unit id in `units/units.csv`: **C_2_4MG** (exists). The reinforcements went to **C_ASRB** (Australian Special Reserve Bn, Maj Saggers).

## Files

| File | Content |
|---|---|
| `page_map.csv` | all 47 pages: kind, date range, note with legibility |
| `transcript.md` | the whole diary verbatim (22 text pages, pp.4–46 even), in the diary's Date / Time / Action / Remarks layout, with "### p.N" per page |
| `events.csv` | 55 rows: voyage, arrival, company roles, platoon deployments, landings, withdrawals, gun losses, casualties, cease fire |
| `engagements.csv` | 12 rows: MG actions by company and platoon (header of `../2-4ATkRegt/engagements.csv`; `battery` = company, `troop` = platoon, `gun_type` 'Vickers MG', `guns` = number of guns where known) |
| `strengths.csv` | 9 rows: strength on landing (863), reinforcements (144 embarked, 94 left at Fremantle), MG holdings by company, ammunition (40 belts per gun), ~400 on 12 Feb, 11 killed 15 wounded on 15 Feb. Same header as the other units; the 2-pdr/75 mm columns are empty and MG counts are in `notes` |
| `itinerary.csv` | 28 rows (2/30 style): company and platoon positions with 6-figure references, 24 Jan – 13 Feb |
| `STANDS_NOTES.md` | proposed changes to `analysis/stands/stands.csv` and rows for `units/strength_manual.csv` (not applied) |

## What the file contains

- **pp.1–3**: file cover, an AWM conservation note (1996), the AWM title sheet.
- **pp.4–46 (even pages), the diary**: a single typescript on the backs of Naval Message pads (S.1320c), 22 sheets numbered "1"–"19" plus
  unnumbered continuation sheets, with manuscript corrections and additions. The odd pages from p.5 are the blank pad versos.
  - p.4: heading. "The whole of the Unit's Records were destroyed by enemy shellfire and this Diary is compiled from personal diaries and
    from memory. Dates and events cannot be regarded as being absolutely correct." Signed in ink "WX 3435 Major C. E. Green 2/c 2/4 MG Bn"
    (again on p.46).
  - pp.4–6: **Darwin**, 1–31 Dec (beach MG posts under 23 Aust Inf Bde; embarked 30 Dec).
  - pp.8–10: **voyage** 2–23 Jan (Port Moresby, Aquitania, Sydney, Fremantle, Sunda Strait transhipment).
  - pp.10–22: **Singapore before the landing**, 24 Jan – 8 Feb, by company.
  - pp.22–46: **the fighting**, 8–15 Feb, by company and platoon.
- There are no appendices, returns, orders or sketch maps.

**Contemporary or reconstruction?** A reconstruction, by the unit's own statement (p.4). It was compiled by or for the 2 i/c, Maj C.E. Green,
who commanded from 13 Feb. The stationery (naval message pads, like the 2/30 and 2/4 A-Tk fair copies) and the absence of any entry after
15 Feb point to compilation at Changi in 1942. Its clock times are recollected or taken from personal diaries. The company sections are
internally consistent (e.g. 13/15 Pls open fire 2015/2100, "in action for about five hours", withdraw 0100/0115), but they are not log entries.

**Legibility.** Clean typescript, about 99% read with confidence despite heavy creasing; the manuscript corrections and the two long
manuscript notes (p.40 margin, p.42 remarks) are legible. Doubtful readings are marked `[?]`: **3** (the first digit of the Port Moresby
date, "Sakunyit", "Cpl Tuffin"), plus "Nui Sooi" and "2/1 Ind Bn" kept as typed with [sic]. `[illeg]`: **5** short struck-out or
overtyped fragments (a struck place name on p.12, two struck map refs on pp.14 and 32, one overtyped digit, the end of a remarks line on
p.22). No text is lost to the torn edge of p.46.

## (a) Day-by-day summary

- **1–31 Dec, Darwin.** Camp construction and beach recce under 23 Aust Inf Bde: C Coy Howard Rvr – Mickett Ck, A Coy to Dripstone Caves, D Coy to
  Ludmiller Ck; B Coy guarding Adelaide River. Six "Singapore pattern" MG posts built by contract from 7 Dec. A and C Coys to battle stations 12 Dec,
  D Coy 14 Dec. Relieved by 43 Bn and 27 Bn A.M.F. 26 Dec; embarked on Marella and Westralia 30 Dec, sailed 31 Dec (pp.4–6).
- **2–23 Jan, voyage.** Port Moresby: transhipped to HMT Aquitania; a quarter of the unit's equipment and stores (and officers' baggage) stayed on the
  Marella (p.8). Sydney 8–10 Jan (Pte Haldane drowned). **Fremantle 15–16 Jan: about 600 men went AWL; 94 were left behind when the ship sailed at 1100;
  144 all ranks of the 2nd–4th Reinforcements embarked** (p.8). Sunda Strait 20–21 Jan: transhipped to Van Swoll and Van der Linj; convoy of 6
  transports sailed 1100 21 Jan (pp.8–10).
- **24 Jan.** Tied up at Singapore 0900; rail to Woodlands, march to Naval Base Camp. Manuscript: **"Strength 863 All Ranks"** (p.10).
- **27–31 Jan.** Company roles: **A Coy (Saggers) Div Reserve; B Coy (Bunning) 27 Aus Bde; C Coy (Cameron) 44 Ind Bde; D Coy (Gough) 22 Aus Bde**;
  HQ Coy (McEwin). The reinforcements stayed with the unit on Div's instructions and did "intensive MG tng" (p.12). B Coy plus 4 Pl gave the fire plan
  for the Causeway bridgehead (30 Jan); the Argylls marched over 0745 and the Causeway was blown 0800 31 Jan (pp.14–16). Bn HQ at 707172.
- **1–7 Feb, dispositions.** B Coy: 7 Pl under 2/29 (Yew Tee), 8 Pl at 746272 firing W across the Kranji mouth with Mk VIII ammunition, later in the
  2/30 area firing across the 2/26 front; 9 Pl under 2/30 (counter-penetration along the railway). C Coy (SW coast, 44 Bde): 10 Pl Tuas – Hill 40
  (6 guns), 11 Pl Tanjong Terratip (cut off at high tide), 12 Pl Damar Darat (6 guns); 4 extra MGs issued 3 Feb. D Coy: 13 Pl with 2/20 (678278),
  14 Pl with 2/19 (638198), 15 Pl with 2/18 (634239), **16 Pl formed 4 Feb from drivers and "high numbers" with 4 guns borrowed from 2/20**, with 2/19
  (618202). 8 men lent to 26 Bty 4 A/Tk Regt for the 75 mm beach guns. **40 belts per gun** on 7 Feb (pp.16–22).
- **8 Feb.** Maj Saggers appointed to command a composite battalion that included the battalion's reinforcements (the Special Reserve Bn). Barrage
  on D Coy's front lifted **2000 (15 Pl, 2/18 sector) and 2100 (13 Pl, 2/20 sector)**; **15 Pl opened fire 2015, 13 Pl 2100** on boats and barges (p.22).
  C Coy (44 Bde) heard of the landing at 2200; Bn HQ at **0130 on 9 Feb** (pp.22–24).
- **9 Feb.** 13 Pl withdrew 0100, **15 Pl surrounded 0115 and fought its way out**; the two had been "in action for about five hours", with heavy casualties,
  and all communications broke down at the landing (p.28). 14 Pl lost contact with 2/19 and joined C Coy. A Coy (4, 5, 6 Pls) at Bulim, the NE corner of
  Tengah aerodrome and the X-rds 673206 from about 0500 (Cpl Tuffin[?] killed); 5 and 6 Pls back 800 yds E of Bulim at 1500. 7 Pl (with 2/29) engaged
  at the rd fork 678192 at 1000 (3 casualties). HQ Coy formed four rifle platoons, put under Maj Robertson 2/20 at 1730. **Kranji: landings 2130 at S.
  Mandai, S. Mandai Kechil and S of the Kranji swamp; 8 Pl fired from 2200 for 3 hours, 9 Pl held its fire** (p.24). C Coy withdrew with 44 Bde to the
  anti-tank ditch line by 2330; 12 Pl crossed the S. Jurong by launch and canoe (p.26).
- **10 Feb.** 4 Pl left Bulim 0545. OC B Coy took 27 Bde's hold-then-withdraw order to 2/26 at 0130; delivered 0230. 2/30 to the pipeline 0400 with 8 and
  9 Pls. **C Coy, behind 6/14 Punjab, re-formed as infantry at 1300 and sent its MGs back; 12 Pl with 7/8 Punjab on the line 729142 met heavy fire at 1300,
  the Indians retreated 1320, enemy across the river 1350; ordered to Pasir Panjang, 6–8 miles with no transport, it destroyed its guns** (pp.30–32).
  C Coy joined 2/18 at Reformatory Rd 1730. Remnants gathered at Dunearn Rd and Holland Hill.
- **11 Feb.** C Coy merged into 2/18 at Reformatory Rd, held until 1600. **Mandai Rd (S53): 8 Pl covered D Coy 2/30's withdrawal, was surrounded and fought
  out (6 casualties); 9 Pl left 2 guns with 135 Fd Regt** (p.34). Bn group to Mt Echo, then to the Ulu Pandan – Holland Rd junction (1700). 5 and 6 Pls, held at
  the GBD by an officer who would not release them, were freed by a Div order. Own artillery shortened its barrage on the battalion at night (p.36).
- **12 Feb.** B Coy re-armed with 6 MMGs from 2/26 B Echelon. **About 1800: Bn HQ, HQ, A, C and D Coys "approx 400 all ranks"** in the 22 Bde perimeter (p.40).
  Attack from 1900: part of C Coy pushed back, **Lt-Col Anketell shot**, HQ driven off and a counter-attack failed (McEwin, Royce, Curnow killed or wounded);
  a patrol to 2/18 lost Lt Boyle wounded and 4 killed. Withdrawal ordered 2200; RAP with 40–50 casualties evacuated; last elements away 2330 (pp.40–42).
- **13–15 Feb.** Maj Green in command 0100 13 Feb. Buona Vista Rd perimeter (BHQ 785112) with 2/18. 8 and 9 Pls with 2/30 at Ang Mo Kio, then
  Thomson Rd and the Botanic Gardens. 14 Feb: left flank "in the air", perimeter re-formed; a 7 Pl carrier hit by a light tank on the West Coast Rd.
  **15 Feb, 1700: bombardment, 11 killed and 15 wounded. Cease fire 2030** (pp.42–46).

## (b) Cross-checks

**The landing of 8/9 Feb, from the MG posts.** The diary has the barrage lifting at 2000 (15 Pl, 2/18 sector) and 2100 (13 Pl, 2/20 sector), with
fire opened at 2015 and 2100 (p.22). In Tokyo time that is 2145 and 2230. JACAR (`sources/jacar/singapore_summary/`) has the crossing at 24:00 Tokyo (22:30
Malaya) and 18 Div ashore at 22:40 Malaya. The 2/19 C.2118 first wrote 22:30 for the crossing and then corrected it to 20:30 (S34 `alt_ja`); 2/18 has 14 Pl
attacked about 22:30; 2/20 has definite reports of landings at 2200. The MG diary therefore sides with the 2/19's corrected 20:30, about 2 h before
JACAR. Its internal arithmetic agrees with itself: "in action for about five hours" before withdrawing at 0100 and 0115 needs a start of about 2000–2100.
But the whole diary is from memory, and the corrected 2/19 time was also written in later. Read it as a second Australian source for an early (pre-22:30)
start, not as proof. The first boats may have been feints or reconnaissance; JACAR's "simultaneous landing" was planned for 24:30 Tokyo (23:00 Malaya).

**Kranji, 9/10 Feb.** The MG diary has the attack on the 27 Bde areas at 2130, with landings at S. Mandai, S. Mandai Kechil and S of the Kranji swamp, and 8
Pl firing from 2200 for 3 hours (p.24). The other sources: JACAR Guards landing 20:15 Malaya (21:45 Tokyo); 2/26 log 2000 at Kranji pier; 2/30 2100; HQ 27 Bde
2130 at the Causeway and 2200 at the S. Mandai. The MG time matches HQ 27 Bde and is 1¼ h after JACAR. The MG platoons were behind the forward companies (8 Pl
in the 2/30 area firing across the 2/26 front) and opened fire late, which fits.

**Dispositions against the other diaries.** They agree. 2/18: three sections of 2 guns of 2/4 MG at Hill 105, Tg Murai and 657263 (= 15 Pl, with six guns).
2/19: "A Coy & 1 Pl 2/4 M.G. Bn" at Choa Chu Kang village (= 14 or 16 Pl). 2/30: two platoons under command 31 Jan, one (Lt Lee) on the water front E of the
Causeway, one moved to the 2/30 C Coy area on 6 Feb to fire across the 2/26 front (= 9 and 8 Pls). HQ 27 Bde: B Coy under 27 Bde, "one Pl under comd each fwd Bn".
2/29: "Pl of 2/4 MG Coy covering the rd junc on north" at Tengah at 0715 9 Feb (= A Coy's 6 Pl at 673206, or 7 Pl). S34 `def_men_basis` has only
"1 pl 2/4 MG" with 22 Bde (from 2/20); the MG diary puts **all of D Coy, four platoons (16-18 guns), in the 22 Bde sector**.

**Strength (units/strength_timeline.csv, C_2_4MG).** The timeline has 942 on 24 Jan (wig13:206) and 400 on 12 Feb (wig16:718). The diary has **863 all ranks** on
landing (manuscript, p.10) and confirms **about 400** (HQ, A, C and D Coys, without B Coy) on 12 Feb (p.40). The gap between 863 and 942 is close to the **94 men left
at Fremantle** (p.8). Wigmore's figure may be the embarkation strength.

**The untrained reinforcements.** 144 all ranks of the 2nd–4th Reinforcements joined at Fremantle on 16 Jan (p.8). On Div's instructions they stayed with the
battalion instead of going to the GBD, and did "intensive MG tng" (p.12, 27 Jan; again 28 Jan – 7 Feb). On 8 Feb Saggers was given the composite battalion
"which included Bn Reinf personnel", and at 0400 9 Feb the reinforcements were ordered out to join it (pp.22, 24). They fought with **C_ASRB** at Tengah/Bulim,
not with the MG companies. The diary gives no number of untrained men in the MG companies themselves. 16 Pl was made up on 4 Feb from drivers and "high numbers".

**Guns.** The establishment is not stated. Platoons had 4 guns, or 6 where extra guns were issued (C Coy 10 and 12 Pls; 2/18's three sections). Losses given: 12 Pl
destroyed its guns (6) on 10 Feb; 9 Pl left 2 with 135 Fd Regt on 11 Feb. C Coy's guns were sent back by truck on 10 Feb, and 8 MGs were gathered at Mt Echo
on 11/12 Feb. B Coy needed 6 MMGs from 2/26 on 12 Feb. D Coy's beach guns (13 and 15 Pls) and 8 Pl's guns are not accounted for.

**Men lost, by company (where given).** A Coy: Cpl Tuffin[?] killed 9 Feb; 1 casualty 8 Feb. B Coy: 1 from shellfire 8 Feb, 7 Pl 3 (9 Feb), 8 Pl 6 (11 Feb).
C Coy: driver Kuhlmann wounded (10 Feb). D Coy: Lt Wankey wounded; "heavy casualties" in 13 and 15 Pls (8/9 Feb). HQ Coy: 3 (bombing 10 Feb); McEwin, Royce
and Curnow killed or wounded and Anketell wounded (12 Feb). Patrol: Boyle wounded, 4 killed (12 Feb). RAP: 40–50 casualties on the evening of 12 Feb. Bn:
11 killed and 15 wounded at 1700 on 15 Feb. There is no unit total. 863 on landing, less the reinforcements and B Coy, against about 400 on 12 Feb, implies
heavy losses, mostly in D Coy and HQ Coy, but the diary does not give the arithmetic.

**JACAR, Jurong Line (S37).** 12 Pl's 1300–1350 sequence on the 7/8 Punjab front, and C Coy's report at 1300 of the forward Indian companies retiring, put a real attack on
44 Bde at about 1300. This agrees with Kirby's 13:30 attack on 6/1 Punjab and with JACAR's 18 Div pressure from 11:30 Malaya.

## (c) Machine-gun employment (calibration facts)

| Fact | Value | Page |
|---|---|---|
| Ammunition held at the guns on 7 Feb | 40 belts per gun (10,000 rds at 250 per belt) | 22 |
| Long-range task | 8 Pl, Mk VIII ammunition, fire W across the Kranji mouth | 18 |
| Sustained fire at the landings | 13 and 15 Pls about 5 h (2015/2100 – 0100/0115); 8 Pl 3 h (2200 – ~0100) | 22, 24, 28 |
| Bridgehead fire plan | fire on the outer flanks, then harassing fire 300–400 yds out from each flank (Causeway, 30 Jan) | 14 |
| Guns lost for lack of transport | 12 Pl destroyed its guns (6-8 mi march, no tpt); 9 Pl left 2 guns | 32, 34 |
| Platoon transport | 1 x 20-cwt truck per platoon (C Coy, 9 Feb) | 26 |
| Re-roling | C Coy fought as infantry from 1300 10 Feb; 8 Pl fought as infantry on 12 Feb (no fields of fire); HQ Coy as 4 rifle pls 9 Feb | 30, 38, 28 |
| Dispersion | 15 platoons spread over 4 brigades (22, 27 Aus; 44 Ind; Div reserve) and 6 battalions | 12–20 |

## Open points

- The date of the Port Moresby transhipment: the first digit is obscured (2 or 3 Jan).
- 16 Pl (Sgt Arbery, with 2/19 at 618202) does not appear after 4 Feb. 14 Pl's later history is given, 16 Pl's is not.
- 863 (diary) against 942 (Wigmore) on 24 Jan: check whether Wigmore counts the 94 left at Fremantle.
- The battalion's losses are not totalled. The AWM roll of honour or a unit history would give a nominal count.
- "6 guns of No 10 Pl" (p.20) and "6 guns under Lt Wedge 12 Pl": 4 per platoon plus the 2 extra issued on 3 Feb. 11 Pl's count is not stated.
- Lt Col Anketell's fate after being evacuated to the RAP (12 Feb) is not given in the diary.
