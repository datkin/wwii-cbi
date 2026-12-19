# HQ 22nd Australian Infantry Brigade, war diary, Nov 1941 – May 1942 (AWM52 8/2/22/9)

Citation tag: `awm52-22bde:pNN` (PDF page numbers).

## Source

RCDIG1025379, 173 pp, `cache/uploads/awm52/HQ22Bde/RCDIG1025379.pdf` (git-ignored; not to be committed), from
<https://s3-ap-southeast-2.amazonaws.com/awm-media/collection/RCDIG1025379/bundled/RCDIG1025379.pdf>.
The scans are greyscale and many typescript pages are very faint. Pages were read from the embedded JPEGs (`pdfimages -j`)
after background division and contrast stretching, cut into 3–4 strips at full resolution. Times are Malayan (GMT+7:30).
Japanese sources in this repo use Tokyo time, which is Malaya + 1:30. Map references are 6-figure: in January they are on
the Mersing/Jemaluang/Kota Tinggi 1-inch sheets, and in February on the 1-inch Singapore Island sheet.

## Files

| File | Content |
|---|---|
| `page_map.csv` | All 173 pages: kind, date or date range, and a note that ends with legibility |
| `transcript.md` | Nov–Dec 1941 summarised one line per entry. 1–13 Jan summarised one line per day. **14 Jan – 15 Feb transcribed verbatim** (Jan log pp.64–89, Jan App "A" Outer Bridgehead pp.90–98, casualties p.99, sketch maps pp.100–103 described, Feb log pp.104–139, Feb App "A" X Bn pp.140–148, App "B" Taylor narrative pp.149–158, casualty returns pp.159–160). POW diary Mar–May 1942 as a table, one line per day |
| `events.csv` | 108 rows (`date,time_local,place,type,detail,quantities,page,conf`): contacts, demolitions, orders received and given, landings, attacks, withdrawals, strengths, casualties |
| `engagements.csv` | 12 rows. Same header as `../2-4ATkRegt/engagements.csv`. `battery` holds the unit that fired (field batteries, armoured cars, carriers) and `gun_type` the weapon. The rows are Mersing (21–22 Jan), the Nithsdale arty (27 Jan), 30 Bty's guns lost (9 Feb), Bulim (10 Feb), the harassing-fire plan (11/12 Feb), armoured-car actions (12 Feb) and arty calls (13–14 Feb) |
| `strengths.csv` | 89 rows (`date,battery,officers,ors,guns_2pdr,guns_75mm,notes,page`). `battery` holds the unit. The rows are the HQ weekly returns (Nov–Dec 1941), the brigade and battalion strengths in the Feb log, the two casualty returns (flagged in `notes` as casualties, not strength), and the POW daily strength (1 Mar – 10 May 1942) |
| `itinerary.csv` | 34 rows (`date,time_local,place,unit,activity,mode,detail,page,conf`): Brigade HQ locations and moves, 2/30 style, including EASTFORCE HQ and the Outer Bridgehead Force HQ |
| `STANDS_NOTES.md` | Proposed changes to `analysis/stands/stands.csv` and `units/strength_manual.csv`. **None have been applied** |

## What the file contains

- **p.1** AWM cover.
- **pp.2–5 November log**, typed on C.2118 and signed by Lt K.W. Hutton (IO). The brigade is at Mersing. It covers trial manning of the
  battle HQ, exercises, the planned relief by 27 Bde, and the AWAKE/ARMOUR code words of 29 Nov.
- **pp.6–11, 38** Brigade Routine Orders Part I Nos 97–103.
- **p.12 and pp.35–37 December log**: degrees of readiness (first degree 3 Dec), mines, Malay volunteers, fifth-column reports,
  removal of stores, a summary of defence works, and the Brigade Group order of battle.
- **pp.13–34 and 39–58** weekly field returns of HQ 22 Aust Inf Bde, on AF W.3008 (officers) and W.3009 (ORs). Each week has
  Part A, the Part D roll and Part E. The weeks run from 1 Nov to 27 Dec 1941. Their figures are in `strengths.csv`.
