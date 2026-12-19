# Proposed changes to `analysis/stands/stands.csv` from I/4 Gds combat report No. 7 (JACAR C14110711800 to C14110713100)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.34): S36, S42, S45, S49 and S53 changes applied (Bidadari break-off time and captures corrected from the transcript; S53 `att_units` J_GDSINFGP only; S49 `att_men_lo` 3200 kept); Hill 168 candidate not added (no British unit identified); the boundary conflict left for the user; only the stated 577 strength row written (derived 482 and 552 not); see `analysis/stands/CHANGELOG_jacar_cr7_singapore_island.md`.

These are proposals only. stands.csv has **not** been edited. Citations are `jacar:<ref>@<frame>`. Each item is **field: current → proposed**, followed
by the evidence.

Times are Malayan, with the document's Tokyo time in brackets (Malaya = Tokyo − 1:30).

Priority:
- **A**: a fix or addition backed by the unit's own contemporary report.
- **B**: a unit or a note.
- **C**: a new stand candidate.

**Caveat:** a battalion report written within days of the surrender. Its own figures (Table 1, the orders, the ammunition table) are firm. Its claims
(enemy dead, "tanks" destroyed) are the usual one-sided claims. It sees only the battalion's front: the J left (Guards) wing from the Causeway to
Mandai (9-11 Feb), then the Kokushi Detachment's drive to Paya Lebar and Kallang (12-15 Feb). Stands touched: **S36, S53, S42, S49, S45**, and one
candidate (Hill 168, 10 Feb).

## S36 Kranji - Causeway sector (27 Aus Bde)

- **`att_units` (B):** `J_4GDS;J_IGD` → **`J_4GDS;J_I_4GDS;J_GDSINFGP;J_IGD`**. I/4 Gds was the Inf Gp's left attack unit in the **second crossing wave**
  (岡作命198, jacar:C14110713100@1621-1622; 小作命甲187/189, jacar:C14110712900@1558-1564). It is also the 'left attack unit' of S36's Japanese side.
