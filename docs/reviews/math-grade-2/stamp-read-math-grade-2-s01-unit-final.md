STATUS: PASS
Line: unit math-grade-2 01 (trusted final read)

Read cold: docs/courses/math-grade-2/s01.md in full, against the frame (unit 1 row, seams, models, course checks, cross-subject, sensitivity), the scope and sequence (unit 1 section, prerequisites table, focus and practice paragraphs), days.csv days 1 to 19 (and days 20, 21, 130, 132, 148 for handoffs and returns), the progression rows m2-fluency-within-20, m2-picture-bar-graphs and m2-one-step-problems, DEFAULTS.md, the K-8 rubric and the math lens. As found, the plan's mathematics is correct throughout (every retrieval, F, E17, G, S1 to S14 and R answer and wrong answer recomputed), its day span, sections, kinds, codes, practices, assessed days and minutes match the layers above, and every timed part fits 60 minutes for 30 children. Three FIRM faults were found: the Day list table's notes for days 7 to 11 did not match days.csv (science habitat school days), the response paragraph claimed 45 major-work minutes on days 20 and 21 where days.csv sets 55, and the sensitivity line named only four of the eight people in its problems, though the frame requires the full list. All three were fixed in s01.md. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/s01.md:210-214 (Day list, days 7 to 11) | FIRM | mechanical field vs data | Notes said "unit 7 school days 125 to 136"; days.csv (and frame) say 124 to 135 | Day list rows refreshed from days.csv for this file only (unit_skeleton.swap_day_list/build, unit 1 only); 5 lines changed |
| docs/courses/math-grade-2/s01.md:177 | FIRM | contradicts days.csv | "each day has forty-five major-work minutes" for days 20 and 21; days.csv gives both "55 of 60" | Replaced with "their focus allocations stay as days.csv sets them, with graph-unit repairs paired with totals and differences." |
| docs/courses/math-grade-2/s01.md:196 | FIRM | contradicts frame | Frame: the unit plan lists the people its problems show; line named Noor, Eli, Maya and Sam only, omitting Lian, Ava, Jo and Ren (S13, S14) | Names list now "Noor, Eli, Maya, Sam, Lian, Ava, Jo and Ren" |
| docs/courses/math-grade-2/s01.md:110 | SOFT | exit/item shape | S10 asks two questions in one stem (how many more, how many fewer) | Split into two spoken asks or keep one wording |
| docs/courses/math-grade-2/s01.md:115 | SOFT | item shape | R asks for seven equations and an explanation in one item | Mark the explanation as a separate ask |
| docs/courses/math-grade-2/s01.md:89 | SOFT | wording | G refers to "the survey judgment guide", which is not defined anywhere in the plan | Point to the G paragraph under Teacher judgments |
| docs/courses/math-grade-2/s01.md:22 | SOFT | wording | Teaching line places story modeling on days 3, 6 and 11, whose days.csv goals name fact families, games and graph questions rather than stories | Tie the story modeling to days 12 to 16, or name the story part of those days |
| docs/courses/math-grade-2/s01.md:181 | SOFT | completeness | Tools line omits the picture-graph paper tool that days.csv names on days 8, 10 and 18 | Add "picture-graph" to the list |
| docs/courses/math-grade-2/s01.md:150-164 | SOFT | layout | Error letters run ... I, K, J (out of order) | Reorder to I, J, K |

Counts: 3 FIRM, 6 SOFT.

For the layer above: days.csv days 20 and 21 each hold 10 minutes of unit 1 response (scope, unit 1 section) yet keep "Focus allocation: 55 of 60", while days 39, 40, 58 and 59 in the same position read "45 of 60; reserve 10 minutes for the preceding unit response and 5 for setup. Response minutes are excluded from the major-work numerator". Suggested: either change the day 20 and 21 notes to the days 39/40 wording (and the scope's ledger total from 6,015 to 5,995 minutes, 80.6 percent), or add a line to the scope saying days 20 and 21 count response minutes that pair graph repairs with totals and differences as major work. Not a fault in the unit plan after the fix above.
For the layers below: none found against s01 (section plans not opened).

Checked:
- Day span 1 to 19, sections, kinds (10/4/4/1), goals, codes, assessed days (17, 18 observe; 19 end) against days.csv and scope.
- Focus ledger: 720 of 960 instructional minutes, 75.0 percent; 12 of 16 lessons major.
- Every number: retrieval table, F, E17, G key example (6, 3, 5, 2), S1 to S14, R's seven related equations.
- Minutes: day 1 (5 + 15 + 40), day 17 (30 listening + 30), day 18 (5 + 5 + 40 + 10; G 35; F 15 x 2 = 30), day 19 (5 + 5 + 7 + 37 + 5 + 1; items 20 + 6 + 6 + 5 = 37).
- 2.OA.A.1 one-step coverage (all positions, start unknown, both opposite-language Compare) taught days 12 to 16 before day 19; 2.MD.D.10 both graphs and three problem types; 2.NBT.A.2 early only.
- Practices MP.7 day 3, MP.4 day 13 match scope; returns days 20, 21, 130, 132, 148 match days.csv.
- Supplies and paper path; survey sensitivity (neutral, anonymous).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows for days 7 to 11 refreshed from days.csv (school days 124 to 135).
2. Line 177: removed the 45-minute claim; days 20 and 21 keep days.csv's allocations.
3. Line 196: sensitivity names list completed (Lian, Ava, Jo, Ren added).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-2:1": {"docs/courses/math-grade-2/s01.md": "490917914a6fd0cd"}} -->