- **pp.59–89 January log**, "Page 1"–"Page 31". **pp.90–98** App "A", Outer Bridgehead Force, 28–31 Jan. **p.99** battle
  casualties 16–31 Jan. **pp.100–103** four ink sketch maps of dispositions: Endau 7 Jan, Bt Langkap 19 Jan, Mersing–Jemaluang
  21 Jan, and Nithsdale.
- **pp.104–139 February log**, folios "1"–"36". Folios 22 and 23 are out of order (p.126 comes before p.125).
  **pp.140–148** App "A", the X Bn narrative for 10–11 Feb. It was compiled from reports by Chaplain Greenwood, Maj O'Brien,
  Lt A.F. Bathgate and Lt Woods. **pp.149–158** App "B", Brig H.B. Taylor's own account of 1–15 Feb. **pp.159–160** battle casualties
  8–15 Feb, with a campaign summary.
- **pp.161–173 POW diary**, Changi, 1 Mar – 10 May 1942. It is a daily record of strengths and routine, with three monthly covers.
  The April page "3" (p.167) is filed before the April cover.

**Contemporary or reconstruction.** The Nov–Dec log and returns are contemporary. **The whole Jan–Feb operational record is a typed fair
copy made in captivity.** The January pages and pp.104–128 of February are signed by J.G. Fairley, who was Staff Captain in January
(p.79), Acting BM from 11 Feb (p.126) and BM until 26 Apr 1942 (p.167). The fair copy was therefore typed between mid-Feb and
26 Apr 1942. Pages 132–139 are signed by Varley. The text keeps exact hours and grid references and reads like a log copied from
notes made at the time, not like a memoir. It is still copied, and it is sometimes edited with hindsight: for example the NOTE on
p.121/126 ("from information received later"), and p.131, which refers to Taylor's appendix. **App "B" is explicitly retrospective
and polemical.** Taylor wrote it at Changi after learning that Bennett had reached Australia (p.157), and it answers the GOC's
criticism of the brigade. Use App "B" for Taylor's intentions and for what Div said to him. Use the log for times. The POW diary
is contemporary, although the March pages were fair-copied by Stringer after 26 Apr.

## Legibility

The typescript ranges from faint to very faint, and parts of the scans are overexposed. With background division nearly all
of it could be read. Manuscript figures on the field returns are the weakest part. The OR totals for 15, 22 and 29 Nov are
approximate, and some totals were computed from the rank lines rather than read from the form (this is noted in `strengths.csv`).
`transcript.md` contains **33 `[?]` and 4 `[illeg]`**. Every page has a legibility note in `page_map.csv`. p.134 at 2245 is faint and
its reading is uncertain (see Open points).

## (a) Day-by-day summary (14 Jan – 15 Feb 1942)

- **14–17 Jan, Endau.** At 1100 on 14 Jan a D Coy 2/19 patrol of ENDAU FORCE met about 50 enemy at Pontian (p.64). On 15 Jan 16 Pl fought a
  delaying action to the S. Endau (enemy 30 casualties, own 3), and the boom was blown. 2/19 was warned for Westforce (pp.64–65). On 16 Jan
  Varley's platoon raided the S. Endau/S. Anak Endau junction. HMS *Kelana* was badly damaged, and at 1730 a false landing report caused
  the Endau Br to be blown (pp.65–66). At 2100 on 17 Jan Westforce ordered 2/19 to Yong Peng (it moved at 0400 on 18 Jan). Endau was evacuated by 0200 on 18 Jan, and the road was
  cratered back to the Tenglu Br by 0500 (pp.67–68).
