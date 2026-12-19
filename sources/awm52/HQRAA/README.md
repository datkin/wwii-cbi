# HQ Royal Australian Artillery, 8th Australian Division (HQ RAA AIF Malaya), war diary, Sep 1941 – Feb 1942 (AWM52 4/1/15/3–5)

Source: three PDFs in `cache/uploads/awm52/HQRAA/` (git-ignored; never add them). Citation tag `awm52-raa`. Page numbers are PDF pages.

| PDF | AWM | Content | Cite |
|---|---|---|---|
| AWM2019.366.143.pdf, 436 pp | 4/1/15/4 | Jan 1942 log and appendices (pp.1–172), contemporary misc notes (pp.174–229), faint flimsy carbon of the Feb log (pp.233–435) | `awm52-raa:pNN` |
| AWM2019.366.144.pdf, 105 pp | 4/1/15/5 | 1–18 Feb 1942 log (feb-pp.4–73) and Appendices A, B, D, E, F, H, J (feb-pp.74–104) | `awm52-raa:feb-pNN` |
| AWM2019.366.142.pdf, 113 pp | 4/1/15/3 | Sep–Dec 1941 C.2118 summaries, field returns, location lists | `awm52-raa:dec-pNN` |

HQ RAA was the staff of the CRA, Brig C.A. Callaghan. It commanded 2/10 Fd Regt, 2/15 Fd Regt and 4 A Tk Regt, and from 31 Jan it co-ordinated all artillery in
Western Area. That included 5 Fd Regt RA, 350 Fd Bty RA and, earlier, RA 9 Ind Div under Westforce. Lt Col C.A. McEachern (CO 4 A Tk) was A/CRA from 7 to 11 Dec
and again from 6 Feb, when the CRA went to hospital with malaria. The CRA returned on 12 Feb and was made GOC AIF from 15 Feb. There is **no HQ RAA id in
`units/units.csv`**, so the CSVs and proposals use `C_8AUSDIV` for HQ-level items.

**The Jan–Feb diary is a reconstruction.** The preface (p.4) says that the original diary, with its maps, messages and orders, was burnt before the capitulation.
This version was compiled in April–May 1942 at Selarang Barracks, Changi, by the BM (Maj G.P. Hunt), the IO and the SC (Amn), and signed by Hunt and McEachern
(feb-p73). It is detailed, gives a time for each serial and is consistent with itself, but many times are "A.M.", "P.M." or "approx". It is not contemporary. The
contemporary parts are:
- the Sep–Dec file;
- the manuscript and typed notes in file 143 pp.174–229, made at Changi but drawing on interviews and notes of Feb 1942 (Notes for GOC pp.196–202; RA 18 Div, 155 Fd, 22 Mtn and 122 Fd interviews pp.181–193; ammunition notes pp.225–227);
- the Feb ammunition appendix E, compiled by the SC (Amn) from regimental returns after the capitulation.

## Files

| File | Content |
|---|---|
| `page_map.csv` | 654 rows: all 436 + 105 + 113 pages, `page,kind,date,note`. Main-file pages are plain numbers; the others are `feb-N` and `dec-N`. Odd Jan pages are blank versos. File 143 pp.235–435 (faint Feb carbon) are mapped to the feb log page and were not read. |
| `transcript.md` | 13 Jan – 18 Feb: every numbered serial with its time, condensed where routine, **verbatim for artillery fire, ammunition, guns, positions, comms and contact times**. 1–12 Jan and Dec: one line per day. Appendices with figures in full (Jan Appx A/D/E; Feb Appx A, B gun state by troop, D, E capitulation ammunition table). Appx F, H, J summarised. File 143 pp.174–229 notes, items 1–15. |
| `fire_tasks.csv` | 51 rows, house header. For a CRA diary, `battery` holds regiment/battery. Rounds are given where stated (often regimental totals for a night). |
| `ammunition.csv` | 52 rows: `date,unit,nature,held_or_fired,rounds,detail,page,conf`. Covers rations and restrictions, stocks on the island, expenditure, and the capitulation table (feb-p84). |
| `strengths.csv` | 27 rows: house header (`date,battery,officers,ors,guns_2pdr,guns_75mm,guns_25pdr,guns_45how,guns_18pdr,notes,page`). **The gun-state columns guns_25pdr, guns_18pdr and guns_45how (and guns_2pdr, guns_75mm for 4 A Tk) carry the gun states**: Appx B by troop for 1 and 8 Feb, losses, and the capitulation. Personnel is given only for HQ RAA itself (Appx D). |
| `events.csv` | 40 rows, house header: alerts, command changes, orders, equipment changes, landings, shelling, demolitions. |
| `itinerary.csv` | 12 rows: HQ RAA (Adv and Rear) moves, Dec – 18 Feb, with grid refs. |
| `engagements.csv` | 5 rows, only real engagements recorded at HQ level: Gemas C Tp 15 Jan, S Poyan boats 8 Feb, MLCs 9 Feb, 16 A Tk Bty vs tank and 13 A Tk Bty A Tp at Bukit Timah 11 Feb. |
| `STANDS_NOTES.md` | proposals for `analysis/stands/stands.csv`, not applied. |

