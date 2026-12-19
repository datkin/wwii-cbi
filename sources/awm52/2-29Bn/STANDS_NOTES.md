# Proposed changes to `analysis/stands/stands.csv` from the 2/29 Bn war diary (AWM52 8/3/29/7)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.3); see
`analysis/stands/CHANGELOG_awm52_2-29.md` for every change, the options chosen and the proposals not applied. The text below is the
proposal as written.

These are proposals only: stands.csv has **not** been edited. Citations use `awm52-2-29:pNN` (PDF page numbers; see `README.md`
and `transcript.md`). Times are Malayan local time. Each item says **field: current → proposed**, followed by the evidence.
Priority: **A** = a fix to a number or time backed by the unit's own account; **B** = adding a unit or a note; **C** = a new stand candidate.
**Caveat for every Jan–Feb item:** the log for 1 Jan – 15 Feb was written up from recollection and signed 1 Apr 42 (awm52-2-29:p104).
Its times are reconstructed. The CO's typescript substitutes for 9–10 Feb (awm52-2-29:p137-146) are the better version for those days.

## Bakri and Parit Sulong

**S26 Bakri (A)**
- `start`: 1942-01-18T06:00 → **1942-01-17T19:00** (or keep 06:00 18th and note it). 2/29 Bn (less D Coy) was in a perimeter at the 101 mile
  peg by 1800 on 17 Jan, met a road block 2½ mi W, and was attacked and mortared from 1900 (8 wounded), with a truck ambushed at a
  block at 2130 (awm52-2-29:p110-111).
- `att_tanks`: add "**2/29 diary: 5 light tanks 0645 and 3 more 0715 (at 400x), 8 destroyed by the fwd and rear 2-pdrs; A.P. without effect, H.E.
  effective**" (awm52-2-29:p111). With 2/4 A-Tk (0745, 9) this makes **two Australian unit diaries for the morning of 18 Jan** against
  JACAR's night of 19/20.
- `alt_ja`: add "2/29 diary: tank attack 0645–0715 18 Jan, 8 tanks (awm52-2-29:p111); no tank attack recorded 19/20 Jan". **Raise confidence
  in Kirby's date**: the J date is very probably an error.
- `j_losses`: "8 tanks destroyed 18 Jan (kirby1:5280)" → **"8 tanks (Kirby; 2/29 diary awm52-2-29:p111) / 9 (2/4 A-Tk)"**.
- `def_atk_guns`: add "**2 x 2-pdr of the troop sited fwd and rear on the Muar rd W of 2/29; both 'demobilised' (disabled) by the rear guard 1930
  19 Jan**" (awm52-2-29:p111; awm52-2-29:p115).
- `outcome_note`: add "**road block 500x E of 2/29 Bn HQ by 1000 18 Jan; CO Lt Col Robertson mortally wounded at it ~1100; block near X-rds cleared
  by 2/19 carriers and A Coy 1200–1700 18 Jan**" (awm52-2-29:p111-112). This puts infiltration blocks behind 2/29 a day before Kirby's dawn
  19 Jan and two days before JACAR's printed 20th. Record in `alt_ja`.
- `outcome_note`: add "**2/29 ordered to cut back to 2/19 at 1815 19 Jan; caught on open ground by MG, Maj Olliff (CO) killed, Bn split: 7 offrs
  190 ORs (Maher) reached 2/19, 7 offrs 150 ORs (Morgan) went cross-country to Yong Peng**" (awm52-2-29:p114). The current c_losses text "part of 2/29 lost or captured
  trying to reach Yong Peng (kirby1:5338)" can cite this.
- `c_losses`: add "2/29: CO and successor (Robertson 18th, Olliff 19th) killed; 2 A/Tk guns and 4 carriers lost 19 Jan (awm52-2-29:p112; awm52-2-29:p114-115)".
- `def_men_basis`: add "**2/29 at Bakri ≈ 700 (Bn less D Coy: 31 Dec strength 33/759 less D Coy 5/71 and B Ech)**" (awm52-2-29:p22; awm52-2-29:p120). This is
  consistent with the current 3,000–4,000.
- `def_units`: keep C_4ATKAUS. Note that **D Coy 2/29 was not at Bakri** (with 2/26 at Batu Anam; awm52-2-29:p111; awm52-2-29:p131).
- `end`: 1942-01-20T07:00. Keep. The 2/29 remnant moved off with 2/19 at 0730 on 20 Jan (awm52-2-29:p115).

**S26/S27 boundary: the road block of 20 Jan (B)**
- `notes` (S26 or S27): add "**main road block on the Bakri–Parit Sulong rd met 1200 20 Jan, cleared 1930–2000 by C Coy 2/19 and B Coy 2/29 with the
  bayonet, block cut with axes**" (awm52-2-29:p115-116). The p.23 sketch labels it "Main road block 20 Jan". This matches JACAR's II/5 block on
  the printed 20th, but it fell in about 8 h of fighting rather than "two days".