- **18 Jan.** At 1230 Heath visited and EASTFORCE was formed under 3 Ind Corps. The Jemaluang–Kota Tinggi road was declared vital (pp.68–69).
- **19–23 Jan, Mersing.** At 1100 on 21 Jan Ramsbotham's platoon of 2/20 ambushed a party and killed 10 (p.71). At 0500 on 22 Jan a Japanese company rushed
  the Mersing Br "bait" and was "practically all destroyed". The artillery knocked out the OP on Lalang Hill and a mountain battery (pp.72–73).
  From 1900–2300 on 22 Jan EASTFORCE was readjusted: 2/18 (less 1 coy), 20 Bty and Bde HQ went to Nithsdale, and 2/20 stayed at Mersing (pp.73–74).
- **24–26 Jan.** **The Mersing Br was demolished at 0500 on 24 Jan, leaving a 150 ft gap (p.75).** At 1400 on 24 Jan Bde HQ moved to Kluang Rd 122½ mile, and at 0230 on 25 Jan
  the Kahang Br was blown, along with 9 bridges and 10 blocks (p.76). At 1600 on 25 Jan Bde HQ moved to 62 Mile on the Kota Tinggi Rd. At 1900 2/18 went into its ambush positions,
  and 2/20 fell back to the Jemaluang X-rds by 0200 on 26 Jan (p.78).
- **27 Jan, Nithsdale.** The enemy was contacted at 0100. **At 0300 the CO 2/18 sprang the ambush, with 20 and 60 Btys firing: 900 rounds in
  0300–0400 and 2500 by 1900. The enemy was estimated at least one battalion, with about 600 casualties; own casualties were 6 offrs and 86 ORs (pp.80–81).**
  At 0900 the BGS 3 Ind Corps gave the withdrawal timetable (pp.80–81). Bde HQ moved to 29 Mile at 1630.
- **28–31 Jan, withdrawal and Outer Bridgehead.** Demolitions were carried out down the Kota Tinggi Rd (pp.83–86). At 0800 on 29 Jan Taylor took command of the
  OUTER BRIDGEHEAD FORCE at Bt Meldrum, and Varley acted as commander of EASTFORCE (pp.85, 90–91). The Kota Tinggi bridges were blown at 0145–0200 on 30 Jan.
  The EASTFORCE convoy of 192 vehicles started at 2030 on 30 Jan; its rear entered the Causeway at 2255 by App A, or 2258 by the main log
  (pp.88, 96). The Bridgehead troops crossed from 0600 to 0800 on 31 Jan, and Taylor watched the Causeway blown (pp.97–98). From 0900 on 31 Jan
  Bde HQ was at Lim Chu Kang Rd 671225. Casualties for 16–31 Jan were **483** (p.99).
- **1–7 Feb.** The NW sector was occupied: 2/20 on the right (Kranji to P. Sarimbun), 2/18 in the centre, 2/19 on the left to the S. Berih (p.104).
  At 1230 on 7 Feb the GOC said that Taylor "could shoot as much as he wished", although harassing fire was still controlled by the CRA (p.110). Ottley's
  2/19 patrol reported concentrations opposite the brigade (p.111).
- **8 Feb.** Air activity from **0700**. **0745: artillery and mortars on all three battalions' forward areas.** At 0830 Bde HQ, Ama Keng and Tengah
  were shelled, and at 0915 an observation balloon went up. At 1430 there was intense fire over the whole area (pp.111–112). At 1750 "repeated requests" to HQ AIF for
  harassing fire produced no action that the brigade knew of (p.112). At 2000 2/20 was told to fall back on 2/18 at Ama Keng if pressed (p.113).
  **From 2145 to 2300 there were landings and attempted landings on the 2/20 front** (p.113), with more on the 2/18 front (p.114). By Taylor's account six landings had been made by 2300 (p.152).
  At 2330 the Bde Comd and Div Comd spoke, and 2/29 was sent to an RV at 665192 for 0100 (p.114).