## What the file contains

- **File 142 (Dec).** C.2118 monthly summaries for Sep–Dec, the Sep orders, weekly W.3008/3009 returns, a message form (dec-p72) and RAA Location Lists Nos 1–4 (14, 18 and 22 Dec;
  dec-pp.73–96, codenamed units). The Dec diary was read on the images. The location lists and returns are page-mapped and skimmed only. **No ammunition figures.**
  On 24 Dec HQ AIF ordered the Sedili Boom troop (3-in mortars) to re-arm with 25-pdrs and the 75 mm A Tk guns to be converted to 2-pdr "except beach guns" (dec-p70).
- **File 143 pp.1–172 (Jan).** Preface and OOB (pp.4–6), the log 1–31 Jan (79 numbered pages on the backs of naval message pads, on odd PDF pages), and Appx A, D, E.
- **File 143 pp.174–229.** Contemporary manuscript and typed notes:
  - the 4 A Tk losses table (p.179);
  - interviews with RA 18 Div, 155 Fd, 22 Mtn and 122 Fd on ammunition and fire (pp.181–193);
  - Notes for GOC on the island battle (pp.196–202);
  - Peck (pp.206–208), beach lights (p.210) and Jackson (pp.219–223);
  - ammunition notes (pp.225–227).
- **File 144 (Feb).** The cleaner carbon of the 1–18 Feb log, with Appx A (infantry and artillery locations), B (artillery locations and armament by troop, 1 and 8 Feb), D (HQ RAA
  staff), E (field artillery ammunition situation, with the capitulation table), F (beach lights), H (AA) and J (sub-unit locations 9–15 Feb, Tables 1–4).
  The Appx C, G and I traces are not in the file.

**Legibility.** The Jan typescript is good. The Feb carbon is good on white ground but grey-ground pages (feb-pp.20, 23, 31, 36, 44, 67, 73, 80, 84) defeat OCR
and were read from enhanced images. All key figures were checked on the images. The faint flimsy copy in file 143 was not needed. The transcript has **82 `[?]` and 6
`[illeg]`** marks, most on grid references and names. A few typed times look wrong: feb-p53 "1345" and "1400" for the evacuation of Holland Rd must be about
0345 and 0400, and are marked `[sic]`.

## (a) Day-by-day summary

- **Dec 1941 (Kluang, then Johore Bahru from 18–19 Dec).** SEAVIEW 1 Dec 1107; RAFFLES 6 Dec 1655. The CRA administered command of AIF Malaya 6–11 Dec, with McEachern as
  A/CRA. Recces of Gemas–Segamat 19–22 Dec. Equipment instruction 24 Dec. HQ dispersed 27 Dec.
