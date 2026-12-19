# Proposed changes to `analysis/stands/stands.csv` from the 5th Division combat report, northern Malaya (JACAR C14110569700-C14110571000)

**Status: APPLIED 2026-12-19** to `analysis/stands/stands.csv` and `units/strength_manual.csv` (v0.26); see
`analysis/stands/CHANGELOG_jacar_div5_cr_north.md` for what was applied, what was declined and the items for the user. New stands S55
(Sadao, the S03a candidate) and S56 (Titi Karangan, the S07a candidate) were added; S03b, S06a and S07b were not. The text below is the proposal as written.

These are proposals only. stands.csv, `units/` and `docs/` have **not** been edited.

**Conventions**
- Citations are `jacar:<ref>@<frame>`.
- Times are Malayan local time, with the document's Tokyo time in brackets (Malaya = Tokyo − 1:30).
- Each item reads **field: current → proposed**, followed by the evidence.
- Priority:
  - **A** = a time or number fix backed by this report.
  - **B** = an added unit, figure or note, or an `alt_ja` entry.
  - **C** = a new stand candidate or a confirmation only.
- Japanese figures that conflict with the current values go to `alt_ja`. No `outcome` is changed.

**How this item relates to `sources/jacar/jitra/`.**
- The jitra item is the 25th Army's staff study of Saeki at Asun, Chichi-pachang and Jitra (11-12 Dec), and is already applied to S03/S04.
- This report is the **division's own** day-by-day account for 9-25 Dec. It agrees with the jitra item on Asun (the same spoils list, jacar:C14110570200@0288) and on the 13:40 counter-attack.
- It differs on the time of the II/41 attack (below).
- It adds the division-level orders, the Ando axis (S05, S08), Alor Star (S06) and Gurun (S07).
- **Its casualty table covers 9-25 Dec by unit and cannot be split by stand.** The per-action Japanese losses for S03/S04 stay with the jitra item's Table 2.

## S03, Changlun-Asun (C: confirmation)

- `outcome_note`: no change. This report confirms the J sequence:
  - Okabe (41i) attacked at 09:30 (11:00 T) and took Changlun at 10:30 (12:00 T). It was about 1 km south of Changlun by 12:30 (14:00 T) (jacar:C14110570200@0283-0284).
  - The bridge south of Changlun was blown and repaired by three engineer platoons by 17:00 (18:30 T). Saeki was then "sent driving again" (jacar:C14110570200@0286).
  - The Asun break took about 20 minutes (jacar:C14110570200@0287).
  - At Chichi-pachang "removed the demolition charges … before they could be fired" (jacar:C14110570200@0288). The attack went in at 18:10 (19:40 T), and the enemy withdrew at 18:50 (20:20 T) after setting fire to six ammunition lorries (jacar:C14110570200@0288-0289).
- `alt_ja`: add "**J (div report): Okabe attack on Changlun began 09:30 Malaya (11:00 T) vs Kirby 08:00** (jacar:C14110570200@0283)". Priority B.
- `demolition`: add "**bridge S of Changlun blown before ~10:30-12:30, repaired 17:00 Malaya by 3 engr platoons (~4.5-6.5 h); bridge 2 km W of Changlun (Kodiang road) blown, stopping a planned tank-infantry flank column**" (jacar:C14110570200@0285-0286). Priority B.

## S04, Jitra main position (A)

- `outcome_note`: "II/41 attack ~10:50 (Tokyo 12:20[?])" → "**II/41 attack 11:50 (Tokyo 13:20)**". The division report has 一三二〇, which reads clearly at 300 dpi (jacar:C14110570200@0295). The jitra item's 12:20 was marked [?] (it rests on a stacked stroke on jacar:C14110762400@1005 and on "1220/12頃" on its Map 1).
- `alt_ja`: add "II/41 attack: 13:20 T div report (jacar:C14110570200@0295) vs 12:20[?] T 25 Army study (jacar:C14110762400@1005)".
- `alt_ja`: add "**div report: enemy shelling slackened from 15:30 Malaya (17:00 T); sketch has the enemy withdrawing ~17:30 (~19:00[?] T); J front N of Jitra 18:30, S of Jitra 20:20 (21:50 T)**" (jacar:C14110570200@0295; jacar:C14110570200@0299; jacar:C14110570200@0301). The jitra study and *Senshi Sōsho* give the general withdrawal as 16:00 Malaya.
- `att_arty_note`: add "div report: Okabe's attached artillery opened soon after [04:30?] (06:00[?] T)" (jacar:C14110570200@0294). The reading is uncertain, so this is priority C.
- `def_units` / `def_men_basis`: add to notes "**J sketch: 'Indian mechanised division', British 3/10, Indian 7/10**" (jacar:C14110570200@0301). Priority B.
- `notes`: add "**J verdict: 'a position the enemy spent six months fortifying with a division … collapsed in only twenty hours under the attack of part of our division'**" (jacar:C14110570200@0300). Priority C.