- **9 Feb.** At 0015 all lines were out (p.114). At 0120 2/19 formed a perimeter, at 0325 2/20 formed one across the Lim Chu Kang Rd, and at 0330 2/18 and 2/10 Fd Coy formed one in front of
  Ama Keng (p.115). At **0530 Maj Davis and Capt Hence of 2/18 arrived at Bde HQ** (p.115). At **0600 the forward Bde HQ was at 664192. 30 Bty had lost
  8 guns, and Taylor met Pond, whose 2/29 had just arrived** (pp.115–116). At **0730 Taylor decided to re-form at Bulim**, and the advanced HQ opened there at 0800 (p.117).
  At **0930 Capt Butler (Div LO) brought the GOC's order to counter-attack Ama Keng with 2/29. The order was given at 1000 and cancelled when the enemy was found at and E of the
  aerodrome** (p.117). At 1300 the Bulim line orders were given; the line was occupied by 1600, and the **brigade was about 500 strong** (p.118). At **1500 Taylor phoned the GOC and was
  ordered to deny Bulim until 0600 on 10 Feb** (p.119). The rear HQ opened at Racecourse Village 777145 at 1930.
- **10 Feb.** At **0001 the BM brought the Div order** to hold Bulim until 0600 and then form a line with 12 Ind Bde from 707196 to 705167 (p.120). The conference was at 0145.
  At 0630 armoured cars and carriers caught about one company on the road at Bulim, causing about 100 casualties (p.121). Bde HQ was shelled out of its Jurong Rd site at 0810 and was back at 777145 by 0900.
  **Capt Morrison then brought a typewritten Div order for a position forward of Reformatory Rd.** At the 1000 conference 2/18 was 300 strong and Merrett's force 200 (p.122).
  **At 1030 Div told Taylor that the order "had not been intended to be put into operation forthwith"** (p.122). Bde HQ was at 786117 by 1100. At **1530 there was a Div order for a
  three-phase retaking of the W coast sector; at 1600 it was cancelled and replaced by an order to occupy 733153 to 732140 (Jurong Trig)**. Orders were given at 1700: X Bn on the right, Merrett on the left,
  and 2/18 (now 150 strong) in reserve (p.123). Bde HQ moved to 755129 at 1900 (p.124).
- **10/11 Feb, X Bn** (pp.140–148). X Bn was formed at GBD from about 550 fit men, in three companies of about 150. It moved at 1405, and the RMO Lindon was hit at 1515. Its positions on Reformatory Rd were ordered at 1745, and
  at 1900 it was ordered to Jurong Trig (the 11 Ind Div counter-attack "did not take place"). It marched at 2030 and was in position by **0015 with no patrols and no
  line**. **At 0300 it was attacked from the E, N and NW, a petrol dump was fired, and it dispersed.** A Coy was 27 strong by 0340. Parties reached the Malay Regt, GBD
  and Botanical Gardens. O'Brien reached Bde HQ at 1630.
- **11 Feb.** At 0400 Merrett's force was attacked, and at **0500 Bde HQ itself. Indian troops in the perimeter panicked.** 2/18 (150) came into the perimeter, and the
  enemy was pushed back to 758134 by 0700 (pp.125–126). Bde HQ moved to 767128 at 0930 and to 775121 at 1600 (pp.127–129). At 1300 the GOC allowed the line to be straightened (p.128).
  **At 1900 the strength was about 400** (p.130). From 2300 to 0630 a harassing-fire plan was fired, and "enemy ground movement was nil" (p.131).
- **12 Feb.** At **0700 Taylor handed command to Lt-Col Varley "to get some sleep"** (p.131). At 1130 the armoured cars immobilised 13 trucks (p.131). At 1430 the enemy
  took 761126, and at 1800 760131 (p.132). At 1830–1900 the Hill 160 patrol was lost and Anketell (CO 2/4 MG) was wounded. **The strength was about 600 at 1900** (p.133).
  **At 2030 Div gave permission to withdraw** to the Holland and Buena Vista Rd junctions. The withdrawal began at 2230 (p.133).
