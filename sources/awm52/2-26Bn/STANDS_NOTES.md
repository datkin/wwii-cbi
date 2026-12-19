# Proposed changes to `analysis/stands/stands.csv` from the 2/26 Bn war diary (AWM52 8/3/26/7)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.7); see `analysis/stands/CHANGELOG_awm52_2-26.md` for every change, the options chosen and
the proposals not applied. The text below is the proposal as written.

These are proposals only: stands.csv has **not** been edited. Citations use `awm52-2-26:pNN` (PDF page numbers; see `README.md`
and `transcript.md`). Times are Malayan local time. Each item says **field: current → proposed**, followed by the evidence.
Priority: **A** = a fix to a number or time backed by the unit's own account; **B** = adding a unit or a note; **C** = a new stand candidate.
**Source weight:** the Nov–Jan logs are contemporary (typed daily, Jan log signed "1 Feb 42", awm52-2-26:p144). The Feb log is
near-contemporary (typed up at Changi from daily notes, p.169, p.184). Narratives 1–5 (pp.147–155, 159–163) were written at Changi by
28 Feb 42 (p.146). They are fuller, but they argue a case, and their casualty and kill figures are larger than the log's. Where the two
differ, the log figure is given first.

## Mainland

**S24 Batu Anam / Paya Lang (A)**
- `end`: 1942-01-19T00:00 → **1942-01-19T06:00**. This replaces an approximate coding: `notes` says "End time approximate". 2/26 got
  its orders at 0200 19 Jan, began withdrawing at 0400 along the Jementah rd, and finished at 0600 "without casualties"; the carriers
  "made slight contact when pulling out" (awm52-2-26:p136). D Coy 2/29 was in the column (2/29 App A: withdrawn 0300, awm52-2-29:p131).
  Duration 34 → 40 h.
- `def_units`: add **C_1_13FFR**. The day's main attack, 1200–1830 18 Jan, fell on "Fd Frontier Rifles" on 2/26's right, and they were
  pushed back; Batu Anam was "in enemy hands" by 2200 (awm52-2-26:p135-136).
- `notes`: add "2/26 relieved 2/30 at Fort Rose Estate (3 G/7 sq 8228, Bn HQ 822283) by 0830 18 Jan; perimeter L–R D Coy 2/29, C, B, D, HQ
  Coy rear; patrols and snipers from 1200, mortars 320° from Bn HQ 1700; Bn surrounded but not attacked (awm52-2-26:p135-136). Narrative:
  infiltration reached A Coy, which Bde had moved forward to an estate rd 2 mi behind without telling the CO (awm52-2-26:p147)".
- `c_losses`: (empty) → "**B Coy 2/26 (under 2/30, right fwd at the rly crossing) 5 killed 4 wounded 16–17 Jan; 2/26 nil in the withdrawal**"
  (awm52-2-26:p135; awm52-2-26:p136).
- `alt_ja`: add to the prisoner clause: "2/26 log records B Coy's 5 killed 4 wounded but no missing officer (awm52-2-26:p135)".
- `def_atk_guns` / `att_tanks`: no tanks were met by 2/26 (log silent); this is consistent with 2/4 A-Tk's "no tank contact" at Batu Anam.

**S46 Ayer Hitam north / Sembrong (B)**
- `notes`: add "2/26 was not in this position: 22–25 Jan it held 59–61 MP on the Ayer Hitam–Batu Pahat rd W of the X-rds, with C Coy 1 mi E
  on the Kluang rd from 2000 24 Jan; shelled 1500 25 Jan (1 killed, 5 wounded), mortared 1530–1800; withdrew 2000 by a track to 56 MP to
  avoid the shelled X-rds (awm52-2-26:p138-140)". `def_units` already excludes 2/26: keep.

**S33 Namazie Estate / MS 42–44 (A)**
- `start`: 1942-01-27T08:00 → **1942-01-27T15:00**. 08:00 is not tied to an event in Kirby, so treat it as inferred and flag the
  replacement. 2/26 was in position at 44 MP (the Rengam rd junction, 8½ mi SE of Ayer Hitam; sketch p.145) from 0230 26 Jan. Only air
  attack fell on 26 Jan, and the morning of 27 Jan was quiet. The first ground attack came at **1500** 27 Jan, from front and right,
  with LMG, rifles, rifle grenades and crackers (awm52-2-26:p140). JACAR: Sugiura unit broke into Simpang Renggam at 14:30 Malaya time.
  D Coy 2/29 has "strong enemy attack" at 1400 (awm52-2-29:p131). If you prefer the earliest of the three, use 14:00.