## S05, Krohcol (Patani road short of the Ledge) (B)

- `att_men_lo`: 2600 → **~870**. Until the morning of the 12th the J attack was by the Ando **advanced battalion** alone; "the 2nd and 3rd battalions had not yet caught up because of bad roads" (11 Dec; jacar:C14110570200@0291). Keep `att_men_hi` 2600.
- `alt_ja`: add "**J: enemy ~1,000 with mortars and MGs in several lines north of Saoruda hill; first and second lines broken 11 Dec; main position broken 08:30 Malaya 12 Dec (10:00 T) with inf-tank-arty cooperation before the second column arrived**" (jacar:C14110570200@0291; jacar:C14110570200@0296; sketch jacar:C14110570200@0301 "1000/12 主陣地突破"). The current end is 12:00, so the J break is about 3.5 h earlier.
- `c_losses`: add "**J claim: 3 armoured cars destroyed, 1 AC + 3 lorries + many MGs/LMGs/rifles captured, ~100 enemy dead counted**" (jacar:C14110570200@0296). Priority B; the dead count is a J claim (conf m).
- `att_tanks`: add "J: tanks with the first column (inf-tank-arty)" (jacar:C14110570200@0296).

## S06, Alor Star / Sungei Kedah line (A)

- `att_units`: J_9BDE;J_41INF → **J_9BDE;J_11INF;J_41INF**. It was Kawamura with the **Ōmoto battalion of 11 Inf** that reached Alor Star (jacar:C14110570300@0320). Okabe (41i) was then at Kepala Batas airfield (jacar:C14110570200@0305).
- `start`: 1941-12-13T09:00 → **1941-12-13T08:40** (or keep it). The 11i motorcycle platoon (Lt Asai[?]) reached the road bridge at 08:40 (10:10[?] T) under fire from the south bank. The bridge "was blown with a roar" as the platoon commander went for the fuse (jacar:C14110570900@0468). Kawamura's main body arrived at 09:30 (11:00 T) (jacar:C14110570300@0320).
- `demolition`: add "**J: road bridge blown 'a moment before' the motorcycle platoon reached it ~08:40; railway bridge seized and held under fire into the night, then repaired for motor vehicles 07:30-10:00 14 Dec (09:00-11:30 T)**" (jacar:C14110570300@0320; jacar:C14110570300@0336). This agrees with Kirby's railway bridge that "did not fall".
- `def_men_lo/hi` (empty): **leave empty**. In `alt_ja` add "**J: about 1 coy with HMG/LMG at the bridge; POWs: ~2 brigades (4,800 men) near Alor Star**" (jacar:C14110570300@0320; jacar:C14110570300@0322).
- `j_losses`: add "**motorcycle platoon: Cpl Nakayama killed, Cpl Kaneko wounded[?]**" (jacar:C14110570900@0468), conf m. The platoon received an Army commander's citation.

## S07, Gurun (A)

