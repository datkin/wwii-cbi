# 8 Div Ammunition Sub Park, AASC (AWM52 10/32/28/3 and 10/32/28/4)

**Source.** AWM52 10/32/28/4, AWM2022.5.2471, "8 Division Ammunition Sub Park – C Section, January & February 1942", 264 pp
(cite `awm52-asp:pNN`). AWM52 10/32/28/3, AWM2022.5.2470, Oct–Dec 1941, 245 pp (cite `awm52-asp:dec-pNN`). The PDFs are in
`cache/uploads/awm52/8DivAmmSubPark/` and are git-ignored.

**Where was C Section?** In Australia. C Section was at Adelaide River, NT (7 MD) throughout: the place column of its log is
"Adelaide River" (p2–12, 112–123). Its convoys ran to Darwin, Frances Bay, McMinns and Vestey's (p114–117), and a C Section letter of
7 Dec 41 says the Sub Park "has been divided into three independent Brigade Sections. A & B Sections are believed to be overseas
and C Section is at the above address" (dec-p132). **However, both files also hold the main Sub Park (HQ, A and B Bde Sections),
which was in Malaya under HQ AASC 8 Aust Div:** its diaries, résumé, returns and honours are filed among the C Section papers. These
files are therefore treated as those of a logistics unit. The Sub Park's other title was "1st Aust Corps Amn Park". A Middle East element, "Sub-Park operating as
No. 6 AASC Coy 7 Aust Div", appears only at dec-p2 (Syria, Oct 41).

## Files
| File | Content |
|---|---|
| `page_map.csv` | Every page of both PDFs (509 rows). `page` is the plain PDF page for 10/32/28/4 and `dec-N` for 10/32/28/3. Main Sub Park pages are marked MAIN. |
| `transcript.md` | Verbatim text of the Malaya Jan–Feb 1942 operational content: both Jan reconstructions (p41–47, p108–110), the Feb diary (p263, 70, 72), App I résumé (p98–99), p96 and p111. It also has the Dec 41 text (dec-p65–69 verbatim; dec-p62–64 and Nov summarised) and a C Section summary. |
| `logistics.csv` | `date,time_local,unit,activity,from_place,to_place,distance_mi,vehicles,tons,gallons,troops_lifted,commodity,duration_h,losses,detail,page,conf`: 49 lifts, moves, losses, detachments and vehicle changes. `tons` is blank because no tonnage is stated anywhere; nominal capacity (vehicles × 3 t) is given in `detail` only where useful. `distance_mi` is filled only from mileposts (e.g. 24 MP = 24 mi from JB). |
| `events.csv` | `date,time_local,place,type,detail,quantities,page,conf` (30 rows) |
| `strengths.csv` | House header. `battery` holds the element; `ors`/`officers` come from the W.3008/W.3009 weekly pro-formas. The page `dec-188/245` means the return run at dec-pp188–245. |
| `itinerary.csv` | Harbour and section locations, Nov 41 – 16 Feb 42 |
| `STANDS_NOTES.md` | Proposals only |

## What the file contains
- **Main Sub Park, Nov–Dec 1941 (contemporary).** C.2118 manuscript for Nov (dec-p4–8) and typescript for Dec (dec-p62–69) with appendices A–F
  (dec-p70–75) and weekly returns (dec-p9–51, 188–245).
- **Main Sub Park, Jan 1942 (reconstructions).** The 2nd Echelon at Changi wrote on 6 Mar 42 that the "Jan. Original was lost by enemy action"
  and asked for "a further copy" (p96). There are two copies, and they differ in their dates: a C.2118 typescript (p41–47), whose hour column is initialled
  RVG for every day and which uses code names (KUTI, HAXO, KIBO, FEBO, Loxi) glossed in manuscript, and the "APP. II" typescript (p108–110). Neither is
  contemporary. Recon 1 keeps code names and exact hours, so it may lean on surviving message notes; App II is smoother and differs by 1–4 days on several moves.
- **Main Sub Park, Feb 1942.** Three manuscript pages written at Changi (p263, 70, 72; misfiled at the start and end of the bundle).
- **Résumé "Supplement to War Diary"** from 20 Nov 41: manuscript draft (even pages p74–88) and typescript App I (p98–99), signed Glasgow.
- Honours recommendations (p90–94), a POW "B Party" roll (p100–107), and the 1951–53 slip "accepted and registered as an ORIGINAL" (p111).
- **C Section, Adelaide River** (the bulk of both files): logs, convoy reports, message forms, returns and sick reports. These are mapped only.

