# Stands table: changes from the 2/29 Bn AIF war diary (2026-12-19)

Applies the proposals in `sources/awm52/2-29Bn/STANDS_NOTES.md` (AWM52 8/3/29/7, 2/29th Australian Infantry Battalion war diary,
Dec 1941 - Feb 1942) to `stands.csv`, and adds the battalion's strengths to `units/strength_manual.csv`. Not committed.

**Conventions.**
- Citation: `awm52-2-29:pNN` (PDF page numbers; see `sources/awm52/2-29Bn/README.md`). The 2/4 A-Tk Regt diary, cited once (S26
  `j_losses`, `alt_ja`), keeps its own form `awm52:4/4/4/12@p.24`. Every citation used in a changed field was also appended to that
  stand's `sources`.
- **Reliability.** The December log is contemporary. The Jan-Feb log (pp.104-130) was "compiled solely from personal recollections" and
  signed 1 Apr 42 (awm52-2-29:p104). The CO's typescript substitute entries for 9-10 Feb (pp.137-146) correct it for those days but were
  also written after the event. Every changed time says which of these it rests on, in the row's `notes`; S26 start and S27 start and end
  rest on the Jan-Feb log alone.
- Times are Malayan local time (the diary uses it; no conversion needed).
- "Add" proposals were appended to the existing text with "; " (`def_units` and `sources` with ";"). Nothing was removed. Two clauses
  were rewritten in place and are shown in full: S26 `j_losses` (Kirby's 8 tanks now also cited to the diary, with 2/4 A-Tk's 9) and
  S26 `c_losses` (the diary cite added to Kirby's "part of 2/29 lost"); S24 `def_men_basis` "2/29 sent to Bakri" became "2/29 (less D Coy)
  sent to Bakri". In the table, an appended change shows the old text truncated with "(kept)" and the new text as "+ ...".
- **Diary against JACAR.** Where the diary disagrees with the JACAR 25th Army summaries, the existing value stays and the diary's version
  goes into `alt_ja`: the Bakri tank attack (diary 18 Jan morning with Kirby; J night 19/20), the road blocks behind 2/29 (diary 18 Jan;
  Kirby dawn 19th; J printed 20th) and tanks at Parit Sulong (diary three attacks on 21 Jan with Kirby; J none). In each case the diary
  sides with the value already in the field, so no field was overwritten on a JACAR conflict.
- **Values replaced because they were inferences or codings**, not stated times: S27 `start` 00:00 (a date-only coding of Kirby's
  "morning of the 21st") and `end` 09:00 (Kirby gives no hour); S35 `start` 10:00 (a coding of Kirby's "during the morning") and `end`
  06:00 (the hold-until time of Bennett's order; Kirby "shortly before dawn"). S26 `start` 06:00 18 Jan (dawn tank attack) and S38 `start`
  20:00 were Kirby's, replaced as the notes propose because the diary has first contact earlier at the same position.
- `duration_h` recomputed wherever `start` or `end` changed, rounded to the nearest hour half-to-even, as in the existing column.
- The text is kept ASCII, like the rest of `stands.csv` ("2 1/2", ">=", "-").
- `outcome`: no proposal touched it; none changed.

**Options chosen** (where the notes offered a choice): S26 `start` → 17 Jan 19:00 (first contact at the Bakri perimeter); S27 `start` →
07:30 (first contact at the bridge); S35 `start` → 07:15 as proposed (in position; enemy fire and air attack from 07:30, first ground
attack 11:30, all in `notes`); the 20 Jan road block in S26 `notes` (it falls between S26's end and S27's start); the S39/S40 11 Feb item
in S40 `notes` (the Sherwood Foresters are in S40); S38 "withdrew 22:30" in `outcome_note`; the perimeter cease-fire times in S45
`notes` for comparison with its 20:30 end.

**Totals.** 54 field changes (53 distinct fields; S26 `c_losses` was changed twice) in 10 existing stands (S24, S26, S27, S33, S35,
S37, S38, S40, S41, S45; 10 of them are the `sources` additions). No new stands. Five times change: S26 start, S27 start and end, S35
start and end, S38 start. Four durations change: S26 49 → 60 h, S27 33 → 26 h, S35 20 → 22 h, S38 4 → 5 h. Unit id added to
`def_units`: C_2_29AIF (S24, S33, S41, for D Coy); it already exists in `units/units.csv` (row 45), so no unit rows were added and
no ids are missing.

## 1. Changes

| # | stand | field | old value | new value | source | reason |
|---|---|---|---|---|---|---|
| 1 | S26 | start | 1942-01-18T06:00 | 1942-01-17T19:00 | awm52-2-29:p110-111 | 2/29 perimeter at the 101 mile peg by 18:00 17 Jan, attacked and mortared from 19:00 (awm52-2-29:p110-111); Jan-Feb log only (written from memory) |
| 2 | S26 | att_tanks | light tanks, 8 destroyed in dawn attack 18th (kirby1:5280); … (kept) | + 2/29 diary: 5 light tanks 06:45 and 3 more 07:15 (at 400x), 8 destroyed by the fwd and rear 2-pdrs; A.P. without effect, H.E. effective (awm52-2-29:p111) | awm52-2-29:p111 |  |
| 3 | S26 | alt_ja | tank attack: J night 19/20 Jan (jacar:C14110760100@0899) vs … (kept) | + tank attack: 2/29 diary 06:45-07:15 18 Jan, 8 tanks, no tank attack recorded 19/20 Jan (awm52-2-29:p111): with the 2/4 A-Tk diary (07:45 18 Jan, awm52:4/4/4/12@p.24) two Australian unit diaries support Kirby's 18 Jan, J date very probably an error; road blocks behind 2/29: 2/29 diary block 500x E of 2/29 Bn HQ by 10:00 18 Jan, cleared 12:00-17:00 18 Jan (awm52-2-29:p111-112), a day before Kirby's dawn 19 Jan and two days before J's printed 20th | awm52-2-29:p111;awm52:4/4/4/12@p.24;awm52-2-29:p111-112 | diary agrees with Kirby against JACAR; JACAR values kept in alt_ja, Kirby values kept in the fields |
| 4 | S26 | j_losses | 8 tanks destroyed 18 Jan (kirby1:5280); Guards Div 17-22 Jan (S25-S28 together): 348 killed (26 off.) + 253 wounded = 601 of 5,694 engaged, of which 5 Gds 374, 4 Gds 183, 14 Tk 30 (J Table 2, jacar:C14110760300@0912); Kirby 'a tank company + infantry equivalent to a battalion' (kirby1:5403) | 8 tanks destroyed 18 Jan (kirby1:5280; 2/29 diary awm52-2-29:p111) / 9 (2/4 A-Tk, awm52:4/4/4/12@p.24); Guards Div 17-22 Jan (S25-S28 together): 348 killed (26 off.) + 253 wounded = 601 of 5,694 engaged, of which 5 Gds 374, 4 Gds 183, 14 Tk 30 (J Table 2, jacar:C14110760300@0912); Kirby 'a tank company + infantry equivalent to a battalion' (kirby1:5403) | awm52-2-29:p111;awm52:4/4/4/12@p.24 | second and third Australian sources for the 18 Jan tank losses |
| 5 | S26 | def_atk_guns | 1 troop 2/4 AT Regt (2-pdrs) with 2/29 (kirby1:5268); J: for… (kept) | + 2 x 2-pdr of the troop sited fwd and rear on the Muar rd W of 2/29; both 'demobilised' (disabled) by the rear guard 19:30 19 Jan (awm52-2-29:p111; awm52-2-29:p115) | awm52-2-29:p111;awm52-2-29:p115 |  |
| 6 | S26 | outcome_note | tank attack repulsed 18th; J road blocks behind 2/29 and the… (kept) | + 2/29 diary: road block 500x E of 2/29 Bn HQ by 10:00 18 Jan; CO Lt Col Robertson mortally wounded at it ~11:00; block near X-rds cleared by 2/19 carriers and A Coy 12:00-17:00 18 Jan (awm52-2-29:p111-112); 2/29 ordered to cut back to 2/19 at 18:15 19 Jan, caught on open ground by MG, Maj Olliff (CO) killed, Bn split: 7 offrs 190 ORs (Maher) reached 2/19, 7 offrs 150 ORs (Morgan) went cross-country to Yong Peng (awm52-2-29:p114) | awm52-2-29:p111-112;awm52-2-29:p114 |  |
| 7 | S26 | c_losses | Jats severe casualties, CO + adjutant killed (kirby1:5332); part of 2/29 lost or captured trying to reach Yong Peng (kirby1:5338); Duncan killed 20th; J (S25-S27, 17-22 Jan): >=2,000 killed and wounded, 398 POW, brigade commander killed; 8 field guns, 9 AT guns, 19 carriers/tanks, 178 lorries captured (jacar:C14110760200@0903;jacar:C14110760300@0911) | Jats severe casualties, CO + adjutant killed (kirby1:5332); part of 2/29 lost or captured trying to reach Yong Peng (kirby1:5338; awm52-2-29:p114); Duncan killed 20th; J (S25-S27, 17-22 Jan): >=2,000 killed and wounded, 398 POW, brigade commander killed; 8 field guns, 9 AT guns, 19 carriers/tanks, 178 lorries captured (jacar:C14110760200@0903;jacar:C14110760300@0911) | awm52-2-29:p114 | cite the diary for the Morgan group |
| 8 | S26 | c_losses | Jats severe casualties, CO + adjutant killed (kirby1:5332); … (kept) | + 2/29: CO and successor (Robertson 18th, Olliff 19th) killed; 2 A/Tk guns and 4 carriers lost 19 Jan (awm52-2-29:p112; awm52-2-29:p114-115) | awm52-2-29:p112;awm52-2-29:p114-115 |  |
| 9 | S26 | def_men_basis | Muar force total 4,000 (prasad:5092); 2/19 ~700 (wig12:168);… (kept) | + 2/29 at Bakri ~700 (Bn less D Coy: 31 Dec strength 33 offrs/759 ORs less D Coy 5/71 and B Ech) (awm52-2-29:p22; awm52-2-29:p120) | awm52-2-29:p22;awm52-2-29:p120 |  |
| 10 | S26 | notes | Senshi Sosho: Kokushi unit broke off after hard fighting at … (kept) | + start 17 Jan 19:00 (was 18 Jan 06:00): 2/29 Bn (less D Coy) in a perimeter astride the road at the 101 mile peg by 18:00 17 Jan, road block found 2 1/2 mi W, attacked and mortared from 19:00 (8 wounded), truck ambushed at a block 21:30 (awm52-2-29:p110-111); the Jan-Feb log, written from memory and signed 1 Apr 42 (awm52-2-29:p104), is the only basis for this time; D Coy 2/29 was not at Bakri (with 2/26 at Batu Anam; awm52-2-29:p111; awm52-2-29:p131); end kept: the 2/29 remnant moved off with 2/19 at 07:30 20 Jan (awm52-2-29:p115); after the break-out: main road block on the Bakri-Parit Sulong rd met 12:00 20 Jan, cleared 19:30-20:00 by C Coy 2/19 and B Coy 2/29 with the bayonet, block cut with axes (awm52-2-29:p115-116; the p.23 sketch labels it 'Main road block 20 Jan'); this matches J's II/5 Gds block on the printed 20th, but it fell in about 8 h of fighting rather than two days | awm52-2-29:p110-111;awm52-2-29:p104;awm52-2-29:p111;awm52-2-29:p131;awm52-2-29:p115;awm52-2-29:p115-116 |  |
| 11 | S26 | duration_h | 49 | 60 |  | start/end changed (60 h, rounded half-even as in the column) |
| 12 | S27 | start | 1942-01-21T00:00 | 1942-01-21T07:30 | awm52-2-29:p116 | old 00:00 was a date-only coding (Kirby: attempt on the bridge "on the morning of the 21st"); column reached the Kankar rd 07:30 and found the bridge held (awm52-2-29:p116); Jan-Feb log only |
| 13 | S27 | end | 1942-01-22T09:00 | 1942-01-22T09:30 | awm52-2-29:p118 | old 09:00 had no stated hour (Kirby: "that morning"); dispersal order 09:30, 5 tanks within 50x at 08:30 (awm52-2-29:p118); Jan-Feb log only |
| 14 | S27 | att_tanks | yes, light tanks; 'a number' lost (kirby1:5388) (kept) | + 2/29 diary: 3 tanks 10:00 21 Jan (2 KO by arty, 1 by A/Tk rifle); 3 at 19:30 (driven off by rear 25-pdr); 5 at 20:30 (1 destroyed by 25-pdr H.E. at 50x, >=2[?] disabled); 5 more 08:30 22 Jan (awm52-2-29:p117-118) | awm52-2-29:p117-118 |  |
| 15 | S27 | alt_ja | prep: J all-round company perimeters ~80 m across with outpo… (kept) | + tanks: 2/29 diary supports Kirby: three tank attacks 21 Jan, about 4-6 claimed KO or disabled (awm52-2-29:p117) | awm52-2-29:p117 | diary conflicts with JACAR (no tanks); recorded here, att_tanks keeps Kirby |
| 16 | S27 | j_losses | total 16-22 Jan: a tank company and ~1 bn of infantry (kirby… (kept) | + tanks: 2/29 claims 3 KO + 1 destroyed + >=2[?] disabled, 21 Jan (awm52-2-29:p117; low confidence) | awm52-2-29:p117 |  |
| 17 | S27 | def_atk_guns | J: no AT guns; 25-pdrs used in the AT role, one sited at the… (kept) | + 2/29 diary confirms: 1 x 25-pdr at rd corner (rear of perimeter) from 08:00 21 Jan; A/Tk rifles (awm52-2-29:p116-117) | awm52-2-29:p116-117 |  |
| 18 | S27 | c_losses | heavy; wounded left and massacred (kirby1:5402); 2/29 muster… (kept) | + Capt Maher (commanding 2/29) killed 22:00 21 Jan; ~15 badly wounded refused passage without surrender; non-walking wounded left 22 Jan (awm52-2-29:p117-118) | awm52-2-29:p117-118 |  |
| 19 | S27 | air | J: low-flying aircraft (kirby1:5388); J: Japanese bombing se… (kept) | + own air supply drop 08:00 22 Jan (3 aircraft; food and medical stores, morphia exhausted) (awm52-2-29:p118) | awm52-2-29:p118 |  |
| 20 | S27 | notes | Senshi Sosho: 'almost destroyed' 22nd. Sustained cut-off wit… (kept) | + start 07:30 21 Jan (was 00:00, a date-only coding; Kirby 'morning of the 21st'): the column reached the Kankar rd and found the bridge held (awm52-2-29:p116); end 09:30 22 Jan (was 09:00, Kirby gives no hour): dispersal order 09:30, 5 tanks within 50x at 08:30 (awm52-2-29:p118); the Jan-Feb log, written from memory and signed 1 Apr 42 (awm52-2-29:p104), is the only basis for both times | awm52-2-29:p116;awm52-2-29:p118;awm52-2-29:p104 |  |
| 21 | S27 | duration_h | 33 | 26 |  | start/end changed (26 h, rounded half-even as in the column) |
| 22 | S24 | def_units | C_27AUSBDE;C_2_26AIF;C_2_30AIF | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2_29AIF | awm52-2-29:p131 | D Coy 2/29 under 2/26 Bn (awm52-2-29:p131) |
| 23 | S24 | def_men_basis | 2 bns establishment; 2/29 sent to Bakri | 2 bns establishment; 2/29 (less D Coy) sent to Bakri (awm52-2-29:p131) | awm52-2-29:p131 | D Coy stayed with 2/26 |
| 24 | S24 | notes | End time approximate; withdrawal decided evening 18 Jan. (kept) | + D Coy 2/29 under 2/26 Bn, right fwd, from 06:00 18 Jan; withdrawn 03:00 19 Jan (awm52-2-29:p131) | awm52-2-29:p131 |  |
| 25 | S33 | def_units | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2GORDON;C_2_15FD | C_27AUSBDE;C_2_26AIF;C_2_30AIF;C_2GORDON;C_2_15FD;C_2_29AIF | awm52-2-29:p131 | D Coy 2/29 with 2/26 near Rengam (awm52-2-29:p131) |
| 26 | S33 | notes | (empty) | D Coy 2/29 with 2/26 near Rengam, 25-27 Jan; 'strong enemy attack with MG and mortar fire' 14:00 27 Jan; 3 wounded (awm52-2-29:p131) | awm52-2-29:p131 |  |
| 27 | S35 | start | 1942-02-09T10:00 | 1942-02-09T07:15 | awm52-2-29:p139 | 2/29 in position at the Tengah rd junc 07:15, enemy fire 400 yd away from 07:30 (awm52-2-29:p139); old 10:00 was a coding of Kirby's 'during the morning'; CO's typescript |
| 28 | S35 | end | 1942-02-10T06:00 | 1942-02-10T05:35 | awm52-2-29:p141;awm52-2-29:p143 | withdrawal from Bulim began 05:35 (awm52-2-29:p141; awm52-2-29:p143); old 06:00 was the ordered hold-until time, Kirby 'shortly before dawn'; CO's typescript |
| 29 | S35 | def_men_basis | 2/18 ~400; 2/19, 2/20 ~1 coy each; ASRB 440; 2/29 + Jind (kept) | + 2/29 ~700 (746 on 28 Jan, awm52-2-29:p120) with Saggers' AASC force and a pl 2/4 MG under comd (awm52-2-29:p139) | awm52-2-29:p120;awm52-2-29:p139 |  |
| 30 | S35 | outcome_note | planned 13:00 counter-attack cancelled; Taylor withdrew on o… (kept) | + 2/29: Ama Keng counter-attack ordered 08:45, cancelled 12:10; ordered to Bulim 14:00, rear line crossed 15:00; Bulim position 19:00 (685185-683173) (awm52-2-29:p139-140); agrees with Kirby's 15:00, but the diary has the order coming from 22 Bde, not Taylor's own initiative | awm52-2-29:p139-140 |  |
| 31 | S35 | j_losses | (empty) | 2/29 claims est. 80-90 dead, C Coy front 11:30 (awm52-2-29:p139; low confidence) | awm52-2-29:p139 |  |
| 32 | S35 | notes | (empty) | start 07:15 9 Feb (was 10:00): 2/29 in position at the Tengah rd junc 07:15, enemy fire heard 400 yd away and air attack (A/Tk gun hit) from 07:30, first ground attack 11:30, ~200 inf on C Coy, beaten off (awm52-2-29:p139); end 05:35 10 Feb (was 06:00): withdrawal from Bulim began (awm52-2-29:p141; awm52-2-29:p143); both times from the CO's typescript substitute entries for 9-10 Feb (awm52-2-29:p137-146), which correct the Jan-Feb log written from memory (signed 1 Apr 42, awm52-2-29:p104); they were also written after the event; def_state: 2/19 and 2/20 men passing back 'out of control', one party of ~50 with an officer would not hold a line (awm52-2-29:p139) | awm52-2-29:p139;awm52-2-29:p141;awm52-2-29:p143;awm52-2-29:p137-146;awm52-2-29:p104;awm52-2-29:p139 |  |
| 33 | S35 | duration_h | 20 | 22 |  | start/end changed (22.3333 h, rounded half-even as in the column) |
| 34 | S37 | outcome_note | abandoned piecemeal through misread perimeter instruction, b… (kept) | + 2/29 reached its sector (N-S line from 400x S of Bt Panjang rd 703193 to W Bt Timah) 06:30 10 Feb with its right on the road because the Argylls were only holding the road; enemy attacked along the road; Argylls withdrew 09:00, 2/29 left alone fell back 09:20 to Keat Hong (7119) and at 12:15 to Bt Panjang X-rds (awm52-2-29:p125-126; awm52-2-29:p143-145); fits 'abandoned piecemeal', but here the break came under attack along the road in the morning, not at 15:00 | awm52-2-29:p125-126;awm52-2-29:p143-145 |  |
| 35 | S38 | start | 1942-02-10T20:00 | 1942-02-10T19:15 | awm52-2-29:p126;awm52-2-29:p145 | heavy fighting from 19:15 as the Japanese followed the Indians through (awm52-2-29:p126; awm52-2-29:p145); CO's typescript and Jan-Feb log |
| 36 | S38 | j_losses | 3 + 1 tanks destroyed (kirby1:6697, 6703) (kept) | + 2/29: tanks into the centre of the position 20:15, 2 destroyed (awm52-2-29:p127; awm52-2-29:p146); D Coy: 'three tanks came down rd' at 20:00 (awm52-2-29:p131) | awm52-2-29:p127;awm52-2-29:p146;awm52-2-29:p131 |  |
| 37 | S38 | outcome_note | Australians stopped infantry, then medium tank column: 3 des… (kept) | + 2/29 withdrew 22:30 with 12 Bde consent; B Coy lost; C, D, HQ down the pipeline (awm52-2-29:p127; awm52-2-29:p146); end kept | awm52-2-29:p127;awm52-2-29:p146 |  |
| 38 | S38 | def_men_basis | stated ~1,300 incl. 2/29 (kirby1:6683) (kept) | + 2/29 here was B, C, D and HQ Coys only: A Coy had gone back along the Jurong rd at 15:00 (awm52-2-29:p126; awm52-2-29:p145) | awm52-2-29:p126;awm52-2-29:p145 |  |
| 39 | S38 | notes | Night tank breakthrough as at Slim River. (kept) | + start 19:15 (was 20:00): heavy fighting as the Japanese followed the Indians through; 2/29 in position from 15:30 (B 742196, D 748198, HQ 748195, C 747193) (awm52-2-29:p126; awm52-2-29:p145); the time is from the CO's typescript for 10 Feb (awm52-2-29:p145) and the Jan-Feb log written from memory (awm52-2-29:p104), both after the event; 2/29 learned it was under 12 Ind Bde only at 14:00 (Bowring) and 23:00 (CO), 'the first intimation recd of this fact' (awm52-2-29:p142): command-failure evidence | awm52-2-29:p126;awm52-2-29:p145;awm52-2-29:p145;awm52-2-29:p104;awm52-2-29:p142 |  |
| 40 | S38 | duration_h | 4 | 5 |  | start/end changed (4.75 h, rounded half-even as in the column) |
| 41 | S40 | notes | 5/11 Sikh + 2/12 FF composite bn under Parkin, in Massy Forc… (kept) | + 2/29 (~30-150 men) moved N up the Bukit Timah rd behind 18 Div Recce Bn at 06:50 11 Feb; held hill 768142 S of Reformatory Rd while the Sherwood Foresters attacked hill 765142; withdrew 20:00 when flanks were empty (awm52-2-29:p127-129) | awm52-2-29:p127-129 |  |
| 42 | S41 | def_units | C_22AUSBDE;C_2_18AIF;C_2_4MG | C_22AUSBDE;C_2_18AIF;C_2_4MG;C_2_29AIF | awm52-2-29:p131-132 | D Coy 2/29 attached to 2/18 Bn (awm52-2-29:p131-132) |
| 43 | S41 | notes | (empty) | D Coy 2/29 attached to 2/18 Bn in the Holland Rd area 11-15 Feb: attack driven off 10:00 12 Feb, 1 offr killed and 12 ORs wounded (awm52-2-29:p131-132) | awm52-2-29:p131-132 |  |
| 44 | S45 | notes | Ends by capitulation, not tactical defeat; exclude from dura… (kept) | + AIF perimeter (Farrer Rd - Pierce Rd, not covered by a stand): 2/29 at Bukit Besar 796112 on 13 Feb (A 795113, B 795110), then Pierce Rd hill 798107 14-15 Feb with an S.S.V.R. coy, under 27 Bde (awm52-2-29:p129-130); cease fire 'from 1500 hrs' ordered 14:00, heavy shelling 17:30 (2 killed), 'all firing ceased' 18:30 (awm52-2-29:p130); D Coy 2/29 'ordered to cease fire' 20:30 (awm52-2-29:p132), the same as this stand's end | awm52-2-29:p129-130;awm52-2-29:p130;awm52-2-29:p132 |  |
| 45 | S26 | sources | kirby1:5267-5284;kirby1:5322-5347;prasad:5092;wig12:168;jawi… (kept) | + awm52-2-29:p110-111;awm52-2-29:p111;awm52:4/4/4/12@p.24;awm52-2-29:p111-112;awm52-2-29:p115;awm52-2-29:p114;awm52-2-29:p112;awm52-2-29:p114-115;awm52-2-29:p22;awm52-2-29:p120;awm52-2-29:p104;awm52-2-29:p131;awm52-2-29:p115-116 |  | diary citations |
| 46 | S27 | sources | kirby1:5344-5403;wig12:884;jawiki:J_IGD@1942-01-22;jacar:C14… (kept) | + awm52-2-29:p116;awm52-2-29:p118;awm52-2-29:p117-118;awm52-2-29:p117;awm52-2-29:p116-117;awm52-2-29:p104 |  | diary citations |
| 47 | S24 | sources | kirby1:5194-5196;kirby1:5288-5289;jacar:C14110584700@1440-14… (kept) | + awm52-2-29:p131 |  | diary citations |
| 48 | S33 | sources | kirby1:5733-5781 (kept) | + awm52-2-29:p131 |  | diary citations |
| 49 | S35 | sources | kirby1:6439-6461;kirby1:6554-6562;wig15:454-464;jacar:C14110… (kept) | + awm52-2-29:p139;awm52-2-29:p141;awm52-2-29:p143;awm52-2-29:p120;awm52-2-29:p139-140;awm52-2-29:p137-146;awm52-2-29:p104 |  | diary citations |
| 50 | S37 | sources | kirby1:6563-6607;kirby1:6944-6949;jacar:C14110761400@0960 (kept) | + awm52-2-29:p125-126;awm52-2-29:p143-145 |  | diary citations |
| 51 | S38 | sources | kirby1:6585-6588;kirby1:6683;kirby1:6696-6711 (kept) | + awm52-2-29:p126;awm52-2-29:p145;awm52-2-29:p127;awm52-2-29:p146;awm52-2-29:p131;awm52-2-29:p104;awm52-2-29:p142 |  | diary citations |
| 52 | S40 | sources | kirby1:6754-6763;kirby1:6782-6783;kirby1:6811-6837;jacar:C14… (kept) | + awm52-2-29:p127-129 |  | diary citations |
| 53 | S41 | sources | kirby1:6814-6816;kirby1:6857-6858;kirby1:6892;jacar:C1411076… (kept) | + awm52-2-29:p131-132 |  | diary citations |
| 54 | S45 | sources | kirby1:6863-6866;kirby1:7013;kirby1:7035-7053;kirby1:7089-70… (kept) | + awm52-2-29:p129-130;awm52-2-29:p130;awm52-2-29:p132 |  | diary citations |

## 2. `units/strength_manual.csv` (C_2_29AIF)

Seven `action=add` rows; `strength_timeline.csv` rebuilt with `build_strength.py` over the landed batches. The rebuild added exactly these
seven rows (265 → 272) and changed nothing else (diff checked). `strength_manual.csv` has no officer/OR columns, so `men` = officers + ORs
and the split is in `note`.

| date | men | kind | basis | conf | src | note (short) |
|---|---|---|---|---|---|---|
| 1941-12-06 | 878 | reported | stated | h | awm52-2-29:p36 | AF W.3008/3009: 37 offrs, 841 ORs (p36; p38) |
| 1941-12-28 | 793 | reported | stated | h | awm52-2-29:p88 | AF W.3008/3009: 35 offrs, 758 ORs (p88; p90) |
| 1941-12-31 | 792 | reported | stated | h | awm52-2-29:p22 | 33 offrs, 759 ORs, + 3 offrs 7 ORs attached |
| 1942-01-19 | 197 | reported | stated | m | awm52-2-29:p114 | Maher group only: 7 offrs, 190 ORs; corroborates wig12:392 |
| 1942-01-19 | 157 | reported | stated | m | awm52-2-29:p114 | Morgan group only: 7 offrs, 150 ORs |
| 1942-01-24 | 130 | after_loss | stated | m | awm52-2-29:p119 | excludes D Coy (5/71) and B Ech; casualties "over 500" (p133); dates wig12:884 |
| 1942-01-28 | 746 | reported | approx | m | awm52-2-29:p120 | reformed with ~540 reinfs landed 24 Jan and D Coy (p120; p134) |

The January rows are `conf m` and their notes name the Jan-Feb log as written from memory. The existing undated wig12:884 row (130) and the
wig12:392 row (7/190) are kept unchanged.

## 3. Proposals not applied

| stand | proposal | reason |
|---|---|---|
| (new) | 22/27 Aus Bde perimeter, Farrer Rd - Pierce Rd sector, 13-15 Feb (2/29 at Bukit Besar, then Pierce Rd hill) as a **C** candidate stand | not created: no stand covers the sector, and the diary alone (no contact on the 2/29 front beyond shelling) is too thin for a row; the facts are in S45 `notes` for the cease-fire comparison |
| S26 | `end` | kept at 20 Jan 07:00, as the notes propose; 07:30 move-off in `notes` |
| S26 | `def_units` | kept (C_4ATKAUS stays); D Coy's absence in `notes` |
| S26 | raise confidence in Kirby's date | `conf` is already h; the argument is in `alt_ja` and `notes` |
| S38 | `end` | kept at 11 Feb 00:00, as the notes propose |
| S40 | `def_units` + C_2_29AIF | not proposed (notes only); 2/29 on 11 Feb in `notes` |
| S47 | no change | as the notes say |
| calibration | 2/29 as "low training/cohesion" on the island; A.P. vs H.E. against light tanks; improvised AT at Parit Sulong | rule-ledger points, not stand fields; no `def_state` change was proposed (S35/S37/S38 keep their current values) |
