STATUS: DONE
Source: _scratch\codex-night\reports\v30-prog-math-12.md
Counts: align 14, owner 6, stale 0, disagree 0.

### 1. data/progressions/math.csv:328 pc-conics | owner | safety

Why: The frame schedules sharp pins under string tension and says only when to put tools away. Choosing who may handle the pins establishes a safety rule for this course, including its optional activity.

Edit: data/progressions/math.csv:328 [pc-conics, notes] | `Physics orbits (phys-orbits, grade 11) give the ellipse context.` | `Physics orbits (phys-orbits, grade 11) give the ellipse context. Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it. For the string ellipse, the teacher sets and removes two pins in a backed board and accounts for both afterward. Students can trace around two fixed blunt pegs instead.`

Edit: docs/courses/precalculus/frame.md:128 | `None special. Location by signal timing` | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it. For the string ellipse, the teacher sets and removes two pins in a backed board and accounts for both afterward. Students can trace around two fixed blunt pegs instead. Location by signal timing`

Edit: docs/courses/precalculus/scope-and-sequence.md:85 | `compass and ruler against the law of sines for the ambiguous case` | `compass and ruler against the law of sines for the ambiguous case, with the compass point on the work surface during use and covered for passing`

Edit: docs/courses/precalculus/scope-and-sequence.md:103 | `the pins-and-string ellipse (day 136, 15 minutes, about $5 a class)` | `the string ellipse (day 136, 15 minutes, about $5 a class, with two fixed blunt pegs or two pins the teacher sets in a backed board, removes and counts)`

Edit: data/plans/precalculus/days.csv:51 [day 50, safety, empty cell] |  | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it.`

Edit: data/plans/precalculus/days.csv:83 [day 82, safety, empty cell] |  | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it.`

Edit: data/plans/precalculus/days.csv:133 [day 132, safety, empty cell] |  | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it.`

Edit: data/plans/precalculus/days.csv:135 [day 134, safety, empty cell] |  | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it.`

Edit: data/plans/precalculus/days.csv:136 [day 135, safety, empty cell] |  | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it.`

Edit: data/plans/precalculus/days.csv:143 [day 142, safety, empty cell] |  | `Keep the compass point on the work surface while drawing. Close the compass and cover its point before passing or carrying it.`

Edit: data/plans/precalculus/days.csv:137 [day 136, safety, empty cell] |  | `For the string ellipse, the teacher sets and removes two pins in a backed board and accounts for both afterward. Students can trace around two fixed blunt pegs instead.`

Ripple: docs/courses/precalculus/frame.md:8, :128; docs/courses/precalculus/scope-and-sequence.md:85, :103; data/plans/precalculus/days.csv:51, :83, :133, :135, :136, :137, :143.

Options: Keep the pin activity with adult setup and removal and a blunt-peg option, or use fixed blunt pegs for every string ellipse.

Recommend: Keep the teacher-set pin option and offer fixed blunt pegs for the same construction.

### 2. docs/courses/calculus/frame.md:111 calc-improper-integrals | align | content

Why: The integral of 1/x diverges at both ends. The progression already gives the pair that switches behavior and both exact finite integrals at data/progressions/math.csv:371.

Edit: docs/courses/calculus/frame.md:111 | `1/x compared with 1/x squared on both [1, infinity) and (0, 1], where the pair swaps behavior` | `x^(-1/2) compared with x^(-2) on both intervals. On (0,1] the first integral is 2 and the second diverges. On [1,infinity) the first diverges and the second is 1. The integral of 1/x diverges at both ends`

Edit: docs/courses/calculus/scope-and-sequence.md:124 | `the 1/x and 1/x squared swap kept` | `compare x^(-1/2) and x^(-2) on (0,1] (2 and divergent) and [1,infinity) (divergent and 1). Use 1/x as the case that diverges at both ends`

Edit: data/plans/calculus/days.csv:91 [day 90, goal] | `comparing 1/x with 1/x squared on [1, infinity).` | `comparing x^(-1/2) and x^(-2) on [1,infinity). The first diverges and the second has integral 1. The integral of 1/x diverges here.`

Edit: data/plans/calculus/days.csv:92 [day 91, goal] | `and see 1/x and 1/x squared swap behavior on (0, 1].` | `and compare x^(-1/2) and x^(-2) on (0,1]. The first has integral 2 and the second diverges. The integral of 1/x diverges here as well.`

Ripple: docs/courses/calculus/scope-and-sequence.md:124; data/plans/calculus/days.csv:91, :92; docs/reviews/frame-calculus-2026-11-16.md:295, :327 (historical); docs/reviews/gemini-fixes-sequence-calculus-2026-11-24.md:3 (historical); docs/reviews/sequence-calculus-gemini-2026-11-24.md:83 (historical).

### 3. docs/courses/statistics/frame.md:94 stat-confidence-proportion, stat-two-proportions | align | content

Why: An equally likely draw of eligible records estimates the unweighted proportion in that file. The course already requires the conclusion to follow the sampling design at docs/courses/statistics/scope-and-sequence.md:5.

Edit: docs/courses/statistics/frame.md:94 | `a supplied simple random sample of about 200 person records for one state from the census bureau's public-use microdata (place of birth), with the published state percent as the known value each interval is checked against; the national` | `Treat all eligible person records in the US Census Bureau's dated public-use microdata file for the state as the classroom population. Compute its exact unweighted proportion born in the state of residence. Draw a fresh simple random sample of about 200 eligible records for each class interval, using at most 10 percent of the file per sample. Check coverage against the file proportion and label the published state estimate separately. Also read the national`

Edit: docs/courses/statistics/frame.md:14 | `a simple random sample of about 200 person records for one state, drawn by Curio Class from the US Census Bureau's public-use microdata (as of the survey year; place of birth), with the published state percent kept as the known value each class interval is checked against; the national` | `Treat all eligible person records in the US Census Bureau's dated public-use microdata file for the state as the classroom population. Compute its exact unweighted proportion born in the state of residence. Draw a fresh simple random sample of about 200 eligible records for each class interval, using at most 10 percent of the file per sample. Check coverage against the file proportion and label the published state estimate separately. Also read the national`

