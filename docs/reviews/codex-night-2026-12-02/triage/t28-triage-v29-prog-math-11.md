STATUS: DONE
Source: _scratch\codex-night\reports\v29-prog-math-11.md
Counts: align 10, owner 1, stale 0, disagree 0.

### 1. data/progressions/math.csv:299 alg2-unit-circle-radians | align | content

Why: At −π/2 the terminal point is (0,−1). The unit 6 scoring example already requires clockwise travel for a negative input and scores horizontal and vertical coordinates in that order (docs/courses/algebra-ii/s06.md:125).

Edit: data/progressions/math.csv:299 [alg2-unit-circle-radians, notes] | `: the cosine and sine of an angle are the coordinates of the point it reaches, counterclockwise from (1, 0), for any number of turns and negative angles.` | `. Start at (1,0). Travel counterclockwise for a positive input and clockwise for a negative input, through an arc of length equal to the absolute value of the input. At zero, stay at (1,0). The terminal point is (cos θ, sin θ), including after multiple turns.`

Ripple: data/progressions/parts/math-hs.csv:76.

### 2. data/progressions/math.csv:281 alg2-sequences | align | content

Why: The sequence 1, −2, 4, −8 has a valid ratio of −2. A real exponential with positive base cannot alternate signs, and docs/courses/algebra-ii/s01.md:67 explicitly gives a positive ratio where two spaced terms must determine it.

Edit: data/progressions/math.csv:281 [alg2-sequences, notes] | `Students graph sequences as separate points and see arithmetic sequences as linear and geometric sequences as exponential functions on the integers.` | `Plot the sequence as separate points. Arithmetic sequences are restrictions of linear functions. With a nonzero initial term, a geometric rule with a positive ratio other than 1 extends to a real exponential rule. Ratio 1 gives a constant sequence. Negative ratios are valid for sequences and can alternate signs. With ratio 0, every term after the first is zero.`

Ripple: data/progressions/parts/math-hs.csv:58.

### 3. data/progressions/math.csv:281 alg2-sequences | align | content

Why: The definition excludes the row’s own Fibonacci example. Day 5 teaches a two-seed recurrence, and day 13 asks students to use two earlier terms to obtain each later term (docs/courses/algebra-ii/s01.md:18,64).

Edit: data/progressions/math.csv:281 [alg2-sequences, notes] | `each term from the one before` | `one or more initial values and a rule for obtaining later terms from one or more earlier terms`

Edit: docs/courses/algebra-i/frame.md:84 | `| Unit 4, alg1-function-notation | alg2-sequences (Algebra II (grade 11), unit 1) | Recognize sequences as functions whose domain is a set of integers, sometimes defined recursively (each term from the one before) |` | `| Unit 4, alg1-function-notation | alg2-sequences (Algebra II (grade 11), unit 1) | Recognize sequences as functions whose domain is a set of integers, sometimes defined recursively (one or more initial values and a rule for later terms using one or more earlier terms) |`

Edit: docs/courses/algebra-i/frame.md:92 | `| Unit 5, alg1-linear-vs-exponential | alg2-sequences (Algebra II (grade 11), unit 1) | Recognize sequences as functions whose domain is a set of integers, sometimes defined recursively (each term from the one before) |` | `| Unit 5, alg1-linear-vs-exponential | alg2-sequences (Algebra II (grade 11), unit 1) | Recognize sequences as functions whose domain is a set of integers, sometimes defined recursively (one or more initial values and a rule for later terms using one or more earlier terms) |`

Edit: courses/algebra-ii/u01-1/opener.md:40 | `A recursive rule starts from a given term and builds` | `A recursive rule gives one or more initial terms and builds`

Edit: courses/algebra-ii/u01-1/opener.md:41 | `each term from the one before.` | `each later term from one or more earlier terms.`

Edit: data/closet/words/math.txt:694 | `a rule that defines each term from the one before` | `a rule that uses one or more starting values and defines later terms from one or more earlier terms`

Edit: data/closet/words/math.txt:694 | `una regla que define cada término a partir del anterior` | `una regla que usa uno o más valores iniciales y define los términos posteriores a partir de uno o más términos anteriores`

Ripple: data/progressions/parts/math-hs.csv:58, docs/courses/algebra-i/frame.md:84,92, courses/algebra-ii/u01-1/opener.md:40-41, data/closet/words/math.txt:694, docs/agents/audit/wordwall-picture-review/flags.csv:1708 (audit copy).

### 4. docs/courses/algebra-ii/frame.md:86 alg2-sample-estimates-margin / alg2-experiments-significance | align | standards

Why: The standards file assigns the general multiplication rule to S-CP.B.8 and counting compound events with permutations and combinations to S-CP.B.9 (data/standards/ccss-math-standards.txt:512-513). Geometry owns the first and Statistics the second, and Statistics already checks readiness on the Geometry rules (data/progressions/math.csv:280,339).

Edit: docs/courses/algebra-ii/frame.md:86 | `Statistics: inference by formula beyond simulation, the multiplication rule for any events (S-CP.B.9), random variables, expected value and decisions (S-MD.A.1 to S-MD.B.7)` | `Statistics checks readiness on Geometry's general multiplication rule (S-CP.B.8) and uses permutations and combinations to compute compound-event probabilities (S-CP.B.9). Its later work also includes inference beyond simulation, random variables, expected value and decisions (S-MD.A.1 to S-MD.B.7).`

Ripple: none.

### 5. data/progressions/math.csv:286 alg2-rational-functions | align | downstream

