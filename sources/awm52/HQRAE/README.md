# HQ RAE 8th Australian Division (CRE) war diary (AWM52 5/5/12/6 and 5/5/12/5), Oct 1941 – Feb 1942: extraction

Sources:
- AWM52 5/5/12/6, Jan–Feb 1942: AWM2020.71.1521, 16 pp. Cited `awm52-rae:pNN`.
- AWM52 5/5/12/5, Oct–Dec 1941: AWM2020.71.1520, 152 pp. Cited `awm52-rae:dec-pNN`.

Both PDFs are in `cache/uploads/awm52/HQRAE/` (git-ignored). Page numbers are PDF pages. Times are Malayan local (GMT+7:30).

## Files

| File | Content | Header |
|---|---|---|
| `transcript.md` | Jan–Feb 1942 complete (pp.2–16). p.12 (POW camp, 23–28 Feb) is summarised because it is faint. Dec 1941 log one line per day (dec-pp85–95). Demolition schemes in the Oct–Dec file. | – |
| `page_map.csv` | 168 rows: pp.1–16 and dec-p1–152, classified from thumbnails. The Oct–Nov logs, reports and intelligence summaries are page-mapped only. | `page,kind,date,note` |
| `events.csv` | 23 events, Dec 1941 – Feb 1942. | `date,time_local,place,type,detail,quantities,page,conf` |
| `demolitions.csv` | 11 rows: Endau and Mersing (Dec), Kahang aerodrome, Batu Anam, and the island demolitions with their failures. | `date,time_local,place,milepost_or_grid,object,object_type,length_or_span,charge,ordered_by,fired_by,result,last_troops_over,notes,page,conf` |
| `strengths.csv` | Dec 1941 field returns (2 read). `battery` = "HQ RAE". | `date,battery,officers,ors,guns_2pdr,guns_75mm,notes,page` |
| `STANDS_NOTES.md` | Proposals only. | – |

## What the file contains

- **Jan–Feb 1942: a reconstruction, written in captivity.**
  - The manuscript pencil log (pp.2–12) was "compiled in CHANGI POW camp". Every page is signed by Lt John S. Gerny, 31 Mar 42, and countersigned by the CRE, Lt Col I.J. O'Donnell.
  - "All papers were destroyed by order of the CRE on 10 Feb 42" (p.2; the burning itself is at p.8, 1130–1400 on 10 Feb).
  - There are almost no clock times before Feb and no individual demolitions. The diary records HQ moves, liaison and labour.
  - The typescript "Engineer work on Singapore Island 31 Jan to 8 Feb 42" (pp.13–16) is unsigned and undated, also post-event. It is the useful part: tasks, labour, wire and the island demolitions.
- **Oct–Dec 1941: contemporary.**
  - Monthly logs: Oct dec-pp2–5, Nov dec-pp32–36, Dec dec-pp85–95. The Dec log is in ink and initialled "JSG" daily.
  - RAE Operation Instruction No.1, 30 Oct 41 (dec-pp37–38), and its Amendment No.1 (dec-p130).
  - Mersing section instructions (dec-p39).
  - Road and bridge reconnaissance tables: App I/II (dec-pp6–10) and Yong Peng–Muar (dec-pp44–48).
  - Engineer intelligence summaries and plan (dec-pp49–59, 96–98).
  - AIF Intelligence Summaries Nos 1–19 (dec-pp99–129).
  - Weekly field returns.

Legibility: good. The pencil hand is clear, except at p.12, which is faint. There are 7 `[?]` and 3 `[illeg]` (struck words).

## (a) Day-by-day summary

