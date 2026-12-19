# Stands table: changes from the I/4 Guards combat report No. 7, Singapore island (2026-12-19, stands v0.34)

Applies the proposals in `sources/jacar/cr7_singapore_island/STANDS_NOTES.md` (JACAR C14110711800 to C14110713100, I/4th Guards Infantry
combat report on the capture of Singapore, 9 - 15 Feb 1942, frames 1496-1650, with the Gds Inf Gp, 4 Gds and battalion orders) to `stands.csv`,
and adds the battalion's engaged strength to `units/strength_manual.csv`. Not committed. The pass starts from v0.33
(`CHANGELOG_jacar_div18_combat_report.md`).

**Conventions.** As in the cr4-cr6 passes: `jacar:<ref>@<frame>` citations, each appended to the stand's `sources` without duplicates;
Malaya time with Tokyo in brackets ("T", Malaya = Tokyo - 1:30); Commonwealth values kept and the J account in `alt_ja`; "add" = append with
"; "; csv module, byte-identical round-trip checked; ASCII only. No `start`, `end`, `duration_h` or `outcome` changed. Unit ids added:
J_GDSINFGP and J_I_4GDS (S36), J_GDSINFGP (S53), J_I_4GDS and J_III_4GDS (S49); all exist in `units/units.csv`. No id created. The
Nakajima thrust unit (centre on Mandai) has no id and none was made.

**Evidence.** Every number was checked in `transcript.md`: 1511-1513 (crossing night: wait to 04:00 T, first party landed 05:20 T, main
body 06:30 T at the Kranji pier, through the mangrove by 14:00 T; concentration complete 13:30 T 11 Feb), 1522-1524 (Mental Hospital 14:00 T,
~150 Indians, Kawabata patrol, Paya Lebar 15:30 T), 1527-1529 (Bidadari: contact 08:00 T, first line broken 10:30 T, break-off 11:00 T, 40
dead / 300 POW, own 3 killed 2 wounded; boundary order), 1532-1533 (Macpherson road, 13:30 and 15:30 T, dawn 15 Feb), 1541-1542 (sketch 6,
ceasefire by telephone 20:20 T), 1549-1550 (first tank/artillery support; boat-shortage lesson), 1553 (Table 1: 27 + 550 = 577; killed 1 + 10,
wounded 1 + 13[?]), 1555 (Table 3), Inf Gp orders Ko-193 to Ko-196 (1568-1576), I Bn orders 198-212 (1621-1649), left-wing order 359 (1616).

**Options chosen.**
- **Corrections to the proposal text, from the transcript.**
  - S49 Bidadari: the narrative has the break-off at 11:00 T = 09:30 Malaya (sketch 4 confirms 11:00 T); order 206 was issued at 11:30 T =
    10:00. The proposal's '10:00 broke off' was rewritten as 'broke off ~09:30 ... order 206, 10:00'.
  - S49 Kawabata patrol: a lorry with 18 men, a car and an armoured car, taken near Paya Lebar on the road from the Mental Hospital (1522-1523);
    the proposal's 'on the Changi road' is the road the patrol reported traffic on, not where it took them.
  - S49 captures: Table 3's 300 prisoners (15 offrs + 285) is for 9-15 Feb, while the narrative has 300 at Bidadari alone and ~150 at the Mental
    Hospital; the two cannot both be in the table. Both recorded as claims; the proposal's '300 prisoners (15 offrs) at Bidadari' mixed them.
  - S49 `att_tanks`: 'no tank came' at the AT platoon's post (proposal) is not in the transcript; order 205 only posts the platoon against tanks.
    That part concerns British tanks anyway and was left out.
  - S53: the J description of Mandai hill (several lines, >= 3 guns, two tiers, ~3 pillbox gun positions) is from orders of 10 Feb, before
    2/30 arrived (06:30 11 Feb); it went into `notes`, flagged as such, not into `outcome_note`.
  - S36: the brigade end is 04:00; the 2/30 departure times the proposal cites from the 2/30 README were not re-checked and are not cited.
