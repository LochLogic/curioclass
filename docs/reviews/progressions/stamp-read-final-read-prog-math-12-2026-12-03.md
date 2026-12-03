STATUS: PASS
Line: prog math 12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 77 grade 12 rows in full (Precalculus 25, Statistics 21, Calculus 31), with the Algebra I, Geometry and Algebra II rows they assume; the (+) Common Core codes and the CUR-PC, CUR-ST and CUR-CA outcomes in data/standards/curio-math-electives.txt; `progression.py check math` (0 failures); the latest Codex read v104 and the fixes merged since.

Verdict: Each (+) code and part and each Curio Class elective outcome has one owner. Precalculus closes what Algebra II left (F-BF.B.4b to d, complex zeros, the vector and matrix (+) cluster, polar and parametric forms), Statistics runs description, design, probability and inference in a sound order, and Calculus builds limits, derivatives, integrals, differential equations and series. Calculus states its route: Precalculus first, with named bridge lessons for a student coming straight from Algebra II. Every assumes resolves.

Earlier findings: v104's thirteen FIRM rows. Seven touch row text and are SOFT below. Each is a precision gap at the edge of a correct statement, not a false core claim: the cotangent at π/2, polar intersections at the pole, what a partial-sum table can show, a line against a segment, a whole hyperbola against one branch, the sampling assumptions behind a shrinking spread, and the time against the size of fastest logistic growth. The vector notation follows N-VM.A.1's own symbols; the day 86 phrasing is a plan item. The Old Faithful slope case, the bridge-lesson route when unit 9 is dropped, the day 117 z interval and the day 34 bias direction are frame, scope and plan items, listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | pc-trig-graphs | SOFT | content precision | cotangent "as the reciprocal of tangent" loses its zeros where tangent is undefined | "cotangent as cos/sin (the reciprocal of tangent where tangent is defined and nonzero; cot(π/2) = 0)" | precalculus frame.md:123, calculus frame.md:71 |
| data/progressions/math.csv | calc-polar-calculus | SOFT | content precision | intersections as a trigonometric equation miss the pole and other names for one point | "(... a trigonometric equation, plus a check of the pole and of points with other polar names)" | none |
| data/progressions/math.csv | pc-sequences-series-binomial | SOFT | content precision | a finite table cannot show unbounded growth | "a partial-sum table ... suggests that some grow without bound and some do not; Calculus proves which" | precalculus frame.md:129, day 146 |
| data/progressions/math.csv | pc-parametric | SOFT | standard wording | CUR-PC.12 asks for a line; the row says segment | "a line (all real t) and a line segment (t restricted)" | days.csv:128 |
| data/progressions/math.csv | pc-conics | SOFT | content precision | "difference of distances ... constant" gives one branch if signed | "the absolute difference of distances from the foci is constant (both branches)" | days.csv:139 |
| data/progressions/math.csv | stat-sampling-distributions | SOFT | content precision | spread shrinks and shape nears normal only for independent random samples | add "for independent random samples (or a random sample under 10% of the population)" | day 83 |
| data/progressions/math.csv | calc-separable-models | SOFT | standard wording | CUR-CA.20 asks for the time of fastest growth; the row stops at P = K/2 | "read ... the fastest growth at P = K/2 and find when it happens from the solution" | calculus frame.md:112, day 99 |

For the lower layers:
- docs/courses/statistics/frame.md, scope-and-sequence.md, day 144 | slope inference needs a random sample or randomized experiment; successive Old Faithful eruptions are dependent. Use them for description and pick an inference case that meets the frame's own condition.
- docs/courses/precalculus/frame.md:120 | F-BF.B.4 and 4a are Algebra II's (begun in Algebra I), not Algebra I's.
- docs/courses/precalculus/frame.md, calculus frame | when the whole class takes the shorter route without unit 9, keep the Calculus bridge lessons for students straight from Algebra II.
- docs/courses/statistics/scope-and-sequence.md:94, frame.md:177, day 117 | the z interval for a mean is a worked bridge; independent construction is the owned t procedure (owner call).
- data/plans/statistics/days.csv:35 | nonresponse bias has a direction only when the pattern of who responds is known.
- data/plans/precalculus/days.csv:87 | |v| and ||v|| name the magnitude, not the vector.

Counts: FIRM 0. SOFT 7. Lower-layer items 6.

<!-- read-hashes {"prog:math:12": {"data/progressions/math.csv#12": "24aca0e0cb176e15"}} -->
