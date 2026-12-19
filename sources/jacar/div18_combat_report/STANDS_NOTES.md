# Proposed changes to `analysis/stands/stands.csv` from the 18th Division outline (JACAR C14110723400 to C14110724100)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` (v0.33): S01, S18-S21, S31, S34, S43, S44 and S47 applied (S47 attack time read as 10:00 26 Jan, after the coded end; S44 J_114INF added, J_56INF not: in reserve); Endau candidate not added (no British unit identified); no strength rows; see `analysis/stands/CHANGELOG_jacar_div18_combat_report.md`.

These are proposals only. Times are Malayan [Tokyo]. Citations are `jacar:<ref>@<frame>`.

Priority:
- **A**: a time or fact from the J divisional account.
- **B**: a note.
- **C**: a candidate.

The document is a post-campaign outline: it has no loss figures, and its enemy strengths are estimates.

- **S47 Mersing (A), `alt_ja`.** Add: "**J (18 Div Map 3): Koba Det on the N bank of the Mersing R. from the evening of 21 Jan, halted to 25 Jan; enveloping attack from the W 10:00 [11:30] 26 Jan against ~500** (jacar:C14110724100@0563; jacar:C14110724000@0553)."
  - This supports the coded start (contact 21 Jan) and the end (26 Jan). It resolves the "24th/26th" note from C14110757400: the 24th is not a contact date.
  - `att_men`: no figure.
- **S31 Nithsdale (B), `alt_ja`.** Add: "**18 Div: ~600 enemy 'annihilated' N of Jemaluang** (jacar:C14110724000@0553); Map 3 shows ~300 S of Mersing and ~300 at Jemaluang (jacar:C14110724100@0563)." This is a claim.
- **S18/S19 Kuantan (B).**
  - `outcome_note`: add "**J (18 Div Map 2): holding attack by 1 coy + 1 bn gun on the coast road 27-30 Dec while the main body hooked W through swamp and jungle from 28 Dec; town taken dawn 31 Dec; airfield 20:00 [21:30] 3 Jan; Gambang and Pekan road 19:30 [21:00] 4 Jan**" (jacar:C14110724100@0562; jacar:C14110723900@0552).
  - `alt_ja`: add "J estimate ~4,000 with strong artillery (text) / 1,500 (map)."
  - S19 end 03:00 4 Jan: J airfield 20:00 on 3 Jan fits.
- **S01 Kota Bharu (B), `alt_ja`.**
  - Add "18 Div: landing 00:45 [02:15] at Sabak; airfield by night attack 20:30 [22:00]" (jacar:C14110723800@0550).
  - Note that 20:30 sits inside the existing J 19:30-21:30 airfield bracket.
- **S20 Machang (B), `alt_ja`.**
  - Add "18 Div: Tanah Merah airfield dawn 13 Dec (Map 1 05:00 = 03:30 Malaya if Tokyo), Machang 11:00 [Tokyo] 13 Dec" (jacar:C14110724100@0561).
  - The existing J times (07:30 and 09:30 Malaya) agree for Machang. The map's Tanah Merah time differs by 4 h. Keep the C14110756400 value.
- **S21 Kuala Krai (B), `alt_ja`.**
  - Add "18 Div: entered 21:00 [22:30] 19 Dec (jacar:C14110723900@0551) vs JM-54 19:30 [21:00]; enemy est. ~6,000 N of Kuala Krai (jacar:C14110724100@0561)."
  - Map 1 has 21:00. If Map 1 and JM-54 are in Tokyo time and the text says 22:30, the text is the odd one out.
- **S34 Sarimbun (B), `alt_ja`.**
  - Add "18 Div: both wings (4 + 3 bns) crossed 22:30 [00:00 9 Feb]; ~1,500 at the shore; counter-attacks by ~2,000 with guns and tanks; ~3 km deep by dawn; SW of Tengah airfield by evening 9 Feb" (jacar:C14110724100@0555).
  - Artillery opened 10:30 [12:00] 8 Feb (jacar:C14110724100@0554). Already reflected by the singapore_summary rows.
- **S43 Pasir Panjang (A), `alt_ja`.**
  - Add "**18 Div: right wing (56 Inf, Takumi) took Hill 270 by the evening of 13 Feb after the 11:30 [13:00] attack; left wing (114 Inf) NE of it** (jacar:C14110724100@0558)."
  - Map check: is Hill 270 the Pasir Panjang ridge Pt 270? If it is, J holds the ridge by the coded end (20:00 13 Feb). That supports the coded end, and the Hill 226 dispute concerns the 14th (S44).
- **S44 Depot Rd - Alexandra (B), `alt_ja`.**
  - Add "18 Div: 14 Feb right wing (114 Inf) took Hill 226 after breaking ~1,000 with tanks; left wing (55 Inf) to Hill 135 toward Keppel barracks; Hills 130[?]-150 the last line (barracks, depots, hospital, pillboxes); Hill 150 afternoon 15 Feb; halted 20:30 [22:00]" (jacar:C14110724100@0558-0560).
  - Add J_114INF to `att_units` (it was the wing that took Hill 226): `J_18DIV;J_55INF` → `J_18DIV;J_55INF;J_114INF;J_56INF`. All four ids exist in units.csv.
- **Candidate (C):** none new. The Endau action of 19 Jan (~200-300 enemy, 2/19 or 2/20 AIF detachments?) could be a minor stand if a British source exists.

## Rows for `units/strength_manual.csv`

None. The document gives no strengths.

## For the user

- Identify Hill 270 and Hill 312[?] and 「アデイン」[?] on the Singapore map.
- The Kuala Krai and Tanah Merah times conflict between the text, Map 1 and JM-54. Decide which convention the maps use.