- **1–12 Jan.** On 6 Jan 800 supercharges were allotted to the AIF (p.14). 2/10 re-armed with 24 x 25-pdr, one battery a day on 9, 10 and 12 Jan (p.16). 27 Bde Gp
  (2/15, 4 A Tk) moved to Gemas; 65 Bty went to Bakri under 45 Ind Bde. On 11 Jan regiments were held to 1st line ammunition, with no dumping without HQ RAA
  sanction (p.28). HQ RAA was given "supervision over all the arty in WESTFORCE".
- **13–20 Jan, Gemas – Segamat.** A shortage of 25-pdr ammunition in the Westforce dumps and of supercharges in Malaya (pp.38–42). **15 Jan:** C Tp 30 Bty fought the tank
  attack at the 2/30 ambush. It claimed 4 light tanks with the A Tk guns and lost 3 of 4 x 25-pdr, bogged with tractors knocked out; 2 x 2-pdr were abandoned when the
  2/30 carriers did not come (pp.54–56). The guns were replaced by 4 x 18-pdr Mk IV, as Malaya Comd had no 25-pdrs; 3 of the 4 had failed mechanically by 17 Jan
  (pp.58–64). Harassing fire at night from 20 x 25-pdr, but OPs were few and air observation was refused. Segamat bridge was blown about 0550 on 20 Jan.
- **21–28 Jan, Yong Peng – Ayer Hitam – Rengam.** Gun state 21 Jan: 2/15 20 x 25-pdr + 4 x 18-pdr; 13 A Tk Bty 10 x 2-pdr; 16 A Tk Bty 5 x 2-pdr (p.88). From 28 Jan
  the island was planned (pp.126–142). The BM's review found that Malaya Comd expected the landing in the SE and the AIF in the NW/SW, that there was no A Tk plan, and
  that the field and A Tk plans were not co-ordinated.
- **29–31 Jan, withdrawal.** 29 Bty supported 27 Bde N of Kulai all day (inf report: a "bde strength" attack broken up), then fired a time programme to 2200 (pp.142–152).
  The bridgehead plan used 2/10 + 16 x 25-pdr of 88 Fd + 350 Bty (pp.144–146). On 30 Jan Malaya Comd ordered beach guns to be sited, against the CRA's view of 29 Jan (pp.142–156).
  On 31 Jan the Causeway was blown at 0830, leaving only 20–30 yds of gap. Adv HQ RAA opened at Bukit Timah 75221598 (30 Jan, 1800).
- **1–7 Feb, island.** BRA limits for non-operational periods: 25-pdr 12, 18-pdr 25 and 4.5 how 29 rpg/day (feb-p11). HF needed Western Area approval and the GOC
  wanted observed targets only. G Tps of 6 x 4.5 how were formed in 2/10 and 2/15 on 3 Feb (feb-p17). 2/15 had 9 wireless sets of 20. No AIF CB organisation, for want
  of survey equipment (feb-p22). 22 Bde asked for 32 primary DF tasks in one battalion sector; this was cut to one per troop (feb-p19). The CRA went sick 5 Feb and
  McEachern was A/CRA from 6 Feb.
- **8 Feb.** Adv HQ RAA was shelled all day. 29 Bty opened DF at 2130 at the mouth of S Murai. 2/15 fired **4,800 rds** on 8 Feb and the night of 8/9, 90% of them after 2130,
  with the OPs out of communication (feb-p40; p.198). At ~2230 the 5 Fd Regt OP sank 1 of ~9 boats at S Poyan (feb-p35). Pasir Laba's 6-in guns were out of action by
  2345. The beach lights, with one exception, were never exposed (feb-p37).
- **9 Feb.** 2/15 lost **4 x 25-pdr, 3 x 18-pdr, 1 x 4.5 how and 4 wireless sets** (feb-p40), leaving 12 x 25-pdr, 9 x 4.5 how and 1 x 18-pdr at 2330 (feb-p44).
  15 A Tk Bty lost 5 x 75 mm beach guns and a 2-pdr. 2/10 fired HF on the GOC's order W of the 70 and N of the 26 grid lines (~800 rds), and ~500 rds on MLCs (60 Bty, 1500).
  19 Bty lost 2 x 25-pdr in the SW sector withdrawal. Limits were cancelled at 2000. Kranji: at the 2/26 DF call 2100–2200, G Tp fired first; 2/10 fired **2,100 rds**
  to its withdrawal at 0600 (feb-p46). Adv HQ RAA moved to Holland Rd at 1730.
