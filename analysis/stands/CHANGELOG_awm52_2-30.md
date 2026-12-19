# Stands table: changes from the 2/30 Bn AIF war diary (2026-12-19)

Applies the proposals in `sources/awm52/2-30Bn/README.md` section (d) (AWM52 8/3/30/7-10, 2/30th Australian Infantry Battalion war
diary, Dec 1941 - Feb 1942) to `stands.csv`, adds one new stand (S53, Mandai Rd 11 Feb), and adds the battalion's strengths to
`units/strength_manual.csv`. Not committed.

**Conventions.**
- Citation: `awm52-2-30:pNN` for RCDIG1027059 (the Jan-Feb log and Narratives 1-4; the README's `059:p.N`), `awm52-2-30:app-pNN` for
  RCDIG1027061 (appendices, nominal-roll casualty lists; `061:p.N`) and `awm52-2-30:dec-pNN` for RCDIG1026766 (December 1941; `766:p.N`).
  PDF page numbers. The three files are separate items, so the prefix keeps their page numbers apart. The 2/4 A-Tk diary, cited for its
  07:30 Gemas time, keeps its own form `awm52:4/4/4/12@p.8`. Every citation used in a changed field was also appended to that stand's `sources`.
- **Reliability.** The Jan-Feb log is typescript on naval-message stationery and close to contemporary. Narrative 1 (Gemas) was compiled
  by the 2 i/c, Maj N. McG. Johnston; Narrative 4 (the island) and the 4 Oct 42 lessons letter were written in captivity. Claimed
  Japanese losses (ambush 350-800, Ayer Hitam 250-300, D Coy >100) are marked as claims.
- **Times.** Malayan local time (the diary uses it). Where the log and the narrative disagree, the narrative's time is used and the others
  are recorded in `notes`: the Gemencheh blow (log 16:10, Bn HQ 16:15 p.57, Coy Comd "about 1620" p.46 → **16:20**, the narrative's only
  time for the blow itself; p.57's 16:15 is the scene at Bn HQ after the line went dead), the first tank at Gemas (narrative ~08:00 →
  **08:00**; log 09:15; 2/4 A-Tk diary 07:30), and the end at Ayer Hitam (narrative last man across ~21:00 → **21:00 kept**; log 20:30).
- "Add" proposals were appended with "; "; nothing existing was removed. In the table, an appended change shows the old text truncated
  with "(kept)" and the new text as "+ ...".
- **Diary against JACAR.** Two conflicts, both put in `alt_ja` with the existing values kept: S23 end (J 11 Inf 3 Coy has the enemy ~4 km W
  of Gemas at 12:55 16 Jan; the diary has 2/30 gone at 15:15 15 Jan) and S24 (J "3 counter-attacks repulsed" 16-17 Jan, where the diary has
  two patrol clashes; the J prisoner "officer of B Coy 2/26" against Lt Clayton missing 16 Jan, flagged speculative). No field was overwritten
  on a JACAR conflict.
- **Values replaced because they were codings, not stated figures:** S22 `att_men_hi` 867 (a one-battalion coding) → 1200 (men in view);
  S23 `end` 15:00 (a coding of "from mid-afternoon") → 15:15. Replaced because the diary has first contact earlier (as in the 2/29 pass):
  S22 `start` 16:00 → 16:20 (the old value was the first sighting; the stand now starts at the blow, as proposed), S23 `start` 09:00 → 08:00,
  S46 `start` 10:00 → 08:00. S23 `att_men_lo`/`att_men_hi` (empty) are new codings of the diary's estimates (one regiment = 3 x 867 = 2,600;
  "upwards of a Bde" = 2 regiments = 5,200), said so in `notes`.
- `duration_h` recomputed wherever `start` or `end` changed, rounded half-to-even: S23 6 → 7 (7.25 h), S46 11 → 13; S22 stays 2 (1.67 h).
- ASCII kept ("58 1/2", "-", ">=").
- `outcome`: no proposal touched it; none changed. S53's `outcome` is new (withdrew_ordered).
- Unit ids: no `def_units` change on existing stands. S53 uses C_2_30AIF and C_2_4MG, both in `units/units.csv`.