- `att_units`: J_5DIV → **J_5DIV;J_SUGIURA**, per the JACAR Simpang Renggam entry (see `../2-30Bn/README.md` (c)).
- `outcome_note`: add "2/26: withdrawal ordered 1700, began 1830, A and B Coys hard to disengage, a bridge blown behind C Coy; 41 MP + 1500 yds NE
  2300 27 Jan; 28 Jan A Coy contact 0700, enemy worked round to D and C (~2 h), then moved round the right towards 2/30 1330–1600; A Coy
  sent to 2/30 1600; 2/26 took over 2/30's position 1900, withdrew 1945, 30 MP 2400 after a 10-mile march" (awm52-2-26:p140-142;
  awm52-2-26:p149). Note: 30 MP (2/26 log) against "MS 31" in the current text (the 2/26 sketch is titled "31 mile", p.158).
- `c_losses`: (empty) → "**2/26: 6 wounded by air 26 Jan; 27–28 Jan not stated; D Coy 2/29 3 wounded 27 Jan**" (awm52-2-26:p140;
  awm52-2-29:p131). Leave it at that; 2/30's figures are already in `notes`.
- `j_losses`: (empty) → "**2/26 narrative claims est. 400 killed 28 Jan (awm52-2-26:p152); 2-in mortar 18 HE destroyed 2 MGs and 3 mortars
  (awm52-2-26:p151)**", conf low (narrative, Changi).
- `notes`: add "2/30's 'lachrymatory smoke' (16:40 28 Jan) = 2/26 narrative 'non-persistant throat and eye irritant form of gas' that forced back
  two 2/30 coys (awm52-2-26:p152); lessons sheet: choking gas in bakelite bombs on two occasions (awm52-2-26:p156)".
- Option (C): split Simpang Rengam 26–27 Jan (2/26 + D Coy 2/29 + Gordons) from Namazie 28 Jan. The log supports it, but S33 already spans
  MS 44–42, so a split is not needed.

**S48 Johore Bahru Causeway bridgehead (A)**
- `def_units`: C_22AUSBDE;C_2GORDON;C_2_26AIF;C_2_30AIF;C_2ASH → **drop C_2_26AIF** (or keep it with a note). 2/26 withdrew from 21¼ MP at
  2200 30 Jan with no contact, embussed at 13½ MP at 0130, and was **on the island at 14 MP Johore Bahru–Singapore rd (Kranji Creek) at 0330 31 Jan**
  (awm52-2-26:p143-144). It passed through the bridgehead and did not hold it. The 2/30 log has 2/30 at 19 MP at 2100 covering 2/26 (awm52-2-30, transcript): check C_2_30AIF the same way.
- `notes`: "Related: 27 Aus Bde repulsed attacks at Kulai 29 Jan" → point to the new stand below.

