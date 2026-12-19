# Proposals for `docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md`, from the 5th Division landing report

These are proposals only; neither file has been edited.

- **Citations:** `jacar:<ref>@<frame>`.
- **Times:** Malaya time, with Tokyo (as written) in brackets.
- **Reliability:**
  - h = the division's own contemporary record or orders.
  - m = planning tables, or figures with uncertain readings.

## Rule ledger

**New rule proposed: R-LAND-1, amphibious landing throughput (hypothesis)**
- **Rule:** an opposed or surf-affected landing puts the infantry ashore in hours, but the vehicles and heavy stores come ashore over days.
  Unloading capacity depends on the beach (surf, tide, pier) and drops sharply in the NE monsoon.
- **Evidence (Singora):**
  - **Plan:** landing at X 02:00, two lifts before dawn, all men and stores ashore by dawn X+1; "5D in a day and a half"
    (jacar:C14110568800@0099; jacar:C14110569000@0130; jacar:C14110569300@0215).
  - **Actual:**
    - Anchored 23:05 7 Dec (00:35). Boats away 02:10-02:35 (03:40-04:05). First regiment ashore 02:42 (04:12).
    - The landing ran about 1.5-2.5 h late, because the craft could not come alongside in 2 m waves (jacar:C14110568300@0059-0061).
    - Vehicles and cargo had to be shifted to the lagoon pier and were still landing at noon on 9 Dec (Order 185 set that as the target),
      i.e. **at least 8 h behind the X+1-dawn plan** (jacar:C14110568100@0017-0018; jacar:C14110568300@0069).
    - "Because of the weather the initial unloading rate fell short of expectations" (jacar:C14110568400@0074).
- **Evidence (Patani):** barges could beach only at high tide until a channel was dug. The second unloading finished 13:30 (15:00), about
  10.5 h after the landing (jacar:C14110568300@0067).
- **Proposed parameters:**
  - Infantry of a division ashore within ~4-6 h of the go signal.
  - Vehicles and heavy weapons ashore at **~50% of plan rate in NE-monsoon surf**, so a planned 1-day unload takes ~1.5-2 days.
  - A tidal, muddy river-mouth beach halves the rate again unless engineers improve it.
- **Switch:** monsoon / beach class.
- **Test:** Singora 8-9 Dec and Patani 8 Dec.

**R-LIFT-1 (add evidence)**
- Japanese first-flight vehicle scarcity:
  - 5D landed with only 300 of its vehicles in the main body and 91 on the Andō side. The rest (5D remainder 500 vehicles; 6 Tk Regt
    148) followed in the second flight (jacar:C14110568700@0083; jacar:C14110568700@0091; jacar:C14110568700@0095).
  - Requisitioning lorries at Singora "did not go as planned, which greatly affected operations" (jacar:C14110568100@0020).
  - Hat Yai yielded "many motor vehicles and railway rolling stock" (jacar:C14110568300@0065).
- Supports a rule that **J early mobility = organic first-flight vehicles + captured/requisitioned transport + rail**. The raiding columns
  moved by bicycle, on foot, by captured train and in Thai lorries (jacar:C14110568300@0062-0063).

**R-TIME-1 (add evidence)**
- Sunrise and sunset at Singora on 8 Dec were 06:47 and 18:32 Malaya (08:17 / 20:02 Tokyo) (jacar:C14110568100@0018).
- The waning moon helped the night landing.

**R-WEAR-1 (add evidence)**
- Troop decks reached 30-37.5 °C between Sanya and the landing; "all ranks became increasingly fatigued" (jacar:C14110568100@0017).
- 14 died of disease on the voyage (jacar:C14110569500@0228).

## Lift and vehicles (logistics-evidence)

**Ships, Singora main body (10 Nov table)**
- 10 transports of 7,134-9,258 GRT.
- Fitted capacity 273-749 men; actual loads 579-1,075 5D men per ship, and 841-1,715 men all told.
- **1.4-2.6 men per tsubo** (1 tsubo ≈ 3.3 m²).
- 20-60 landing craft per ship.
- Total 11,622 men, ~40 tanks, ~390[?] vehicles (jacar:C14110568700@0093-0095). Reliability m.

