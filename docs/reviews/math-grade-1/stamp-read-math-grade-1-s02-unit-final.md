STATUS: PASS
Line: unit math-grade-1 02 (trusted final read)

I read docs/courses/math-grade-1/s02.md in full, cold. I checked it against the frame's unit 2 row, its source-map row (lessons 2.4, 2.15 and 2.20), the ELA lean, the scope and sequence unit 2 section, the days.csv rows for days 17 to 39, and the five owned progression rows with their assumes. The span, sections, kinds (5/4/13/1), codes, observe and end days, ELA bridge, response slots and the 1,270-minute focus all match. All four assessment items (O, Q, N, S) and their keys are correct. Every day's minutes add up to 60. Four FIRMs were found, all in U3 exits:
- The day 38 exit used 7, 6 and 2 choices (15). days.csv day 38 says E38 uses twenty invented choices, and seven against six repeats unit 1's day 13 exit display.
- The day 34 exit used 6 + __ = 15, the same number combination as the reserved N evidence fact 15 - 6 = __ made the next day. This breaks the plan's own reservation rule (lines 47 and 166).
- The day 19 exit used 5 + __ = 11, the same combination as the reserved S25 evidence (6 + 5 = 11).
- The day 31 exit contrasted joining with part-whole, but the plan's goal map (line 87) says joining versus comparing, and day 31's skill and MP.4 note are about comparison.
All four are fixed. The new numbers follow the section plans. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s02.md:191 | FIRM | contradicts days.csv | The day 38 exit has 7 + 6 + 2 = 15 choices. days.csv says "E38 uses twenty invented choices". Seven against six repeats unit 1's day 13 exit. | Changed to 14 triangle, 4 circle and 2 square choices; 4 + __ = 14, 14 - 4 = __, 14 = 4 + __; key: all blanks 10. |
| docs/courses/math-grade-1/s02.md:187 | FIRM | self-contradiction (reserved evidence) | The day 34 exit 6 + __ = 15 uses the same numbers as the N evidence fact 15 - 6 = __ on day 35. | Changed to four lanterns, 4 + __ = 20; key: sixteen. |
| docs/courses/math-grade-1/s02.md:172 | FIRM | self-contradiction (reserved evidence) | The day 19 exit 5 + __ = 11 uses the same numbers as the S25 evidence 6 + 5 = 11. | Changed to 11 + __ = 19; key: eight; nine is H. |
| docs/courses/math-grade-1/s02.md:184 | FIRM | self-contradiction | The day 31 exit tests joining versus part-whole. The goal map (line 87) says joining versus comparing. | Changed to 10 cups plus 10 arriving (joining) and 20 spoons beside 10 forks (comparing, ten unmatched); ringing all twenty is E. |
| docs/courses/math-grade-1/s02.md:36 | SOFT | data field | The retrieval table lists only days 17 and 27. days.csv also retrieves m1-count-on (days 22 and 33) and m1-data-three-categories (days 29 and 38). | Add four short rows for these grade 1 retrievals. |
| docs/courses/math-grade-1/s02.md:89 | SOFT | self-consistency | The goal map says the day 33 exit sorts three stories. U3 shows two cards, and the days.csv X33c Exit box is not named. | Name X33c (the third story, in the Exit box) in the day 33 exit row. |
| docs/courses/math-grade-1/s02.md:190 | SOFT | exit | The goal map says the day 37 exit asks for a fact and the story it fits, but the exit only completes equations. 3 + 3 echoes a unit 1 model card. | Ask for a story for a fresh fact (the section uses 13 + 1). |
| docs/courses/math-grade-1/s02.md:180 | SOFT | new case | Several exits reuse unit 1 numbers or pictures: day 27 (8 and 1), day 29 (the star, moon and sun display), day 32 (10 and 7), and days 33 and 36. | Refresh the numbers as the section plans did on 2026-11-27. |
| docs/courses/math-grade-1/s02.md:56 | SOFT | marking | The scale is two-level. DEFAULTS has three levels. | Use shown, shown with help, not yet seen. |
| docs/courses/math-grade-1/s02.md:18 | SOFT | alignment | MP.4 is named only for days 27 and 31. The scope has days 27 to 31. | Write days 27 to 31. |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none
For the layers below: the section plans u02-1 to u02-5 already carry the refreshed exit numbers (E19, E27, E29, E31 to E34, E36 to E38). The unit plan's U3 now matches them for E19, E31, E34 and E38. The remaining differences (days 27, 29, 32, 33, 36 and 37) are the unit plan's SOFTs above; the sections hold the stronger versions.

Checked:
- Header, sections, kinds and span against days.csv; the frame source-map adaptations (days 20, 31, 36) and the scope's day 17 ELA bridge
- Retrieval keys (days 17 and 27); O, Q (six true/false judgments with both sides worked), N (six unknowns), S (day 25, 30 and 31 stories); every exit key and error letter
- Revision minutes against check_min (days 26, 31, 32, 35, 36, 38, 39); U6 and check_min sums for all 23 days
- Focus: 22 x 60 - 30 - 20 = 1,270, matching the scope
- Limits: within 20, start unknown unscored, no tape diagram or number line; sensitivity (class supplies, imagined pets)
- Response days 40 to 41; observation 15 + 15 on days 37 to 38
- unitplan.py check

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:191, day 38 exit set to 14/4/2 choices (twenty), all blanks 10, per days.csv.
2. s02.md:187, day 34 exit set to 4 + __ = 20 (sixteen), clear of the N evidence fact.
3. s02.md:172, day 19 exit set to 11 + __ = 19 (eight), clear of the S25 evidence fact.
4. s02.md:184, day 31 exit set to joining (cups) versus comparing (spoons and forks), matching the goal map.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:2": {"docs/courses/math-grade-1/s02.md": "82c4d3efeeeef3aa"}} -->
