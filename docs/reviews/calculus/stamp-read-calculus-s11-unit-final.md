STATUS: PASS
Line: unit calculus 11

Read docs/courses/calculus/s11.md in full with its facts from data (plan_facts.py), against the frame (unit 11 row, Days, Practices, Extensions, Devices, Grade 12 calendar, the alg2-polynomial-arithmetic seam row, Where the thread ends, Check 3 row), the scope and sequence (unit 11 section, earlier-rows table, course-level checks, shorter path), days.csv days 145 to 160, the progression rows calc-taylor-polynomials, calc-power-series and alg2-polynomial-arithmetic (one hop to pc-sequences-series-binomial and calc-alternating-ratio), the standards lines CUR-CA.28 to CUR-CA.30, and the binding context (RUBRIC-MATH-HS grade 12 section, math lens, APPROACH-MATH fields, UNIT-PLAN fields and rules, DEFAULTS.md). As found the plan agrees with every layer above, its day list matches days.csv word for word, every worked number and key checks out, and each part fits its 50 minutes. No FIRM fault was found; verdict PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/calculus/s11.md:16 | SOFT | standard wording | UNIT-PLAN rule 15 asks for the standard's verb quoted exactly; the CUR-CA.29 line paraphrases ("Construct", "Estimate", "certify") instead of "Build", "use them to approximate", "bound the error". | Quote the verbs: "Build Taylor and Maclaurin polynomials at a point, use them to approximate values (comparing actual errors), and bound the error with the Lagrange error bound." |
| docs/courses/calculus/s11.md:22 | SOFT | standard wording | Same for CUR-CA.30 ("Determine", "transform") against "Find", "write", "make new series by substitution, differentiation, integration and multiplication by a power". | Quote the outcome's verbs and name the four ways. |
| docs/courses/calculus/s11.md:141 | SOFT | broken link | Links TOOL-ASKS.md, which does not exist in docs/courses/calculus/ (the claim "no new tool requests" itself is fine). | Drop the link or create the course file when a first ask arises. |
| docs/courses/calculus/s11.md:90 | SOFT | exit transfer | Day 145 exit shape poses a question about sine, the hook's own function, and joins two asks; a higher sine term is close to the modeled case. | Build the exit on a new function (for example cos x or exp(2x)) with one ask. |
| docs/courses/calculus/s11.md:55 | SOFT | end-test time | 37 minutes fit, but item 3 (ratio test, radius, two endpoint tests) in 5 minutes and item 6 (two transforms, four endpoint decisions) in 7 are tight for the slower third of 30. | Shift 1 to 2 minutes from item 5 (3 minutes is generous only if 4 is quick) or trim item 1 to two degrees. |
| docs/courses/calculus/s11.md:108 | SOFT | error source | Error C is "met on day 145", but sine's second derivative at zero is 0, so the raw-second-derivative error cannot show on that day's model. | Say "met on day 146" (nonzero center, nonzero second derivative). |
| docs/courses/calculus/s11.md:144 | SOFT | tool job | A basic calculator does not give feedback, and "check unaided" on day 156 reads oddly for a calculator; rule 8 wants one named job per use. | Name the job as "practice" support for computation, and on day 156 "check unaided" with the calculator for arithmetic only. |
| docs/courses/calculus/s11.md:35 | SOFT | carried model | Field 2 lists graph-of-function and function-table as carried; the graph's tie and removal (146, 152) are named, but the table has no unit-level withdrawal day ("Keep the table for comparing errors"). | Name the day the table is withdrawn (for example, day 147's independent comparison). |

Counts: 0 FIRM, 8 SOFT.

For the layer above: none
For the layers below: none from the check (unitplan.py printed no lines for u11 section files). Note for the generator, not the plan: plan_facts.py prints "code not found" for CUR-CA.28 to CUR-CA.30 although data/standards/curio-math-electives.txt holds them (lines 70 to 72), and its source block names "Illustrative Mathematics K-12" as Calculus's base text where the frame names Hoffman's Contemporary Calculus.

Checked:
- Header: days 145 to 157, 13 days, weeks 29 to 32, sections 11.1 (145 to 149) and 11.2 (150 to 157), kinds 7/1/3/1/1 recounted from days.csv.
- Day list against days.csv (kind, goal, codes, note) by script: all 13 rows identical.
- Codes per day, CUR-CA.28 on day 155 only and named as unit 10's; assessed day 156 and respond 157; no readiness check (frame and scope place none); retrieval alg2-polynomial-arithmetic on day 145, ten minutes (5 + 3 + 2), the one count on earlier courses' rows.
- Frame Out list and extensions (e to the i theta look-ahead on 155), practices MP6 (149) and MP7 (145, 153), tools and paper path (15 devices in pairs, no accounts; function-table 146; calculators 147 to 149, 155, 156), cost $29, safety "none special".
- Leads to: check 3 reuses the day 156 record unscored (days 158 to 160 match).
- Math: sin x correction −x³/6; sin(0.6) cubic 0.564, bound 0.6⁴/24 = 0.0054 < 0.006; ∫0..1 exp(−t²): 1 − 1/3 + 1/10 = 23/30, next term 1/42, true error about 0.0198; retrieval (3x − 7)(2x + 11) = 6x² + 19x − 77.
- Key: item 1 P₁ to P₃ at center 4 (1/4, 7/32, 43/192), errors 0.026856, 0.004394, 0.000815 against ln 1.25 = 0.22314355; item 2 cubic 0.7405, bound 0.3⁴/24 = 0.0003375 < 0.0004 (quadratic bound 0.0045 fails); item 3 radius 5, [−11, −1); item 4 five series and intervals; item 5 general terms and indices; item 6 (−4, 4) and [−4, 4) with endpoint reasons. Error letters match the register; every letter A to R is routed on day 157.
- Every clause of CUR-CA.29 and CUR-CA.30 has an item; one extended item (2); teacher-judged items 2, 3, 6 have look-fors and two samples.
- Time: 145 (5 + 4 + 10 + 10 + 8 + 10 + 3), understanding (5 + 14 + 12 + 16 + 3), application and fluency (5 + 17 + 8 + 7 + 10 + 3), sitting (5 + 37 + 5 + 3) with items 7 + 7 + 5 + 8 + 3 + 7 = 37, day 157 (5 + 2 + 5 + 8 + 27 + 3): all 50. Shorter path folds day 151 as the scope does.
- APPROACH-MATH and UNIT-PLAN fields 1 to 10 and the goal map present; family note in English and Spanish; accommodations and language evidence; sources match the source map (CC 10.8 to 10.11, ours 149 and 155 to 157) and the frame's credit line; A-APR.A.1 and A-SSE.A.1a exist in the standards file.
- House rules: no em dashes, "Curio Class" in full, US spelling; 1,534 counted words under the 1,600 cap.
- The CLP-3 page reference is marked reference only and was not opened.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

<!-- read-hashes {"unit:calculus:11": {"docs/courses/calculus/s11.md": "20ab966d8cee2632"}} -->
