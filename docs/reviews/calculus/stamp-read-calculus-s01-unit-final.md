STATUS: FAIL
Line: unit calculus 01

Read docs/courses/calculus/s01.md in full with its plan_facts output, against the frame (unit 1 row, Seams, readiness, route, devices, cost, practices, trim order), the scope (unit 1 section, earlier-rows table, minutes account, shorter path), days.csv days 1 to 14, the progression rows calc-limits-meaning, calc-limit-techniques and calc-continuity, CUR-CA.1 to CUR-CA.3, APPROACH-MATH, UNIT-PLAN, the math lens, RUBRIC-MATH-HS and DEFAULTS. As found, the plan agrees with the layers above on days, sections, kinds, codes, readiness (day 1, three rows), retrieval days (2, 5, 6, 10) and practices. Every readiness, repair, retrieval and assessment key is correct, and all 13 items cover every clause of the three codes. Two self-contradictions in field 8 were FIRM. Both are fixed, so the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/calculus/s01.md:141 | FIRM | contradicts itself and days.csv | The calculator line says it fits "independent computation on day 13" (days.csv day 13 tools: scientific calculator), then says "use exact arithmetic by hand throughout the assessment". | "use exact arithmetic by hand throughout the assessment" changed to "keep answers exact throughout the assessment" (done) |
| docs/courses/calculus/s01.md:142 | FIRM | contradicts itself | The plan says to use "a board in place of printing or projection" for days 1 to 14, but it also prints plots on days 2, 9 and 10, prints the day 13 paper, and uses the grapher display on days 1, 3, 4, 8 and 9. The frame also budgets printing. | "a board in place of printing or projection" changed to "a board where printing or projection fails" (done) |
| docs/courses/calculus/s01.md:71 | SOFT | exit passable by wording | Item 3's prompt says "grows above every bound" and "swings", which almost names the failures it asks students to name. | Describe each with a table or sketch instead of words. |
| docs/courses/calculus/s01.md:76 | SOFT | prompt gives part away | Item 8 sets u = 11x for the student, so the scale step that error K targets is half done. | Drop "set u = 11x" and let the student choose the substitution. |
| docs/courses/calculus/s01.md:137 | SOFT | missing link | Field 8 gives tool verdicts but no link to a course TOOL-ASKS.md (UNIT-PLAN rule 10). docs/courses/calculus/TOOL-ASKS.md does not exist. | Add the link once the lead makes the file, or write "no asks". |
| docs/courses/calculus/s01.md:142 | SOFT | wording | "The teacher judges all work" sits beside field 7's student self-marking of short items. | "No tool judges student work." |
| docs/courses/calculus/s01.md:28 | SOFT | unclear | "On day 11 each student applies both to a new price rule alone": it is not clear what "both" refers to. | Name the two things, for example "one-sided limits and the value". |
| docs/courses/calculus/s01.md:162 | SOFT | frame ask not answered | The frame asks every unit plan to list the people and places its problems show. The plan does not say it has none. | Add "Problems show no named people or places (a shipping rule and a tank gauge, invented)." |
| docs/courses/calculus/s01.md:160 | SOFT | sources | The plan cites a third-party PDF copy (marksmath.org) as a reference and asks for a browser check of the archive's license, which the frame already states. | Cite the archive section PDF from the source store instead, and drop the redundant license check. |

Counts: 2 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: plan_facts.py prints "code not found" for CUR-CA.1 to CUR-CA.3 and an empty "Standards files:" line, even though curio-math-electives.txt lines 43 to 45 hold them. This is a script lookup issue, not the plan's. Section plans u01-*.md and data/plans/calculus/items.csv do not exist yet, so rule 4 (no reused numbers) cannot be checked against worked examples. The day 1 readiness skeleton table prints "Rule says: retrieval" for the three readiness rows: this is the gate's core count, and the frame and scope say the note is expected.

Checked:
- Day span 1 to 14, sections 1.1 (1 to 4), 1.2 (5 to 9), 1.3 (10 to 14), and kinds (9/2/1/1/1) all match days.csv. The day list matches days.csv word for word, checked by script.
- Readiness check on day 1's last ten minutes: rows, timing (5+17+10+5+3+10=50) and keys (x²−49; branch join value 3; sector 6π, arc 2π) are right. The repairs are right: hole (5,10); arc 4π against area 16π; π/4; θ/2.
- Retrieval days 2, 5, 6 and 10 match the scope and frame, and their keys are right (target 8; hole (9,11/8) and x = 1; (2u+3)/[u(u+3)]; domain [−4,3] and value 5).
- Earlier-course minutes are 10+50+20+30 = 110 of 700, consistent with the scope account.
- Day 13 sitting: 5+2+35+5+3=50 minutes, item budget 7+17+11=35. All keys recomputed: 7; jump 3 and 8; −5/4; 32; 1/12; −1/64; 11; asymptotes 14, +∞ on the left, −∞ on the right; removable, jump, infinite; k = 14; 30 < 50 < 68. Every clause of CUR-CA.1 to CUR-CA.3 has an item. Sections own the items. The teacher-judged items 1, 8, 10, 12 and 13 have look-fors and two samples.
- Day 14 respond: 5+10+12+20+3=50. Marking wording is as UNIT-PLAN requires. Error letters A to P are one each, from memory.
- Goal map covers all 12 teaching days. Practices MP3 and MP6 match the frame's C3 column. The compelling question is the frame's. Field 2 names the carried models (function-table, graph-of-function), tied and withdrawn.
- Tools match days.csv (grapher, function-table, scientific-calculator, grid paper day 2), with instrument ids in data/instruments.csv. Devices are one per pair, with no accounts. Calculators are borrowed (frame cost route). Language goal per section, accommodations and family note (English and Spanish, 18 and over line) are present.
- unitplan.py check calculus: PASS on s01.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s01.md line 141 (field 8, scientific-calculator): "use exact arithmetic by hand" changed to "keep answers exact".
2. s01.md line 142 (field 8, supplies): "a board in place of printing or projection" changed to "a board where printing or projection fails".
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:calculus:1": {"docs/courses/calculus/s01.md": "94d54710647e7790"}} -->
