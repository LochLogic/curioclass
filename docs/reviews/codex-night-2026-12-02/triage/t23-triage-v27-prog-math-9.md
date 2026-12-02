STATUS: DONE
Source: _scratch\codex-night\reports\v27-prog-math-9.md
Counts: align 9, owner 1, stale 0, disagree 0.

### 1. data/progressions/math.csv:240 alg1-inverse-functions | owner | standards

Why: Algebra I assesses a linear inverse on day 82 (docs/courses/algebra-i/s04.md:59). Algebra II assesses both a scaled cube and a rational function on day 68 (docs/courses/algebra-ii/s03.md:96), but the progression assigns the parent and part a to grade 9 and counts grade 11 as a contributor (data/progressions/math.csv:240,289).

Edit: data/progressions/math.csv:240 (alg1-inverse-functions, standard) | `F-BF.B.4; F-BF.B.4a` | `~F-BF.B.4; ~F-BF.B.4a`

Edit: data/progressions/math.csv:289 (alg2-rational-exponents, standard) | `N-RN.A.1; N-RN.A.2; ~F-BF.B.4a` | `N-RN.A.1; N-RN.A.2; F-BF.B.4; F-BF.B.4a`

Edit: data/progressions/math.csv:240 (alg1-inverse-functions, notes) | `Limits: linear functions in the base text; the standard's own examples, 2 times x cubed and (x + 1)/(x - 1), are taught on Algebra II unit 3's applying day (alg2-rational-exponents), so F-BF.B.4a is whole across the two courses.` | `Limits: grade 9 supplies linear evidence for F-BF.B.4 and F-BF.B.4a. In Algebra II unit 3, alg2-rational-exponents completes the core inverse work with the standard's nonlinear examples, 2 times x cubed and (x + 1)/(x - 1).`

Edit: data/progressions/math.csv:289 (alg2-rational-exponents, notes) | `Contributes to F-BF.B.4a, which alg1-inverse-functions owns: one applying day on inverses of nonlinear functions, where the cube root undoes cubing (solve 2 times x cubed = c for x and write the inverse), using rational exponents, and one simple rational inverse, (x + 1)/(x - 1), found by solving f(x) = c with unit 2's rational equations; this covers both of the standard's own examples that Algebra I leaves out.` | `Grade 9 supplies linear inverse evidence in alg1-inverse-functions. Grade 11 teaches the nonlinear cases on day 57 and completes the core work for F-BF.B.4 and F-BF.B.4a with the day 68 assessment. Students use rational exponents to solve 2 times x cubed = c and write its inverse. They also solve f(x) = c for the rational function (x + 1)/(x - 1) using unit 2's rational equations. Precalculus pc-inverse-functions owns parts b through d.`

Edit: data/progressions/math.csv:309 (pc-inverse-functions, notes) | `the parent and part a stay with alg1-inverse-functions, which found inverses of linear functions, and Algebra II met the cube root as an inverse.` | `grade 9 supplies linear evidence in alg1-inverse-functions, and grade 11 completes the core parent and part a in alg2-rational-exponents with scaled-cube and rational inverses.`

Ripple: data/progressions/math.csv:309, docs/courses/algebra-i/frame.md:142, docs/courses/algebra-i/scope-and-sequence.md:184, docs/courses/algebra-ii/frame.md:110, docs/courses/algebra-ii/scope-and-sequence.md:21,68,119, docs/courses/algebra-ii/s03.md:21,26,96,192, data/plans/algebra-ii/days.csv:58, docs/courses/precalculus/frame.md:120. Day and source tables also repeat the two code labels for the linear work: docs/courses/algebra-i/s04.md:170-172,175-176, data/plans/algebra-i/days.csv:78-80,83-84,109,111, data/plans/algebra-i/source-map.csv:87-88,113,115. Earlier progression records and review quotations: data/progressions/parts/math-hs.csv:17, data/progressions/parts/math-hs-edges.md:56, docs/reviews/progression-math-2026-11-13.md:43, docs/reviews/progression-math-stitch-2026-11-13.md:62, docs/reviews/progression-math-reconcile-2026-11-13.md:77, docs/reviews/frame-algebra-i-2026-11-14.md:175, docs/reviews/frame-algebra-i-codex-rerun-2026-11-14.md:210, docs/reviews/frame-algebra-ii-codex-2026-11-14.md:70, docs/reviews/frame-algebra-ii-codex-rerun-2026-11-14.md:171, docs/reviews/frame-geometry-codex-2026-11-14.md:70, docs/reviews/frame-geometry-codex-rerun-2026-11-14.md:158, docs/reviews/codex-write-algebra-ii-s03-2026-11-16.md:11, docs/reviews/consolidation/step4-E/skel-drift.csv:11, docs/reviews/consolidation/step4-E2/census.csv:34, docs/reviews/consolidation/step4-E2/hand-list.csv:452, docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:6902.

