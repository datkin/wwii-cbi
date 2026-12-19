# Proposed changes to `analysis/stands/stands.csv` from the 2/4 MG Bn war diary (AWM52 8/5/4/8)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.10); see `analysis/stands/CHANGELOG_awm52_2-4mg.md` for every change, the options chosen and
the proposals not applied (the Buona Vista Rd stand was declined; the S41 outcome question is open). The text below is the proposal as written.

Citations use `awm52-2-4mg:pNN` (PDF page numbers of AWM2020.71.8901; see `README.md` and `transcript.md`). Times are Malayan local
time. Each item says **field: current → proposed**, followed by the evidence. Priority: **A** = a fix to a number, time or unit list backed by
the unit's own account; **B** = adding a note; **C** = a new stand candidate.

**Caveat for every item:** the diary is a reconstruction. Its heading says it was "compiled from personal diaries and from memory" after all
records were destroyed, and "Dates and events cannot be regarded as being absolutely correct" (awm52-2-4mg:p4). It was signed by Maj C.E. Green
(2 i/c, in command from 13 Feb), probably at Changi in 1942. Its times are recollected.

Unit ids used: C_2_4MG, C_ASRB, C_22AUSBDE, C_27AUSBDE, C_44BDE, C_7_8PJB, C_6_1PJB, C_6_14PJB, C_2_18AIF, C_2_19AIF, C_2_20AIF,
C_2_26AIF, C_2_29AIF, C_2_30AIF, C_135FD, C_2GORDON, C_5BEDS, C_MALAYREGT, C_4ATKAUS: all exist in `units/units.csv`. **None missing.**
(The "Sikh Inf" platoon on Tanjong Terratip, p.20, has no clear unit and is not proposed.)

## S34 Sarimbun / NW beaches (22 Aus Bde)

**A**
- `def_men_basis`: "... 1 pl 2/4 MG and 1 coy Dalforce ..." → add "**2/4 MG Bn diary: the whole of D Coy (Maj Gough) under 22 Bde: 13 Pl with 2/20
  (678278), 14 Pl (Lt Tomkins, 638198) and 16 Pl (Sgt Arbery, 618202; formed 4 Feb from drivers and 'high numbers' with 4 guns lent by 2/20) with 2/19,
  15 Pl with 2/18 (634239); 4 pls, 16-18 Vickers**" (awm52-2-4mg:p16; awm52-2-4mg:p18; awm52-2-4mg:p20). This agrees with 2/18's three sections of 2 guns of
  2/4 MG (awm52-2-18, already cited in S34) and with 2/19's "1 Pl 2/4 M.G. Bn" with A Coy.
- `alt_ja`: add "**time: 2/4 MG diary (from memory): barrage lifted 2000 in 15 Pl area (2/18 sector) and 2100 in 13 Pl area (2/20 sector); 15 Pl opened fire
  on the boats 2015, 13 Pl 2100 (Tokyo 21:45, 22:30); both pls 'in action for about five hours', 13 Pl withdrew 0100, 15 Pl surrounded and fought out 0115
  (awm52-2-4mg:p22; awm52-2-4mg:p28)** vs J crossing 22:30 Malaya (jacar:C14110761400@0953)". This is a second Australian source for a start before 22:30, next to
  2/19's corrected 20:30. Keep `start` at 22:30: both Australian times were written after the event.
- `outcome_note`: add "**2/4 MG 13 and 15 Pls fired on the landing craft about 5 h; 'heavy casualties suffered, all comm broke down when landing comm[enced]';
  2/18 and 2/20 retired and the pls were left without support** (awm52-2-4mg:p28)". This supports the current "MGs took heavy toll of first flight".

**B**
- `def_state`: add "**first news of the landing reached D Coy HQ by a wounded pl commander (Lt Wankey) on his way to hospital; 2/4 MG Bn HQ (Div reserve) was told at
  0130 9 Feb; OC B Coy (27 Bde) knew nothing of the 22 Bde landing until the morning of 9 Feb** (awm52-2-4mg:p22; awm52-2-4mg:p24; awm52-2-4mg:p28)". This is
  communications-failure evidence for R-C2-1.