Edit: docs/courses/statistics/frame.md:14 | `published survey tables and full-population tables are read for their own published margins, or serve as the known value an interval is checked against, never fed into a simple-random-sample formula.` | `Read each published survey estimate with its reported margin. Check coverage against the exact value in the population sampled for the classroom intervals.`

Edit: docs/courses/statistics/scope-and-sequence.md:5 | `a full-population table or a listing is read for its own published margin, as a known value, or as a conditions case, never fed into a sampling formula.` | `use the exact value for the classroom sampling frame to check coverage. Read a published survey estimate with its reported margin and use a convenience listing to discuss sampling conditions.`

Edit: docs/courses/statistics/scope-and-sequence.md:86 | `many class intervals checked against the published state percent` | `many class intervals from fresh random samples checked against the exact unweighted proportion in the dated state file`

Edit: data/plans/statistics/days.csv:94 [day 93, note] | `a supplied simple random sample of about 200 person records for one state, drawn by Curio Class from the US Census Bureau public-use microdata (as of the survey year; place of birth), with the published state percent as the known value.` | `Treat all eligible person records in the US Census Bureau's dated public-use microdata file for the state as the classroom population. Compute its exact unweighted proportion born in the state of residence. Draw a fresh simple random sample of about 200 eligible records for each class interval, using at most 10 percent of the file per sample. Check coverage against the file proportion and label the published state estimate separately.`

Edit: data/plans/statistics/days.csv:95 [day 94, note] | `a supplied simple random sample of about 200 person records for one state, drawn by Curio Class from the US Census Bureau public-use microdata (as of the survey year; place of birth), with the published state percent as the known value.` | `Treat all eligible person records in the US Census Bureau's dated public-use microdata file for the state as the classroom population. Compute its exact unweighted proportion born in the state of residence. Draw a fresh simple random sample of about 200 eligible records for each class interval, using at most 10 percent of the file per sample. Check coverage against the file proportion and label the published state estimate separately.`

Edit: data/plans/statistics/days.csv:96 [day 95, note] | `a supplied simple random sample of about 200 person records for one state, drawn by Curio Class from the US Census Bureau public-use microdata (as of the survey year; place of birth), with the published state percent as the known value.` | `Treat all eligible person records in the US Census Bureau's dated public-use microdata file for the state as the classroom population. Compute its exact unweighted proportion born in the state of residence. Draw a fresh simple random sample of about 200 eligible records for each class interval, using at most 10 percent of the file per sample. Check coverage against the file proportion and label the published state estimate separately.`

Edit: data/plans/statistics/days.csv:105 [day 104, note] | `a supplied simple random sample of about 200 person records for one state, drawn by Curio Class from the US Census Bureau public-use microdata (as of the survey year; place of birth), with the published state percent as the known value.` | `Treat all eligible person records in the US Census Bureau's dated public-use microdata file for the state as the classroom population. Compute its exact unweighted proportion born in the state of residence. Draw a fresh simple random sample of about 200 eligible records for each class interval, using at most 10 percent of the file per sample. Check coverage against the file proportion and label the published state estimate separately.`

Edit: data/plans/statistics/days.csv:94 [day 93, goal] | `the published state percent` | `the exact unweighted proportion in the dated file`

Edit: data/plans/statistics/days.csv:96 [day 95, goal] | `the published percent` | `the exact unweighted file proportion`

Edit: docs/courses/statistics/frame.md:14 | `two supplied simple random samples of about 200 person records from two states (the share born in the state of residence; states compared, never groups of people) and the polio trial's randomized half` | `two samples of about 200 records used to compare files, plus the polio trial's randomized half. Draw independent simple random samples, one per dated state file, each at most 10 percent of its eligible records. The estimated difference is between the two files' unweighted proportions born in the state of residence. Name both files in the conclusion. Use the trial for the randomized comparison`

Edit: docs/courses/statistics/frame.md:94 | `two supplied simple random samples of person records from two states (states compared, never groups) and the polio trial's randomized half` | `two samples of person records, with comparisons by state file only. Draw independent simple random samples, one per dated state file, each at most 10 percent of its eligible records. The estimated difference is between the two files' unweighted proportions born in the state of residence. Name both files in the conclusion. Also use the polio trial's randomized half`

Edit: docs/courses/statistics/scope-and-sequence.md:151 | `two supplied simple random samples of microdata person records from two states (the share born in the state of residence; states compared, never groups of people)` | `independent simple random samples from two dated state files to compare the files' unweighted proportions born in the state of residence (files compared, never groups of people)`

Edit: data/plans/statistics/days.csv:111 [day 110, note] | `two supplied simple random samples of person records from two states' microdata, the share born in their state of residence; states compared, never groups of people.` | `Draw independent simple random samples, one per dated state file, each at most 10 percent of its eligible records. The estimated difference is between the two files' unweighted proportions born in the state of residence. Name both files in the conclusion. Compare files without ranking groups of people.`

Edit: data/plans/statistics/days.csv:112 [day 111, note] | `Same supplied microdata samples.` | `Use the same independent file samples. State the null and the conclusion in terms of the two named files' proportions born in the state of residence.`

Ripple: docs/courses/statistics/frame.md:14; docs/courses/statistics/scope-and-sequence.md:5, :86, :151; data/plans/statistics/days.csv:94, :95, :96, :105, :111, :112; docs/reviews/frame-statistics-2026-11-16.md:63 (historical); docs/reviews/frame-statistics-fixes-2026-11-16.md:10 (historical).

### 4. data/progressions/math.csv:332 stat-categorical-data | owner | standards

Why: The progression specifically requires and assesses pooling, but the local outcome, single-state teaching example and day 16 scoring description end at ordinary association. Implementing the row changes what a student must do to earn full credit on this assessment.

Edit: data/standards/curio-math-electives.txt:22 | `Summarise categorical data with frequency and relative frequency tables, bar charts and two-way tables, compute marginal and conditional relative frequencies, and describe whether two categorical variables are associated.` | `Summarize categorical data with frequency and relative frequency tables, bar charts and two-way tables, compute marginal and conditional relative frequencies, and describe whether two categorical variables are associated. Compare the association in two supplied groups separately and after pooling their counts. Use conditional percentages to explain how different group weights can change the pooled conclusion.`

