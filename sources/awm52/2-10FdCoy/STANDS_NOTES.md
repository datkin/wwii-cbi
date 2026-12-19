# Proposed changes to `analysis/stands/stands.csv` from the 2/10 Fd Coy RAE war diary (AWM52 5/13/10/4)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.17), `units/strength_manual.csv`, `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md`; see `analysis/stands/CHANGELOG_awm52_2-10fdcoy.md` for every change, the options chosen and the
proposals not applied. The text below is the proposal as written.

These are proposals only. stands.csv has **not** been edited.
- Citations use `awm52-2-10fdcoy:pNN`. Times are Malayan local.
- Each item reads **field: current → proposed**, followed by the evidence.
- Priority: **A** fixes a number or time and is backed by the unit's own account. **B** adds a unit or a note. **C** is a new stand candidate.

**Caveat.** The diary is a post-surrender reconstruction (Selarang), signed by the OC. Its times are precise, and the appendices give charge weights.

Unit id `C_2_10FDCOY` exists. Note that `C_2_10FD` is 2/10 Fd **Regt** (artillery). S31, S36 and S48 list only `C_2_10FD`; check whether the engineers were meant.

## East coast (22 Bde)

**S47 Mersing (A)**
- `demolition`: "Mersing bridge blown by 2/10 Fd Coy 23:00 23 Jan (awm52-2-18:p5)…" → "**Mersing bridge (5-span R.C., 320 ft) blown 05:00 24 Jan by 1 Sec 2/10 Fd Coy on Lt Col Asheton's order, gap ≥150 ft; 4,000 lb gelignite, loaded 7 Dec and primed since 8 Dec (awm52-2-10fdcoy:p6, p27); Endau–Mersing rd: 5 bridges and 4 craters 100.4–91.4 M blown 20:00 17 Jan–07:00 18 Jan, 2,000 lb (p4); Tenglu Br 19 Jan (p5); Kahang Br (5-span R.C. 265 ft) 02:30 25 Jan, 120 ft crater (p7, p30-31); Kluang–Jemaluang rd 10 bridges + 12 blocks 06:00–21:30 25 Jan ending at Lenggor (450 ft gap) (p7, p25-26)**". Keep the 2/18 and 2/20 times as variants in `notes`.
- `notes`: add "premature at Tenglu 23:00 6 Jan (lightning via phone line?), repaired by 11:00 7 Jan (p3); Mersing road block closed under fire 14:00 21 Jan (p5)".

**S31 Nithsdale Estate (B)**
- `demolition`: (empty) → "**27 Jan: 122.4 M bridge blown under fire 11:00 (Capt Carter 2/20); 73.5 M craters 13:00 (Lt Col Varley); 72.75 M crater 13:30 and Jemaluang Police Stn R.C. bridge 71.5 M 14:00 (Capt Oakie 2/18); bypass bridge + 8 craters at 853,317 21:00 26 Jan (Varley) (awm52-2-10fdcoy:p8-9)**".
- `def_units`: add `C_2_10FDCOY` (2 Sec demolition parties).

## Kota Tinggi – Johore Bahru (no stand yet)

**New stand candidate: Jemaluang–Kota Tinggi–Tebrau demolition belt, 28–31 Jan (C)**
- 22 Bde/E Force withdrawal behind 25+ demolitions:
  - 59.4, 56.4, 54.2, 52, 46.25 M; Dohol (40 M, 220 ft) 10:00 29 Jan.
  - Kota Tinggi Br 01:45 30 Jan (App 9 01:15). Tampoi rail viaduct 19:00 30 Jan.
  - 18 M and 15.5 M craters 00:50/01:30 31 Jan. Tebrau Br 03:15 31 Jan, partial then refired.
  - 3 M culvert 05:30 31 Jan as the final mainland demolition (awm52-2-10fdcoy:p9-14, p34-37, p57).
- If not a stand, attach to S48 as context.