- `c_losses`: add "2/4 MG D Coy: 'heavy casualties' in 13 and 15 Pls, Lt Wankey seriously wounded; guns not accounted for (awm52-2-4mg:p22; awm52-2-4mg:p28)".

## S35 Tengah airfield – Bulim

**A**
- `def_units`: add **C_2_4MG**. A Coy 2/4 MG (Capt Thomas): **4 Pl + 1 sec 5 Pl at Bulim village 690191, 5 Pl (less 1 sec) at the NE corner of Tengah aerodrome,
  6 Pl at the X-rds 673206, from about 0500-0600 9 Feb**; 5 and 6 Pls back astride the Choa Chu Kang Rd 800 yds E of Bulim at 1500; 4 Pl left in position
  (awm52-2-4mg:p24). **7 Pl (B Coy) with 2/29 at the rd fork 678192 from first light, engaged the enemy 1000, 3 casualties**, then back to 706196
  (awm52-2-4mg:p24). The 2/29 diary's "Pl of 2/4 MG Coy covering the rd junc on north" (awm52-2-29:p139) is one of these.
- `end` 1942-02-10T05:35: **corroborated.** "4 Pl withdrawn from posn" at 0545 10 Feb (awm52-2-4mg:p28). No change.
- `def_men_basis`: add "**C_ASRB (Maj Saggers, OC A Coy 2/4 MG) was the 2/4 MG Bn's reinforcements and others, put under Saggers 8 Feb and ordered out 0400 9 Feb
  (awm52-2-4mg:p22; awm52-2-4mg:p24); the 2/4 MG reinforcements were 144 all ranks of the 2nd-4th Reinforcements embarked at Fremantle 16 Jan, kept with the unit
  on Div orders for MG training (awm52-2-4mg:p8; awm52-2-4mg:p12)**".

**B**
- `c_losses`: add "2/4 MG: Cpl Tuffin[?] killed in the shelling and bombing of the aerodrome; 7 Pl 3 casualties (awm52-2-4mg:p24)".

## S36 Kranji – Causeway sector (27 Aus Bde)

**A**
- `def_men_basis`: add "**2/4 MG B Coy (Capt Bunning, Bde MG Offr): 7 Pl under 2/29 (Yew Tee, to 22 Bde 9 Feb), 8 Pl sited 2 Feb at 746272 to fire W across the
  Kranji mouth with Mk VIII ammunition, then moved to the 2/30 area to fire across the 2/26 front (4-6 Feb), 9 Pl under 2/30 with counter-penetration posns
  along the railway** (awm52-2-4mg:p18; awm52-2-4mg:p20)". This matches 2/30's two pls and 2/26's one pl (both already cited).
- `notes`: add "**2/4 MG: enemy attack on the Bde areas 2130, landings at S. Mandai, S. Mandai Kechil and S of the Kranji swamp; 8 Pl opened fire 2200 and kept
  firing 3 h; 9 Pl ordered to hold fire; shelling of the 8/9 Pl areas ceased 2000** (awm52-2-4mg:p24)".
- `alt_ja`: add "start: 2/4 MG diary (from memory) attack 2130 (awm52-2-4mg:p24), matching HQ 27 Bde 21:30-22:00, vs J landing 20:15 Malaya
  (jacar:C14110761400@0954)". Keep `start` 21:00.

**B**
- `outcome_note` or `notes`: add "**27 Bde's order to 2/26 to hold as long as possible and then withdraw to the pipeline was carried forward by OC B Coy 2/4 MG at
  0130 and delivered 0230 10 Feb, with the enemy already penetrating the 2/26 left and down the S. Mandai** (awm52-2-4mg:p28)". This is R-C2-1 evidence: a 1-h
  order transit by liaison officer.

## S37 Jurong Line

