# 2026-12-19 — Campaign framing (design round 0)

Status: first framing, before any measurement. Everything below is a hypothesis to be confirmed, changed or cut by
the data (see the rule ledger, `docs/design/rule-ledger.md`). Process: the combat-modelling-game-process skill
(survey → extract → map → measures → combat model → simulator/AIs → calibration).

## Data readiness (as of this round)

Ready for design and for pace-level calibration:
- daily positions and derived fronts per axis (reference path), with provenance classes (stated, inferred from orders,
  modelled, inferred_enemy, secondary_ja);
- OOB with dated parentage; strengths for about half the units (stated or establishment);
- landings; extracted engagement (`eng`), loss and strength records.

Not yet ready for combat calibration:
- Japanese per-engagement strength and odds (Japanese side averages ~7 stated units/day);
- supply levels (almost nothing extracted);
- a table of discrete actions to fit against → building `analysis/stands/` (defensive stands) now.

## What characterises the campaign

**Terrain makes it a campaign of road axes, not fronts.** One west-coast trunk road and railway, a thin east-coast
road, the Main Range between. Off the roads: rubber, jungle, swamp — passable on foot slowly, not by motor transport.
Rivers cross the axis (Perak, Slim, Muar, Johore Strait). The west coast is an open flank for small-boat landings.
The basic event is a brigade astride a road at a defile, hit frontally while being worked round — not a line battle.

