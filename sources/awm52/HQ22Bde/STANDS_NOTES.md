# Proposed changes to `analysis/stands/stands.csv` from the HQ 22 Aust Inf Bde war diary (AWM52 8/2/22/9)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv`, `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md` (stands v0.11); see `analysis/stands/CHANGELOG_awm52_22bde.md` for every change, the options chosen and
the proposals not applied (X1 went into S39; the C2 perimeter was declined; S47 and S41 starts kept, questions open). The text below is the proposal as written.

These are proposals only. **Neither `stands.csv` nor `units/*` has been edited.** Citations use `awm52-22bde:pNN` (PDF page
numbers; see `README.md` and `transcript.md`). Times are Malayan local. Each item gives **field: current -> proposed**,
followed by the evidence.

Priority:
- **A**: a fix to a number or time, backed by the brigade's own log.
- **B**: adding a note, a unit or an alternative reading.
- **C**: a candidate new stand.

**Caveat for every item.** The Jan–Feb log is a typed fair copy made at Changi between mid-Feb and 26 Apr 1942 and signed by
J.G. Fairley (awm52-22bde:p79; awm52-22bde:p126; awm52-22bde:p167). It keeps the hours and grid references of a log kept at the
time, so it is a better time source than the battalions' reconstructions (2/18 Varley's "times cannot be guaranteed"; 2/20
Version B), but it is still a copy. App "B" (awm52-22bde:p149-158) is Taylor's retrospective, polemical account, so use it for
intentions and for what Div said, not for times.

## East coast

**S47 Mersing (A)**
- `demolition`: add "**22 Bde log: Mersing Br demolished 0500 24 Jan, a gap of 150 ft (awm52-22bde:p75)**". This agrees with 2/20's 0400 and 150 ft,
  and is against 2/18's 2300 23 Jan. Suggest a note that the brigade log and 2/20 agree on the early hours of 24 Jan.
- `outcome_note`: add "22 Bde: 21 Jan 1100, a pl of A Coy 2/20 (Lt Ramsbotham) ambushed a J party on the Mersing–Endau rd, killed 10 and drove the rest into minefields
  (awm52-22bde:p71); 22 Jan 0500, a J coy rushing the Mersing Br 'bait' was 'practically all destroyed', and the arty knocked out the J OP on Lalang Hill and a mountain bty
  (awm52-22bde:p72-73)". The current text has 2/18's "21 Jan 11:35". The brigade's **1100** is close enough that both refer to the same action.
- `notes`: add "EASTFORCE readjusted 1900–2300 22 Jan: 2/18 (less 1 coy), 20 Bty, A Tk tp and Bde HQ to Nithsdale; 2/20 stays in Mersing (awm52-22bde:p73-74)".
  This confirms the existing note that 2/18 was not in Mersing.
- `start` (B, question only): the current 18:00 18 Jan is coded. The brigade log's first contact on this stand's front is 1100 21 Jan, the Ramsbotham ambush (awm52-22bde:p71).
  The Endau contacts of 14–17 Jan (awm52-22bde:p64-67) belong to Endau Force, not the Mersing line. If `start` is meant as first contact at the Mersing line, propose
  **1942-01-21T11:00**. Flag it: this would replace a coded value.

**S31 Nithsdale (A)**
- `c_losses`: add "**22 Bde log: own 6 offrs + 86 ORs (awm52-22bde:p80); the casualty return gives 2/18 for all of 16–31 Jan as 6 offrs + 86 ORs = 92 (awm52-22bde:p99)**".
  This matches Kirby's 92 exactly. 2/18's own 98 is the outlier.
- `j_losses`: add "22 Bde: est. ~600, the J force at least one bn, 'based on pls counted on the road' (awm52-22bde:p80); low confidence".
- `notes` / `att_arty_note`: add "**20 and 60 Btys 2/10 Fd Regt: 900 rds 0300–0400, 2500 rds in the operation to 1900 27 Jan (awm52-22bde:p80-81)**".
- `start`: keep 00:15. The brigade gives contact at the S end of Joo Lye Estate at 0100 and the ambush sprung at 0300 (awm52-22bde:p80). Add this to the notes.
- `end`: keep 12:00. Orders to withdraw were sent to 2/18 at 0930 and the battalion was embussing at 67 Mile at 1130 (awm52-22bde:p81-82).