**NEW (C): 30 MP Ayer Hitam–Johore Bahru rd ("Kulai"), 29 Jan 1942**
| field | value |
|---|---|
| name | 30 MP Ayer Hitam–Johore Bahru rd (27 Aus Bde, 2/26 fwd) |
| axis | trunk |
| place | trunk road at 30 MP (2/26 sketch "31 mile"), 2/26 astride the rd, 2/30 and Gordons behind |
| lat, lon | ~1.71, 103.47 (interpolated between Simpang Rengam and Johore Bahru; check on the mosaic) |
| start | 1942-01-29T08:00 (C Coy contact; awm52-2-26:p142) |
| end | 1942-01-29T19:15 (withdrawal began; awm52-2-26:p142) |
| duration_h | 11 |
| def_units | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2GORDON;C_2_15FD |
| def_men_hi | 2600 (3 bns establishment, as S33) |
| def_men_basis | establishment; A Coy 2/26 'reduced to 56 all ranks' by bombing during the day (awm52-2-26:p154) |
| prep | hasty: arrived 2400 28 Jan after a 10-mile march (awm52-2-26:p142) |
| def_state | exhausted: "Tps very exhausted – lack of air support is causing many 'crack ups'" 28 Jan (awm52-2-26:p141) |
| att_units | J_5DIV |
| att_men_lo/hi | ~1 bn forming up at 1500 (awm52-2-26:p142); narrative "at least one Bde" (awm52-2-26:p155): leave blank or 900 |
| att_tanks | 0 (none recorded) |
| att_arty_note | mortars, MGs, an inf gun seen (narrative p.154); own arty broke up the 1500 forming-up |
| air | J bombing of A Coy (p.142); gas from aircraft over B Coy 1700 (narrative p.155) |
| flank_threat | none recorded (frontal attacks down the rd) |
| river_or_defile | n |
| demolition | none recorded |
| outcome | withdrew_ordered (order received 1800, "All Jap attacks were easily repulsed") |
| c_losses | log 6 killed 25 wounded (awm52-2-26:p142); narrative 12 killed 51 wounded or shocked (awm52-2-26:p155); +1 killed 1 wounded shelled at 27½ MP in the withdrawal |
| j_losses | est. 200 killed (log p.142); est. 500 (narrative p.155); D Coy captured 3 MGs (log) / 4 LMGs (narrative) |
| night | n |
| sources | awm52-2-26:p141-142;awm52-2-26:p153-155;awm52-2-26:p158;kirby1:5824-5825 |
| conf | m |
| notes | The one full-day defence by 2/26 on the mainland. 2/30 was in reserve to the rear (2/30 log 0850 29 Jan) and covered the withdrawal. The only withdrawal the enemy harassed (p.142). |

## Singapore Island

**S36 Kranji – Causeway sector (A)**
- `def_state`: fresh → **tired**. 2/26: on 8 Feb at 1600, 9 bombers hit Bn HQ (3 killed, ~12 wounded); from 1900 a 1-hour concentration on the
  forward coys (awm52-2-26:p174). On 9 Feb shelling at 0825 and an "exceedingly heavy barrage" from 1400 cost the forward coys 35 casualties, with
  "A & B Coys ... fairly heavy casualties" (awm52-2-26:p159; awm52-2-26:p174; awm52-2-26:p176). The CO also changed at 0745 that morning (below).
- `alt_ja` (start): add "**2/26 log: enemy landed on Kranji pier 2000 (awm52-2-26:p176); 2/30 log: 2100 on the 2/26 front**". JACAR (20:15) and the 2/26
  log both put the landing before Kirby's 21:00. Keep `start` unless editors prefer 20:15.