Edit: docs/courses/statistics/frame.md:88 | `whether two variables are associated (CUR-ST.1).` | `whether two variables are associated. Compare the association in each of two supplied states and after pooling their counts. Explain how unequal representation of the states within the commuting-mode groups can change the pooled conclusion. Assess this explanation in CUR-ST.1.`

Edit: docs/courses/statistics/scope-and-sequence.md:38 | `association argued on a new table on day 4` | `association compared within each of two states and after pooling the counts on day 4, with the change explained from group sizes and conditional percentages`

Edit: docs/courses/statistics/scope-and-sequence.md:40 | `day 16, one sitting on CUR-ST.1 to CUR-ST.3 with a prompt for each part` | `day 16, one sitting on CUR-ST.1 to CUR-ST.3 with a prompt for each part. For CUR-ST.1, score both within-state comparisons, the pooled comparison and the explanation using counts and conditional percentages`

Edit: data/plans/statistics/days.csv:5 [day 4, goal] | `Decide whether two categorical variables are associated in a new two-way table (commuting mode by travel-time band in one state) and argue it from conditional distributions.` | `Use two supplied tables of commuting mode by travel-time band, one per state. Compare the association within each state and after pooling the counts. Use conditional percentages and group sizes to explain the result.`

Edit: data/plans/statistics/days.csv:17 [day 16, goal] | `tables, marginal and conditional distributions, association` | `two supplied state tables of commuting mode by travel-time band, marginal and conditional distributions, both within-state comparisons and the pooled comparison, with credit for explaining the difference using group sizes and conditional percentages`

Ripple: data/standards/curio-math-electives.txt:22; docs/courses/statistics/frame.md:88; docs/courses/statistics/scope-and-sequence.md:38, :40; data/plans/statistics/days.csv:5, :17; docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:5630 (record of earlier wording).

Options: Assess the pooled and within-state comparison specified by the progression, or keep ordinary association as review and choose a different grade 12 advance for the progression, outcome and assessment.

Recommend: Assess the pooled and within-state comparisons while keeping S-ID.B.5 in Algebra I.

### 5. docs/courses/statistics/frame.md:95 stat-one-mean, stat-two-means | align | downstream

Why: The frame already requires random sampling or assignment for each inference at docs/courses/statistics/frame.md:14. A dot plot diagnoses distribution shape, while a random draw from a defined stock supports an inference about that stock.

Edit: docs/courses/statistics/frame.md:14 | `weighed in class on a 0.01 gram scale (1982 itself excluded; a school without a scale uses a set invented for practice from the mint's published specified masses, labeled so), used first for intervals and as the case where a test's answer is known by design` | `weighed on a 0.01 gram scale after random sampling within each defined mint-date stock (exclude 1982 and use at most 10 percent per stock or account for finite-population sampling). Use these samples for intervals and for the expected difference between mint-date stocks. Without a scale, supply random-sample data with their design, or simulate draws from stated stocks and label the results invented for practice`

Edit: docs/courses/statistics/frame.md:95 | `one-cent coin masses before and after 1982 (a supplied published set or coins weighed on a 0.01 gram scale, 1982 excluded), used first for intervals and as the case where a test's answer is known by design` | `one-cent coin masses before and after 1982, weighed on a 0.01 gram scale or supplied with their sampling design. Define the available stock and mint-date groups before weighing, excluding 1982. Draw coins at random within each group, using at most 10 percent of its stock or accounting for finite-population sampling. Name each stock in the conclusion. For supplied data, give the sampling design. Use the samples first for intervals and then to test for the expected difference between mint-date stocks`

Edit: docs/courses/statistics/scope-and-sequence.md:94 | `the t interval and test on coins weighed in class` | `the t interval and test on coins sampled at random within a defined mint-date stock, with inference confined to that stock`

Edit: docs/courses/statistics/scope-and-sequence.md:94 | `coins before and after 1982 (the case whose answer is known by design)` | `independent random samples from the two defined mint-date stocks on either side of 1982 (the metal change gives an expected difference)`

Edit: docs/courses/statistics/scope-and-sequence.md:98 | `days 117 and 119, coins weighed in class` | `days 117 and 119, random samples drawn from the defined mint-date stocks and weighed in class`

Edit: data/plans/statistics/days.csv:118 [day 117, note] | `masses of US one-cent coins minted before and after the 1982 change of metal, weighed in class (1982 excluded; a school without a scale uses a set invented for practice from the mint's published specified masses, labeled so).` | `Weigh the sampled coins on a 0.01 gram scale. Define the available stock and mint-date groups before weighing, excluding 1982. Draw coins at random within each group, using at most 10 percent of its stock or accounting for finite-population sampling. Name each stock in the conclusion. For supplied data, give the sampling design. Without a scale, use documented random-sample data or simulate the sampling from defined stocks and label the data invented for practice.`

Edit: data/plans/statistics/days.csv:120 [day 119, note] | `masses of US one-cent coins minted before and after the 1982 change of metal, weighed in class (1982 excluded; a school without a scale uses a set invented for practice from the mint's published specified masses, labeled so).` | `Weigh the sampled coins on a 0.01 gram scale. Define the available stock and mint-date groups before weighing, excluding 1982. Draw coins at random within each group, using at most 10 percent of its stock or accounting for finite-population sampling. Name each stock in the conclusion. For supplied data, give the sampling design. Without a scale, use documented random-sample data or simulate the sampling from defined stocks and label the data invented for practice.`

Edit: data/plans/statistics/days.csv:121 [day 120, note] | `masses of US one-cent coins minted before and after the 1982 change of metal, weighed in class (1982 excluded; a school without a scale uses a set invented for practice from the mint's published specified masses, labeled so).` | `Weigh the sampled coins on a 0.01 gram scale. Define the available stock and mint-date groups before weighing, excluding 1982. Draw coins at random within each group, using at most 10 percent of its stock or accounting for finite-population sampling. Name each stock in the conclusion. For supplied data, give the sampling design. Without a scale, use documented random-sample data or simulate the sampling from defined stocks and label the data invented for practice.`