**A**
- `def_units`: add **C_2_4MG**. C Coy 2/4 MG (Capt Cameron, Bde MG Offr 44 Bde; 10, 11, 12 Pls) withdrew with 44 Bde to the anti-tank-ditch line by 2330 9 Feb
  (awm52-2-4mg:p26). A Coy 5 and 6 Pls were sent to contact 2/18, 2/19 and 2/20 at Reformatory Rd/track 762135 and 759133 (awm52-2-4mg:p28). HQ Coy's four
  rifle platoons were under Maj Robertson 2/20 W of the ditch (awm52-2-4mg:p28).
- `outcome_note`: add "**2/4 MG 12 Pl (Lt Wedge) with 7/8 Punjab: line on cleared ground 729142 from 1300 under heavy fire; the forward Indian elements fired on and
  retreated 1320; 'enemy had crossed river and consolidated' 1350; Div order to withdraw to Pasir Panjang; C Coy behind 6/14 Punjab: forward coys of the Indian bn
  retiring at 1300, C Coy re-formed as infantry and sent its MGs back** (awm52-2-4mg:p30; awm52-2-4mg:p32)". This puts a real attack on 44 Bde at about 1300,
  consistent with Kirby's 13:30 attack on 6/1 Punjab and with J 18 Div from 11:30 (already in `alt_ja`).
- `c_losses`: add "**2/4 MG 12 Pl destroyed its guns (6) for lack of transport for a 6-8 mi march** (awm52-2-4mg:p32; 6 guns from the 3 Feb dispositions,
  awm52-2-4mg:p20)".

## S38 Bukit Panjang – Bukit Timah road

**No change.** 7 Pl 2/4 MG went back to its position at 706196 at dusk 10 Feb and at dawn lost contact with 2/29; it went back to the GBD (awm52-2-4mg:p30). It
was not in the 19:15-24:00 fight. The diary records nothing else on this road.

## S41 Holland Road arc (22 Aus Bde)

**A**
- `def_men_basis`: add "**2/4 MG Bn (Bn HQ, HQ, A, C, D Coys) 'less casualties approx 400 all ranks' within the 22 Bde perimeter at ~1800 12 Feb: BHQ 768127,
  D Coy 765130, AA/Sig pls 764132, C Coy 760132/762129, A Coy fwd to 764126 at 1900; B Coy was with 27 Bde** (awm52-2-4mg:p40)". This corroborates wig16:718's 400
  and fills the "2/4 MG" term of the 1,100.
- `c_losses`: add "**2/4 MG, evening 12 Feb: CO Lt-Col Anketell shot and evacuated; Capt McEwin, Lts Royce and Curnow killed or wounded; patrol to 2/18 (Lt Boyle)
  wounded + 4 killed; RAP held 40-50 casualties at 2200; night 11/12 own artillery barrage 'shortened and caused many casualties among our own men'**
  (awm52-2-4mg:p40; awm52-2-4mg:p42; awm52-2-4mg:p36)". The friendly-fire item matches 2/20's note for the same night (already in `c_losses`).
- `outcome_note`: add "**2/4 MG front 12 Feb: considerable action from 1900; part of C Coy pushed back; Bn HQ attacked and driven off, counter-attack failed; a
  feature believed held by 2/18 was in J hands; by 2200 the 2/4 MG position was 'almost completely surrounded'; withdrawal to rd fork 786116, no covering force
  possible, last elements left 768128 at 2330** (awm52-2-4mg:p40; awm52-2-4mg:p42)".
- `end` 1942-02-12T23:00: keep. The 2/4 MG's last party left at 2330 (awm52-2-4mg:p42), which is within the rounding. Note it.

**B**
- `j_losses`: add "1830 12 Feb a truck manned by 3 Japanese on the Ulu Pandan Rd destroyed by a Bde HQ carrier (awm52-2-4mg:p40)".
- `def_state`: add "C Coy 2/4 MG merged into 2/18 Bn at Reformatory Rd 11 Feb and held until 1600 (awm52-2-4mg:p36); a man claiming to be an artillery officer
  ordered a 2/4 MG pl to cease fire on 'Indians' who were Japanese, under threat of artillery fire; the order was ignored (awm52-2-4mg:p40)".

## S45 Adam Rd – Sime Rd – Thomson Rd perimeter (18 Div)