Options: Keep grade 9 as the named owner and document Algebra II's nonlinear contribution, or give grade 11 ownership of the core parent and part a while grade 9 records its linear contribution. Both options keep parts b through d in Precalculus and use the existing lessons.

Recommend: Give grade 11 ownership because its day 68 assessment supplies the last required evidence.

### 2. data/progressions/math.csv:244 alg1-quadratic-patterns | align | content

Why: For y = x² at inputs 0, 1, 3, 6, the second differences are 7 and 19. With equal spacing a line has second difference zero, and the unit already requires equal spacing and a construction to justify the rule (docs/courses/algebra-i/s06.md:128,186).

Edit: data/progressions/math.csv:244 (alg1-quadratic-patterns, notes) | `Build quadratic functions from growing visual patterns, area situations (rectangles with a fixed perimeter) and falling or thrown objects, and recognise quadratic change in a table (second differences constant), comparing it with linear and exponential change.` | `Build quadratic functions from growing visual patterns, area situations (rectangles with a fixed perimeter) and falling or thrown objects, and compare quadratic change with linear and exponential change. For equally spaced inputs, a quadratic with a nonzero squared-term coefficient has a constant, nonzero second difference. In a finite table this supports a quadratic model. Use the construction or context to justify the rule.`

Ripple: data/progressions/parts/math-hs.csv:21, docs/courses/algebra-i/frame.md:144, docs/courses/algebra-i/s06.md:94.

### 3. docs/courses/algebra-i/s02.md:228 alg1-equation-reasoning | align | content

Why: At three hours the time charge is 21 dollars and the rate is 7 dollars per hour. The next sentence in the key already gives the correct units for both factors (docs/courses/algebra-i/s02.md:228).

Edit: docs/courses/algebra-i/s02.md:228 | `7h is the hourly cost and 12 the fixed cost.` | `7 is the hourly rate in dollars per hour, 7h is the total time charge in dollars for h hours, and 12 is the fixed charge in dollars.`

Ripple: none.

### 4. data/progressions/math.csv:234 alg1-scatter-linear-models | align | handoff

Why: Algebra I refits lines on days 79 and 80 and fits an exponential to supplied population data on day 104 (docs/courses/algebra-i/s03.md:27 and docs/courses/algebra-i/s05.md:88). Algebra II already compares linear, quadratic and exponential fits in unit 5 (docs/courses/algebra-ii/s05.md:23,78).

Edit: data/progressions/math.csv:234 (alg1-scatter-linear-models, notes) | `Limits: linear fits here; fitting exponential and quadratic functions to data (S-ID.B.6a) is started in Alg1.4 and Alg1.5 and completed in grade 11 (alg2-combining-functions-models).` | `Unit 3 begins fitting with lines. Unit 4 reuses linear fits. Unit 5 fits an exponential model to supplied data. Algebra II unit 5, alg2-combining-functions-models, adds quadratic fitting and completes S-ID.B.6a.`

Ripple: data/progressions/parts/math-hs.csv:11, docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:5626 (review quotation).

### 5. data/progressions/math.csv:228 alg1-equation-reasoning | align | handoff

Why: The receiving rows distinguish unit 2's rational construction and completion of equation reasoning from unit 4's final exponential construction (data/progressions/math.csv:287,294). Both course plans give the same sequence (docs/courses/algebra-i/s02.md:28 and docs/courses/algebra-ii/frame.md:109,111).