- `def_units`: add **C_2_4MG** (1 Pl 2/4 MG Bn under 2/26 command, guns by the Causeway firing across B Coy's front; awm52-2-26:p171; O.O. No 4 p.167).
- `def_men_basis`: add "2/26 A Coy reduced to 100 and B Coy to <60 during the night (awm52-2-26:p160)".
- `demolition`: add "**Yew Tee oil tanks blazing from ~1930 9 Feb, burning oil in a 16 ft drain blocked D Coy's move (awm52-2-26:p159; awm52-2-26:p176). Shell
  petrol depot near the Causeway: Bde ordered 2/26 to hold until it was blown, 'at 2300 hrs'; Engineers' truck lost, expected 0200 then 0400;
  blown 0430 10 Feb, and that was the zero hour for 2/26's withdrawal (awm52-2-26:p160; awm52-2-26:p176)**". 2/30 has its Woodlands Rd oil tanks blown
  ~05:30 (already in `notes`): same or separate demolition, unresolved.
- `outcome_note`: add the order sequence, which is the core of the 9/10 Feb withdrawal controversy. **1830 Bde: hold until the depot is blown; 2/26 and 2/30
  to move together under Oakes. 2400 Bde: new line Causeway–S. Peng Sua (713209) after the demolition. ~0300 Oakes "modified the original scheme": both
  bns back to Bt Panjang–Bt Mandai–Nee Soon rd, zero = demolition. 0430 demolition; A and B broke contact "without difficulty" through C Coy**
  (awm52-2-26:p160-161; awm52-2-26:p176; awm52-2-26:p178). 2/30 has Oakes reporting at ~0415 that landings on both flanks were driving his forward coys
  back. So the line actually taken was well S of the one Bde ordered at 2400, and that uncovered the Woodlands rd. Keep `end` 04:00; add "2/26
  0430" to `alt_ja` or `notes`.
- `c_losses`: (empty) → "**2/26: 35 casualties to shelling 9 Feb (narrative); A Coy to 100, B to <60 by 2400; D Coy left on the Kranji until ~1000 10 Feb,
  rejoined without loss** (awm52-2-26:p159-161; awm52-2-26:p178)".
- `notes`: add "SOS fired but no artillery DF; searchlights did not work; 2/4 MG opened ~20 min after the landing; a 2/30 battery fired a few rounds; mortar sec with C
  Coy fired 150 HE; one telephone repaired at A Coy (awm52-2-26:p160; awm52-2-26:p176). Lt Col R.F. Oakes took over from Lt Col A.H. Boyes 0745 9 Feb (log;
  narrative 0730) (awm52-2-26:p174; awm52-2-26:p159)".
- `att_arty_note`: add "2/26: 75 mm guns and large howitzers on the fwd coys 0825 9 Feb; ~50% duds in the 1900 8 Feb concentration (awm52-2-26:p174; awm52-2-26:p184)".

**S38 Bukit Panjang – Bukit Timah road (B)**
- `notes`: add "2/26 held Bt Mandai II–Bt Panjang village immediately E of the road from 1930 10 Feb (front 2000 yds, Bn HQ ~600x E of the village). 2200: 'Enemy
  broke through from the West at BT PANJANG in considerable strength. Tanks reported moving South along BT TIMAH (main) RD'; RAP truck captured near the rd;
  2/26 coys not in contact (awm52-2-26:p177-178; awm52-2-26:p161)". Confirms the 22:00 break and the tanks. Do not add 2/26 to `def_units`.

**S53 Mandai Rd – Woodlands Rd junction (B)**
- `notes`: add "27 Bde message 0844 11 Feb (Maj A.P. Garde) ordered JOVO (2/26) and PUBO (2/30) to recapture Bt Panjang, attack 1100, bn boundary track 759207–rd
  junc 744199 (awm52-2-26:p163). 2/26 (order 1000) instead withdrew S down the pipeline at 1015 and sent its 'I' Sgt to warn 2/30 (awm52-2-26:p179). 2 pls of
  A Coy 2/26 (Capt Beirne) fought out of an ambush at the pipeline and served under 2/30 until 1800 13 Feb (awm52-2-26:p162; awm52-2-26:p183)".

**S41 Holland Road arc (B)**
- `notes`: add "2/26 on Farrer Rd from 1245 12 Feb, with the Gordons and 22 Aus Bde on its left; Bn HQ moved 1630 13 Feb to NE of the Farrer–Holland Rd junction
  (awm52-2-26:p180-182)". This puts the 27 Bde sector next to the S41 arc.

**NEW (C): Farrer Rd – Tyersall (2/26 Bn, AIF perimeter), 12–15 Feb 1942**
This fills the gap that S45 `notes` mention (AIF perimeter not covered by a stand). It covers 2/26's sector only. 2/29's Bukit Besar – Pierce Rd sector (see
`../2-29Bn/STANDS_NOTES.md`) could be added to the same row.
| field | value |
|---|---|
| name | Farrer Rd – Tyersall (27 Aus Bde, AIF perimeter) |
| axis | singapore |
| place | W of Farrer Rd between Bukit Timah Rd and Holland Rd; Bn HQ on the hill N of Tyersall Palace, then NE of the Farrer–Holland Rd junction (sketch p.181) |
| lat, lon | ~1.317, 103.808 |
| start | 1942-02-12T12:45 (Bn moved into position; occupied 1400) (awm52-2-26:p180; awm52-2-26:p182) |
| end | 1942-02-15T20:30 (cease fire on code word FINISH; awm52-2-26:p184) |
| duration_h | 80 |
| def_units | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2GORDON |
| def_men_basis | not stated; 2/26 at about 3 coys until A Coy's 2 pls rejoined 1800 13 Feb (awm52-2-26:p183) |
| prep | hasty: dug in 1400–1800 12 Feb, among houses and gardens (awm52-2-26:p180; awm52-2-26:p182) |
| def_state | tired: 48 h without real food to 11 Feb, then a meal and six hours' rest 12 Feb with "an amazing effect" (awm52-2-26:p179-180) |
| att_units | J_5DIV (Bukit Timah rd axis; flag: attacker on this sector not identified by the diary) |
| att_tanks | none recorded on the 2/26 front |
| att_arty_note | shelling at intervals; Bn HQ and Gordons HQ 1800–1830 14 Feb "considerable casualties" (awm52-2-26:p183) |
| air | constant dive-bombing and MG of the fwd posns; Singapore City bombed (awm52-2-26:p182-184) |
| flank_threat | infiltration (snipers "in every house or tree", p.180); fighting at the Bt Timah–Farrer Rd junction on the right |
| river_or_defile | n |
| demolition | none |
| outcome | surrendered (held to the end: "Enemy have made no progress on this front since 12 Feb 42", p.184) |
| c_losses | "very few" / "few" / "a few", not totalled (awm52-2-26:p182-184) |
| night | n |
| sources | awm52-2-26:p180-184;awm52-2-26:p163 |
| conf | m |
| notes | 2/26 sees patrol clashes only; three 2-pdrs on Farrer Rd 14 Feb, one damaged (p.183). Shells that 'exploded by the sound of small arms fire' warning 15 Feb (p.184). |

**Not proposed as stands** (no clear start/end or outcome): the D Coy fight on the pipeline near the Singapore Dairy Farm, 11 Feb 1245 (2 killed, 10 wounded;
awm52-2-26:p179; awm52-2-26:p162). It could sit in S40's or S53's `notes`.

## Outcome questions (not to apply)

- **S33**: Narrative 2 says the Bn left Simpang Rengam "without the premature loss of a foot of ground" (awm52-2-26:p150). The log agrees that every 2/26 withdrawal
  18–31 Jan was ordered by Bde (pp.136–144). `withdrew_ordered` fits; no change.
- **S36**: the narrative says A and B Coys "held firm and no further penetration took place" until the planned demolition (awm52-2-26:p160). That fits
  `withdrew_ordered`. But the line taken (Bt Panjang–Bt Mandai) was not the line Bde ordered (Causeway–S. Peng Sua), so the withdrawal went further than ordered.
  Whether that is still `withdrew_ordered` is for the editors.

## Unit ids

All ids used above exist in `units/units.csv`: C_27AUSBDE, C_2_26AIF, C_2_30AIF, C_2_29AIF, C_1_13FFR, C_2GORDON, C_2_15FD, C_2_4MG, C_22AUSBDE, J_5DIV,
J_SUGIURA. **Missing**: none needed. Not given ids because unnamed: the "Dogra" unit that relieved 2/26 at 34½ MP (9–10 Jan) and the "Garwallas" who relieved it on
the Segamat–Tangkak rd (14 Jan) (awm52-2-26:p132-133). 2/3 Res MT Coy and 2/2 Res MT Coy (lorries 22 Jan, 31 Jan) are not in units.csv either; they are not needed for stands.

## Strength rows for `units/strength_manual.csv`

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_26AIF,1941-11-01,awm52-2-26:p38,add,862,reported,stated,h,"AF W.3008/3009 field return: 38 offrs (1 Lt-Col, 3 Maj, 8 Capt, 25 Lt, QM), 824 ORs incl 1st reinfs; W.E. 900 ORs, 78 deficit (awm52-2-26:p38; awm52-2-26:p58)",2/26 Bn
C_2_26AIF,1941-11-29,awm52-2-26:p54,add,833,reported,stated,h,"field return: 39 offrs, 794 ORs; 108 OR deficit on W.E. 900 (awm52-2-26:p54; awm52-2-26:p74)",2/26 Bn
C_2_26AIF,1941-12-13,awm52-2-26:p102,add,767,reported,stated,m,"field return: 733 ORs (W.E. 776, 46 deficit); 34 offrs from an undated W.3008 taken in page order (awm52-2-26:p102; awm52-2-26:p117)",2/26 Bn
C_2_26AIF,1941-12-20,awm52-2-26:p105,add,798,reported,stated,m,"field return: 764 ORs (W.E. 776, 15 deficit); 34 offrs, W.3008 date assumed from page order (awm52-2-26:p105; awm52-2-26:p121)",2/26 Bn
C_2_26AIF,1941-12-27,awm52-2-26:p108,add,805,reported,stated,m,"field return, last before contact: 770 ORs (W.E. 776, 12 deficit); 35 offrs, W.3008 date assumed from page order (awm52-2-26:p108; awm52-2-26:p125)",2/26 Bn
```
No battalion total is stated for Jan–Feb. Company figures (A Coy 56 on 29 Jan, p.154; A Coy 100 and B Coy <60 on 9 Feb, p.160) are in `strengths.csv` only.

## Rule-ledger evidence

- **R-C2-1 (fire support and orders by line or runner).** Strong 2/26 evidence. Kranji 9 Feb: lines "continually damaged by shelling" (p.176). The SOS
  signal produced no artillery DF; searchlights failed; MGs opened 20 min late (p.160). At 0300 10 Feb orders went by runner, and D Coy never got its withdrawal
  order: it stayed on the Kranji until ~1000 (p.161, p.178). The 27 Bde order timed 0844 11 Feb for an 1100 attack reached C Coy at 1130 (p.163). A patrol took
  7 h to carry a message to 2/30 on 10 Feb (p.161).
- **R-C2 (new, proposed R-C2-2): a change of command or a relief in the line costs ~a day of control.** Oakes took over at 0745 9 Feb, "a C.O. who had NOT been
  in the area a day" (p.161). The Composite Coy formed that afternoon "had NOT proved a success" (p.161). On 11 Feb "the CO, to whom even the Coy Comds were
  strangers" (p.163). Hypothesis: a unit whose commander changed within 24 h gets a C2 penalty, or a chance of a missed order per company.
- **R-BRG-1 / demolitions as triggers.** The withdrawal was keyed to a demolition, and the demolition was 5½ h late (planned 2300, blown 0430) after the
  Engineers' truck was lost (p.160, p.176). Burning oil from fired tanks was itself an obstacle: it blocked D Coy's move (p.159, p.176).
- **R-DISP-1 (dispersed men rejoin if the line halts).** 11 Feb: the battalion broke into at least five groups in the jungle (p.179). The GBD group
  (C Coy, 1 pl A, 1 pl B, part HQ) rejoined at 0645 12 Feb, ~14 h later (p.180). A Coy's 2 pls under 2/30 rejoined at 1800 13 Feb, ~54 h later (p.183).
  The line had halted, and nearly all returned. This fits the rule's 48 h figure.
- **R-WEAR-1 (cohesion and fatigue).** Log remarks track it day by day. "Morale of tps becoming poorer with each successive air attack" 26 Jan (p.140); "fifth withdrawal
  since 18 Jan" 27 Jan (p.141); "many 'crack ups'" 28 Jan (p.141). Yet the next day was the battalion's best defence (p.142). On the island, 48 h without food,
  then a meal and six hours' rest had "an amazing effect" (pp.179–180). So fatigue recovers fast with rest and food, and does not simply accumulate.
- **R-AIR-1.** Most 2/26 casualties outside the two big actions came from aircraft: 6 wounded 26 Jan (p.140); 3 killed and ~12 wounded 8 Feb (p.174); A Coy reduced
  to 56 on 29 Jan (p.154). The Japanese worked "union hours" (0830–1200, 1400–1700, p.156; "always took place at 0830 and 1400 hrs daily", p.144). This is
  usable as a daily air-attack schedule.
- **R-TIME-1.** Japanese ground attacks on 2/26 came at 1500 (27 Jan), 0700 (28 Jan) and 0800 (29 Jan). The landing came at 2000 (9 Feb). Every 2/26
  withdrawal was at night or dusk: 0400, 1700–2000, 2000, 1830, 1945, 1915, 2200, 0430 (pp.136–144, 176).
- **R-CUT-1.** 19 Jan: 2/26 was "surrounded" at Fort Rose with Batu Anam lost behind it, but the enemy "concentrated their attack on Indian tps"; the battalion
  withdrew without loss (p.136). An encirclement without a block on the route out does not cut a unit off; this supports the rule's requirement of a blocking
  force. 10 Feb: tanks on the Bukit Timah rd behind 2/26 (p.178) forced the next morning's withdrawal off the road, down the pipeline.
- **R-CBT-2.** 2/26 met no tanks in any position it held; Fort Rose (S24) is a no-tank case.
- **Withdrawal under contact (supports R-CBT-1 outcome costs).** Six ordered withdrawals in contact or surrounded, 19 Jan – 10 Feb, cost 0, 0, 0, 0, 1 killed + 1 wounded,
  and 0 casualties respectively (pp.136, 137, 140, 141, 142, 178). A planned night withdrawal from an intact line is almost free.
