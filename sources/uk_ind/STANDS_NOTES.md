> **Applied 2026-12-19** to `analysis/stands/stands.csv` (all A and B items; C candidates added as S50-S52) and `units/strength_timeline.csv`; see `analysis/stands/CHANGELOG_uk_ind.md` for each field changed and the options chosen. The text below is kept as proposed.

# Proposed changes to `analysis/stands/stands.csv` from the 2/1 GR (Bellers 1956) and 2/12 FF (Condon 1962) histories

These are proposals only: stands.csv has **not** been edited. Citations use `bellers:pNN` and `condon:pNNN` (printed page numbers; see
`2-1GR/README.md` and `2-12FF/README.md`). Times are Malayan local time. Each item says **field: current → proposed**, followed by the evidence.
Priority: **A** = a fix to a number or time backed by the unit's own account; **B** = adding a unit or a note; **C** = a new stand candidate.

## 2/1 GR (Bellers)

**S03 Changlun–Asun (A)**
- `end`: 1941-12-11T18:50 → **1941-12-11T19:30**. The Japanese reached the Asun causeway at about 1815 and the lines to both forward companies were cut at 1830 (bellers:p75-76). The Bn HQ harbour
  was attacked at about 1845 and held about 30 min (bellers:p76-77). C Coy held "for an hour" after A Coy and broke out at 1930 (bellers:p76; bellers:p334).
  The current 18:50 is the moment the Japanese first saw the British falling back, not the end of the Gurkha resistance.
- `alt_ja`: add "Bellers' outpost timings (1815–1930) fall inside JACAR Chichi-pachang 17:50–19:10 Malaya. Both have an intact bridge with failed charges and an infantry
  crossing of the swamp under mortars, which supports the identification Chichi-pachang = 2/1 GR Asun outpost" (bellers:p74-76).
- `def_men_lo`: 1600 → **1350**. 2/1 GR had "550-odd" in action because D Coy was detached (bellers:p67; bellers:p78), plus 1/14 Punjab at about 800.
- `c_losses`: add "2/1 GR: ~350 missing, 20–30 killed; 90 assembled 12 Dec; ~200 eventually rejoined; OC 23 Fd Coy killed" (bellers:p75; bellers:p78-79).
- `cut_off_men`: "~1,400 dispersed (derived)" → **"~1,060 not back next day (1/14 Pjb ~600 of ~800, bellers:p74; 2/1 GR ~460 of 550, bellers:p78-79); ~350 of 2/1 GR never rejoined"**.
- `j_losses` / `notes`: record and reject Bellers' "Saeki Unit lost half its men and machines" (bellers:p81); JACAR Table 2 (27 k / 83 w of 581) stands.
- `att_tanks`: no change. Add to notes: "Bellers 12 medium + 24 light tanks, 36 AFVs + 45 lorries (bellers:p74), probably the whole regiment".
- `demolition`: add "Boys AT rifle hit 3 tanks at the causeway; column waited for its infantry to clear the bridge" (bellers:p75).

**S04 Jitra (A/B)**
- `alt_ja` or `notes`: add "11 Div permission 2030, orders to brigades ~2230 (bellers:p83). 2/2 GR left the Bata 0230 after the Iron Bridge was blown. 2/9 GR rearguard at M.S. 10
  fought out 0430 with 27 casualties (bellers:p84)". This argues for `end` **1941-12-13T04:30** in place of 00:00 if `end` is meant as the end of contact.
- `def_units`: add **C_2_1GR** (90-strong remnant in line E of the road 12–13 Dec, bellers:p82) and note the 61 of 2/1 GR at Bt Penia with the Jat coy (bellers:p78; bellers:p85).
- `cut_off_men`: add "2/1 GR remnant (90) never received the withdrawal order and marched 24 mi round the enemy to the Kedah line by 1800 13 Dec (bellers:p84-86).
  Bt Penia group left after dark 13 Dec and was ambushed (bellers:p334). Leicesters saved about a quarter of 800 (bellers:p85)".

**S06 Alor Star / Sungei Kedah (B)**
- `def_units`: add **C_2_2GR** (the 28 Bde intermediate line: 2/9 GR at Alor Star, 2/2 GR to the E; bellers:p83; bellers:p86).
- `end` 18:00: confirmed. The line was being evacuated as the 2/1 GR party arrived "just before 1800" (bellers:p86).

