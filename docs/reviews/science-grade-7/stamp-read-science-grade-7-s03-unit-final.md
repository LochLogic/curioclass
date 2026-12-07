STATUS: PASS
Line: unit science-grade-7 03 (trusted final read)

Read docs/courses/science-grade-7/s03.md in full, cold. I checked it against the frame's unit 3 row (sensitivity, no burning, no iodine, glucose strips) and the seams and models for s5 and s6 rows. I also checked the scope's unit 3 section and standards rows, days.csv days 41 to 68, and progression rows s7-food-molecules, s7-body-systems-food, s7-cell-respiration-growth, s6-cells-body-systems and s5-matter-movement. As found, these matched: the day span, sections, kinds (10/12/2/1), codes, day 41 readiness (three items in ten minutes), day 43 and day 58 responses, day 54 midpoint, day 55 response and day 63 to 65 minutes. The facts are right: 400 by 6 = 2,400 C; methane CH4; cellulose 900 by 6 = 5,400 C; diamond and silicon each bonded to four; sucrose plus water gives two C6H12O6, so 12 C, 24 H and 12 O balance. One FIRM: items 3 and 4 (the day 63 and 64 products) were to be scored only after revision on response day 66. That contradicts days.csv day 63 ("Score once; day 65 reuses the result"), day 64 ("Score once in this 50-minute period"), day 65 and the scope ("the other two results are reused unchanged. Day 66 responds once"). As found: FAIL. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-7/s03.md:77 | FIRM | contradicts layer above | Day 63 and 64 products returned on day 66 "for revision before scoring after class" | Score each once with written feedback before days 64 and 65 (day 64's oral record in its period); day 65 reuses; day 66 is unscored revision (done) |
| docs/courses/science-grade-7/s03.md:102 | FIRM | same fault | "scored after written feedback and day 66 revision" | "scored once before day 65; day 66 revision is response, not rescored" (done) |
| docs/courses/science-grade-7/s03.md:159 | FIRM | same fault | Marking budget had "60 after day 66 for final scoring" | Scoring with feedback: item 3 before day 64, item 4 before day 65, item 2 before day 66 (done) |
| docs/courses/science-grade-7/s03.md:165 | SOFT | realistic data | 10 mL of 10 percent glucose diffusing into 500 mL of cup water may stay below the strips' lowest reading in one period | Use about 150 mL outside water and keep the day-before strip validation |
| docs/courses/science-grade-7/s03.md:24 | SOFT | missing content | The three-dimensions heading has no table | Add the MS-PS1-1, MS-LS1-3 and MS-LS1-7 rows from ngss-pe-dimensions.csv |
| docs/courses/science-grade-7/s03.md:77 | SOFT | time | Days 63 and 64 have no minutes for the goal-map exits (28+2+20 and 35+15) | Mark days 63 and 64 exits as the collected products |
| docs/courses/science-grade-7/s03.md:52 | SOFT | exit form | Readiness item 1 asks two things | Keep one ask |

Counts: 3 FIRM (one fault, three lines), 4 SOFT.

For the layer above: none
For the layers below: Section plan 3.5 (not yet written) must score days 63 and 64 before day 65 and treat day 66 revision as response. Day 42 takes no unit 2 feedback minutes (s02 fixed to match).

Checked:
- Day span 42 to 66, sections, kinds, goals, codes and assess flags against days.csv
- Day 41 readiness items and keys (3 items, 1+3x3 minutes). Day 43 repair minutes (20+3+25+2). Day 58's ten minutes
- Retrieval days 42, 43 and 61
- Day 54, 63, 64, 65 and 66 minutes; points (10 per item)
- Molecule, atom and crystal facts; sucrose hydrolysis counts; fox argument key (lungs, not kidneys, for CO2)
- Safety: goggles, no iodine, saliva, tasting or burning; teacher-only heating and filling; supplied combustion records
- Sensitivity: renamed case, no disclosures
- Cost sum ($63)
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM (on three lines). Fixed in the unit plan and re-checked:
1. s03.md:77, items 3 and 4 are scored once before days 64 and 65; day 65 reuses them; day 66 revision is unscored.
2. s03.md:102, the transfer scoring line was aligned.
3. s03.md:159, the marking budget was aligned and "after day 66 final scoring" removed.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-7:3": {"docs/courses/science-grade-7/s03.md": "3959135204989d83"}} -->
