STATUS: FAIL
Line: unit precalculus 01

I read s01.md in full with its rendered facts, the frame, scope and sequence, all 16 day rows, three owned progression rows, their prerequisites and handoffs, the four named plus parts and the common math guidance. The read found one blocking handoff error in the required day list. The plan's teaching prose places formal limits correctly, but the mandatory copy of day 4 promises limit notation in the wrong course.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:151, days.csv:5 | FIRM | Handoff | Day 4 says “limit notation waits for unit 10.” Both pc-function-analysis and pc-informal-limits place that notation in Calculus. Unit 10 treats limits informally. Editing the copy alone would break the required match. | Change the day 4 note as specified below, then refresh the day list. |
| s01.md:57 | SOFT | Independent asks | Item 4 joins a composite table and a separate graph evaluation in one row. The two answers need independent evidence. | Print 4a for the table and 4b for the graph under item 4, keeping the four minutes and separate marks. |
| s01.md:88 | SOFT | Exit scope | The day 13 exit asks for three restrictions, six composition checks and a graph reading. It repeats most of the day's range in one exit. | Keep the three cases across practice and the exit. Use a single fresh branch choice with both checks and an inverse reading on that same graph for the exit. |

Counts: 1 FIRM, 2 SOFT.

For the layer above: In data/plans/precalculus/days.csv:5 replace “limit notation waits for unit 10” with “unit 10 treats limits informally and Calculus introduces limit notation.” Keep the goal and codes. Separately, the shared facts display labels the OSP rows as Illustrative Mathematics and reports CUR-PC.1 missing. Use the frame's OpenStax Precalculus first edition heading and resolve CUR-PC.1 from the electives file. Reconcile the displayed last-use days with frame lines 34 to 39 by identifying the counting basis. All six agree on grade and retrieval. These display issues are absent from the stored plan.

For the layers below: none

Checked:
- All 16 day rows match word for word. Sections 1.1 to 1.3 have 5, 4 and 7 days. Counts are 10 understanding, 3 application, 1 fluency, 1 check and 1 respond. Retrieval days 1, 2, 6 and 10 account for 25 + 50 + 5 + 5 = 85 minutes. No readiness check. Check 1 revisits analysis, composition and inverses, check 2 revisits restriction.
- All ten fields, MP6 and MP7, graph and table supports through withdrawal, language goals, exit and practice differences, accommodations, error moves, item owners and teaching before assessment. Items 2, 6 and 9 have criteria and contrasting samples. Item 2 requires evidence for each fit.
- Solved the retrieval and assessment cases. The maximum is (0,17), the table triples, the radical requires x ≥ 7 and gives 4 at 15, the table outputs are 29 and 31, the graph gives 6 and the area is 29² = 841 cm². Both splits recover the fourth power and both cube compositions give x. The inverse readings are 13 and −5. The rising inverse is −6 + √(y + 7) for y ≥ −7.
- Day 8 uses a named atmosphere model. Successive 500 m increases lower the listed temperature by 3.25 K each. Checked the tabletop setup, offline pairs, calculator clearing, paper alternatives, adult family note and 16 × 45 × $0.05 = $36.
- Day 15 items take 7 + 5 + 4 + 4 + 4 + 4 + 4 + 3 + 5 = 40 minutes. With 5 + 2 + 3 for opening and handling, total 50. Marking is 30 × 3 = 90 minutes outside class. Parallel response takes 5 + 2 + 18 + 12 + 10 + 3 = 50. Both checker runs printed PASS docs/courses/precalculus/s01.md with no section lines.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:precalculus:1": {"docs/courses/precalculus/s01.md": "28fc3d09ab4374b0"}} -->