Edit: data/plans/statistics/days.csv:129 [day 128, note] | `masses of US one-cent coins minted before and after the 1982 change of metal, weighed in class (1982 excluded; a school without a scale uses a set invented for practice from the mint's published specified masses, labeled so).` | `Weigh the sampled coins on a 0.01 gram scale. Define the available stock and mint-date groups before weighing, excluding 1982. Draw coins at random within each group, using at most 10 percent of its stock or accounting for finite-population sampling. Name each stock in the conclusion. For supplied data, give the sampling design. Without a scale, use documented random-sample data or simulate the sampling from defined stocks and label the data invented for practice.`

Edit: data/plans/statistics/days.csv:130 [day 129, note] | `The pooled two-sample t is left out.` | `Use the independent samples from the two defined mint-date stocks. Report the difference for those stocks. The pooled two-sample t is left out.`

Ripple: docs/courses/statistics/frame.md:14; docs/courses/statistics/scope-and-sequence.md:94, :98; data/plans/statistics/days.csv:118, :120, :121, :129, :130; docs/reviews/frame-statistics-2026-11-16.md:198 (historical); docs/reviews/frame-statistics-fixes-2026-11-16.md:16 (historical).

### 6. data/progressions/math.csv:353 stat-investigation-project | align | downstream

Why: Anonymous volunteer responses alone support neither population inference nor a treatment comparison. The two designs already required at docs/courses/statistics/frame.md:15 and data/plans/statistics/days.csv:48 fit the participation safeguards at docs/courses/statistics/scope-and-sequence.md:112.

Edit: data/progressions/math.csv:353 [stat-investigation-project, notes] | `Teacher note: questions avoid collecting sensitive personal data; surveys of classmates are anonymous and voluntary.` | `Teacher note: Before collection, approve either a random sample from a defined public data file or a harmless randomized class experiment with volunteers. In the first case conclusions concern the sampling frame. In the second, causal conclusions concern the participating volunteers. Keep class data anonymous and nonsensitive. A student aged 18 or older receives any applicable family note and makes their own participation choice under school rules.`

Ripple: docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:5634 (record of earlier wording).

### 7. data/plans/statistics/days.csv:105 stat-test-proportion, stat-confidence-proportion | align | content

Why: The two-sided null-based z test and sample-based z interval use different standard errors: with 16 successes in 100 and a null proportion of 0.10, the 5 percent test rejects, while the ordinary 95 percent interval includes 0.10. The matching two-sample t procedures already have their own home at data/progressions/math.csv:350.

Edit: data/plans/statistics/days.csv:105 [day 104, goal] | `Test a claimed percent with the microdata sample, then set the test beside the interval for the same data and explain how the two agree.` | `Test a claimed proportion of eligible records in the dated file. Compare the one-proportion z test with the one-proportion z interval on the same data. Explain the result from the two standard errors. Exact agreement for a two-sided test and interval requires matching methods and levels.`

Ripple: none.

### 8. data/plans/statistics/days.csv:98 stat-confidence-proportion | align | content

Why: Clustering and weighting can change sampling variance in either direction. Unit 7 already asks why the design-based margin differs from the simple formula at docs/courses/statistics/frame.md:94.

Edit: data/plans/statistics/days.csv:98 [day 97, goal] | `Read the national seat-belt use survey's published estimate and margin beside an interval from a supplied simple random sample of observations, and explain why a clustered or weighted survey's margin is wider than the simple formula.` | `Compare the reported survey margin with the simple-random-sample margin. Name the differences in target population and sampling design. Explain why a simple formula need not reproduce the reported margin.`

Edit: docs/courses/statistics/frame.md:14 | `with why a clustered survey's margin is wider than the simple formula gives` | `with the two target populations and designs named to explain why the simple formula need not reproduce the reported margin`

Ripple: docs/courses/statistics/frame.md:14; docs/reviews/frame-statistics-2026-11-16.md:64 (historical).

### 9. data/progressions/math.csv:371 calc-improper-integrals | owner | standards

Why: CUR-CA.18 covers unbounded integrands at data/standards/curio-math-electives.txt:60. The row and both teaching routes specify an unbounded endpoint, so an interior singularity would add a distinct case to teaching and assessment.

Edit: data/progressions/math.csv:371 [calc-improper-integrals, notes] | `Use 1/x as the boundary case that diverges at both ends.` | `Use 1/x as the boundary case that diverges at both ends. For an interior singularity c, split at c, take the two one-sided limits independently, and add only when both are finite. Test 1/x on [−1,1] against this rule.`

Edit: docs/courses/calculus/frame.md:111 | `Improper integrals over unbounded intervals or with an integrand unbounded at an endpoint, evaluated as limits, convergence decided,` | `For an interior singularity, split at the singularity and require both one-sided integrals to converge independently. Use 1/x on [−1,1]. Improper integrals over unbounded intervals or with an integrand unbounded at an endpoint are evaluated as limits, with`

Edit: docs/courses/calculus/scope-and-sequence.md:72 | `Improper integrals follow the methods that evaluate them (days 90 and 91)` | `Improper integrals follow the methods that evaluate them (days 90 and 91, including independent one-sided limits at an interior singularity on day 91)`

Edit: docs/courses/calculus/scope-and-sequence.md:124 | `Day 90, both kinds on one day` | `Day 90, combine the unbounded-interval and endpoint examples with 1/x on [−1,1], split at zero and checked by independent one-sided limits`

Edit: data/plans/calculus/days.csv:92 [day 91, note] | `Base CC 8.1.` | `Base CC 8.1. For an interior singularity c, split at c, take the two one-sided limits independently, and add only when both are finite. Test 1/x on [−1,1] against this rule.`

Edit: data/plans/calculus/days.csv:93 [day 92, goal] | `improper integrals of both kinds` | `improper integrals over an unbounded interval and at an unbounded integrand, including an interior singularity requiring two independent one-sided limits`