**S07 Gurun (A/B)**
- `outcome_note`/`alt_ja`: add "Bellers: the blitz broke through the defile front at **0300** and reached Gurun by 0700; 28 Bde HQ attacked, BM killed (bellers:p91)". Keep 01:30 as the start of the attack.
- `def_units`: add **C_2_1GR; C_2_2GR; C_2_9GR**. 2/1 GR was about 250 strong and not engaged (bellers:p91).
- `cut_off_men`: "1 coy 2/9 GR (prasad:3632)" → add "rejoined with **70 men** six days later (bellers:p93)". Selby's rearguard column of **~1,000** came out through blown bridges
  between 1400 on 15 Dec and 0100 on 16 Dec (bellers:p92-94). The 2/9 GR carrier and mortar platoons lost all their vehicles (bellers:p93).

**S11 Kampar (B)**
- `notes`: add "Stokes Force (5/14 Pjb, 2/1 GR, 7 Mtn Bty) on the W flank at Temoh. 5/14 was attacked 0200–0500 on 3 Jan as rearguard after 15 Bde passed through at midnight (bellers:p106-108)".
  This could extend `end` to 1942-01-03T05:00, or the rearguard fight could become a sub-stand.

**S13 Trolak (B)**
- `alt_ja`/`notes`: add "Bellers: led by **15 medium tanks**. At the 5/2 Punjab mine '7 tanks knocked out and two hours' delay' (bellers:p116); start 0345 (bellers:p116)".
  JACAR (10 medium) and Kirby (3 knocked out) are the better figures; record Bellers' as the high value.

**S14 Slim River, 28 Bde (A)**
- `cut_off_men`: "2/1 GR (~800 est) lost; …" → **"2/1 GR ~300 marching, 250 missing, ~100 of these escaped the field but almost none rejoined (bellers:p116; bellers:p122)"**.
- `c_losses`: add "2/2 GR saved ~400, 2/9 GR ~300 after losing about half (bellers:p121); 2/1 GR strength on 6 Jan was 9 BO, 16 GO, 430 GOR (bellers:p116)".
- `notes`: add "2/1 GR caught in column of route near M.S. 71 at ~0730, 12 mi behind the front. The Div deploy order (received 0645, passed on 0650) put it on the road; 12 Bde had sent no warning
  (bellers:p117). A dozen tanks halted 10 min firing into the rubber and the battalion dispersed (bellers:p118). Halted by 155 Fd Regt near **M.S. 79** (bellers:p121-122)".
- `def_men_hi` 2400: consistent with 2/1 GR ~300 plus 2/2 GR and 2/9 GR at roughly 800 and 600 before the battle (doubling the survivors, bellers:p121). No change.

**S45 Adam Rd – Sime Rd – Thomson Rd (B)**
- `def_units`: add **C_2_2GR** (with "A Coy 2/1 GR"). It was under 53 Bde from 1100 on 14 Feb, filling the gap at the Thomson/Braddell Rd junction, and the move was unopposed (bellers:p138-140).
- `notes`: "cease-fire ordered for 1600 15 Feb; firing in this sector continued to **2100**" (bellers:p141).

**New stand candidate: Tapah rearguard, 3 Jan 1942 (C)**
- trunk axis, Tapah M.S. 37 and the bridge at M.S. 32½. start 1942-01-03T11:00, end 1942-01-03T16:00. def_units C_28BDE; C_2_1GR; C_2_9GR; one coy C_2_2GR; C_22MTN.
  Japanese: a working party, then about a company-plus with an outflanking move; no tanks. outcome **held** (withdrew to plan). c_losses: 1 wounded. j_losses: ~60 at the bridge ambush plus
  "many" on the killing ground (bellers:p110-112). This is a clean "prepared rearguard without tanks" case to set against S03 and S14.

## 2/12 FF (Condon)

**S01 Kota Bharu (A)**
- `outcome_note`: "Key ordered withdrawal from beaches at midnight" → add **"Condon: withdrawal ordered 1900 to a line through the KB pontoon bridge, reached 0200 9 Dec"** (condon:p352).
  The two times may refer to different orders. Keep both in `alt_ja`.
- `c_losses`: add "2/12 FF: B Coy ~30 lost (many drowned) in the failed Sabak counter-attack; Capt Medappa (A Coy) and Sub Shiraz Khan (C Coy) killed" (condon:p350-352).
- `notes`: "RAF evacuated airfield early afternoon (condon:p350); J crossed the Pengkalan Chepa at dusk against two 2/12 platoons on 1.5 mi of bank (condon:p351-352)".

**S02 Kota Bharu covering line (A)**
- `outcome_note`: add "dawn attack; further withdrawal ordered **0830** (condon:p354). The 2/12 HQ party (~40) was surrounded at Kisna Dua and broke out by bayonet charge (condon:p355)".
- `cut_off_men`: add **"2/12 FF at 140 on 10 Dec, back to ~700 by 12 Dec (condon:p356)"**: a measured rejoin rate (about 80% within 48 h).

