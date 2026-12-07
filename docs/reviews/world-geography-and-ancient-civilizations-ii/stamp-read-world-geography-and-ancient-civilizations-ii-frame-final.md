STATUS: PASS
Line: frame world-geography-and-ancient-civilizations-ii (trusted final read)

Read cold: docs/courses/world-geography-and-ancient-civilizations-ii/frame.md in full, against its frames.csv and course-list.csv rows, all 29 grade 7 rows of data/progressions/social-studies.csv (nothing at grade 7 in social-studies-excluded.csv), one hop to the grade 5, 6, 8, 9 and 12 rows named by assumes and hands_on, the social studies lens, DEFAULTS.md, the AGENTS.md rules, and the named MA, C3 and CCSS literacy codes. As found, the frame was sound in counts, coverage, seams, handoffs, models and facts, with one FIRM fault: the frame's own day numbering (unit 8 about days 87 to 101, unit 9 about 102 to 116, check 2 then 117 to 120) put day 120, the action look-back that it says is unit 8's held day placed at the start of unit 10, inside course-level check 2's respond days. Fixed in frame.md; the read is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:41-44, 169-171 | FIRM | internal contradiction (day reference out of its range) | Day 120 is called unit 8's held look-back day "at the start of unit 10", but the frame's own spans (unit 8 87 to 101, unit 9 102 to 116) make day 120 the last respond day of check 2. | Line 44 adds "as day 120 (so unit 8 runs days 87 to 100, unit 9 days 101 to 115, course-level check 2 days 116 to 119, and unit 10 days 121 to 133)"; cross-subject unit 8 row "About days 87 to 100, and the held day 120"; both unit 9 rows "About days 101 to 115". (Done.) |
| frame.md:3 | SOFT | spelling | "catalogue id" is UK spelling. | "catalog id" (when line 3 is next edited). |
| frame.md:141 | SOFT | standard label | Unit 3's C3 cell says "uses D2.His.10 (sourcing)", but D2.His.10 is gaps and weak points in the record, not sourcing. | "uses D2.His.10 (gaps in the record, from oracle bones)" or name D2.His.13 if sourcing is meant. |
| frame.md:40-42 | SOFT | precision | "Students choose an action ... on day 94" while the row says day 94 records what they did; "The class records its action and reviews the result on day 120" blurs which day records. | "Students choose and carry out an action in class, recorded on day 94 ... reviews the result on day 120." |
| frame.md:171 | SOFT | sideways mismatch | ELA 7 allusion work given as "about days 128 to 134"; ELA 7's frame gives days 127 to 128. Both after unit 9, so no ordering fault. | "about days 127 to 128". |
| frame.md:140 | SOFT | precision | The row asks that Ajanta's Cave 17 be credited to Vakataka patronage; the frame lists Ajanta among achievements beside the Gupta Empire's art without that note, which invites a Gupta attribution downstream. | Add "(Cave 17 under Vakataka patronage)" after Ajanta. |
| frame.md:147 | SOFT | runnability (tight) | Unit 9 holds a Persia opener, three war days, myths, about 8 research days, the assessment and a respond day in 15: myths get about one day. Fits, but tightly. | Unit plan to confirm the myth day count. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: none (scope-and-sequence.md already uses 87 to 100, 101 to 115, 116 to 119 and day 120; the frame now agrees with it).

Checked:
- frames.csv: 12 units, 160 days, 50 minutes, 5 a week, 32 weeks, year: all match. Unit days 11+14+12+14+11+11+9+15+15+13+11+12 = 148; three checks of 2+2 = 12; 148+12 = 160 = 32 x 5.
- Unit spans recomputed: 1 to 5 days 1 to 62, check 1 63 to 66, units 6 and 7 67 to 86, units 8 to 12 as fixed above, check 3 157 to 160; all cross-subject day references fall in their units; day 94 inside unit 8.
- All 29 grade 7 rows placed exactly once (2+3+2+2+2+2+2+3+3+3+3+2); no other grade's row claimed. No intra-grade assumes. Every earlier-grade assumes (ss6-mena-maps, ss6-mena-settlement, ss6-nubia-kush, ss6-paleolithic-neolithic, ss6-hammurabi-code, ss6-silk-roads-exchange, ss6-phoenician-trade, ss6-timeline-deep-time, ss6-complex-societies, ss6-writing-systems, ss6-africa-geography, ss6-caribbean-peoples, ss6-research-contribution, ss6-maya-andes-research, ss6-changing-interpretations, ss5-constitution) is in the seams table. Every hands_on target exists and assumes the named ss7 row (grade 8, wh1, econ-money-banking).
- 61 MA.7 codes in the standard: 51 cited by rows plus T4b.3a to e and T4b.7a to e carried by parents, all placed. All C3 and CCSS literacy codes named exist and match the rows' standard and cross_subject columns; no partial (~) code claimed.
- Facts: Qin 221 to 206 BCE, Han 206 BCE to 220 CE, Shang and Zhou about 1600 to 256 BCE, untouchability outlawed by India's 1950 constitution, nearly 1.2 billion Hindus (2020, matches row), 33 CE credit crisis, Western breakup by 476 with the East lasting about a thousand years, paper under the Han and gunpowder under the Tang, Zen and Pure Land by the 13th century, Wairau Bar as early Maori archaeology, Persian Empire and Alexander met in grade 6 unit 8, faiths in grade 6 unit 7, California 6.4/6.5/6.6/6.7/7.5 matches.
- Sensitivity controls match the rows' teacher notes (caste, no family caste or faith asked, Indo-Aryan question, Qin forced labor and book burning, slavery and helots with no role play, Aboriginal and Maori present tense, images of the dead and sacred sites).
- `python -X utf8 scripts/frame.py check`: 0 failures for this course, before and after the fix. No em dashes; "Curio Class" in full.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Day 120 contradiction. frame.md line 44 now reads "the scope and sequence places it at the start of unit 10, as day 120 (so unit 8 runs days 87 to 100, unit 9 days 101 to 115, course-level check 2 days 116 to 119, and unit 10 days 121 to 133)." Cross-subject: unit 8 row "About days 87 to 100, and the held day 120"; both unit 9 rows "About days 101 to 115".
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:world-geography-and-ancient-civilizations-ii": {"docs/courses/world-geography-and-ancient-civilizations-ii/frame.md": "e3fb3143b246ea76"}} -->
