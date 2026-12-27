STATUS: FAIL
Line: section math-grade-5 10.2

I read the complete section plan, all seven non-day pieces, the unit plan, the relevant course rules and data rows, and days 138 through 142. The mathematical sequence is sound. The figures, inclusive definitions, inheritance arguments and independent assessment tasks support the intended standards. One FIRM remains in the allocation of day 142's practice time.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-2.md:169-170 | FIRM | timing | `s10.md:68` reserves ten minutes of triangle practice in addition to twenty minutes of triangle teaching. The first five independent minutes finish the twenty teaching minutes. After H1Q, the remaining four independent minutes give triangle practice only to students outside the rectangle repair group. Partners gives three minutes to triangles and three to quadrilaterals. Thus ordinary students receive 4 + 3 = 7 triangle-practice minutes and the repair group receives only 3. The day totals 60, but the promised ten minutes are not there. | Keep the existing part totals. During the four-minute return, have everyone construct a right triangle using two unequal perpendicular sides. Have the repair group use W's adjacent sides, verify the rectangle and square decisions, and join the free endpoints. Use both three-minute partner rounds for triangle practice, with the second round constructing a quadrilateral from two matching triangles and checking the constituent triangles. Update the corresponding practice directions and day 142 together. |
| u10-2.md:68,87,169 | SOFT | handoff | The general directions specify a five-minute repair and return at the next opening. The individual day blocks and `handbacks.csv:162-166` provide ten-minute slots on days 138 to 141 and an expressly delayed four-minute return on day 142. The specific instructions resolve the conflict, but the general directions obscure the exceptions. | Say that the day blocks set the available repair time. Specify that the first five minutes may go to the class when many miss, except for the four-minute post-H1Q return on day 142. |
| u10-2.md:28-30,36-38,50-52 | SOFT | content | The quoted E138, E139 and E141 prompts omit the opening sheet or card direction in `items.csv:683-684,686`. The surrounding instructions identify the correct figures, so no evidence is lost. | Include the respective opening sentences “Use the P, Q and R sheet.”, “Use the V card.” and “Use the W card.” in the quoted prompts. |
| u10-2.md:11,135-136 | SOFT | content | The MP3 description calls day 140's task a reversed claim. Its planned drawing actually challenges the overgeneralization that all quadrilaterals have two parallel pairs. Day 141 explicitly tests the converse of square inclusion. | Describe day 140 as testing an overgeneralization with a counterexample. Retain the converse language for day 141. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: Amend `items.csv` rows `s10-P142-4` and `s10-P142-5` to carry the revised practice above. For `s10-P142-4`, use “Draw two unequal sides meeting at a right angle. Join their free ends to make a triangle. Mark the right angle.” For `s10-P142-5`, use “Trade a mystery triangle clue. Draw a matching triangle. Then make a quadrilateral from two matching triangles. Show the joining side and check each triangle.” Accept any valid matching construction, including a rectangle divided along a diagonal. Preserve the existing item IDs and update their versions. Revise the corresponding practice descriptions in the section plan and day.

For the layer above: none.

For the layers below: Day 139 shortens its scheduled multiplication work. Day 142 needs a self-contained short schedule and a return route for withheld day 141 feedback. The shared day 142 triangle-practice fault is counted above.

Checked / not checked:

- Read `lessons.txt` first, then the section plan, `cards.md`, `links.md`, `opener.md`, `products.md`, `sort.md`, `v.md` and `w.md` in full. Checked the unit plan, prescribed frame and scope lines, defaults, engine rules, lesson-day rules, section-plan requirements and applicable CSV rows.
- Verified the five linked preparation narratives against the adaptation credits and course sequence: [Sort Quadrilaterals](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-4/preparation.html), [Trapezoids](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-5/preparation.html), [Hierarchy of Quadrilaterals](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-6/preparation.html), [Rectangles and Squares](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-7/preparation.html) and [Sort Triangles](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-8/preparation.html). The inclusive isosceles convention is explicit in `s10.md:27`.
- Checked the SVG coordinates, lengths, angle labels, parallel marks and right-angle marks against the prompts and keys. The saved sheets reproduce their assessment stems correctly. No factual picture fault found.
- Both verbose day-shape reports completed. Neither named this section or its days. The four reported discrepancies concern other sections.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. `frame.py check math-grade-5` returned zero failures. The read-only, browser-disabled course checker returned zero failures for these seven pieces and five days. Printed fit remains unverified.
- The error examples are identified as from memory by the plan and register. No outside factual conclusion in this report relies on memory. Classroom timing remains untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.2": {"courses/math-grade-5/u10-2/cards.md": "9ef6043644887410", "courses/math-grade-5/u10-2/links.md": "ae885739e16c4e9d", "courses/math-grade-5/u10-2/opener.md": "e5f53c8a63b60eaa", "courses/math-grade-5/u10-2/products.md": "6015649d41af237b", "courses/math-grade-5/u10-2/sort.md": "8c6e39a93448ab60", "courses/math-grade-5/u10-2/v.md": "b36909442861a725", "courses/math-grade-5/u10-2/w.md": "ab2935e8b307c7b0", "docs/courses/math-grade-5/u10-2.md": "d2ecb1e9a795a4bb"}} -->