- **10 Feb.** Counter-attack orders were issued piecemeal (feb-p49). 1745: a false "600 aircraft" message brought "intense optimism" (feb-p50). By 2200 the enemy held
  Bukit Panjang – Bukit Timah, and 16 A Tk Bty lost 4 x 2-pdr for want of tractors.
- **11 Feb.** Adv HQ RAA evacuated Holland Rd on foot about 0345–0400 and reopened at Tanglin Bks 0830. 13 A Tk Bty A Tp lost 4 x 2-pdr at Bukit Timah village. A 16 A Tk Bty
  gun engaged a tank at 0400. 2300: fire plan from half the guns of 2/10, 2/15 and 5 Fd (8 bursts/hr of 5 rpg, then 5 bursts of 4) (feb-p57).
- **12 Feb.** Complaints of shorts in 22 Bde/2/4 MG areas 0400–0530 (feb-p59). 0900–1200: ~100 rpg on Bukit Timah village. The CRA returned.
- **13–15 Feb, perimeter.** The GOC ordered no HF, observed targets only (feb-p64). No 25-pdr ammunition from 14 Feb: the BOD was in enemy hands (feb-p66). On 15 Feb 5 Fd
  did most of the shooting, including Buona Vista at Malaya Comd's request. Cease fire 2030 (feb-p70).
- **16–18 Feb.** Arms dumped; 4 A Tk had 18 x 2-pdr, 8 x 75 mm and 2 Breda left (feb-p71). March to Changi 17 Feb; Selarang 0100 18 Feb.

## (b) Cross-checks

- **2/10 Fd Regt (`../2-10FdRegt/`).** The diaries agree on the re-arming dates, G Tp, the 12 rpg ration and the 19 Bty loss of 2 guns on 9 Feb. The 4.5 how ration is
  28 rpg in 2/10's diary but 29 here (feb-p11, and p.196 independently). 2/10 says ~800 rds *each* for 20 and 60 Btys on the 9 Feb search and sweep; HQ RAA has ~800 for the
  regiment (feb-p43). For the MLCs at ~1500–1600 2/10 has ~400 rds and HQ RAA ~500. **Capitulation: 21 x 25-pdr at 430 rpg (feb-p84) = ~9,030 rds, which matches 2/10's "~9,000
  rds 25-pr" and its count of 24 − 3 lost.** 2/10's G Tp ran out of 4.5 ammunition by 0300 10 Feb; HQ RAA's table credits it with 250 rpg at the end (it refilled from the BOD).