**Options chosen** (where the README offered a choice or was not explicit): S22 `end` kept 18:00 (not 15 Jan 11:15; the dispersal is in
`cut_off_men`); S22 `def_men` kept (150-200), basis appended; S22's "att_arty_note" proposal (own artillery that never fired) went to
`outcome_note`, because `att_arty_note` holds the attacker's artillery; S23 `def_units` unchanged (C_2_15FD and C_4ATKAUS already there);
S23 tanks destroyed kept at 6 (range 5-7 in `j_losses`); S33 `end` kept at 21:00 (2/26 covered after 2/30 marched out at 19:20); S36 `end`
kept at 04:00 (2/30's 04:30-06:00 withdrawal in `notes`); S46 `end` kept at 21:00 (narrative); the Mandai fight of 11 Feb made a new stand
S53 (section 2), because the README gives start, end, units and the manner of leaving.

**Totals.** 39 field changes in 7 existing stands (S22, S23, S24, S33, S36, S42, S46; 7 of them are the `sources` additions), plus 1 new
stand, S53. Times: S22 start, S23 start and end, S46 start. Durations: S23 6 → 7 h, S46 11 → 13 h. One README page cite corrected: the
bridge-repair passage is on p.61 of RCDIG1027059, not p.65 as `README.md` (b) and (e) say.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S22 | start | 1942-01-14T16:00 | 1942-01-14T16:20 | awm52-2-30:p46;awm52-2-30:p7;awm52-2-30:p57;awm52-2-30:p45;awm52-2-30:p7 | bridge blown and fire opened 'about 1620' (Coy Comd, quoted in Narrative 1, awm52-2-30:p46); the narrative's time is used. Others: log 16:10 (awm52-2-30:p7), Narrative 1 has Bn HQ at 16:15 after the line was cut (awm52-2-30:p57). Old 16:00 was the first sighting of the cyclists ('approx. 1600', awm52-2-30:p45; phone report 16:02, awm52-2-30:p7) |
| 2 | S22 | def_men_basis | one rifle company (kirby1:5182), not stated (kept) | + 2/30 diary: B Coy, 3 pls (10, 11, 12) + Coy HQ, with an FOO and an engineer demolition party; company strength not stated; Bn 35 offrs + 756 ORs at the 27 Dec field return (awm52-2-30:p41-43; awm52-2-30:dec-p60) | awm52-2-30:p41-43;awm52-2-30:dec-p60 |  |
| 3 | S22 | att_men_hi | 867 | 1200 | awm52-2-30:p46 | old 867 was a one-battalion coding, not a stated figure; men in view when the bridge was blown: ~250 past the ambush, ~500 inside it, 400-450 packed W of the bridge = ~1,150-1,200 cyclists, plus 3 motorcyclists, no trucks, no tanks (awm52-2-30:p46) |
| 4 | S22 | j_losses | 'large numbers killed or wounded' (kirby1:5189), unquantifie… (kept) | + 2/30 claims, unverified (no Japanese figure): 350-400 between the bridge and the bend (Coy Comd, awm52-2-30:p47), ~600 (App A sketch, awm52-2-30:p151), ~800 for the ambush (Narrative 1, awm52-2-30:p77); fire lasted 15-20 min (awm52-2-30:p47) | awm52-2-30:p47;awm52-2-30:p151;awm52-2-30:p77;awm52-2-30:p47 |  |
| 5 | S22 | demolition | bridge blown 20 min after advance guard entered; J repaired … (kept) | + 2/30 diary: blown about 16:20 on the Coy Comd's order with the column on it (awm52-2-30:p46; log 16:10, awm52-2-30:p7); repaired before own 25-pdrs fired on it at approx 09:30-09:50 15 Jan (awm52-2-30:p61; awm52-2-30:p8), i.e. <17 h after the blow; the ~6 h above fits only if work began in the night | awm52-2-30:p46;awm52-2-30:p7;awm52-2-30:p61;awm52-2-30:p8 |  |
| 6 | S22 | c_losses | included in 2/30 Bn 2-day total (see S23); 6 missing in one … (kept) | + 2/30 diary: 1 KIA in the jungle during the withdrawal (L/Sjt, 14 Jan; awm52-2-30:p50; awm52-2-30:app-p58); Lt Head (12 Pl) badly wounded (awm52-2-30:p48); a linesman wounded at the cut line (awm52-2-30:p57); 5 rear-party men cut off: 4 captured 31 Jan and shot at Muar 3 Feb, 1 recaptured and died of wounds 9 Feb (awm52-2-30:p50; awm52-2-30:app-p58) | awm52-2-30:p50;awm52-2-30:app-p58;awm52-2-30:p48;awm52-2-30:p57;awm52-2-30:p50;awm52-2-30:app-p58 |  |
| 7 | S22 | cut_off_men | (empty) | B Coy split in the jungle after the ambush: main body (Lt Jones) back through D Coy approx 10:45 15 Jan less 5 rear men (never recovered); Capt Duffy's party of 38 back at Fort Rose approx 12:00 16 Jan; Sjt Garner's party reached Indian troops at Batu Anam (awm52-2-30:p49-52) | awm52-2-30:p49-52 |  |
| 8 | S22 | outcome_note | ambush sprung, field artillery never fired (cut telephone li… (kept) | + 2/30 diary: the planned fire of two troops of 30 Bty on ~3,000x of road beyond the bridge never came: the Bn and FOO lines were cut seconds before the blow and Bn HQ would not fire without confirmation (awm52-2-30:p44-45; awm52-2-30:p47); the ~150-200 cyclists let through doubled back on the rear posts (awm52-2-30:p48) | awm52-2-30:p44-45;awm52-2-30:p47;awm52-2-30:p48 |  |
| 9 | S22 | notes | Not a defensive stand in the strict sense; useful for ambush… (kept) | + start 16:20 (was 16:00, the first sighting): Narrative 1's time for the blow (Coy Comd 'about 1620', awm52-2-30:p46); the log has 16:10 (awm52-2-30:p7) and Narrative 1 16:15 at Bn HQ (awm52-2-30:p57); end kept 18:00: firing over after 15-20 min, rear-post fighting until dark, B Coy back 15-16 Jan (see cut_off_men); att_men_hi 1200 is the men in view, a floor for the column (awm52-2-30:p46); an enemy party marching up the road wiped out by a 2/30 patrol near 58 1/2 MP 23:35 14 Jan, J digging in there (awm52-2-30:p7; awm52-2-30:p57) | awm52-2-30:p46;awm52-2-30:p7;awm52-2-30:p57;awm52-2-30:p46;awm52-2-30:p7;awm52-2-30:p57 |  |
| 10 | S23 | start | 1942-01-15T09:00 | 1942-01-15T08:00 | awm52-2-30:p59-60;awm52-2-30:p8;awm52:4/4/4/12@p.8 | Narrative 1: a light tank showed at the road block at first light and a medium tank approx 08:00 engaged the A/Tk guns and was set on fire (awm52-2-30:p59-60); the narrative's time is used. Others: log 09:15 'two enemy tanks moved down road ... action commenced' (awm52-2-30:p8); 2/4 A-Tk diary 07:30 (awm52:4/4/4/12@p.8) |
| 11 | S23 | end | 1942-01-15T15:00 | 1942-01-15T15:15 | awm52-2-30:p8 | old 15:00 was a coding of 'from mid-afternoon'; log: withdrawal ordered 14:15, 'contact with enemy broken' 15:15 (awm52-2-30:p8); Narrative 1 gives no hour for the break |
| 12 | S23 | att_men_lo | (empty) | 2600 | awm52-2-30:p71 | 2/30 ms note 'Enemy force one Regt (3 Bns) plus Arty + Tanks' (awm52-2-30:p71), coded 3 x 867 as elsewhere in the column |
| 13 | S23 | att_men_hi | (empty) | 5200 | awm52-2-30:p76 | Narrative 1 'upwards of a Bde of Infantry and supporting troops' (awm52-2-30:p76), coded as 2 regiments |
| 14 | S23 | att_tanks | 9+ seen (2 + 3 + 4 in successive waves; wig11:523-528) (kept) | + 2/30 diary: >=9: a light tank at first light and a medium approx 08:00 (set on fire), another turned back (awm52-2-30:p59-60); 6 light tanks + an armoured mortar carrier, 4 tanks and the carrier knocked out in a few minutes (awm52-2-30:p62; log 2 at 09:25-09:30 and 2 at 09:40, 1 damaged, awm52-2-30:p8); a tank-supported attack approx 11:00 stopped by 25-pdrs at close range (awm52-2-30:p8); 3 (1 medium, 2 light) through the rubber into C Coy 14:00 (awm52-2-30:p8; awm52-2-30:p70) | awm52-2-30:p59-60;awm52-2-30:p62;awm52-2-30:p8;awm52-2-30:p8;awm52-2-30:p8;awm52-2-30:p70 |  |
| 15 | S23 | j_losses | 'heavy casualties' to Mukaide force (wig11:651); 6 tanks des… (kept) | + tanks: 2/30 log 5-6 (4 destroyed by A/Tk fire 09:25-09:40, 1 damaged, 1 of 3 at 14:00; awm52-2-30:p8); Narrative 1 'a certain 7 tanks and an Armoured Carrier' (A/Tk 5 + the carrier, mortar 1 medium, Boys rifle 1 light after >30 rounds; awm52-2-30:p62; awm52-2-30:p70; awm52-2-30:p77); 6 kept (range 5-7); infantry: D Coy claimed >100 in the 12:45 counter-attack (awm52-2-30:p66-67; claim) | awm52-2-30:p8;awm52-2-30:p62;awm52-2-30:p70;awm52-2-30:p77;awm52-2-30:p66-67 |  |
| 16 | S23 | air | J: Gemas heavily bombed, dive bombing (kirby1:5191; wig11:53… (kept) | + 2/30 diary: dive bombing of Bn HQ 12:10, heavy dive bombing and machine-gunning 13:15, a third attack approx 13:30-14:00 (an SAA truck destroyed), few casualties; the withdrawal held up for half an hour or more under air attack (awm52-2-30:p8; awm52-2-30:p64-69; awm52-2-30:p75) | awm52-2-30:p8;awm52-2-30:p64-69;awm52-2-30:p75 |  |
| 17 | S23 | c_losses | 2 days (14-15 Jan): 1 off + 16 OR killed, 9 missing, 4 off +… (kept) | + 2/30 Narrative 1, 14-15 Jan, excl. gunners: 1 off + 17 OR killed, 4 off + 51 OR wounded, 8 OR missing; roll call ~120 incl. missing, most of whom rejoined next day (awm52-2-30:p77); appendix lists 14-15 Jan: 11 KIA (1 off) + 1 DOW, 5 missing + 3 MBW (awm52-2-30:app-p58-63); lost 3 x 25-pdr (breech blocks removed) and both 2-pdrs (made unserviceable), an SAA truck and a mortar truck; one 25-pdr saved (awm52-2-30:p8; awm52-2-30:p72-73) | awm52-2-30:p77;awm52-2-30:app-p58-63;awm52-2-30:p8;awm52-2-30:p72-73 |  |
| 18 | S23 | alt_ja | (empty) | end: J 11 Inf 3 Coy has the enemy ~4 km W of Gemas at 12:55 16 Jan (Tokyo 14:25; jacar:C14110584700@1440-1441) vs 2/30 diary, which left that position (61 MP) at 15:15 15 Jan (awm52-2-30:p8): J intelligence lagged >=21 h, or refers to stragglers or the 58 1/2 MP area | jacar:C14110584700@1440-1441;awm52-2-30:p8 | diary conflicts with JACAR; end keeps the diary time, J value recorded here |
| 19 | S23 | notes | Senshi Sosho: dusk attack broke into Gemas 20:30 15 Jan (Tok… (kept) | + start 08:00 (was 09:00): Narrative 1, medium tank approx 08:00 after a light tank at first light (awm52-2-30:p59-60); the log has 09:15 (awm52-2-30:p8), the 2/4 A-Tk diary 07:30 (awm52:4/4/4/12@p.8); a 2/30 fighting patrol (A Coy) hit the J position at 58 1/2 MP from 04:30, 1 killed (awm52-2-30:p8; awm52-2-30:p59); end 15:15 (was 15:00, a coding): contact broken (awm52-2-30:p8); withdrawal ordered 14:15; D Coy bayonet counter-attack 12:45 on a hill 1,000x forward, gained 300x before stopped by MG fire and recalled (awm52-2-30:p8; awm52-2-30:p66-67); the A/Tk section was No.1 Sec 13 Bty 2/4 A-Tk per Narrative 1 (awm52-2-30:p77), L Tp 16 Bty per the 2/4 A-Tk diary (awm52:4/4/4/12@p.8); att_men_lo/hi are codings of the 2/30 estimates (one regiment, awm52-2-30:p71; upwards of a brigade, awm52-2-30:p76), not counts | awm52-2-30:p59-60;awm52-2-30:p8;awm52:4/4/4/12@p.8;awm52-2-30:p8;awm52-2-30:p59;awm52-2-30:p8;awm52-2-30:p8;awm52-2-30:p66-67;awm52-2-30:p77;awm52:4/4/4/12@p.8;awm52-2-30:p71;awm52-2-30:p76 |  |
| 20 | S23 | duration_h | 6 | 7 |  | start/end changed (7.25 h, rounded half-even as in the column) |
| 21 | S24 | notes | End time approximate; withdrawal decided evening 18 Jan.; D … (kept) | + 2/30 at Fort Rose Estate 15 Jan 18:00 - 17 Jan 18:50 (left flank of the main position; B Coy 2/26 under comd), then in the Rubber Estates of Johore until relieved by 2/26 from 06:00 18 Jan (awm52-2-30:p8-11); 16 Jan 18:30 Lt Clayton's platoon patrol ambushed by an est. 2 coys, 1 killed, 2 wounded and missing (awm52-2-30:p10); 17 Jan 14:30 Lt Cooper's patrol found the enemy forming to attack the right forward coy and was mortared; withdrawal ordered 16:30, began 18:50, new area shelled 20:00 (awm52-2-30:p10-11); 2 KIA 16-17 Jan (awm52-2-30:app-p58); +89 reinforcements 16 Jan, 40 untrained men sent back 17 Jan (awm52-2-30:p10) | awm52-2-30:p8-11;awm52-2-30:p10;awm52-2-30:p10-11;awm52-2-30:app-p58;awm52-2-30:p10 |  |
| 22 | S24 | alt_ja | end: J has the withdrawal beginning in the afternoon of 18 J… (kept) | + counter-attacks: J 3 counter-attacks repulsed on the Hanawa Bn front 16-17 Jan (jacar:C14110584700@1450-1455) vs 2/30 diary, which records patrol clashes only: Clayton patrol ambushed 18:30 16 Jan, Cooper patrol mortared 14:30 17 Jan (awm52-2-30:p10); prisoner: J took 'an officer of B Coy 2/26' at rly marker 350 on 16 Jan (jacar:C14110584700@1450); B Coy 2/26 was under 2/30 at Fort Rose and Lt Clayton (2/30) went missing at 18:30 16 Jan while seeking it (awm52-2-30:p10): link speculative | jacar:C14110584700@1450-1455;awm52-2-30:p10;jacar:C14110584700@1450;awm52-2-30:p10 | diary differs from JACAR; J values kept in the fields |
| 23 | S46 | start | 1942-01-25T10:00 | 1942-01-25T08:00 | awm52-2-30:p14;awm52-2-30:p80 | 12 Pl patrols contacted enemy forward of the lalang hill 08:00 (awm52-2-30:p14); Narrative 2 first enemy patrols about 08:00 (awm52-2-30:p80); old 10:00 |
| 24 | S46 | att_arty_note | (empty) | 2/30 diary: an infantry gun's crews destroyed by 3-in mortars before it fired (awm52-2-30:p80); 4 guns fired over 200 shells at the Sembrong bridge without a hit (awm52-2-30:p81); barrage on the cross-roads area 17:45-19:30 at ~10-min intervals, probably 5.9-in (awm52-2-30:p15; awm52-2-30:p83); earlier fire fell mostly in the swamp behind the forward coys, no casualties (awm52-2-30:p15) | awm52-2-30:p80;awm52-2-30:p81;awm52-2-30:p15;awm52-2-30:p83;awm52-2-30:p15 |  |
| 25 | S46 | demolition | Sembrong bridge demolished 21:00 after last troops (wig13:39… (kept) | + 2/30 log: contact broken and last troops across 20:30, bridge blown 21:00 (awm52-2-30:p15); Narrative 2: blown about 21:00 when the last man had crossed (awm52-2-30:p85) | awm52-2-30:p15;awm52-2-30:p85 |  |
| 26 | S46 | c_losses | 2/30: 4 killed, 12 wounded or missing (wig13:393); Loyals co… (kept) | + 2/30 Narrative 2: 4 OR killed, 12 OR wounded, 1 missing for the day, excl. 2 Loyals (awm52-2-30:p86); the log's 13 killed and wounded in the 17:45-19:30 barrage (awm52-2-30:p15) and the narrative's 13 W + 1 K from shelling of B and C Coys (awm52-2-30:p82) are not reconciled with it in the original; appendix lists 4 KIA 25-26 Jan (awm52-2-30:app-p58); a Loyals coy forced off its hill 18:30 'suffering heavy casualties' (awm52-2-30:p15); Loyals C Coy missed the order and most rejoined after the bridge went (awm52-2-30:p85) | awm52-2-30:p86;awm52-2-30:p15;awm52-2-30:p82;awm52-2-30:app-p58;awm52-2-30:p15;awm52-2-30:p85 |  |
| 27 | S46 | j_losses | 'made to pay heavily', many casualties left on ground (wig13… (kept) | + 2/30 estimate 250-300 for the day, 'conservative' (awm52-2-30:p86; claim); the 16:00 attack left 'at least half his force on the ground' (awm52-2-30:p82) | awm52-2-30:p86;awm52-2-30:p82 |  |
| 28 | S46 | notes | Good-defence example: concealment defeated air observation. (kept) | + start 08:00 (was 10:00): first patrol contact (awm52-2-30:p14; awm52-2-30:p80); end kept 21:00: Narrative 2 has the last man over the Sembrong bridge about 21:00 (awm52-2-30:p85), the log 20:30 for contact broken and the last troops across (awm52-2-30:p15); attacks: >=1 Bn at 16:00 (log; Narrative 2 >=2 coys), a second on the right 17:00, the left flank 18:30 where a Loyals coy lost its hill (awm52-2-30:p15; awm52-2-30:p82; awm52-2-30:p84); withdrawal ordered 18:00, began 19:10-19:20 (awm52-2-30:p15; awm52-2-30:p83); 2 Loyals (3 coys) under 2/30 comd from 12:30 24 Jan (awm52-2-30:p14) | awm52-2-30:p14;awm52-2-30:p80;awm52-2-30:p85;awm52-2-30:p15;awm52-2-30:p15;awm52-2-30:p82;awm52-2-30:p84;awm52-2-30:p15;awm52-2-30:p83;awm52-2-30:p14 |  |
| 29 | S46 | duration_h | 11 | 13 |  | start/end changed (13 h, rounded half-even as in the column) |
| 30 | S33 | notes | D Coy 2/29 with 2/26 near Rengam, 25-27 Jan; 'strong enemy a… (kept) | + 2/30 (rear bn) 28 Jan: ambush role cancelled 14:30; enemy reported on D Coy's right front 12:15, patrol clash (1 killed, 3 wounded); attack developing 15:15; ~1 Bn attacked D Coy 16:00; 16:40 bayonet counter-attack by 2 pls C Coy and 1 pl D Coy with 2 armoured cars in support, the enemy retired under lachrymatory/nose-irritant smoke whose effect passed quickly; 2/26 took over 2/30's areas 18:30 and covered; 2/30 marched out 19:20 (awm52-2-30:p17-18); end kept (2/26 still in position after 2/30 left); 2/30 losses 27-29 Jan 7 KIA, 2 MBW (awm52-2-30:app-p58-61) | awm52-2-30:p17-18;awm52-2-30:app-p58-61 |  |
| 31 | S36 | notes | Yamashita was considering diverting the Guards; withdrawal u… (kept) | + 2/30 Bn (A-C Coys) fired 3-in mortars and MMGs on the S. Mandai Kechil landings from 21:00 9 Feb; at approx 03:30 a 15-20 min barrage from 6 x 3-in mortars + 4 MMGs, and 360 mortar rounds before the withdrawal (awm52-2-30:p24-25; awm52-2-30:p129-130); 25-pdr troops out of communication, 4.5-in hows ~40 rpg with the troops 23:00 9 Feb and 4-5 rpg left at the withdrawal (awm52-2-30:p24-25); oil tanks (2 million gal) blown approx 05:30 (awm52-2-30:p25; awm52-2-30:p130); 2/30 withdrawal ordered 04:30 on 2/26's word at approx 04:15, all coys clear of the pipeline control point 06:00 (awm52-2-30:p25; awm52-2-30:p130), against this stand's end of 04:00 (end kept) | awm52-2-30:p24-25;awm52-2-30:p129-130;awm52-2-30:p24-25;awm52-2-30:p25;awm52-2-30:p130;awm52-2-30:p25;awm52-2-30:p130 |  |
| 32 | S42 | notes | Example of AT troop + field battery stopping tanks. (kept) | + 2/30 Bn (not in def_units) held the Seletar Rifle Range - Pierce Reservoir sector from 18:30 11 Feb to 02:00-02:30 13 Feb, under 11 Ind Div, then 53 Bde from 13:00 12 Feb: ~60 enemy seen on B Coy's front 10:00 12 Feb, 2 killed 12 Feb; withdrawal countermanded 21:30, re-ordered 22:45; ammunition dump on the range blown on the withdrawal (awm52-2-30:p28-29; awm52-2-30:app-p58); not a 2/30 fight on the Mandai Rd W of Nee Soon; Narrative 4: units N of the position in contact soon after daylight 12 Feb as the enemy pushed down the Mandai Rd towards Nee Soon, J lost three armoured cars, ~50 min, then patrols only (awm52-2-30:p144): compare the 3 tanks and 15:00 start above | awm52-2-30:p28-29;awm52-2-30:app-p58;awm52-2-30:p144 |  |
| 33 | S22 | sources | kirby1:5179-5190;wig11:370-381;wig11:446-506;wig11:522;jm54:… (kept) | + awm52-2-30:p46;awm52-2-30:p7;awm52-2-30:p57;awm52-2-30:p45;awm52-2-30:p41-43;awm52-2-30:dec-p60;awm52-2-30:p47;awm52-2-30:p151;awm52-2-30:p77;awm52-2-30:p61;awm52-2-30:p8;awm52-2-30:p50;awm52-2-30:app-p58;awm52-2-30:p48;awm52-2-30:p49-52;awm52-2-30:p44-45 |  | diary citations |
| 34 | S23 | sources | kirby1:5191-5198;wig11:520-651;jm54:953-954;jawiki:J_5DIV@19… (kept) | + awm52-2-30:p59-60;awm52-2-30:p8;awm52:4/4/4/12@p.8;awm52-2-30:p71;awm52-2-30:p76;awm52-2-30:p62;awm52-2-30:p70;awm52-2-30:p77;awm52-2-30:p66-67;awm52-2-30:p64-69;awm52-2-30:p75;awm52-2-30:app-p58-63;awm52-2-30:p72-73;jacar:C14110584700@1440-1441;awm52-2-30:p59 |  | diary citations |
| 35 | S24 | sources | kirby1:5194-5196;kirby1:5288-5289;jacar:C14110584700@1440-14… (kept) | + awm52-2-30:p8-11;awm52-2-30:p10;awm52-2-30:p10-11;awm52-2-30:app-p58;jacar:C14110584700@1450 |  | diary citations |
| 36 | S46 | sources | wig13:322-395;kirby1:5608;prasad:5298 (kept) | + awm52-2-30:p14;awm52-2-30:p80;awm52-2-30:p81;awm52-2-30:p15;awm52-2-30:p83;awm52-2-30:p85;awm52-2-30:p86;awm52-2-30:p82;awm52-2-30:app-p58;awm52-2-30:p84 |  | diary citations |
| 37 | S33 | sources | kirby1:5733-5781;awm52-2-29:p131 (kept) | + awm52-2-30:p17-18;awm52-2-30:app-p58-61 |  | diary citations |
| 38 | S36 | sources | kirby1:6505-6546;kirby1:6891;kirby1:6932-6939;jacar:C1411076… (kept) | + awm52-2-30:p24-25;awm52-2-30:p129-130;awm52-2-30:p25;awm52-2-30:p130 |  | diary citations |
| 39 | S42 | sources | kirby1:6839-6852;kirby1:6877;jacar:C14110760900@0919;jacar:C… (kept) | + awm52-2-30:p28-29;awm52-2-30:app-p58;awm52-2-30:p144 |  | diary citations |

## 2. New stand S53: Mandai Rd - Woodlands Rd junction, 11 Feb 1942

The README asked whether the 11 Feb Mandai fight should be a separate stand. It gives enough for one: first contact 08:00-08:30, D Coy
heavily engaged 10:40, the battalion clear 11:30 (C Coy) with D Coy following under pursuit (at the RV 13:10), units C_2_30AIF with a platoon
of C_2_4MG, and an ordered withdrawal. `conf` m (one source: the log, Narrative 4 and D Coy's account, all 2/30; the appendix lists agree on
the losses). It is the 53rd stand and the 14th on the island. Duration 3.5 h → 4 (half-even). `att_units`, `att_men_*` and `att_tanks`
are empty: the diary does not identify the Japanese unit or mention tanks.

| field | value |
|---|---|
| stand_id | S53 |
| name | Mandai Rd - Woodlands Rd junction (2/30 Bn) |
| axis | singapore |
| place | Woodlands Rd E side S of the Mandai Rd junction; D Coy at the Pipeline - Mandai Rd junction |
| lat | 1.41 |
| lon | 103.77 |
| start | 1942-02-11T08:00 |
| end | 1942-02-11T11:30 |
| duration_h | 4 |
| def_units | C_2_30AIF;C_2_4MG |
| def_men_lo | (empty) |
| def_men_hi | 900 |
| def_men_basis | establishment 900; 2/30 less D Coy on a ~1,500x front, D Coy (reduced to 2 pls) with 1 pl 2/4 MG Bn and 1 sec mortars at the pipeline junction (awm52-2-30:p26; awm52-2-30:p140) |
| def_atk_guns | (empty) |
| prep | hasty; in position 06:30 after a night move, no wire, comms by runner except to D Coy, no artillery assigned (awm52-2-30:p26; awm52-2-30:p135) |
| def_state | tired: D Coy's fourth night almost without sleep (awm52-2-30:p139); 'Tps very fatigued' at the RV (awm52-2-30:p27) |
| att_units | (empty) |
| att_men_lo | (empty) |
| att_men_hi | (empty) |
| att_tanks | (empty) |
| att_arty_note | (empty) |
| air | J air action delayed the withdrawal (awm52-2-30:p142) |
| flank_threat | infiltration |
| river_or_defile | n |
| demolition | (empty) |
| outcome | withdrew_ordered |
| outcome_note | Bn ordered (10:20-10:45) to an RV at 759208 for a 27 Bde attack on Bukit Panjang; A, B, C and HQ Coys broke contact 11:00-11:30; D Coy, attacked on both flanks as it packed up, held with 2 MMGs and mortars, then fell back down the pipeline under close pursuit with a rearguard section; J cut the Mandai Rd behind D Coy (Bn armoured cars shot a way through, the MG truck abandoned); attack on Bukit Panjang judged impracticable and the Bn went E through the catchment area to 9 MP by 17:30 (awm52-2-30:p26-28; awm52-2-30:p140-142) |
| c_losses | D Coy 6 killed, 8 wounded (awm52-2-30:p142); Bn 10-11 Feb per the appendix lists: 7 KIA, 2 DOW, 2 MBK, 2 M&W, 2 MBW, 3 M (awm52-2-30:app-p58-63); C Coy patrol several casualties at the cross-roads (awm52-2-30:p27); mortar and 2/4 MG trucks lost (awm52-2-30:p141) |
| j_losses | HQ Coy patrol claimed 10-15 on a J patrol (awm52-2-30:p27); D Coy: J losses 'enormously exceeded our own', no estimate (awm52-2-30:p142; claim) |
| cut_off_men | O.C. C Coy and ~12 men lost contact on a subsidiary pipeline, reached G.B.D. that night (awm52-2-30:p27; awm52-2-30:p137) |
| night | n |
| sources | awm52-2-30:p26;awm52-2-30:p140;awm52-2-30:p135;awm52-2-30:p139;awm52-2-30:p27;awm52-2-30:p142;awm52-2-30:p26-28;awm52-2-30:p140-142;awm52-2-30:app-p58-63;awm52-2-30:p141;awm52-2-30:p137;awm52-2-30:p138;awm52-2-30:p140-141 |
| conf | m |
| notes | New in the 2/30 Bn diary pass (README (d), 'consider a separate stand'). The only large infantry fight of 2/30 on the island (awm52-2-30:p138). start 08:00 = O.C. D Coy's report that his standing patrol had met an enemy patrol on the S. Mandai soon after daybreak (awm52-2-30:p26); C Coy patrol met the enemy at the Mandai Rd junction 08:30 (awm52-2-30:p26); D Coy heavily engaged 10:40 (awm52-2-30:p26); end 11:30 = C Coy clear and the Bn moving to the RV (awm52-2-30:p27); D Coy broke contact 11:00-11:30 but was followed to about a mile short of the RV, arriving 13:10 (awm52-2-30:p27; awm52-2-30:p142). The withdrawal was ordered (10:20-10:45) for a 27 Bde counter-attack on Bukit Panjang that proved impracticable, not forced, but D Coy left surrounded on three sides (awm52-2-30:p27; awm52-2-30:p140-141). Baluch attack (zero 11:00) never reached its start line (awm52-2-30:p26; awm52-2-30:p140). First time the J followed up a 2/30 break with vigour: 'hitherto contact had but to be broken and the rate of withdrawal was decided by ourselves' (awm52-2-30:p141). def_men_hi = establishment; no field return after 27 Dec. att_units not identified by the diary (Guards Div sector, cf. S36). lat/lon = Mandai Rd - Woodlands Rd junction area (map/campaign/island_dispositions.csv, Bukit Mandai 1.404, 103.775), +-1 km. |
| alt_ja | (empty) |

## 3. `units/strength_manual.csv`

Six `action=add` rows; `strength_timeline.csv` rebuilt with `build_strength.py` over the landed batches. The rebuild added exactly these
six rows (278 rows, was 272; diff checked) and changed nothing else. `men` = officers + ORs; the split is in `note`.

| unit | date | men | kind | basis | conf | src | note (short) |
|---|---|---|---|---|---|---|---|
| C_2_30AIF | 1941-12-06 | 853 | reported | stated | h | awm52-2-30:dec-p45 | AF W.3008/3009: 36 offrs, 817 ORs |
| C_2_30AIF | 1941-12-13 | 806 | reported | stated | h | awm52-2-30:dec-p50 | 34 offrs, 772 ORs |
| C_2_30AIF | 1941-12-20 | 800 | reported | stated | h | awm52-2-30:dec-p55 | 33 offrs, 767 ORs |
| C_2_30AIF | 1941-12-27 | 791 | reported | stated | h | awm52-2-30:dec-p60 | 35 offrs, 756 ORs; last return before contact |
| C_2_30AIF | 1942-02-15 | 1160 | after_loss | stated | m | awm52-2-30:app-p4 | PW total (57 offrs) of 1,300 ever on strength; 97 battle casualties, 43 repatriated |
| C_2LOYALS | 1942-01-24 | 240 | reported | stated | m | awm52-2-30:p14 | 3 coys only: A 90, C 30, HQ 120 |

Not added (no strength figure): 9 Jan "brought to W.E." (noted in the 27 Dec row), the 15 Jan Gemas losses (in S23 `c_losses`), and the
reinforcement drafts of 16, 17 and 22 Jan (+89, 40 sent back, +45). The existing 14 Jan row (Duffy's party, 38, wig11:462) agrees with the
diary (awm52-2-30:p49) and was left as it is.

## 4. Proposals not applied or applied differently

| stand | proposal | what was done |
|---|---|---|
| S22 | `end` 18:00 or 15 Jan 11:15 | kept 18:00; dispersal and return in `cut_off_men` |
| S22 | `att_arty_note`: own fire plan did not fire | put in `outcome_note` (the field is the attacker's artillery) |
| S22 | `c_losses` "2 wounded in night patrols" | not used: the diary passages give one linesman wounded at the cut line (p.57) and Lt Head (p.48); recorded those |
| S23 | `def_units` add 30 Bty C Tp and 2 x 2-pdr | no change: already C_2_15FD and C_4ATKAUS |
| S23 | `att_units` "one Regt plus Arty + Tanks" | `att_units` unchanged (J_MUKAIDE;J_1TK;J_9BDE;J_11INF already); coded into `att_men_lo/hi` |
| S33 | `end` | kept 21:00; 2/30's 19:20 departure in `notes` |
| S36 / Mandai | new or alt row | new stand S53 |
| S42 | `notes` | applied; the narrative's "three armoured cars" at Nee Soon on 12 Feb (vs Kirby's 3 tanks, 15:00) recorded there, not in `j_losses` |