**Legibility.** The typescripts are good. The Feb manuscript is clear ink. App II is a carbon on crumpled flimsy but fully readable. The transcript
has 5 `[?]` and 3 `[illeg]`, all minor: Capt "A. Mull[?]", the "Total 66" marginal note, "Paijong [Panjang?]", a hidden line at a strip join
on dec-p66, and a second signature on p96. Thumbnails only were used for C Section pages and for dec-p65 (11–13 Dec) and dec-p68 (24–25 Dec, top half).

## (a) Day-by-day summary (main Sub Park)
- **20 Nov – 6 Dec 41.** Arrive at Singapore (205 all ranks), then Kuba Park, Malacca. 26 loan 3-ton from BOD (30 Nov); later 24 more from No.2 Coy plus 10 ex VRP,
  for a total of 64 vehicles (p98). On 2 Dec **69 ORs detached to No.1 Coy AASC**, leaving one driver per vehicle (dec-p62; p98).
- **6–8 Dec.** Lifts of 2/29 Bn (Segamat–Kluang–Kahang, 27 vehicles, 1730–0600) and 2/26 Bn (Jasin–34 MP Kota Tinggi–Mersing Rd, 21 vehicles). The unit moves to
  Jalan Larkin, JB, on 7 Dec. Then "ten days" of ammunition runs Mersing–JB and Tampin, "hopelessly undermanned", in blackout (p98).
- **16–31 Dec.** Relieves 2/2 Res MT Coy at Kahang. Vehicle detachments go to 2/29 Bn (12 vehicles on 17 Dec; 21 vehicles on 22 Dec). 27 Bde's demand of 19 Dec cannot be met (dec-p66).
- **1–12 Jan 42.** Kahang. Stewart commands a 2/2 Res MT detachment at Senai (6 Jan; App II 5 Jan). B Sec lifts 2/29 Bn to Tenang (9 Jan) and A Sec lifts 2/26 Bn
  Jemaluang–Jementah. On 13 Jan (recon 1) or 9–12 Jan (App II) the unit concentrates at Tenang and becomes **A Sec 34 × 3-ton (15 impressed, 2/2 Res MT
  drivers) and B Sec 26 × 3-ton** (p43, p108).
- **14–20 Jan.** A Sec at Yong Peng/Paloh Rd does 1st and 2nd line delivery for **45 Ind Bde**. Sgt Kassulke's convoy delivers at Muar and brings back aircraft
  spirit under fire (15 Jan). B Sec under Adv HQ AIF clears railheads Labis/Segamat→Bukit Sipit, then backloads the **Bukit Siput dump to Socfin and
  Mengkibol** (21 vehicles); it is strafed on 19 Jan. Losses: 1 × 3-ton Bedford (15 Jan) and 1 × 30-cwt (21 Jan) near Ayer Hitam.
- **21–23 Jan.** B Sec is the last ASC section north of Yong Peng, 2 days without supplies, and is told it may have to destroy its vehicles. It moves to Rengam and lifts
  ammunition to Bekok siding and petrol from Kluang aerodrome. 12 loads of ammunition go Mengkibol→BOD. HQ and A Sec withdraw through Coronation Estate and the 24/25 MP to JB.
- **24–30 Jan.** Driver crisis: **40 drivers for 34 lorries, 15 lorries idle**. The detached 69 return on 25–27 Jan. Stewart runs an **ammunition point at the 22/24 MP,
  Sedenak, with 24–29 vehicles for 5 days**, "the most advanced AASC unit", and is bombed on 25 and 27 Jan. The unit moves to C.C.K. Rd, Singapore, on 28–30 Jan.
- **1–7 Feb.** Impressed and loan vehicles are handed back and replaced by 30-cwt from No.1/2 Coys. Role: 3rd-line ammunition for **44 Ind Bde**. A Sec goes to No.3 Coy AASC,
  Jurong Rd (7 Feb).
- **8–12 Feb.** A Sec is shelled for 6 h at Jurong Rd: 3 lorries and 1 van lost, 2 wounded, Lt Smith hit, 1 Indian killed. On Nee Soon Rd 3 B Sec vehicles are put out of action by air attack.
  On 9 Feb 10 vehicles left at Jurong Rd are sabotaged. A Sec then carries ammunition to the batteries via Bukit Timah Rd, Scott Rd and Geylang Rd. **12 Feb: CAASC says the Sub Park ceases to function.**
