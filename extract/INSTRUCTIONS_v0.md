# Extraction instructions v0.1 (Malaya 1941–42)

v0.1 (2026-12-18) adds the Japanese-monograph rules and four closed-list values; see "Changes in v0.1" at the end. Everything in v0 still holds.

You will read one chunk of a historical text about the Malayan campaign. Every sentence in the chunk starts with its number in square brackets, like `[4796]`. Your job is to write **facts the text states** as JSON Lines, with one fact per line. You must not interpret, sum, convert or guess. Code later resolves names, places, units and dates; your job is only to record what this text says and where it says it.

Validator: `extract/check.py`. A record that fails it is discarded.

## Output rules

1. Output only JSON Lines: one JSON object per line, with no prose and no code fences. If nothing in the chunk qualifies, output nothing.
2. Every record has:
   - `r`, the type;
   - `src`, the source id given in the chunk header;
   - `s`, the list of sentence numbers that state the fact;
   - `b`, the basis;
   - `c`, the confidence.
3. **Cite, don't quote.** Put sentence numbers in `s`. If the actor appears only as "it", "they" or "the battalion" and was named in an earlier sentence, include that earlier sentence's number in `s` too.
4. **Copy names exactly as printed**, OCR errors included ("llth Indian Division", "gist Infantry .Regiment"). If a name or number looks garbled, set `"ocr":1`. Put any garbled number in `raw` as a string and leave the numeric field out. Do not expand, normalise or correct anything.
5. **Leave a key out** when the text does not give its value. Never write null, "" or "unknown". The two exceptions are `pl` and `u`, which may be "" when the record is needed but the text gives no name.
6. **Never derive.**
   - Do not add numbers together.
   - Keep "3 officers and 110 men" as `off`:3 and `ors`:110.
   - Do not convert a percentage into men.
   - Do not work out a date from a day of the week.
   - Write a range as `[lo, hi]`.
   - If the number is vague ("many", "a few"), set `nq` and leave `n` out.
7. **Dates.**
   - `d` is ISO `YYYY-MM-DD`.
   - If the date comes from an earlier sentence or a heading rather than the cited sentence, add `"dq":"ctx"`.
   - If there is no date anywhere, leave `d` out.
   - `t` is the time **exactly as written** ("about 3.30 a.m.", "0345 hours", "night 4/5", "dawn").
8. **Split.** Write one record per actor and per fact. For "the 2/1st and 2/2nd Gurkhas withdrew", write two `mv` records. For a fight with losses, write one `eng` record plus a `loss` or `eq` record for each side and item. Link them with `e` set to the `eng` record's `id`.
9. `eng.id` is a short id that is unique within the chunk: the source letter plus a number, such as `k1`, `p3`, `w2`.
10. `sd` is the side: `J` for Japanese, `C` for Commonwealth. Set it whenever it is clear.
11. If something matters and no type fits, use `x` with a short `kind` and a ≤25-word paraphrase in `txt`. Put any other detail worth keeping in `note`, also ≤25 words, and quote only short phrases.
12. Do not extract:
    - background, retrospective judgement or analysis, unless it states a fact (a strength, a time, a place, an order);
    - facts from footnotes that only give a biography or a citation.
    Strength tables in footnotes **are** wanted.

## Common keys

| key | meaning |
|---|---|
| r | record type (below) |
| src | source id |
| s | [sentence numbers] |
| d, dq, t | date, `ctx` if the date comes from context, time as written |
| b | basis: `stated` `approx` `estimated` `claimed` `reported` `quoted` |
| c | confidence that you read it right: `h` `m` `l` |
| note | ≤25 words |
| ocr | 1 if the text looks garbled |
| raw | the garbled original string |

`b` guide:
- `approx`: "about", "some".
- `estimated`: the text says the figure is an estimate.
- `claimed`: one side's claim, such as a Japanese claim.
- `reported`: "it was reported".
- `quoted`: the text is quoting a war diary or a person.

## Record types

**ud: unit state.** A unit's strength, condition or posture at a time.

Keys:
- `u` the unit; `pu` the parent unit (for a company of X, `pu` = X); `sd`.
- Strength: `men`, `off`, `ors`, `all` (all ranks); `fmen` (fighting men); `guns`; `tanks`; `pct`. Use `nq` for vague figures, and `strw` for the strength wording when it is not a number ("about a company").
- `post`, `mis` (mission text), `loc`, `cond` (fatigue or morale, ≤15 words).

**pos: position.** Where a unit is.

Keys: `u`, `pu`, `sd`, `pl` (place as written), `rel`, `dist` (as written, e.g. "3 miles"), `grid` (milestone or map ref as written), `post`.

**eng: engagement.** A fight.

Keys:
- `id`.
- `att` and `def`: lists of unit names as written.
- `pl`, `rel`, `grid`.
- `out`: the outcome from the **defender's** side.
- `tac`: a list of tactics.
- `t_end`: time the fight ended.