**Japanese: tempo, and a light, practised force.**
- About 3 divisions against roughly twice their numbers overall, but locally concentrated.
- 5th and 18th Divisions combat-experienced in China; the Guards green.
- Tanks against an enemy with almost none, few AT guns and no anti-tank doctrine (Slim River the extreme).
- Bicycle infantry; engineers rebuilding bridges in hours, so demolitions bought less time than planned.
- Standing habit of envelopment: on foot through jungle/rubber, or by sea in small boats down the west coast.
- Air superiority after the first week.
- Weaknesses: a long supply line, reliance on captured stocks, artillery ammunition short by the island assault
  (Yamashita's surrender demand partly a bluff), no depth to absorb a real setback.

**Commonwealth: numbers without cohesion.**
- Road-bound (motor transport), hence vulnerable to being cut off.
- Indian battalions diluted by expansion and often green; Australians fresh but few; British 18th Division late and
  committed piecemeal.
- Dispositions bent by defending airfields sited without army consultation: scattered and exposed.
- Command friction (Percival, Heath, Bennett).
- 11th Indian Division ground down by repeated night withdrawals and daytime stands.
- Most losses before the surrender came from being cut off, not from losing firefights → the loss mechanism should
  centre on cut-off.

**Both sides race a clock.** Commonwealth: hold the Japanese away from the naval base until reinforcement convoys
(18th Division, Hurricanes) arrive and build up. Japanese: Singapore within ~100 days, before reinforcements matter.
History took 70 days — the anchor for the victory clock (history = a draw).

## Decision spaces

Commonwealth:
1. Operation Matador: pre-empt into Thailand (Singora, The Ledge) or not; uncertain warning, neutrality cost; going
   late may be worse than never going.
2. Stand or trade space, at every position: forward stands keep airfields and dumps but risk being cut off; falling
   back to strong positions (Kampar, Slim River) saves the force but loses airfields and worsens the air situation.
   The central, recurring dilemma.
3. Force split: east coast (Kelantan, Kuantan) vs trunk road; depth of the reserve (Australians held in Johore).
4. Demolition timing: too early strands the rearguard, too late gifts the bridge; set against Japanese repair speed.
5. Coastal flank: guard against small-boat landings, or concentrate on the road.
6. Reinforcements: feed into Johore on arrival or hold for the island; fight a Johore line or go straight back.
7. Island: beach defence or depth reserves; which shore to expect.

Japanese:
1. Landing plan: split between Singora, Patani and Kota Bharu (the riskiest).
2. Tempo vs consolidation: push tanks through at night (Slim River) or wait for infantry and artillery; pushing
   strains supply and risks a counterattack on an over-extended column.
3. Envelopment: jungle infiltration (slow, light) and coastal landings (boat-limited, exposed) — the cut-off generator.
4. Allocation: Guards to the west coast (Muar) or the trunk road; where and when 18th Division lands.
5. Airfields as objectives: each capture moves Japanese air forward.
6. Island assault: where, when, how much ammunition first; feints (Ubin).

## Proposed decomposition (hypotheses)

| Element | Proposal | Why | To be settled by |
|---|---|---|---|
| Map | Road/rail network (nodes: towns, bridges, positions) + off-road terrain zones + coastal sea zones; probably not hexes | Ground funnelled the campaign; hexes invite broad-front play that didn't happen | Reference path on a network vs a hex grid; stands table |
| Time | Daily turns with day and night phases (~70 turns) | Night withdrawals, night tank thrusts, daytime air | Pace data: does a 2-day turn lose too much? |
| Combat | Resolved at a position as *how long it holds and how it ends*: holds / withdrew in order / broken / cut off | Matches the unit of observation in the sources | `analysis/stands/` |
| Inputs | Local odds, J tanks vs C AT, preparation, cohesion, flank threat | Each to be admitted only if it improves held-out fit | Stands table |
| Cut-off | Own mechanic: a J blocking force behind a road-bound unit forces fight-through or abandon heavy equipment | Main source of C losses | Stands table (cut_off_men, losses) |
| Bridges | Demolition vs repair race at river crossings | Demolitions bought less time than planned | Demolition/repair times in sources |
| Air | Air-superiority track driven by airfields held; slows C daytime movement, supports J attacks | Airfields shaped dispositions; air mattered to tempo | Maltby despatch extraction |
| Wear | C cohesion/fatigue; J supply strain | Each side's way of wearing down | Strength/loss timelines |
| Clock | Reinforcement schedule + victory ladder (history = draw) | Both sides' time pressure | Convoy dates; 70-day anchor |
| Fog | Asymmetric: J envelopments hidden until contact | C intelligence was poor | Design choice |

## First calibration targets available

- Japanese advance per day per axis, and its spread (steady periods vs bursts such as Slim River).
- Duration of each Commonwealth stand and how it ended.
- Frequency and outcome of envelopments.
- Commonwealth losses by cause (cut off vs fighting).
- Totals: ~70 days to surrender; Japanese casualties ~9,800 (Kirby).

## Next

- `analysis/stands/stands.csv` + `STANDS.md` (in progress).
- Rule ledger started: `docs/design/rule-ledger.md`.
- Then: define the core measures once (pace, stand duration, odds at contact, cut-off rate) in code and compute them
  for history; decide the map representation with a quick reference-path test.

## Addendum, same day: first look at the stands table

`analysis/stands/` (49 stands after the JACAR pass, v0.1; 48 in v0; 8 Dec – 15 Feb; STANDS.md has method and caveats).
Small sample, so hypotheses only:
- Outcomes: held 3, withdrew 31 (forced 15, front intact but flank threatened 6, planned 10), broken 7, cut off 5,
  surrendered 3 (v0: 2; the new stand is the Paya Lebar perimeter at the capitulation). Proposed: an `end_cause` column so "withdrew" stops hiding three different things.
- Duration: median 30 h (IQR 12–52 h, v0 12–50 h; max 174 h). A position typically lasts about one to two daily turns.
- Tanks: decisive where no anti-tank guns were in action; stopped wherever they were. AT cover looks binary, but it is "sited,
  manned, obstacles intact" that matters (JACAR: Asun, Jitra, Slim River, Bakri); merely recording AT guns does not separate outcomes.
- Night: 6 of 7 positions that broke did so at night.
- Cut-off: always via a road block, captured bridge or tanks behind the position.
- Odds can't be computed yet: attacker strength in 21 of 49 rows (v0: 16 of 48, counting either bound). Japanese strength per stand
  is still the main gap; the JACAR loss tables give primary J losses for Kota Bharu, Jitra and Bakri-Parit Sulong.
