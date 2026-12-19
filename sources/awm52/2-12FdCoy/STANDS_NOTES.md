# Proposed changes to `analysis/stands/stands.csv` from the 2/12 Fd Coy RAE war diary (AWM52 5/13/12/6, 5/13/12/5)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.16), `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md`; see `analysis/stands/CHANGELOG_awm52_2-12fdcoy.md` for every change, the options chosen and the
proposals not applied. The text below is the proposal as written.

These are proposals only. stands.csv has **not** been edited.
- Citations use `awm52-2-12fdcoy:pNN` for the Jan–Feb file and `awm52-2-12fdcoy:dec-pNN` for the Dec 1941 log.
- Times are Malayan local. Each item reads **field: current → proposed**, followed by the evidence.
- Priority: **A** fixes a number or time and is backed by the unit's own account. **B** adds a unit or a note. **C** is a new stand candidate.

**Caveat.** The Jan–Feb typescript is a fair copy made in captivity from surviving notes (records were destroyed 11 Feb, awm52-2-12fdcoy:p32).
Its clock times are precise and probably come from a log, but it is not an original document.

Unit id `C_2_12FDCOY` exists in units/units.csv.

## Gemas

**S22 Gemencheh bridge ambush (B)**
- `demolition`: add "**3-span timber beam br at 56.7 m (from Seremban), charges concealed; 2/12 Fd Coy firing party Cpl Fittock + 4 under B Coy 2/30 (awm52-2-12fdcoy:p5); blown 'about 1600' per Maj Ramsay (awm52-2-12fdcoy:p7)**".
  This is consistent with 2/30's 16:10/16:20. No time change is proposed.
- `def_units`: add `C_2_12FDCOY` (firing party of 5).

**S23 Gemas: 2/30 forward position (A)**
- `demolition`: (empty) → "**Gemas rd and rly bridges blown on 2/30's order (Capt Peach) after the withdrawal, evening 15 Jan (reported 2400); S. Gemencheh rly br 2 m NE of Gemas blown by Cpl Pedvin 2/12 on his own appreciation, no infantry covering party or orders, as enemy appeared about to attack (awm52-2-12fdcoy:p7)**".
- `def_units`: add `C_2_12FDCOY` (2 Sec, Lt Campbell).

**S24 Batu Anam / Paya Lang (A)**
- `demolition`: (empty) → "**S. Muar rly br (3-span truss) at Londah Halt blown by Cpl Gray + 5, 2/12 Fd Coy, under 2/26 Bn (reported 1600 17 Jan); Bukit Siput ammunition and explosives dump blown 1935 19 Jan; concrete-cylinder road blocks Gemas–Buloh Kasap with 36 Fortress Coy RE (awm52-2-12fdcoy:p3, p8, p9)**".

## Segamat–Labis (no stand yet)

**New stand candidate: Segamat–Labis demolition belt, night 20/21 Jan (C)**
- 27 Bde rearguard from 115 MP. The first 2/12 blow was 2200 on 20 Jan. The causeway at 110.7 went at 0030 on 21 Jan, after the last troops, with half the detonators failing. The last 2/12 blow was 0230 at 102.3.
- Six road obstacles were blown (114.7, 111.2, 110.7, 104.3, 103.2, 102.3), plus two rail bridges that morning (awm52-2-12fdcoy:p10-11).
- JACAR 11 Inf 3 Coy: "about six bridges", the bicycle column held 40 min, the lorries ~6.5 h.
- This is the cleanest pair of a demolition list and an enemy delay figure in the campaign (R-BRG-1). If it is not a stand, attach it to S51 as context.

**S51 Labis cutting ambush (B)**
- `demolition`: append "**2/12 handed all demolitions S of 101.8 to Lt Smith RE (9 Ind Div) 1800 20 Jan; 101.8 craters abandoned at the 9 Ind Div brigadier's request in favour of the ambush demolition at 99.1; the 99.0 landslide was not ready (hard rock) (awm52-2-12fdcoy:p10)**".
  This identifies the ambush demolition as 99.1 m. It supports Condon's "culvert demolition failed" as an RE (not RAE) task.

## Ayer Hitam – Kulai

**S46 Ayer Hitam north / Sungei Sembrong (A)**
- `demolition`: append "**2/12 Fd Coy: Lt Watchorn's party blew the 3-span R.C. br at 60.3 m 'in face of the enemy'; OC picked them up at Ayer Hitam 2030 (awm52-2-12fdcoy:p15)**".
- `end`/time: the blow was **no later than ~2030**. That is earlier than 2/30's 21:00 and close to 27 Bde's 20:00.
  Proposal: put "2/12: blown by 2030" in `notes` and widen the time range to 20:00–21:00. Do not change `end`.
- `def_units`: add `C_2_12FDCOY`.
- Also add: "**S. Sedi 1-span R.C. br 65.8 m blown 0400 24 Jan on Capt Peach's order (awm52-2-12fdcoy:p13)**".