Why: Day 44 already uses a quartic numerator and a printed computer algebra trace, checks the remainder degree and keeps the original domain (docs/courses/algebra-ii/s02.md:100,226). The division standard explicitly allows this method for more complicated examples (data/standards/ccss-math-standards.txt:377).

Edit: data/progressions/math.csv:286 [alg2-rational-functions, notes] | `; and rewrite a(x)/b(x) as q(x) + r(x)/b(x) by inspection or long division to reveal the end behavior.` | `. Write a/b = q + r/b on the original domain, with r = 0 or deg(r) < deg(b). Use inspection or long division for simple cases and computer algebra for a more complicated division, with a printed trace on paper. Use the rewrite to explain end behavior.`

Edit: data/progressions/math.csv:286 [alg2-rational-functions, notes] | `Limits: simple rational functions with linear or quadratic parts; one contrast example of a hole is enough; holes are not studied further.` | `Graph rational functions with linear or quadratic parts, including one canceled-factor hole as a contrast case.`

Ripple: data/progressions/parts/math-hs.csv:63.

### 6. data/progressions/math.csv:287 alg2-rational-equations / alg2-logarithms | align | standards

Why: A-CED.A.1 names both equations and inequalities (data/standards/ccss-math-standards.txt:379). Day 44 asks for equality and an at-most bound on positive integers, and day 94 asks for equality and an at-least bound on a continuous model (docs/courses/algebra-ii/s02.md:103 and docs/courses/algebra-ii/s04.md:102).

Edit: data/progressions/math.csv:287 [alg2-rational-equations, notes] | `Create one-variable equations from contexts (including rational and exponential relationships) and solve rational equations, explaining each step as following from the previous one on the assumption that a solution exists, and checking for values that make a denominator zero.` | `Create and solve one-variable equations and inequalities from a rational context, justify the domain before clearing a denominator, and interpret the solution set. For an equation, explain each step from an assumed solution and check candidates against the original denominator.`

Edit: data/progressions/math.csv:287 [alg2-rational-equations, notes] | `its exponential case, equations created from exponential contexts and solved with logarithms, is finished in unit 4 (alg2-logarithms).` | `unit 4 finishes its exponential threshold equation and inequality with logarithms and monotonicity (alg2-logarithms).`

Edit: data/progressions/math.csv:287 [alg2-rational-equations, notes] | `Limits: simple rational equations; solutions also found where graphs meet.` | `Limits: simple rational equations and contextual inequalities on a justified domain. Equation solutions can also be found where graphs meet.`

Edit: data/progressions/math.csv:294 [alg2-logarithms, notes] | `Finishes A-CED.A.1 (owned by alg2-rational-equations): equations created from exponential contexts and solved with logarithms.` | `Finish the exponential contribution to A-CED.A.1 (owned by alg2-rational-equations) by constructing and solving a threshold equation and inequality, using monotonicity to justify the interval.`

Edit: data/progressions/math.csv:228 [alg1-equation-reasoning, notes] | `A-REI.A.1 (explaining steps) and A-CED.A.1 (creating one-variable equations) are completed in grade 11 with rational equations (alg2-rational-equations).` | `Grade 11 completes A-REI.A.1 with rational equations. For A-CED.A.1, alg2-rational-equations owns the standard and teaches rational equations and inequalities. Unit 4 finishes the exponential threshold equation and inequality.`

Edit: docs/courses/algebra-ii/frame.md:109 | `Equations in one variable created from contexts (A-CED.A.1, the rational case; finished in unit 4)` | `Equations and inequalities in one variable created and solved in a rational context, with the domain justified (A-CED.A.1, rational part; exponential completion in unit 4)`

Edit: docs/courses/algebra-ii/frame.md:111 | `Equations created from exponential contexts and solved with logarithms` | `A threshold equation and inequality created from an exponential context and solved with logarithms, with the interval justified by monotonicity`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:62 | `rational equation work checks exclusions and justified steps. A-CED.A.1's exponential case finishes in unit 4.` | `students create and solve a rational equation and an at-most inequality, recording domain restrictions and justified steps. Unit 4 finishes A-CED.A.1 with an exponential threshold equation and inequality.`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:118 | `create and solve a rational contextual equation (A-CED.A.1, rational part)` | `create and solve a rational contextual equation and an at-most inequality on the positive integer domain (A-CED.A.1, rational part)`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:120 | `A-CED.A.1 finishes its exponential case.` | `A-CED.A.1 finishes with a threshold equation and inequality for the same exponential model, with the solution interval justified by monotonicity.`

Ripple: data/progressions/math.csv:228,294, docs/courses/algebra-ii/frame.md:109,111, docs/courses/algebra-ii/scope-and-sequence.md:62,118,120, data/progressions/parts/math-hs.csv:5,64.

### 7. data/plans/algebra-ii/parts.csv:4 alg2-sequences / alg2-exponential-growth-rational-inputs | owner | standards

Why: Day 13 tests sequence construction, while day 94 completes linear and continuous exponential construction (docs/courses/algebra-ii/s01.md:25,67 and docs/courses/algebra-ii/s04.md:88). The part is filed under 1.1, which defers two-pair construction to day 8, and the unit plan assigns item 4 to section 1.3 while both section plans assign it to 1.2 (docs/courses/algebra-ii/u01-1.md:12,26 and docs/courses/algebra-ii/u01-2.md:12,27).

Edit: data/progressions/math.csv:281 [alg2-sequences, standard] | `F-IF.A.3; F-BF.A.2; F-BF.A.1a` | `F-IF.A.3; F-BF.A.2; F-BF.A.1a; ~F-LE.A.2`

Edit: data/plans/algebra-ii/parts.csv:4 [code=F-LE.A.2, stretch=1, part] | `whole` | `sequence construction`

