STATUS: PASS
Line: prog math 9
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 28 grade 9 (Algebra I) rows in full, with the grade 6 to 8 rows they assume and the Geometry and Algebra II rows they hand on to; the high school Common Core codes they claim (N-Q, N-RN, A-SSE, A-CED, A-REI, F-IF, F-BF, F-LE, S-ID); `progression.py check math` (0 failures); the latest Codex read v114 and the fixes merged since.

Verdict: Algebra I places each claimed code once, with partial marks (~) where Geometry or Algebra II finishes the work, and the lettered parts the checker requires are named. The course order is sound: data, linear equations and inequalities, systems, functions, linear against exponential, quadratics by patterns, forms and graphs, then solving by factoring, completing the square and the formula, with real solutions only (complex roots are Algebra II's, in alg2-quadratics-complex-solutions). Every assumes resolves to a grade 6 to 8 row and every hands_on is picked up.

Earlier findings: v114's nine FIRM rows. Four touch the rows' own text or codes and are SOFT here, because each lettered part already has its owner and the statements are imprecise rather than false at the level the row teaches: the parent codes S-ID.B.6 and A-REI.B.4 carried in full while parts a and b finish in Algebra II (an owner call on bookkeeping), "barely moves the median and IQR", a two-intercept graphing method that misses lines through the origin and vertical lines, and a growth sentence that credits grade 9 with choosing a display, which grade 6 already does. The partial codes for exponential construction in units 2 and 4 and the inverse-function ownership in the Algebra II plan are course items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | alg1-scatter-linear-models, alg1-quadratic-equations-reasoning | SOFT | standards bookkeeping | parents S-ID.B.6 and A-REI.B.4 are marked full while S-ID.B.6a (quadratic fit) and A-REI.B.4b (complex roots) finish in Algebra II | owner call: mark the parents ~ here and full in alg2-combining-functions-models and alg2-quadratics-complex-solutions, or keep the convention and say so in the notes | algebra-i s03.md:21, s07.md:20 |
| data/progressions/math.csv | alg1-center-spread | SOFT | content precision | "one extreme value barely moves the median and IQR" is not always true | "the median and IQR resist one extreme value far more than the mean and standard deviation do; compare them on the same data" | none |
| data/progressions/math.csv | alg1-linear-equation-graphs | SOFT | content precision | the intercept method and y = mx + b miss Ax + By = 0 and x = c | add: "When both intercepts are at the origin, plot a second point; x = c is a vertical line with no slope-intercept form." | none |
| data/progressions/math.csv | alg1-data-displays | SOFT | ladder | the growth sentence credits grade 9 with choosing a display and reading shape, both grade 6 work | "Retrieve display choice and shape from grade 6; the grade 9 advance is comparing distributions with center and spread in context (S-ID.A.2, A.3)" | none |
| data/progressions/math.csv | alg1-exponential-functions and the unit 2 and 4 rows | SOFT | partial codes | F-LE.A.2 (linear case) and F-BF.A.1a are taught in units 2 and 4 before this row "starts" them | add ~F-LE.A.2 and ~F-BF.A.1a to the rows that own units 2 and 4 | none |

For the lower layers:
- docs/courses/algebra-ii/s03.md:21, :96, frame.md:110; docs/courses/algebra-i/frame.md:142 | F-BF.B.4a: the rows mark it partial in Algebra I and finish it in Algebra II; make both frames and the day 68 assessment agree.
- docs/courses/algebra-i/s05.md:212, :68, :75 | day 92 asks for a continuous hand-graph of 18(0.5)^t; the row limits construction to integer inputs. Plot integer points and read a supplied curve.
- docs/courses/algebra-i/frame.md:129 | the scatter-plot model is reused in unit 4; the model table should say so.

Counts: FIRM 0. SOFT 5. Lower-layer items 3.

<!-- read-hashes {"prog:math:9": {"data/progressions/math.csv#9": "37038c5d8d2e7bea"}} -->