## Singapore Island

**S34 Sarimbun / NW beaches (A/B)**
- `alt_ja` (B): add "**22 Bde log: landings and attempted landings on the 2/20 front 2145–2300 8 Feb (awm52-22bde:p113); Taylor: six landings by 2300 (awm52-22bde:p152)**
  vs J crossing 22:30 and 18 Div ashore at 22:40 (jacar)". **Keep `start` at 22:30.** The brigade's 2145 is a fourth Australian time, after 2/19's 2030, 2/20's 2200 and 2/18's 2230.
  It is the only brigade-level time and falls 45 min before JACAR. Since start is not an "est" coding, put this in `alt_ja`.
- `att_arty_note` (A): add "**22 Bde log: enemy air from 0700; arty and mortar on 2/20, 2/18, 2/19 fwd areas 0745; Bde HQ, Ama Keng and Tengah shelled 0830; balloon at 717313 0915;
  intense over the whole area 1430 (awm52-22bde:p111-112)**". This settles the 2/18 (0700) against 2/20 ("early evening") question in favour of a morning start, consistent
  with JACAR's 07:30.
- `def_state`: add "22 Bde: all line communication with units out by 0015 9 Feb (awm52-22bde:p114); requests to HQ AIF from 1750 8 Feb for heavy harassing fire got no known
  response (awm52-22bde:p112); harassing fire required CRA sanction (Taylor, awm52-22bde:p150; GOC 7 Feb, awm52-22bde:p110)".
- `notes`: add "Bde estimate: one bde (6 bns) opposite the front, from the Ottley/Homer patrols (awm52-22bde:p111; awm52-22bde:p151); six bns ashore by midnight (awm52-22bde:p152)".
- `end` (B): the brigade gives **0730 9 Feb** as the decision to re-form at Bulim, with Adv HQ at Bulim at 0800 (awm52-22bde:p117), and **0600** as Taylor's forward HQ at 664192 with 30 Bty "less 8 guns" (awm52-22bde:p115-116).
  The current 10:00 fits a loose "last organised resistance" reading. Propose a note only, no change.
- `c_losses`: add "22 Bde return 8–15 Feb (whole island battle, not separable): 63 offrs (incl 2 RMOs), 1204 ORs, of which 663 missing (awm52-22bde:p159-160)".

**S35 Tengah – Bulim (B)**
- `outcome_note`: add "**22 Bde: decided at 0730 to re-form at Bulim (awm52-22bde:p117); at 0930 Capt Butler (Div LO) brought the GOC's order to counter-attack Ama Keng with 2/29, which was given at 1000 and
  cancelled 'shortly after' when the enemy were found at and E of the aerodrome (awm52-22bde:p117; awm52-22bde:p153); Bulim line orders 1300, occupied by 1600 (awm52-22bde:p118); 1500 GOC by phone: deny Bulim
  until 0600 10 Feb (awm52-22bde:p119)**". The current note has 2/29's "ordered 08:45, cancelled 12:10" and should keep it; the brigade's times are a second reading of the same events.
- `c_losses`: Assheton. **The brigade has no time**; the casualty list gives "Killed in action 9 Feb" (awm52-22bde:p159). There is no change between 1130 and ~1200.
- `def_men_basis`: add "**22 Bde: 'Bde strength at this time approx 500' (1300, Bulim; excl 2/29, Reserve Bn, Jind) (awm52-22bde:p118; Taylor awm52-22bde:p153)**".
- `def_units`: C_JINDISF is confirmed (the "Jind Regt" holding the aerodrome line, awm52-22bde:p117). Add **C_4ATKAUS** (15 A Tk Bty, awm52-22bde:p115-116). The JVE (Johore Volunteer Engineers) held the right of the Bulim line (awm52-22bde:p118), but there is no unit id (see below).
- `notes`: add "2/29 was ordered to the RV 665192 for 0100 (awm52-22bde:p114). The order reached it at 0145 (awm52-2-29), and Taylor met Pond at 0600 (awm52-22bde:p116), 'five hours later than anticipated' (awm52-22bde:p158)".
- `notes`: add "0530: Maj Davis and Capt Hence of 2/18 with a party reached Bde HQ and were placed forward of it, then with the Def Pl at the N end of Tengah aerodrome (awm52-22bde:p115)". This confirms 2/18's "Bn HQ to Tengah by misunderstanding ~0300" from the brigade side.
- `end`: keep 05:35 (2/29). The brigade has the Bulim line to be held until 0600 and 2/18's withdrawal complete at 0600 (awm52-22bde:p120-121), so the two are consistent.
- `j_losses`: add "22 Bde: 0630 10 Feb, ~1 J coy caught on the rd at Bulim by armd cars and carriers, ~100 casualties (awm52-22bde:p121); a claim".