Ripple: docs/courses/calculus/frame.md:111; docs/courses/calculus/scope-and-sequence.md:72, :124; data/plans/calculus/days.csv:92, :93.

Options: Teach and assess the split at an interior singularity, or narrow CUR-CA.18 to unbounded endpoints and unbounded intervals.

Recommend: Keep the broad outcome and use 1/x on [−1,1] for the independent one-sided limits on both routes.

### 10. data/progressions/math.csv:368 calc-fundamental-theorem | align | content

Why: The theorem applies at continuity points of the rate, and a differentiable moving upper limit contributes its derivative. A jump can give the accumulation graph a corner, so the present unconditional statement fails even for a piecewise constant rate.

Edit: data/progressions/math.csv:368 [calc-fundamental-theorem, notes] | `Explain and use both parts of the fundamental theorem of calculus: a function defined as the accumulation of a rate has that rate as its derivative (including with a variable upper limit and the chain rule), and a definite integral can be evaluated with any antiderivative; read accumulation functions from a graph of the rate.` | `For continuous f, if A(x) is the integral of f from a to x, then A′(x)=f(x). For differentiable g with values in the domain of A, the derivative of A(g(x)) is f(g(x))g′(x). If F′=f on [a,b], the integral from a to b is F(b)−F(a). Read an accumulation graph from a rate graph. At a jump compare the one-sided slopes.`

Edit: data/standards/curio-math-electives.txt:57 | `Explain and use both parts of the fundamental theorem of calculus: a function defined as an accumulation of a rate has that rate as its derivative, and a definite integral can be evaluated with any antiderivative.` | `For continuous f, if A(x) is the integral of f from a to x, then A′(x)=f(x). For differentiable g with values in the domain of A, the derivative of A(g(x)) is f(g(x))g′(x). If F′=f on [a,b], the integral from a to b is F(b)−F(a).`

Edit: docs/courses/calculus/frame.md:110 | `Both parts of the fundamental theorem: a function defined as the accumulation of a rate has that rate as its derivative (with a variable upper limit and with the chain rule), and a definite integral can be evaluated with any antiderivative; accumulation functions read from a graph of the rate (CUR-CA.15).` | `For continuous f, if A(x) is the integral of f from a to x, then A′(x)=f(x). For differentiable g with values in the domain of A, the derivative of A(g(x)) is f(g(x))g′(x). If F′=f on [a,b], the integral from a to b is F(b)−F(a). Read an accumulation graph from a rate graph and compare the one-sided slopes at a jump (CUR-CA.15).`

Edit: data/plans/calculus/days.csv:71 [day 70, goal] | `Read an accumulation function from a graph of the rate: where it grows, shrinks and is largest.` | `Read an accumulation function from a graph of the rate: where it grows, shrinks and is largest. At a jump in the rate, compare the one-sided slopes of the accumulation graph.`

Edit: data/plans/calculus/days.csv:72 [day 71, goal] | `Explain why the accumulation of a rate has that rate as its derivative, including a variable upper limit and the chain rule.` | `For a continuous rate f, explain why A(x), the accumulation from a to x, has derivative f(x). With a differentiable upper limit g(x), explain why the derivative is f(g(x))g′(x).`

Edit: data/plans/calculus/days.csv:73 [day 72, goal] | `Practice derivatives of accumulation functions, with constant and variable limits and the chain rule.` | `Practice derivatives of accumulations of continuous rates, with constant and differentiable variable limits. Include the chain-rule factor for each moving limit.`

Ripple: data/standards/curio-math-electives.txt:57; docs/courses/calculus/frame.md:110; data/plans/calculus/days.csv:71, :72, :73.

### 11. data/progressions/math.csv:382 calc-taylor-polynomials | align | content

Why: At x=0.1 the degree-zero Maclaurin polynomial for x−10x² is exact, while the degree-one error is 0.1. Comparing actual errors on day 146 and justifying accuracy on days 148 and 149 preserves the sequence at docs/courses/calculus/scope-and-sequence.md:102.

Edit: data/progressions/math.csv:382 [calc-taylor-polynomials, notes] | `Build Taylor and Maclaurin polynomials for a function at a point, see them hug the graph more closely as the degree rises, use them to approximate values, and bound the error with the Lagrange error bound.` | `Build Taylor and Maclaurin polynomials for a function at a point and use them to approximate values. Compare the actual errors at a fixed input for several degrees. Use the Lagrange remainder bound on the interval between the center and that input to justify a chosen accuracy.`

Edit: docs/courses/calculus/frame.md:116 | `seen to hug the graph more closely as the degree rises, used to approximate values, with the error bounded by the Lagrange error bound` | `used to approximate values and compare actual errors at a fixed input across degrees, with a chosen accuracy justified by the Lagrange remainder bound on the interval from center to input`

Edit: docs/courses/calculus/frame.md:20 | `partial sums of a series and Taylor polynomials closing in on a graph` | `partial sums of a series and Taylor polynomials of different degrees compared with the function at a fixed input`

Edit: docs/courses/calculus/frame.md:116 | `a graphing tool (Taylor polynomials closing in on a graph; paper path: printed tables)` | `a graphing tool (compare Taylor approximation errors at a fixed input across degrees; paper path: printed tables)`

Edit: data/plans/calculus/days.csv:147 [day 146, goal] | `Build Taylor polynomials at a point other than 0 and see them hug the graph more closely as the degree rises.` | `Build Taylor polynomials at a point other than 0. Compare the actual errors at a fixed input for several degrees.`

Edit: data/plans/calculus/days.csv:147 [day 146, note] | `Polynomials closing in on a graph` | `Compare the function and the approximations at the same input`

Ripple: docs/courses/calculus/frame.md:20, :116; data/plans/calculus/days.csv:147.

### 12. data/progressions/math.csv:310 pc-polynomial-complex-zeros | owner | standards

Why: Neither rational candidate is a zero of x³−x−1, and the unit excludes general cubic and quartic formulas at docs/courses/precalculus/frame.md:121. Specifying which unseen polynomials or clues qualify sets the boundary of the assessment.

