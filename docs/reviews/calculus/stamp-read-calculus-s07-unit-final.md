STATUS: PASS
Line: unit calculus 7

Read docs/courses/calculus/s07.md in full with its facts from data (plan_facts.py), against the frame's unit 7 row and every frame line naming unit 7 (days, end-of-unit evidence, modeling, practices, seams, models carried, cross-subject, sensitivity, check 2), the scope's unit 7 section, earlier-rows table and course-level checks, days.csv days 94 to 102, the progression rows calc-slope-fields-euler and calc-separable-models with one hop to alg2-sequences, alg2-number-e-continuous and alg2-logarithms, CUR-CA.19 and CUR-CA.20 in data/standards/curio-math-electives.txt, and the shared context (APPROACH-MATH, UNIT-PLAN, the math lens, RUBRIC-MATH-HS grade 12 part, DEFAULTS). As found, the plan agrees with the layers above: day span, sections 7.1 (94 to 96) and 7.2 (97 to 102), kinds (understanding 5, application 2, check 1, respond 1), retrieval on days 96 and 97 only, no readiness before the unit, unit 8's readiness in the last ten minutes of day 102, practices MP1, MP4, MP5, the cooling model drafted day 98 and revised day 100 two nights later, the day list word for word. Every worked number and key is right. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/calculus/s07.md:167 | SOFT | field 8 | UNIT-PLAN field 8 asks for a link to the course's TOOL-ASKS.md; the line says "No new tool asks." with no link. | "No new tool asks for [TOOL-ASKS.md](TOOL-ASKS.md)." |
| docs/courses/calculus/s07.md:167 | SOFT | supplies | "Euler tables on days 96 and 101": days.csv day 101 lists only printed slope-field grids; the day 101 table is part of the printed assessment sheet (item 4 headings). | "Euler tables on day 96 (on day 101 the table headings are printed on the assessment sheet)". |
| docs/courses/calculus/s07.md:65-69 | SOFT | item shape | Items 1, 6 and 7 each hold several asks (write, test, explain; two models; equation, capacity, peak count and time). Each part is recorded separately, so evidence stays clean. | None needed; optionally number the sub-asks (a), (b) on the sheet. |
| docs/courses/calculus/s07.md:38 | SOFT | field 3 | Field 3 labels "Builds on" and "Returns" but has no "Leads to" line; the unit 8 hand-on sits inside "Returns". | Rename "Returns." to "Leads to and comes back." |
| docs/courses/calculus/s07.md:36 | SOFT | wording | "Keep unit 6's function graph and retire its rectangles" reads as if riemann-rectangles were withdrawn for good; the frame carries them on into unit 8. | "...and set its rectangles aside until unit 8." |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none found in the unit plan's own reading. Tooling notes (not the plan's fault): plan_facts.py renders CUR-CA.19 and CUR-CA.20 as "code not found" though both lines are in data/standards/curio-math-electives.txt, renders "Standards files: ." empty, and labels the calculus source map "Base text Illustrative Mathematics K-12 (CC BY 4.0)" where the frame's base text is Contemporary Calculus. One plan_facts.py run for calculus s08.md during this read printed Precalculus's unit 8 instead; a rerun printed the right plan (possibly a shared temp file under concurrent reads).

Checked:
- Header, sections, day span and kinds against days.csv and the scope; day list matches days.csv word for word.
- Owned clauses of CUR-CA.19 (write, check, sketch and read slope fields, Euler) and CUR-CA.20 (separable with initial condition, growth and decay, logistic capacity and time of fastest growth) each have an item on day 101; the modeling report is separate, as days.csv day 101 says.
- Arithmetic: retrieval keys (17, 47; ln 3/0.13); day 99 logistic split and P = K/(1 + 3e^(-kt)); item 2 field is y' = y - x with slope -1 at (1,0); item 3 slopes; item 4 Euler table (0.25 and 0.453125, 6 steps, within 8); item 5 y = 5e^(x^2); item 6 models; item 7 counts 270, 450, 675, 900 fit the exact logistic with k = ln 2, peak 675 at hour 2; cooling data halve the excess every 8 minutes (ln values 4.159, 3.466, 2.773; slope -0.0866; 29 C at minute 24); the misses sample (slope -0.052, about 24 C).
- Minutes: days 96, 97, 98, 100, 101 (5 + 37 + 5 + 3, items 37), 102 (5 + 3 + 7 + 22 + 3 + 10) all sum to 50; report revision 25 minutes as the scope says; earlier-course minutes 20 with day 102's check counted in unit 8.
- Teacher-judged items 1 and 3 and the report have look-fors and two samples; items are owned by the section that teaches them (7.1: 1 to 4; 7.2: 5 to 7); nothing assessed before taught; no score from a first-teaching day.
- Goal map rows for all seven teaching days; practice shapes differ from exit shapes.
- Error register one idea per letter; every wrong answer filed under a letter that describes it.
- Tools and supplies against days.csv; device count matches the frame; paper path present; sensitivity (tracer or dating data, fish or bacteria, no illness or disaster).
- APPROACH-MATH fields: progression cited, model tied and withdrawn, kinds, fluency (none new, openings untimed).
- unitplan.py check calculus: PASS on s07.md.

Not checked: section plans, days, items. Also not checked: the carbon-14 source page (nndc.bnl.gov is blocked from this session); the half-life of about 5,700 years matches the accepted value from memory.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:calculus:7": {"docs/courses/calculus/s07.md": "240a3a3b6cfbc901"}} -->