- `start`: keep 1941-12-14T14:00. J: the **bicycle advanced party attacked enemy with guns at the crossroads NW of Gurun at 14:30 (16:00 T)** and lost a third of its strength. A second report quoted in the reasons for the Ando order calls it "almost annihilated" (jacar:C14110570300@0328; jacar:C14110570300@0330).
- `att_men_lo/hi`: no figure is given. Note "**Kawamura main body joined; 1st Echelon artillery attached to Kawamura for the Gurun fight (A-206)**" (jacar:C14110570300@0332-0335).
- `att_tanks`: 3 at first → add "**J: 15 Dec break-in by Okabe 'infantry and tanks fused as one'**" (jacar:C14110570300@0338).
- `alt_ja`: add "**J break-in to the Gurun position 09:30 Malaya 15 Dec (11:00 T; sketch 12:00 T = 10:30), piercing its centre along the road; enemy in front of the crossroads driven off 19:30 14 Dec (21:00 T)**" (jacar:C14110570300@0335; jacar:C14110570300@0338; jacar:C14110570300@0344). Kirby's night attack at 01:30 is not described as such in J. The J break-in fits the British withdrawal order on the morning of the 15th.
- `j_losses`: "'suffered considerably from artillery fire' (kirby1:3878)" → add "**J: bicycle advanced party lost 1/3; one Type 90 field-gun section destroyed with its gun, crew killed or wounded**" (jacar:C14110570300@0328; jacar:C14110570300@0336). Table 4 lists exactly one Type 90 field gun lost for 9-25 Dec (jacar:C14110571000@0475).
- `def_atk_guns` / `att_arty_note`: add "**J: enemy 'several field guns and several mortars each'; 'ten-odd guns' shelling**" (jacar:C14110570300@0329; jacar:C14110570300@0338).
- `demolition`: (empty) → "**bridge over a stream ~2 km S of Gurun blown; bridge 4 km S of Gurun repaired by Kawamura 15/16 Dec**" (jacar:C14110570300@0342; jacar:C14110570300@0346). Priority B.

## S08, Grik road: Sumpitan - Lenggong - Kota Tampan (B)

- `att_units`: keep J_42INF. Add a note: "**Hanawa bn (II/42) led; Maruya bn (I/42) made the flank move; III/42 (Kobayashi[?]) was detached towards Kuala Ketil 16-17 Dec and rejoined late**" (jacar:C14110570400@0363; jacar:C14110570400@0395; jacar:C14110570500@0411-0412; jacar:C14110570800@0462). `att_men_lo` 2600 → **~1,730** (two battalions in contact).
- `demolition`: (causeway only) → add "**J: 25 destroyed bridges N of Grik (17 Dec); bridge ~20 km S of Grik heavily demolished (18 Dec); Ando advanced repairing bridges throughout**" (jacar:C14110570400@0363; jacar:C14110570400@0375).
- `outcome_note`: add the J sequence:
  - Hanawa attacked the position ~6 km NE of Lenggong from about 10:30 on 19 Dec (noon T), with a night attack planned for 23:30 (01:00 T) (jacar:C14110570400@0395).
  - On 20 Dec the Maruya bn went "round through the rubber to the enemy rear" and caught the enemy at the north end of the lake (jacar:C14110570500@0412).
  - On 22 Dec Kota Tampan was cleared, and the J were attacking near Sauk by 15:30 (17:00 T) (jacar:C14110570500@0428).
- `alt_ja`: add "**J: enemy ~1,000 infantry with ~30 tanks[?]/armoured cars; J flank move was overland through rubber, not by raft**" (jacar:C14110570500@0412). Kirby's rafts down the Perak are not mentioned by J.
- `c_losses`: add "**J claim: 110 enemy dead counted, 1 armoured car + 18 cars/lorries + many weapons captured (Lenggong, 20 Dec)**" (jacar:C14110570500@0412), conf m.
- `notes`: add "POW (22 Dec): the Chenderoh dam was rigged for demolition to flood the Perak below Kuala Kangsar; Ando planned a raid to prevent it" (jacar:C14110570500@0428). Priority C.

## S09, S10, S11 (outside this report; C)

The report ends on 25 Dec, so it has no direct evidence for these stands. Context only:
- **S09:** the Army's notice of 23 Dec gives the **Guards Division** the Kuala Kangsar crossing and the mopping-up near Ipoh (jacar:C14110570500@0436). This supports a Guards attacker at Chemor. Masaki Det. (= Guards 4i per this report) reverted to the Guards on 25 Dec (jacar:C14110570600@0456).
- **S11:** J air estimate on 25 Dec of the enemy moving to Kampar: "40-50 lorries, 10-15 towed guns, 30-40 cars; S-bound trains frequent" (jacar:C14110570600@0458). It could go in S11 `notes` as the J picture of the reinforcement.
- **S10/S11:** 5th Division losses to 25 Dec were 205 dead, 374 wounded (jacar:C14110571000@0471). This gives a ~4% battle-loss state before Kampar.

## New stand candidates (C)