Edit: data/progressions/math.csv:310 [pc-polynomial-complex-zeros, notes] | `then find every zero of a polynomial of degree 3 or 4, real and complex, with the factor theorem, rational candidates and conjugate pairs, and write it as a product of linear factors (CUR-PC.2).` | `then apply CUR-PC.2. For a cubic or quartic with integer coefficients, find rational zeros by testing candidates and use the factor theorem and complex conjugacy. Select or supply enough zeros or factors to reduce the remaining factor to degree at most two. Find all zeros exactly and write the complete linear factorization, including its leading coefficient.`

Edit: data/standards/curio-math-electives.txt:7 | `Find every zero of a polynomial of degree 3 or 4 with integer coefficients, real and complex, using the factor theorem, rational candidates and conjugate pairs, and write the polynomial as a product of linear factors.` | `For a cubic or quartic with integer coefficients, given enough rational zeros, factors or nonreal zeros to reduce the remaining factor to degree at most two, find all zeros exactly and write the complete linear factorization, including its leading coefficient. Use the factor theorem, rational candidates and conjugate pairs where applicable.`

Edit: docs/courses/precalculus/frame.md:121 | `then every zero of a polynomial of degree 3 or 4 with integer coefficients, real and complex, found with the factor theorem, rational candidates and conjugate pairs, and the polynomial written as a product of linear factors (CUR-PC.2)` | `then complete the linear factorization, including its leading coefficient, for a cubic or quartic with integer coefficients. Select examples with enough rational zeros obtainable by the factor theorem, or supply further factors or nonreal zeros so that conjugacy and division leave at most a quadratic (CUR-PC.2)`

Edit: docs/courses/precalculus/scope-and-sequence.md:59 | `so that day 21's rational candidates and day 22's conjugate pairs can find every zero` | `so that students test rational candidates and use conjugate pairs. Select or supply enough zeros or factors to leave at most a quadratic`

Edit: docs/courses/precalculus/scope-and-sequence.md:115 | `CUR-PC.2 (every zero of a quartic)` | `CUR-PC.2 (every zero of a quartic with enough obtainable or supplied zeros or factors to leave at most a quadratic)`

Edit: data/plans/precalculus/days.csv:22 [day 21, goal] | `Find the real zeros of a cubic with integer coefficients from rational candidates and the factor theorem.` | `Use rational candidates and the factor theorem to find a rational zero of a selected cubic with integer coefficients. Solve the remaining quadratic to identify all real zeros.`

Edit: data/plans/precalculus/days.csv:23 [day 22, goal] | `Use conjugate pairs to find every zero of a quartic, real and complex, and write it as a product of linear factors.` | `Use a supplied nonreal zero of a quartic with integer coefficients and its conjugate to find a quadratic factor. Solve the remaining quadratic and give the complete linear factorization, including the leading coefficient.`

Edit: data/plans/precalculus/days.csv:24 [day 23, goal] | `Practice finding every zero of degree 3 and 4 polynomials and writing each as a product of linear factors, checked against a graph.` | `Practice finding every zero of selected cubics and quartics with integer coefficients. Use obtainable rational zeros or supplied factors or nonreal zeros to reduce the remaining factor to degree at most two. Include the leading coefficient and check against a graph.`

Edit: data/plans/precalculus/days.csv:32 [day 31, goal] | `every zero of a polynomial` | `every zero and the complete linear factorization of a selected cubic or quartic with enough obtainable or supplied zeros or factors to leave at most a quadratic`

Edit: data/plans/precalculus/days.csv:48 [day 47, note] | `CUR-PC.2, every zero of a quartic` | `CUR-PC.2, every zero of a quartic with enough obtainable or supplied zeros or factors to leave at most a quadratic`

Ripple: data/standards/curio-math-electives.txt:7; docs/courses/precalculus/frame.md:11, :121; docs/courses/precalculus/scope-and-sequence.md:59, :61, :115; data/plans/precalculus/days.csv:22, :23, :24, :32, :48; docs/reviews/frame-precalculus-2026-11-16.md:123, :124 (historical); docs/reviews/frame-precalculus-fixes-2026-11-16.md:12 (historical).

Options: Use selected cubics and quartics with enough factors obtainable by the taught methods or supplied as clues, or require only unprompted problems chosen to have enough discoverable rational factors.

Recommend: Allow supplied factors or nonreal zeros when needed, while retaining unseen items that ask students to find rational zeros themselves.

### 13. data/progressions/math.csv:328 pc-conics | owner | standards

Why: Completing the square cannot remove the xy term in xy=1, and the course already excludes rotations. The report also proposes excluding cases such as x²+y²=0, which meets the no-xy condition and gives one point, so choosing whether to assess such cases sets a further boundary.

Edit: data/progressions/math.csv:328 [pc-conics, notes] | `a general second-degree equation` | `a second-degree equation with no xy term that represents a nondegenerate real conic`

Edit: data/standards/curio-math-electives.txt:18 | `a general second-degree equation` | `a second-degree equation with no xy term that represents a nondegenerate real conic`

Edit: docs/courses/precalculus/frame.md:128 | `a general second-degree equation (no xy term)` | `a second-degree equation with no xy term that represents a nondegenerate real conic`

Edit: docs/courses/precalculus/scope-and-sequence.md:101 | `completing the square puts a general equation in standard form last` | `completing the square puts a second-degree equation with no xy term that represents a nondegenerate real conic in standard form last`

Edit: data/plans/precalculus/days.csv:141 [day 140, goal] | `a general second-degree equation with no xy term` | `a second-degree equation with no xy term that represents a nondegenerate real conic`

Edit: data/plans/precalculus/days.csv:142 [day 141, goal] | `general second-degree equations` | `second-degree equations with no xy term that represent nondegenerate real conics`

Ripple: data/standards/curio-math-electives.txt:18; docs/courses/precalculus/frame.md:128; docs/courses/precalculus/scope-and-sequence.md:101; data/plans/precalculus/days.csv:141, :142; data/plans/precalculus/source-map.csv:61; docs/worksheets/math.md:560; docs/agents/gap/algebra-rows.csv:98; docs/agents/trim/input/math.csv:560; docs/reviews/frame-precalculus-2026-11-16.md:70, :71 (historical).

