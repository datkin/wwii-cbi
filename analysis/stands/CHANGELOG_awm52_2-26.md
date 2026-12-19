# Stands table: changes from the 2/26 Bn AIF war diary (2026-12-19)

Applies the proposals in `sources/awm52/2-26Bn/STANDS_NOTES.md` (AWM52 8/3/26/7, 2/26th Australian Infantry Battalion war diary,
Nov 1941 - Feb 1942) to `stands.csv`, adds one new stand (S54, 30 MP trunk road, 29 Jan), and adds the battalion's strengths to
`units/strength_manual.csv`.

**Conventions.**
- Citation: `awm52-2-26:pNN` for RCDIG1024384 (PDF page numbers; see `sources/awm52/2-26Bn/README.md`). Cross-references keep their
  own forms: `awm52-2-29:pNN`, `awm52-2-30:pNN`, `awm52-2-18:pNN`, and the 25th Army summary to 31 Jan as `jacar:C14110757300@0820`
  (Simpang Renggam, 27 Jan) and `jacar:C14110757400@0823` (Sedenak - Kulai, 30 Jan). Every citation used in a changed field was also
  appended to that stand's `sources` (the 2/29, 2/18 and older JACAR cites were already there).
- **Reliability.** The November-January logs are contemporary: typed daily on A.F. C.2118 and initialled; the January log is signed by the
  Adjutant with a manuscript '1 Feb 42' (p.144). The February log (pp.171-184) could not have been forwarded and was very probably typed at
  Changi from daily notes (p.169; p.184); it is written day by day and is treated as near-contemporary. Narratives 1-5 (pp.147-155,
  159-163) were written at Changi by 28 Feb 42 (covering letter, p.146): they add detail but argue a case (morale; the 9 Feb change of CO)
  and give larger casualty and kill figures than the log. **The log is used for times and figures; narrative variants are recorded
  beside them** (S33, S36, S54).
- **Times.** Malayan local time (the diary uses it). Two times changed, both replacing codings (below); `duration_h` recomputed for both
  (S24 34 -> 40 h, S33 37 -> 30 h), rounded half-to-even. S54's duration is 11 h (11.25).
- "Add" proposals were appended with "; " (`def_units`, `att_units` and `sources` with ";"); nothing was removed or rewritten. In the
  table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...".
- **Diary against JACAR.** Three conflicts, all put in `alt_ja` with the existing values kept or set from the diary's log: S24 (J has the
  British withdrawal from the afternoon of 18 Jan; the 2/26 log has the battalion surrounded but not attacked until it left at 04:00-06:00
  19 Jan; J's time fits 1/13 FFR on 2/26's right, pushed back 17:00-22:00), S33 (J broke into Simpang Renggam 14:30 and was attacked at
  milestone 49 in the night 26/27; the 2/26 log has a quiet night, dawn shelling and the first ground attack at 15:00) and S36 (2/26 log
  landing 20:00, 2/30 log 21:00, J 20:15, Kirby 21:00: here the diaries side with J against Kirby; start kept). No field was
  overwritten on a JACAR conflict. The S24 prisoner question (J took 'an officer of B Coy 2/26' on 16 Jan) gains the 2/26 log's B Coy
  losses (5 killed 4 wounded, no missing officer).
- **Values replaced because they were codings, not stated times:** (1) S24 `end` 1942-01-19T00:00 -> 06:00. The row's `notes` said
  'End time approximate; withdrawal decided evening 18 Jan' and its `alt_ja` 'end coded 19 Jan 00:00'; the 2/26 log has orders at
  02:00, the withdrawal 04:00-06:00, the carriers in contact as they pulled out at first light (p.136). (2) S33 `start` 1942-01-27T08:00
  -> 15:00. The row cites only a Kirby sentence range and no hour, so 08:00 is the Method's 'morning' coding; the 2/26 log has the first
  ground attack at 15:00 (p.140). Both flagged in `notes`.
- **Not replaced:** S36 `def_state` 'fresh' (proposed: tired). 'fresh' is a coding (no source word in the row), but the diary's evidence
  is not clear for fatigue: the log has the troops 'greatly refreshed and morale very high' on 3 Feb and 'in good spirits' on 6 Feb
  (p.172; p.173), after nine days off the line; the 8-9 Feb bombing, shelling and the change of CO are losses and command friction, now
  recorded in `c_losses`, `def_men_basis` and `notes`, not fatigue. Kept 'fresh', with the reason in `notes`.
- The text is kept ASCII, like the rest of `stands.csv` ("1/2", "-", ">="). Only the nine changed rows and the new S54 row differ in a
  diff of `stands.csv`.
- `outcome`: no proposal touched an existing `outcome`; none changed. S54's `outcome` is new (withdrew_ordered). The notes' two outcome
  questions (S33, S36) are in section 3.
- Unit ids added: C_1_13FFR (S24 `def_units`), C_2_4MG (S36 `def_units`), J_SUGIURA (S33 `att_units`); S54 uses C_27AUSBDE, C_2_26AIF,
  C_2GORDON, C_2_30AIF, C_2_15FD, J_5DIV and J_SUGIURA. All exist in `units/units.csv`; none missing. Not given ids (named in the diary,
  not in `units.csv`, not needed for stands; `units.csv` not edited): the Dogra unit that relieved 2/26 at 34 1/2 MP (9-10 Jan), the
  'Garwallas' on the Segamat - Tangkak rd (14 Jan), 2/2 and 2/3 Reserve MT Coys, and 2 AIF G.B.D.