**B** (notes only; the AIF perimeter is outside this stand)
- `notes`: add "AIF/22 Bde Buona Vista Rd perimeter (west of this stand): 2/4 MG on Buona Vista Rd 783113 from 0200 13 Feb, quiet 13th; 14 Feb left flank exposed by the
  overnight retirement of the Engineers, Indian Regt and Bedfords; 15 Feb 1700 artillery and mortar bombardment, 11 killed 15 wounded; cease fire 2030
  (awm52-2-4mg:p42; awm52-2-4mg:p44; awm52-2-4mg:p46)". The 20:30 agrees with this stand's `end`. 8 and 9 Pls of B Coy were with 2/30 on the Thomson Rd on 13 Feb
  (awm52-2-4mg:p42), near this stand; 2/30 is not in its `def_units`, so no unit change.

## S53 Mandai Rd – Woodlands Rd junction (2/30 Bn)

**A**
- `def_men_basis`: "D Coy ... with 1 pl 2/4 MG Bn and 1 sec mortars" → add "**2/4 MG diary: 8 Pl with D Coy 2/30 and 9 Pl with A Coy 2/30** (awm52-2-4mg:p30;
  awm52-2-4mg:p34)".
- `c_losses`: add "**2/4 MG 8 Pl, covering D Coy's withdrawal: guns put on a truck but the withdrawal came too late; surrounded and fought its way out; 6 casualties.
  9 Pl's truck came under heavy fire; 2 guns went on the RAP truck and 2 were left with 135 Fd Regt** (awm52-2-4mg:p34)". This agrees with 2/30's "MG truck abandoned"
  (awm52-2-30:p141). The 2/4 MG diary has the action at 1000-1200, against 2/30's 10:40-11:30.

## New stand candidate (C)

**S5x Buona Vista Rd perimeter (22 Aus Bde), 13-15 Feb.** All fields are offered. The 2/18 and 2/19 diaries (already transcribed) can fill
`def_men` and `c_losses` further.
- `name`: Buona Vista Rd perimeter (22 Aus Bde); `axis`: singapore; `place`: Buona Vista Rd – Ulu Pandan, W of Holland Rd and the railway (2/4 MG BHQ 785112-785115);
  `lat` 1.31; `lon` 103.79
- `start`: 1942-02-13T02:00 (2/4 MG moved into the area; awm52-2-4mg:p42); `end`: 1942-02-15T20:30 (cease fire; awm52-2-4mg:p46); `duration_h`: 66
- `def_units`: C_22AUSBDE;C_2_18AIF;C_2_4MG;C_2_19AIF;C_2_20AIF;C_2GORDON (A Coy Gordons to 787114 on 14 Feb; awm52-2-4mg:p44)
- `def_men_lo`/`hi`: 2/4 MG ~400 on 12 Feb (awm52-2-4mg:p40) + 2/18 (29/462 night 12/13, awm52-2-18:p35) + 2/19, 2/20 remnants; about 1,000-1,200 (estimate, to be coded by the applier)
- `prep`: hasty; `def_state`: exhausted; `att_units`: J_18DIV; `flank_threat`: infiltration (left flank exposed 14 Feb); `river_or_defile`: n; `night`: n
- `outcome`: **surrendered**; `outcome_note`: "quiet 13th; 14th large bodies seen along the Buona Vista ranges, enemy patrols down Buona Vista Rd engaged; 15th enemy on
  feature 80 engaged by fire, 1700 bombardment; position held to the cease fire 2030" (awm52-2-4mg:p42-46)
- `c_losses`: "2/4 MG: 11 killed, 15 wounded at 1700 15 Feb" (awm52-2-4mg:p46); `j_losses`: "claimed 'severe casualties' on feature 80, 15 Feb (claim)" (awm52-2-4mg:p46)
- `conf`: m. Like S45, it ends by capitulation and should be treated as censored in duration fits.

## Outcome questions (not to apply)

- **S41 `outcome` "held".** On the 2/4 MG front, at the western edge of the arc, the evening of 12 Feb was not a hold: HQ was driven off, a counter-attack failed and the
  position was "almost completely surrounded" by 2200 before the ordered withdrawal (awm52-2-4mg:p40-42). For the brigade arc as a whole "held, then withdrew by plan"
  can stand. The 2/4 MG sub-sector looks like "withdrew_ordered under pressure".