**S20 Machang (B)**
- `def_units`: add **C_2_12FF** (brigade rearguard throughout; condon:p356-358).
- `outcome_note`: add "J patrols 12 Dec; main attack shortly after dawn **13 Dec** repulsed, Baluch counter-attack through Machang; position left the same day (condon:p356; condon:p358)".

**S21 Kuala Krai (B)**
- `def_units`: add C_2_12FF. Add "Pasir Gajah: dawn attack 16 Dec repulsed, 2/12 ~12 killed (condon:p357); 2/12 entrained at Kuala Krai 18 Dec (condon:p357)".
  This supports `start` 16 Dec and `conf` m in place of l.

**S18 Kuantan east bank (A)**
- `c_losses`: add "A Coy 2/12 FF destroyed: 27 survivors (7 + 20 who walked to Endau); its wounded and followers massacred at a road block 30 Dec (condon:p362-363)".
- `cut_off_men` "2 coys (~250 est)": confirmed as A Coy 2/12 FF plus a scratch Garhwali coy (condon:p362).
- `notes`: "J crossed the Balok and Nior night 29/30 Dec; first contact Bukit Tinggi 30 Dec (condon:p360); ferry destroyed evening 31 Dec (condon:p363)".

**S19 Kuantan airfield (A)**
- `end`: 1942-01-03T20:00 → **1942-01-04T03:00**. The dusk assaults began at about 1900 (condon:p365-367). Bn HQ held to 2100 (condon:p369), and the withdrawing parties were ambushed at the Gambang road
  defile at ~2300 on 3 Jan and in the early hours of 4 Jan (condon:p371-372). As an alternative, keep 20:00 and put the defile ambush in a sub-stand.
- `outcome_note`: "abandonment ordered 2 Jan" → add "**Condon: learnt the morning of 3 Jan**" (condon:p364). Assault 2 was "about one battalion" over the wire on a 200 yd front (condon:p367).
  D Coy was ordered off the defile shortly before the ambush (condon:p370).
- `c_losses`: "Cumming + 40 back (kirby1:4713)" → **"2/12 FF total 220 all ranks after Kuantan (incl. D Coy, not engaged) (condon:p372-373); the 40 are Sub Mehr Khan's party, which rejoined at Maran 5 Jan
  (condon:p371; condon:p373). Cumming was evacuated wounded by carrier (condon:p369)"**. The same correction applies to `units/strength_timeline.csv` (C_2_12FF 1942-01-03 = 40 → 220 on 1942-01-04).
- `j_losses`: add "42 dead counted at the Bde signal exchange (condon:p367); a Japanese general's claim of 1,000 casualties from shelling 31 Dec–2 Jan (hearsay, condon:p364)".

**S32 Layang Layang (A)**
- `end`: 1942-02-01T12:00 → **1942-02-01T17:00**. The contact at 1100 cost 2/12 FF ~20 men (condon:p379). The capitulation was decided "late into the afternoon" (condon:p380).
- `start`: add a note that 2/12 FF held a covering position N of Layang-Layang from the late afternoon of **26 Jan**, which the Japanese bypassed (condon:p377).
- `c_losses`: add "2/12 FF ~60 on 31 Jan, under 12 on 1 Feb; losses mainly straggling from exhaustion (condon:p378-380)".

**S40 Racecourse / Bukit Timah Rd (B)**
- `def_units`: add **C_5_11SIKH; C_2_12FF** (composite bn under Parkin, in Massy Force on 11 Feb and Tom Force on 12 Feb; condon:p383-384).
- `notes`: add "2 tanks probed down Bukit Timah Rd ~midday 12 Feb and withdrew when fired on; Australian artillery shelled the forward coys 12 Feb and again 13 Feb (condon:p384)".

**New stand candidate: Labis cutting ambush, 21 Jan 1942 (C)**
- trunk axis, a 600 yd cutting ~5 mi N of Labis. start 1942-01-21T16:30, end ~17:30. def_units C_22BDE; C_2_12FF (D Coy); a 25-pr battery. Japanese: a marching column
  with a small vanguard. outcome **held** (ambush), then D Coy (105) was lost to the brigade's overnight withdrawal (condon:p375-376). The culvert demolition failed. This is a useful
  "ambush then lost to own withdrawal" case.

**New stand candidate: Paloh / Kluang railway, 24 Jan 1942 (C, low priority)**
- 2/12 FF with 3 Garhwali coys held S of Paloh and drove the enemy back by artillery (one battery under command, two in support) (condon:p376-377).