- **2/15 Fd Regt (`../2-15FdRegt/`, read only).** The 8/9 Feb losses agree exactly (4 x 25, 3 x 18, 1 x 4.5; 2/15 p.123) and match Kirby's "2/15 Fd Regt lost 8 guns".
  2/15's troop totals for the NW sector on 8/9 Feb come to about 5,300, against HQ RAA's 4,800 for the regiment. 2/15 records a 10 rds/gun/day limit before 8 Feb; HQ RAA's BRA
  ration is 12. HQ RAA's 21 Jan count of 20 x 25-pdr is hard to reconcile with 2/15's losses (3 at Gemas, 2 replacements, 65 Bty's guns at Bakri); it probably still
  counts 65 Bty, which was cut off. Capitulation: 2/15 12 x 25-pdr at 509 rpg (~6,100 rds).
- **2/4 A Tk Regt (`../2-4ATkRegt/`).** HQ RAA p.179 gives the island losses as 12 x 2-pdr, 5 x 75 mm and 2 Breda, leaving 18 x 2-pdr, 8 x 75 mm and 2 Breda. The 2/4 README counts
  18–19 island losses, including 5–6 beach guns; the difference is the Bredas and how the beach guns are counted. 2/4's 13 Bty state on 11 Feb (4 x 2-pdr, 2 x 75 mm, 1 Breda) is the same as here (feb-p58).
  The Gemas loss of 2 x 2-pdr (carriers not supplied) agrees with 2/4.
- **HQ 8 Div GS (`../HQ8DivGS/`, p.23).** Its 3 Feb RAA gun state gives the same totals as Appx B at 2000 8 Feb: 2/10 24 x 25-pdr + 6 x 4.5; 2/15 16 x 25 + 4 x 18 + 10 x 4.5; 4 A Tk
  30 x 2-pdr + 4 Breda. The 75 mm count differs: GS has "12[?]", Appx B 13. Its 9 Feb 2/15 losses are the same (GS pp.36, 38).
- **JACAR.** The Guards landed at Kranji 20:15 Malaya on 9 Feb (jacar:C14110761400@0954). HQ RAA's first DF report (2100–2200) is 45 min or more later. This agrees with 2/10.
  On 12 Feb the 11 Inf 3 Coy (`jacar/11inf_3coy_1942/`, as read in the 2/15 README) lost 18 of 20 men to shell splinters on Hill 130, which fits the 0900–1200 fire on Bukit Timah village (~100 rpg).
- **`units/strength_timeline.csv`** holds no artillery gun counts. The gun states here are new data for the OOB build.

## (c) Artillery command and control

- **Communications were the binding constraint, not guns.** 2/15 had 9 of 20 wireless sets on 3 Feb (feb-p17) and lost 4 more on 8/9 Feb. On 8/9 Feb its OPs were out
  of touch and fire was laid on infantry requests passed back (feb-p35). Lines were cut by shelling. At Gemas W/T and L/T were "irregular and unreliable" (p.54).
- **Fire planning was constrained from above:** HF needed approval (1 Feb), there were no CB resources (4 Feb), DF tasks were cut to one per troop (3 Feb), and the GOC ordered
  observed fire only (2 and 13 Feb).
- **Air observation was refused** at Gemas (15–16 Jan). The CB organisation of 3 Ind Corps covered 11 and 18 Div only (feb-p18).

## (d) Malaya Command ammunition policy (Appx E, feb-pp.82–84)

- Before the island battle Wavell and Malaya Comd decided the island must hold for 90 days. On 31 Jan Malaya Comd began a check of stocks. The ration was 144 x 25-pdr
  x 12 rpg x 90 days, printed as "155,600" (correctly 155,520, the p.227 sum). It left **no battle reserve**. About 72,000 rds found on 8–9 Feb would only have raised
  the ration to 18 rpg. Limits were lifted at 2000 9 Feb.
- On 12 Feb there were about 46,000 rds of 25-pdr on the island (~320 rpg), plus 46,000 at Changi that was later blown. By 14 Feb the estimate was 160–240 rpg and the BOD
  was lost. At the capitulation the estimate was 2–3 days at 80 rpg/day (p.225).
- No 25-pdr supercharges on the island; 400 rds of Breda ammunition; 1 round of HE for the 15-in coast guns (feb-p83).

## (e) Ammunition and gun losses by phase

| Phase | Expenditure recorded at HQ RAA | Ammunition state / policy | Guns lost |
|---|---|---|---|
| Dec 41 | none | none recorded | 0 |
| 1–12 Jan, Johore | calibration on re-arming | 800 supercharges to AIF (p.14); 1st line only from 11 Jan (p.28) | 0 (2/10 exchanged 4.5 how/18-pr for 24 x 25-pdr) |
| Gemas – Segamat, 13–20 Jan | HF and CP nightly, 20 x 25-pdr; no totals | 25-pdr and supercharges short in Westforce dumps (pp.38–42) | **3 x 25-pdr** (C Tp, bogged) + **2 x 2-pdr** (Gemas); 3 of 4 x 18-pdr u/s (mechanical) |
| Muar – Yong Peng – Kulai, 16–31 Jan | predicted and time-programme fire; no totals | – | 65 Bty's 8 x 25-pdr at Bakri (not itemised here; see 2/15); 1 x 2-pdr abandoned 26 Jan (p.124) |
| Island, static, 1–7 Feb | "observed targets" only | **12/25/29 rpg** (25-pdr/18-pdr/4.5 how), only for guns that fired; Pasir Laba ≤30% of 6-in HE | 0 |
| 8/9 Feb, NW and SW sectors | 2/15 **4,800**; 2/10 400 HF | 100 rpg dumping allowed for 2/15 (feb-p34) | **2/15: 4 x 25, 3 x 18, 1 x 4.5 how; 15 A Tk Bty: 5 x 75 mm + 1 x 2-pdr; Pasir Laba 2 x 6-in u/s** |
| 9/10 Feb, Kranji – Jurong | 2/10 ~800 + ~500 + **2,100**; 2/15 180 + 1,250 (10 Feb) | limits cancelled 2000 9 Feb | **2/10 19 Bty: 2 x 25-pdr; 16 A Tk Bty: 4 x 2-pdr; 13 A Tk Bty: 2 Breda** |
| 11–12 Feb, Bukit Timah – Holland Rd | fire plan 8x5 then 5x4 rpg per hr (half guns); ~100 rpg Bukit Timah village | draw direct from BOD with all vehicles (feb-p55); ~46,000 rds 25-pdr on island | **13 A Tk Bty A Tp: 4 x 2-pdr; 16 A Tk Bty: 2 x 2-pdr** |
| 13–15 Feb, perimeter | observed and CB only (no HF from 13 Feb) | 160–240 rpg; BOD lost 14 Feb; RA 18 Div ~450 rpg in 3 days (p.191) | 15 A Tk Bty: 1 x 2-pdr (13 Feb) |
| **Capitulation (feb-p84)** | – | **2/10 21 x 25 @ 430, 6 x 4.5 @ 250; 2/15 12 x 25 @ 509, 1 x 18 @ 24, 4.5 @ 301; 5 Fd 8 x 25 @ 312, 16 x 4.5 @ 69; 155 Fd 8 x 25 @ 200, 8 x 4.5 @ 170; 135/88/118/148 Fd 24 x 25 @ 20 each; 122 Fd 24 x 4.5 @ 13; 22 Mtn 20 x 3.7 @ 195, 2 x 6-in @ 200; FMSVF 4 x 18 @ 20** | 4 A Tk left: 18 x 2-pdr, 8 x 75 mm, 2 Breda |

Notes:
- **Shortage was uneven.** The AIF regiments and 5 Fd ended with 300–500 rpg of 25-pdr; the 18 Div and 11 Div regiments with 20 rpg. RA 18 Div fired ~14,400 rds 5–12 Feb and ~32,400
  in 13–15 Feb (p.191). For a model, a per-regiment stock with a refill link to the BOD (cut on 14 Feb) fits better than an island pool.
- **Losses were to immobility, not fire.** Every field gun loss here (Gemas, 8/9 Feb, 19 Bty) was a bogged or overturned gun whose tractor had been destroyed or was not there.
  The A Tk losses were mostly beach guns overrun or guns left for want of tractors (feb-p44).
- **The rpg ration was the binding limit before 9 Feb.** Malaya Comd's 90-day planning, not the stock, held expenditure to 12 rpg in the week before the landing.

## Open points

- The 2/15 4.5 how count is blank in the capitulation table (feb-p84); 9 on 10 Feb (feb-p44).
- The 4.5 how ration is 29 rpg here and 28 in the 2/10 diary.
- The feb-p53 times "1345/1400" are taken as 0345/0400.
- The 90-day sum: "155,600" printed, 155,520 by arithmetic.
- The faint Feb carbon (file 143 pp.235–435) was page-mapped only. It may hold ms corrections not in file 144.
- The Dec location lists (dec-pp.73–96) were not tabulated; they give armament by troop under codenames.
- The Appx C, G and I traces are missing. Appx J tables 1–4 (feb-pp.89–104) were summarised, not transcribed.
- The 21 Jan count of 20 x 25-pdr for 2/15 is unexplained (see (b)).
- The 22 Mtn 4.5 how column in the capitulation table is faint ("8"?).
