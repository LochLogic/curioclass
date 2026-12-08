STATUS: PASS
Line: unit algebra-ii 01 (trusted final read)

Read docs/courses/algebra-ii/s01.md in full, cold, against the frame's unit 1 row and seams, the scope and sequence unit 1 section and ledger, days.csv days 1 to 14, the alg2-sequences progression row (one hop to alg1-function-notation and alg1-linear-vs-exponential), the math lens, DEFAULTS and the named CCSS codes. Day span, sections (1.1 days 1 to 5, 1.2 days 6 to 10, 1.3 days 11 to 14), kinds (6/3/3/1/1), codes, tools (coordinate graph days 3 and 6, graphing calculator day 4, scientific days 12 and 13), supplies, day 1 readiness, day 13 assessment and day 14 response all match. The focus count (465 of 550, 84.55 percent) matches days.csv. Every key was re-solved and was correct except for one wrong reference in the day 13 item 3 key. That one FIRM was fixed, so the plan now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/algebra-ii/s01.md:66 | FIRM | wrong key | Item 3's wrong answer E reads "insisting the old rule remains valid despite 63", but the contradicting observation is stage 3 = 60. The 63 is the stage 0 to 2 total, and it agrees with the old rule. | "despite 63 (E)" -> "despite the observed 60 (E)" (done) |
| docs/courses/algebra-ii/s01.md:54 | SOFT | skeleton | The "Earlier rows this unit assumes ..." lead-in ends in a colon with nothing under it. The skeleton does the same in every unit. | Remove the lead-in or fill it, in the generator (unit_skeleton.py). |
| docs/courses/algebra-ii/s01.md:131 | SOFT | frame detail | The frame asks each unit plan to list the people and places its problems show. No list is given. The contexts are unnamed and invented, so nothing is wrong. | Add one line in field 10: "People and places: none named; all contexts invented for practice." |
| docs/courses/algebra-ii/s01.md:45 | SOFT | retrieval | The retrieval table names only function notation and exponential rules. The alg1-linear-vs-exponential retrieval rests on the day 2 to 10 comparisons the scope names, and the table does not say so. | Add a row pointing to the day 3 difference-versus-ratio comparisons. |

Counts: 1 FIRM, 3 SOFT.

For the layer above: none
For the layers below: none found (section plans were not opened).

Checked:
- Header, sections, kinds and balance percentages against days.csv. Focus minutes re-summed.
- Readiness items 1 to 3 re-solved (h(2)=5; 26 and 40.5; p(2)=2.5); 10 minutes in total.
- Day 13 items 1 to 4 re-solved (11, 18, 29; a(4)=7, g(3)=3.5, t(5)=23; T(3)=72, total 63, R(3)=60, R(4)=84; f, g, h, k rules). Timing 5+20+25=50, matching the days.csv budget.
- Day 14: 40 minutes of response plus 10 minutes of unit 2 readiness. Marking load 90 minutes for 30 students.
- Returns (days 41 and 73 to 75), handoffs, models carried, the frame's "Viral Marketing" and puzzle-legend sensitivity notes, and the paper path.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:66, item 3's wrong answer E now cites the observed 60.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:algebra-ii:1": {"docs/courses/algebra-ii/s01.md": "712db2ead9f12fd0"}} -->
