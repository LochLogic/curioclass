STATUS: PASS
Line: unit calculus 3

Read cold: docs/courses/calculus/s03.md in full with its facts from data (plan_facts.py), against the frame (unit 3 row, Seams rows for alg1-quadratic-forms-graphs, geo-volume-formulas and geo-solving-right-triangles, readiness bullet, modeling, sensitivity, devices, course-level checks, cross-subject), the scope's unit 3 section and earlier-rows table, days.csv days 36 to 50, the progression rows calc-rates-motion, calc-related-rates and calc-linearization-limits with one hop to their assumes rows, and the context pages. The day span, sections, kinds (understanding 8, fluency 1, application 3, check 1, respond 1), codes, readiness on day 36, the day 41 retrieval, the modeling task drafted on day 43 and revised on day 45 two nights later, the day 49 sitting and the day 50 respond day all match the layers above. The day list matches days.csv word for word. Every worked number and key is correct (cart s(t) = t^3 - 3t^2 + 6; trough w = 2h, V = 12h^2, 2 dm/min at 2 dm and 4/3 dm/min at 3 dm; items 1 to 9). Every part of CUR-CA.8 to CUR-CA.10 has an item, and each day's minutes add to 50. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/calculus/s03.md:108 | SOFT | check item | Item 8's expected answer is 0, so error N ("zero from one vanishing factor") gives the right answer. Only the shown work can expose N. | Use a product whose limit is not zero, for example lim(x→∞) x sin(29/x) = 29 (rewrite as sin(29/x)/(1/x), 0/0). Keep N as the error. |
| docs/courses/calculus/s03.md:100 | SOFT | check item | Item 5 holds two separate approximations (the root and the exponential), so it has two asks. | Keep one function in item 5, for example the root. Move the exponential case to the day 46 exit. |
| docs/courses/calculus/s03.md:166-170 | SOFT | tools | The verdicts give no one-sentence reason ("grapher ... Partly fits" says why only by implication). There is no TOOL-ASKS.md link, and calculus has no TOOL-ASKS.md. | Add a reason to each verdict, and the line "No asks: calculus has no TOOL-ASKS.md entry for this unit." |
| docs/courses/calculus/s03.md:39 | SOFT | where it sits | "Comes back" leaves out check 1, which samples CUR-CA.10 on day 82 and uses CUR-CA.8 in day 83's extended task (scope, course-level checks). | Add: "Check 1 samples CUR-CA.10 on day 82 and motion (CUR-CA.8) in day 83's extended task." |
| docs/courses/calculus/s03.md:37 | SOFT | wording | "In the math progression and frame seams ... are weak": the progression rows mark no handoff strength, and the frame seams give the treatment only (readiness after a gap). | "The frame seams give both a readiness check after a gap, so these handoffs are weak." |
| docs/courses/calculus/s03.md:158 | SOFT | response allocation | Field 7 does not name the marking time and the response time as such. | Open with: "Marking time: 5 minutes on day 49, plus 120 minutes after class. Response time: 40 minutes on respond day 50, counted once." |
| docs/courses/calculus/s03.md:190 | SOFT | sensitivity | The frame asks each unit plan to list the people and places its problems show. Field 10 gives no such line. | Add: "No named people or places: a designer, a ribbon, a plotter, a cart, containers and a trough." |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below:
- Tooling, not a layer: plan_facts.py renders "CUR-CA.8/9/10: code not found" and an empty "Standards files:" line, although data/standards/curio-math-electives.txt lines 50 to 52 hold all three. It also names the base text as "Illustrative Mathematics K-12" for calculus, where the frame names Contemporary Calculus.
- Section plans: day 38 can hold an R2 repair (10 minutes) plus the Physics retrieval (10 minutes), leaving about 30 minutes for position, velocity, speed and acceleration. The 3.1 section plan should show that this fits.

Checked:
- Header, sections, kinds, weeks and codes against days.csv and the scope; the day list compared field by field with days.csv by script.
- Readiness (day 36, R1 and R2, 2 + 4 + 4 = 10), rule 6 (half of the items serve 3.1), repairs in the openings of days 37 to 39 as days.csv says, the day 41 retrieval, and the earlier-course minutes (60).
- All arithmetic: the hook and day 40 cart; the trough model and rubric (12h^2, 96 = 24h dh/dt, 2 and 4/3); items 1 to 9, including 25 = √(576 + 49), r = h/3 giving h' = -2, 11.02 over and 0.97 under, and the limits 19, 23, 0 and 31/2.
- Coverage of every clause of CUR-CA.8 to CUR-CA.10; teacher-judged items 1, 4, 5 and the report, each with look-fors and two samples; the error letters, one idea each, with wrong answers filed under the matching letter.
- Minutes: day 43 (50), day 45 (50, with the 20-minute revision), day 49 (5 + 37 + 5 + 3, item budget 37), day 50 (50). The report is scored after its revision, two nights after the draft.
- Practices MP2 and MP4 named with tasks; a language goal for each section; the model tied and withdrawn; Out list and extensions (Newton's method, 1 to the infinity once) as in the frame; contexts invented for practice, ladder without falls.
- APPROACH-MATH unit fields (progression cited, model and its days); unitplan.py check: PASS on s03.md.

Not checked: section plans, days, items. The archive PDF file names in field 10 (the host is not reachable from here).

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:calculus:3": {"docs/courses/calculus/s03.md": "4d2a13ed6d2b3e17"}} -->