Edit: data/plans/algebra-ii/parts.csv:4 [code=F-LE.A.2, stretch=1, text] | `Construct linear and exponential functions, including arithmetic and geometric sequences, given a graph, a description of a relationship, or two input-output pairs (include reading these from a table)` | `Construct arithmetic and geometric sequences from descriptions, graphs or two input-output pairs, including pairs read from a table.`

Edit: data/plans/algebra-ii/parts.csv:4 [code=F-LE.A.2, stretch=1, unit] | `1.1` | `1.2`

Edit: data/plans/algebra-ii/items.csv:26 [s01-E4, part] | `whole` | `sequence construction`

Edit: data/plans/algebra-ii/items.csv:4 [s01-R3, part] | `whole` | `integer-input exponential construction`

Edit: docs/courses/algebra-ii/s01.md:67 | `Description-based construction is also sampled by item 2(c) and item 3; do not give another extended task. | section 1.3 |` | `Description-based construction is also sampled by item 2(c) and item 3; do not give another extended task. | section 1.2 |`

Edit: docs/courses/algebra-ii/frame.md:108 | `The last lesson ("Adding Up") is a first look at the series that unit 2 derives.` | `Day 13 records the sequence-construction part of F-LE.A.2. Unit 4 completes linear and exponential construction on day 94. The last lesson ("Adding Up") is a first look at the series that unit 2 derives.`

Edit: data/plans/algebra-ii/parts.csv:5 [after code=F-BF.A.1a, stretch=1, unit=1.2 (CSV row)] | `F-BF.A.1a,whole,determine,"Determine an explicit expression, a recursive process, or steps for calculation from a context",1,1.2` | `F-BF.A.1a,whole,determine,"Determine an explicit expression, a recursive process, or steps for calculation from a context",1,1.2` + newline + `F-LE.A.2,linear and exponential construction,construct,"Construct linear and exponential functions from descriptions, graphs or two input-output pairs, including pairs read from a table. Retain day 13 sequence evidence and complete the standard with day 94 items E1a and E6.",4,4.4`

Ripple: data/progressions/math.csv:281, data/plans/algebra-ii/items.csv:4,26, docs/courses/algebra-ii/frame.md:108, docs/courses/algebra-ii/s01.md:67, docs/courses/algebra-ii/u01-1.md:12,26, docs/courses/algebra-ii/u01-2.md:12,22,27,143, data/progressions/parts/math-hs.csv:58 (same omitted contribution).

Options: Assign the sequence-construction evidence to section 1.2, which teaches construction from spaced pairs, or to section 1.3, which gives the assessment. Both keep day 13 for sequences, day 94 for completion and alg2-exponential-growth-rational-inputs as the standard owner.

Recommend: Use section 1.2 as the item author, keep s01-E4 on day 13 in delivery section 1.3 (scripts/section_cuts.py:18), and enter the section 4.4 part alongside its existing day 94 assessment items when those items are transcribed (scripts/plan.py:818-819,924-930).

### 8. docs/courses/algebra-ii/frame.md:75 grade 11 handoffs | align | downstream

Why: In data/progressions/math.csv:281-306, 25 of 26 Algebra II rows have 48 links to 37 distinct grade 12 rows, with alg2-radical-equations alone lacking an outgoing link. The exclusion ledger contains only its header, and the Calculus frame already distinguishes the usual Precalculus route from the Algebra II bridge (data/progressions/math-excluded.csv:1 and docs/courses/calculus/frame.md:11-12).

Edit: docs/courses/algebra-ii/frame.md:9 | `The 53 (+) codes are deferred to the electives (data/progressions/math-excluded.csv), with one exception kept from the progression: F-IF.C.7d (unit 2, see For the lead).` | `Algebra II owns (+) F-IF.C.7d and Geometry owns (+) S-CP.B.8. Of the elective (+) codes and subcodes, Precalculus owns 42 in algebra, functions, geometry, and number and quantity. Statistics owns ten in S-CP and S-MD. Calculus owns G-GMD.A.2. The individual owners are recorded in data/progressions/math.csv.`

Edit: docs/courses/algebra-ii/frame.md:10 | `- **The last core course.** Algebra II ends every core math thread. The Seams section says where each ends and what Precalculus, Statistics and Calculus (electives in data/courses.csv, with no progression rows) would pick up.` | `- **The last core course.** Algebra II is the last core course. Its rows hand on to Precalculus, Statistics and Calculus as recorded in math.csv.`

Edit: docs/courses/algebra-ii/frame.md:73 | `### Where each thread ends, and what the electives would pick up` | `### Where the electives pick up each thread`

Edit: docs/courses/algebra-ii/frame.md:75 | `No row of the progression is handed on: Algebra II is the last core course. The electives Precalculus, Statistics and Calculus have no progression rows; this table records what they would assume and the deferred (+) codes they would own, so their frames can start from it.` | `Algebra II is the last core course. Its rows hand on to Precalculus, Statistics and Calculus as recorded in math.csv. The table lists each source row and its direct successors. Calculus normally follows Precalculus and provides a bridge for students entering directly from Algebra II.`

Edit: docs/courses/algebra-ii/frame.md:77 | `| Thread | Ends here (unit, row) | Would be picked up by |` | `| Thread | Algebra II source rows | Direct elective successors, by source row |`

Edit: docs/courses/algebra-ii/frame.md:79 | `| Sequences and series | Unit 2, alg2-geometric-series (finite geometric series) | Precalculus: infinite geometric series, the binomial theorem (A-APR.C.5); Calculus: limits of sequences |` | `| Sequences and series | 1. alg2-sequences<br>2. alg2-geometric-series | 1. pc-sequences-series-binomial, calc-slope-fields-euler<br>2. pc-sequences-series-binomial, calc-series-convergence |`

