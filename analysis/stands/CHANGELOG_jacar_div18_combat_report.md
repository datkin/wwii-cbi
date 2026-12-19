# Stands table: changes from the 18th Division outline of the Malaya fighting (2026-12-19, stands v0.33)

Applies the proposals in `sources/jacar/div18_combat_report/STANDS_NOTES.md` (JACAR C14110723400 to C14110724100, 18th Division
『馬來作戰戰鬪經過ノ概要』, 8 Dec 1941 - 15 Feb 1942, frames 0544-0563) to `stands.csv`. Not committed. The pass starts from v0.32
(`CHANGELOG_jacar_cr6_batu_pahat.md`).

**Conventions.** As in the cr4-cr6 passes: `jacar:<ref>@<frame>` citations, each appended to the stand's `sources` without duplicates;
Malaya time with Tokyo in brackets ("T", Malaya = Tokyo - 1:30); Commonwealth values kept and the J account in `alt_ja`; "add" = append with
"; "; csv module, byte-identical round-trip checked; ASCII only. No `start`, `end`, `duration_h` or `outcome` changed. Unit id added:
J_114INF (S44); it exists in `units/units.csv`. No id created.

**Source.** An undated, post-campaign 13-page narrative with 3 sketch maps, in a neat stencil hand; no orders, tables or loss figures, and
its enemy strengths are round estimates. It was used for times and the sequence of the J wings, not for numbers.

**Evidence.** Every item was checked in `transcript.md`: 0550 (Sabak landing 02:15 T, airfield 22:00 T, town ~12:00 T 9 Dec), 0551
(~6,000 N of Kuala Krai, Tanah Merah at dawn 13 Dec, Kuala Krai 22:30 T 19 Dec), 0552 (Kuantan ~4,000 'with strong artillery', town dawn
31 Dec, airfield night of 3 Jan), 0553 (Endau ~200 on 19 Jan, Mersing ~500 on 26 Jan, ~600 'destroyed' N of Jemaluang), 0554-0555 (artillery
12:00 T 8 Feb, crossing 00:00 T 9 Feb, ~1,500 on the shore, ~2,000 counter-attacking with tanks, ~3 km by dawn), 0558-0560 (13 Feb attack
13:00 T, Hill 270; 14 Feb wings re-formed, Hill 226, Hill 135; Hill 150 afternoon 15 Feb; halted 22:00 T), Maps 1-3 (0561-0563).

**Options chosen.**
- **Corrections to the proposal text, from the transcript.**
  - S44: on 14 Feb 'the former left wing became the right wing' (114 Inf base) and took Hill 226; 55 Inf (Koba) formed the new left wing
    toward Keppel barracks; the former right wing (56 Inf) 'became the reserve and followed the left wing' (0558-0559). Only J_114INF was
    added; the proposal's J_56INF was not (reserve, not shown in contact). J_55INF was already there.
  - S47: the Map 3 attack time is 11:30 T = 10:00 Malaya on 26 Jan, after the coded end (00:00 26 Jan). The proposal read it as supporting
    the end; it is recorded as falling after it (end kept; the attack may have struck rearguards or an empty position).
  - S21: the text gives 22:30 T (21:00 Malaya); Map 1 has '2100' with the day illegible ('1?'), so the proposal's 'Map 1 has 21:00' is a
    reading of an uncertain label.
  - S18/S19: the text's start date for the Kuantan attack is illegible ('2?th'); the dates 27-28 Dec come from Map 2.
- **Placement.** The Kuantan manoeuvre went into `outcome_note` of S18 (hook, town at dawn 31 Dec) and S19 (airfield 20:00 3 Jan, Gambang
  and the Pekan road 19:30 4 Jan), as the cr6 pass did for an account that elaborates and does not contradict; the J estimates and the
  'town at dawn 31 Dec' vs 'withdrew W of the river night 31 Dec/1 Jan' point went into S18 `alt_ja`.
- **Added beyond the proposal:** S44 `j_losses` (qualitative only: 'fairly many' killed and wounded, no figure) and S44 `notes` (why
  J_114INF and not J_56INF; Hill 226 identification open); the Kota Bharu town time (~10:30 9 Dec) in S01 `alt_ja`; the ~6,000 estimate
  also in S21 `alt_ja` (it is the Kuala Krai figure).
- **Not filled:** `att_men` anywhere (the outline gives no J strengths, only battalion counts for the crossing: 4 + 3 bns, in S34 `alt_ja`).

