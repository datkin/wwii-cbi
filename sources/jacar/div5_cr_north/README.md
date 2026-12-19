# JACAR C14110569700 to C14110571000: 5th Division, *Combat report, northern Malaya* (9-25 Dec 1941)

## What it is

- **Title:** 『北部馬來攻略作戰戰鬪詳報（自昭和十六年十二月九日 至昭和十六年十二月二十五日）』, 第五師團. It is marked 軍事極秘 and numbered 松馬戰詳第二號 ("Matsu-Ma combat report no. 2"; 松 is the 5th Division's code name). A personal seal 緒方[?] (Ogata, probably the staff officer who compiled it) is on the title page (0232).
- **Archive:** 防衛研究所, 南西 マレー・ジャワ 43. JACAR items C14110569700 to C14110571000 (14 files), **255 PDF pages, frames 0229-0476**. Local PDFs are in `cache/uploads/jacar/div5_cr_north/`.
- **Scope:** 9-25 December 1941. It runs from the Singora/Patani landings and the frontier, through Changlun-Asun, Jitra, Alor Star, Gurun, Sungei Patani and the Muda (Kuala Ketil), Penang, Kulim, the Krian (Selama, Parit Buntar), Taiping and Kuala Kangsar, to the Perak (Blanja). **It does not cover Kampar.** The Ando Detachment (42 Inf) is followed on the Patani-Betong-Kroh-Grik-Lenggong-Kuala Kangsar axis.
- **Date of compilation:** the enemy order-of-battle chart (0250-0251) names January actions (Kampar, Slim, Gemas, Bukit Timah). The inserted lecture list (0303-0304) runs to Slim. The report was therefore written up after mid-February 1942. It is built from the day-by-day war diary, with the orders copied in.
- **Contents:**
  - Situation before the fighting (0233-0235).
  - Weather, terrain and inhabitants (0236-0248).
  - Strengths of both sides, with the enemy order of battle, tactics and the Jitra defences, and the 5th Division organisation (0249-0259).
  - **Day-by-day narrative 9-25 Dec with the orders in full and 15 sketch maps** (0260-0458).
  - Situation after the battle (0459-0460).
  - Mistakes and lessons (0461-0463).
  - Citations of outstanding units (0464-0468).
  - **Appended tables (0469-0476):**
    - Table 1, casualties by unit.
    - Table 2, captures.
    - Table 3, captured rations and clothing by place.
    - Table 4, ammunition expended and weapons lost.
    - Table 5, fuel consumed.
- **Item quirks:**
  - Frame 0229 is the archive cover. 0230-0231 are fully redacted provenance sheets.
  - Several pages are split-photography slips with no frame number: ref701 p2, ref702 p18/p22/p44, ref704 p10/p42, ref710 p5.
  - Fold-out maps take two frames: ref704 p43-44 = 0397/0398, ref710 p6-7 = 0473/0474.
  - The JACAR `ref` changes are file breaks, not section breaks.

## Files

- `page_map.csv`: all 255 PDF pages, with `ref, pdf_page, frame, date, type, legibility, summary_en`. Dates in the narrative section are carried forward from the day heading.
- `transcript.md`: page by page, Japanese and then English.
  - **Transcribed in full:** the narrative 9-25 Dec, all orders, and all five tables.
  - **Summarised:** the sketches (their annotations are listed) and a few faint passages (0460, 0462, the A-223 annex task organisation 0389-0392). Each is marked where it occurs.
  - **Out of order:** ref C14110571000 (the tables) appears after frame 0339, with an HTML note.
- `events.csv` (78 rows): actions, contacts, demolitions, repairs and crossings. `time` is as written (Tokyo), with `time_malaya` alongside.
- `forces.csv` (32 rows): Japanese estimates of the enemy at each action, and the Japanese task organisations.
- `results.csv` (42 rows):
  - Table 1 by unit.
  - Tables 2, 4 and 5 in full where legible.
  - Spoils of individual actions.
- `orders.csv` (19 rows): every order and order gist, A-202 to A-236, with the 25th Army orders received.
- `strength.csv` (18 rows): working-party and detachment sizes, and losses by unit to 25 Dec. The report gives **no ration strengths**.
- `STANDS_NOTES.md`: proposals for S03-S08 (and S05), new stand candidates, strength rows, and a section "For the user".
- `LEDGER_NOTES.md`: bridge-repair, crossing and pace evidence for R-BRG-1 / R-TIME-1 and others, plus logistics (ammunition, fuel, captured stocks).

Page references are `jacar:<ref>@<frame>`; the CSVs use `<ref>@<frame>`. Slips without a frame are cited `<ref>@p<n>`.

## Legibility and conventions

- **Script:** handwritten in pen, in regular and semi-cursive hand, by more than one clerk. The title page and the archive slips are typed.
  - About 90% of the text reads with confidence at 150 dpi. Doubtful passages were checked at 300 dpi.
  - The page map grades 234 pages fair, 9 good, 4 poor, 2 illegible (redacted) and 6 typed/typeset.
  - The transcript carries about 560 `[?]` and 14 `[illeg]` marks, mostly on place names in katakana and on small figures in the sketches.
- **Hard spots:**
  - The faint A-223 annex (0389-0392).
  - The left half of the 18-19 Dec fold-out map.
  - Most figures in Table 3 (captured rations).
  - A few first digits in Table 2. The rifle ammunition count is [?]45,000 and the petrol "2,1160" is read as 21,160.
- **Times are Tokyo time (UTC+9). Malayan civil time = Tokyo − 1:30.** The sun table on 0238 gives sunrise 08:14-08:25 and sunset 19:55-20:19 for Hat Yai, Jitra, Gurun and Selama, which is only right for Tokyo time. The CSVs keep the time as written and add `time_malaya`.
- **Arithmetic check:** Table 1 was checked row by row and column by column. The officers-killed total is written like "14" but must be 15 for the dead total of 205 to add up.
- **Names:**
  - Kawamura Unit = 9 Inf Bde (Maj-Gen Kawamura).
  - Okabe = 41 Inf.
  - Watanabe = 11 Inf.
  - Saeki = 5 Recon Regt.
  - Ando Det. = 42 Inf (battalions Maruya I, Hanawa II, Kobayashi[?] III).
  - The 11 Inf battalions named are Ōmoto, Ichikawa ("I/11", written as a small gloss in the text) and Miyake ("III/11").
  - Masaki Det. = **Guards 4th Inf Regt** + 1 field artillery battalion + 1 engineer company (0371). This differs from `units.csv`; see STANDS_NOTES.
  - 富集團 = 25th Army. The GOC is Lt-Gen Matsui Takurō.

## (a) Summary

The 5th Division landed at Singora and Patani on 8 December, with only two-fifths ashore by the morning of the 9th because of the sea. On the night of 8/9 Dec the **Saeki unit** (5 Recon) drove on its own initiative to Sadao. At 23:00 Tokyo it routed about 200 British-Indian troops with 5 light armoured cars, and the first bridge demolition followed 3 km south of Sadao.

**Frontier and Jitra (9-12 Dec).**
- The division ordered the frontier broken from dawn on the 10th. Saeki crossed into Kedah at 03:40 Tokyo on the 10th.
- Rain turned every repaired demolition to mud, and the tanks could not get forward until the afternoon of the 11th. The Thung Pho cut took an infantry battalion more than a day.
- Okabe (41 Inf) took **Changlun at 12:00** on the 11th. A blown bridge south of it was repaired by 18:30.
- At **Asun** Saeki broke a column with tanks in 20 minutes. The spoils were 100 lorries, 40 light armoured cars and 15 QF guns, the same figures as the jitra item.
- At **Chichi-pachang** the charges were removed before they could be fired, and the defile was turned through shoulder-deep swamp.
- At Jitra:
  - Saeki's night attack seized a pillbox at about 05:00 Tokyo on the 12th.
  - **II/41 attacked at 13:20 Tokyo (11:50 Malaya).** The figure is clear at 300 dpi. The 25th Army Jitra study has 12:20[?].
  - About 300 British counter-attacked at 13:40.
  - Enemy fire slackened from 17:00, and the front was south of Jitra by 21:50.
- On the Ando axis the Saoruda hill position north of Betong (about 1,000 men) was broken at 10:00 Tokyo on the 12th, with about 100 British dead counted. This is Krohcol.

**Alor Star and Gurun (13-15 Dec).**
- Kepala Batas fell at 04:30 Tokyo on the 13th.
- At Alor Star (11:00 Tokyo) an 11 Inf motorcycle platoon (Lt Asai[?]) charged the road bridge, which was blown in its face. The railway bridge was held.
- **Order A-202** (16:00, 13 Dec) reorganised the division into a nimble vanguard and four echelons 1,000-1,500 m apart, to "forestall bridge demolitions by every means".
- At Gurun a bicycle party was badly cut up at 16:00 on the 14th. Okabe's infantry and tanks broke in at **11:00 Tokyo on the 15th**.
- The division then swung its main body east via Kuala Ketil (A-206, A-208) to cross the Muda upstream.

**Muda and Penang (16-19 Dec).** Every Muda bridge was blown. The chief engineer estimated 3-4 days for lorries and about a week for tanks; with infantry working parties the Kuala Ketil bridges were finished in about two days (19 Dec). A Penang Detachment of 41 Inf crossed the Muda, reached Butterworth and **landed at Georgetown at 16:30 on 19 Dec**.

**Krian to the Perak (20-25 Dec).**
- Kawamura went Kulim-Selama-Taiping. Four bridges were repaired in one day, and the Selama bridge in about 36 h; III/11 crossed by boat downstream.
- A **Tank Unit** crossed the Krian at the Bandar Bharu ferries (13:30, 21 Dec) to outflank Taiping.
- Taiping was entered at 08:00 on 23 Dec. The Ando Det. took Kuala Kangsar at 18:00 on the 23rd after fighting at Lenggong (20 Dec) and Kota Tampan (21-22 Dec).
- The Kuala Kangsar bridges were blown on the night of 22/23 Dec, and the Blanja pontoon bridge at 13:30 on the 24th.
- The Army's air reconnaissance said the Kuala Kangsar bridge would take 3 days to repair. **The division's engineers said at least 10.** The division chose Blanja and a seaborne hook, collecting 133 boats at Port Weld.

**Totals (Tables 1-5).**

| Item | 9-25 Dec |
|---|---|
| Japanese losses (divisional units only) | 205 dead, 374 wounded, 2 missing |
| Prisoners | 1,300 |
| Captured weapons | 15 field guns, 25 AT guns |
| Captured vehicles | 41 armoured vehicles, 192 lorries |
| Captured petrol | about 21,000[?] 18-litre cans |
| Petrol used | 2,710 cans (about 49,000 L) |
| Tank diesel used | 1,360 cans |
| Type 90 field-gun rounds fired | 465 HE + 516 others |
| Japanese equipment lost | 1 field gun, 1 medium tank, 11 lorries |

## Findings for the game

1. **Bridge repair, not combat, set the pace.** There were about 30 demolitions on the main axis and about 20 on the Ando axis (0241). For timed repairs see LEDGER_NOTES:
   - Ordinary road bridges took **2.5-11.5 h** (Alor Star rail 2.5 h, Kepala Batas 11 h with 200 extra men, 14 km N of Kuala Ketil 11.5 h + 2 h for tanks, Kulim-Serdang four bridges in 13.5 h).
   - **Large bridges took 1.5-2 days** (Kuala Ketil about 2 days; Selama about 36 h; Pondok Tanjong more than 1 day and barely usable).
   - Rail bridges took about a week for one railway company.
   - Estimates were pessimistic: 3-4 days estimated against about 2 actual at Kuala Ketil. The Army's air-reconnaissance estimate was optimistic: 3 days against the engineers' ≥10 at Kuala Kangsar.
2. **Squall mud** at fresh repairs stopped tanks and lorries for half a day or more (10-11 Dec; 0237, 0275).
3. **Infantry outran the bridges** on foot and bicycle, and armour followed when the bridge was done:
   - a bicycle battalion crossed a bridge under repair (16 Dec);
   - III/11 crossed by boat (21 Dec);
   - Taiping was entered on foot and bicycle (23 Dec).

   A two-speed move (foot/bicycle versus vehicle) is needed.
4. **Unfired or late demolitions** decided several fights:
   - Chichi-pachang: charges removed (0288).
   - Alor Star: the rail bridge was not dropped (0320).
   - The Asai platoon failed by seconds (0468).
   - Bridges intact at Kuala Ketil (0346).

   Against these, the Kuala Kangsar and Blanja bridges were blown in time and forced a change of plan.
5. **River-crossing means:** ferries for tanks with tank-group engineers (Krian); folding boats with outboards (A-228); native boats and junks (Penang, Port Weld 133 boats, Butterworth 50); bicycle infantry wading or using boats.
6. **Pace:**
   - Jitra to Alor Star (about 18 km) in about 14 h.
   - Alor Star to Gurun (30 km) in a day, with a fight.
   - Gurun to Kuala Ketil and the Muda in a day.
   - Muda to Taiping (about 90 km) in 4 days (19-23 Dec), bridge-bound.
   - Overall Singora to Taiping (about 300 km by road, editorial) in 15 days (8-23 Dec), **about 20 km a day**.
7. **Japanese losses were light and concentrated:** 41 Inf 171 battle casualties, 11 Inf 119, 42 Inf 132, 5 Recon 78. That is about 4% of the division's ~15,300 in 17 days. Shellfire caused most of them (0328, 0336).
8. **Echelon order of march:** a vanguard of one reinforced regiment, then 3-4 echelons 1,000-2,000 m apart. This was imposed explicitly because a single road and the demolitions limited the frontage (A-202 reasons, 0319). It was a traffic-control problem the division admitted it handled badly until about 18 Dec (0462-0463).
9. **Captured stocks fed the advance:** rations "from local stocks, including what the enemy abandoned" (0247); bracketed issue figures in Table 3; captured petrol about 8 times the 17-day petrol use, if the 21,160 reading holds.

## Coverage

- **All 255 pages read.**
- **Transcribed in full, Japanese and English:** narrative, orders and tables (frames 0232-0476).
- **Summary only:**
  - Sketches: listed annotations, and for 0437, 0446 and the left half of 0397/0398 a short summary.
  - 0460 and 0462: condensed reading.
  - The A-223 annex (0389-0392): many [?].
  - Most of Table 3: illegible.
- Not done: no 600-dpi re-reads of the faint Table 2/3 digits.