Edit: docs/courses/algebra-ii/frame.md:80 | `| Polynomials and rational functions | Unit 2, alg2-rational-functions and alg2-polynomial-division-remainder | Precalculus: rational expressions as a system (A-APR.D.7), the fundamental theorem of algebra (N-CN.C.9) and polynomial identities with complex numbers (N-CN.C.8) |` | `| Polynomials and rational functions | 1. alg2-polynomial-arithmetic<br>2. alg2-factors-zeros-graphs<br>3. alg2-polynomial-division-remainder<br>4. alg2-rational-functions<br>5. alg2-rational-equations<br>6. alg2-polynomial-identities | 1. pc-sequences-series-binomial, calc-taylor-polynomials<br>2. calc-concavity-sketching<br>3. pc-polynomial-complex-zeros, calc-integration-techniques<br>4. pc-rational-functions-inequalities, pc-informal-limits, calc-limits-meaning, calc-optimization<br>5. pc-rational-functions-inequalities<br>6. calc-limit-techniques |`

Edit: docs/courses/algebra-ii/frame.md:81 | `| Complex numbers | Unit 3, alg2-quadratics-complex-solutions | Precalculus: conjugates, moduli and the complex plane (N-CN.A.3, N-CN.B.4 to N-CN.B.6) |` | `| Powers, radicals and complex numbers | 1. alg2-rational-exponents<br>2. alg2-radical-equations<br>3. alg2-complex-numbers<br>4. alg2-quadratics-complex-solutions | 1. pc-inverse-functions<br>2. No direct successor<br>3. pc-polynomial-complex-zeros, pc-complex-polar<br>4. pc-polynomial-complex-zeros |`

Edit: docs/courses/algebra-ii/frame.md:82 | `| Exponential and logarithmic functions | Unit 4, alg2-logarithms and alg2-exp-log-graphs | Precalculus: logarithms as inverses of exponentials (F-BF.B.5, F-BF.B.4b to F-BF.B.4d); Calculus: e and continuous growth as rates |` | `| Exponential and logarithmic functions | 1. alg2-exponential-growth-rational-inputs<br>2. alg2-logarithms<br>3. alg2-number-e-continuous<br>4. alg2-exp-log-graphs | 1. pc-exp-log-models<br>2. pc-logarithmic-functions, stat-residuals-transformations, calc-separable-models<br>3. pc-exp-log-models, pc-informal-limits, calc-derivative-rules, calc-separable-models<br>4. pc-logarithmic-functions, calc-chain-rule-inverses, calc-area-between-curves |`

Edit: docs/courses/algebra-ii/frame.md:83 | `| Building and transforming functions | Unit 5, alg2-transformations-functions and alg2-combining-functions-models | Precalculus: composition (F-BF.A.1c), inverse functions in general (F-BF.B.4b to F-BF.B.4d) |` | `| Building and transforming functions | 1. alg2-transformations-functions<br>2. alg2-combining-functions-models | 1. pc-function-analysis<br>2. pc-composition, stat-residuals-transformations |`

Edit: docs/courses/algebra-ii/frame.md:84 | `| Trigonometry | Unit 6, alg2-trig-functions-graphs and alg2-periodic-modeling | Precalculus: special angles and symmetry on the unit circle (F-TF.A.3, F-TF.A.4), inverse trigonometric functions (F-TF.B.6, F-TF.B.7), addition formulas (F-TF.C.9), the laws of sines and cosines (G-SRT.D.9 to G-SRT.D.11), conic sections (G-GPE.A.3), vectors and matrices (N-VM, A-REI.C.8, A-REI.C.9) |` | `| Trigonometry | 1. alg2-unit-circle-radians<br>2. alg2-pythagorean-identity<br>3. alg2-trig-functions-graphs<br>4. alg2-periodic-modeling | 1. pc-special-angles-symmetry, pc-polar-graphs, pc-parametric<br>2. pc-trig-identities<br>3. pc-trig-graphs, calc-derivative-rules<br>4. pc-inverse-trig |`

Edit: docs/courses/algebra-ii/frame.md:85 | `| Rate of change | Unit 4 and unit 6 (average rate over an interval, revisited) | Calculus: the derivative as an instantaneous rate; area under a curve (met here as normal-curve area) |` | `| Normal areas | 1. alg2-normal-distributions | 1. stat-position-normal, calc-riemann-sums |`

Edit: docs/courses/algebra-ii/frame.md:86 | `| Statistics and probability | Unit 7, alg2-sample-estimates-margin and alg2-experiments-significance | ` | `| Study design, sampling and inference | 1. alg2-study-design-randomness<br>2. alg2-sample-estimates-margin<br>3. alg2-experiments-significance | 1. stat-sampling-design<br>2. stat-sampling-distributions, stat-confidence-proportion<br>3. stat-experimental-design, stat-test-proportion, stat-two-means<br>Related probability work: `

Edit: docs/courses/algebra-ii/frame.md:166 | `4. **The electives have no rows.** The Seams section's last table records where each thread ends and which deferred (+) codes the electives would own. Pick: use that table as the "picked up from" side when the Precalculus, Statistics and Calculus progressions are written; nothing changes in Algebra II.` | `4. **Elective owners.** Algebra II owns (+) F-IF.C.7d and Geometry owns (+) S-CP.B.8. Of the elective (+) codes and subcodes, Precalculus owns 42 in algebra, functions, geometry, and number and quantity. Statistics owns ten in S-CP and S-MD. Calculus owns G-GMD.A.2. The individual owners are recorded in data/progressions/math.csv. The Seams table lists the direct handoffs.`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:9 | `The progression has no grade 12 math rows.` | `Algebra II is the last core course. Its rows hand on to Precalculus, Statistics and Calculus as recorded in math.csv.`

