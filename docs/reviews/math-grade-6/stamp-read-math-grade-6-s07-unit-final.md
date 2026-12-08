STATUS: PASS
Line: unit math-grade-6 07 (trusted final read)

Read docs/courses/math-grade-6/s07.md in full, cold. I checked it against the frame (unit 7 row, seams lines 45, 64, 70, 74 and 107, cross-subject lines 148, 149 and 155, and the source map), the scope and sequence (unit 7 section, earlier-skills ledger, course-level checks, assessment records), the days.csv rows for days 119 to 143, the progression rows m6-negative-numbers, m6-order-absolute-value, m6-inequalities, m6-four-quadrants and m6-gcf-lcm with their assumed rows, and the focus categories. As found, the plan agreed with the layers above on day span, sections, kinds, codes, assessed days, minutes and focus arithmetic (707 of 890 minutes, 79.4 percent, which checks out). Every worked number, key and wrong answer is correct. There were three FIRM faults. Field 4 said day 119 holds no task, but days.csv, the scope and the frame all put a ten-minute m4-factors-multiples retrieval there. Two goal-map rows contradicted the plan's own exits: the day 126 row described a debt exit, but E126 uses elevations, and the day 136 row said "recognize, picks from listed factors", but E136 asks students to produce and justify. All three are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/s07.md:41 | FIRM | contradicts layer above | Day 119 row said "No added task here" and that m4-factors-multiples was "used earlier this year". But days.csv day 119, scope lines 40 and 95 and frame lines 45 and 74 place a ten-minute unmarked m4-factors-multiples retrieval in day 119's last ten minutes, last used in grade 5. | Row rewritten: retrieval, no readiness check, last used in grade 5, in day 119's last ten minutes (course-level day, outside the unit), naming the days.csv task. Misses carry to day 136's rebuild. Done. |
| docs/courses/math-grade-6/s07.md:136 | FIRM | plan contradicts itself | The goal-map exit shape for day 126 said "Explains why a new larger debt can have a smaller balance", but E126 is a signed-elevation, closest-to-reference task. | Exit shape now reads "Separates signed order from distance to a reference level for new signed elevations and names the closest". Done. |
| docs/courses/math-grade-6/s07.md:145 | FIRM | plan contradicts itself | The goal map gave day 136 the exit kind recognize ("Picks the GCF of a new pair from listed factors"), but E136 asks students to show rectangles and justify that no greater width works (produce, with no listed factors). | Verb is now "identify and justify", kind produce, and the shape reads "Shows the greatest shared rectangle width for a new pair of areas and justifies that no greater width works". Done. |
| docs/courses/math-grade-6/s07.md:50 | SOFT | claim about next unit | "Day 143 rebuilds equal-sized groups using paper counters", but days.csv day 143 supplies a printed scaled bar-graph card and no counters. | Change to "Day 143 rebuilds the scale on a printed scaled bar-graph card." |
| docs/courses/math-grade-6/s07.md:182 | SOFT | assessment design | Students mark F1 to F9 against the projected key on day 140, then revise them on day 141 before the only score. The scored revision follows sight of the key. | Keep the day 140 key with the teacher (hands-up by item only), or score the first attempt and record the revision separately. |
| docs/courses/math-grade-6/s07.md:183 | SOFT | time | E141 gets two minutes, shared with recording next steps. That is tight for a changed card plus a written explanation. | Take two minutes from the 25-minute F1 to F9 revision and give E141 four. |
| docs/courses/math-grade-6/s07.md:238 | SOFT | exit fit | E126 measures order versus magnitude with elevations, so the day goal's debt and balance clause is not checked at the exit (practice covers it). | Optionally add a balance pair to E126 or to a later exit. |
| docs/courses/math-grade-6/s07.md:305 | SOFT | time | Day 136 fits a ten-minute retrieval and the first GCF model into ten model minutes by borrowing practice time. It works, but "Retrieval uses model time" (U6) does not quite describe it. | Say "five model and five practice minutes" in U6 for day 136. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none found in the unit plan read (section plans, days and items not opened).

Checked:
- Day span 120 to 141, the six sections and their days, kinds (12/1/6/2/1), codes per assessed day, and assess flags (130 mid, 139 and 140 end, 141 readiness) against days.csv.
- Focus counts recomputed from the days.csv minute splits: 15 of 18 lessons, 707 of 890 minutes.
- Retrieval days 120, 131 and 136 and the day 119 retrieval against the scope ledger and frame; day 141 readiness 4 + 6 = 10 minutes.
- Every key worked by hand: M1 to M7, P1a to P1c (quadrants, reflections, AB 6, BC 3.5, tree 2, edging 19, area 21), F1 to F9 (GCF 24, LCM 24, 18(3 + 5)), E120 to E138, all twenty E141 cards, error-register examples and R1/R2.
- Minute budgets: day 130 (5 + 40 + 5), day 139 (5 + 12 + 15 + 18), day 140 (5 + 40 + 5), day 141 (5 + 25 + 8 + 2 + 10) and ordinary days.
- Limits against the standards and progression rows: GCF to 100, LCM to 12, no signed arithmetic, axis-aligned distance only, inclusive boundaries per the m6-inequalities note.
- Sensitivity: fictional balances only, family note avoids family money. Cross-subject thermometer and map leans. Supplies and tools: paper only, no digital tool.
- MP2 and MP6 placements against the frame. Course-level day 159 return against the scope.
- unitplan.py check before and after the fixes.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Field 4, day 119 row: replaced with the ten-minute m4-factors-multiples retrieval from days.csv (last used in grade 5), feeding day 136.
2. Goal map, day 126: exit shape rewritten to match E126.
3. Goal map, day 136: verb "identify and justify", exit kind produce, and an exit shape that matches E136.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-6:7": {"docs/courses/math-grade-6/s07.md": "29b8d52365f93bab"}} -->
