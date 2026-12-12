STATUS: PASS
Line: unit calculus 02

Read docs/courses/calculus/s02.md in full with its plan_facts output, against the frame (unit 2 row, both Seams tables, fluency, practices, devices, models carried, day 36 readiness), the scope (unit 2 section, earlier-rows table, minutes account), days.csv days 15 to 36, the progression rows calc-derivative-definition, calc-derivative-rules, calc-chain-rule-inverses and calc-implicit-differentiation, CUR-CA.4 to CUR-CA.7, APPROACH-MATH, UNIT-PLAN, the math lens, RUBRIC-MATH-HS and DEFAULTS. The plan agrees with the layers above on days, sections, kinds, codes, the seven retrieval days, the day 36 readiness block for unit 3, practices, models and tools. Every key was recomputed and is correct. The 16 items cover every clause the frame names for CUR-CA.4 to CUR-CA.7. No FIRM was found, so the read passes as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/calculus/s02.md:61 | SOFT | tight minutes | The day 35 paper asks for about 43 separate responses in 37 minutes, about 52 seconds each. These include two derivations (items 8 and 9), a written explanation (item 4), three inverse-trigonometric derivations (item 14) and two implicit tangents. A fluent student fits the plan's 10/19/8 budget (about 31 minutes by my count), but a slower student has little margin. | If a class runs over, cut item 7 to tan x and csc x with one exact value. Every clause stays covered. |
| docs/courses/calculus/s02.md:69 | SOFT | item clarity | Item 3's prompt names the formulas (abs, 2/3 power, cube root), but line 63 says to print the drawings "without formulas". The formulas also make the four failures easy to name. | "Print the four graphs only (formulas are for the printer)". |
| docs/courses/calculus/s02.md:70 | SOFT | wording | "Why does having a finite derivative at a force continuity there?" reads badly. | "Why does a finite derivative at x = a force continuity at a?" |
| docs/courses/calculus/s02.md:52 | SOFT | tight minutes | The day 22 retrieval packs four tasks into ten minutes with feedback: a sine sketch, two exact values, three reciprocals and the expansion of sin(x + h). | Drop the reciprocals, which day 22 rebuilds with the quotient rule anyway. |
| docs/courses/calculus/s02.md:157 | SOFT | wording | "The teacher scores each answer" sits beside field 7's student self-marking of short items. | "The teacher verifies and scores each paper." |
| docs/courses/calculus/s02.md:153 | SOFT | missing link | Field 8 has no link to a course TOOL-ASKS.md (UNIT-PLAN rule 10). docs/courses/calculus/TOOL-ASKS.md does not exist. | Add the link once the lead makes the file, or write "no asks". |
| docs/courses/calculus/s02.md:180 | SOFT | frame ask not answered | The frame asks every unit plan to list the people and places its problems show. The plan does not say it has none. | Add "Problems show no named people or places (a tank and volume readings, invented)." |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: plan_facts.py prints "code not found" for CUR-CA.4 to CUR-CA.7 and an empty "Standards files:" line, even though curio-math-electives.txt lines 46 to 49 hold them. This is a script lookup issue. Section plans u02-*.md and data/plans/calculus/items.csv do not exist yet, so rule 4 (no reused numbers) cannot be checked against worked examples.

Checked:
- Day span 15 to 36, sections 2.1 (15 to 19), 2.2 (20 to 25), 2.3 (26 to 30), 2.4 (31 to 36), and kinds (15/4/1/1/1) all match days.csv. The day list matches days.csv word for word, checked by script. Weeks 3 to 8 are right.
- Field 4 opens "Retrieval only:". The seven retrieval days (15, 22, 23, 26, 28, 29, 31) match the scope and frame rows. Keys: 20/3 and 8; quarter-period heights and ±√3/2; 2 and 9/4; (u − 4)² and u² − 4; (e³,3) and 2 ln a + ln b − ln c; the three branch intervals; the conic names. Minutes are 7 × 10 = 70 of 1,100, consistent with the scope account.
- Day 36: 5+8+9+15+3+10=50, ending with unit 3's readiness check on alg1-quadratic-forms-graphs and geo-volume-formulas, as the frame and days.csv place it.
- Day 35 sitting: 5+37+5+3=50, untimed with no timer or speed score (frame fluency bullet). Keys recomputed: 12 and y − 25 = 12(x − 6); −3; slopes 2 and −1, open at −2; 13, −7, 9, 15; 40x⁴ − 3/√x; cos x − x sin x and 17/(x + 17)²; trigonometric values 2 and −2√3; cos x; eˣ; 10x cos(5x² + 7); −1/8; 1/x; 11ˣ ln 11 and 1/(x ln 7); the three inverse-trigonometric derivatives with domains; −5/12 and −3/2 with the radius check; 36x², 72x, −81/y³, 2187/y⁵.
- Section ownership of items matches the day spans. The teacher-judged items 2, 4, 8 and 9 have look-fors and two samples. Error letters A to Q are one each, and each is met before day 35.
- Goal map covers all 20 teaching days. Practices MP7 and MP8 match the frame. The compelling question is the frame's. Models are tied and withdrawn, with the coordinate-plane first used on day 31 as the frame says. Fluency is kept in the openings from day 24, never timed.
- Tools and supplies match days.csv: grapher on days 15, 17, 18, 22, 23, 25 and 32; function-table on day 17; graph-of-function on day 19; coordinate-plane on days 31 and 32; calculator on day 35; grid paper on days 17 and 19; rules sheet on days 20, 21, 24, 26, 27, 30 and 34. Devices are one per pair with no accounts. The source sections per day match the days.csv notes and the frame (2.3 is ours on days 22 and 23). Family note in English and Spanish with the 18 and over line, accommodations and a language goal per section are present.
- unitplan.py check calculus: PASS on s02.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:calculus:2": {"docs/courses/calculus/s02.md": "c20c80894b7be869"}} -->
