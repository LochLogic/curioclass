STATUS: PASS
Line: unit math-grade-1 04 (trusted final read)

Read docs/courses/math-grade-1/s04.md in full against the frame's unit 4 row, seams, models and mid-year check row, the scope and sequence's unit 4 section, focus table and MP list, days.csv rows 69 to 92 (and 93 to 95 for the shared response), the progression rows m1-two-digit-place-value, m1-compare-two-digit, m1-ten-more-less and m1-subtract-tens, and the CCSS text for 1.NBT.B.2, B.3, C.5 and C.6. The day span, sections, kinds, codes and generated day list match data exactly. Every key was solved: all exit, retrieval, closing-record and fresh-trace answers and error examples are correct. Limits hold (below 100; ten more from 90 to 99 is left to unit 6; C.6 operands are multiples of ten from 10 to 90). Minutes fit: the day 89 to 91 rotations come to 120 seconds a child (10 children in 20 minutes), day 92 totals 60, and focus is 1,300 of 1,300 as the scope says. Safety and sensitivity controls match. No FIRM was found. Verdict as found: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s04.md:22 | SOFT | claim vs data | Says 1.NBT.B.2b is practiced on days 74 to 76, but days.csv tags 1.NBT.B.2b only on day 74 (and 89 to 92). | "1.NBT.B.2b on day 74 (a teen as a ten and ones), and in teen talk on days 75 to 76" |
| docs/courses/math-grade-1/s04.md:185,193 | SOFT | exit code | Exits 73 and 81 tag 1.OA.C.6, which is not in those days' codes (it is unit 3 retrieval). | Mark the 1.OA.C.6 part "retrieval, unscored" or drop the code from the exit row. |
| docs/courses/math-grade-1/s04.md:196 | SOFT | notation | The day 84 key chain "15 < 21 = 21 > 18" mixes directions. It is valid but invites a misreading as an order in grade 1. | Ask for three separate statements (15 < 21, 21 = 21, 21 > 18). |
| docs/courses/math-grade-1/s04.md:195 | SOFT | error letter | On day 83, calling 34 > 38 true is assigned D (a reversed sign), but it can also come from misreading the ones. | "...or the second true after reading the sign backwards, is D; otherwise no letter." |
| docs/courses/math-grade-1/s04.md:130 | SOFT | safety wording | Field 8 omits days.csv's "out of mouths" and "adult counts pieces back in". | Add "keep pieces out of mouths; an adult counts pieces back in." |
| docs/courses/math-grade-1/s04.md:33-35 | SOFT | generated text | The "Earlier rows this unit assumes" lead-in has nothing under it. This is the same in every unit plan. | Generator: print "none beyond the retrieval rows below" when empty. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below:
- U6's general pattern (5 retrieval, 45 middle, 5 synthesis, 5 exit) differs from days.csv check_min, which carries "Return and repair 10" and usually no synthesis. Days 90 and 91 have card rounds or a count of 10 in the plan against 5 in check_min. The day pages should follow check_min.

Checked:
- Day span 69 to 92, sections 4.1 to 4.5, kinds 13/7/3/1, and the day list (kind, goal, codes, note) against days.csv by script
- Retrieval days 69 and 82 against days.csv notes and retrieves; response on days 69, 70 and 95
- All exit keys, the field 5 items, the fresh traces, the error-register examples, and the closing-record rotation and day 92 arithmetic
- Limits against the progression rows and CCSS; mid-year check seam (1.NBT.C.5 partial until unit 6)
- MP.7 on day 72 and MP.6 on day 85 against the frame and scope; focus minutes
- Supplies and safety (cubes or strips, trays, class collections only, no animal stories for symbols)
- Sources named (Progressions 2015 draft, Eureka module 4 overview, safety guide, base-text links)
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:4": {"docs/courses/math-grade-1/s04.md": "a6f05460657b4d60"}} -->
