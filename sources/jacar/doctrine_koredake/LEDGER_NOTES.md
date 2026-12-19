# LEDGER_NOTES: doctrine_koredake (「これだけ讀めば戰は勝てる」, IGHQ Army Dept, late 1941)

Proposals for `docs/design/rule-ledger.md` (all status **hypothesis**) and `docs/design/logistics-evidence.md`, from the
part transcribed so far (frames 0288-0332, pamphlet pp. 1-31). This is **pre-war doctrine and indoctrination**, written
before contact: it records what the Japanese soldier was *told to expect*, not what happened. Use it for Japanese
expectations, AI behaviour and the doctrinal prior, never as combat evidence. Chapters IX (combat: squall, mist, night;
pursuit; defence), XII (motor transport), XIV-XV (water, rations, malaria, heatstroke) and XVII (jungle, cane, paddy,
swamp) are on frames 0343-0368 and are **not yet transcribed**; the next agent should extend these notes from them.

## R-TIME-1 (daily turn, day + night phases)

Add to Evidence: "IGHQ troop pamphlet *Kore dake yomeba ikusa wa kateru* (issued on embarkation, Nov-Dec 1941) tells every
soldier that, because the British-led armies have white officers over native rank and file with 'absolutely zero'
cohesion, **night attack is what they fear most** (jacar:C14110549500@0316); its combat chapter is headed 'Squalls, mist and
night are our allies' (contents, jacar:C14110549300@0297). Japanese night action was taught doctrine from the start, not an
improvisation: supports a J night-phase attack option with a C morale penalty at night."

## New R-DOC-1 (Japanese doctrinal prior: road-bound enemy, envelop through jungle and paddy)

Proposed row: "J AI default against a prepared C position: frontal pressure on the road plus an envelopment through
jungle/rubber/paddy; C prepared fire is avoided, not fought through." Status hypothesis. Evidence: "IGHQ pamphlet: the enemy
will hold positions at key points or fortresses; crush him at the beaches, march without rest or advance by motor vehicle;
'to avoid the firepower the enemy has prepared and take him by surprise, we will often have to break through jungle and wade
across paddy fields and swamps' (jacar:C14110549600@0318)." Links R-CUT-1, R-FOG-1.

## R-WEAR-1 (C cohesion/fatigue; J supply strain)

Add to Evidence: "Japanese pre-war estimate of the enemy: 'weaker than Chinese troops', a hastily raised army round a small
white core with forcibly conscripted natives; more aircraft, tanks, vehicles and guns than the Chinese army but many
obsolete and in the hands of poor soldiers (jacar:C14110549500@0316, C14110549600@0318). This is the Japanese *expectation*;
calibrate C cohesion from the stands, not from this." Possible use: a J 'contempt' modifier to AI risk-taking (J AI accepts
attacks at worse odds than a neutral AI would).

## R-SUP-1 / R-LIFT-1 (supply after a landing)

Add to Evidence: "IGHQ pamphlet: 'one feature of the landing battle is that after landing no supply comes from the rear for
four or five days, in some cases a week or ten days'; men carry as much ammunition, food and water as mobility allows
(jacar:C14110549700@0328). Supports a self-sufficiency window of 4-5 days (planning figure, up to 7-10) for J units after a
landing before the supply net reaches them."

## R-BRG-1 (demolition vs repair) and new R-CAP-1 (capture of installations and stocks)

Add to R-BRG-1 Evidence: "IGHQ pamphlet anticipates enemy demolition 'by bombing and dynamite' and orders installations (oil
wells, factories, ports, railways, communications) to be seized before they are wrecked, noting that once wrecked they are
not easily restored (jacar:C14110549500@0315). Also notes squalls 'wreck roads and wash away bridges' (jacar:C14110549400@0306)."
Proposed R-CAP-1 (hypothesis): "J units that overrun C depots, vehicles or installations before demolition gain usable
stocks ('Churchill supplies'); J doctrine forbids burning captures and orders their use." Evidence: same page; to be
quantified from the combat reports (results.csv captures in other items).

## New R-WX-1 (weather: afternoon/night squalls)

Proposed row (hypothesis): "Heavy afternoon/night rain on a share of turns: slows road movement and bridge work, may damage
bridges/roads, degrades C optics/radio; favours J infiltration." Evidence: "IGHQ pamphlet: SW monsoon May-Sep, NE monsoon
Nov-Mar; thunder and torrential 'squalls' from afternoon into night that 'wreck roads, wash away bridges and hinder the
movement of troops'; humidity rusts weapons, dampens powder, fogs optics and quickly discharges batteries
(jacar:C14110549400@0305-0306); 'squalls, mist and night are our allies' (contents, C14110549300@0297)."

## R-MAP-1 (terrain)

Add to Evidence: "IGHQ pamphlet: Java and Singapore have motor roads in all directions, but much land is undeveloped with
dense forest and swamp impassable to men and horses (jacar:C14110549400@0306)."

## For docs/design/logistics-evidence.md

- **Dumps, echelons and reserves:** after a landing, no resupply for 4-5 days, sometimes 7-10 days; soldiers carry extra
  ammunition and rations rolled in the shelter-half beyond the regulation load (jacar:C14110549700@0328-0329).
- **Distances and turnaround:** voyage from Taiwan 1,000-2,000+ nautical miles, a week to nearly ten days
  (jacar:C14110549500@0317). Water on transports is limited to small tanks and must be rationed (jacar:C14110549700@0325).
- **Fuel:** 'economise every round, every crust and every drop of petrol' (jacar:C14110549500@0315); chapter XII.3 'a drop of
  petrol is a drop of blood' (p.51, frame 0352, not yet transcribed).
- **Lift and vehicles:** captured enemy vehicles are to be used, and are often broken by men who do not know them
  (jacar:C14110549500@0315); chapter VI.5 'bicycle and motor tyres swell in the heat and engines overheat' (p.37, frame 0338, not
  yet transcribed); bicycles are therefore expected equipment.
- **Losses:** 'in tropical campaigns far more fall to disease than to bullets' (jacar:C14110549500@0316-0317); non-battle
  wastage is the planners' main expected loss.

## Not yet covered (for the continuation)

Chapter IX (night/squall combat, pursuit 'finishing off a fleeing enemy', defence), XII (motor transport), XIV (water
disinfection, rice spoilage), XV (malaria, heatstroke, beriberi), XVI (horses, buffalo), XVII (bamboo, jungle, cane, paddy,
swamp). These are the parts most useful to the ledger; extend R-TIME-1, R-WEAR-1, R-LIFT-1 and R-MAP-1 from them.