Edit: data/progressions/parts/math-hs-edges.md:3 | `Rows are in math-hs.csv; excluded (+) codes in math-hs-excluded.csv.` | `The original band rows and band exclusions are in math-hs.csv and math-hs-excluded.csv. The combined progression in data/progressions/math.csv gives current elective ownership.`

Edit: data/progressions/parts/math-hs-edges.md:44 | `None in core math. There is no core math course in grade 12; Precalculus, Statistics and Calculus are electives with no rows. The (+) standards in math-hs-excluded.csv are what those electives teach. What grade 11 hands on to them, for whoever plans the electives later: alg2-unit-circle-radians and alg2-trig-functions-graphs (trigonometric functions, toward the excluded F-TF (+) codes), alg2-complex-numbers (toward the N-CN (+) codes), alg2-logarithms (toward logarithms as inverse functions, F-BF.B.5), alg2-sample-estimates-margin and alg2-experiments-significance (toward formal inference and S-MD).` | `Algebra II is the last core course. Its 25 linked rows have 48 handoffs to 37 Precalculus, Statistics and Calculus rows, including alg2-normal-distributions to calc-riemann-sums. The Algebra II frame lists the links by thread. Algebra II owns (+) F-IF.C.7d and Geometry owns (+) S-CP.B.8. Of the elective (+) codes and subcodes, Precalculus owns 42 in algebra, functions, geometry, and number and quantity. Statistics owns ten in S-CP and S-MD. Calculus owns G-GMD.A.2. The individual owners are recorded in data/progressions/math.csv.`

Edit: data/progressions/parts/math-hs-edges.md:57 | `4. F-TF.A.3 and F-TF.A.4 (+) are touched (unit-circle symmetry, special angles) in Algebra II unit 6 but excluded, since no lesson names them. My pick: keep excluded.` | `4. Algebra II unit 6 introduces the unit circle. Precalculus owns F-TF.A.3 and F-TF.A.4 in pc-special-angles-symmetry.`

Edit: data/progressions/math.csv:288 [alg2-polynomial-identities, notes] | `the binomial theorem is (+) and excluded.` | `the (+) binomial theorem is outside Algebra II and is owned by pc-sequences-series-binomial in Precalculus (A-APR.C.5).`

Edit: data/progressions/math.csv:291 [alg2-complex-numbers, notes] | `conjugates, moduli, division and the complex plane are (+) and excluded.` | `conjugates, moduli, division and the complex plane are outside Algebra II. In Precalculus, pc-polynomial-complex-zeros owns conjugate arithmetic (N-CN.A.3) and pc-complex-polar owns complex-plane representations (N-CN.B.4 to N-CN.B.6).`

Edit: data/progressions/math.csv:292 [alg2-quadratics-complex-solutions, notes] | `extending identities to complex numbers and the Fundamental Theorem of Algebra are (+) and excluded.` | `extending identities to complex numbers and the Fundamental Theorem of Algebra are outside Algebra II and are owned by pc-polynomial-complex-zeros in Precalculus (N-CN.C.8 and N-CN.C.9).`

Edit: data/progressions/math.csv:294 [alg2-logarithms, notes] | `so F-BF.B.5 is excluded.` | `so F-BF.B.5 is outside Algebra II, owned by pc-logarithmic-functions in Precalculus.`

Edit: data/progressions/math.csv:299 [alg2-unit-circle-radians, notes] | `the (+) work on special angles and odd and even symmetry is excluded.` | `the full (+) work on special angles and symmetry is outside Algebra II, owned by pc-special-angles-symmetry in Precalculus (F-TF.A.3 and F-TF.A.4).`

Edit: data/progressions/math.csv:300 [alg2-pythagorean-identity, notes] | `addition formulas are (+) and excluded.` | `the (+) addition formulas are outside Algebra II, owned by pc-trig-identities in Precalculus (F-TF.C.9).`

Edit: data/progressions/math.csv:302 [alg2-periodic-modeling, notes] | `solving trigonometric equations with inverse functions is (+) and excluded.` | `solving trigonometric equations with inverse functions is outside Algebra II, owned by pc-inverse-trig in Precalculus (F-TF.B.7).`

Edit: docs/courses/algebra-i/frame.md:9 | `The 53 (+) codes are deferred to the electives (data/progressions/math-excluded.csv).` | `Algebra II owns (+) F-IF.C.7d and Geometry owns (+) S-CP.B.8. Precalculus, Statistics and Calculus own the remaining (+) placements in data/progressions/math.csv.`

Edit: docs/courses/geometry/frame.md:9 | `The (+) codes are deferred to the electives (data/progressions/math-excluded.csv), with one exception kept from the progression: S-CP.B.8 (unit 8, see For the lead).` | `Algebra II owns (+) F-IF.C.7d and Geometry owns (+) S-CP.B.8. Precalculus, Statistics and Calculus own the remaining (+) placements in data/progressions/math.csv.`