**S48 Johore Bahru Causeway bridgehead (B)**
- `demolition`: append "**E Force rearguard demolitions: Tebrau Br 03:15, crater 4.75 M ~05:00, culvert 3 M 05:30 31 Jan ('final demolition on mainland'); 2/10 demolition party over the Causeway 06:30 (awm52-2-10fdcoy:p13-14). 2/10 is silent on the Causeway blow itself.**"
- `def_units`: add `C_2_10FDCOY` if engineers are meant (current `C_2_10FD` is artillery).

## Island

**S34 Sarimbun / NW beaches (B)**
- `def_units` already includes `C_2_10FDCOY`. `notes`: add "**2/10 Fd Coy (~240 all ranks, 4 Bren, 4 TSMG) fought as infantry under 2/18 Bn at Ama Keng from 02:15 9 Feb on CRE order of 01:00; 08:30 bayonet charge with C Coy 2/18 (Capt Oakie) and Dalforce; withdrew 09:25; casualties by 11:15: 11 k, 5 m, 21 w; 5/150 at Bulim 14:00; all transport lost (awm52-2-10fdcoy:p16-21, p39-41)**".
- `def_men_lo/hi`: if these were built without engineers, add ~240.

**S35 Tengah–Bulim (B)**
- `notes`: add "2/10 Fd Coy reassembled at Bulim 14:00 9 Feb (5/150), to Stevens Rd 10 Feb (awm52-2-10fdcoy:p21)".

**S36 Kranji–Causeway**: no 2/10 evidence; see the HQRAE and 2/12 notes.

**Candidate note for any Holland Rd / Buona Vista stand (C)**
- 64 A/T mines in 2 belts, Holland Rd 783,118, 06:00 13 Feb. Bridge over the railway, Buona Vista Rd 780,112, blown 07:00 14 Feb on Brig Varley's order; "Rd & railway beneath it blocked" (awm52-2-10fdcoy:p22-23).

## Outcome questions (not to apply)

- None. The diary does not contradict any stand outcome.

## Strength rows for `units/strength_manual.csv` (action=add)

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_10FDCOY,1942-02-09,awm52-2-10fdcoy:p20,add,240,reported,approx,m,"'4 Bren Guns & 4 Tommy Guns for 240 men' before Ama Keng",2/10 Fd Coy
C_2_10FDCOY,1942-02-09,awm52-2-10fdcoy:p21,add,155,after_loss,stated,h,"5 offrs 150 ORs at Bulim 1400 after Ama Keng; ~30 more at GBD",2/10 Fd Coy
C_2_10FDCOY,1942-02-10,awm52-2-10fdcoy:p21,add,197,reported,stated,h,"5 offrs 192 ORs with reinforcements from GBD",2/10 Fd Coy
C_2_10FDCOY,1942-02-15,awm52-2-10fdcoy:p51,add,177,reported,approx,m,"armistice rolls: 6 offrs + ~171 ORs in field; 1/17 in hospital (pp.51, 54-56)",2/10 Fd Coy
```

## Missing unit ids

- JVE (Johore Volunteer Engineers; floating bridge at Kota Tinggi, p.13).
- 2/6 Fd Park Coy (mines, p.22). HQ RAE 8 Aust Div.
- 2/17 Dogra (`C_2_17DOG`), 17 Fd Coy S&M (`C_17FDCOY`) and `C_DALFORCE` exist.

## Rule-ledger evidence

- **R-BRG-1:**
  - Mersing 05:00, Kahang 02:30, Kota Tinggi 01:45 (App 01:15) and Tebrau 03:15 confirm the existing citations.
  - Refire cases (Lenggor, Tebrau) were completed the same night.
  - Charges at 34–83% of calculated still dropped the Kahang bridge.
  - Mersing stayed primed for 6.5 weeks.
  - 37,300 lb used in Jan for ~40 blows.
- **R-C2-1:**
  - S&M did not prepare the Kahang bridge, and 2/10 did it with 30 h notice (p.6).
  - The ordering officer at 59.4 M had left, so the engineer officer blew on his own authority (pp.9–10).
  - A crater was blown by the rearguard without an officer's order (p.13).
  - A 16 Jan blow was triggered by a false landing report (p.4).
- **R-DISP-1 / stragglers:** ~30 of the coy went to GBD instead of rejoining after Ama Keng (p.20).
