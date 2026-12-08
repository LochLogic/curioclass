STATUS: PASS
Line: unit math-grade-2 04 (trusted final read)

Read cold: docs/courses/math-grade-2/s04.md in full against the frame's unit 4 row, seams, models and course checks; the scope and sequence's unit 4 section, focus ledger and practice lines; days.csv rows 58 to 75 (and 81, 82, 157 for the returns claimed); progression row m2-number-line with its assumes m1-measure-length-units; the rubric, math lens, DEFAULTS.md and AGENTS.md read rules; CCSS text for 2.MD.B.5, 2.MD.B.6, 2.NBT.B.5 and 2.OA.A.1. As found, the plan agreed with the layers above and every number checked was right, but unitplan.py check failed twice on s04.md: the 2.OA.A.1 item row was keyed "70, 72", so the observation days 70 and 72 had no row naming their code. That is one FIRM (a mechanical field that does not resolve against days.csv). It was fixed by splitting the row in two. The read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/s04.md:67 | FIRM | mechanical / layers above | The 2.OA.A.1 item row had the day cell "70, 72", so the observe days 70 and 72 (days.csv codes 2.OA.A.1) had no item row naming the code (unitplan.py: 2 failures) | Split it into a day 70 row (Q1 to Q8, twenty minutes) and a day 72 row (Q9 to Q16, fourteen plus six minutes). Done |
| docs/courses/math-grade-2/s04.md:64 | SOFT | item | N's first part picks one of two diagrams, which a child can pass by guessing (the shading part still measures the goal) | Ask for the error in the unequal line ("which space is wrong?") instead of a two-way choice |
| docs/courses/math-grade-2/s04.md:21 | SOFT | agreement | 2.NBT.B.5 practice days list 63, 67, 68, 71 and leave out day 61, which days.csv codes 2.NBT.B.5 | Add day 61 to the list |
| docs/courses/math-grade-2/s04.md:115 | SOFT | exit | The day 66 exit asks two things (solve two ways, say which is shorter) | Keep one ask: "Show 52 - 47 as a missing addend on the line" |
| docs/courses/math-grade-2/s04.md:118 | SOFT | safety wording | The day 69 practice says children walk a floor number line. days.csv day 69 makes separate tabletop paths the default and a floor path only when it is clear and supervised. Field 8 does not mention this | Add "tabletop path by default; a supervised clear floor path is optional" to field 8 |
| docs/courses/math-grade-2/s04.md:126-134 | SOFT | sources | Errors D to I are sourced "From memory" | Tie them to the Progressions number-line passages when the expert reads |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: day 69's floor path must keep the days.csv safety wording (tabletop by default) in section 4.3.

Checked:
- Day span 58 to 73, sections 4.1 to 4.3 and their days, kinds (11 understanding, 2 fluency, 2 application, 1 check), goals, codes, observe and end days, and the generated day list all match days.csv (school_day is blank in data, and the plan's "same as course day" matches the scope).
- Focus: 45 + 45 + 13 x 55 = 805 of 900, 89.4 percent, as days.csv states. Day 73 is excluded.
- Minutes: day 58 (5 hook + 5 facts + 5 retrieval + 10 response leaves 35), day 59 (45 left), day 70 (Q1 to Q8 in 20), day 71 (F in 8), day 72 (5+5+12+5+28+5 = 60) and day 73 (5+5+14+10+10+6+5+5 = 60) all fit and match by_hand and check_min.
- Every key was worked: R 26 + 18 = 44; D 83 - 47 = 36 by both routes; S 39 + 24 = 63; F 82, 74, 59, 27 with the G wrong answers 55, 56, 77, 54; Q1 to Q16 (42, 27, 36, 47, 27, 64, 43, 33, any split of 32, 17, 19, 44, 53, 49, 33, 48); the day 69 retrieval answer 27. The N off-by-one (ending at 12) is right.
- Limits stay within 100, use whole numbers, have no fractions and need no algorithm. The number line is built from the ruler, as m2-number-line requires.
- MP.2 (day 70) and MP.5 (day 68) match the frame and scope. The open-number-line candidate on day 68 matches.
- The retrieval of m1-measure-length-units and the field 3 returns (days 81, 82, 157) match data.
- Response is 10 minutes on days 74 and 75, counted once, as the scope says.
- Safety (pre-cut paper, tabletop strips) matches days.csv. The plan has no sensitive topics and no calculator.
- unitplan.py check: 0 failures on s04.md after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md field 5: split the "70, 72" 2.OA.A.1 item row into a day 70 row (Q1 to Q8) and a day 72 row (Q9 to Q16). Minutes are unchanged.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-2:4": {"docs/courses/math-grade-2/s04.md": "ca9f39e4f48c69ce"}} -->