**Ships, Andō side**
- 6 transports of 6,872-9,301 GRT, 7,166 men, 231 vehicles, 10 light tanks.
- 2.2-3.1 men per tsubo; 30-60 craft per ship (jacar:C14110568700@0089-0091). Reliability m.

**Second flight**
- 5D remainder 1,070 men / 500 vehicles; 6 Tk Regt 148 vehicles; heavy artillery, AA and air units.
- About 20 + 17 ships at ~9 kt from Camranh Bay.
- Each round was to unload in 2-3 days (jacar:C14110568700@0083; jacar:C14110569000@0129-0130). Reliability m.

**Convoy speeds**
- First flight: 15 / 14 / 12 / 9 kt (max / normal / half / slow).
- Second flight: 9 / 7.5 / 6 kt (jacar:C14110569000@0137).
- Sanya to Singora took 4 Dec 05:50 (07:20) to anchoring 23:05 7 Dec (00:35 8 Dec), **about 89 h**. Two slow ships (Kansai, Asakasan
  Maru) had to sail a day early (jacar:C14110568300@0055-0056; jacar:C14110568500@0077). Reliability h.

**Ship fitting errors**
- Ryūjō Maru was rated at 1,000 tsubo but only ~300[?] was usable (jacar:C14110568500@0077). Reliability m.

**Air-unit lift**
- The Army CoS ordered ~100 lorries with drivers to lift 3rd Air Group units into Kedah once the Perak line was reached
  (jacar:C14110568300@0046-0047). Reliability m.

## Dumps, echelons and reserves

**Unloading order**
- Bicycles, vehicles, ammunition, fuel, rations, other cargo (jacar:C14110569300@0215).
- The 3rd lift took, with priority, **about one third of each unit's artillery ammunition, fuel and airfield-construction stores, the
  vehicles to move them, and about one week's rations for the raiding units** (jacar:C14110569300@0216). Reliability h.
- This supports a "raiding column carries 7 days" parameter.

**Dumps**
- Temporary dumps on the beach, then a main dump inland by the railway near Singora, dispersed against air attack.
- Units provided labour: about a company per infantry regiment.
- A force supply base and a vehicle and bicycle repair shop were set up at Singora (jacar:C14110568900@0119; jacar:C14110569300@0216-0222).
  Reliability h (plan).

**What the soldier carried**
- As much ammunition as possible.
- Rice for 3 days, hard biscuit for 2 days, 2 packed meals, 3 tins of meat, 5 days of condiments, sweets for 2 days and 100 cigarettes.
- Unit trains held a further 2 days of basic ration and the transport 1 day[?]. The field hospital held a diet for 500 serious cases for
  1 day (jacar:C14110568900@0118-0119). Reliability h.
- So a Japanese infantryman landed with **~5 days' food on his person + 2-3 days in the echelons**. Compare the Guards "lived on the country"
  note (logistics-evidence, Tonnages section).

**Medical**
- 4 Field Hospital opened a station at Singora airfield, handing over to 93 L of C Hospital.
- Half of the hospital followed the leading units (jacar:C14110568900@0120).

## Tonnages and daily consumption

- No tonnages or consumption rates are given.
- **Ammunition lost** (not expended) in the landing period: 4,800 rifle rounds, 3,300 MG rounds, 48 AT rounds, 2 HMGs and 5 rifles for
  the whole division (jacar:C14110569500@0227). This is mostly surf and Thai fighting. Reliability h.

## Losses

- 5th Division battle casualties against the Thais on 8 Dec were **33 killed and 45 wounded**, out of roughly 15,000 landed.
- 42i (Patani) lost 55, about 2% of the regiment. 41i lost 13 killed (jacar:C14110569500@0228). Reliability h.
- Useful as a floor for "landing against weak opposition" losses.

## Distances and turnaround

- Saeki force went from Singora to Hat Yai (~25-30 km) between 03:50 (05:20) and 12:20 (13:50), on bicycles and on foot, fighting two Thai
  delaying positions. Its head was 7 km beyond Hat Yai by 16:30 (18:00) (jacar:C14110568300@0062; jacar:C14110568300@0064-0065).
- That is **~35 km in ~12.5 h including delays**. Reliability h.