**S37 Jurong Line (B)**
- `notes`: add "**22 Bde received the Div order for this line at 0001 10 Feb (BM from Div): deny Bulim until 0600, then a line with 12 Ind Bde from rd junc 707196 to rd junc 705167; Bde orders at 0145 put
  2/29, the Reserve Bn and 2/20 in line and 2/18 in reserve, with Bde HQ to Racecourse Village 777145 (awm52-22bde:p120)**".
- `notes`: add "**By ~0900 Div had sent Capt Morrison with a typewritten order for 22 Bde to take up a position forward of Reformatory Rd; at 1030 Div said it was not meant for immediate execution
  (awm52-22bde:p122). Taylor: 'At this time no unit of the 22 Bde was in the front line' (awm52-22bde:p154). 2/29 stayed with 12 Ind Bde; two coys of the Reserve Bn withdrew with the British Bn (awm52-22bde:p121; awm52-22bde:p126)**".
- `def_units`: C_22AUSBDE is listed, but the brigade's own record shows that only 2/29 (C_2_29AIF) and part of the Reserve Bn (C_ASRB) were actually in this line. Both are already listed. **Proposal: note that 22 Bde HQ and its own battalions (2/18 and the Merrett force) were in reserve or moving.** Do not remove C_22AUSBDE without the editor's decision.
- `def_men_basis`: Kirby's "22 Aus Bde ~1,100" can be compared with the brigade's own **~500 on 9 Feb (awm52-22bde:p118)**, 2/18 300 and Merrett 200 at 1000 10 Feb (awm52-22bde:p122). Add this to the notes.
- `alt_ja` / `end`: the brigade has the Div counter-attack order of 1530 10 Feb (three phases: to the Reformatory Rd line by 1800 10 Feb, Hill 733137 to Keat Hong by 0900 11 Feb, 704167 to 706195 by 1800 11 Feb). It was cancelled at 1600 and replaced by an order to occupy 733153 to 732140 (awm52-22bde:p123). This supports the current end of 15:00 as the time the line was given up in Div's mind.