**Totals.**
- **Field changes:** 24 in 10 stands: S44 5 (`att_units` extension; fills of empty `alt_ja`, `j_losses`, `notes`; `sources`), S18 3
  (`outcome_note` append, `alt_ja` fill, `sources`), S21 2 (`alt_ja` fill, `sources`), S01, S19, S20, S31, S34, S43, S47 2 each (one
  append to `alt_ja` or `outcome_note`, `sources`).
- **New stands:** none (section 3). Next free id stays S57.
- **Conflicts:** 4 recorded in `alt_ja` (section 2).
- **Strength:** no rows (the document gives no strengths). Rebuild run as prescribed; `units/strength_timeline.csv` unchanged (362 rows,
  diff empty).
- **analyse.py:** headline statistics unchanged (outcomes, durations, tank/AT splits, night, attacker strength known 26 of 56); field
  coverage: `j_losses` 34 → 35/56, `notes` 55 → 56/56, `alt_ja` 49 → 52/56. STANDS.md: version line, v0.33 clause, a v0.33 column
  ('unchanged') in the headline table, one row in 'Conflicts between sources'.

## 1. Changes

| # | stand | field | old value | new value | source |
|---|---|---|---|---|---|
| 1 | S47 | alt_ja | contact: J Koba Det reached the NW side of Mersing 24 Jan an... (kept) | + contact and end: J 18 Div outline (undated post-campaign summary), Map 3: Koba Det halted on the N bank of the Mersing R. from the evening of 21 Jan to 25 Jan and made an enveloping attack from the W at 10:00 (11:30 T) 26 Jan against ~500 on the S bank (jacar:C14110724100@0563; text '26th: beat about 500 enemy holding Mersing strongly', jacar:C14110724000@0553): the J halt from the evening of 21 Jan agrees with the 2/20 contact of 21 Jan (start kept) and settles the '16th' of C14110757400 as the 26th, the 24th being no contact date; the 10:00 26 Jan attack falls after the coded end 00:00 26 Jan (end kept: it may have struck rearguards or an empty position) | jacar:C14110724100@0563;jacar:C14110724000@0553 |
| 2 | S31 | alt_ja | outcome: J Koba Det (55 Inf) 'broke a stubbornly resisting e... (kept) | + J 18 Div outline: Koba Det 'destroyed about 600 enemy resisting stubbornly N of Jemaluang' (jacar:C14110724000@0553), a claim; its Map 3 shows ~300 S of Mersing and ~300 at Jemaluang (jacar:C14110724100@0563) | jacar:C14110724000@0553;jacar:C14110724100@0563 |
| 3 | S18 | outcome_note | ordered back to outpost line 30 Dec when J attacked down Jab... (kept) | + J (18 Div outline, Map 2): Takumi Det concentrated on the night of 27 Dec; a holding attack by 1 coy and 1 bn gun on the coast road 27-30 Dec while the main body hooked W through swamp and jungle from 28 Dec onto the enemy's left flank and rear; Kuantan town taken at dawn 31 Dec (jacar:C14110724100@0562; jacar:C14110723900@0552) | jacar:C14110724100@0562;jacar:C14110723900@0552 |
| 4 | S18 | alt_ja | (empty) | def_men: J 18 Div outline estimates ~4,000 'with strong artillery' in the Kuantan area (text, jacar:C14110723900@0552) and 1,500 at Balok on the coast road (Map 2, jacar:C14110724100@0562), vs establishment 800-1000 for this stand (the J text figure is the whole 22 Bde area); end: J took Kuantan town at dawn 31 Dec (jacar:C14110723900@0552) vs withdrawal W of the river night 31 Dec/1 Jan (end kept) | jacar:C14110723900@0552;jacar:C14110724100@0562;jacar:C14110723900@0552 |
| 5 | S19 | outcome_note | J crossed river upstream and infiltrated towards airfield 1-... (kept) | + J (18 Div outline): airfield taken by surprise on the night of 3 Jan, Map 2 20:00 (21:30 T) 3 Jan, which fits the 20:00 attack on the rearguard; 1 bn each at Gambang and on the Pekan road 19:30 (21:00 T) 4 Jan (jacar:C14110723900@0552; jacar:C14110724100@0562) | jacar:C14110723900@0552;jacar:C14110724100@0562 |
| 6 | S01 | alt_ja | end: J airfield rushed from 19:30, completely taken 21:30 (T... (kept) | + 18 Div outline: Takumi Det landed near Sabak 00:45 (02:15 T) 8 Dec and took the airfield by night attack 20:30 (22:00 T), inside the J 19:30-21:30 bracket above; Kota Bharu town fully taken ~10:30 (12:00 T) 9 Dec (jacar:C14110723800@0550); the landing time vs start 00:25 (start kept: the coded start is first fire) | jacar:C14110723800@0550 |
| 7 | S20 | alt_ja | end/outcome: J took Tanah Merah airfield 07:30 and Machang 0... (kept) | + 18 Div outline: Tanah Merah airfield 'at dawn on 13 Dec' (text, jacar:C14110723900@0551), Map 1 05:00 13 Dec (03:30 if Tokyo), Machang 11:00 13 Dec (Map 1; 09:30 Malaya if Tokyo, as above) (jacar:C14110724100@0561); the Map 1 Tanah Merah time is 4 h before the C14110756400 value, which is kept; enemy est. ~6,000 N of Kuala Krai (text, jacar:C14110723900@0551) | jacar:C14110723900@0551;jacar:C14110724100@0561;jacar:C14110723900@0551 |
| 8 | S21 | alt_ja | (empty) | end: 18 Div outline: Kuala Krai broken into and taken 21:00 (22:30 T) 19 Dec (text, jacar:C14110723900@0551; Map 1 '21:00', day illegible, jacar:C14110724100@0561) vs JM-54 19:30 (21:00 T) 19 Dec (end kept: if Map 1 is in Tokyo time like the text's other figures, Map 1 and JM-54 agree on 21:00 T and the text's 22:30 T is the odd one); def_men: J est. ~6,000 N of Kuala Krai (text, jacar:C14110723900@0551; Map 1 'enemy 6,000' E of the railway) | jacar:C14110723900@0551;jacar:C14110724100@0561;jacar:C14110723900@0551 |
| 9 | S34 | alt_ja | time: 2/19 C.2118 has B and D Coys reporting the enemy cross... (kept) | + 18 Div outline: J artillery opened 10:30 (12:00 T) 8 Feb (jacar:C14110724100@0554); both wings (Takumi 4 bns, Kohisa/114 Inf 3 bns) crossed together 22:30 (00:00 T 9 Feb), beat ~1,500 on the shore and several counter-attacks by ~2,000 with artillery and tanks, ~3 km deep by dawn, SW of Tengah airfield by evening 9 Feb (jacar:C14110724100@0555), J estimates | jacar:C14110724100@0554;jacar:C14110724100@0555 |
| 10 | S43 | alt_ja | start: J main assault 11:30 (Tokyo 13:00) after artillery co... (kept) | + end: 18 Div outline: after the attack of 11:30 (13:00 T) 13 Feb beat ~1,500, the right wing (Takumi, 56 Inf) took Hill 270 by the evening of 13 Feb and the left wing (114 Inf) reached the area NE of it (jacar:C14110724100@0558); if Hill 270 is the Pasir Panjang ridge Pt 270 the J held the ridge by the coded end 20:00 13 Feb, and the Hill 226 fight of 14 Feb belongs to S44 (map check open) | jacar:C14110724100@0558 |
| 11 | S44 | att_units | J_18DIV;J_55INF | J_18DIV;J_55INF;J_114INF |  |
| 12 | S44 | alt_ja | (empty) | 18 Div outline: 14 Feb the right wing (114 Inf base) broke a counter-attack by ~1,000 with tanks, took the fortress area of Hill 226 and by evening reached its eastern foot; the left wing (55 Inf, Col Koba) drove toward Keppel barracks and reached Hill 135; Hills 130[?]-150 (Keppel barracks, depots, hospitals, pillboxes) were the last line; Hill 150 taken in the afternoon of 15 Feb, the line through Hill 312[?] by evening; halted 20:30 (22:00 T) 15 Feb on word of the surrender (jacar:C14110724100@0558; jacar:C14110724100@0559; jacar:C14110724100@0560), vs end 14:30 15 Feb (end kept: the J time is the ceasefire) | jacar:C14110724100@0558;jacar:C14110724100@0559;jacar:C14110724100@0560 |
| 13 | S44 | j_losses | (empty) | 18 Div outline: under accurate enemy artillery 14-15 Feb 'our killed and wounded were fairly many' (jacar:C14110724100@0560); no figure | jacar:C14110724100@0560 |
| 14 | S44 | notes | (empty) | J_114INF added from the 18 Div outline: the right wing on 14 Feb, which took Hill 226 (jacar:C14110724100@0559); 56 Inf (the former right wing) followed the left wing in reserve and was not added (jacar:C14110724100@0559); Hill 226 is perhaps Pt 226 / Bukit Chandu (see S43 alt_ja; map check open) | jacar:C14110724100@0559;jacar:C14110724100@0559 |
| 15 | S47 | sources | (kept) | + jacar:C14110724100@0563;jacar:C14110724000@0553 |  |
| 16 | S31 | sources | (kept) | + jacar:C14110724000@0553;jacar:C14110724100@0563 |  |
| 17 | S18 | sources | (kept) | + jacar:C14110724100@0562;jacar:C14110723900@0552 |  |
| 18 | S19 | sources | (kept) | + jacar:C14110723900@0552;jacar:C14110724100@0562 |  |
| 19 | S01 | sources | (kept) | + jacar:C14110723800@0550 |  |
| 20 | S20 | sources | (kept) | + jacar:C14110723900@0551;jacar:C14110724100@0561 |  |
| 21 | S21 | sources | (kept) | + jacar:C14110723900@0551;jacar:C14110724100@0561 |  |
| 22 | S34 | sources | (kept) | + jacar:C14110724100@0554;jacar:C14110724100@0555 |  |
| 23 | S43 | sources | (kept) | + jacar:C14110724100@0558 |  |
| 24 | S44 | sources | (kept) | + jacar:C14110724100@0558;jacar:C14110724100@0559;jacar:C14110724100@0560 |  |

## 2. Conflicts recorded in `alt_ja` (existing values kept)

| stand | field | kept | J (18 Div outline) |
|---|---|---|---|
| S21 Kuala Krai | end | 19:30 19 Dec (JM-54, 21:00 T) | 21:00 (22:30 T) 19 Dec, text; Map 1 '2100', day illegible. If Map 1 is Tokyo time it agrees with JM-54 and the text is the odd one |
| S20 Machang | J time at Tanah Merah | 07:30 13 Dec (C14110756400, 09:00 T) | Map 1 05:00 13 Dec (03:30 if Tokyo); text 'at dawn'. Machang 11:00 on Map 1 = 09:30 Malaya, agrees |
| S18 Kuantan east bank | end, def_men | end 00:00 1 Jan; 800-1000 | town taken at dawn 31 Dec; ~4,000 with strong artillery (text, whole area), 1,500 at Balok (Map 2) |
| S47 Mersing | end | 00:00 26 Jan | J enveloping attack 10:00 (11:30 T) 26 Jan against ~500 on the S bank (Map 3) |

Claims recorded but not in conflict: S31 '~600 destroyed N of Jemaluang' (with Map 3's ~300 + ~300); S34 ~1,500 on the shore and ~2,000
counter-attacking with tanks (estimates); S01 landing 00:45 (02:15 T) vs coded start 00:25 (first fire; no conflict in substance).

## 3. Not applied, and for the user

1. **Endau, 19 Jan (candidate).** J beat ~200 (text) / ~300 (Map 3) at Endau with an attack at 10:00 (Map 3 '1000/19', Tokyo?) and a hook
   W across the river (0553, 0563). *Question:* add a stand? *Options:* (a) add S57 Endau with the Endau Force (C Coy 2/20 AIF and
   detachments); (b) leave it. *Recommendation:* (b) for now: the proposal does not name the British side (2/19 or 2/20?), the J figures
   are estimates, and no start/end can be coded from a British source yet. *Exact change if (a):* new row S57 from the 2/20 diary's Endau
   Force entries (awm52-2-20:p15 has C Coy detached until 26 Jan), att_units J_55INF.
2. **Hill numbers on the Singapore map.** Hill 270 (S43), Hill 226 (S44; perhaps Pt 226 / Bukit Chandu), Hills 130[?], 135, 150 and 312[?],
   and 'Adein'[?] need identifying on the mosaic. If Hill 270 is the Pasir Panjang ridge, the J held it by the S43 coded end (20:00 13 Feb).
3. **Time convention of the 18 Div maps.** The Kuala Krai and Tanah Merah times conflict between the text, Map 1 and JM-54. *Recommendation:*
   treat map labels as Tokyo time like the text (the Kuantan airfield label 21:30 = 20:00 Malaya fits the British 20:00 3 Jan attack on the rearguard); no change made.
4. **S44 J_56INF** (proposal): not added, since the outline puts 56 Inf in reserve on 14-15 Feb. *Exact change if wanted:* S44 `att_units`
   + `;J_56INF`.

## Strength rows and timeline

None written. Rebuild run with the prescribed command: `strength_timeline.csv` 362 rows, identical to v0.32 (empty diff).