- **`outcome_note` (A).** Add: "**J (I/4 Gds, second wave): X-hour for the first line 21:30 [23:00] 9 Feb; renewed fire and a shortage of boats held the
  second wave at the embarkation point until 02:30 [04:00] 10 Feb; 1 Coy, 2 Coy (−1 pl) and the AT platoon landed 03:50 [05:20] on the left bank of the
  S. Mandai Kechil and were held by pillboxes near the S end of the Causeway; the main body missed its landing point and landed 05:00 [06:30] on the E
  bank of the Kranji river by the burning oil at Kranji pier, and needed till ~12:30 [14:00] to get through the mangrove**" (jacar:C14110712400@1511-1513).
  - This fits the coded end (04:00, the brigade's withdrawal order) and 2/30's departure 04:30-06:00 (awm52-2-30, README): the second wave arrived as the
    Australians left, so the first party still met pillbox fire at 03:50 but the main body met only shelling.
  - It explains the coded "J resistance 'suddenly slackened'" (kirby1:6542) as a Japanese hold-up, not a choice: the second wave was stuck on the Johore
    side, and the report's own lesson is that the later echelons "completely lost their organic grouping" for lack of boats (jacar:C14110712600@1550).
- **`alt_ja` (B).** Add: "**J (I/4 Gds order 198): first-line X-hour 23:00 Tokyo = 21:30 Malaya 9 Feb** (jacar:C14110713100@1621), vs the J divisional
  landing time 20:15 Malaya (jacar:C14110761400@0954) and Kirby's 21:00; the battalion's X-hour is a plan, the 20:15 a report."
- **`j_losses` (B).** No split by stand. I/4 Gds lost 11 killed and 14 [?] wounded in the whole island battle (jacar:C14110712700@1553), with no
  crossing losses stated; the boats sunk in S36 belonged to the first wave. No change; note only.
- **`att_men_lo` (C, note).** I/4 Gds crossed with ~480 (577 engaged, less 3 Coy 95; 4 Coy was also kept by the Inf Gp until 11 Feb, so ~375 with the
  battalion) (jacar:C14110712700@1553; jacar:C14110713100@1619-1620). The coded 867 (one battalion's establishment) is fine as a floor for the whole
  Guards wave.

## S53 Mandai Rd - Woodlands Rd junction (2/30 Bn), 11 Feb

- **`att_units` (A):** blank → **`J_GDSINFGP;J_I_4GDS`**. The Inf Gp attacked Mandai with a right attack unit (Hill 185, W of Mandai), the Nakajima thrust
  unit in the centre on Mandai hill, and I/4 Gds on the left along the Mandai river (小作命甲193-197, jacar:C14110712900@1568-1579; 岡作命199,
  jacar:C14110713100@1623). The Nakajima battalion is not identified in units.csv (see "For the user").
- **`alt_ja` (A):** blank → "**J (Inf Gp and I/4 Gds): at 06:30 [08:00] 11 Feb the enemy on Mandai was judged 'mainly Indian, holding on artillery'; by
  10:30 [12:00] 'Australian, withdrawing' (jacar:C14110712900@1573; jacar:C14110712900@1575); I/4 Gds order 199 at 11:30 [13:00]: 'the enemy on Mandai
  hill seems Australian and shows signs of withdrawing' (jacar:C14110713100@1623)**." This matches the coded 2/30 break 11:00-11:30 almost to the minute.
- **`outcome_note` (B).** Add: "J: Mandai hill judged held in several lines with ≥3 guns, two tiers of works and ~3 pillbox gun positions (jacar:C14110712900@1568-1570);
  I/4 Gds twice ordered round the E flank (Hill 160/195) to cut the retreat, but it was still concentrating (complete 12:00 [13:30]) when the
  Australians broke contact (jacar:C14110712400@1513; jacar:C14110713100@1623)." The ordered withdrawal (`withdrew_ordered`) therefore pre-empted a J
  envelopment that had not yet begun.
- **`j_losses` (C).** Nothing by stand in this report.

## S42 Nee Soon road junction (8 Bde / 2/10 Baluch), 12 Feb

- **`alt_ja` (B).** Add: "**J (I/4 Gds order 201, 17:30 [19:00 ?] 12 Feb): the Yamamoto Detachment 'has been attacking the rear of the enemy position near
  Nee Soon since this morning'; an enemy position with guns near Ang Mo Kio** (jacar:C14110713100@1627)." Consistent with the existing alt_ja (Yamamoto
  Det from early 11 Feb). I/4 Gds itself was not engaged at Nee Soon; it marched by the northern reservoir, 11-13 Feb.
- **`outcome_note` (C).** Add: "J: by 07:00 [08:30] 13 Feb the first-line battalion held Hill 180 and the Kokushi Det became the Inf Gp advance detachment
  for Paya Lebar (jacar:C14110713100@1630)", which dates the Guards' switch of axis after the Nee Soon fight.

## S49 Paya Lebar - Kallang east perimeter (2 Malaya Bde, 8 Bde / 11 Div)

- **`att_units` (B):** `J_IGD;J_4GDS;J_5GDS;J_14TK` → add **`J_I_4GDS`** (and `J_III_4GDS`, attacking on its left/S on 14 Feb, jacar:C14110713100@1643).
- **`outcome_note` (A).** Add, with times:
  - "**J (I/4 Gds): 13 Feb ~150 Indians surrendered at the Mental Hospital 12:30 [14:00]; Paya Lebar reached 14:00 [15:30]; the Kawabata bicycle patrol
    took a lorry, a car and an armoured car on the Changi road** (jacar:C14110712400@1522-1524)."
  - "**14 Feb: contact 500 m NE of Bidadari 06:30 [08:00]; first line △85-△75 strongly held, with cliff, wire, mines and an AT ditch; broken through 09:00
    [10:30]; 40 enemy shot, 300 prisoners incl. 3 white officers; own 3 killed, 2 wounded** (jacar:C14110712400@1527-1529; jacar:C14110713100@1635;
    sketch 6, jacar:C14110712400@1541)."
  - "**10:00 [11:30] 14 Feb I/4 Gds broke off because the Guards/5 Div boundary was extended to the five-way junction SSW of Paya Lebar** (order 206,
    jacar:C14110713100@1637); it re-attacked along the Macpherson road from 12:00 [13:30]; a strong position with covered MGs at the Paya Lebar road -
    Macpherson road junction held it from 14:30 [16:00] (order 208, jacar:C14110713100@1641); first line broken at dawn 15 Feb under 'extremely intense'
    shelling (jacar:C14110712400@1533)."
  - "**15 Feb: a 5-3-1 min artillery concentration on Bidadari △85 and an infantry-tank attack planned for 17:00 [18:30], time from division; overtaken by
    the ceasefire, division's telephone order at 18:50 [20:20]; battalion order 212 at 19:00 [20:30]** (jacar:C14110713100@1645-1649; jacar:C14110712400@1542)."