- **13 Feb.** At 0030 the temporary HQ was at 795115, and the **GOC asked by phone why the brigade had withdrawn** (p.134). At 0100 Bde HQ was at House 796113, and at 0145
  the withdrawal was complete (p.134). At 1100 2/19 (Anderson) occupied 792107–794105. **The strength was about 900 at 1900.** At 1930 44 Ind Bde withdrew from the Buena Vista Rd (p.135).
- **14 Feb.** There was patrol fighting on the Holland and Buena Vista Rds. Artillery was refused for lack of an OP (pp.135–136).
- **15 Feb.** Shelling and air attack. At 1150 there was a Div conference at Tanglin (p.137). At 1530 the GOC visited and praised "the steadiness" of the brigade (p.138). At 1950 the armistice was announced,
  and **at 2030 all firing ceased** (p.138). Casualties for 8–15 Feb were **1267** (63 offrs incl 2 RMOs, 1204 ORs, of whom 663 were missing), and **1750 for the campaign** (p.160).

## (b) Cross-checks

### With the battalion diaries (2/18, 2/19, 2/20; also 2/29)

| Question | 22 Bde log (and Taylor) | Battalions | Comment |
|---|---|---|---|
| **Start of the 8 Feb bombardment** | Air 0700; **arty and mortars on all 3 Bn forward areas 0745**; Bde HQ, Ama Keng and Tengah 0830; intense 1430 (pp.111–112) | 2/18: 0700–2330 (`2-18Bn` p.15); 2/20: "early evening", with arty and aircraft "active all day" (`2-20Bn` p23) | **Brigade supports 2/18's morning start**, and so does JACAR (Army fire for effect 07:30 Malaya). 2/20's "early evening" is the final intensification, not the start |
| **Landing time** | **2145 to 2300**, landings and attempts on the 2/20 front (p.113). Taylor: by 2300, six landings had been made (p.152) | 2/19: 2030 (corrected from 2230); 2/20: 2200; 2/18: 2230 | Brigade's earliest time is 2145 on the 2/20 (right) front, about 45 min before JACAR's 22:30 crossing and 22:40/22:50 landings. Brigade agrees with 2/20 on the order of events. It does **not** support 2/19's 2030. A log copied out later could have rounded a "~2200" up or down, but the 2145 is typed as given |
| **Assheton killed 1130 or ~1200** | Not in the log. Casualty list: "Killed in action 9 Feb", no time (p.159) | 2/20: 1130; 2/18: ~1200 | Brigade cannot settle it |
| **2/18 Bn HQ to Tengah by mistake ~0300 9 Feb** | **0530: Maj Davis and Capt Hence (2/18) "and party" arrived at Bde HQ and were placed forward of it, later with the Def Pl at the N end of the aerodrome** (p.115). 0500: the CO 2/18 reported the situation in his perimeter (p.115) | 2/18: at 0300 the CO ordered Bn HQ to the S edge of Ama Keng; Davis took it to the NW corner of Tengah "by misunderstanding" | **Consistent.** Brigade records only the arrival (2½ h later) and treats the party as a reserve. The log does not mention the misunderstanding |
| **Withdrawal orders of 9 Feb** | Decision to re-form at Bulim at **0730**, on Taylor's own initiative (p.117). **0930 GOC order (Butler) to counter-attack, given at 1000 and cancelled** (p.117). **Bulim line orders at 1300** (p.118). The NOTE (p.121) says 2/29 received the withdrawal order at **1400** | 2/29: counter-attack ordered at 0845, cancelled at 1210; ordered to Bulim at 1400. 2/18: "midday order to retire to Bulim", counter-attack cancelled. 2/19: CO ordered withdrawal at 0800 | **Div's order was to counter-attack (0930). The withdrawal was Taylor's.** At 1500 the GOC told Taylor he had "acted without orders" (App B p.154); the GOC then ordered Bulim to be held until 0600 on 10 Feb (p.119). The 2/29's 0845 counter-attack order comes 45 min before Butler reached Brigade, so 2/29 may have had it directly, or its time is a reconstruction. Brigade's 1000 cancellation against 2/29's 1210 is unresolved: Brigade records the cancellation "shortly after" giving the order |
| **Jurong line order, 10 Feb** | **The Div order arrived at 0001 10 Feb (BM): hold Bulim to 0600, then a line with 12 Ind Bde from 707196 to 705167** (p.120). Then came Morrison's typewritten Reformatory Rd order (about 0900), which Div at 1030 said was not for immediate execution (p.122). At 1530 a three-phase counter-attack order; at 1600 it was cancelled and replaced by the Jurong Trig order (p.123) | 2/29: ordered at 0145 to a N–S line from 703193, moved 0535, left alone 0920 (`2-29Bn` p.143-145). 2/18: 0300 conference, then withdrew before first light to the 12/11 m.p. inside 12 Bde (`2-18Bn` p.22). 2/19 (Merrett): left Bulim 0500 via Keat Hong | The brigade issued the 0145 orders for the Jurong line, with 2/29, the Reserve Bn and 2/20 in line and 2/18 in reserve. By 0900, however, Bde HQ was back at the Racecourse and Div was already planning a line forward of Reformatory Rd. **Taylor: "At this time no unit of the 22 Bde was in the front line" (p.154).** On the Jurong line the brigade had only 2/29 and the Reserve Bn, and 2/29 stayed with 12 Ind Bde (NOTE, p.126) |
| 2/29's arrival on 9 Feb | Ordered to the RV for 0100 (p.114). Taylor: 2/29 "arrived five hours later than anticipated" (p.158), and met Pond at 0600 (p.116) | 2/29: the BM (Beale) gave the order at 0145; the battalion left at 0330 and was in position at 0715 | Consistent. The delay came from the order reaching 2/29 at 0145, not from the 2/29 itself |
| Mersing Br demolition | **0500 24 Jan**, 150 ft gap (p.75) | 2/18: 2300 23 Jan; 2/20: 0400 24 Jan, 150 ft | Brigade and 2/20 agree (to within an hour, with the same gap). 2/18's 2300 23 Jan is the odd one |
| Nithsdale casualties | 6 offrs + 86 ORs = 92 (p.80). Return: 2/18 6 + 86 for 16–31 Jan (p.99) | 2/18: "the loss of 98" | Brigade's 92 is the same as Kirby's figure, and the casualty return gives the 2/18 total for the whole of 16–31 Jan as 92 |
| X Bn | Formed from about 550 men, 3 coys of about 150 (p.140); destroyed at 0300 11 Feb | 2/19: No 2 Coy X Bn about 150; 2/20: "X Bn dispersed" | Consistent |