**Options chosen** (where the notes offered a choice or were loose): S24 `end` 06:00 (withdrawal complete and the carriers' contact at
first light) rather than 04:00 (withdrawal began), with 04:00 in `notes`; S33 `start` 15:00 from the contemporary log rather than the
earliest of the three (14:00, D Coy 2/29, a log written from memory), with 14:00, the narrative's hour of shelling before 15:00, and J
14:30 recorded; S24 `c_losses` dates B Coy's loss to its time under 2/30 (from 20:00 15 Jan, p.133) rather than '16-17 Jan', which
the log does not state; S36 landing times in `alt_ja` as proposed, start kept; S36 `end` kept 04:00 with 2/26's 04:30 in `notes`; S53
`notes` take the 11 Feb D Coy fight near the Dairy Farm (12:45, 2 killed 10 wounded), which the notes left for S40 or S53, because
it was the same withdrawal as 2/26's part in S53; S48 `def_units` not changed (see section 3); new stand S54 added (end of section 1); the
Farrer Rd - Tyersall candidate not added (section 3), its facts in S45 `notes`.

**Totals.** 37 field changes in 9 existing stands (S24, S33, S36, S38, S41, S45, S46, S48, S53; 9 of them are the `sources`
additions and two the recomputed `duration_h`), plus 1 new stand, S54. Two times changed (S24 end, S33 start), two durations (S24 34 ->
40 h, S33 37 -> 30 h). Five `strength_manual.csv` rows (section 2). Rule ledger: evidence appended to R-TIME-1, R-CBT-1, R-CBT-2,
R-CUT-1, R-BRG-1, R-AIR-1, R-WEAR-1, R-C2-1 and R-DISP-1, with proposed parameters in Notes for R-CBT-1, R-AIR-1, R-WEAR-1 and
R-C2-1; one new row R-C2-2 (change of commander), status hypothesis. Logistics findings appended to `docs/design/logistics-evidence.md`
(all seven sections). `analyse.py`: outcomes 33 withdrew_ordered of 54; median 28 h, quartiles 12 / 28 / 51.5 -> 11.75 / 28 / 51.25
(printed IQR 12-51), all from the new S54 (without it unchanged); tank/AT split and 'broken at night' unchanged; attacker strength
known 22 -> 23 of 54; `alt_ja` 23 -> 24, `c_losses` 33 -> 37, `j_losses` 27 -> 29; `STANDS.md` is now v0.7.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S24 | end | 1942-01-19T00:00 | 1942-01-19T06:00 | awm52-2-26:p136 | old 00:00 was a coding (notes 'End time approximate; withdrawal decided evening 18 Jan'; alt_ja 'end coded 19 Jan 00:00'); 2/26 orders 02:00, withdrawal 04:00-06:00, carriers in contact when pulling out at first light (awm52-2-26:p136); contemporary Jan log |
| 2 | S24 | duration_h | 34 | 40 |  | end changed (40 h, rounded half-even as in the column) |
| 3 | S24 | def_units | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2_29AIF | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2_29AIF;C_1_13FFR | awm52-2-26:p135-136;awm52-2-26:p147 | main attack of 18 Jan fell on the FFR on 2/26's right (log p135-136); named 1/13 F.F.Rs in Narrative 1 (p147); id exists in units.csv |
| 4 | S24 | c_losses | (empty) | B Coy 2/26 (under 2/30 from 20:00 15 Jan, awm52-2-26:p133) lost 5 killed 4 wounded before the 18 Jan relief (awm52-2-26:p135); 2/26 none in the 04:00-06:00 withdrawal 19 Jan (log, awm52-2-26:p136; Narrative 1: one casualty en route at Bukit Siput, awm52-2-26:p147) | awm52-2-26:p133;awm52-2-26:p135;awm52-2-26:p136;awm52-2-26:p147 | field was empty |
| 5 | S24 | alt_ja | end: J has the withdrawal beginning in the afternoon of 18 J… (kept) | + prisoner: the 2/26 log records B Coy's 5 killed 4 wounded under 2/30 but no missing officer (awm52-2-26:p135); end: 2/26 log withdrawal 04:00-06:00 19 Jan (awm52-2-26:p136), end now 06:00; J's withdrawal from the afternoon of 18 Jan fits 1/13 FFR on 2/26's right, pushed back 17:00-22:00 18 Jan (awm52-2-26:p135-136), not 2/26, which was surrounded but not attacked until it left | awm52-2-26:p135;awm52-2-26:p136;awm52-2-26:p135-136 | JACAR prisoner clause; J's withdrawal time compared with 2/26 (fields kept) |
| 6 | S24 | notes | End time approximate; withdrawal decided evening 18 Jan.; D … (kept) | + end 06:00 19 Jan (was 00:00, a coding of Kirby's 'withdrawal decided evening 18 Jan'): 2/26 orders 02:00, withdrawal began 04:00 along the Jementah rd, completed 06:00 'without casualties', carriers 'made slight contact when pulling out' at first light (awm52-2-26:p136; contemporary Jan log); 2/26 relieved 2/30 at Fort Rose Estate (3 G/7 sq 8228, Bn HQ 822283) by 08:30 18 Jan; perimeter L-R D Coy 2/29, C, B, D, HQ Coy rear; patrols and snipers from 12:00, mortars 320 deg from Bn HQ 17:00; the main attack 12:00-18:30 fell on the 'Fd Frontier Rifles' (1/13 FFR, Narrative 1) on 2/26's right, who were pushed back; Batu Anam 'in enemy hands' by 22:00; Bn surrounded but not attacked (awm52-2-26:p135-136; awm52-2-26:p147); Narrative 1 (Changi, Feb 42): infiltration reached A Coy, which Bde had moved forward to an estate rd 2 mi behind without telling the CO (awm52-2-26:p147); 2/26 met no tanks here | awm52-2-26:p136;awm52-2-26:p135-136;awm52-2-26:p147 |  |
| 7 | S46 | notes | Good-defence example: concealment defeated air observation.;… (kept) | + 2/26 Bn was not in this position: 22-25 Jan it held 59-61 MP on the Ayer Hitam - Batu Pahat rd W of the X-rds, C Coy 1 mi E on the Kluang rd from 20:00 24 Jan; shelled 15:00 25 Jan (1 killed, 5 wounded), mortared 15:30-18:00; withdrew 20:00 by a track to 56 MP to avoid the shelled X-rds (awm52-2-26:p138-140) | awm52-2-26:p138-140 | 2/26 not at Sembrong; def_units already excludes it (kept) |
| 8 | S33 | start | 1942-01-27T08:00 | 1942-01-27T15:00 | awm52-2-26:p140 | old 08:00 had no stated hour (Kirby range only; the 'morning' coding of the Method); first ground attack 15:00 (contemporary log, awm52-2-26:p140); variants 14:00 (D Coy 2/29, from memory) and J 14:30 recorded |
| 9 | S33 | duration_h | 37 | 30 |  | start changed (30 h, rounded half-even as in the column) |
| 10 | S33 | att_units | J_5DIV | J_5DIV;J_SUGIURA | jacar:C14110757300@0820 | JACAR: the Sugiura unit (21 Bde) broke into Simpang Renggam 27 Jan (jacar:C14110757300@0820); id exists in units.csv |
| 11 | S33 | outcome_note | 2/26 held off attacks at MS 44, withdrew after dark 27th; br… (kept) | + 2/26 log: withdrawal ordered 17:00 27 Jan, began 18:30, A and B Coys hard to disengage; at 41 MP + 1,500 yds NE 23:00; Narrative 2: a bridge blown behind C Coy once all coys had crossed (awm52-2-26:p149); 28 Jan A Coy contact 07:00, the J moved round to D and C Coys (~2 h), then round the right towards 2/30 13:30-16:00; A Coy sent to 2/30 16:00; 2/26 took over 2/30's position 19:00, withdrew 19:45 and reached 30 MP at 24:00 after a 10-mile march (awm52-2-26:p140-142); the 2/26 log has 30 MP, not 'MS 31' (its sketch is titled '31 mile', awm52-2-26:p158) | awm52-2-26:p149;awm52-2-26:p140-142;awm52-2-26:p158 |  |
| 12 | S33 | c_losses | (empty) | 2/26: 6 wounded by air 26 Jan (awm52-2-26:p140); 27-28 Jan not stated in the log; Narrative 2: the 27 Jan break made 'without loss' (awm52-2-26:p150); D Coy 2/29 3 wounded 27 Jan (awm52-2-29:p131); 2/30 figures in notes | awm52-2-26:p140;awm52-2-26:p150;awm52-2-29:p131 | field was empty |
| 13 | S33 | j_losses | (empty) | 2/26 claims (Changi narratives, low confidence): est. 400 killed 28 Jan (awm52-2-26:p152); a 2-in mortar's 18 HE destroyed 2 MGs and 3 mortars 28 Jan (awm52-2-26:p151) | awm52-2-26:p152;awm52-2-26:p151 | field was empty; narrative claims marked low confidence |
| 14 | S33 | notes | D Coy 2/29 with 2/26 near Rengam, 25-27 Jan; 'strong enemy a… (kept) | + start 15:00 27 Jan (was 08:00, a coding: Kirby gives no hour): 2/26 at 44 MP (the Rengam rd junction, 8 1/2 mi SE of Ayer Hitam; sketch awm52-2-26:p145) from 02:30 26 Jan; only air attack on 26 Jan; dawn shelling and low-flying aircraft 27 Jan; first ground attack 15:00 27 Jan from front and right with LMG, rifles, rifle grenades and crackers (contemporary log, awm52-2-26:p140); variants: Narrative 2 has an hour's shelling before the 15:00 attack (awm52-2-26:p149), D Coy 2/29 a 'strong enemy attack' at 14:00 (awm52-2-29:p131; Jan-Feb log from memory), JACAR 14:30 (alt_ja); gas: 2/30's 'lachrymatory smoke' (16:40 28 Jan) = Narrative 3 'non-persistant throat and eye irritant form of gas' that forced back two 2/30 coys (awm52-2-26:p152); lessons sheet: choking gas in bakelite bombs on two occasions (awm52-2-26:p156) | awm52-2-26:p145;awm52-2-26:p140;awm52-2-26:p149;awm52-2-29:p131;awm52-2-26:p152;awm52-2-26:p156 |  |
| 15 | S33 | alt_ja | (empty) | start: J Sugiura unit (21 Bde), under attack at milestone 49 by an enemy 300 m in front from the evening of 26 Jan, drove it off before dawn 27 Jan, broke into Simpang Renggam 16:00 Tokyo (14:30) and took it 21:30 Tokyo (20:00) (jacar:C14110757300@0820) vs the 2/26 log: quiet night and dawn shelling, first ground attack 15:00, withdrawal begun 18:30 (awm52-2-26:p140-141) | jacar:C14110757300@0820;awm52-2-26:p140-141 | field was empty; JACAR conflicts with the diary on the time and on a night attack; start keeps the log time (J in alt_ja) |
| 16 | S48 | notes | Zero-contact control case (planned withdrawal unmolested). R… (kept) | + 2/26 Bn (in def_units) did not hold the bridgehead: it withdrew from 21 1/4 MP at 22:00 30 Jan with no contact, embussed at 13 1/2 MP 01:30 and was on the island at 14 MP Johore Bahru - Singapore rd (Kranji Creek) at 03:30 31 Jan (awm52-2-26:p143-144); 2/30 (also in def_units) covered 2/26 at 19 MP from 21:00 30 Jan and reached Woodlands Estate on the island 03:30 31 Jan; its log has the Causeway blown 07:30 (awm52-2-30:p19-20); both passed through the bridgehead, so their place in def_units is open (see CHANGELOG_awm52_2-26.md); the Kulai fight of 29 Jan is now S54 | awm52-2-26:p143-144;awm52-2-30:p19-20 | evidence for the def_units question (C_2_26AIF and C_2_30AIF not removed; decision for the user, section 4) |
| 17 | S36 | def_units | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2_10FD | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2_10FD;C_2_4MG | awm52-2-26:p171;awm52-2-26:p167 | 1 Pl 2/4 MG Bn under 2/26 command (log p171; O.O. No 4 p167); id exists in units.csv |
| 18 | S36 | def_men_basis | establishment 2 bns (kept) | + 2/26: 1 Pl 2/4 MG Bn under comd, guns by the Causeway firing across B Coy's front (awm52-2-26:p171; O.O. No 4, awm52-2-26:p167); A Coy reduced to 100 and B Coy to <60 by about midnight 9/10 Feb (Narrative 5, awm52-2-26:p160) | awm52-2-26:p171;awm52-2-26:p167;awm52-2-26:p160 |  |
| 19 | S36 | demolition | Woodlands oil tanks fired; Causeway already breached 31 Jan (kept) | + 2/26: Yew Tee oil tanks (~1 mi behind Bn HQ) blazing from ~19:30 9 Feb, burning oil in a 16-ft drain blocked D Coy's move (awm52-2-26:p159; awm52-2-26:p176); Shell petrol depot near the Causeway: Bde ordered 2/26 to hold until it was blown, 'at 2300 hrs'; Engineers' truck lost, expected 02:00 then 04:00; blown 04:30 10 Feb, the zero hour for 2/26's withdrawal (awm52-2-26:p160; awm52-2-26:p176); whether this is the same demolition as 2/30's oil tanks blown ~05:30 (notes) is unresolved | awm52-2-26:p159;awm52-2-26:p176;awm52-2-26:p160 |  |
| 20 | S36 | outcome_note | assault 21:00 by a 4 Gds bn; many landing craft lost in mang… (kept) | + 2/26 order sequence: 18:30 Bde: hold until the Shell depot is blown, 2/26 and 2/30 to move together under Oakes; 24:00 Bde: new line Causeway - S. Peng Sua (713209) after the demolition; ~03:00 Oakes 'modified the original scheme': both bns back to the Bt Panjang - Bt Mandai - Nee Soon rd line, zero = the demolition, orders by runner; 04:30 demolition, A and B Coys broke contact 'without difficulty' through C Coy (awm52-2-26:p160-161; awm52-2-26:p176; awm52-2-26:p178); the line taken was well S of the one Bde ordered at 24:00 | awm52-2-26:p160-161;awm52-2-26:p176;awm52-2-26:p178 |  |
| 21 | S36 | c_losses | (empty) | 2/26: forward coys 35 casualties to shelling 9 Feb (Narrative 5, awm52-2-26:p159); 'A & B Coys suffered fairly heavy casualties' (log, awm52-2-26:p174); A Coy to 100, B to <60 by about midnight (awm52-2-26:p160); D Coy, which never got the withdrawal order, left on the Kranji until ~10:00 10 Feb and rejoined without loss (awm52-2-26:p161; awm52-2-26:p178); 8 Feb 16:00 high-level bombing of Bn HQ, 3 killed ~12 wounded (awm52-2-26:p174) | awm52-2-26:p159;awm52-2-26:p174;awm52-2-26:p160;awm52-2-26:p161;awm52-2-26:p178 | field was empty |
| 22 | S36 | att_arty_note | bombardment all afternoon, cables cut, defences near Kranji … (kept) | + 2/26: 75 mm guns and large howitzers on the fwd coys from 08:25 9 Feb, 'exceedingly heavy barrage' from 14:00, directed by low-flying aircraft (awm52-2-26:p174; awm52-2-26:p176; awm52-2-26:p159); ~50% duds in the 1-hour 19:00 8 Feb concentration (awm52-2-26:p174; awm52-2-26:p184) | awm52-2-26:p174;awm52-2-26:p176;awm52-2-26:p159;awm52-2-26:p184 |  |
| 23 | S36 | alt_ja | start: J landing 20:15 (Tokyo 21:45; jacar:C14110761400@0954… (kept) | + start: 2/26 log (Feb log, typed at Changi from daily notes) enemy landed on Kranji pier 20:00 9 Feb (awm52-2-26:p176), Narrative 5 '2000 - 2400 hrs' (awm52-2-26:p159); 2/30 log 21:00 on the 2/26 front (awm52-2-30:p24): both diaries put the landing near J's 20:15, the 2/26 log before Kirby's 21:00 | awm52-2-26:p176;awm52-2-26:p159;awm52-2-30:p24 | landing time in two Australian diaries vs Kirby 21:00; start kept |
| 24 | S36 | notes | Yamashita was considering diverting the Guards; withdrawal u… (kept) | + 2/26 Bn: SOS fired but no artillery DF; searchlights did not work; 2/4 MG opened ~20 min after the landing; 2/30's battery fired a few rounds; the mortar sec with C Coy fired 150 HE on the pier area; one telephone repaired at A Coy HQ (awm52-2-26:p160; awm52-2-26:p176); lines 'continually damaged by shelling' (awm52-2-26:p176); Lt Col R.F. Oakes took over from Lt Col A.H. Boyes 07:45 9 Feb (log; Narrative 5 07:30), 'a C.O. who had NOT been in the area a day' (awm52-2-26:p174; awm52-2-26:p159; awm52-2-26:p161); 2/26 withdrawal began 04:30 10 Feb, Bt Panjang 05:30 (awm52-2-26:p178), against this stand's end of 04:00 (end kept); def_state kept 'fresh': the log has troops 'greatly refreshed and morale very high' 3 Feb and 'in good spirits' 6 Feb (awm52-2-26:p172; awm52-2-26:p173); the 8-9 Feb bombing and shelling are recorded as losses, not fatigue | awm52-2-26:p160;awm52-2-26:p176;awm52-2-26:p174;awm52-2-26:p159;awm52-2-26:p161;awm52-2-26:p178;awm52-2-26:p172;awm52-2-26:p173 |  |
| 25 | S38 | notes | Night tank breakthrough as at Slim River.; start 19:15 (was … (kept) | + 2/26 Bn held Bt Mandai II - Bt Panjang village immediately E of the road from 19:30 10 Feb (front 2,000 yds, Bn HQ ~600x E of the village); 22:00: 'Enemy broke through from the West at BT PANJANG in considerable strength. Tanks reported moving South along BT TIMAH (main) RD'; RAP truck captured near the rd; 2/26 coys not in contact (awm52-2-26:p177-178; awm52-2-26:p161): confirms the ~22:00 break and the tanks | awm52-2-26:p177-178;awm52-2-26:p161 | confirms the ~22:00 break and the tanks; 2/26 not added to def_units (as proposed) |
| 26 | S53 | notes | New in the 2/30 Bn diary pass (README (d), 'consider a separ… (kept) | + 27 Bde message timed 08:44 11 Feb (Maj A.P. Garde) ordered JOVO (2/26) and PUBO (2/30) to recapture Bt Panjang, attack 11:00, inter-bn boundary track 759207 - rd junc 744199; it reached C Coy 2/26 only at 11:30 (awm52-2-26:p163); 2/26 had withdrawn S down the pipeline at 10:15 on information from Bde HQ and sent its 'I' Sgt to warn 2/30 (awm52-2-26:p179); D Coy 2/26 met the enemy near the Singapore Dairy Farm 12:45, 2 killed 10 wounded (log, awm52-2-26:p179; Narrative 5 'midday', N of the Swiss Rifle Club, awm52-2-26:p162); 2 pls of A Coy 2/26 (Capt Beirne) fought out of an ambush at the pipeline and served under 2/30 until 18:00 13 Feb (awm52-2-26:p162; awm52-2-26:p183) | awm52-2-26:p163;awm52-2-26:p179;awm52-2-26:p162;awm52-2-26:p183 |  |
| 27 | S41 | notes | D Coy 2/29 attached to 2/18 Bn in the Holland Rd area 11-15 … (kept) | + 2/26 Bn (27 Bde) on Farrer Rd from 12:45 12 Feb, W of Farrer Rd between Bukit Timah Rd and Holland Rd, with the Gordons and 22 Aus Bde on its left and Dogras on its right; Bn HQ moved 16:30 13 Feb to NE of the Farrer - Holland Rd junction (awm52-2-26:p180-182) | awm52-2-26:p180-182 |  |
| 28 | S45 | notes | Ends by capitulation, not tactical defeat; exclude from dura… (kept) | + 2/26 Bn sector (Farrer Rd - Tyersall, 27 Bde), not a stand (see CHANGELOG_awm52_2-26.md): moved forward 12:45 12 Feb, position occupied 14:00, W of Farrer Rd between Bukit Timah Rd and Holland Rd, Gordons and 22 Bde on the left, Dogras on the right (awm52-2-26:p180; awm52-2-26:p182); patrol clashes and sniping only, 'Enemy made no attempt to attack our posn in force' (14 Feb, awm52-2-26:p183), 'Enemy have made no progress on this front since 12 Feb 42' (awm52-2-26:p184); the 2/18 diary's 17:00 13 Feb attack on 2/26 and the Gordons (awm52-2-18:p30) is not in the 2/26 log, which has skirmishing 20:00-24:00 13 Feb (awm52-2-26:p183); Bn HQ and Gordons HQ shelled 18:00-18:30 14 Feb, 'considerable casualties' (awm52-2-26:p183); three 2-pdrs on Farrer Rd 14 Feb, one badly damaged, crews without information (awm52-2-26:p183); code word FINISH received 20:00 'to be effective as from 2030 hrs', 'Ceased fire' 20:30 15 Feb (awm52-2-26:p184), the same as this stand's end | awm52-2-26:p180;awm52-2-26:p182;awm52-2-26:p183;awm52-2-26:p184;awm52-2-18:p30 | Farrer Rd - Tyersall candidate stand not added (section 4); facts recorded here for the cease-fire comparison |
| 29 | S24 | sources | kirby1:5194-5196;kirby1:5288-5289;jacar:C14110584700@1440-14… (kept) | + awm52-2-26:p133;awm52-2-26:p135;awm52-2-26:p136;awm52-2-26:p147;awm52-2-26:p135-136 |  | diary citations |
| 30 | S46 | sources | wig13:322-395;kirby1:5608;prasad:5298;awm52-2-30:p14;awm52-2… (kept) | + awm52-2-26:p138-140 |  | diary citations |
| 31 | S33 | sources | kirby1:5733-5781;awm52-2-29:p131;awm52-2-30:p17-18;awm52-2-3… (kept) | + jacar:C14110757300@0820;awm52-2-26:p149;awm52-2-26:p140-142;awm52-2-26:p158;awm52-2-26:p140;awm52-2-26:p150;awm52-2-26:p152;awm52-2-26:p151;awm52-2-26:p145;awm52-2-26:p156;awm52-2-26:p140-141 |  | diary citations |
| 32 | S48 | sources | kirby1:5811-5845 (kept) | + awm52-2-26:p143-144;awm52-2-30:p19-20 |  | diary citations |
| 33 | S36 | sources | kirby1:6505-6546;kirby1:6891;kirby1:6932-6939;jacar:C1411076… (kept) | + awm52-2-26:p171;awm52-2-26:p167;awm52-2-26:p160;awm52-2-26:p159;awm52-2-26:p176;awm52-2-26:p160-161;awm52-2-26:p178;awm52-2-26:p174;awm52-2-26:p161;awm52-2-26:p184;awm52-2-30:p24;awm52-2-26:p172;awm52-2-26:p173 |  | diary citations |
| 34 | S38 | sources | kirby1:6585-6588;kirby1:6683;kirby1:6696-6711;awm52-2-29:p12… (kept) | + awm52-2-26:p177-178;awm52-2-26:p161 |  | diary citations |
| 35 | S53 | sources | awm52-2-30:p26;awm52-2-30:p140;awm52-2-30:p135;awm52-2-30:p1… (kept) | + awm52-2-26:p163;awm52-2-26:p179;awm52-2-26:p162;awm52-2-26:p183 |  | diary citations |
| 36 | S41 | sources | kirby1:6814-6816;kirby1:6857-6858;kirby1:6892;jacar:C1411076… (kept) | + awm52-2-26:p180-182 |  | diary citations |
| 37 | S45 | sources | kirby1:6863-6866;kirby1:7013;kirby1:7035-7053;kirby1:7089-70… (kept) | + awm52-2-26:p180;awm52-2-26:p182;awm52-2-26:p183;awm52-2-26:p184 |  | diary citations |

### New stand S54: 30 MP trunk road N of Kulai, 29 Jan 1942

The notes proposed it as a C candidate and the log gives what the brief asks for: start (08:00, J contact with C Coy), end (19:15,
withdrawal began), units (2/26 astride the road, the Gordons behind it, 2/30 in reserve at 29 MP per its own log, 2/15 Fd Regt
supporting) and outcome ('All Jap attacks were easily repulsed', then an ordered withdrawal: withdrew_ordered). No existing stand covers
it: S33 ends 28 Jan 21:00 (2/26 reached 30 MP at 24:00 28 Jan), S48 starts 30 Jan 20:00, and S32 (Layang Layang) is 22 Ind Bde on the
railway. It is Kirby's 'Kulai 29 Jan', already mentioned in S48 `notes` (kirby1:5824-5825). Differences from the proposal: `def_units`
ordered by position; `att_men_lo` 867 coded from the log's 'approx one Bn' (the proposal left it open), the narrative's 'at least one
Bde' in `notes`; `att_units` J_5DIV;J_SUGIURA from the JACAR summary (Sugiura unit the 5 Div main body on the trunk road, 'some enemy
near Sedenak' broken, Kulai 30 Jan), since the diary names no unit; `att_tanks` left empty (none recorded; the 2/30 pass left S53's
empty on the same ground); `demolition` empty and the J bridge repair 1 mile forward (narrative) in `notes`; lat/lon 1.72, 103.45
interpolated by milepost (2/26's mileposts count from Johore Bahru: 2/30 at 29 MP, embussing at 13 1/2 MP), +-5 km, to be checked on
the mosaic; `conf` m (one battalion's diary, log and narrative; Kirby only names the place).

| field | value |
|---|---|
| stand_id | S54 |
| name | 30 MP trunk road N of Kulai (27 Aus Bde, 2/26 Bn fwd) |
| axis | trunk |
| place | trunk road at 30 MP Ayer Hitam - Johore Bahru (2/26 sketch '31 mile'); 2/26 astride the rd, Gordons astride the rd in its immediate rear, 2/30 in reserve at 29 MP |
| lat | 1.72 |
| lon | 103.45 |
| start | 1942-01-29T08:00 |
| end | 1942-01-29T19:15 |
| duration_h | 11 |
| def_units | C_27AUSBDE;C_2_26AIF;C_2GORDON;C_2_30AIF;C_2_15FD |
| def_men_lo | (empty) |
| def_men_hi | 2600 |
| def_men_basis | establishment 3 bns (as S33); only 2/26 engaged, Gordons astride the rd behind it and 2/30 in reserve (awm52-2-26:p153; awm52-2-30:p18); A Coy 2/26 'reduced to 56 all ranks' by bombing during the day (Narrative 4, awm52-2-26:p154) |
| def_atk_guns | (empty) |
| prep | hasty; arrived 24:00 28 Jan after a 10-mile march (awm52-2-26:p142); few tools, rubber drains used; MMGs dismounted from the carriers and sited for range (awm52-2-26:p153) |
| def_state | exhausted: 'Tps very exhausted - lack of air support is causing many 'crack ups'' 28 Jan (awm52-2-26:p141); 'Tps unduly exhausted' (awm52-2-26:p142) |
| att_units | J_5DIV;J_SUGIURA |
| att_men_lo | 867 |
| att_men_hi | (empty) |
| att_tanks | (empty) |
| att_arty_note | shelling and mortars; MGs and mortars set up in view of the coys; a column ~1 mi up the rd with what appeared to be an inf gun 14:00 (Narrative 4, awm52-2-26:p153-154) |
| air | J bombing of the A Coy area in the afternoon (awm52-2-26:p142), A Coy 'reduced to 56 all ranks' (Narrative 4, awm52-2-26:p154); gas in cylinders dropped by aircraft over B Coy ~17:00, no fatal casualties (Narrative 4, awm52-2-26:p155) |
| flank_threat | none |
| river_or_defile | n |
| demolition | (empty) |
| outcome | withdrew_ordered |
| outcome_note | 'All Jap attacks were easily repulsed'; own artillery broke up ~1 bn forming up on the rd at 15:00; fighting until ~18:00; withdrawal order received 18:00, issued 18:30, began 19:15; to 21 1/4 MP by 22:00 (~6 mi march, then unit MT ferry); shelled at ~27 1/2 MP en route, 'the only occasion that enemy has attempted to harass a withdrawal' (awm52-2-26:p142); D Coy pl bayonet and grenade attack retook the hill on its flank (Narrative 4, awm52-2-26:p153-154) |
| c_losses | log 6 killed 25 wounded (awm52-2-26:p142); Narrative 4 12 killed, 51 wounded or shocked (awm52-2-26:p155); + 1 killed 1 wounded by shelling at ~27 1/2 MP in the withdrawal (awm52-2-26:p142) |
| j_losses | 2/26 claims, low confidence: est. 200 killed (log, awm52-2-26:p142); 'conservatively' 500 (Narrative 4, awm52-2-26:p155), incl. 240 dead counted on D Coy's hill (awm52-2-26:p154); D Coy captured 3 MGs (log, awm52-2-26:p142) / 4 LMGs (Narrative 4, awm52-2-26:p153-154) |
| cut_off_men | (empty) |
| night | n |
| sources | awm52-2-26:p141-142;awm52-2-26:p153-155;awm52-2-26:p158;kirby1:5824-5825;awm52-2-26:p153;awm52-2-30:p18;awm52-2-26:p154;awm52-2-26:p142;awm52-2-26:p141;awm52-2-26:p153-154;awm52-2-26:p155;awm52-2-26:p146;jacar:C14110757400@0823 |
| conf | m |
| notes | New in the 2/26 Bn diary pass (STANDS_NOTES 'NEW (C)'); Kirby's 27 Aus Bde action at Kulai, 29 Jan (kirby1:5824-5825, cited in S48). start 08:00 = J contact with C Coy (contemporary Jan log, signed 1 Feb 42, awm52-2-26:p142); Narrative 4 (Changi, by 28 Feb 42, awm52-2-26:p146) has a J party repairing a bridge ~1 mi forward and a cyclist patrol of ~30 wiped out soon after 08:00, and D Coy's standing patrol driven in at 09:00 (awm52-2-26:p153); end 19:15 = withdrawal began (log and Narrative 4, awm52-2-26:p142; awm52-2-26:p155). Times and figures from the log; the narrative's are larger. 30 MP (log) = 30 1/4 MP (Narrative 4) = '31 mile' (sketch awm52-2-26:p158); 2/30 was at 29 MP from 08:50 and went back to 25 MP from 12:00 (awm52-2-30:p18). att_men_lo 867 codes the log's 'approx one Bn' forming up at 15:00 (awm52-2-26:p142); Narrative 4 'at least one Bde' (awm52-2-26:p155). att_units: the diary does not identify the J unit; JACAR has the 5 Div main body (Sugiura unit) on the trunk road, breaking 'some enemy near Sedenak' and reaching Kulai on the evening of 30 Jan (jacar:C14110757400@0823). No tanks recorded. lat/lon interpolated by milepost between Ayer Hitam (~52 1/2 MP) and Johore Bahru (map/campaign/places.csv), +-5 km; check on the mosaic. The battalion's best day after the log's 'many crack ups' the day before (awm52-2-26:p141): see R-WEAR-1. |
| alt_ja | (empty) |

## 2. `units/strength_manual.csv` (C_2_26AIF)

Five `action=add` rows, as proposed; `strength_timeline.csv` rebuilt with `build_strength.py` over the landed batches (the command in the
brief). The rebuild added exactly these five rows (299 -> 304 lines) and changed nothing else (diff checked against the backup
`st_before_2-26Bn.csv`). `men` = officers + ORs; the split is in `note`. The existing establishment row (900, `kirby/app10_oob.md`)
is kept.

| date | men | kind | basis | conf | src | note (short) |
|---|---|---|---|---|---|---|
| 1941-11-01 | 862 | reported | stated | h | awm52-2-26:p38; p58 | W.3008/3009: 38 offrs + 824 ORs incl 1st reinfs; W.E. 900 ORs, 78 deficit |
| 1941-11-29 | 833 | reported | stated | h | awm52-2-26:p54; p74 | 39 offrs + 794 ORs; 108 OR deficit |
| 1941-12-13 | 767 | reported | stated | m | awm52-2-26:p102; p117 | 34 offrs + 733 ORs (W.E. 776); officer return dated by page order |
| 1941-12-20 | 798 | reported | stated | m | awm52-2-26:p105; p121 | 34 offrs + 764 ORs; officer return dated by page order |
| 1941-12-27 | 805 | reported | stated | m | awm52-2-26:p108; p125 | 35 offrs + 770 ORs; last return before contact; officer return dated by page order |

Not added: the weekly returns of 8, 15 and 22 Nov (in `sources/awm52/2-26Bn/strengths.csv`; the proposal took 1 and 29 Nov as the ends
of the month, and 8 Nov has a misread figure); 6 Dec (p.101 unreadable); company figures for Jan-Feb (A Coy 56 on 29 Jan; A Coy 100 and
B Coy <60 on 9 Feb), which are not battalion strengths and are recorded in S54 `def_men_basis` and S36 `def_men_basis`. The diary
states no battalion total for Jan-Feb and has no casualty return.

## 3. Proposals not applied, applied differently, and decisions for the user

| stand / item | proposal | what was done |
|---|---|---|
| S48 `def_units` | drop C_2_26AIF (or keep it with a note); check C_2_30AIF the same way | **not removed: a decision for the user.** No earlier pass removed values. The evidence is in S48 `notes`: 2/26 withdrew from 21 1/4 MP at 22:00 30 Jan with no contact and was on the island at 14 MP (Kranji Creek) at 03:30 31 Jan (awm52-2-26:p143-144); 2/30 covered it at 19 MP from 21:00 and was at Woodlands Estate at 03:30 31 Jan (awm52-2-30:p19-20). Both passed through the bridgehead and did not hold it, which leaves 22 Aus Bde, the Gordons and the Argylls. Options: remove both ids, or keep them and read S48 as the brigade-level withdrawal through the bridgehead. (The 2/30 log also has the Causeway blown 07:30 against S48's 08:15, recorded in `notes`; end kept) |
| new stand "Farrer Rd - Tyersall (27 Aus Bde, AIF perimeter)", 12-15 Feb | C candidate: start 12:45 12 Feb, end 20:30 15 Feb, outcome surrendered | **not added**, for the reasons the 2/18 pass gave for its Buona Vista candidate: the start is an occupation time, not a first contact; no assault fell on the 2/26 front ('Enemy made no attempt to attack our posn in force', p.183; 'no progress on this front since 12 Feb', p.184), only patrols, sniping and shelling; the diary does not identify the Japanese unit (the proposal's J_5DIV was flagged); and the 'held to the end' outcome would be a capitulation, which S45 already censors. Its facts went to S45 `notes`, beside the 2/29 and 2/18 perimeter text; the 2/18 diary's 17:00 13 Feb attack on 2/26 and the Gordons, absent from the 2/26 log, is noted there |
| S36 `def_state` | fresh -> tired | **not applied**: see Conventions ('fresh' is a coding, but the diary has the battalion refreshed on 3 and 6 Feb; the 8-9 Feb evidence is losses and command friction, not fatigue); reason in S36 `notes` |
| S36 `start` | keep 21:00 unless editors prefer 20:15 | kept; 2/26 20:00 and 2/30 21:00 in `alt_ja` |
| S36 `end` | keep 04:00; add 2/26 04:30 | kept; 04:30 and Bt Panjang 05:30 in `notes` |
| S36 demolition | Shell depot (2/26 04:30) vs Woodlands oil tanks (2/30 ~05:30): same or separate | recorded as unresolved in `demolition` |
| S33 `start` | 15:00, or 14:00 if the earliest of the three is wanted | 15:00 (contemporary log); 14:00 and J 14:30 recorded |
| S33 option (C) | split Simpang Rengam 26-27 Jan from Namazie 28 Jan | not split (the notes say it is not needed; S33 spans MS 44-42) |
| S24 `def_atk_guns` / `att_tanks` | no tanks met by 2/26 | no field change (2/26's silence is one battalion's view; `att_tanks` stays empty); 'met no tanks' in `notes` |
| S24 `c_losses` | B Coy 5 killed 4 wounded '16-17 Jan' | applied with the dates the log supports (under 2/30 from 20:00 15 Jan until the 18 Jan relief); Narrative 1's one casualty at Bukit Siput added |
| S38 `def_units` | do not add 2/26 | not added, as proposed |
| D Coy fight near the Singapore Dairy Farm, 11 Feb 12:45 | not a stand; could sit in S40's or S53's `notes` | put in S53 `notes` (same withdrawal as 2/26's part there) |
| outcome question S33 | `withdrew_ordered` fits; no change | no change (never change `outcome`); Narrative 2's 'without the premature loss of a foot of ground' (p.150) and the log agree the withdrawal was ordered |
| **outcome question S36** | whether a withdrawal to a line further back than Bde ordered is still `withdrew_ordered` | **for the user; not changed.** The 24:00 Bde order named a line Causeway - S. Peng Sua; Oakes, given discretion 'in the event of enemy action upsetting this plan' (p.160), took both battalions to Bt Panjang - Bt Mandai - Nee Soon at ~03:00 (p.160; p.176). The order sequence is in S36 `outcome_note` |
| R-C2-2 (new) | 'a change of command or a relief in the line costs ~a day of control' | added as a new row (status hypothesis): its cause (command turnover) differs from R-C2-1's (communication medium), though the 9/10 Feb evidence is confounded with the lines being out; the confounding is stated in the row |
| other rule-ledger items | R-C2-1, R-BRG-1, R-DISP-1, R-WEAR-1, R-AIR-1, R-TIME-1, R-CUT-1, R-CBT-2, withdrawal costs (R-CBT-1) | evidence appended; proposed parameters added for R-AIR-1 (daily attack windows), R-WEAR-1 (rest clears fatigue), R-CBT-1 (cost of an ordered night withdrawal) and R-C2-1 (order delay by runner); R-BRG-1, R-DISP-1, R-TIME-1, R-CUT-1 and R-CBT-2 without parameter change |
| JACAR 11 Inf 3 Coy, 11 Feb | fired on from a jungle belt ~3 km SE of Bt Panjang 10:40-11:10 (README (b)); possibly the 2/26 column | not recorded in a stand: the times differ from the 2/26 log's 12:45 contact by 1 1/2 h and the link is speculative |
| units.csv | Dogra and Garhwal units of 9-14 Jan; 2/2 and 2/3 Res MT Coys | not added (not needed for stands; `units.csv` not edited) |