- **S53 `att_units`:** J_GDSINFGP only. I/4 Gds was ordered twice to cut the retreat but completed its concentration only at 12:00 11 Feb, after
  2/30 broke contact; not shown in contact, so not added (the proposal had J_GDSINFGP;J_I_4GDS).
- **S42:** the order 202 sentence went to `notes`, not `outcome_note` (priority C, and it concerns the Guards after Nee Soon).
- **S49 `att_men_lo`:** 3200 kept, as instructed: the ~480 of I/4 Gds is one battalion of four, not evidence about the same attacking force as
  a whole. Recorded in `notes` and in section 3.
- **S45 `end`:** kept 20:30; the Guards' 18:45-18:50 stop on a divisional order is in S49 `alt_ja`.
- **Strength:** only the stated 577 written. The proposal's derived rows (482 after 3 Coy's detachment; 552 after loss) were not written
  (derived; after-loss rows are not written by convention).

**Totals.**
- **Field changes:** 25 in 5 stands: S49 10 (`att_units` extension; appends to `outcome_note`, `c_losses`, `att_tanks`, `att_arty_note`, `prep`,
  `alt_ja`, `notes`; `j_losses` fill; `sources`), S36 5 (`att_units` extension; appends to `outcome_note`, `alt_ja`, `notes`; `sources`), S53 5
  (`att_units` and `alt_ja` fills; appends to `outcome_note`, `notes`; `sources`), S42 3 (`alt_ja`, `notes`, `sources`), S45 2 (`notes`, `sources`).
- **New stands:** none (Hill 168 declined, section 3). Next free id stays S57.
- **Conflicts:** 4 recorded in `alt_ja`, 1 in `notes` (section 2).
- **Strength:** 1 `add` row (J_I_4GDS 577 engaged, 9 Feb); timeline 362 -> 363 rows.
- **analyse.py:** headline statistics unchanged (outcomes, durations, tank/AT splits, night, attacker strength known 26 of 56: S53 has
  `att_units` but no strength, and its `att_tanks` stays blank); field coverage: `att_units` 54 -> 55/56, `j_losses` 35 -> 36/56, `alt_ja`
  52 -> 53/56. STANDS.md: version line, v0.34 clause, a v0.34 column ('unchanged') in the headline table, one row in 'Conflicts between sources'.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S36 | att_units | J_4GDS;J_IGD | J_4GDS;J_IGD;J_GDSINFGP;J_I_4GDS |  |
