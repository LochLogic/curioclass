STATUS: PASS
Line: unit math-grade-6 01 (trusted final read)

Read cold: docs/courses/math-grade-6/s01.md in full, against the frame's unit 1 row, seams, models, checks and cross-subject lines; the scope and sequence's unit 1 section, last-use table and course-level text; days.csv rows for days 1 to 18; progression rows m6-polygon-area and m6-surface-area-nets (with m5-fraction-area, m5-shape-hierarchy as assumed); DEFAULTS.md, the math lens and rubric, and the AGENTS.md read rules. Day span, sections, kinds, goals, codes, assessed days 16 and 17, respond day 18, retrieval days 1, 4, 11 and 14, safety controls for scissors, and the 185/750 major-work minutes all match the data. Every worked number (tent 19.84 and 23.04 square meters, P1 to P5, E1 to E18, error register and retrieval prompts) checks, and the given figures are geometrically consistent (2 m tent sides, 5.5 cm sloping side with 4.4 cm exterior height). As found, the plan contradicted itself in two places (a goal-map row that described a different exit from E11, and a credit rule that the day credits did not follow). Both are fixed; verdict after fixes PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/s01.md:82 | FIRM | self-contradiction | Goal map day 11 says the exit is "recognize: Picks which of two new questions asks for face area and which for volume", but E11 asks students to describe the faces of a prism and pyramid and name covering and filling units (produce). | Row now reads "produce | Describes the faces of a new prism and pyramid and names the units for covering and for filling". Done. |
| docs/courses/math-grade-6/s01.md:125 | FIRM | claim the source does not support | Sources rule says a day carries its IM credit "only after its open student task is read", yet only tasks 6.1.1, 6.1.2 and 6.1.19 were read while days 2 to 15 carry "Adapted from Illustrative Mathematics" credits. | Rule now reads "A day carries its Illustrative Mathematics credit when it adapts that lesson's open pages read here; a day with no base lesson is credited "Curio Class original"." Done. |
| docs/courses/math-grade-6/s01.md:53 | SOFT | item gives away | T1's stem says "A student who chooses 3 m must show that 23.04 exceeds the limit", which hands T2 its 3 m total. | Move that sentence to the answer text: "Teacher: a student who chooses 3 m shows 23.04 exceeds the limit." |
| docs/courses/math-grade-6/s01.md:159 | SOFT | exit strength | E1(b) asks "Did the area change?" after naming "no gaps or overlaps"; the stem leans to the answer. | Ask instead "Compare the bar's area with the L-shape's and explain." |
| docs/courses/math-grade-6/s01.md:174 | SOFT | time | E18 asks a triangle and six labeled face areas of a prism in five minutes after a 30-minute repair block; tight for some children. | Supply three face areas already labeled, or drop (a) for children whose miss was a net. |
| docs/courses/math-grade-6/s01.md:61 | SOFT | spelling | "totalling" is UK spelling. | "totaling". |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none found; section plans u01-*.md not opened.

Checked:
- Days 1 to 18, sections 1.1 to 1.4, kinds 10/3/3/1/1, goals and codes per day against days.csv.
- Instructional minutes: 10+45+45+10+30+45 = 185 of 15 x 50 = 750 (24.7 percent); 50 of 750 on days 4, 10, 14.
- Assessment minutes: T1 30 + T2 15 = 45; P1 to P4 4+6+10+8 = 28, P5 17, total 45; day 18 core 5+5+15+15+5 = 45.
- All keys recomputed, including wrong-answer values for each error letter.
- Retrieval rows and days match the scope's last-use table; no readiness needed.
- Scissors controls, paper path, no calculator, no circles, inclusive trapezoid match the frame and row.
- MP7 (day 2) and MP4 (day 16) placed as the frame and scope say.
- Real facts: contexts invented; NSEAD cutting-tools page named with a check date.
- unitplan.py check before and after edits.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s01.md line 82, goal-map day 11 exit kind and shape aligned with E11.
2. s01.md line 125, credit rule reworded to match the day credits.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-6:1": {"docs/courses/math-grade-6/s01.md": "f7653ae2c6d22cab"}} -->