**S41 Holland Road arc (A)**
- `start`: 1942-02-11T12:00 -> **1942-02-11T04:00** (Merrett's force attacked at 745141, awm52-22bde:p126), or **05:00** ("Enemy attacked Bde HQ" at 755129, held until dawn; counter-attack, enemy back to 758134 by 0700; awm52-22bde:p126; awm52-22bde:p125).
  The current 12:00 has no note in the row and looks like a coded value (probably from Kirby's narrative). **Flag: this replaces an apparently coded start.** If the stand is defined from the X Bn disaster at 0300 instead, see the new stand X1 below and keep the two separate.
- `end`: keep 23:00 (2/18). The brigade has Div's permission to withdraw at 2030, the withdrawal beginning at 2230, and completion at 0145 13 Feb (awm52-22bde:p133-134). Add this to the notes.
- `def_men_lo/hi` (B): the brigade's own figures are "approx 400" at 1900 11 Feb (awm52-22bde:p130) and "approx 600" at 1900 12 Feb (awm52-22bde:p133), for 22 Bde infantry under command. The current
  1,100 counts D Coy 2/29, 2/4 MG and Robertson's force. Propose **def_men_lo 600** (the brigade's ~400–600 plus ~200 of 2/4 MG and Gordons elements), keeping hi at 1,100, with the note.
- `def_units`: add **C_2GORDON** (2 Gordons in the assembly area at 780121 from 2000 11 Feb, and consulted on the withdrawal; awm52-22bde:p131; awm52-22bde:p134), **C_44BDE** (holding rd junc 756126 S along
  Reformatory Rd, awm52-22bde:p127; it withdrew from Buena Vista Rd 13 Feb), and **C_4ATKAUS** (15 A Tk Bty, awm52-22bde:p124). C_MERRETT can also be added (awm52-22bde:p126).
- `outcome_note`: add "**22 Bde: 0700 12 Feb Brig Taylor handed command to Lt-Col Varley (awm52-22bde:p131); 1130 armd car det immobilised 13 J trucks and a recce car at 756125 (awm52-22bde:p131); 1430 J took 761126, 1800 760131
  (awm52-22bde:p132); 1830 standing patrol on Hill 160 (761126) lost half its strength and CO 2/4 MG wounded (awm52-22bde:p133)**".
- `alt_ja`: add "J 18 Div left wing on Hill 160 (2 km WNW of Bukit Timah) the night of 10 Feb (jacar) vs 22 Bde: 761126 taken by the enemy at 1430 12 Feb and found strongly held at 1830 (awm52-22bde:p132-133)".
  These are not necessarily the same hill. Suggest it as a point to check on the map.
- `notes` (R-C2): "**At 0030 13 Feb the GOC phoned to ask why the brigade had withdrawn, although Div had given permission at 2030 (awm52-22bde:p133-134)**".

**S45 (B, scope note only)**
- `notes`: the existing note says the AIF perimeter is "not covered by a stand". The brigade log gives what a stand would need (see C2 below): Bde HQ at House 796113 from 0100 13 Feb; 2/18, 2/20, 2/4 MG, 2 Gordons and 2/19 (792107–794105 from 1100 13 Feb);
  strength ~900 at 1900 13 Feb; all firing ceased at 2030 15 Feb (awm52-22bde:p134-138). Taylor's App B gives the AIF perimeter of 5 commands ready by 1900 13 Feb (awm52-22bde:p156-157).

## New stand candidates (C)

**X1: X Bn at Jurong Trig, night 10/11 Feb**
- start 1942-02-11T00:15 (in position, awm52-22bde:p144); end 1942-02-11T03:40 (A Coy down to 27, "no trace of B Coy", awm52-22bde:p145)
- def_units C_XBN; def_men ~450 (3 coys of ~150 from ~550 fit men, awm52-22bde:p140)
- att_units: J_18DIV (the regiment is not given in the diary; if JACAR puts 55 Inf W of Bukit Timah on the 11th, use J_55INF only on that evidence)
- outcome **broken**: attacked at 0300 from the E, N and NW with SA, grenades and mortars; a petrol dump fired; Bn HQ overrun; the battalion dispersed in parties to the Malay Regt, GBD and the Botanical Gardens (awm52-22bde:p144-148)
- night y; prep hasty (no patrols, no line communications, only runners; occupied in darkness; A Coy had one map, awm52-22bde:p143-144)
- All four fields (start, end, units, outcome) are known. Taylor's view of the order: "it looked like murder" (awm52-22bde:p154-155).

**C2: AIF Holland Rd – Buena Vista perimeter (22 Bde sector)**
- start 1942-02-13T01:00 (Bde HQ at House 796113; withdrawal complete 0145, awm52-22bde:p134); end 1942-02-15T20:30 ("ALL FIRING CEASED", awm52-22bde:p138)
- def_units C_22AUSBDE; C_2_18AIF; C_2_19AIF; C_2_20AIF; C_2_4MG; C_2GORDON; C_2_10FDCOY (minefield on 14 Feb, awm52-22bde:p135)
- def_men ~900 (1900 13 Feb, awm52-22bde:p135)
- att_units J_18DIV
- outcome **surrendered** (capitulation; held at the time of the cease-fire, with patrol actions and shelling on 14–15 Feb, awm52-22bde:p135-138)
- As with S45, treat it as censored in any duration fit.

## Outcome questions (not to apply)

- **S37**: `withdrew_ordered`. The brigade record supports Kirby's account of a line given up piecemeal by misread orders. For 22 Bde the "withdrawal" was a Div order (0001 10 Feb) to *form* the line, followed within hours by
  Div orders to go forward of it (awm52-22bde:p120-123). One question is whether 22 Bde belongs in this stand at all.
- **S35**: `withdrew_ordered`. The brigade log shows the withdrawal to Bulim was **Taylor's decision at 0730**, against a GOC order to counter-attack (0930). The GOC later said that Taylor had "acted without orders" (awm52-22bde:p154).
  "withdrew_ordered" is right only for the 2/29 (ordered by Brigade). For the brigade it was a withdrawal on the commander's own initiative. This needs an editor's decision.
- **S41**: `held`. The brigade gave up 761126 and 760131 on 12 Feb and withdrew with Div permission at 2230 (awm52-22bde:p132-133). "Held then withdrew by plan" is consistent, but the line was not intact at the end.

## Unit ids

All the ids used above exist in `units/units.csv`. **Missing ids:**
- **Johore Volunteer Engineers (JVE)**: on the right of the Bulim line 9–10 Feb (awm52-22bde:p118; awm52-22bde:p120). C_JOHOREMF (Johore Military Forces) is not the same unit.
- **2/2 Reserve MT Coy AASC**: carried 2/19, 2/20 and X Bn (awm52-22bde:p67; awm52-22bde:p78; awm52-22bde:p141). It is a transport unit and optional.
- **Ordnance Field Park detachment** (2 offrs and 100 ORs reinforcing 2/20 on Hill 90, 13 Feb; awm52-22bde:p135). Optional.
- **ENDAU FORCE** (Maj A.E. Robertson: C Coy 2/20 and D Coy 2/19, 8–18 Jan; awm52-22bde:p61). Needed only if an Endau stand is ever made.
- Note, not a missing id: the note on **C_MERRETT** reads "Lt-Col Merrett (2/26 Bn)". The diary has Maj Merrett ("Merritt") of 2/20 Bn, commanding a composite 2/19–2/20 force (awm52-22bde:p122-124). This was not edited.

## Rows for `units/strength_manual.csv` (action=add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_22AUSBDE,1942-02-09,awm52-22bde:p118,add,500,reported,approx,m,"'Bde strength at this time approx 500' (1300, Bulim), the 22 Bde infantry re-formed from stragglers; excl 2/29, Reserve Bn, Jind; Taylor 'approx five hundred strong' (awm52-22bde:p153)",22 Aust Inf Bde
C_2_18AIF,1942-02-10,awm52-22bde:p122,add,300,reported,stated,m,"'2/18 Bn (300 strong)' in the 1000 Bde orders",2/18 Bn
C_MERRETT,1942-02-10,awm52-22bde:p122,add,200,reported,stated,m,"'2/19 Bn-2/20 Bn (200 strong) under Comd Maj Merritt and Capt Cousens'",2/19-2/20 Bn (Maj Merritt)
C_2_18AIF,1942-02-10,awm52-22bde:p123,add,150,after_loss,stated,m,"1700 orders: '2/18 Bn (150 strong) reserve'; part detached during the move to Reformatory Rd",2/18 Bn
C_XBN,1942-02-10,awm52-22bde:p140,add,450,reported,approx,m,"formed at GBD from ~550 fit men of 22 Bde: 3 coys of 4 pls, approx 150 each",X Bn
C_2_18AIF,1942-02-11,awm52-22bde:p126,add,150,reported,stated,m,"0445: 'withdraw Bn (150 strong) to vicinity Bde HQ'",2/18 Bn
C_22AUSBDE,1942-02-11,awm52-22bde:p130,add,400,reported,approx,m,"'Strength 22 Aust Inf Bde as at 1900 hrs 11 Feb approx 400'",22 Aust Inf Bde
C_22AUSBDE,1942-02-12,awm52-22bde:p133,add,600,reported,approx,m,"'Strength 22 Bde as at 1900 hours - approx 600'",22 Aust Inf Bde
C_22AUSBDE,1942-02-13,awm52-22bde:p135,add,900,reported,approx,m,"'Strength 22 Bde as at 1900 hours - approx 900' (stragglers rejoined from GBD)",22 Aust Inf Bde
C_22AUSBDE,1942-03-01,awm52-22bde:p162,add,2334,reported,stated,h,"POW Changi daily strength 111 offrs 2223 ORs (Bde HQ and 3 bns)",22 Aust Inf Bde
```
Casualties are not strengths, but they could be added as notes or as `after_loss` context: 16–31 Jan 22 offrs + 461 ORs = 483 (awm52-22bde:p99); 8–15 Feb 63 + 1204 = 1267; campaign 1750 (awm52-22bde:p160).
The weekly returns of HQ 22 Aust Inf Bde itself (8–9 offrs, 91–105 ORs, Nov–Dec 1941) are in `strengths.csv`. They are probably not needed in strength_manual.

## Rule-ledger evidence

- **R-C2-1 (communications and C2 delay):** all lines to the battalions were out by 0015 9 Feb (awm52-22bde:p114). Harassing fire went through the CRA; requests from 1750 8 Feb got no action (awm52-22bde:p112; awm52-22bde:p150).
  2/29 was ordered to an RV for 0100, got the order at 0145 and arrived about 0600 (awm52-22bde:p114; awm52-22bde:p158). The X Bn had no line and used runners only (awm52-22bde:p144).
- **R-C2-2 (order churn and improvised command):** on 10 Feb Div issued four orders in 16 h: 0001, ~0900 (withdrawn 1030), 1530, and 1600 (awm52-22bde:p120-123). Taylor handed over to Varley at 0700 12 Feb (awm52-22bde:p131). X Bn and Merrett's force were improvised (awm52-22bde:p140; awm52-22bde:p122).
  The GOC queried a withdrawal he had authorised (awm52-22bde:p133-134).
- **R-DISP-1 (dispersal and straggler return):** 663 of 1204 OR casualties for 8–15 Feb were "missing" (awm52-22bde:p160). Brigade strength went ~500 (9 Feb), ~400 (11 Feb), ~600 (12 Feb), ~900 (13 Feb) as stragglers came back via GBD
  (awm52-22bde:p118; awm52-22bde:p130; awm52-22bde:p133; awm52-22bde:p135; awm52-22bde:p121). A false report put "2000 tps of 22 Bde" at the Anzac Buffet (awm52-22bde:p119-120).
- **R-TIME-1 (night actions):** the landings were at night (2145–2300). The X Bn was attacked at 0300, Merrett at 0400 and Bde HQ at 0500 on 11 Feb (awm52-22bde:p113; awm52-22bde:p144; awm52-22bde:p126).
- **R-AMB-1 (ambush):** Nithsdale, a box ambush with 2 btys, 900 rds in the first hour, est. ~600 J casualties against 92 own (awm52-22bde:p80-81). At Mersing on 21 Jan, 10 killed (awm52-22bde:p71).
  At Bulim on 10 Feb, armd cars and carriers caused ~100 (awm52-22bde:p121). On 12 Feb an armd car immobilised 13 trucks (awm52-22bde:p131).
- **R-BRG-1 (bridges and demolitions):** the Mersing Br was blown at 0500 24 Jan with a 150 ft gap (awm52-22bde:p75). Kahang plus 9 bridges and 10 blocks on 25 Jan (awm52-22bde:p76). The Kota Tinggi bridges went at 0145–0200 30 Jan; Tebrau at 0315 31 Jan (awm52-22bde:p86; awm52-22bde:p97).
- **R-WEAR-1 (wear):** battalions were ~200 strong on 10 Feb (Taylor, awm52-22bde:p154). Taylor's own exhaustion led to the handover (awm52-22bde:p131).
- **R-FOG-1 (fog of war):** the 1730 16 Jan false landing report caused the Endau Br to be blown (awm52-22bde:p66). Merrett's force fired on Indian troops thinking they were Japanese (awm52-22bde:p126). Bde HQ was shelled out of its Jurong Rd site (awm52-22bde:p121).
- **R-AIR-1:** the J balloon at 717313 had "excellent observation of the Bde area" on 8 Feb (awm52-22bde:p112). The RMO of X Bn was hit by a dive bomber (awm52-22bde:p142).