**S33 Namazie Estate / MS 42–44 (A)**
- `demolition`: (empty) → "**26 Jan 0400: craters 54.0, 52.9 and R.C. br 50.2 blown; R.C. br at 49.5 NOT blown, owing to the Gordons' early withdrawal (no covering party); 0130 27 Jan last two brs N of Simpang Rengam (48.5, 46.7) blown; 28 Jan evening: six demolitions 34.5–30.5 incl. three 1-span RC slab brs, party mortared at 34.4 (awm52-2-12fdcoy:p15, p17, p18)**".
- The 49.5 failure is the same event as 27 Bde's "Gordons failed 49 MP culvert". Keep a single item.

**S54 30 MP N of Kulai (A)**
- `demolition`: (empty) → "**29.2 br and 27.7 skew culvert blown by 2030 29 Jan; CRE 1200 29 Jan: demolitions to be loaded but NOT armed, no cylinder blocks or flame traps; 22.8 and 21.7 craters abandoned 30 Jan; all rly brs Kulai–Senai unloaded 0800 30 Jan for an FMS Rys train that never ran (awm52-2-12fdcoy:p19-20)**".

## Causeway and island

**S48 Johore Bahru Causeway bridgehead (B)**
- `demolition`: append "**outer demolitions by 2/12 Fd Coy under Capt Peach 2/30: Senai br 13.9 blown 0100 31 Jan after all troops cleared 14.0 m; estate rd to Tebrau 0200–0500: 4-span timber br over S. Skudai (0.3 m), 1-span br (1.8 m), 50 A/T mines 1.8–4.8 m, craters 6.5 m; no enemy; 2/12 party crossed Causeway 0550 (awm52-2-12fdcoy:p21)**".
- 2/12's diary does not mention the Causeway blow. No time is proposed from this source.

**S36 Kranji – Causeway sector (A)**
- `demolition`: append the following, all from awm52-2-12fdcoy:p30-31:
  - "**Woodlands oil depot blown 0400 10 Feb by 2/12 1 Sec firing party (Sgt Wilstencroft, DCM), 'drawing and firing', under 2/30 orders.**"
  - "**Naval W/T station Yew Tee, 8 towers, demolished by 1930 9 Feb.**"
  - "**Kranji ammunition store NOT blown: the keys had been taken to Singapore; the road was cut ~1530 by fire from the Navy's demolition of the oil tanks.**"
  - "**S. Kranji depth charges destroyed in store by shellfire 1400 9 Feb.**"
- `def_units`: add `C_2_12FDCOY`.
- `notes`: "2/12 0400 = 2/30 04:00 (HQ27Bde p.67); 27 Bde: RAE explosives truck destroyed 23:15 9 Feb, 2–3 h delay. That explains the 5-h slip from the planned 2300."

**S27 Parit Sulong (B, note only)**
- `notes`: "**2/12 Fd Coy prepared a Parit Sulong bridge demolition scheme 30 Dec 41 (Lt Watson recce, awm52-2-12fdcoy:dec-p132); the bridge was not RAE's by Jan (Segamat–Muar brs handed to RE 14 Jan, awm52-2-12fdcoy:p6).**" No `demolition` change.

## Outcome questions (not to apply)

- None. The diary does not bear on any stand's outcome.

## Strength rows for `units/strength_manual.csv` (action=add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_12FDCOY,1941-12-06,awm52-2-12fdcoy:dec-p141,add,250,reported,stated,h,"AF W.3009 244 OR + AF W.3008 6 offrs (dec-p133)",2/12 Fd Coy
C_2_12FDCOY,1941-12-31,awm52-2-12fdcoy:dec-p132,add,233,reported,stated,h,"diary: 5 offrs 228 o.r.",2/12 Fd Coy
C_2_12FDCOY,1942-01-31,awm52-2-12fdcoy:p22,add,213,reported,stated,h,"7 offrs 206 OR present; plus 19 at GBD and 13 in hospital (7/238 on strength)",2/12 Fd Coy
C_2_12FDCOY,1942-02-02,awm52-2-12fdcoy:p25,add,299,reported,approx,m,"86 OR reinforcements from GBD added to the 31 Jan figure of 213",2/12 Fd Coy
```
The 2 Feb row is derived. Apply it only if derived rows are acceptable.

## Rule-ledger evidence

- **R-BRG-1** (demolition vs repair race):
  - The Segamat–Labis six road obstacles, 2200–0230 on 20/21 Jan, against JACAR's "about six bridges" and 6.5 h (p.10–11).
  - A premature bridged by own troops in 5 h (p.12).
  - Misfires: half the detonators failed at Genuang (p.11).
  - A covering party withdrew early, so the 49.5 bridge stood (p.15).
  - "load not arm" and unloading for a train (p.19–20).
  - The OC's verdict: "no major demolitions possible … series of small delays" (p.16).
- **R-C2-1** (orders travel by line/runner): Cpl Pedvin fired the Gemencheh rail bridge with no infantry orders (p.7). Paloh road demolitions had no covering parties (p.12).
- **R-AIR-1**: interruptions of demolition and road work by bombing and machine-gunning (p.8, p.15). Coy camp bombed 9 Feb, 2 killed (p.30). Explosive dump at 30.6 lost to a bomb (p.17).
