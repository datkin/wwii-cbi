# Administrative HQ AIF Malaya (A/Q): AWM52 1/5/19/7, 1/5/19/8

War diary of Administrative Headquarters AIF Malaya at Johore Bahru (the rear A/Q staff: GBD, L of C camps, VRP, 3rd-line ammunition,
railhead clearance), December 1941; and the bound HQ AIF / AIF (POW) diary, 16 Feb 1942 - Feb 1943. Tag `awm52-adminhq`.

## Source

| AWM control | File | Period | Pages | Cited as | Treatment |
|---|---|---|---|---|---|
| AWM52 1/5/19/7 | 4478793.PDF | 1-31 Dec 1941 | 106 | `awm52-adminhq:dec-pNN` | log (dec-p2-29) read in full: supply, ammunition, transport and rail entries verbatim, admin summarised; Q Report and QDSM 53 extracted; message forms sampled; returns page-mapped |
| AWM52 1/5/19/8 | 4478794.PDF | 16 Feb 1942 - 28 Feb 1943 | 378 | `awm52-adminhq:feb-pNN` | feb-p4-7 (16-19 Feb) transcribed; Notes of Conference 22 and 24 Feb extracted; the rest page-mapped from thumbnails, one line per group |

Bitonal photocopies (in `cache/uploads/awm52/AdminHQAIFMalaya/`, not in git). Thumbnails at 30 dpi for page-mapping; log and report pages
rendered `pdftoppm -r 200 -gray`, cropped and scaled to 1250-1500 px; handwritten POW pages at 150 dpi. PDF page numbers.

## Files

| File | Content |
|---|---|
| `transcript.md` | Dec 1941 log (`### dec-pN`), Q Report 11 Dec, ration-strength appendix, QDSM 53 extract; Feb 1942 entries 16-19 Feb and conference notes |
| `page_map.csv` | `page,kind,date,note`, 484 rows (106 + 378) |
| `events.csv` | house header, 36 rows |
| `logistics.csv` | `date,time_local,unit,activity,from_place,to_place,distance_mi,vehicles,tons,gallons,troops_lifted,commodity,duration_h,losses,detail,page,conf`, 20 rows. Rail wagon loads are logged as `other` with contents in `commodity`. `~` distances are editorial |
| `strengths.csv` | house header (`battery` = unit). Ration strengths fed at 10 Dec (Kluang-Segamat-Malacca) and the Adm HQ OR return of 29 Dec |
| `STANDS_NOTES.md` | strength rows, rule-ledger evidence; no stand changes |

## What the file contains

- **Dec 1941 log** (dec-p2-29): typed daily on C.2118 at Johore Bahru, file references (QD, QDSM, Q) in the remarks column, originals of
  many entries among the message forms (dec-p40-91). **Contemporary.** It records the rear organisation going to war: air-raid drill,
  rail failures, reinforcement flow, 3rd-line ammunition dumps, the VRP issuing weapons and vehicles, and from 20 Dec the unloading of the
  evacuation trains from northern Malaya at Johore Bahru and Senai.
- **"Q" Report 11 Dec** (dec-p30-32) and **Appendix A** (dec-p33): the DAQMG's tour of 9-10 Dec, area by area: method of supply, days of
  reserve, petrol held, ammunition held, transport, and the ration strengths fed.
- **QDSM 53, 12 Dec** (dec-p62-65): the L of C camps' supply, ammunition and petrol scheme.
- **Feb 1942 - Feb 1943 volume**: HQ AIF's diary as POWs. Per the archival note (feb-p2), the volume starts on **16 Feb 1942**: it holds
  **nothing for 1-15 Feb**. The capitulation days (16-19 Feb) and the first conference notes give the state of arms, MT and rations.

**Legibility.** December typescript good to fair (photocopy speckle; the Q Report is faint). The February volume is handwritten with heavy
bleed-through of typed sheets at the right edge of each page: fair. 6 `[?]` in the transcript, no `[illeg]`.

## (a) Day-by-day summary

- **1-7 Dec.** Seaview (1 Dec); units to draw from 9 SPS with their own 1st-line transport (2 Dec); no signal office for Adm HQ (3 Dec);
  Raffles 1600 6 Dec; fire-on-aircraft rules (6-7 Dec) (dec-p2-3).