| Date | Summary | Cite |
|---|---|---|
| 1–6 Dec 41 | SEAVIEW 1105 on 1 Dec. Demolition explosives taken over from Fortress 2 Dec. RAFFLES 1630 on 6 Dec; CRE battle station at 121 m Kluang–Jemaluang. | dec-p85–87 |
| 7–10 Dec | Jemaluang. Mersing bridge charge removed (7 Dec), then to be armed (8 Dec). 3 Endau bridges prepared by 2/10. Mersing evacuated; boats destroyed and A/T obstacles placed at 72 mile (10 Dec). Kahang aerodrome to be prepared for demolition 2000 on 10 Dec. | dec-p88–89 |
| 11–31 Dec | Back at Johore Bahru. Kahang aerodrome disputes with the RAF. Mersing bridge charges waterproofed (13 Dec). **Explosive allocation cut from 1/5 to 1/10 of the reserve (14 Dec).** Coolie labour trouble on the Jemaluang A/T ditch. 15 mph on wooden bridges, and F.I.D. lots unreliable (23 Dec). Unplaced shrapnel mines to be destroyed (27 Dec). 36 Coy RE for A/T blocks (28 Dec). | dec-p89–95 |
| 1–9 Jan 42 | Johore Bahru. 36 Fd Coy RE placed under CRE AIF for road blocks in the Segamat area; first concrete blocks 8 Jan. | 2–3 |
| 10–20 Jan | Yong Peng, then Labis. 45 A Tps Coy under AIF. Col Peake RE attached for denial of stores. "Demolition programme near BATU ANAM commenced" 14 Jan. | 3–5 |
| 21–31 Jan | Rengam, Skudai, Johore Bahru. Crossed the Causeway with HQ AIF 29 Jan. Labour coordination on the island. **No Causeway entry.** | 5–6 |
| 1–8 Feb | Bukit Timah. HQ dugouts and tunnelling; labour (13 Aux Pnrs, coolies) fled under shelling 8 Feb. | 7 |
| 9–10 Feb | 2/10 Fd Coy cut-off party arrives 1100 on 9 Feb. Holland Road. Papers burnt 10 Feb. CRE offers RAE as a fighting battalion. | 8 |
| 11–15 Feb | Bomb at the CRE's conference (Ferguson and Cross wounded). River Valley Rd. 13 Feb: RAE sector of the Tanglin perimeter as infantry, technical equipment abandoned. Escape party (Shaw, Lawrence) fails. Armistice 15 Feb. | 8–10 |
| 16–28 Feb | March to Changi/Selarang 17 Feb. POW camp hygiene; rations. | 11–12 |

## (b) Cross-checks

- **Causeway (S48).** HQ RAE says nothing of the 31 Jan Causeway demolition. Neither does 2/12 Fd Coy, which crossed at 0550 (awm52-2-12fdcoy:p21). The demolition was not an AIF engineer task. Kirby (S48) remains the source: 08:15, 60-yard gap. 2/30 has 07:30.
- **Island demolitions (S36).** p.16: Woodlands oil depot, Kranji towers and Yew Tee oil tanks "successfully carried out". The Kranji ammunition dump (23 concrete magazines) was ordered at 1400 on 9 Feb and failed. This agrees with 2/12 (awm52-2-12fdcoy:p30-31), which supplies the times: towers by 1930 on 9 Feb, oil depot 0400 on 10 Feb. HQ RAE adds that the site was in enemy hands when reached, and that this was reported to AQ ~0300 on 10 Feb. The oil-depot blow and the dump failure were therefore near-simultaneous.
- **Mersing bridge (S47).** The Dec log shows the Mersing bridge charged by 7 Dec, removed, then re-armed (8 Dec) and waterproofed (13 Dec, Lt Heathcote, 2/10 Fd Coy Mersing section). So the charge sat for six weeks before the 23/24 Jan blow. See `../2-10FdCoy/`.
- **Rail bridge 768146.** 45 A/T Coy (= 45 Army Troops Coy RE) prepared it, but "Japs came on firing party too suddenly" (p.16). The grid 768146 is on the Bukit Timah rail line, near Bukit Timah/Holland Rd. Date not given; 11–12 Feb by context.
- **Engineers as infantry.** HQ RAE's sector was Japanese Golf Club House to Tanglin Rd, 13–15 Feb (p.9). Lessons (HQ8DivGS lessons.md:19, 253) single out 2/10 Fd Coy's use as infantry, "including cooks and clerks"; this diary records only the 2/10 cut-off party of 9 Feb (p.8).

## (c) Calibration facts

- **Explosives were rationed before the campaign.** RAE got 1/10 of the Malaya Command reserve (cut from 1/5, dec-p90). F.I.D. lots were unreliable (dec-p92). Compare the half-failed detonators at Genuang (awm52-2-12fdcoy:p11).
- **Labour.** Up to 300 from 13 Aux Pnrs plus 400 Chinese volunteers, "at the best only 10–15% efficient", who dispersed under bombing (p.15). 240 tons of Dannert wire were dumped. Mechanical equipment shifted 4000 c.yd/day (p.14).
- **Island works.** Real work on the Jurong–Kranji position only began on 7 Feb. The A/T ditch was started ~5 Feb (p.15).

## Open points

- Oct–Nov logs and intelligence summaries are page-mapped only. The Yong Peng–Muar bridge tables (dec-pp44–48) could feed the gazetteer (punch-list item 2).
- No demolition schedule with firing parties survives in either file.
- The Holland Road bridge (p.16) is unidentified.