**S27 Parit Sulong (A)**
- `att_tanks`: "yes, light tanks; 'a number' lost (kirby1:5388)" → add "**2/29 diary: 3 tanks 1000 21 Jan (2 KO by arty, 1 by A/Tk rifle); 3 at 1930 (driven off by
  rear 25-pdr); 5 at 2030 (1 destroyed by 25-pdr H.E. at 50x, ≥2[?] disabled); 5 more 0830 22 Jan**" (awm52-2-29:p117-118).
- `alt_ja`: the current "J mentions no Japanese tanks at Parit Sulong vs Kirby 'a number' lost" → add "**2/29 diary supports Kirby: three tank attacks 21 Jan,
  about 4–6 claimed KO or disabled**" (awm52-2-29:p117).
- `j_losses`: add "tanks: 2/29 claims 3 KO + 1 destroyed + ≥2[?] disabled, 21 Jan (awm52-2-29:p117)", conf low.
- `def_atk_guns`: J "no AT guns; 25-pdrs used in the AT role" → confirmed. Add "**1 x 25-pdr at rd corner (rear of perimeter) from 0800 21 Jan; A/Tk rifles**"
  (awm52-2-29:p116-117).
- `start`: 1942-01-21T00:00 → **1942-01-21T07:30** if `start` means first contact at the bridge: the column reached the Kankar rd at 0730 and found the bridge held
  (awm52-2-29:p116). Or keep 00:00 (04:00 is the first entry dated at Parit Sulong).
- `end`: 1942-01-22T09:00 → **1942-01-22T09:30** (dispersal order 0930; 5 tanks within 50x at 0830; awm52-2-29:p118).
- `c_losses`: add "Capt Maher (commanding 2/29) killed 2200 21 Jan; ~15 badly wounded refused passage without surrender; non-walking wounded left 22 Jan"
  (awm52-2-29:p117-118).
- `air`: add "own air supply drop 0800 22 Jan (3 aircraft; food and medical stores, morphia exhausted)" (awm52-2-29:p118). This agrees with JACAR.

**Strength timeline (`units/strength_timeline.csv`, C_2_29AIF) (A)**
- Add rows with `src` awm52-2-29:
  1941-12-06 off 37, ors 841, kind reported (AF W.3008/3009; p36, p38);
  1941-12-28 off 35, ors 758 (p88, p90);
  1941-12-31 off 33, ors 759, +3/7 attached (p22);
  1942-01-19 off 7, ors 190 (Maher group, p114) — this corroborates the existing wig12:392 row; add a second row off 7, ors 150 for the Morgan group (p114);
  1942-01-24 men 130, kind after_loss (p119) — corroborates wig12:884 and dates it;
  1942-01-28 men 746, kind reported, note "reformed with ~540 reinfs landed 24 Jan" (p120; p134).
- Note: the 130 **excludes D Coy (5/71) and B Ech**. Casualties "over 500" (awm52-2-29:p133).

## Other mainland stands

**S24 Batu Anam / Paya Lang (B)**
- `def_units`: add "**D Coy 2/29 (under 2/26 Bn, right fwd, from 0600 18 Jan; withdrawn 0300 19 Jan)**" (awm52-2-29:p131). Its def_men_basis "2/29 sent to Bakri" should
  say "less D Coy".

**S33 Namazie Estate / MS 42–44 (B)**
- `def_units` / `notes`: add "**D Coy 2/29 with 2/26 near Rengam, 25–27 Jan; 'strong enemy attack with MG and mortar fire' 1400 27 Jan; 3 wounded**" (awm52-2-29:p131).

**S47 Mersing / Kahang sector (no change)**: the battalion held Kahang aerodrome and Bukit Langkap 8–22 Dec without contact (awm52-2-29:p6-16). Nothing for the stand table.

## Singapore Island

**S35 Tengah airfield – Bulim (A)**
- `start`: 1942-02-09T10:00 → **1942-02-09T07:15** (2/29 in position at the Tengah rd junc; enemy fire 400 yd away from 0730). First attack **1130**: about 200 infantry
  on C Coy, beaten off, est. 80–90 dead (awm52-2-29:p139). Keep 10:00 if `start` means the first J assault on the regrouped brigade.
- `def_men_basis`: add "**2/29 ~700 (746 on 28 Jan, awm52-2-29:p120) with Saggers' AASC force and a pl 2/4 MG under comd**" (awm52-2-29:p139).
- `outcome_note`: add "2/29: Ama Keng counter-attack ordered 0845, cancelled 1210; ordered to Bulim 1400, rear line crossed 1500; Bulim position 1900 (685185–683173)"
  (awm52-2-29:p139-140). This agrees with Kirby's "Taylor withdrew on own initiative to Bulim by 15:00": the diary says the order came from 22 Bde.
