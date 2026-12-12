STATUS: PASS
Line: unit statistics 2

Read cold: docs/courses/statistics/s02.md in full with its facts from data (plan_facts.py), against the frame's unit 2 row, Seams, Models carried, Cross-subject (HS-ESS3-5), Real data and Course-level checks lines; the scope and sequence's unit 2 section, earlier-rows table and minutes account; days.csv days 18 to 30; the progression rows stat-correlation-regression and stat-residuals-transformations with their assumed rows (alg1-scatter-linear-models, alg1-correlation-causation, alg2-combining-functions-models, alg2-logarithms); CUR-ST.4 and CUR-ST.5. The plan agrees with the layers above: days 18 to 30, sections 2.1 (18 to 23) and 2.2 (24 to 30), 7 understanding, 1 fluency, 3 application, check day 29, respond day 30; retrieval on days 18, 19 and 25 (no readiness check, as the rule gives); review days 18 and 19 plus the day 25 retrieval make 110 earlier-course minutes, matching the scope; practices MP7 days 19 and 25, MP4 days 23 and 28; tools and supplies by day match days.csv; printing about $29; makes and models removed. Every worked number checks: retrieval keys; delivery r = 0.8 (z products 0.8 each, 3.2/4), slope 1.6, intercept 18.4, residuals and SSE 57.6 against 72, prediction 29.6; the printing fits 8.80 + 2.62x, 6.94 + 2.67x and 11.64 + 2.00x and residuals 16.10 and 2.60 (recomputed); mosaic fit -27 + 28x with residuals 8, -4, -8, -4, 8, side 1 + 2x and 169 tiles; lights 4 x 3^x and time 60/x. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/statistics/s02.md:63 | SOFT | item form | Items 1a, 1b, 1c and 3b each bundle several asks; scored by part, but not "one ask" per item. | Split into lettered sub-rows with one ask each (for example 1a into roles and description, r from z products, r and r squared read, cause). |
| docs/courses/statistics/s02.md:53 | SOFT | time | The delivery item (plot, description, ten z-scores and five products, r, r squared, fit, residuals and SSE, coefficients, two predictions) needs about 16 of its 17 minutes by my estimate; no slack. | Print the z-scores for x, so students form only the products. |
| docs/courses/statistics/s02.md:69 | SOFT | item clarity | 3c's key "log3 4 + x" depends on the day 25 tripling idea; a student who tries a decimal value needs a change of base, which Algebra II leaves to Precalculus. | Add to the item "leave log3 4 exact". |
| docs/courses/statistics/s02.md:112 | SOFT | teacher load | About 120 minutes of marking between day 29 and day 30 for a teacher with no prep time. | Have students self-mark the key-judged parts (1b, 3a, 3c) against the key in the opening of day 30. |
| docs/courses/statistics/s02.md:121 | SOFT | tools | The tool verdict "All fit" has no link to the course's TOOL-ASKS.md (rule 10). | Add "Asks: docs/courses/statistics/TOOL-ASKS.md (to write)." |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: u02-2's day 25 must not use 4, 12, 36 or a base-three pattern of the same shape in its worked "undo a fitted log with powers of three" practice (rule 4 against item 3c). The u02-1 day 20 and 21 worked examples must avoid the delivery pairs and the line 22 + x.

Checked:
- Day span, sections, kinds and counts, assess days, the day list against days.csv (unitplan.py PASS).
- Field 4 "Retrieval only" with the three retrieval rows on the days days.csv names; timing sums (day 18: 5 + 10 + 30 + 5; days 19 and 25: 10 + 35 + 5).
- Every day 29 key recomputed (the printing fits by least squares); error letters match their wrong answers; teacher-judged items 1a, 1c, 2 and 3b have look-fors and two samples.
- Each part of CUR-ST.4 and CUR-ST.5 taught before day 29 and assessed on it; the frame's "Out" list kept (one predictor, power fit an extension only).
- Minutes on earlier rows (110) against the scope; practices; language frames and home language; check accommodations and language evidence.
- Tools, devices, paper path, cost, sensitivity (vehicle classes, no product names, climate series as measured data); family note in English and Spanish.
- Sources: base credit line, Lane chapter 14 and 16 pages with their credit, EPA test-car data, census counts, Mauna Loa annual means through 2024, Ezekiel (1930) stopping data.
- unitplan.py check statistics: PASS on s02.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:statistics:2": {"docs/courses/statistics/s02.md": "7ccdda9040d6080d"}} -->
