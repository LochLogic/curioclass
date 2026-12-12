STATUS: PASS
Line: unit statistics 6

Read cold: docs/courses/statistics/s06.md in full with its facts from data (plan_facts.py), against the frame's unit 6 row and the lines naming it (the hinge, the real-data picks, Check 2), the scope and sequence's unit 6 section and course-level checks, days.csv days 78 to 93, 117, 142 and 149, the progression row stat-sampling-distributions and its one hop alg2-sample-estimates-margin, CUR-ST.11, and the context pages. The verdict as found is PASS. The 11 days (79 to 89), the sections 6.1 (79 to 81) and 6.2 (82 to 89), the kind counts (7, 1, 1, 1, 1), the 10-minute retrieval on day 79, the practices (MP8 day 81, MP5 day 84), the Old Faithful case at n of 10 and 30, the county counter-case, the teacher's coin jar, the tools, supplies and cost ($25) all match the layers above. I reworked every key and they are all correct: √(0.36 × 0.64/144) = 0.04; expected counts 51.84 and 92.16; z = 1.5 giving 0.0668; 14/√49 = 2 with z = −1 giving 0.1587; quadrupled sizes giving 0.02 and 1; 130/30 ≈ 4.33; and 0.99^30 ≈ 0.740, which fits 741 of 1,000. Biases are 0 and 0.03. The day 87 recipe figures (60 durations, mean 3.567, population SD 2.148) check exactly against the published OpenStax 7.5 table. Day 79 adds up to 50 minutes, and so do days 80 to 87, day 88 and day 89. The retrieval key (8 points, then 5) is correct.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/statistics/s06.md:22 | SOFT | rule 4 (numbers reused) | Day 81's worked bias example gives a biased center of 0.36, and the end-of-unit items 1, 3 and 5 use 0.36 as the true fraction and as estimator P's mean. The roles differ, so no answer can be copied, but the number repeats. | "Multiply each estimate by 0.8. Separate the shift in center (bias = 0.32 − 0.40 = −0.08) from the 20% reduction in spread." |
| docs/courses/statistics/s06.md:58 | SOFT | wording | "Analyze all three sampling designs" is unclear because only one design (144 draws) is stated. | "Items 1, 3 and 5 use this catalog; do not carry out the draws." |
| docs/courses/statistics/s06.md:154 | SOFT | sensitivity list | The list names Yellowstone and a warehouse. It leaves out the decal catalog, the US counties, the teacher's coin jar and the recipe homestead. | "Settings include Yellowstone, a warehouse, a decal catalog, US counties, a coin jar and a homestead's recipes." |
| docs/courses/statistics/s06.md:124 | SOFT | field 8 | There is no link to a course TOOL-ASKS.md (UNIT-PLAN rule 10), and the course has no such file. | Add the link once the course's TOOL-ASKS.md exists. |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: Section plans u06-1 and u06-2 do not exist yet, so the exit questions and the wrong worked examples are still to write. plan_facts.py prints "code not found" for CUR-ST.11 (in curio-math-electives.txt line 32) and an empty "Standards files:" path (a script issue).

Checked:
- Header, sections, kinds and weeks against days.csv, the frame and the scope
- Field 2: CUR-ST.11 parts, the limits, the models tied and withdrawn (dot plot 79 to 82, histogram 83 to 85, normal curve 80 to 87), the practices and a language goal for each section
- Field 3: the handoffs, days 93, 117, 142 and 149, and the earlier-course minutes (10, on day 79)
- Field 4: the retrieval only (4 + 3 + 3)
- Field 5: every key reworked, minutes, no item before its teaching day, look-fors and two samples on each judged item, accommodations
- Goal map: 9 teaching days
- Error register
- Response allocation for day 89
- Tools, supplies and cost against days.csv
- Family note
- Sources: Lane, the OpenStax credit lines, the MASS geyser definition, the county file layout; one web check of the recipe data
- Day list
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:statistics:6": {"docs/courses/statistics/s06.md": "9908a09241c8db79"}} -->