Ripple: docs/courses/algebra-ii/frame.md:9,10,73,75,77,79-86,166, docs/courses/algebra-ii/scope-and-sequence.md:9, data/progressions/parts/math-hs-edges.md:3,44,57, data/progressions/math.csv:288,291,292,294,299,300,302, docs/courses/algebra-i/frame.md:9, docs/courses/geometry/frame.md:9, data/progressions/parts/math-hs.csv:65,68-69,71,76-77,79. Historical repetitions: docs/PRODUCTION-PATH.md:150, docs/reviews/DIGEST.md:618, docs/reviews/progression-math-2026-11-13.md:180, docs/reviews/progression-math-fixes-2026-11-13.md:32, docs/reviews/frame-precalculus-2026-11-16.md:227-228,233, docs/reviews/frame-statistics-2026-11-16.md:149. Copies of the historical count in review logs: docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:3552, docs/reviews/frame-dance-grades-6-to-8-codex-2026-11-25.md.log:5719, docs/reviews/frame-dance-grades-3-to-5-codex-2026-11-25.md.log:4494, docs/reviews/frame-health-grades-3-to-5-codex-2026-11-25.md.log:5272, docs/reviews/frame-health-grades-6-to-8-codex-2026-11-25.md.log:6115, docs/reviews/frame-library-and-research-skills-grade-3-codex-2026-11-25.md.log:3551, docs/reviews/frame-music-grades-3-to-5-codex-2026-11-25.md.log:4785, docs/reviews/frame-music-grades-6-to-8-codex-2026-11-25.md.log:1871, docs/reviews/frame-music-grades-k-to-2-codex-2026-11-25.md.log:3794, docs/reviews/frame-physical-education-grades-6-to-8-codex-2026-11-25.md.log:2315, docs/reviews/frame-physical-education-grades-9-to-12-codex-2026-11-25.md.log:5153, docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:7026, docs/reviews/frame-visual-arts-grades-3-to-5-codex-2026-11-25.md.log:4288, docs/reviews/frame-theater-grades-k-to-2-codex-2026-11-25.md.log:4312.

### 9. docs/courses/algebra-ii/scope-and-sequence.md:15 alg2-geometric-series / alg2-exponential-growth-rational-inputs | align | prerequisites

Why: Day 13 item 4 constructs rules on integer domains, while day 14 item 5 interprets the start and factor of a supplied rule (docs/courses/algebra-ii/s01.md:67 and docs/courses/algebra-ii/s02.md:48). Both checks already have time in the calendar (data/plans/algebra-ii/days.csv:14-15).

Edit: docs/courses/algebra-ii/scope-and-sequence.md:15 | `| alg1-exponential-functions | Grade 9, days 86 to 101; taught again here on days 2 to 10 through geometric functions | Covered in the day 1 growth-pattern probe before that work; checked again in day 14's readiness check before unit 2, since warm-up retrieval does not count as a use; retrieval in units 2 and 4 |` | `| alg1-exponential-functions | Grade 9, days 86 to 101, for initial value and growth factor. Algebra II day 13 for integer-indexed sequence construction. | Day 1 checks the earlier growth rule. Unit 1 teaches integer-indexed geometric sequences and retains day 13 construction evidence. Day 14 separately checks the earlier initial-value and growth-factor interpretation before unit 2. Retrieve those uses in unit 4. |`

Edit: docs/courses/algebra-ii/frame.md:31 | `Unit 2, alg2-geometric-series | readiness in unit 1, then same-year retrieval |` | `Unit 2, alg2-geometric-series | Day 1 checks the earlier growth rule. Day 13 records sequence construction. Day 14 checks initial value and growth factor before unit 2. |`

Edit: docs/courses/algebra-ii/frame.md:48 | `Unit 4, alg2-exponential-growth-rational-inputs | readiness in unit 1, then same-year retrieval |` | `Unit 4, alg2-exponential-growth-rational-inputs | Retrieve the day 13 sequence-construction evidence and the growth-rule interpretation checked on days 1 and 14. |`

Edit: docs/courses/algebra-ii/frame.md:50 | `Unit 4, alg2-logarithms | readiness in unit 1, then same-year retrieval |` | `Unit 4, alg2-logarithms | Retrieve the day 13 sequence-construction evidence and the growth-rule interpretation checked on days 1 and 14. |`

Edit: docs/courses/algebra-ii/frame.md:51 | `Unit 4, alg2-number-e-continuous | readiness in unit 1, then same-year retrieval |` | `Unit 4, alg2-number-e-continuous | Retrieve the day 13 sequence-construction evidence and the growth-rule interpretation checked on days 1 and 14. |`

Edit: docs/courses/algebra-ii/frame.md:54 | `Unit 4, alg2-exp-log-graphs | readiness in unit 1, then same-year retrieval |` | `Unit 4, alg2-exp-log-graphs | Retrieve the day 13 sequence-construction evidence and the growth-rule interpretation checked on days 1 and 14. |`

Edit: docs/courses/algebra-ii/frame.md:109 | `(readiness on day 14); exponential rules taught in unit 1 are retrieved.` | `(readiness on day 14). Day 14 also checks the earlier initial-value and growth-factor interpretation. Unit 1 supplies the day 13 sequence-construction record.`

Edit: docs/courses/algebra-ii/frame.md:111 | `exponential functions taught in unit 1 are retrieved.` | `retrieve integer-indexed sequence construction from day 13 and initial-value and growth-factor interpretation checked on day 14.`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:78 | `exponential functions already taught this year are retrieved.` | `retrieve integer-indexed sequence construction assessed on day 13 and initial-value and growth-factor interpretation checked on day 14.`

Edit: docs/courses/algebra-ii/s02.md:35 | `Unit 1 strongly hands on sequences and totals but only retrieved exponentials.` | `Unit 1 hands on sequences and totals, including geometric sequence construction assessed on day 13. Day 14 separately checks interpretation of the earlier exponential growth rule.`