- **`c_losses` (B).** Add as a claim: "J (I/4 Gds) 13-15 Feb: 300 prisoners (15 offrs) and 40 dead at Bidadari 14 Feb; ~150 Indians surrendered at the
  Mental Hospital 13 Feb; captured 287 rifles, 23 MG, 11 mortars, 11 vehicles, 1 armoured car (jacar:C14110712700@1555; jacar:C14110712400@1522;
  jacar:C14110712400@1528)."
  - The 300 prisoners match Prasad's three forward companies of 2/10 Baluch lost on the night of 13/14 Feb (prasad:6562) in size; the J time is the morning of
    the 14th. Probably the same event, seen from both sides. Confidence m.
- **`j_losses` (A):** blank → "**I/4 Gds 9-15 Feb (whole island battle, most of it S49): 11 killed (1 offr), 14 [?] wounded (1 offr), 0 missing of 577;
  Bidadari 14 Feb 3 killed (Med 2/Lt Mizuno), 2 wounded** (jacar:C14110712700@1553; jacar:C14110712400@1529)."
- **`att_tanks` (B).** Add: "J: the tank unit supported the left wing (Kokushi Det) on 15 Feb (order 210, jacar:C14110713100@1645); three tank symbols
  on the Macpherson road on sketch 6 (jacar:C14110712400@1541); I/4 Gds' AT platoon posted against tanks at Bidadari 14 Feb but no tank came
  (jacar:C14110713100@1636)."
- **`att_arty_note` (B).** Add: "J: artillery main body NW of the Malay Settlement with a part forward at the five-way junction (order 210,
  jacar:C14110713100@1645); the battalion's first artillery and tank support of the campaign (jacar:C14110712500@1549)."
- **`def_atk_guns` / `prep` (B).** Add to `prep`: "J: Bidadari: cliff, several lines of wire, mines 'all along the front', AT ditch (jacar:C14110712400@1527;
  jacar:C14110712400@1541); covered (bunkered) MGs at the Paya Lebar road - Macpherson road junction, against which the J engineers prepared flamethrowers
  (jacar:C14110713100@1641-1642)."
- **`alt_ja` (B).** Add: "start: J (I/4 Gds) Paya Lebar reached 14:00 [15:30] 13 Feb (jacar:C14110712400@1524) vs Kunishi Det first contact 14:30
  [16:00] (jacar:C14110761400@0958) and Prasad 12:45; end: J battalion ceasefire 18:50 [20:20] by telephone from division (jacar:C14110712400@1542), left-wing
  order 359 at 18:45 [20:15] (jacar:C14110713000@1616), vs the coded 20:30."
- **`att_men_lo` (C, note).** The coded 3,200 assumes 4 bns × 800. I/4 Gds had **~480** (577 engaged less 3 Coy, detached as MP from 11 Feb). If the
  other Kokushi battalions were similar, ~2,000 is a better floor. Propose `att_men_lo` 3200 → **2000**, basis as above, priority B, if the other battalions'
  strengths confirm it.

## S45 Adam Rd - Sime Rd - Thomson Rd perimeter (18 Div)

