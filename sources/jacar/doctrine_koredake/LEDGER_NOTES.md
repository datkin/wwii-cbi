# LEDGER_NOTES: doctrine_koredake (「これだけ讀めば戰は勝てる」, IGHQ Army Dept, late 1941)

Proposals for `docs/design/rule-ledger.md` (all status **hypothesis**) and `docs/design/logistics-evidence.md`, from the
whole pamphlet (frames 0288-0371, pamphlet pp. 1-70). This is **pre-war doctrine and indoctrination**, written
before contact: it records what the Japanese soldier was *told to expect*, not what happened. Use it for Japanese
expectations, AI behaviour and the doctrinal prior, never as combat evidence. Sections
from 'Chapters V-XVIII' onward were added by the second chunk (frames 0333-0371).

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
  petrol is a drop of blood': petrol evaporates in the heat, so do not over-open the high-speed jet and stop engines at every
  halt (jacar:C14110550500@0352).
- **Lift and vehicles:** captured enemy vehicles are to be used, and are often broken by men who do not know them
  (jacar:C14110549500@0315); chapter VI.5: on marches of half a day or more set bicycle
  and motor tyre pressure ~10% below standard, carry cooling water (jacar:C14110549900@0338-0339); bicycles are expected
  equipment, and patrols are to use them (jacar:C14110550100@0342).
- **Losses:** 'in tropical campaigns far more fall to disease than to bullets' (jacar:C14110549500@0316-0317); non-battle
  wastage is the planners' main expected loss.

## Chapters V-XVIII (second chunk, frames 0333-0371)

### R-TIME-1 (daily turn, day + night phases)
Add to Evidence: "IGHQ pamphlet: march from night into morning in the cool and rest in the midday heat, but continuous night
marching weakens men through lack of sleep (jacar:C14110549900@0336); halts of 20-30 min every 30-40 min plus a 2-3 h midday
halt (jacar:C14110549900@0338); horses to rest by day and move by night (jacar:C14110550900@0363)." Suggests a J fatigue cost
for consecutive night moves and a daytime march-rate penalty (about 50-60% of clock time moving, before the midday halt).

### New R-NIGHT-1 (J night penetration; C night aversion) — hypothesis
Text: "Japanese doctrine prefers night, squall and mist for attack and infiltration; small parties penetrate deep at night."
Evidence: "IGHQ pamphlet: 'small numbers of brave men use the night to penetrate deep among the enemy'
(jacar:C14110549800@0334); 'squalls, mist and night are our allies; Westerners hate fighting in rain, mist and darkness and think
of night as for dancing' (jacar:C14110550100@0343-0344)." Pre-war belief; calibrate against the jitra/slim night actions, not
this text. Could link to R-WX-1 (squall) and R-FOG-1.

### R-WEAR-1 (C cohesion/fatigue; J supply strain)
Add to Evidence: "IGHQ pamphlet: tropical war is 'a war against disease' — malaria, heatstroke, beriberi, snakes first
(jacar:C14110550700@0358); malaria said to decide success in tropical operations (jacar:C14110550800@0359); heatstroke
caused chiefly by lack of sleep and hunger (jacar:C14110549900@0336; C14110550800@0360-0361)." Proposal: J non-battle wastage
rises with consecutive night marches and short rations, not only with days elapsed. Note the pamphlet's own entomology:
Anopheles almost absent from mountain jungle and active dusk-midnight, common by clear streams and brackish coast
(jacar:C14110550800@0359-0360), so a malaria rate keyed to coastal/estate terrain rather than jungle has period support.

### R-LIFT-1 (road lift) / R-SUP-1 (supply)
Add to Evidence: "IGHQ pamphlet: seize enemy motor vehicles as fast as possible and fight with enemy petrol and rations where
asphalt roads are dense (jacar:C14110549800@0334); 'a vehicle can go wherever a man can', widen narrow roads, 40-50 men haul a
vehicle up a bank (jacar:C14110550500@0351)." Supports a J capture bonus to lift/supply on taking C dumps and vehicle parks
(with R-CAP-1 proposed earlier). Water planning standard 10 l/man/day and 60 l/horse/day (jacar:C14110549800@0335).

### R-CBT-1 / new R-HEAT-1 (fighting in heat) — hypothesis, low priority
Evidence: "IGHQ pamphlet: attack with the sun behind you; bullets carry further in hot air and targets look nearer; guns
overheat, so limit rate and duration of fire (jacar:C14110550200@0344-0345)." Probably below game resolution; record only.

### R-CUT-1 (cut-off) — pursuit and water
Add to Evidence: "IGHQ pamphlet: to finish off a retreating enemy, get ahead of him and seize the water sources
(jacar:C14110550200@0345)." Doctrinal support for the roadblock-behind-the-column mechanic.

### R-MAP-1 (terrain) — movement classes
Add to Evidence: "IGHQ pamphlet, ch. XVII: tropical bamboo clumps mostly impassable, go through gaps; jungle 'extremely
difficult', needs special working parties, but must often be broken through precisely because Westerners are unsuited to it;
cane fields need direction-keeping (patrols, tree-top observers, compass) and offer local envelopment; paddy and swamp crossed
with mud-shoes and staffs, heavy weapons on sledges or over mats of cane trash/straw, field and mountain guns manhandled across
light swamp with tracks on the wheels (jacar:C14110550900@0366; C14110551000@0367-0368)." Supports the off-road zone classes
(jungle/rubber/padi/swamp in punch-list item 4): J infantry can cross jungle and paddy off-road at a cost and guns only light
swamp; C defenders can use cane and bamboo as obstacles (cane broken at 40-80 cm and wired).

### Defence doctrine (AI note, no rule id)
"Small forces holding a wide area: obstacles, win over natives, use cliffs/jungle/swamp, deny water, make the enemy attack from
long range under the sun (jacar:C14110550200@0345-0346)." Relevant to a J defensive AI (e.g. after Singapore, out of scope).

### For docs/design/logistics-evidence.md (additions)
- **Tonnages and daily consumption:** water at least 10 l/man/day and 60 l/horse/day (jacar:C14110549800@0335); horses fed
  anything available, salt regularly (jacar:C14110550900@0363).
- **Lift and vehicles:** tyres -10% pressure in heat; engines overheat and need carried cooling water; petrol evaporates
  (jacar:C14110549900@0338-0339; C14110550500@0352-0354). Water buffalo as pack animals: load on hindquarters, wet hourly, 2 h
  rumination after feeding (jacar:C14110550900@0365).
- **Losses:** horses lost to heatstroke, laminitis after long rail/sea transport, and trypanosomiasis
  (jacar:C14110550800@0362; C14110550900@0363-0365).
- **Fuel:** captured enemy petrol and vehicles are planned for (jacar:C14110549800@0334).

## Coverage
All of the pamphlet's operational chapters are now covered; nothing remains for continuation.