- **8-10 Dec.** First raid 0320 8 Dec, 3 + 6 aircraft (dec-p3). All trains cancelled 0910 8 Dec; patients moved by lorry (dec-p4). Transport
  dispersed in under 5 min on warnings; daylight dispersal on RED dropped 9 Dec because no aircraft came (dec-p5, p7). HQ AIF hands Adm HQ
  the **3rd-line ammunition on wheels** in Johore Bahru (1500 9 Dec), off-loaded by 2300 into empty buildings; 20 tons of 25-pdr railed to
  2 Coy AASC Kluang in 5 x 10-ton wagons (dec-p5-7). DAQMG tour (dec-p6, p30-33).
- **11-19 Dec.** Supply centre Segamat to Kluang; 14 days' rations at Malacca; reinforcements forwarded by rail, not by unit transport
  (dec-p9). Traffic rules for air raids (dec-p9). QDSM 53: 7 days' reserve per camp, 2 impressed lorries per camp, 5,000 gal POL reserve at
  Kubu Park (dec-p62-63). Majedie Estate ammunition dump guarded; 160 coolies hired; **156 tons of 3rd-line ammunition** moved to its
  permanent site 16 Dec (dec-p14-15); tarpaulins leak (dec-p17). VRP issues carriers, 2-pdrs, mortars (dec-p15, p18-19).
- **20-31 Dec.** Evacuation trains from the north: special train (c. 36 wagons) 20 Dec; trains 2-14 by 24 Dec (c. 290 wagons counted, train 2 not counted), carrying
  ammunition, petrol, MT and ordnance stores, wire and food, unloaded by coolies, Mysore Bn parties and AIF shifts round the clock
  (dec-p20-24). A section of **42 Res MT Coy** (36 x 3-ton, 60 Malay drivers) replaces 2/2 Res MT Coy on railhead clearance (dec-p23); its OC
  asks to stop running to Senai because the drivers are inexperienced on bad roads (dec-p24). Bombs fall out of an ammunition train at
  Kulai (dec-p24). Segamat, Tampin bombed; trains delayed 6 h (dec-p25-26). An AIF Railway Operating Det of 44 goes to Gemas because Asiatic
  rail staff will not work in the fighting zone (dec-p25, p29). Nightly raids interrupt railway work (dec-p29).
- **16-24 Feb 1942.** Arms to central dumps; MT concentrated; march to Changi 17 Feb (feb-p4-5). No Japanese rations; water unfit (18 Feb).
  Vehicles to be manhandled to Changi gaol; rations from a point 8 mi away by hand carts and rickshaws (22 Feb); lorries permitted to move
  70 tons = 3 days for the force (24 Feb) (feb-p6, p11, p14). Japanese order Tokyo time, "two hours ahead of Malaya time" (feb-p7).

## (b) Cross-checks

- **HQ AASC** (`../HQ8DivAASC/`): 3rd-line control passes to Adm HQ on 9 Dec in both diaries; the 500 tons across the Causeway on 8 Dec
  (awm52-aasc:dec-p90) is the stock "on wheels" here; 156 tons of it go to the permanent dump on 16 Dec.
- **2/3 Res MT Coy** (`../2-3ResMTCoy/`): its reinforcement draft to KL 12/13 Dec, 14 misrouted to Kluang (dec-p10, p12).
- **2/29 and 2/30 Bn diaries**: ration strengths 10 Dec 850 (2/29) and 991 (2/30) against field returns of 878 (6 Dec) and 853 (6 Dec)
  (`units/strength_timeline.csv`). The ration figures are approximate and include attached troops and camp detachments, so they
  are not battalion strengths.
- **Time zones**: feb-p7 says Tokyo time is "two hours ahead of Malaya time"; the project convention is 1 h 30 (GMT+9 vs GMT+7:30). The
  diary is rounding: keep the convention.
- **JACAR** `25army/`: L of C troops with 8 motor transport battalions (216 vehicles each). No JACAR item covers the Johore railhead.

## (c) What is new against `docs/design/logistics-evidence.md`

All of it. The note has nothing from the A/Q side in December. New: area reserves (11 days at Segamat; 7 and 14 days for L of C camps),
petrol stocks (Segamat 50,000 + 88,000 gal; Kubu Park 5,000), the 3rd-line ammunition (156 tons in one dump), the railway as the
main 3rd-line carrier and how air raids, crew desertion and wagon handling slowed it, and Malaya Command MT (42 Res MT Coy section) with
inexperienced Malay drivers.

## Open points

- The 1-15 Feb A/Q diary is not in either file. Ask the AWM whether an Adm HQ AIF Malaya Jan-Feb 1942 item exists (1/5/19/7 covers Dec only).
- Movement Order No 1 (17 Feb), "Appendix 1", is not in this copy.
- The message forms (dec-p40-91) were sampled, not transcribed; they duplicate log entries but carry exact times.