| 2 | S36 | outcome_note | assault 21:00 by a 4 Gds bn; many landing craft lost in mang... (kept) | + J (I/4 Gds combat report No. 7): I Bn order 198 (17:30, 19:00 T, 9 Feb) set the Inf Gp first line to land W of the Causeway at 21:30 (23:00 T) and I/4 Gds, the left attack unit, to cross in the second wave from Tanbatan (jacar:C14110713100@1621-1622); the first wave was late and renewed fire made the planned boat runs impossible, so the battalion waited at the crossing site until 02:30 (04:00 T) 10 Feb under 'some tens' of shells without loss; 1 Coy, 2 Coy (less a pl) and the AT pl embarked 02:30 and landed 03:50 (05:20 T) on the left bank of the S. Mandai Kechil, where fire from pillboxes near the S end of the Causeway stopped them; the main body (embarked 03:00, 04:30 T) missed its landing point, landed 05:00 (06:30 T) on the E bank of the Kranji R. by burning oil at the Kranji pier, and waded chest-deep mangrove under shellfire until ~12:30 (14:00 T) (jacar:C14110712400@1511; jacar:C14110712400@1512); the report's lesson: for lack of boats the second and later echelons 'completely lost their organic grouping' (jacar:C14110712600@1550): the J side of the slackening after the first wave, a hold-up rather than a choice; the second wave landed as the brigade withdrew (end 04:00 kept) | jacar:C14110713100@1621-1622;jacar:C14110712400@1511;jacar:C14110712400@1512;jacar:C14110712600@1550 |
| 3 | S36 | alt_ja | start: J landing 20:15 (Tokyo 21:45; jacar:C14110761400@0954... (kept) | + start: J I Bn order 198: first-line X-hour 21:30 (23:00 T) 9 Feb (jacar:C14110713100@1621), a plan, vs the J divisional landing report 20:15 (above) and Kirby 21:00; start kept 21:00 | jacar:C14110713100@1621 |
| 4 | S36 | notes | Yamashita was considering diverting the Guards; withdrawal u... (kept) | + J_GDSINFGP and J_I_4GDS added from the I/4 Gds combat report No. 7: the crossing was an Inf Gp operation (order 198, jacar:C14110713100@1621) and I/4 Gds landed its first party at 03:50 10 Feb against the Causeway pillboxes (jacar:C14110712400@1512); att_men_lo 867 kept: I/4 Gds engaged 577 in the whole island battle (Table 1, jacar:C14110712700@1553) but crossed without 3 and 4 Coys (95 + 102; order-of-battle box, jacar:C14110712400@1544-1547), i.e. ~380; no J losses stated for the crossing (the battalion's 11 killed, 14[?] wounded are for 9-15 Feb) | jacar:C14110713100@1621;jacar:C14110712400@1512;jacar:C14110712700@1553;jacar:C14110712400@1544-1547 |
| 5 | S53 | att_units | (empty) | J_GDSINFGP |  |
| 6 | S53 | alt_ja | (empty) | defender: J Gds Inf Gp order Ko-195, 06:30 (08:00 T) 11 Feb: the enemy facing it 'mainly Indian troops', holding on artillery support (jacar:C14110712900@1573); order Ko-196, 10:30 (12:00 T [?]): the enemy on Mandai hill 'seems to be Australian and shows signs of withdrawing step by step' (jacar:C14110712900@1575); I/4 Gds order 199, 11:30 (13:00 T): the same (jacar:C14110713100@1623): against the coded 2/30 break of contact 11:00-11:30 (end kept) | jacar:C14110712900@1573;jacar:C14110712900@1575;jacar:C14110713100@1623 |
| 7 | S53 | outcome_note | Bn ordered (10:20-10:45) to an RV at 759208 for a 27 Bde att... (kept) | + J (Gds Inf Gp orders, I/4 Gds report No. 7): the Inf Gp attacked Mandai with a right attack unit toward Hill 185 W of Mandai, the Nakajima thrust unit in the centre making a reconnaissance in force against Mandai hill, and I/4 Gds on the left, ordered at 06:30 and again at 10:30 11 Feb to go E of Mandai to Hill 160 and cut the line of retreat (jacar:C14110712900@1573; jacar:C14110712900@1575); I/4 Gds completed its concentration only at 12:00 (13:30 T) ~1 km SE of Hill 168 (jacar:C14110712400@1513): the ordered withdrawal forestalled an envelopment not yet begun | jacar:C14110712900@1573;jacar:C14110712900@1575;jacar:C14110712400@1513 |
| 8 | S53 | notes | New in the 2/30 Bn diary pass (README (d), 'consider a separ... (kept) | + att_units filled with J_GDSINFGP from the Gds Inf Gp orders (jacar:C14110712900@1573; jacar:C14110712900@1575), whose 'Australian, withdrawing' at 10:30 identifies the defender; the centre (Nakajima thrust unit, not in units.csv) is the likeliest unit in contact; J_I_4GDS not added: not shown in contact before 11:30; on 10 Feb (before 2/30 arrived) the J judged Mandai hill held in several lines with at least 3 guns, two tiers of works on the summit and ~3 concrete pillbox gun positions on the N slope (orders Ko-193 08:30 and Ko-194 17:10, jacar:C14110712900@1568; jacar:C14110712900@1570-1572) | jacar:C14110712900@1573;jacar:C14110712900@1575;jacar:C14110712900@1568;jacar:C14110712900@1570-1572 |
| 9 | S42 | alt_ja | start: J Yamamoto Det attacked W of Nee Soon from early 11 F... (kept) | + I/4 Gds order 201 (17:30 [?], 19:00 T, 12 Feb): the Yamamoto Det 'has been attacking the rear of the enemy position near Nee Soon since this morning', and an enemy position with guns near Ang Mo Kio (jacar:C14110713100@1627): consistent with the J attack from early 11 Feb above (start kept) | jacar:C14110713100@1627 |
| 10 | S42 | notes | Example of AT troop + field battery stopping tanks.; 2/30 Bn... (kept) | + J: I Bn order 202, 07:00 (08:30 T) 13 Feb: the Kokushi Det's first-line battalion had secured Hill 180 and the regiment became the Inf Gp advance detachment for Paya Lebar (jacar:C14110713100@1630), which dates the Guards' switch of axis; I/4 Gds itself was not engaged at Nee Soon | jacar:C14110713100@1630 |
| 11 | S49 | att_units | J_IGD;J_4GDS;J_5GDS;J_14TK | J_IGD;J_4GDS;J_5GDS;J_14TK;J_I_4GDS;J_III_4GDS |  |
| 12 | S49 | outcome_note | J patrols 12:45 13 Feb (prasad:6472); Kunishi Det met an ene... (kept) | + J (I/4 Gds combat report No. 7, left first line of the Kokushi Det): 13 Feb SW side of the Mental Hospital 12:30 (14:00 T), ~150 Indian soldiers left behind surrendered and 1 white soldier was taken (jacar:C14110712400@1522); a bicycle patrol sent 13:00 (14:30 T) took a lorry with 18 men, a car and an armoured car near Paya Lebar (jacar:C14110712400@1522-1523); N side of Paya Lebar 14:00 (15:30 T) under accurate shelling (jacar:C14110712400@1524); 14 Feb left Paya Lebar 04:30 (06:00 T), point coy in contact 500 m NE of Bidadari 06:30 (08:00 T) against the first line on hills 85 - 75 (cliff, several lines of wire) (jacar:C14110712400@1527; jacar:C14110713100@1635); first line broken 09:00 (10:30 T), 40 dead and 300 prisoners incl. 3 white officers claimed (jacar:C14110712400@1528); broke off ~09:30 (11:00 T) on a regimental order because the Gds/5 Div boundary had been extended to the five-way junction ~3 km SSW of Paya Lebar (jacar:C14110712400@1529; order 206, 10:00, jacar:C14110713100@1637); re-attacked along the Macpherson road from 12:00 (13:30 T) and from 14:00 (15:30 T) was held ~1.5 km E of the Macpherson road by a strong position with covered MGs at the Paya Lebar road - Macpherson road junction (jacar:C14110712400@1532; order 208, jacar:C14110713100@1641); III/4 Gds attacking the enemy first line S of the battalion that evening (order 209, jacar:C14110713100@1643); dug in; first line broken at dawn 15 Feb under 'extremely intense' shelling, the enemy falling back step by step (jacar:C14110712400@1533); 15 Feb a 5-3-1 min concentration on Bidadari hill 85 and an infantry-tank-artillery attack planned for 17:00 (18:30 T [?]), the hour to come from division (order 210, jacar:C14110713100@1645-1647), overtaken by the division's telephone ceasefire at 18:50 (20:20 T) (jacar:C14110712400@1542); battalion order 212 at 19:00 (20:30 T) (jacar:C14110713100@1648) | jacar:C14110712400@1522;jacar:C14110712400@1522-1523;jacar:C14110712400@1524;jacar:C14110712400@1527;jacar:C14110713100@1635;jacar:C14110712400@1528;jacar:C14110712400@1529;jacar:C14110713100@1637;jacar:C14110712400@1532;jacar:C14110713100@1641;jacar:C14110713100@1643;jacar:C14110712400@1533;jacar:C14110713100@1645-1647;jacar:C14110712400@1542;jacar:C14110713100@1648 |
| 13 | S49 | c_losses | 3 fwd coys 2/10 Baluch surrounded and captured night 13/14 (... (kept) | + J (I/4 Gds) claims, conf l: Bidadari 14 Feb 40 dead and 300 prisoners incl. 3 white officers (jacar:C14110712400@1528; sketch 4, jacar:C14110712400@1530); Mental Hospital 13 Feb ~150 Indians surrendered (jacar:C14110712400@1522); Table 3 for 9-15 Feb: 15 offrs + 285 prisoners, 287 rifles, 23 MG, 11 mortars, 11 vehicles, 1 armoured car (jacar:C14110712700@1555), which cannot hold both the 300 and the 150 | jacar:C14110712400@1528;jacar:C14110712400@1530;jacar:C14110712400@1522;jacar:C14110712700@1555 |
| 14 | S49 | j_losses | (empty) | I/4 Gds 9-15 Feb, whole island battle, not split: 11 killed (1 offr) and 14[?] wounded (1 offr), none missing, of 577 engaged (Table 1, jacar:C14110712700@1553); Bidadari 14 Feb: 3 killed (incl. Med 2/Lt Mizuno), 2 wounded (jacar:C14110712400@1529); other Kokushi Det units not reported here | jacar:C14110712700@1553;jacar:C14110712400@1529 |
| 15 | S49 | att_tanks | yes: a tank at the road block 14 Feb (prasad:6575); tanks wi... (kept) | + J: on 15 Feb the tank unit supported the left wing unit (Kokushi Det), with which I/4 Gds was to co-operate (order 210, jacar:C14110713100@1645); three tank symbols with I/4 Gds' right first line N of the Macpherson road on sketch 6 (jacar:C14110712400@1541); the battalion's first artillery and tank support of the campaign (jacar:C14110712500@1549) | jacar:C14110713100@1645;jacar:C14110712400@1541;jacar:C14110712500@1549 |
| 16 | S49 | att_arty_note | Nomura and Kimura artillery with the Kunishi Det 15 Feb (jac... (kept) | + J, 15 Feb: artillery main body NW of the Malay Settlement, a part forward near the five-way junction, supporting the left wing unit (order 210, jacar:C14110713100@1645) | jacar:C14110713100@1645 |
| 17 | S49 | prep | hasty; perimeter occupied night 12/13 (kirby1:6847; prasad:6... (kept) | + J: Bidadari: cliff, several lines of wire, mines 'laid all along the front' and an AT ditch (jacar:C14110712400@1527; sketch 6, jacar:C14110712400@1541); covered MGs at the Paya Lebar road - Macpherson road junction, against which the J engineer pl readied flamethrowers (order 208, jacar:C14110713100@1641-1642) | jacar:C14110712400@1527;jacar:C14110712400@1541;jacar:C14110713100@1641-1642 |
| 18 | S49 | alt_ja | start: J first contact 14:30 13 Feb (Tokyo 16:00; jacar:C141... (kept) | + start: I/4 Gds reached the Mental Hospital 12:30 and Paya Lebar 14:00 (15:30 T) 13 Feb (jacar:C14110712400@1522; jacar:C14110712400@1524) vs Kunishi Det first contact 14:30 (above) and Prasad 12:45 (start kept); prisoners: J 300 prisoners at Bidadari 06:30-09:00 14 Feb (jacar:C14110712400@1528) vs Prasad's three forward coys of 2/10 Baluch captured on the night of 13/14 (prasad:6562): perhaps the same event, conf m; end: I/4 Gds stopped on the division's telephone order 18:50 (20:20 T) 15 Feb (jacar:C14110712400@1542), left-wing order 359 at 18:45 (20:15 T) (jacar:C14110713000@1616), vs end 20:30 kept | jacar:C14110712400@1522;jacar:C14110712400@1524;jacar:C14110712400@1528;jacar:C14110712400@1542;jacar:C14110713000@1616 |
| 19 | S49 | notes | Ends by capitulation (censored), like S45. att_men_lo: J Kun... (kept) | + J_I_4GDS and J_III_4GDS added from the I/4 Gds combat report No. 7 (I Bn the left first line from Paya Lebar 14 Feb, jacar:C14110712400@1527; III Bn attacking S of it 14 Feb, jacar:C14110713100@1643); att_men_lo 3200 kept: I/4 Gds had ~480 here (577 engaged less 3 Coy, 95, detached as auxiliary MP from 11 Feb; jacar:C14110712700@1553; jacar:C14110713100@1625), which would put the Kokushi Det's 4 bns nearer ~2,000 if the others were similar, but no other battalion's strength is known (for the user, CHANGELOG_jacar_cr7_singapore_island.md); boundary: I/4 Gds broke off at Bidadari 14 Feb because the Gds/5 Div boundary was 'extended' to the line SE end of the southern reservoir - the five-way junction ~3 km SSW of Paya Lebar (order 206, jacar:C14110713100@1637), against the 5 Div report's 'Army refused an extension into the Guards' zone' on the 14th (div5_cr_singapore README): unresolved, see S45 notes | jacar:C14110712400@1527;jacar:C14110713100@1643;jacar:C14110712700@1553;jacar:C14110713100@1625;jacar:C14110713100@1637 |
| 20 | S45 | notes | Ends by capitulation, not tactical defeat; exclude from dura... (kept) | + boundary, 14 Feb: I/4 Gds order 206 (10:00, 11:30 T): 'the boundary between the division and 5th Division has been extended along the line SE end of the southern reservoir - the irregular five-way junction about 3 km SSW of Paya Lebar', and I/4 Gds broke off its attack at Bidadari (jacar:C14110713100@1637; jacar:C14110712400@1529); the 5 Div combat report has the Army refusing 5 Div an extension into the Guards' zone the same day (div5_cr_singapore README): the Guards' order reads as 5 Div's sector moved E, the reverse; unresolved, for the user; end 20:30 kept: the Guards stopped on a divisional telephone order at 18:45-18:50 (S49 alt_ja) | jacar:C14110713100@1637;jacar:C14110712400@1529 |
| 21 | S36 | sources | (kept) | + jacar:C14110713100@1621-1622;jacar:C14110712400@1511;jacar:C14110712400@1512;jacar:C14110712600@1550;jacar:C14110713100@1621;jacar:C14110712700@1553;jacar:C14110712400@1544-1547 |  |
| 22 | S53 | sources | (kept) | + jacar:C14110712900@1573;jacar:C14110712900@1575;jacar:C14110713100@1623;jacar:C14110712400@1513;jacar:C14110712900@1568;jacar:C14110712900@1570-1572 |  |
| 23 | S42 | sources | (kept) | + jacar:C14110713100@1627;jacar:C14110713100@1630 |  |
| 24 | S49 | sources | (kept) | + jacar:C14110712400@1522;jacar:C14110712400@1522-1523;jacar:C14110712400@1524;jacar:C14110712400@1527;jacar:C14110713100@1635;jacar:C14110712400@1528;jacar:C14110712400@1529;jacar:C14110713100@1637;jacar:C14110712400@1532;jacar:C14110713100@1641;jacar:C14110713100@1643;jacar:C14110712400@1533;jacar:C14110713100@1645-1647;jacar:C14110712400@1542;jacar:C14110713100@1648;jacar:C14110712400@1530;jacar:C14110712700@1555;jacar:C14110712700@1553;jacar:C14110713100@1645;jacar:C14110712400@1541;jacar:C14110712500@1549;jacar:C14110713100@1641-1642;jacar:C14110713000@1616;jacar:C14110713100@1625 |  |
| 25 | S45 | sources | (kept) | + jacar:C14110713100@1637;jacar:C14110712400@1529 |  |

## 2. Conflicts recorded (existing values kept)

| stand | field | kept | J (I/4 Gds report No. 7 and orders) |
|---|---|---|---|
| S36 Kranji | start (`alt_ja`) | 21:00 9 Feb (Kirby) | I Bn order 198: first-line X-hour 21:30 (23:00 T), a plan; the J divisional report's landing 20:15 is already there |
| S53 Mandai Rd | defender / end (`alt_ja`) | 2/30 broke contact 11:00-11:30 | Inf Gp: 'mainly Indian' at 06:30, 'Australian, withdrawing' at 10:30 11 Feb; I Bn 11:30 the same. An agreement on the end, a misidentification earlier |
| S49 Paya Lebar | start, prisoners, end (`alt_ja`) | start 12:45 13 Feb; c_losses 3 coys 2/10 Baluch night 13/14; end 20:30 | Paya Lebar reached 14:00 13 Feb; 300 POW at Bidadari 06:30-09:00 14 Feb (perhaps the same Baluch coys); stopped by divisional telephone order 18:50 15 Feb |
| S42 Nee Soon | start (`alt_ja`) | 15:00 12 Feb | Yamamoto Det attacking the rear of the Nee Soon position 'since this morning' 12 Feb (agrees with the J early-11 Feb attack already recorded) |
| S45 / S49 | boundary (`notes`) | - | Gds order 206 'boundary extended' 14 Feb vs 5 Div report 'Army refused an extension into the Guards' zone' |

## 3. Not applied, and for the user

1. **Boundary on 14 Feb (S45/S49).** The Guards' I Bn order 206 (10:00, 11:30 T, 14 Feb; jacar:C14110713100@1637) and the narrative (1529)
   say the Guards/5 Div boundary 'has been extended' to the line SE end of the southern reservoir - the irregular five-way junction ~3 km SSW of
   Paya Lebar, and I/4 Gds broke off at Bidadari: read literally, 5 Div's sector moved E over Bidadari. The 5 Div combat report
   (`sources/jacar/div5_cr_singapore/README.md`) says the Army refused 5 Div an extension into the Guards' zone on the 14th. *Options:* (a) both
   true at different hours (refused, then granted, or granted to mop up only); (b) the Guards' wording means its own zone was extended; (c) one
   side misread. *Recommendation:* re-read 5 Div order 386 and the Guards' division order (Kin-saku-mei 355) side by side before changing S45/S49
   (`def_units`, `end`). No field changed except the notes.
2. **S49 `att_men_lo` 3200.** I/4 Gds had ~480 (577 less 3 Coy); if the other Kokushi Det battalions were as weak, ~2,000. *Recommendation:* keep
   3200 until another of the four battalions' strengths is found (per the instruction not to lower it on evidence about a part of the force).
   *Exact change if accepted:* `att_men_lo` 3200 -> 2000, `notes` basis '4 bns at ~500 (I/4 Gds 577 engaged less 3 Coy, jacar:C14110712700@1553)'.
3. **Hill 168, 10 Feb (candidate stand).** I/4 Gds' first party (1 Coy, 2 Coy less a pl, AT pl) on Hill 168 beat off ~200 'with tanks' 14:30-15:00
   (16:00-16:30 [?] T), claiming 2 'tanks' (jacar:C14110712400@1514; jacar:C14110712500@1548). Not added: J side only, no British unit identified,
   and here the J are the defender, so it does not fit a table of Commonwealth defensive stands. *Recommendation:* search the 2/26 and 2/30 diaries
   (carriers on the afternoon of 10 Feb) and treat it, if confirmed, as a rule-ledger example of an AT gun breaking a carrier counter-attack.
4. **Nakajima thrust unit (centre on Mandai).** Not in units.csv. *Recommendation:* identify from the Guards Division orders in
   `sources/jacar/singapore_summary/` before adding an id; S53 uses J_GDSINFGP meanwhile.
5. **S53 J_I_4GDS** (proposal): not added (not shown in contact before 2/30 left). *Exact change if wanted:* S53 `att_units` + `;J_I_4GDS`.
6. **Derived strength rows** (482 from 12 Feb; 552 after loss): not written by convention; the 577 row's note carries the breakdown.

## Strength rows and timeline

| unit_id | date | src | action | men | kind | basis | conf |
|---|---|---|---|---|---|---|---|
| J_I_4GDS | 1942-02-09 | jacar:C14110712700@1553 | add | 577 | reported | stated | h |

Note: 'engaged in the Singapore island battle 9-15 Feb 1942 (combat report No. 7, Table 1): 27 offrs + 550 ... losses not deducted'.
Rebuild with the prescribed command: `strength_timeline.csv` 362 -> 363 rows; the diff is the one new line
`J_I_4GDS,1942-02-09,577,...,reported,stated,jacar:C14110712700@1553,h,...` (after line 356). No other row changed.