| id (proposed) | place / date | defender (J est.) | attacker | times (Malaya) | outcome | evidence |
|---|---|---|---|---|---|---|
| S03a | Sadao, Thailand, night 8/9 Dec | ~200 British-Indian, 5 light ACs | J_SAEKI (5 Recon, light AC coy leading) | contact 21:30 8 Dec; Sadao taken by early 9 Dec | broken/withdrew; 1 light AC captured; first bridge demolition 3 km S | jacar:C14110570200@0261-0262; sketch @0277 |
| S03b | frontier and blown bridge S of it, 10 Dec | ~200 at a 150 m road cut; ~300 with ~6 ACs and 6-7 automatic weapons at a blown bridge | J_SAEKI | 02:10 frontier; 04:00-05:30 bridge | withdrew | jacar:C14110570200@0269-0270 |
| S06a | Kepala Batas bridge and airfield, 13 Dec | position N of the blown bridge | J_41INF | 03:00 | taken; bridge repaired 10:00-21:00 (11 h, +200 men) | jacar:C14110570200@0305; jacar:C14110570300@0321 |
| S07a | Ke Karangan[?] bridge, 17 Dec | ~500 with mortars and MGs | J_11INF (I bn) | taken 13:15 (14:45 T) | withdrew S | jacar:C14110570400@0363 |
| S07b | Selama bridge (Krian), 20-21 Dec | enemy with 4-5 guns; rear elements left 05:00 21st[?] | J_III_11 (Miyake bn, bicycles) | contact 16:30 20 Dec; crossed by boat 4 km downstream night 20/21 | withdrew | jacar:C14110570500@0411; jacar:C14110570500@0415; jacar:C14110570500@0417 |

## Strength rows proposed for `units/strength_manual.csv`

```
unit_id,date,src,action,men,kind,basis,conf,note,unit_raw
J_5DIV,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec 1941: 188 KIA (15[?] off), 12 DOW, 5 died of disease, 374 wounded (27 off), 2 missing; divisional units only, tanks and army troops excluded",第五師團
J_11INF,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec: 44 dead, 75 wounded",歩一一
J_41INF,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec: 56 dead, 115 wounded, 1 missing",歩四一
J_42INF,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec: 55 dead (4 of disease), 77 wounded, 1 missing",歩四二
J_5RECON,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec: 29 dead, 49 wounded (5 Recon column only; Saeki Det 11-12 Dec 27 k / 83 w in jacar:C14110762700@1017 includes attached tank coy etc.)",捜索五
J_5FA,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec: 9 dead, 24 wounded",野砲五
J_5ENGR,1941-12-25,jacar:C14110571000@0471,annotate,,,,h,"losses 9-25 Dec: 11 dead, 28 wounded",工兵五
J_PENANGDET,1941-12-18,jacar:C14110570400@0373,annotate,,,,h,"formed by Okabe (41i): an infantry bn less ~2 coys, part of regimental heavy weapons, a div radio section; under 5 Div direct",「ペナン」支隊
J_MASAKI,1941-12-18,jacar:C14110570400@0371,annotate,,,,h,"Guards 4th Inf Regt, 1 field arty bn, 1 engineer coy, parts of medical unit and water dept; under GOC 5 Div 15/18-25 Dec",正木支隊
```

No `add` rows with a man count can be made. The report gives no ration strengths; the division establishment of ~15,300 is already in strength_timeline.

## For the user

1. **Masaki Detachment composition conflict.**
   - `units.csv` J_MASAKI says "5th Guards nucleus" (from jm54:582).
   - This report says **近衞歩兵第四聯隊** (Guards 4th Inf Regt) + a field artillery battalion + an engineer company (jacar:C14110570400@0371; the annex @0389-0392).
   - Which is right needs a decision, or a check of the Guards Division records.
2. **Ichikawa battalion numbering conflict.**
   - `units.csv` has J_III_11 = Ichikawa Det.
   - This report's own small gloss writes Ichikawa's battalion as **I/11** and Miyake's as **III/11** (jacar:C14110570400@0374; jacar:C14110570500@0411). The gloss is faint, [?].
   - An "Ichikawa Detachment" also appears separately on 9 Dec (jacar:C14110570200@0266). Check before relabelling.
3. **II/41 time at Jitra** (S04): 13:20 T here vs 12:20[?] T in the 25th Army study. I propose 11:50 Malaya. Your call whether to keep both in `alt_ja`.
4. **Gurun break time:** J has a daylight break-in at 09:30 on the 15th, and Kirby/Prasad a 01:30 night attack. They may be two phases of the same fight. If they are, the night phase did not register as the decisive event in J.
5. **Table 2 petrol reading** "2,1160" (cans) is read as 21,160 but could be 2,160 with a stray mark. This matters for any "captured fuel" rule (see LEDGER_NOTES).