### With JACAR (`sources/jacar/singapore_summary/`, times converted to Malaya)

- **8 Feb preparation:** JACAR has Army artillery fire for effect from 07:30 and divisional artillery from 13:30. Brigade has 0745 on the forward areas and
  "intense" fire at 1430. The two agree closely.
- **Crossing:** JACAR has the crossing begin at 22:30, with 18 Div ashore at 22:40 and 5 Div at 22:50. Brigade's 2145 is about 45 min earlier. 2/20's 2200 lies between them.
  JACAR's plan time for the simultaneous landing was 23:00 Malaya. Brigade's "by 2300 six landings" fits the main waves.
- **9 Feb:** JACAR says 5 Div took Tengah aerodrome in the evening. Brigade fought at the N end of the aerodrome from about 0730 and gave it up when it fell back to Bulim
  (1300–1600). The two do not conflict.
- **10 Feb:** JACAR has 18 Div setting out at 11:30, defeating about 2000 enemy "E of Tesiga[?]", and at night its left wing on Hill 160, 2 km WNW of Bukit Timah. **Brigade's Hill 160 is 761126.
  The patrol of 1830 12 Feb found it "strongly held" (p.133)**, and the enemy had taken 761126 at 1430 that day (p.132).
- **11 Feb:** JACAR says 18 Div committed 55 Inf at 08:30 west of Bukit Timah and then routed "~3000 fresh enemy" who counter-attacked from the SE. Brigade records the night attacks at
  0300 (X Bn), 0400 (Merrett) and 0500 (Bde HQ), and then a static front with effective harassing fire. JACAR's account of shelling "all night" from sunset on 11 Feb agrees with the brigade's
  harassing-fire plan from 2300 to 0630 (p.131).