- **Boundary note (B), `notes`.** Add: "J: at 10:00 [11:30] 14 Feb the Guards/5 Div boundary was extended to the line SE end of the southern reservoir - the
  five-way junction ~3 km SSW of Paya Lebar, and I/4 Gds broke off at Bidadari (jacar:C14110713100@1637)." This is the J side of the 5 Div report's "Army
  refused an extension into the Guards' zone" on the 14th (sources/jacar/div5_cr_singapore/README.md); the two need reconciling: the Guards' order reads
  as an extension of **5 Div's** sector eastwards, i.e. the reverse.
- **`end` (C).** No change. The J Guards' ceasefire time (18:45-18:50 Malaya) is ~1:40 earlier than the coded 20:30 (the British ceasefire "by 22:00
  Japanese time"). The Guards stopped on a divisional telephone order before the general ceasefire hour.

## Candidate new stand (C): Hill 168, 10 Feb (counter-attack on the Guards' bridgehead)

| field | value |
|---|---|
| name | Hill 168 (Kranji - Mandai Kechil), counter-attack on the Guards bridgehead |
| axis | singapore |
| place | Hill 168, S of the Kranji / Mandai Kechil landing area (position to be fixed on the mosaic) |
| start / end | 1942-02-10T14:30 / 1942-02-10T15:00 [Tokyo 16:00-16:30 ?] |
| def_units | J_I_4GDS (1 Coy, 2 Coy −1 pl, AT platoon) |
| att_units | unidentified C force (~200 "with tanks") |
| att_tanks | "tanks", 2 claimed knocked out; probably carriers or armoured cars |
| outcome | (J held; C attack failed) |
| sources | jacar:C14110712400@1514; jacar:C14110712500@1548 |
| conf | l |
| notes | J side only. No British unit identified: 27 Bde was then on the Mandai - Woodlands roads and 2/30 moved forward at 19:00 (awm52-2-30, README); the Australian carrier platoons are the likeliest "tanks". Keep as a candidate until a C source confirms it. |

## Rows for `units/strength_manual.csv` (proposed)

| unit_id | date | src | action | men | kind | basis | conf | note | unit_raw |
|---|---|---|---|---|---|---|---|---|---|
| J_I_4GDS | 1942-02-09 | jacar:C14110712700@1553 | add | 577 | engaged | stated | h | island battle 9-15 Feb (combat report No. 7 Table 1): 27 offrs + 550, incl. attachments (AT pl 19, engineer pl 26, medical 23, wireless 16) and 3 Coy (95), detached as auxiliary MP from 11 Feb | 近衞步兵第四聯隊第一大隊 |
| J_I_4GDS | 1942-02-12 | jacar:C14110712700@1553 | add | 482 | engaged | derived | m | 577 − 3 Coy (95) detached as MP from 11 Feb (jacar:C14110713100@1625) | 近衞步兵第四聯隊第一大隊 |
| J_I_4GDS | 1942-02-15 | jacar:C14110712700@1553 | add | 552 | after_loss | derived | m | 577 − 11 killed − 14 [?] wounded (incl. the detached 3 Coy) | 近衞步兵第四聯隊第一大隊 |

## For the user

- **Who was the Nakajima thrust unit (中島挺進隊), the Inf Gp's centre on Mandai?** Options: a 5 Gds battalion, or II/4 Gds under its commander's name.
  It is not in units.csv. Recommendation: check the Guards Division orders in `sources/jacar/singapore_summary/` before adding an id; meanwhile use
  `J_GDSINFGP` for S53.
- **Boundary on 14 Feb.** The Guards' order 206 says the division/5 Div boundary was "extended" to the five-way junction SSW of Paya Lebar, putting Bidadari
  in 5 Div's sector; the 5 Div report says the Army refused 5 Div an extension into the Guards' zone. Options: (a) both true at different hours; (b) one
  side's wording misread. Recommendation: re-read 5 Div order 386 and the Guards' 錦作命355 side by side before touching S45/S49.
- **Hill 168 "tanks", 10 Feb.** Options: add the candidate stand now (conf l), or wait for a C source. Recommendation: wait; search the 2/26 and 2/30
  diaries for a carrier action on the afternoon of 10 Feb first.
- **S49 attacker strength.** Options: keep 3,200, or lower to ~2,000 on the I/4 Gds figure. Recommendation: lower only when another Kokushi battalion's
  strength is found.
