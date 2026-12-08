STATUS: PASS
Line: unit math-grade-3 08 (trusted final read)

Read docs/courses/math-grade-3/s08.md in full, cold, against the frame (unit 8 row, seams, models), the scope and sequence (unit 8 section, load table), days.csv rows 134 to 148 (and 37, 58, 75, 76, 155, 156 and 160 where the plan names them), the source map, progression rows m3-quadrilaterals and m3-perimeter, and the 3.G.A.1 and 3.MD.D.8 standards. Day span, sections, kinds (4 understanding, 2 fluency, 7 application, 1 check, 1 respond), codes, assessed day 147, respond day 148, retrieval days 134 and 139, the focus count (80 of 780 minutes, 10.3 percent), the source-map counts (keep 21, ours 6) and the minute budgets (days 147 and 148) agree and add up. Every item answer is correct. As found, the plan had two FIRMs: MP7 was on a different day from the one the scope assigns, and the string safety control left out the day 144 string loop. Both are fixed, so the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/s08.md:28 | FIRM | practice vs scope | The scope says "MP7 is coordinating boundary and coverage on day 143" (days.csv day 143 says the same), but the plan placed MP7 only on day 135. | Added: "MP7 develops again on day 143: coordinate boundary and coverage, explaining why length units and square units answer different questions." |
| docs/courses/math-grade-3/s08.md:137 | FIRM | safety | The plan's own day 144 practice builds rectangles from a string loop, but the strangulation control covered only day 139 string. | Now reads "keep day 139 string and day 144 string loops off necks". |
| docs/courses/math-grade-3/s08.md:32 | SOFT | data agreement | "Withdraw supplied grids on day 146", but days.csv still supplies square grid paper on day 146. | Say "withdraw supplied grids after day 146". |
| docs/courses/math-grade-3/s08.md:87 | SOFT | exit kind | The day 134 goal asks students to explain attributes, but the exit is recognize ("pick the sorting rule"). | Make it produce: name the rule and the attribute that decides it. |
| docs/courses/math-grade-3/s08.md:92 | SOFT | exit vs goal | The day 139 exit measures perimeter only and leaves out "distinguish length from area". | Add a second part: "Is this length or area?" |
| docs/courses/math-grade-3/s08.md:60 | SOFT | key wording | The item 1 answer "unequal sides and fewer than four right angles" is loose. "Not all sides equal" is the exact condition. | Write "sides not all equal and fewer than four right angles". |
| docs/courses/math-grade-3/s08.md:43-44 | SOFT | empty field | The "Earlier rows this unit assumes" list is empty (this is a skeleton artifact in every s0N file of the course). | List m2-shape-attributes and m2-length-problems with retrieval. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: The 8.3 section plan should put the string-loop safety note on day 144 and keep grid paper on day 146 as days.csv supplies it. Exits on days 134 and 139 should measure the whole goal.

Checked:
- Header counts, sections, kinds, codes, assess and respond days against days.csv
- Focus arithmetic: 12 x 5 + 20 = 80 of 780
- Day 147 sitting (60) and day 148 (60)
- Every item: 26-unit pairs 4x9 and 5x8 (36 and 40); area 12 pairs 2x6 and 3x4 (16 and 14); pentagon 30; rectangle 22; unknown side 14 (triangle valid); wrong answers 22, 11, 28 and 54
- Retrieval answers (3, 4, 4 sides; 0, 4, 2 corners; 8 cm)
- Part mapping of items 4, 5, 2 and 3 to 3.MD.D.8 a to d
- Day 37 items 4 to 6 against s02; day 58, 75 and 76 references; days 155, 156 and 160 returns
- Source-map counts; frame limits (no measured angles, trapezoid not required); supplies against days.csv
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s08.md line 28: added the day 143 MP7 task from the scope.
2. s08.md line 137: extended the strangulation control to the day 144 string loops.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-3:8": {"docs/courses/math-grade-3/s08.md": "24f523a29e345046"}} -->