Options: Restrict assessed equations to real, nondegenerate, axis-aligned conics, or also teach students to recognize point, line-pair, single-line and empty cases after completing the square.

Recommend: Use the real, nondegenerate restriction to match the circle, ellipse, parabola and hyperbola examples in unit 9.

### 14. data/progressions/math.csv:314 pc-special-angles-symmetry | align | standards

Why: F-TF.A.3 says x is any real number at data/standards/ccss-math-standards.txt:435. Precalculus already teaches the general identities and tangent's oddness and period and assesses them at data/plans/precalculus/days.csv:52,53,65.

Edit: data/progressions/math.csv:314 [pc-special-angles-symmetry, notes] | `Use the 30-60-90 and 45-45-90 triangles to find exact sine, cosine and tangent of pi/6, pi/4 and pi/3, and the unit circle to find them for every multiple of these, from pi minus x, pi plus x and 2pi minus x (F-TF.A.3); explain with the unit circle why sine is odd, cosine is even and both are periodic (F-TF.A.4).` | `Derive exact values at π/6, π/4 and π/3 with special triangles, then use reference angles to find values at their multiples. For any real x, use the unit circle to express sine, cosine and tangent at π−x, π+x and 2π−x in terms of their values at x wherever defined (F-TF.A.3). Explain why sine and tangent are odd and cosine is even, why sine and cosine have period 2π, and why tangent has period π (F-TF.A.4).`

Edit: docs/courses/precalculus/frame.md:123 | `Exact sine, cosine and tangent of pi/6, pi/4 and pi/3 from the 30-60-90 and 45-45-90 triangles, and of every multiple of them on the unit circle from pi minus x, pi plus x and 2pi minus x (F-TF.A.3); the unit circle used to explain why sine is odd, cosine is even and both are periodic (F-TF.A.4)` | `Derive exact values at π/6, π/4 and π/3 with special triangles, then use reference angles to find values at their multiples. For any real x, use the unit circle to express sine, cosine and tangent at π−x, π+x and 2π−x in terms of their values at x wherever defined (F-TF.A.3). Explain why sine and tangent are odd and cosine is even, why sine and cosine have period 2π, and why tangent has period π (F-TF.A.4)`

Ripple: docs/courses/precalculus/frame.md:123.

### 15. data/progressions/math.csv:315 pc-trig-graphs | align | standards

Why: An unbounded tangent graph has no finite amplitude. The owning Precalculus row and the Algebra II handoff already distinguish the applicable graph features at data/progressions/math.csv:315 and :301.

Edit: data/standards/curio-math-electives.txt:11 | `Find the values of all six trigonometric functions from the unit circle, and graph them, including secant, cosecant and cotangent as reciprocals, with changes of amplitude, period, phase shift and midline, and write a rule from a graph.` | `Find the values of all six trigonometric functions from the unit circle and graph them, using reciprocal relationships for secant, cosecant and cotangent. For sine and cosine, identify amplitude, period, phase shift and midline. For tangent, cotangent, secant and cosecant, identify period, shifts, vertical scale and vertical asymptotes. Write a rule from a graph.`

Edit: docs/courses/precalculus/frame.md:123 | `The values of all six trigonometric functions found from the unit circle, and all six graphed, secant, cosecant and cotangent as reciprocals, with amplitude, period, phase shift and midline, and a rule written from a graph` | `Find the values of all six trigonometric functions from the unit circle and graph them, using reciprocal relationships for secant, cosecant and cotangent. For sine and cosine, identify amplitude, period, phase shift and midline. For tangent, cotangent, secant and cosecant, identify period, shifts, vertical scale and vertical asymptotes. Write a rule from a graph`

Edit: docs/courses/precalculus/frame.md:51 | `sine, cosine and tangent graphed with amplitude, midline and period` | `sine and cosine graphed with amplitude, midline and period, and tangent with period, zeros, excluded inputs and vertical asymptotes`

Edit: docs/courses/precalculus/scope-and-sequence.md:73 | `describe a graph's four changes (4.2)` | `describe amplitude, period, phase shift and midline for sine and cosine, and period, shifts, vertical scale and vertical asymptotes for the other four graphs (4.2)`

Ripple: data/standards/curio-math-electives.txt:11; docs/courses/precalculus/frame.md:51, :123; docs/courses/precalculus/scope-and-sequence.md:73; data/progressions/parts/math-hs.csv:78 (historical core row); docs/reviews/progression-math-codex-2026-11-13.md:104 (historical quotation of the fault).

### 16. data/progressions/math.csv:326 pc-complex-polar | align | content

Why: The row's worked product and Precalculus day 124 already multiply moduli and add arguments. For a nonzero number with argument 120°, cubing gives argument 360°, equivalent to 0°.

Edit: data/progressions/math.csv:326 [pc-complex-polar, notes] | `; powers by repeated multiplication of moduli and arguments are shown, roots of complex numbers are an extension only.` | `. For a nonzero complex number and a positive integer n, raise the modulus to the nth power and add the argument n times. The new argument is nθ modulo 2π. Roots of complex numbers are an extension.`

Ripple: none.

### 17. docs/courses/precalculus/frame.md:15 pc-inverse-trig | align | downstream

Why: The tide task's checklist ends at validation. Precalculus already requires revision and reporting within the allotted modeling time at docs/courses/precalculus/frame.md:12 and docs/RUBRIC-MATH-HS.md:91,92.

Edit: docs/courses/precalculus/frame.md:15 | `assumptions, model, solve with an inverse function, interpret, check against the tide table` | `assumptions, model, solve with an inverse function, interpret, check against the tide table, revise the model or its range of use, report the revised prediction and discrepancy`

Edit: docs/courses/precalculus/frame.md:123 | `the tide task taken through a compact modeling cycle` | `the tide task carried through validation against the station table, revision of the model or its stated range and a short report of the revised prediction and discrepancy`

