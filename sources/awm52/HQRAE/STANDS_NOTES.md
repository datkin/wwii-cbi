# Proposed changes to `analysis/stands/stands.csv` from the HQ RAE 8 Aust Div (CRE) war diary (AWM52 5/5/12/6, 5/5/12/5)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.18), `docs/design/rule-ledger.md` and
`docs/design/logistics-evidence.md`; see `analysis/stands/CHANGELOG_awm52_rae.md` for every change, the options chosen and the
proposals not applied. The text below is the proposal as written.

These are proposals only. stands.csv has **not** been edited.
- Citations use `awm52-rae:pNN` for Jan–Feb and `awm52-rae:dec-pNN` for Oct–Dec.
- Priority: **A** fixes a number or time, **B** adds a unit or note, **C** is a new stand.

**Caveat.** The Jan–Feb log was written up in Changi from memory (signed 31 Mar 42; papers burnt 10 Feb). The Dec log is contemporary.

**Unit ids.** The ids for 2/10 Fd Coy and 2/12 Fd Coy exist in units/units.csv. **Missing:**
- HQ RAE 8 Aust Div (CRE)
- 2/6 Fd Park Coy RAE
- Johore Volunteer Engineers (JVE)
- 45 Army Troops Coy RE
- 13 Aux Pioneer Bn

**36 Fd Coy RE.** It was used for road blocks at Segamat, but units.csv has `C_36FORT` "36th Fortress Company" under `C_PENANG`. Check whether this is the same unit.

## Proposals

**S36 Kranji – Causeway sector (A)**
- `demolition`: append "**HQ RAE: Kranji ammunition dump (23 concrete magazines) ordered blown 1400 9 Feb with no prior preparation; party found road blocked by burning oil tanks and the keys in Singapore; on arrival by a new deviation the site was in enemy hands (reported to AQ ~0300 10 Feb) (awm52-rae:p16)**".
- This is consistent with 2/12 and gives the dump's size and the time of the failure.

**S47 Mersing (B)**
- `demolition`: append "**Mersing bridge charged before the war: charge removed 7 Dec, re-armed 8 Dec, waterproofed 13 Dec; 3 Endau bridges prepared by 2/10 Fd Coy 7 Dec (awm52-rae:dec-p88; awm52-rae:dec-p90)**".
- `prep`: note "**A/T obstacles at 72 mile Mersing rd and fields of fire cleared 10 Dec (awm52-rae:dec-p89)**".

**S48 Johore Bahru Causeway (B)**
- `notes`: "**HQ RAE and 2/12 Fd Coy diaries are silent on the Causeway demolition (awm52-rae:p5-6; awm52-2-12fdcoy:p21): not an AIF engineer task**". No change to the time.

**S23/S24 Gemas – Batu Anam (B)**
- `prep`: append "**concrete road blocks by 36 Fd Coy RE under CRE AIF from 8 Jan (awm52-rae:p3)**".

**New stand candidate (C): Holland Road – Bukit Timah rail line, 11–12 Feb**
- 45 Army Tps Coy RE prepared the rail bridge at 768146, but "Japs came on firing party too suddenly" (awm52-rae:p16).
- If S38–S41 (Bukit Timah, 10–12 Feb) cover this ground, add it there as a `demolition` note instead.

## Outcome questions (not to apply)

- None.

## Strength rows for `units/strength_manual.csv`

None proposed. HQ RAE (5 offrs, 26–27 ORs, Dec 1941) has no unit id. Add one only if an HQ RAE id is created.

## Rule-ledger evidence

- **R-BRG-1**:
  - The explosive allocation was cut to 1/10 of the reserve (dec-p90), and F.I.D. lots were unreliable (dec-p92). These supply side limits on demolition belts.
  - Kranji ammunition dump: ordered too late, no preparation, failed (p.16).
  - Rail bridge 768146: the firing party was overrun before firing (p.16).
- **R-WEAR-1 / labour**: civil labour was 10–15% efficient and fled under fire (p.15). Real work on the Jurong–Kranji line only began 7 Feb.
- **R-C2-2**: HQ RAE lost touch with its companies on 11 Feb. 2/6 Fd Pk Coy left no message at the RV, and 2/10 reported only at ~2100 (p.9).