## Rows for `units/strength_manual.csv` (header: unit_id,date,src,action,men,kind,basis,conf,note,unit_raw)

```
C_2_4MG,1942-01-24,awm52-2-4mg:p10,add,863,reported,stated,m,"ms 'Strength 863 All Ranks' on landing at Singapore 24 Jan, incl. the 144 2nd-4th Reinforcements embarked at Fremantle (p8); 94 men left at Fremantle (p8); Wigmore 942 (wig13:206); diary compiled from memory",2/4 MG Bn
C_2_4MG,1942-02-12,awm52-2-4mg:p40,add,400,after_loss,approx,m,"Bn HQ, HQ, A, C and D Coys 'less casualties approx 400 all ranks' in the 22 Bde perimeter ~1800 12 Feb; excludes B Coy (with 27 Bde) and the reinforcements (to C_ASRB 8-9 Feb); corroborates wig16:718",2/4 MG Bn
```

## Rule-ledger evidence

- **R-C2-1 (orders and fire by line or runner):** at the landing "all comm broke down when landing comm[enced]" (p.28). D Coy HQ first heard of the landing from a wounded
  officer going to hospital (p.28). Bn HQ heard at 0130, 3½–5½ h after the MG pls opened fire (pp.22–24). OC B Coy did not know of the 22 Bde landing until the morning
  (p.24). 27 Bde's order to 2/26 took 1 h to deliver by hand (0130–0230; p.28). 11 Pl withdrew on an "erroneous order" and lost the company (p.30). An impostor or mistaken
  "artillery officer" ordered a cease fire (p.40). The 27 Bde withdrawal was ordered for 2030, delayed 24 h at 2100, then ordered at 2300 (p.38). On 15 Feb the line to Bde
  failed under bombardment (p.46). Own artillery fired short on the night of 11/12 Feb (p.36).
- **R-DISP-1 (dispersed men rejoin):** the scattered platoons came back within 24–48 h while the line held: parts of 13 and 15 Pls gathered by Gough by 1200 10 Feb
  (p.34); 14 Pl joined C Coy on 9 Feb (p.28); 5 and 6 Pls went to the GBD "without orders" at 0400 11 Feb and were back, with guns, at 2300 after a Div order freed them
  (pp.34–38); 12 Pl rejoined C Coy at 1300 12 Feb (p.38). The battalion still stood at about 400 (without B Coy) on 12 Feb (p.40).
- **New, proposed R-MG-1 (machine-gun battalion by platoons):** the MG battalion fought as 15 separate platoons under four brigades and six battalions (pp.12–20).
  Its effect was sustained fire from prepared posts: 13 and 15 Pls about 5 h, 8 Pl 3 h (pp.22–28), with 40 belts (10,000 rds) per gun held forward (p.22) and Mk VIII
  ammunition for long-range tasks (p.18). Once the supported infantry withdrew, the platoons lost guns for want of transport (one 20-cwt truck per platoon, p.26): 12 Pl
  destroyed 6 guns before a 6–8 mile march (p.32), 9 Pl left 2 (p.34). They then fought as infantry (C Coy from 10 Feb, 8 Pl on 12 Feb; pp.30, 38). Suggested rule:
  attached MG platoons add a fire bonus to a prepared position for its first night, and lose their guns (become a weak rifle platoon) on any withdrawal without a
  transport phase.
- **R-CBT-2 (tanks):** a 7 Pl carrier section met an enemy light tank on the West Coast Rd on 14 Feb and the carrier was knocked out by a direct hit (p.46). Carriers
  had no anti-tank value.
- **R-WEAR-1:** 863 all ranks on 24 Jan (p.10); the reinforcements were taken away to C_ASRB on 8–9 Feb (pp.22–24); about 400 without B Coy on 12 Feb (p.40). The
  battalion lost its CO on 12 Feb and its HQ Coy commander (McEwin) the same evening (p.40).