- **13–16 Feb.** Spare vehicles are pooled at Geylang–Katong and later sabotaged. Potter's detachment carries ammunition until the cease fire. The officers and spare men
  become infantry with 2/26 and 2/30 Bns (14 Feb). The unit re-forms at Tanglin on 16 Feb.

## (b) Cross-checks
- **HQ 27 Bde** (sources/awm52/HQ27Bde): "Det 8 Div Amn Sub Pk: KAHANG" in its 1 Jan order of battle, and Sub Park sections with 2/26 and 2/29. This is consistent with dec-p66–67 and p41–43.
- **logistics-evidence.md, Ammunition expenditure.** HQ RAA on 17 Jan arranged for RA 9 Div to draw "direct from the Bukit Siput dump" (awm52-raa:p64). The Sub Park
  B Sec was backloading the same dump to Socfin and Mengkibol from 14/18 Jan (p44, p108). 2/12 Fd Coy burnt 78 t of food and 5,000 gal at Socfin Estate on 22 Jan
  (awm52-2-12fdcoy:p12), the day after B Sec left Socfin for Rengam.
- **logistics-evidence.md, AASC collapse.** 2/15 Fd Regt says the AASC "ceased to function" on 11–12 Feb and 2/10 Fd Regt says ~12–15 Feb, with HQ RAA ordering regiments to draw from the BOD on 11 Feb.
  This diary dates the CAASC decision to **12 Feb** (p70), but Potter's detachment kept delivering until the cease fire (p72, p99). Field regiments may therefore not
  have been served by it.
- **2/2 Res MT Coy.** Its drivers manned the Sub Park's impressed lorries from 11 to 26/27 Jan (p48–59; p47 "13 personnel … returned to 2/2 Res.M.T.Coy").
- **44 Ind Bde at Jurong Rd on 8 Feb.** The honours citation (p90) puts No.3 Coy AASC "located with 44th Indian Bde". This fits the reconstructed OOB (C_44BDE).
- **HQRAA ammunition.csv** has no Sub Park quantities. Nothing in this file gives tonnage or rounds, so nothing can be reconciled.
- **Internal conflicts.** The 69 ORs went to No.2 Coy (dec-p62) or No.1 Coy (p98, dec-p189). Returns were 53+3, 5+2 and 7 (recon 1; 70) against 56, 7 and 4 (App II; 67). A Sec's point was at the
  22 MP (recon 1) or the 24 Mile Peg, Sedenak (App I/II). The dates for Tenang, Yong Peng/Paloh Rd and the appointments are 1–4 days apart (see logistics.csv `detail`).

## (c) Logistics parameters this file supports
- **Lift.** 3-ton lorries throughout: 21 for a battalion move, 27 for 2/29 Bn on 6 Dec. A battalion night lift Segamat→Kluang (~45 mi) took 1730–0600, about 12.5 h including loading.
- **Section size.** 26–34 × 3-ton. The whole unit was about 60 × 3-ton plus ~6 specialist vehicles, about 180 t nominal lift.
- **Manning.** With 69 of ~190 ORs detached, the unit was down to one driver per vehicle. By 24 Jan it had 40 drivers for 34 lorries, and 15 lorries were idle for lack of drivers. The OC held that safe
  daylight driving under air threat needed 2 men per vehicle (p98–99).
- **Losses to enemy action** (vehicles): 1 (15 Jan), 1 (21 Jan), 4 to shellfire and 3 to air (8 Feb). Then 10 sabotaged (9 Feb) and the VRP pool sabotaged (13 Feb).
  Personnel: 1 slight cut (19 Jan); 3 wounded and an attached Indian killed (8 Feb).
- **No tonnages.** The diary never states tons, rounds or gallons. Only vehicle counts are recorded.

## Open points
- dec-p65 (11–13 Dec) and the top of dec-p68 were read from thumbnails only (routine "transport duties", Christmas).
- C Section pages are mapped, not transcribed (out of theatre).
- The W.3009 page numbers for each weekly strength (dec-pp188–245) are not itemised.
- `units/units.csv` has no id for the Sub Park, No.1/2/3 Coy AASC, HQ AASC 8 Div or 2/2 and 2/3 Res MT Coy.
- "Capt. A. Mull[?]" (Adjt HQ AASC) needs to be checked against the AASC officer lists.