- **15 Feb:** JACAR has British firing ceasing by 22:00 Tokyo, which is 20:30 Malaya. **Brigade: "2030 ALL FIRING CEASED"** (p.138). They agree exactly.

## (c) What Div ordered, and when (summary)

| Received | Div order | Brigade action | Page |
|---|---|---|---|
| 8 Feb 2330 | (Bde Comd to Div Comd) 2/29 to come under command, RV 665192 at 0100 | 2/29 arrived about 0600 | 114, 116, 158 |
| 9 Feb 0930 | Counter-attack and retake Ama Keng with 2/29 (by Capt Butler) | Given at 1000, then cancelled | 117, 153 |
| 9 Feb 1500 | Deny Bulim until 0600 10 Feb | Bulim line held | 119, 154 |
| 10 Feb 0001 | Deny Bulim until 0600, then a line with 12 Ind Bde from 707196 to 705167 | 0145 orders | 120 |
| 10 Feb ~0900 | Typewritten order: position forward of Reformatory Rd | 1000 orders; at 1030 Div said it was not for immediate execution | 122 |
| 10 Feb 1530 | Retake the W coast sector in 3 phases (to 1800 11 Feb) | Cancelled at 1600 | 123 |
| 10 Feb 1600 | Occupy 733153 to 732140 | 1700 orders; X Bn and Merrett went in at night | 123, 154–155 |
| 11 Feb 1300 | Permission to straighten the line by 400 yds | 1330 orders | 128 |
| 12 Feb 2030 | Permission to withdraw to the Holland and Buena Vista Rd junctions | Withdrawal 2230–0145 | 133–134 |
| 15 Feb 1950 | Armistice; firing to cease at 2030 | Ceased at 2030 | 138 |

## Open points

1. **Lettering of the appendices.** p.131 cites "SEE APPENDIX "A" BRIG. H.B.TAYLOR", but Taylor's account is App "B" and App "A" is X Bn. The
   remark on p.123 ("SEE APPX "A" - "X" BN") is correct.
2. **p.134 at 2245, 12 Feb:** the faint entry seems to read "Bde HQ established House 796113". This conflicts with the 0030 temporary HQ at 795115 and the 0100 House 796113 entries.
   It is entered in `itinerary.csv` with conf low.
3. **Rear of EASTFORCE onto the Causeway:** 2255 (App A, p.96) against 2258 (main log, p.88).
4. **Merrett/Merritt.** The diary spells the name "Merritt". The officer is Maj R.O. Merrett of 2/20 Bn. The note on `C_MERRETT` in `units/units.csv` says "Lt-Col Merrett (2/26 Bn)",
   which looks wrong. It has not been edited.
5. **Strength figures** are the brigade's own round numbers for the infantry under command at 1900 each day ("approx"). They exclude 2/29, the Reserve Bn and the attached 2/4 MG,
   except where stated. The rise from 400 to 900 between 11 and 13 Feb is stragglers coming back from GBD, not reinforcement.
6. **Taylor's "approx 850 killed" (p.158)** can only be killed plus missing. The return (p.160) has 36 KIA, 71 missing believed killed and 8 DOW among the ORs, but 663 missing.
7. **Not read in detail:** the Part D/E pages of the weekly returns for 15, 22 and 29 Nov. The OR totals for those weeks are approximate. Routine Orders (pp.6–11, 38) are only summarised.
8. The 9 Feb counter-attack: Brigade records the order at 0930–1000 and its cancellation "shortly after", while 2/29 records 0845 and 1210. This is not resolved.
