# LEDGER_NOTES: intel_br_malaya_1941 (General Staff, British Malaya Intelligence Record, 20 Sep 1941)

Proposals for `docs/design/rule-ledger.md` and `docs/design/logistics-evidence.md`. All evidence here is the
**Japanese pre-war belief**, from agents and attachés, not the British record. Status: hypothesis throughout. Not checked
line by line against the existing ledger text (it is long); the coordinator should merge with the existing entries.

## 1. Demolitions and route denial (logistics-evidence: "Demolitions and route denial"; R-BRG-1)

- The General Staff expected prepared bridge and road demolitions on the frontier roads from the start and told the
  army to "study and prepare countermeasures against prepared bridge demolitions thoroughly"
  (jacar:C14110610400@0025, 第二 一 3). Demolition charges are reported on the frontier roads and railway
  (@0026) and in the Johore road net (jacar:C14110610700@0063: 道路破壞準備).
- Agents' detail for the Jitra axis (jacar:C14110610400@0027-0028, reports of 15, 21 and 23 Jul 1941): 17 charges
  placed at night around the 1st and 2nd pillboxes at the Sadao frontier with Indian sentries; 11 charges at the road
  fork north of Jitra; every concrete bridge on the Jitra roads with 4 charges each, all recently charged.
- Proposal: R-BRG-1 evidence (status unchanged): the British prepared demolitions on the frontier roads at least 4.5
  months before the invasion, and the Japanese knew it; this supports pre-placed (turn 0) demolition markers on the
  Kedah frontier roads for the C player and an "expected demolition" planning factor for the J AI, rather than
  demolitions only when the C player spends a turn.

## 2. Fieldworks quality (R-CBT-2 and fortification rules; new id proposed R-FORT-1 if none exists)

- Concrete pillboxes "generally with walls at most about 35 cm thick, many dead angles and often no thought for mutual
  flanking fire" (jacar:C14110610400@0025). Wire plentiful but never at the water's edge, so it cannot hinder boats and
  only affects the fight after landing; some wire is placed for show along roads (same page).
- Sandbag emplacements behind wire SW of Tanah Merah (Kedah), concrete pillboxes at two points (jacar:C14110610400@0028).
- Proposal (R-FORT-1, hypothesis): a pre-war C "pillbox line" should give a smaller defence bonus than a dug,
  mutually-supporting position; and beach wire should not modify landing results (only the first land combat). Compare
  with the Kota Bharu beach fight (sources/jacar/kotabharu), where wire and pillboxes at the beach did cost the landing.

## 3. Terrain and seasons (terrain rules; R-TIME-1)

- Changlun-Sintok motor road: "many swamps and streams, much affected by the rains; in the dry season the swamp is
  knee-deep" (jacar:C14110610400@0027). Candidate evidence for a wet-season movement penalty off the trunk road in
  north Kedah.

## 4. Japanese belief state (new: R-INT-1, hypothesis) for the J AI / fog of war

- Initial J belief on C strength: regulars 60-70k (map numbers = regulars only), split NW 30k, NE 12k, centre 10k,
  Pahang coast 2k, Johore-Singapore 18k (jacar:C14110610700@0058-0063); volunteers 20k with "hardly any fighting
  value"; ~200 aircraft; AFVs: Bren carriers only "a hundred and some tens", ≥100 Indian Army AFVs; Indian units "can
  resist in frontal defence but are unsuited to mobile warfare and vulnerable to surprise from flank and rear"
  (jacar:C14110610300@0023). The General Staff weapon table lists no 25-pdr in service (@0021), though the Indian
  division table reports 25-pdr re-equipment (@0024).
- Proposal: if the game models J intelligence, seed the J AI's belief with these figures (an overestimate of C strength
  in the north and in Kelantan, an underestimate of artillery quality), and its doctrine bias toward envelopment
  (flank/rear) attacks against Indian units, which this text explicitly recommends.