Edit: docs/courses/algebra-ii/s02.md:40 | `last used grade 9: day 1 checked it for unit 1, and unit 1 has no teaching use, so unit 2's openings get their own check` | `day 1 checks the earlier growth rule, day 13 records integer-indexed geometric sequence construction, and day 14 separately checks the initial value and growth factor before unit 2`

Edit: data/plans/algebra-ii/days.csv:15 [day=14, note] | `last used grade 9: day 1 checked it and the openings of days 2 to 12 keep it up; unit 2's openings get their own check` | `day 1 checks the earlier growth rule, day 13 records integer-indexed geometric sequence construction, and day 14 separately checks the initial value and growth factor before unit 2`

Edit: docs/courses/algebra-ii/s01.md:158 | `last used grade 9: day 1 checked it and the openings of days 2 to 12 keep it up; unit 2's openings get their own check` | `day 1 checks the earlier growth rule, day 13 records integer-indexed geometric sequence construction, and day 14 separately checks the initial value and growth factor before unit 2`

Ripple: docs/courses/algebra-ii/frame.md:31,48,50-51,54,109,111, docs/courses/algebra-ii/scope-and-sequence.md:78, docs/courses/algebra-ii/s01.md:158, docs/courses/algebra-ii/s02.md:35,40,66,207,209,211,213,215,217,219,221,226,228,230,232, data/plans/algebra-ii/days.csv:15,17,19,21,23,25,27,29,31,36,38,40,42,73, docs/courses/algebra-ii/s04.md:34,39 (the openings use the integer-indexed case). Historical repetitions: docs/reviews/units-structure-pass-math-2026-11-24.md:77, docs/reviews/units-read-algebra-ii-2026-11-24.md:31,66.

### 10. docs/courses/algebra-ii/frame.md:43 alg2-radical-equations / alg2-complex-numbers | align | prerequisites

Why: Day 14 checks inspection and factoring before polynomial work. Unit 2 retrieves earlier quadratic methods in openings, and day 45 item 5 independently checks both roots of x² = 121 for unit 3 (docs/courses/algebra-ii/s02.md:44-45, docs/courses/algebra-ii/s03.md:36,44 and data/plans/algebra-ii/days.csv:46).

Edit: docs/courses/algebra-ii/frame.md:43 | `Unit 3, alg2-radical-equations | retrieved after unit 2 teaching and assessment |` | `Unit 3, alg2-radical-equations | Day 14 checks inspection and factoring. Unit 2 uses factoring in polynomial work and retrieves earlier quadratic-equation methods in openings. Day 45 item 5 checks the earlier methods for unit 3. Use its result for the unit 3 openings. |`

Edit: docs/courses/algebra-ii/frame.md:45 | `Unit 3, alg2-complex-numbers | retrieved after unit 2 teaching and assessment |` | `Unit 3, alg2-complex-numbers | Day 14 checks inspection and factoring. Unit 2 uses factoring in polynomial work and retrieves earlier quadratic-equation methods in openings. Day 45 item 5 checks the earlier methods for unit 3. Use its result for the unit 3 openings. |`

Edit: docs/courses/algebra-ii/frame.md:110 | `Readiness on day 45: alg1-inverse-functions, alg1-rational-irrational, alg1-quadratic-formula and m8-integer-exponents. Retrieve completing the square from Geometry, quadratic-equation reasoning used in unit 2, and Geometry scaling before roots.` | `Readiness on day 45: alg1-inverse-functions, alg1-rational-irrational, alg1-quadratic-formula, m8-integer-exponents and alg1-quadratic-equations-reasoning. Day 14 checks inspection and factoring. Unit 2 uses factoring in polynomial work and retrieves earlier quadratic-equation methods in openings. Day 45 item 5 checks the earlier methods for unit 3. Use its result for the unit 3 openings. Retrieve completing the square and scaling from Geometry.`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:23 | `| alg1-quadratic-equations-reasoning | Grade 9, days 131 to 135; used here in factors, zeros and polynomial intersections | Readiness on day 14 before its day 20 use, and again on day 45 before unit 3; retrieval in unit 3 from the unit 2 teaching and assessment record |` | `| alg1-quadratic-equations-reasoning | Grade 9, days 131 to 135. Unit 2 uses factoring in polynomial work. | Day 14 checks inspection and factoring. Unit 2 uses factoring in polynomial work and retrieves earlier quadratic-equation methods in openings. Day 45 item 5 checks the earlier methods for unit 3. Use its result for the unit 3 openings. |`

Edit: docs/courses/algebra-ii/s03.md:31 | `Strong: Geometry's scaling and completing the square; unit 2's powers, factoring and quadratic reasoning. Weak: Algebra I's inverse functions, rational and irrational reasoning and formula.` | `Strong: Geometry's scaling and completing the square, and unit 2's powers and factoring. Weak: Algebra I's inverse functions, rational and irrational reasoning, quadratic formula and quadratic-equation reasoning. Day 14 checks inspection and factoring. Unit 2 uses factoring in polynomial work and retrieves earlier quadratic-equation methods in openings. Day 45 item 5 checks the earlier methods for unit 3. Use its result for the unit 3 openings.`

Ripple: docs/courses/algebra-ii/frame.md:45,110, docs/courses/algebra-ii/scope-and-sequence.md:23, docs/courses/algebra-ii/s03.md:31. Historical repetitions: docs/reviews/codex-write-lens-sequence-algebra-ii-s03-2026-11-16.md:1, docs/reviews/claude-lens-sequence-algebra-ii-s03-2026-11-17.md:5.

### 11. docs/courses/algebra-ii/scope-and-sequence.md:162 alg2-rational-functions | align | downstream

