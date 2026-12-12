STATUS: PASS
Line: unit calculus 4

Read cold: docs/courses/calculus/s04.md in full with its facts from data (plan_facts.py), against the frame (unit 4 row, Seams rows for alg1-vertex-form-max-min, geo-modeling-objects-density, alg2-factors-zeros-graphs and alg2-rational-functions, the Precalculus seams, readiness bullet, modeling, devices, course-level checks, cross-subject), the scope's unit 4 section and earlier-rows table, days.csv days 50 to 66, the progression rows calc-mean-value-extrema, calc-concavity-sketching and calc-optimization with one hop to their assumes rows, and the context pages. These all match the layers above:
- the day span, sections and kinds (understanding 8, fluency 2, application 3, check 1, respond 1) and the codes;
- the day 50 readiness check of four items, and the retrievals on days 51 and 59;
- the garden design, drafted on day 61 and revised on day 63 two nights later;
- the day 64 sitting with the justification item, and the day 65 respond day with unit 5's check.
The day list matches days.csv word for word. Every number is correct: the hook, the box (4(x^3 - 64)/x^2, cube area 96), the garden (10 by 15 for 150, then 8 by 18 for 144 under the 8 m limit) and items 1 to 8. Every clause of CUR-CA.11 to CUR-CA.13 has an item. All minutes add to 50. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/calculus/s04.md:89-98 | SOFT | field shape | One cell holds the item, the answer and the wrong answers, where field 5 puts them in separate columns (item; answer; wrong answers). This makes the key harder to read at a glance. | Split the cell into "The item", "Answer" and "Wrong answers (error)" columns. |
| docs/courses/calculus/s04.md:96-97 | SOFT | check item | Items 6 and 7 are sketches that are "accepted when correctly scaled". That is a teacher's judgment, but they have no two sample answers. | Add Meets/Misses lines. For example, item 7 meets: "q' is the line through (0,8) with slope -4; q opens down through the origin with vertex (2,8)". It misses: "q' drawn through the origin" (N). |
| docs/courses/calculus/s04.md:43, 71, 150-152 | SOFT | facts in data | These lines restate days.csv facts in the written plan: the day 50 note, the day 64 goal, the respond day and the day length. UNIT-PLAN "Facts live in data" says to cut them. | Cut the quoted note and goal and the three bullets. The generated facts already show them. |
| docs/courses/calculus/s04.md:162-166 | SOFT | tools | The verdicts give no one-sentence reason, and there is no TOOL-ASKS.md link (calculus has none). | Add a reason to each verdict, and the line "No asks: calculus has no TOOL-ASKS.md entry for this unit." |
| docs/courses/calculus/s04.md:37 | SOFT | wording | "In the math progression, the three day 50 rows are weak after a gap": the progression marks no handoff strength. | "The frame seams give the three day 50 rows a readiness check after a gap, so these handoffs are weak." |
| docs/courses/calculus/s04.md:50 | SOFT | readiness item | R4 checks only that a fixed area is rewritten as a length. It does not touch the design-under-constraint or units side of geo-modeling-objects-density beyond the unit label. | Make it a design constraint with units, for example "A tile must cover 42 cm² and be at most 12 cm long: write the length in terms of the width w and give the allowed widths" (42/w, 3.5 ≤ w). |
| docs/courses/calculus/s04.md:154-156 | SOFT | response allocation | Field 7 does not name the marking time and the response time as such. Day 65's minutes are listed but their sum is not shown. | "Marking time: 5 minutes on day 64, plus 150 minutes after class. Response time: 40 minutes on respond day 65, counted once. 5 + 7 + 10 + 15 + 3 + 10 = 50." |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below:
- Tooling, not a layer: plan_facts.py does not find CUR-CA.11 to CUR-CA.13, although data/standards/curio-math-electives.txt holds them (lines 53 to 55). It also names "Illustrative Mathematics K-12" as the base text.
- Section plan 4.1: day 51 can hold the R1 and R2 repair (10 minutes) and the 10-minute Precalculus retrieval beside the hook and the critical-point teaching. The section plan should show the minutes fit.

Checked:
- Header, sections, kinds, weeks and codes against days.csv and the scope; the day list compared field by field with days.csv by script.
- Readiness on day 50: four items in 1 + 1 + 1 + 3 + 2 + 2 = 10 minutes. Rule 6 holds (two of four items serve 4.1), with later items rechecked on days 55 and 59. Repairs fall in the openings of days 51 to 53, as days.csv says. The retrievals on day 51 (pc-function-analysis, pc-trig-equations: π/6, 5π/6, π/3, 5π/3) and day 59 (2x^2 + 256/x). Earlier-course minutes: 70.
- All arithmetic: the hook (3,25) and (4,24); the box derivative and the area 96; the garden (3x + 2y = 60, 150 m², then 144 m² at x = 8). Items: values 8, 0, 13; average 19 at t = 6; π/2, 3π/2, π, 2π; f' zeros at -7 and 1; h = x^3 - 108x with (-6,432) and (6,-432); p' = 2x + 2 and p'' = 2; q = 8x - 2x^2 with vertex (2,8); the panel 9 by 6 with area 54.
- Item owners by section, MP1, MP3 and MP4 tags matching the frame, and teacher-judged items 1, 2, 4, 8 and the report, each with look-fors and two samples. The error letters hold one idea each, with wrong answers filed under the matching letter.
- Minutes: day 61 (50), day 63 (50, with the 20-minute revision), day 64 (5 + 37 + 5 + 3; the item budget 6 + 5 + 3 + 4 + 5 + 3 + 3 + 8 = 37), day 65 (50).
- A language goal for each section; the model tied and withdrawn; the Out list (no proofs, asymptotes as an extension, one variable); devices only on day 57, one per pair with no account; grid paper on days 57, 58 and 61. Contexts are invented for practice, with no named people or places.
- APPROACH-MATH unit fields; "Returns" days 70, 82, 83 and 120 checked against days.csv and the scope. unitplan.py check: PASS on s04.md.

Not checked: section plans, days, items. The archive section files named in field 10 (the host is not reachable from here).

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:calculus:4": {"docs/courses/calculus/s04.md": "be8ae32718f824ec"}} -->