Edit: data/progressions/math.csv:228 (alg1-equation-reasoning, notes) | `A-REI.A.1 (explaining steps) and A-CED.A.1 (creating one-variable equations) are completed in grade 11 with rational equations (alg2-rational-equations).` | `Algebra II unit 2, alg2-rational-equations, completes A-REI.A.1 and owns A-CED.A.1. It teaches the rational construction. Unit 4, alg2-logarithms, finishes A-CED.A.1 with equations created from exponential contexts.`

Ripple: data/progressions/parts/math-hs.csv:5.

### 6. data/progressions/math.csv:228 alg1-equation-reasoning | align | standards

Why: Day 23 assigns the linear interpretation to this skill, and day 45 item E7(b) assesses it (data/plans/algebra-i/days.csv:24 and docs/courses/algebra-i/s02.md:94). Recording that contribution leaves part a with Algebra II unit 2 and the parent with Algebra II unit 4 (data/progressions/math.csv:283,295).

Edit: data/progressions/math.csv:228 (alg1-equation-reasoning, standard) | `A-REI.B.3; ~A-REI.A.1; ~A-CED.A.1` | `A-REI.B.3; ~A-REI.A.1; ~A-CED.A.1; ~A-SSE.A.1; ~A-SSE.A.1a`

Edit: data/progressions/math.csv:228 (alg1-equation-reasoning, notes) | `Numbers: rational coefficients and letter coefficients.` | `Numbers: rational coefficients and letter coefficients. Interpret linear terms, factors and coefficients in context. Units 5 and 6 revisit these meanings. In Algebra II, alg2-polynomial-arithmetic owns A-SSE.A.1a and alg2-number-e-continuous owns the parent A-SSE.A.1.`

Edit: docs/courses/algebra-i/frame.md:140 | `Begun here, completed by the later owners named above: A-CED.A.1; A-CED.A.2; A-REI.A.1; N-Q.A.2.` | `Day 23 begins interpreting linear terms, factors and coefficients in context (A-SSE.A.1 and A-SSE.A.1a). Day 45 item E7(b) assesses this work. Algebra II unit 2 completes part a and unit 4 completes the parent. Other codes begun here and completed later include A-CED.A.1, A-CED.A.2, A-REI.A.1 and N-Q.A.2.`

Edit: docs/courses/algebra-i/frame.md:144 | `(starts A-SSE.A.1, A-SSE.A.2, A-SSE.B.3, F-IF.C.8 and F-IF.C.8a, F-BF.A.1 and F-BF.A.1a)` | `(revisits A-SSE.A.1 with quadratic expressions and starts A-SSE.A.2, A-SSE.B.3, F-IF.C.8 and F-IF.C.8a, F-BF.A.1 and F-BF.A.1a)`

Edit: docs/courses/algebra-i/frame.md:144 | `Begun here, completed by the later owners named above: A-SSE.A.1; A-SSE.A.2; A-SSE.B.3; F-BF.A.1; F-BF.A.1a; F-BF.B.3; F-IF.C.8; F-IF.C.8a.` | `Begun here, completed by the later owners named above: A-SSE.A.2; A-SSE.B.3; F-BF.A.1; F-BF.A.1a; F-BF.B.3; F-IF.C.8; F-IF.C.8a.`

Ripple: docs/courses/algebra-i/frame.md:140,144, data/progressions/parts/math-hs.csv:5.

### 7. docs/courses/algebra-i/s03.md:21 alg1-scatter-linear-models | align | handoff

Why: Day 52 explicitly teaches measurement precision and day 58 asks students to justify a rounded prediction (docs/courses/algebra-i/s03.md:148,60). Geometry unit 4 owns the standard in both the frame and the progression (docs/courses/geometry/frame.md:103 and data/progressions/math.csv:264).

Edit: docs/courses/algebra-i/s03.md:21 | `Begin N-Q.A.3 with measured-value rounding on day 52 and sample it on day 58; Geometry unit 5 completes precision.` | `Day 52 begins N-Q.A.3 with measured-value rounding, day 58 samples it, and Geometry unit 4 completes it in geo-solving-right-triangles.`