- `j_losses`: add "2/29 claims est. 80–90 dead, C Coy front 1130 (awm52-2-29:p139)", conf low.
- `notes`: "2/19 and 2/20 men passing back 'out of control', one party of ~50 with an officer would not hold a line" (awm52-2-29:p139). This bears on def_state.
- `end`: 1942-02-10T06:00 → **1942-02-10T05:35** (withdrawal from Bulim began; awm52-2-29:p141; awm52-2-29:p143).

**S37 Jurong Line (B)**
- `outcome_note`: add "2/29 reached its sector (N-S line from 400x S of Bt Panjang rd 703193 to W Bt Timah) 0630 10 Feb with its right on the road because the Argylls were
  only holding the road; enemy attacked along the road; Argylls withdrew 0900, 2/29 left alone fell back 0920 to Keat Hong (7119) and at 1215 to Bt Panjang X-rds"
  (awm52-2-29:p125-126; awm52-2-29:p143-145). This fits Kirby's "abandoned piecemeal": here the break came under attack along the road in the morning, not at 15:00.

**S38 Bukit Panjang – Bukit Timah road (A)**
- `start`: 1942-02-10T20:00 → **1942-02-10T19:15** (heavy fighting as Japanese followed the Indians through; awm52-2-29:p126; awm52-2-29:p145). The battalion was in position from 1530
  (B 742196, D 748198, HQ 748195, C 747193).
- `j_losses`: "3 + 1 tanks destroyed (kirby1:6697, 6703)" → add "**2/29: tanks into the centre of the position 2015, 2 destroyed**" (awm52-2-29:p127; awm52-2-29:p146). D Coy: "three tanks
  came down rd" at 2000 (awm52-2-29:p131).
- `end`: 1942-02-11T00:00 → keep, but add "**2/29 withdrew 2230 with 12 Bde consent; B Coy lost; C, D, HQ down the pipeline**" (awm52-2-29:p127; awm52-2-29:p146).
- `def_men_basis`: "stated ~1,300 incl. 2/29 (kirby1:6683)". 2/29 here was B, C, D and HQ Coys only. **A Coy had gone back along the Jurong rd at 1500**
  (awm52-2-29:p126; awm52-2-29:p145).
- `notes`: 2/29 learned it was under 12 Ind Bde only at 1400 (Bowring) and 2300 (CO); "the first intimation recd of this fact" (awm52-2-29:p142). Command-failure evidence.

**S39 / S40 area, 11 Feb (B)**
- `notes` (S40 or S39): add "2/29 (~30–150 men) moved N up the Bukit Timah rd behind 18 Div Recce Bn at 0650 11 Feb; held hill 768142 S of Reformatory Rd while the Sherwood
  Foresters attacked hill 765142; withdrew 2000 when flanks were empty" (awm52-2-29:p127-129).

**S41 Holland Road arc / S45 perimeter (B)**
- `def_units` (the 22/27 Aus Bde perimeter, 13–15 Feb): add **C_2_29AIF**: Bukit Besar 796112 on 13 Feb (A 795113, B 795110), then Pierce Rd hill 798107 on 14–15 Feb, with
  an S.S.V.R. company (awm52-2-29:p129-130). If no stand covers the Farrer Rd – Pierce Rd sector of the AIF perimeter, this is a **C** candidate. D Coy 2/29 was
  attached to 2/18 Bn in the Holland Rd area 11–15 Feb: an attack was driven off at 1000 on 12 Feb, with 1 offr killed and 12 ORs wounded (awm52-2-29:p131-132). That supports **S41**.
- `end` (perimeter): cease fire "from 1500 hrs" was ordered at 1400; "all firing ceased" at **1830**. Heavy shelling 1730, 2 killed (awm52-2-29:p130).
  D Coy: "ordered to cease fire" at **2030** (awm52-2-29:p132). Compare S45's 20:30.

## Calibration points

- **A/Tk ammunition:** both the 2-pdr at Bakri and the 25-pdr at Parit Sulong found **A.P. failed to stop light tanks and H.E. destroyed them**
  (awm52-2-29:p111; awm52-2-29:p117). With 2/4 A-Tk's "rounds hit but failed to stop them", this supports a rule that the first hits on light tanks at short range often
  fail to stop them, so the kill comes from guns in depth.
- **Infantry against tanks without AT guns:** on 21 Jan a 25-pdr in the perimeter plus A/Tk rifles repelled three tank attacks in one day
  (awm52-2-29:p117). With improvised AT and a road the tanks must use, the result was not "broken". The pocket fell to encirclement and attrition, not to tanks.
- **Reconstituted unit quality:** 746 men on 28 Jan, about 70% reinforcements 4 days off the ship. "Never advanced beyond Pl tng"; most reinforcements "completely
  exhausted" after 48 h without sleep; 40–50 men drifted away (awm52-2-29:p135-136; awm52-2-29:p146-147). For the island stands, 2/29 should carry a **low training/cohesion
  state**, not "fresh". The CO also states that the battalion "was never forced to retreat by superior enemy strength": every withdrawal was ordered or followed flanking
  units (awm52-2-29:p146). This is the command-and-control pattern already noted for S37.