Why: The current unit 2 row is line 162. The unit already reserves ten response minutes and 85 minutes solely for (+) graphing (docs/courses/algebra-ii/s02.md:27), so its contribution is 1,255/1,340 and the seven units total 4,095/6,490, or 63.10 percent, under docs/RUBRIC-MATH-HS.md:70-76,159-160.

Edit: docs/courses/algebra-ii/scope-and-sequence.md:162 | `| 2 | 27 | 1350 | 1350 |` | `| 2 | 27 | 1340 | 1255 |`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:168 | `| Total | 130 | 6500 | 4190 |` | `| Total | 130 | 6490 | 4095 |`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:170 | `4190/6500 = 64.46 percent` | `4095/6490 = 63.10 percent`

Edit: docs/courses/algebra-ii/scope-and-sequence.md:157 | `Ordinary warm-ups count five minutes;` | `On days 32 and 33 the five-minute midpoint responses are outside the denominator and numerator. Time devoted solely to (+) F-IF.C.7d is outside the numerator. Ordinary warm-ups count five minutes;`

Edit: docs/RUBRIC-MATH-HS.md:76 | `Algebra II 64.46 percent.` | `Algebra II 63.10 percent.`

Edit: data/plans/algebra-ii/days.csv:33 [day=32, note] | `Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Planned focus minutes: 20/45 for contextual rule construction. The other 25 instructional minutes address (+) rational graphing. The five midpoint-response minutes are outside instruction.`

Edit: docs/courses/algebra-ii/s02.md:223 | `Base Alg2.2.16.  Paper path: plotted points and supplied graphs or tables. The first 5 minutes respond to midpoint evidence, replacing the usual retrieval warm-up; no additional opening or respond day. Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Base Alg2.2.16.  Paper path: plotted points and supplied graphs or tables. The first 5 minutes respond to midpoint evidence, replacing the usual retrieval warm-up; no additional opening or respond day. Planned focus minutes: 20/45 for contextual rule construction. The other 25 instructional minutes address (+) rational graphing. The five midpoint-response minutes are outside instruction.`

Edit: data/plans/algebra-ii/days.csv:34 [day=33, note] | `Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Planned focus minutes: 25/45 for rewriting. The other 20 instructional minutes address (+) rational graphing. The five midpoint-response minutes are outside instruction.`

Edit: docs/courses/algebra-ii/s02.md:224 | `Base Alg2.2.17.  Paper path: plotted points and supplied graphs or tables. The first 5 minutes respond to midpoint evidence, replacing the usual retrieval warm-up; no additional opening or respond day. Contrast one canceled-factor hole with an asymptote; keep the original domain. Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Base Alg2.2.17.  Paper path: plotted points and supplied graphs or tables. The first 5 minutes respond to midpoint evidence, replacing the usual retrieval warm-up; no additional opening or respond day. Contrast one canceled-factor hole with an asymptote; keep the original domain. Planned focus minutes: 25/45 for rewriting. The other 20 instructional minutes address (+) rational graphing. The five midpoint-response minutes are outside instruction.`

Edit: data/plans/algebra-ii/days.csv:35 [day=34, note] | `Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Planned focus minutes: 25/50 for contextual quantities and prerequisite retrieval, including the five-minute opening. The other 25 minutes address (+) rational graphing.`

Edit: docs/courses/algebra-ii/s02.md:225 | `Base Alg2.2.18.  Five-minute spaced opening, untimed: two minutes of solving quadratics by reasoning, then three minutes of sequences (unit 1); retrieval of alg1-quadratic-equations-reasoning and alg2-sequences. Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Base Alg2.2.18.  Five-minute spaced opening, untimed: two minutes of solving quadratics by reasoning, then three minutes of sequences (unit 1); retrieval of alg1-quadratic-equations-reasoning and alg2-sequences. Planned focus minutes: 25/50 for contextual quantities and prerequisite retrieval, including the five-minute opening. The other 25 minutes address (+) rational graphing.`

Edit: data/plans/algebra-ii/days.csv:36 [day=35, note] | `Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Planned focus minutes: 35/50 for rewriting and prerequisite retrieval, including the five-minute opening. The other 15 minutes address (+) rational graphing.`

Edit: docs/courses/algebra-ii/s02.md:226 | `Base Alg2.2.19.  Five-minute spaced opening, untimed: two minutes of structural factoring, then three minutes of exponential functions (unit 1); retrieval of alg1-factoring and alg1-exponential-functions. Planned focus minutes: 50/50 (45 main-task minutes: polynomial structure, graph features, equations, identities or series; 5 warm-up minutes on earlier algebra/function prerequisites). Remaining minutes serve the other named content; each minute counted once.` | `Base Alg2.2.19.  Five-minute spaced opening, untimed: two minutes of structural factoring, then three minutes of exponential functions (unit 1); retrieval of alg1-factoring and alg1-exponential-functions. Planned focus minutes: 35/50 for rewriting and prerequisite retrieval, including the five-minute opening. The other 15 minutes address (+) rational graphing.`

Ripple: docs/courses/algebra-ii/scope-and-sequence.md:157,168,170, data/plans/algebra-ii/days.csv:33-36, docs/courses/algebra-ii/s02.md:223-226, docs/RUBRIC-MATH-HS.md:76. Historical repetitions: docs/reviews/sequence-algebra-ii-fixes-2026-11-15.md:25, docs/reviews/codex-write-algebra-ii-s02-2026-11-16.md:7.

Owner list:

7. Should the section that teaches students to build a sequence rule from two points own the assessment question, or should the section that gives the assessment own it? Choose the teaching section (1.2). Students still take the question on day 13.