Edit: docs/courses/precalculus/scope-and-sequence.md:71 | `assumptions, model, solve with an inverse, interpret, check against the table` | `assumptions, model, solve with an inverse, interpret, check against the table, revise the model or its range and report the revised prediction and discrepancy`

Edit: data/plans/precalculus/days.csv:64 [day 63, goal] | `and check the answer against the tide table.` | `and check the answer against the tide table, then revise the model or its range and report the revised prediction.`

Edit: data/plans/precalculus/days.csv:64 [day 63, note] | `Ours (the compact cycle: assumptions, model, solve with an inverse, interpret, check).` | `Ours. State assumptions, model, solve with an inverse and interpret. After comparing the predicted crossing time with the tide table, revise the model or its stated range of use. Report the revised prediction, the discrepancy and what the station data support. Reserve the closing minutes of day 63 for the revision and short written report.`

Ripple: docs/courses/precalculus/frame.md:123; docs/courses/precalculus/scope-and-sequence.md:71; data/plans/precalculus/days.csv:64; docs/reviews/frame-precalculus-2026-11-16.md:161, :162, :275 (historical); docs/reviews/frame-english-language-development-grades-9-to-12-codex-2026-11-25.md.log:7183 (record of day 63); docs/reviews/frame-precalculus-fixes-2026-11-16.md:14 (historical).

### 18. docs/courses/statistics/scope-and-sequence.md:38 stat-categorical-data | owner | downstream

Why: Day 2 and the source map explicitly teach measurement levels, but CUR-ST.1 and its prerequisite cover categorical summaries and conditional frequencies. Removing the classification or making it a new outcome changes the planned content and the basis for calling this day review.

Edit: data/plans/statistics/days.csv:3 [day 2, goal] | `Describe the distribution of a categorical variable with bar charts and relative frequencies, and name its level of measurement, in first-year college vocabulary.` | `Summarize a categorical variable with counts, relative frequencies and a labeled bar chart. Identify the numerator for each category and the total number of observations in the group used as its denominator.`

Edit: data/plans/statistics/days.csv:3 [day 2, note] | `Base OS 1.3 (levels of measurement) and OS 2.1 (bar graphs).` | `Base OS 1.3 (frequency tables) and OS 2.1 (bar graphs).`

Edit: docs/courses/statistics/scope-and-sequence.md:38 | `bar charts and levels of measurement on day 2` | `bar charts and the denominators of relative frequencies on day 2`

Edit: docs/courses/statistics/scope-and-sequence.md:134 | `2 (bar charts and levels of measurement, review)` | `2 (bar charts and denominators of relative frequencies, review)`

Edit: data/plans/statistics/source-map.csv:4 [OS 1.3, why] | `Frequency tables on day 1, levels of measurement on day 2.` | `Frequency tables on day 1 and relative-frequency denominators on day 2. Omit the source's measurement-level classification.`

Edit: docs/courses/statistics/frame.md:156 | `1.3 Frequency, frequency tables, and levels of measurement | 1 | keep | |` | `1.3 Frequency, frequency tables, and levels of measurement | 1 | split | Keep frequency tables and relative-frequency denominators. Omit measurement-level classification. |`

Ripple: data/plans/statistics/days.csv:3; docs/courses/statistics/scope-and-sequence.md:134; data/plans/statistics/source-map.csv:4; docs/courses/statistics/frame.md:156.

Options: Remove measurement levels from the assigned lesson and keep day 2 as review, or add them to the grade 12 row and outcome, teach and assess them, and recount review minutes on both routes.

Recommend: Keep day 2 as review and use its bar-chart work to practice interpreting denominators.

### 19. docs/courses/statistics/frame.md:79 stat-position-normal | align | downstream

Why: Algebra II introduces the marked density at data/progressions/math.csv:304. The Statistics row retrieves it before inverse area lookup and changes of units at :334, so both its incoming and outgoing model entries remain appropriate.

Edit: docs/courses/statistics/frame.md:79 | `Introduced here: stat-position-normal (a normal density with its mean, standard deviation and shaded area marked)` | `Algebra II, alg2-normal-distributions, grade 11.`

Edit: docs/courses/statistics/frame.md:88 | `Introduces the normal-curve model; reactivates two-way-table and box-plot.` | `Retrieve the normal curve with its mean, standard deviation and shaded area. On day 13 work backward from a stated area to the cutoff. Reactivate the two-way table and box plot.`

Edit: data/plans/statistics/days.csv:13 [day 12, note] | `Model introduced: normal-curve.` | `Retrieve the normal curve with its mean, standard deviation and shaded area. On day 13 work backward from a stated area to the cutoff.`

Ripple: docs/courses/statistics/frame.md:88; data/plans/statistics/days.csv:13; docs/reviews/frame-statistics-2026-11-16.md:185 (historical).

### 20. data/progressions/math.csv:307 pc-function-analysis, pc-informal-limits, calc-limits-meaning | align | downstream

Why: The receiving Precalculus row explicitly assigns formal notation to Calculus at data/progressions/math.csv:331. Calculus day 1 already asks students to write a limit in that notation at data/plans/calculus/days.csv:2.

Edit: data/progressions/math.csv:307 [pc-function-analysis, notes] | `Limits: end behaviour described in words and arrows, not with limit notation (that is pc-informal-limits).` | `Limits: Describe end behavior in words and arrows. Precalculus unit 10 develops informal limits with tables and graphs. Calculus unit 1 introduces formal limit notation.`

Ripple: none.

Owner list:

- Finding 1. Choose who handles the ellipse pins. I recommend teacher setup, removal and counting, with blunt pegs available.

- Finding 4. Decide whether students must compare two states separately and together for credit. I recommend including all three comparisons.

- Finding 9. Decide whether a blowup inside the integration interval is required. I recommend teaching and assessing it using one example.

- Finding 12. Decide what clues an exact factoring problem may give. I recommend enough information to reach a quadratic using the methods students learned.

- Finding 13. Choose whether students must classify equations that give a point, lines or no real graph. I recommend assessing only the four familiar real curves.

- Finding 18. Decide whether naming measurement levels is a grade 12 outcome. I recommend using day 2 for bar charts and denominators.
