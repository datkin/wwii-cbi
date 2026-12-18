# Kirby vol. I — battalion-strength footnotes, read from the page images

Source: Kirby, *The War Against Japan*, vol. I (HMSO 1957). Read from the Google Books page images
in `cache/kirby/kirby_vol1.pdf`. Renders are in `cache/kirby_pages/` (`k600-366.png` = p. 281 at 600 dpi).
The archive.org djvu OCR (`cache/kirby/kirby_vol1_djvu.txt`) is derived from the same scan; its
errors are listed under each item.

## 1. p. 281, footnote 1 — 12th and 28th Brigades after Slim River, 8 January 1942

PDF p. 366. Chapter XVI "The Loss of Central Malaya", section "Effect of the Slim River disaster". 

Exact transcription (layout as printed):

> ¹ The approximate strength of the seven battalions of 12th and 28th Brigades on the 8th January was:
>
> | Battalion | Strength |
> |---|---|
> | 4/19th Hyderabad | 3 officers and 110 men |
> | 5/2nd Punjab | 1 officer and 80 men |
> | 2nd Argyll and Sutherland Highlanders | 4 officers and 90 men |
> | 5/14th Punjab | 6 officers and 129 men |
> | 2/2nd Gurkha Rifles | 400 all ranks |
> | 2/9th Gurkha Rifles | 350 all ranks |
> | 2/1st Gurkha Rifles | Nil |

All readings are clear at 600 dpi; there are no [?] readings. **2/1st Gurkha Rifles: "Nil"**: the
battalion had ceased to exist as a unit.

How the archive.org OCR garbles it (djvu lines 17554–17565):

| Item | OCR | Image |
|---|---|---|
| A&SH unit name | "and Argyll and Sutherland / Highlanders" | 2nd Argyll and Sutherland Highlanders |
| A&SH officers | (missing) "officers and go men" | **4** officers and **90** men |
| 5/14th Punjab officers | "é officers" | **6** officers |
| 2/1st GR | "2/tst Gurkha Rifles … Ri" (value lost) | **Nil** |

Derived totals (not printed): 14 officers + 409 men for the four battalions given in officers/men,
plus 750 all ranks for 2/2 and 2/9 GR, i.e. about 1,173 all ranks for seven battalions.

## 2. p. 400, footnotes 1–4 — Singapore Island, 12 February 1942

PDF p. 501 (`cache/kirby_pages/k300-501.png`). Chapter XXIII "The Battle for Singapore Island".

> ¹ The strength of 22nd Australian Brigade had, by the morning of the 12th, been reduced to 800 all
> ranks. Attached to the brigade were about 200 survivors of 15th Brigade and also 100 men of 1/5th
> Sherwood Foresters, who had been isolated from 'Tomforce'. The 2/26th Battalion was placed under
> command of 22nd Brigade during the afternoon.
>
> ² 2/30th Battalion rejoined 8th Australian Division on the 13th.
>
> ³ The strength of 44th Brigade was approximately 1,200 all ranks at this time.
>
> ⁴ 1st Malaya Brigade consisted of 2nd Loyals (less one company), 1st and 2nd Malay Battalions,
> 5th Beds and Herts (less two companies) and the composite Royal Engineer Battalion.

OCR errors: "2/goth" (= 2/30th), "Ist and and Malay" (= 1st and 2nd Malay). The numbers 800, 200, 100
and 1,200 come through correctly.

## 3. Other battalion/brigade strengths in Kirby's running text (from OCR, not re-checked against the image)

| Printed page (approx.) | Date | Unit | Statement |
|---|---|---|---|
| ~190–191 | 10 Dec 1941 | 8th Bde battalions (Kelantan) | stragglers rejoining brought "the strength of the battalions up to some 600 men each" |
| ~216 | by 22 Dec 1941 | 8th Brigade | strength reduced by 553 all ranks, killed, wounded and missing; "remained a fighting formation" |
| ~288 | 11 Jan 1942, 1 a.m. | Tester's force (Selangor coast) | "reduced to some 200 all ranks" on reaching Batu Tiga |
| ~312 | 19 Jan 1942 | 2/29th Bn (two leading coys) | "only seven officers and 190 other ranks" broke through to 2/19th at Bakri |

Kirby App. 15 (Japanese establishment strengths) and App. 18 (landed strengths) give the Japanese
figures; see `app15.md` and `app18.md`. Kirby's App. 21 chart (8 Feb 1942) note 3 says certain
battalions "were being reformed at the beginning of February, mos[tly] with half-trained recruits,
and were not then considered fit for action". The note is cut at the fold.

## Corrections for `extract/pilot/gold_kirby.jsonl` (not edited here)

| Line | Record | Gold value | Image value |
|---|---|---|---|
| 103 | unit name | "and li and Sutherland Highlanders" | **2nd Argyll and Sutherland Highlanders** |
| 103 | officers / ORs | no `off`; `raw`:"officers and go men", note "'go' probably 90", c=l | **off 4, ors 90** (the "probably 90" guess is right) |
| 104 | 5/14th Punjab | ors 129, `raw` "é officers …", no `off` | **off 6**, ors 129 |
| 107 | unit name | "2/tst Gurkha Rifles" | **2/1st Gurkha Rifles** |
| 107 | strength | `raw`:"Ri", note "figure illegible in OCR", c=l | **"Nil"**, i.e. all = 0 (unit destroyed/dispersed) |
| 101, 102, 105, 106 | 4/19 Hyd 3+110; 5/2 Pb 1+80; 2/2 GR 400; 2/9 GR 350 | as gold | **agree** |
