# HQ 8 Div AASC (CRASC, AIF Malaya): AWM52 10/2/23/5, 10/2/23/6, 10/2/23/7

War diary of Headquarters, Australian Army Service Corps, 8th Australian Division (the CAASC's headquarters, Lt-Col L.J.A. Byrne E.D.),
October 1941 to February 1943. Tag `awm52-aasc`.

## Source

| AWM control | Item | Period | Pages | Cited as | Treatment |
|---|---|---|---|---|---|
| AWM52 10/2/23/6 | AWM2021.62.434 | 1 Jan - 18 Feb 1942 | 13 | `awm52-aasc:pNN` | full transcription |
| AWM52 10/2/23/7 | AWM2021.62.435 | 15 Feb 1942 - 15 Feb 1943 (POW history) | 10 | `awm52-aasc:pow-pNN` | capitulation parts transcribed, rest summarised |
| AWM52 10/2/23/5 | AWM2021.62.433 | Oct - Dec 1941 | 111 | `awm52-aasc:dec-pNN` | page-mapped from contact sheets; logs, supply circulars and diagrams extracted |

Colour scans (user-supplied PDFs in `cache/uploads/awm52/HQ8DivAASC/`, not in git), no text layer. Rendered with `pdftoppm -scale-to 1400 -jpeg`
(2200 px for the dense pages), with autocontrast strips for the typescript. Page numbers are PDF page numbers.

## Files

| File | Content |
|---|---|
| `transcript.md` | Jan-Feb 1942 diary verbatim (C.2118-style tables, `### p.N` per page); POW history pow-p1-p2 in part, p3-p10 summarised; Oct-Dec 1941 extracts (dec-p2, p8-p14, p53, p59, p60, p90 verbatim) |
| `page_map.csv` | `page,kind,date,note`: one row per page for all three files (134 rows); prefixes `pow-p` and `dec-p` |
| `events.csv` | `date,time_local,place,type,detail,quantities,page,conf` (44 rows) |
| `logistics.csv` | `date,time_local,unit,activity,from_place,to_place,distance_mi,vehicles,tons,gallons,troops_lifted,commodity,duration_h,losses,detail,page,conf` (22 rows). `distance_mi` prefixed `~` is an editorial road-distance estimate, not a diary figure |
| `strengths.csv` | house header. `battery` holds the unit; **`ors` holds all ranks** (the weekly HQ returns are read as an effective total); 9 rows |
| `STANDS_NOTES.md` | proposals for stands.csv (few), strength rows, rule-ledger evidence on supply |

## What the file contains

- **10/2/23/6 (Jan-Feb 1942)** is typescript on pink paper, each paragraph initialled in the margin, signed by Byrne as CAASC AIF Malaya.
  It is **a fair copy compiled at Changi about April 1942**, not a contemporary log: Appendage B is a letter dated 4 Apr 42, the text
  says "Details of Establishment not now available" and refers to things "subsequently" decided. Times are sparse and reconstructed.
  Reliability m. pp.3-11 log; p.12 Appendage A (Water Transport Detachment); p.13 Appendage B (2/10 Fd Amb letter).
- **10/2/23/7** is a typed history "AASC 8 Aust Div as Ps.O.W." to 15 Feb 1943. Useful for the capitulation state: units that marched
  to Changi, AASC strength 1907, ration dumps of 13/14 Feb, the IJA ration scale.
- **10/2/23/5 (Oct-Dec 1941)** is mostly Routine Orders, Supply Circulars (with duplicates) and weekly field returns, plus three short
  monthly logs. The useful items: the AIF ration scale, the System of Supply diagram (8 Nov 41), the petrol system diagram, and the
  December log (500 tons of ammunition across the Causeway on 8 Dec).

**Legibility.** Good throughout the AASC typescript; the POW history is over-inked but readable. 9 `[?]` (7 in the Jan-Feb log, 2 in
pow-p2), no `[illeg]`. The Oct-Dec field-return figures are manuscript and were read from 1400-px renders: treat as fair.

## (a) Day-by-day summary

- **Oct-Nov 1941.** 23 Oct: Byrne and Kent Hughes reconnoitre Pontian for a 90-day Field Supply Depot (dec-p2). Supply chain (dec-p59):
  Base Supply Depot Bukit Timah, Main Supply Depot Alexandra, then DIDs and Supply Personnel Sections. 1 AASC Coy serves Johore Bahru and
  the east coast, 2 AASC Coy serves Segamat-Kluang-Batu Pahat-Jasin-Malacca-Tampin. Petrol (dec-p60): 1 Coy dump 5,000 gal, 2 Coy dump 50,000 gal.
- **Dec 1941.** 2 Dec Ind Workshop Sec formed (1/40 from 2 Coy). 6 Dec Raffles; 8 Div Amm Sub Park under command. 7 Dec HQ to Bukit Semyum,
  Johore Bahru. 8 Dec 500 tons of ammunition carried across the Causeway for 3rd line. 9 Dec 3rd-line ammunition control passes to Adm HQ
  AIF. 13 Dec Malays employed as loaders at the JB dump (dec-p90).
- **1-10 Jan 1942.** RASC takes over control of ammunition and supplies in Johore; rail to Kluang uncertain and no 3rd-line road transport
  from Malaya Comd, so 2 AASC Coy lifts perishables from MSD Bukit Timah by road (p3). Indian Tpt Coy unreliable (p3). Westforce forms
  9 Jan with the CAASC as CASC Westforce over 9 Ind Div, 45 and 53 Bde Tpt Coys. HQ to Yong Peng 10 Jan (p3).
- **11-21 Jan (Muar-Gemas).** 11 Jan the AAQMG orders 2 echelons ammunition, 5 days' supplies and 50,000 gal at Bukit Siput; the CAASC
  objects (p3). 13 Jan rail N of Kluang useless; 5 and 118 Fd Regts short of a 2nd line of gun ammunition (p4). 15 Jan holdings cut and
  split: Bukit Siput 1 ech + 2 days + 20,000 gal, Socfin 1 ech + 3 days + 30,000 gal (p4). 16-17 Jan perishables up to 18 h late; 45 Bde
  cut off; the armoured convoy fails (p4-5). 19 Jan Mengkibol dump cannot meet demand, reserve put on wheels (p5). 20 Jan Socfin cleared (p5).
- **22-31 Jan.** 180,000 gal aviation spirit cleared from Kluang aerodrome and railed out; 90 days' AIF reserve at Jerom Choh (p6).
  Island depots 28 days, units 7 (p6). 28 Jan 9 SPS brings back 300 tons and 100,000 gal (p7). "Up to this date all demands for amm had
  been met, and no amm was abandoned" (p7).
- **1-15 Feb (island).** AASC companies find rifle companies; Fords returned, 30-cwt CVT substituted; 44 Bde Tpt Coy has no vehicles
  (p7-8). 5 Feb 2/3 Res MT Coy has sailed for Java (p8). 8-10 Feb Jurong/CCK roads shelled, evacuation, 2 ammunition lorries ditched
  (p9). 11 Feb HQ area bombed (3 cars), Amm Sub-Pk becomes a VRP (p10). 13/14 Feb replenishment from the burning BOD; 170 tons of rations
  put in the NAAFI building (p10; pow-p2). 14 Feb central dumps (p10). 15 Feb 2030 cease fire (p11).
- **16-18 Feb.** Arms handed in; march to Changi 17 Feb; IJA lends 10 vehicles, about 120 tons of rations moved (p11; pow-p2).

## (b) Cross-checks

- **2/3 Res MT Coy diary** (`../2-3ResMTCoy/`): the AASC's 5 Feb note that the company had embarked for Java agrees with the end of
  that diary on 31 Jan. Its 15 Jan transfer from 3 Ind Corps to AIF fits Westforce's formation here.
- **Adm HQ AIF Malaya Dec 1941** (`../AdminHQAIFMalaya/`): the hand-over of 3rd-line ammunition control on 9 Dec appears in both diaries
  (dec-p90 here; awm52-adminhq:dec-p6). The 500 tons across the Causeway on 8 Dec is the stock that Adm HQ found "on wheels dispersed in
  Johore Bahru" on 9 Dec; 156 tons of it went into the permanent dump on 16 Dec.
- **Unit diaries** (via `docs/design/logistics-evidence.md`): the AASC claim "no demand for ammunition went unmet" conflicts with 2/15 Fd Regt
  (11-12 Feb: the AASC "ceased to function", batteries drew from the BOD in their own trucks) and 2/10 Fd Regt (last few days drew from
  the BOD direct because the AASC was forming infantry). Both are true together: from 11 Feb the AASC handed ammunition over at dumps
  and stopped delivering to gun positions (p10).
- **JACAR** (`sources/jacar/11inf_3coy_1942/`): Japanese infantry companies moved on requisitioned bicycles with a few battalion lorries;
  6 blown bridges between Segamat and Labis cost Japanese lorries about 6.5 h (11inf_3coy README). Nothing in JACAR addresses
  Commonwealth dumps directly. No `bakri/`, `25army/` or `singapore_summary/` item gives Japanese capture figures for the dumps named here.
- **`units/strength_timeline.csv`**: no AASC unit ids exist, so nothing to compare.

## (c) What is new against `docs/design/logistics-evidence.md`

That note has **no AASC holdings or tonnages**. New here:
- Forward dump sizes ordered and revised (Bukit Siput, Socfin: echelons, days, gallons) and the CAASC's objection (p3-4).
- The 9 SPS stock at 28 Jan (300 tons + 100,000 gal) and the island depot policy (28 days depot, 7 days units).
- 90 days' AIF reserve at Jerom Choh; 180,000 gal of aviation spirit cleared from Kluang.
- AIF ration scale c. 5 lb gross per man per day (dec-p12-14); IJA POW scale 0.75 kg per man per day (pow-p3).
- Vehicle losses by cause on the island (2 lorries ditched in traffic, 3 cars by bombing) and the AASC strength at capitulation (1907).
- The 500 tons of ammunition moved on 8 Dec 1941.

## Open points

- The Jan-Feb diary is a reconstruction; its dates for the Bukit Siput orders (11, 15 Jan) should be checked against 8 Div GS/AQ diaries.
- "Socfin Estate" may be one of several Socfin estates near Segamat-Labis; the mosaic gazetteer should fix it before any dump is placed.
- pow-p2 "120[?] tons": the figure is over-inked and could be 20 or 70.
- AASC units have no ids in `units/units.csv` (see STANDS_NOTES).