Edit: docs/courses/algebra-i/frame.md:141 | `N-Q.A.3 (precision) is started in the closing lesson.` | `day 52 begins N-Q.A.3 with measured-value rounding, day 58 samples it, and Geometry unit 4 completes it in geo-solving-right-triangles.`

Ripple: docs/courses/algebra-i/frame.md:141, docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:6901 (review quotation).

### 8. docs/courses/algebra-ii/scope-and-sequence.md:9 alg1-inverse-functions | align | handoff

Why: The progression contains 77 grade 12 rows across three electives and 19 direct grade 9 handoffs to those rows (data/progressions/math.csv:225-252,307-383). The inverse row lists pc-inverse-functions as a receiver, and that receiver lists both Algebra I and Algebra II prerequisites (data/progressions/math.csv:240,309).

Edit: docs/courses/algebra-ii/scope-and-sequence.md:9 | `The progression has no grade 12 math rows.` | `The three grade 12 math electives have progression rows. For example, pc-inverse-functions builds on Algebra I linear inverses and Algebra II nonlinear examples.`

Ripple: docs/courses/algebra-ii/frame.md:10,75,166, data/progressions/parts/math-hs-edges.md:44. Dated records quoting the earlier claim: docs/reviews/progression-math-stitch-2026-11-13.md:5, docs/reviews/progression-math-2026-11-13.md:180,184,204, docs/reviews/progression-math-fixes-2026-11-13.md:32, docs/reviews/frame-precalculus-2026-11-16.md:227,232-233, docs/reviews/frame-statistics-2026-11-16.md:149.

### 9. docs/courses/algebra-i/s04.md:184 alg1-function-notation | align | boundary

Why: The progression limits this row to “functions of one real variable” (data/progressions/math.csv:236). Numbered settings preserve the day 63 decision about one output per input in both directions (data/plans/algebra-i/days.csv:64).

Edit: docs/courses/algebra-i/s04.md:184 | `A dispenser has exactly two settings, small and large. It assigns 2 liters to small and 5 liters to large. Is volume a function of setting? Explain, then decide whether setting must be a function of volume.` | `A dispenser has exactly two numeric dial settings. Setting 1 gives 2 liters and setting 2 gives 5 liters. Is volume a function of the dial number? For these two volumes, is the dial number a function of volume? Explain both answers.`

Edit: docs/courses/algebra-i/s04.md:184 | `Both directions work for these two settings because each has a distinct volume. The reason is unique output for each input. Claiming every function must reverse to a function shows P.` | `Yes in both directions. Each dial number gives exactly one volume, and each of these two volumes identifies exactly one dial number. Claiming every function must reverse to a function shows P.`

Edit: docs/courses/algebra-i/s04.md:86 | `Decides whether new setting and volume pairs form a function and explains why` | `Decides whether the pairs of numeric setting and volume form a function in each direction and explains why`

Ripple: none.

### 10. docs/courses/algebra-i/frame.md:28 alg1-data-displays, alg1-center-spread | align | handoff

Why: The grade 7 row names lessons 11 and 18 for population comparison and lessons 12 to 16 for sampling preparation (data/progressions/math.csv:200). Both Algebra I readiness citations omit the two comparison lessons.

Edit: docs/courses/algebra-i/frame.md:28 | `m7-compare-populations (grade 7): IM 7.8, lessons 12 to 15 | Unit 1, alg1-data-displays` | `m7-compare-populations (grade 7), IM 7.8 lessons 11 and 18, with sampling preparation in lessons 12 to 16. | Unit 1, alg1-data-displays`

Edit: docs/courses/algebra-i/frame.md:30 | `m7-compare-populations (grade 7): IM 7.8, lessons 12 to 15 | Unit 1, alg1-center-spread` | `m7-compare-populations (grade 7), IM 7.8 lessons 11 and 18, with sampling preparation in lessons 12 to 16. | Unit 1, alg1-center-spread`

Ripple: data/progressions/parts/math-68.csv:50, docs/reviews/frame-math-grade-7-codex-rerun-2026-11-14.md:154 and docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:6812 (review quotations).

Owner list:

1. Should Algebra I get credit for completing inverse functions when students learn to undo linear rules, or should Algebra II get that credit when students also undo cubic and rational rules? Recommend Algebra II.