**loss: casualties.**

Keys: `e` (eng id), `u`, `pu`, `sd`, `cat`, `n` (a number or [lo,hi]), `off`, `ors`, `of` (unit of `n`), `nq`.

**eq: equipment lost or captured.**

Keys: `e`, `u`, `pu`, `sd`, `item`, `n`, `nq`, `how`, `by` (the weapon or unit responsible, as written).

**mv: movement.**

Keys: `u`, `pu`, `sd`, `fr`, `to`, `via`, `mode`, `kind`, `dist`, `arr` (arrival time as written), `post` (posture on arrival).

**dem: demolition.**

Keys: `obj`, `pl`, `by`, `sd`, `eff`.

**air: an air attack on ground forces.**

Keys: `sd` (the attacker's side), `tgt`, `pl`, `ac` (number of aircraft), `typ`, `eff`, `lost` (attacking aircraft lost), `kill` (casualties caused).

**ord: an order or plan.**

Keys: `by`, `to`, `act`, `pl`, `via`, `until` (the time limit as written).

**oob: organisation.**

Keys: `u`, `sd`, `par` (the other unit), `rel`.
- `u` part_of `par`: u is in par.
- `composed_of`: u consists of par.
- `amalgamated`: u merged with par.

**cmd: commander change.**

Keys: `u`, `sd`, `who`, `ev`.

**x: other.**

Keys: `kind`, `u`, `sd`, `pl`, `txt`.

## Closed lists (use only these values)

- **post**: defend outpost delay rearguard reserve rest harbour move withdraw attack counterattack pursue ambush garrison cover
- **rel** (spatial: pos, eng): at near astride toward between north_of south_of east_of west_of ahead_of behind along in_area
- **rel** (oob): part_of composed_of under_command attached support reinforced_by detached amalgamated formed passed_through same_as
  - `same_as` (v0.1): `u` is another name for `par`, e.g. "the Ichikawa Detachment, the 3rd Battalion of the 11th Infantry Regiment".
- **out**: held checked halted withdrew broke_contact overrun dispersed surrounded surrendered att_withdrew att_ambushed unclear
- **tac**: tank inf_follow env infil frontal night mine roadblock demo demo_fail ambush surprise air arty mortar at counterattack river seaborne bicycle close comms_fail pursuit
  - `env` means envelopment or a flank attack.
  - `infil` means infiltration.
  - `at` means anti-tank weapons.
- **cat**: killed wounded missing captured killed_or_captured casualties dead_or_ineffective drowned destroyed dispersed survivors unwounded
- **nq**: exact approx at_least at_most many few some most all several_hundred
- **of**: men percent companies
- **item**: tank armoured_car carrier vehicle gun_field gun_at gun_aa howitzer mortar mmg weapon aircraft boat stores
- **how**: destroyed disabled damaged knocked_out captured abandoned lost overrun destroyed_own
- **mode**: foot mt rail sea boat bicycle swim tank. Set it only if the text says it ("in lorries" = mt).
- **kind** (mv): advance withdraw redeploy reinforce landing pursue counterattack
- **obj** (dem): bridge railway_bridge road culvert airfield stores petrol installation ferry
- **eff** (dem): blown failed partial prepared intact repaired captured_intact
- **eff** (air): casualties damage morale delay destroyed none_stated
- **act** (ord): hold deny delay withdraw move attack counterattack pursue follow demolish block ambush form rest occupy relieve repair support
  - v0.1 additions: `occupy` (seize a place), `relieve` (overtake and replace another unit), `repair` (bridges, roads, airfields), `support` (assist or cooperate with another unit's action).
- **ev** (cmd): assumed relieved killed wounded captured

## Examples (from the gold set)

The opening of the Japanese tank attack at Slim River (Kirby, five sentences). The record is:
```
{"r":"eng","src":"kirby1","s":[4792,4793,4794,4795,4796],"id":"k2","d":"1942-01-07","t":"about 3.30 a.m.","att":["a column of tanks, with infantry in lorries"],"def":["the Hyderabads"],"pl":"the trunk road","out":"overrun","tac":["tank","inf_follow","night","arty","roadblock"],"b":"stated","c":"h"}
```

Three tanks destroyed in the next fight, `k3`:
```
{"r":"eq","src":"kirby1","s":[4798],"e":"k3","d":"1942-01-07","u":"the on-rushing column","sd":"J","item":"tank","n":3,"how":"destroyed","b":"stated","c":"h"}
```

"leaving some sixty dead":
```
{"r":"loss","src":"kirby1","s":[4785,4786],"e":"k1","d":"1942-01-05","u":"enemy infantry","sd":"J","cat":"killed","n":60,"nq":"approx","b":"approx","c":"h"}
```

A sub-unit's movement. The parent unit is named in an earlier sentence, so that sentence (4830) is cited too:
```
{"r":"mv","src":"kirby1","s":[4824,4825,4830],"d":"1942-01-07","t":"about 9 a.m.","u":"their right forward company","pu":"the Highlanders","sd":"C","fr":"the Trolak bridge","to":"the Slim River Bridge","mode":"foot","kind":"withdraw","b":"stated","c":"h"}
```

A strength stated as a split (do not sum):
```
{"r":"ud","src":"kirby1","s":[4894,4895],"d":"1942-01-08","u":"4/19th Hyderabad","sd":"C","off":3,"ors":110,"nq":"approx","b":"stated","c":"h"}
```

A garbled number:
```
{"r":"ud","src":"kirby1","s":[4894,4896],"d":"1942-01-08","u":"5/14th Punjab","sd":"C","ors":129,"raw":"é officers and 129 men","nq":"approx","ocr":1,"b":"stated","c":"m"}
```

A unit name garbled by OCR (copy it as printed):
```
{"r":"ud","src":"kirby1","s":[4894,4896],"d":"1942-01-08","u":"2/tst Gurkha Rifles","sd":"C","raw":"Ri","ocr":1,"b":"stated","c":"l","note":"figure illegible in OCR"}
```

A failed demolition:
```
{"r":"dem","src":"kirby1","s":[4822],"d":"1942-01-07","obj":"bridge","pl":"Trolak","eff":"failed","b":"stated","c":"h"}
```

An order:
```
{"r":"ord","src":"kirby1","s":[4716],"by":"Percival","to":"Heath","act":"deny","pl":"the airfields at Kuala Lumpur and Port Swettenham","until":"at least the 14th January","b":"stated","c":"h"}
```

Something the schema does not cover:
```
{"r":"x","src":"kirby1","s":[4743,4744],"kind":"naval","sd":"C","u":"the Perak Flotilla","txt":"reduced to two motor launches; inshore patrols only by night; powerless to interfere","b":"stated","c":"h"}
```

## Checklist before you answer

- Did you cover every sentence that states a strength, a loss, a time, a move, a demolition or an order?
- Is every record's actor or place findable in its cited sentences? If not, add the antecedent sentence.
- Are there no sums, no corrected spellings, and no values outside the closed lists?

## Changes in v0.1: Japanese monographs (JM-54, JM-107)

The source ids are `jm54` and `jm107`. The text is the corrected English transcription, one file per page image. `seg.py jm` numbers the sentences across the whole volume, after dropping duplicate scans. The pointer is `page` (the image number, e.g. "084") and `line` (the line in that page file). `pp` holds the typed or handwritten page number where the page header gives one.

1. **Transcriber markers.** The text contains `[illeg]`, `[sic]`, `[sic?]`, `[?]`, `(TN-?)`, `[hw: ...]` (a handwritten addition) and `[struck: ...]` (struck-through typing).
   - Copy a name as printed, but leave out a marker that follows it: "RANSU (TN-?)" becomes `"to":"RANSU"`.
   - Set `ocr:1` when the name or number carries `[sic?]`, `[?]`, `(TN-?)` or `[illeg]`. A plain `[sic]` means the transcriber confirmed the typing; mention it in `note` if it matters.
   - Never use the text of a `[struck: ...]` marker as a value.
2. **Sides.** "our", "our forces", "the Army", "the detachment" are `sd:"J"`; "the enemy" is `sd:"C"`.
3. **Basis.**
   - The Japanese side's own moves, orders, times and losses: `stated`.
   - Results claimed against the enemy ("annihilated", "defeated", "crushed", "captured many war prizes", enemy casualty totals): `claimed`.
   - Identifications or appreciations of the enemy ("estimated after the battle", "it was believed"): `estimated`.
   - Do the same for Commonwealth sources writing about the Japanese, as in v0.
4. **Clock times.** Copy them as written ("1330", "11:15", "1200 hour of the 13th"). Do not convert them. Which clock JM-54 uses (Tokyo time or local Malayan time) is not settled; see `docs/design/2026-12-18-jm54-reconciliation.md`.
5. **Tabulated lists.** The JM sometimes gives a list such as "KUALA KUBU BALU on the 9th 11:15 RASA On the 9th 1400 ...". Write one record per item, cite the sentence that introduces the list together with the list sentence, and set `c:"m"` if the pairing of place and time depends on the layout.
6. **Repairs.** Japanese bridge and road repairs are `dem` records with `eff:"repaired"`. `by` is the repairing unit and `sd` is its side. `pl` may be `""` when no place is given ("repaired destroyed bridges"). A count, a time or a rate goes in `note`.
7. **Map and chart sheets.** Chunk text marks caption lines `(map)`. Do not extract from a caption. Do extract from chart data, such as the strength chart on JM-54 p. 034.
8. **Order paragraphs.** A numbered order ("1. The Army will ...", "2. The KONOYE Division will ...") gives one `ord` record per numbered item. Cite the sentence that gives the date and place of issue ("issued the following orders at IPOH on 10 January") as well as the item itself.
