# Proposed changes from the Adm HQ AIF Malaya war diary (AWM52 1/5/19/7, 1/5/19/8)

**Status: APPLIED 2026-12-19** to `units/strength_manual.csv` (v0.21; no stand changed), `docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md`; see `analysis/stands/CHANGELOG_awm52_adminhq.md` for what was applied, applied differently or not applied.

Proposals only: `analysis/stands/stands.csv` and `units/*` have **not** been edited. Citations: `awm52-adminhq:dec-pNN` = 1/5/19/7
(4478793.PDF, Dec 1941); `awm52-adminhq:feb-pNN` = 1/5/19/8 (4478794.PDF, Feb 1942 - Feb 1943). PDF page numbers. Priority A/B/C as in
`../2-29Bn/STANDS_NOTES.md`. The December log is contemporary.

## Stands

No stand falls in this diary's period and area: it is a rear headquarters in December. **No stand changes proposed.**

## Outcome questions (not to apply)

- None.

## Unit ids

Not in `units/units.csv`: **C_ADMHQAIF** (Adm HQ AIF Malaya), **C_GBDAIF** (AIF General Base Depot), **C_42RESMT** (42 Res MT Coy, Malaya Comd),
**C_8DIVAMSP**, **C_2_2RESMT**, **C_4RESMT**, **C_2_3MAC**, **C_8SPS**, **C_9SPS**, **C_RLYOPDET** (AIF Railway Operating Det). Present: C_2_29AIF,
C_2_30AIF, C_2_26AIF, C_2_15FD, C_4ATKAUS, C_2_12FDCOY, C_27AUSBDE.

## Strength rows for `units/strength_manual.csv`

Ration strengths are approximate and include attached troops; use `basis` approx and `conf` l. They are useful as the AASC's feeding
figure, not as battalion strength.

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
C_2_29AIF,1941-12-10,awm52-adminhq:dec-p33,add,936,reported,approx,l,"Ration strength fed: 850 at Kluang (2 AASC Coy) + 86 rear coy at Segamat (8 Sup Pers Sec), as at 10 Dec; includes attached; field return 6 Dec was 878",2/29 Bn
C_2_30AIF,1941-12-10,awm52-adminhq:dec-p33,add,991,reported,approx,l,"Ration strength fed at Kluang as at 10 Dec, includes attached; Det 2/30 at Batu Pahat 1 offr 40 OR separately (dec-p32); field return 6 Dec was 853",2/30 Bn
C_2_15FD,1941-12-10,awm52-adminhq:dec-p33,add,647,reported,approx,l,"Ration strength fed: 270+212+85+40 at Kluang + 40 at Tampin (Det 1 offr 39 OR), as at 10 Dec",2/15 Fd Regt
```

## Rule-ledger evidence

**R-SUP-1 (new): supply echelons and dump holdings.**
- Area reserves 10-12 Dec: 8 Sup Pers Sec Segamat **c. 11 days' reserve** for c. 1,300 men in Segamat-Tampin-Malacca-Jasin, delivered by
  **2 x 30-cwt lorries and 2 insulated vans** (dec-p30). L of C camps: 7 days' reserve each, Malacca 14 days, plus 48 h hard rations when out
  (dec-p63). Kluang was supplied **by pack train** (dec-p30).
- Petrol: Segamat camp 50,000 gal + railway 88,000 gal (dec-p30); POL reserve 5,000 gal at Kubu Park, 200 gal emergency at Segamat, 100 gal per
  camp; small camps hold 300-700 gal in tins (dec-p31-32, p63). A brigade-camp draw of **200 gal per day** was proposed (dec-p13).
- Ammunition: a field battery detachment held 864 rds 25-pdr HE (216 boxes of 4) (dec-p31). 3rd-line ammunition: 500 tons crossed the
  Causeway 8 Dec (awm52-aasc:dec-p90); **156 tons** formed the permanent JB dump 16 Dec (dec-p15). Dumps need cover: tarpaulins leaked in the
  first storm (dec-p17).
- Rail as the main 3rd-line carrier: a 20-ton 25-pdr lift JB-Kluang took a day to arrange (5 x 10-ton wagons, train 1430-1830) (dec-p5-6);
  from 20 Dec about 290 wagons of evacuated stores reached JB and Senai in 5 days (dec-p20-24). Unloading capacity was labour-bound:
  96-160 coolies per shift, 100-man Mysore parties working 4 h shifts, 50-man AIF shifts round the clock (dec-p20-23).

**R-LIFT-1 (new).** Malaya Command MT: section of 42 Res MT Coy = **36 x 3-ton, 2 x 30-cwt, 1 car, 1 m/c, 60 Malay drivers** (dec-p23). Its OC
asked to stop the Senai runs because the drivers were inexperienced on bad roads (dec-p24): a driver-quality modifier for locally raised MT.
Units were told to draw supplies with their own 1st-line transport from 2 Dec (dec-p2) and to stop sending unit transport back for
reinforcements from 11 Dec (dec-p9). L of C camps impressed 2 civilian 30-cwt lorries each (dec-p62).

**R-AIR-2 (new): air interdiction of transport and rail.**
- Rail: all trains cancelled 8 Dec (dec-p4); Segamat bombed 26 Dec, train movements delayed and unloading resumed after **6 h** (dec-p25);
  a reported aerial torpedo on the line near Bukit Timah disorganised arrivals (dec-p28); nightly raids by c. 9 bombers interrupted railway
  work (dec-p29). Asiatic rail staff would not work in the fighting zone; AIF found 44 railwaymen (dec-p25, p29).
- Road: transport dispersed within 2-5 min of a warning (dec-p5); traffic to stop when aircraft overhead, side lights only at night
  (dec-p9). Daylight dispersal on RED was abandoned after two days because no aircraft came (dec-p7). Warning time from a local spotter
  5-10 min better than the formal system (dec-p5).

**R-WEAR-1 (existing; C side).** Capitulation supply: no Japanese rations 16-22 Feb; rations then from a point c. 8 mi away moved by hand
carts and rickshaws, vehicles manhandled to Changi gaol (feb-p6, p11); 70 tons of rations by lorry = 3 days for the force (feb-p14).
