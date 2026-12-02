STATUS: DONE
Source: _scratch\codex-night\reports\v80-prog-computer-science-9101112.md
Counts: align 12, owner 3, stale 0, disagree 0.

### 1. data/progressions/computer-science.csv:193 g12-evaluate-ai-output | align | credit

Why: The class may have a model that an individual student did not help create. The decision in docs/courses/computer-science-grade-12/frame.md:154-157,340-342 gives that student partial Specialty I credit and allows full HS-ALG-PS-05 credit.

Edit: data/progressions/computer-science.csv:193 (g12-evaluate-ai-output, notes) | `the class model from g11-build-ml-model (or, for a class with no grade 11 model, a supplied saved model with its test-table)` | `a model the student helped create, such as their grade 11 model`

Edit: data/progressions/computer-science.csv:193 (g12-evaluate-ai-output, notes) | `where in its design or data each comes from.` | `where in its design or data each comes from. A student who has no model they helped create uses the supplied model and test table. Record S1-AIN-HR-09 as part met for that student. HS-ALG-PS-05 can still be met in full.`

Edit: docs/courses/computer-science-grade-12/scope-and-sequence.md:71 | `(about 10); for HS-SOC-HU-44,` | `(about 10 minutes). Record S1-AIN-HR-09 as part met for a student who analyzes a supplied model in place of one they helped create. HS-ALG-PS-05 can still be met in full. For HS-SOC-HU-44, ask for`

Edit: docs/courses/computer-science-grade-12/scope-and-sequence.md:194 | `| S1-AIN-HR-09 | 4 (half), 5 | 10; 24 |` | `| S1-AIN-HR-09 | 4 (half), 5 | 10 and 24 (part met for a student who analyzes a supplied model in place of one they helped create) |`

Edit: docs/courses/computer-science-grade-12/frame.md:235 | `A student with no grade 11 model uses a supplied saved model's test-table` | `A student with no model they helped create uses a supplied saved model's test-table`

Edit: data/plans/computer-science-grade-12/days.csv:5 (day 4, note) | `A student with no grade 11 model uses the supplied saved model` | `A student with no model they helped create uses the supplied saved model`

Ripple: docs/courses/computer-science-grade-12/scope-and-sequence.md:70-71,194, docs/courses/computer-science-grade-12/frame.md:235, data/plans/computer-science-grade-12/days.csv:5. Recorded copies: docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:3167, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1455.

### 2. docs/courses/computer-science-grade-11/scope-and-sequence.md:96 g11-build-ml-model | owner | course agreement

Why: Both shortened calendars fold day 43 (lines 84 and 96). Day 43 is the only explicit choice in data/plans/computer-science-grade-11/days.csv:40-45, and the revised report earns credit on line 47 for a model developed for a chosen task (data/standards/csta-2026-statements.txt:119).

Edit: docs/courses/computer-science-grade-11/scope-and-sequence.md:96 | `day 44 | The claim rests on the digit model; HS-ALG-ML-08 is met on days 40 to 44` | `days 39 to 42 and 44 | On either shorter path each pair chooses its digit task on day 39, either distinguishing 7 from 1 or recognizing all supplied digits. Use the supplied digit cards, including barred and unbarred 7s, with the cases and labels for the chosen task. Pairs train and compare for that choice on days 40 to 42, then freeze the model and report on the sealed final cases on day 44. Record the chosen task on the existing report.`

Edit: data/plans/computer-science-grade-11/days.csv:40 (day 39, note) | `Unplugged, card piles.` | `Unplugged, card piles. When day 43 is folded, each pair chooses its task before making the piles: distinguish 7 from 1 using those digits, or recognize all supplied digits. Include barred and unbarred 7s in either task. Use the chosen task on days 40 to 44.`

Edit: data/plans/computer-science-grade-11/days.csv:44 (day 43, note) | `the card model on the chosen set.` | `the card model on the chosen set. When this day is folded, use the task the pair chose on day 39.`

Edit: data/plans/computer-science-grade-11/days.csv:45 (day 44, note) | `The report gets written feedback before day 45.` | `Record the task the pair chose on the report. On a shorter path this is the digit task chosen on day 39. The report gets written feedback before day 45.`

Ripple: data/plans/computer-science-grade-11/days.csv:40,44-45.

Options: Move a student choice into the digit build on the shorter paths, or keep the assigned build and record the chosen-task part as unmet.

Recommend: Move the choice to day 39 and record it in the existing report so both shorter paths retain the full opportunity within their scheduled days.

### 3. data/progressions/computer-science.csv:151 g9-det-vs-prob | align | content

Why: A random-order search can find the same unique match on every run. The existing assessment judges the steps and the random choice (docs/courses/computer-science-grade-9/frame.md:264 and scope-and-sequence.md:120-125), and the grade 8 classifier supplies error cases without establishing randomness (data/progressions/computer-science.csv:131).

Edit: data/progressions/computer-science.csv:151 (g9-det-vs-prob, notes) | `Students say which is deterministic (same output every time) and which probabilistic, and one use of each` | `With the same input and starting state, a deterministic algorithm follows fixed steps. A probabilistic algorithm makes a random choice. Its steps can differ even when its answer is always the same. Students trace the choice in the algorithm and give one use of each kind`

Edit: data/progressions/computer-science.csv:151 (g9-det-vs-prob, notes) | `Builds on g8-ml-evaluate (an output that differs and errs), not on the one-screen generated-text day.` | `Builds on g8-ml-evaluate, where students read a classifier's test results. A classification error alone tells us nothing about randomness.`

Edit: docs/courses/computer-science-grade-9/frame.md:188 | `Days 26 and 29: an output that differs and errs` | `Days 26 and 29: read the supplied classifier's test results and identify a misclassification`

Edit: docs/courses/computer-science-grade-9/frame.md:255 | `the training-set each learns from; a trained classifier is deterministic on one input, a generator often uses chance.` | `the training-set each learns from. This supplied classifier uses a fixed prediction rule. A generator often uses chance.`

Edit: data/plans/computer-science-grade-9/days.csv:30 (day 29, note) | `A trained classifier is deterministic on one input; a generator often uses chance.` | `This supplied classifier uses a fixed prediction rule. A generator often uses chance.`

Ripple: docs/courses/computer-science-grade-9/frame.md:188,255, data/plans/computer-science-grade-9/days.csv:30. Recorded copies: docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:6022, docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:3101,3168,6034, docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:4649, docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:4049,5878, docs/reviews/frame-computer-science-grade-2-codex-2026-11-25.md.log:3011,4588, docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:3636, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1413,4345, docs/reviews/frame-computer-science-grade-5-codex-2026-11-25.md.log:3934, docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:2868,3876, docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7162, docs/reviews/frame-computer-science-grade-8-codex-2026-11-25.md.log:3708,4355,4426, docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:1804,1871,2574,3006,3703,4877, docs/reviews/progression-computer-science-2026-11-19.md:57.

### 4. data/progressions/computer-science.csv:180-181 g11-training-data-review, g11-build-ml-model | align | course agreement

Why: The written review precedes the baseline build. The grade 11 frame at docs/courses/computer-science-grade-11/frame.md:273,318-321 and the scope at docs/courses/computer-science-grade-11/scope-and-sequence.md:49 reserve comparison cases for choosing changes and untouched cases for the final claim.

Edit: data/progressions/computer-science.csv:180 (g11-training-data-review, notes) | `after the review, students change the training set (add, remove or rebalance examples) and show with the same test-table whether fairness and accuracy of the output improved or worsened.` | `after the written review and the baseline run, change the training examples, retrain and compare overall accuracy and group results on the same comparison cases. State whether both fairness and accuracy improved.`

Edit: data/progressions/computer-science.csv:181 (g11-build-ml-model, notes) | `Students build a small model for a chosen task from a supplied dataset using a browser tool, split the data into training and test, and report accuracy and where it fails.` | `Choose a task. Separate training, comparison and final test cases before fitting. Build a small model from the supplied dataset using the browser tool. Use comparison results to choose changes.`

Edit: data/progressions/computer-science.csv:181 (g11-build-ml-model, notes) | `Closing session: students test one claim about their model (for example, it is right nine times in ten) against the test-table and a metric, using the test-case habit of g10-evaluate-algorithms, which is used on a model here.` | `Closing session: freeze the model and run the untouched final cases once. Use the test-table to check one claim about the model. State the final accuracy as correct out of cases tested and report where the model fails. This uses the test-case habit of g10-evaluate-algorithms.`

Edit: data/progressions/computer-science.csv:181 (g11-build-ml-model, notes) | `(choose data, split, train, test, report)` | `(choose data, split, train, compare, freeze, run the final test, report)`

Ripple: docs/courses/computer-science-grade-11/frame.md:318 (quotes the old split in the request for this correction). Recorded copies: docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:4117,4118, docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:5501, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1442,1443.

### 5. data/progressions/computer-science.csv:161 g9-device-limits | align | safety

Why: The simulator is the student activity. Teacher-only handling, USB power and the cord and battery limits are already in docs/courses/computer-science-grade-9/frame.md:148-151,257 and data/plans/computer-science-grade-9/days.csv:48.

Edit: data/progressions/computer-science.csv:161 (g9-device-limits, notes) | `Students test a physical or simulated device against a task (a counter that should handle ten events a second) and say what it can and cannot do.` | `Students use the simulator to find the first event rate at which the counter misses an event. They say whether it can handle ten events a second.`

Edit: data/progressions/computer-science.csv:161 (g9-device-limits, notes) | `A physical board is optional.` | `The teacher alone may demonstrate the same task on a low-voltage USB-powered board. Keep cords behind the table. Use no mains connections, soldering or opened battery packs.`

Ripple: Recorded copies: docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1423, docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:3016.

### 6. data/progressions/computer-science.csv:193 g12-evaluate-ai-output | owner | content

Why: Two errors in 10 tests is 20 per 100, while ten errors in 100 tests is 10 per 100. The worked comparison and the scoring instructions ask for counts without fixing group size (docs/courses/computer-science-grade-12/frame.md:170,274 and data/plans/computer-science-grade-12/days.csv:5,11), so the owner must choose what students will demonstrate.

Edit: data/progressions/computer-science.csv:193 (g12-evaluate-ai-output, notes) | `For S1-AIN-HR-09 students also count errors by group for` | `For S1-AIN-HR-09 record the errors and total tested in each supplied group for`

Edit: data/progressions/computer-science.csv:193 (g12-evaluate-ai-output, notes) | `, and compare the gaps.` | `. Compare errors per 100 cases, or compare counts when the tested groups are equally sized. A group with no tested cases has no observed error rate. State what the sample can show and one limit.`

Edit: docs/courses/computer-science-grade-12/frame.md:89 | `error counts by group` | `group error comparisons`

Edit: docs/courses/computer-science-grade-12/frame.md:154 | `error counts of S1-AIN-HR-09 are tallied by hand from a printed test-table.` | `errors and totals tested for S1-AIN-HR-09 can be tallied and compared by hand from a printed test-table.`

Edit: docs/courses/computer-science-grade-12/frame.md:170 | `tallies a model's errors by group from a test-table and shows the gaps` | `shows errors and total tested for each group and system, with errors per 100 tested for each nonempty group`

Edit: docs/courses/computer-science-grade-12/frame.md:262 | `the class model's errors counted by group` | `the model's errors and total tested compared by group`

Edit: docs/courses/computer-science-grade-12/frame.md:274 | `errors counted by group for the class model from grade 11 and for a supplied saved set from a system others made, with the gaps compared` | `the worked table shows errors and total tested in each group for each system. Pairs compare errors per 100 cases, or counts for equally sized groups, for their grade 11 model and a supplied saved set from a system others made`

Edit: docs/courses/computer-science-grade-12/frame.md:274 | `a new error-by-group table read and two limits traced to their source` | `errors and totals tested read from a new table for each system and group, group rates compared (counts suffice for equal group sizes), and two limits traced to their source`

Edit: docs/courses/computer-science-grade-12/frame.md:284 | `a short new error-by-group table with one limit traced to its source` | `a short new table with errors and totals tested for each group, one comparison using rates or equal-sized groups, and one limit traced to its source`

Edit: docs/courses/computer-science-grade-12/scope-and-sequence.md:62 | `count a model's errors by group` | `compare the systems' errors using totals tested in each group`

Edit: docs/courses/computer-science-grade-12/scope-and-sequence.md:65 | `the quantitative count (day 4)` | `the quantitative comparison (day 4)`

Edit: docs/courses/computer-science-grade-12/scope-and-sequence.md:70 | `counted errors and their sources for S1-AIN-HR-09` | `errors and totals tested by group, a comparison of rates or equal-group counts, and limits traced to their sources for S1-AIN-HR-09`

Edit: data/plans/computer-science-grade-12/days.csv:5 (day 4, goal) | `Errors counted by group: a worked count first, then pairs tally the class model's errors from grade 11 and a supplied saved set from a system others made, and compare the gaps` | `Read a worked table of errors and totals tested for each group. For the grade 11 model and the supplied system, pairs compare errors per 100 cases, or counts when the groups tested are equally sized, and state one limit of the sample`

Edit: data/plans/computer-science-grade-12/days.csv:11 (day 10, goal) | `a new error-by-group table read and two limits traced to their source` | `errors and totals tested read from a new table for each system and group, group rates compared (counts suffice for equal group sizes), and two limits traced to their source`

Edit: data/plans/computer-science-grade-12/days.csv:11 (day 10, note) | `counted errors and their sources for S1-AIN-HR-09` | `a comparison supported by the errors and total tested in each group, using rates or equal-group counts, and two limits traced to their source for S1-AIN-HR-09`

Edit: data/plans/computer-science-grade-12/days.csv:25 (day 24, goal) | `a short error-by-group table with one limit traced to its source` | `a short table with errors and totals tested for each group, one comparison using rates or equal-sized groups, and one limit traced to its source`

Edit: data/plans/computer-science-grade-12/days.csv:5 (day 4, note) | `Tool: the error-count table, or the printed test-table tallied by hand.` | `Worked example, invented groups A and B: for model 1, A has 2 errors in 10 tests and B has 10 in 100. For model 2, A has 1 error in 10 tests and B has 12 in 100. The rates per 100 are 20 and 10 for model 1, and 10 and 12 for model 2. Use the same errors and total tested columns for the actual model results on screen or on paper.`

Ripple: docs/courses/computer-science-grade-12/frame.md:89,154,170,262,274,284, docs/courses/computer-science-grade-12/scope-and-sequence.md:62,65,70, data/plans/computer-science-grade-12/days.csv:5,11,25. Recorded copies: docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:2468,2480,2572,2584,4944,4956,5875,5887,6129,6205, docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:2030,2042,2134,2146,2329,2528,2930,2942,3167, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1455, docs/reviews/sequence-computer-science-grade-12-2026-11-26.md:205.

Options: Supply only equally sized, nonempty groups and score the count comparison, or teach and score errors per 100 for unequal groups and permit counts for equal groups.

Recommend: Use rates for unequal groups and accept counts for equal groups so students can interpret the model results they actually have.

### 7. data/progressions/computer-science.csv:186,193 g11-evaluate-generated-code, g12-evaluate-ai-output | align | content

Why: Both progression rows explicitly supply correct and flawed examples. The grade 11 judgment of fit (data/plans/computer-science-grade-11/days.csv:20) and the grade 12 right-answer anchor (data/plans/computer-science-grade-12/days.csv:2) already require an evidence-based response to either result.

Edit: data/progressions/computer-science.csv:186 (g11-evaluate-generated-code, notes) | `and name the flaw.` | `and cite a failing case, or report that the sample passed the stated tests and name one limit of those tests.`

Edit: data/progressions/computer-science.csv:193 (g12-evaluate-ai-output, notes) | `name the first thing that is wrong` | `identify a supported error, bias or risk where one is present, or explain which checks support the output,`

Edit: docs/courses/computer-science-grade-11/frame.md:271 | `the largest value twice), the flaw named.` | `the largest value twice). Students cite a failing case, or report that the sample passed the stated tests and name one limit of those tests.`

Edit: docs/courses/computer-science-grade-11/frame.md:271 | `with its flaw, reliability, fit to the requirement and ownership note` | `for reliability and fit, with an ownership note and either a failing case or the tests passed and one testing limit`

Edit: docs/courses/computer-science-grade-11/scope-and-sequence.md:31 | `one unseen generated sample with its flaw, reliability, fit to the requirement and ownership note` | `one unseen generated sample judged for reliability and fit, with an ownership note and either a failing case or the tests passed and one testing limit`

Edit: data/plans/computer-science-grade-11/days.csv:19 (day 18, goal) | `and name its flaw.` | `and cite a failing case, or report that the sample passed the stated tests and name one limit of those tests.`

Edit: data/plans/computer-science-grade-11/days.csv:22 (day 21, goal) | `with its flaw and ownership note.` | `with an ownership note and either a failing case or the tests passed and one testing limit.`

Edit: data/plans/computer-science-grade-11/days.csv:22 (day 21, note) | `the sample's flaw, reliability, fit to the requirement and ownership note` | `a failing case or the tests passed and one testing limit, plus reliability, fit to the requirement and the ownership note`

Edit: docs/courses/computer-science-grade-12/frame.md:274 | `check an output against a second source, find the first thing wrong` | `check an output against a second source and support the judgment`

Edit: docs/courses/computer-science-grade-12/frame.md:274 | `naming the first thing wrong and how they would check it against a second source` | `identifying a supported error, bias or risk where one is present, or explaining which checks support the output, with a second source in either case`

Edit: data/plans/computer-science-grade-12/days.csv:3 (day 2, goal) | `naming the first thing wrong and how they would check it against a second source.` | `identifying a supported error, bias or risk where one is present, or explaining which checks support the output, with a second source in either case.`

Edit: data/plans/computer-science-grade-12/days.csv:3 (day 2, note) | `Exit ticket: one new saved answer, the first thing wrong and the second source.` | `Exit ticket: check one new saved answer against a second source. Credit an error, bias or risk supported by evidence, or an explanation of which checks support the answer.`

Edit: data/plans/computer-science-grade-12/days.csv:40 (day 39, note) | `a saved generated function checked against its requirement for the first wrong line` | `a supplied failing test traced to the first wrong line of a saved generated function`

Ripple: docs/courses/computer-science-grade-11/frame.md:271, docs/courses/computer-science-grade-11/scope-and-sequence.md:31, data/plans/computer-science-grade-11/days.csv:19,22, docs/courses/computer-science-grade-12/frame.md:274, data/plans/computer-science-grade-12/days.csv:3,40. Recorded copies: docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:5675, docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:2016,2584,2681,4123,5887,6205, docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:2146,2942,3167,4979, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1448,1455, docs/reviews/sequence-computer-science-grade-12-fixes-2026-11-26.md:33-34, docs/reviews/sequence-computer-science-grade-12-2026-11-26.md:202.

### 8. data/progressions/computer-science.csv:153 g9-algorithm-impacts | align | course agreement

Why: Grade 9 already compares both algorithms and writes a claim with case evidence, two views and one refined rule (docs/courses/computer-science-grade-9/frame.md:214,255 and data/plans/computer-science-grade-9/days.csv:32-33). Grade 11 owns the sourced audit, its limitations and a justified refinement for each algorithm (data/progressions/computer-science.csv:182).

Edit: data/progressions/computer-science.csv:153 (g9-algorithm-impacts, notes) | `Owned in grade 11; grade 9 only introduces auditing a rule-based case.` | `In grade 9 students compare supplied outputs from both rules on a small set of invented cases and identify a possible unfair outcome for each. They write a claim with case evidence, two views and one refined rule. Grade 11 owns the sourced ethical and societal audit, its limitations and a justified refinement for each algorithm.`

Edit: docs/courses/computer-science-grade-10/frame.md:181 | `A rule-based algorithm audited for where it could discriminate, on a benefit-risk-chart` | `Supplied outputs from a rule-based and a data-driven algorithm compared on the same cases, with a possible unfair outcome for each on a benefit-risk-chart`

Ripple: docs/courses/computer-science-grade-10/frame.md:181. Recorded copies: docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:902,1629,5868, docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:2233,5537, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1415, docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:2408,3008,5030.

### 9. data/progressions/computer-science.csv:175 g10-network-of-networks | align | course agreement

Why: Grade 9 day 49 recalls routes on a printed diagram (data/plans/computer-science-grade-9/days.csv:50). The strip itself last appeared in grade 8, the grade 10 frame already checks every student on day 20 (docs/courses/computer-science-grade-10/frame.md:188-191,230), and data/progressions/computer-science.csv:144 names both destinations.

Edit: docs/courses/computer-science-grade-10/scope-and-sequence.md:28 | `g8-network-failure was last used on grade 9 day 49, so it is a year-before row: the packet-strip item on day` | `Grade 9 recalled packet routes on a diagram. The physical packet-strip was last used in grade 8.`

Edit: docs/courses/computer-science-grade-10/scope-and-sequence.md:29 | `20 is a retrieval for a student who took grade 9 and readiness for the rest.` | `Check every student's ability to use the strip on day 20 before joining networks on day 24.`

Edit: data/plans/computer-science-grade-10/days.csv:21 (day 20, note) | `unit 3 readiness check for every student (for a student who took grade 9 the items are the year-before retrieval, and the teacher reads them to find who needs the worked example): the packet-strip item (g8-network-failure, last used on grade 9 day 49, so the year before: a retrieval for a student who took grade 9, readiness for the rest),` | `unit 3 readiness check for every student. Grade 9 recalled packet routes on a diagram. The physical packet-strip was last used in grade 8. Check every student's ability to use the strip (g8-network-failure) before joining networks on day 24. The year-before retrieval items for students who took grade 9 are`

Edit: data/plans/computer-science-grade-10/days.csv:25 (day 24, note) | `The packet strip comes back from grade 8 by way of grade 9 day 49 (day 20's readiness item, g8-network-failure). Packet strips.` | `Grade 9 recalled packet routes on a diagram. The physical packet-strip was last used in grade 8. Use day 20's check of every student's strip work when joining networks today.`

Edit: data/progressions/computer-science-edges.md:52 | `- g8-network-failure gives g9-network-sketch` | `- g8-network-failure gives g9-network-sketch, g10-network-of-networks`

Ripple: docs/courses/computer-science-grade-10/scope-and-sequence.md:28-29, data/plans/computer-science-grade-10/days.csv:21,25, data/progressions/computer-science-edges.md:52. Recorded copies: docs/reviews/scope-group-computer-science-2026-11-26.md:152-153,159, docs/reviews/scope-group-computer-science-fixes-2026-11-26.md:80-81.

### 10. data/progressions/computer-science.csv:150 g9-optimize-procedures, g6-procedures | align | prerequisite

Why: Grade 8's project calls a named procedure (data/progressions/computer-science.csv:145), grade 9 teaches parameters on day 15 (docs/courses/computer-science-grade-9/scope-and-sequence.md:97-99), and grade 10 traces the return to the caller (docs/courses/computer-science-grade-10/frame.md:241). Grade 9 day 5 is a worked preview (data/plans/computer-science-grade-9/days.csv:6).

Edit: data/progressions/computer-science.csv:102 (g6-procedures, notes) | `Parameters and return values wait for high school (g9-optimize-procedures).` | `Grade 9 introduces parameters in g9-optimize-procedures. Grade 10 teaches how a returned value reaches the caller in g10-analyze-code.`

Edit: data/plans/computer-science-grade-9/days.csv:14 (day 13, note) | `g8-text-project: a procedure with a parameter, a loop over a list` | `g8-text-project: trace a call to a named procedure and a loop over a list`

Ripple: data/plans/computer-science-grade-9/days.csv:14. Recorded copies: docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1364, docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:2547.

### 11. docs/courses/computer-science-grade-9/frame.md:257 g9-security-measures | align | content

Why: A screen lock enforces access through software. A cable lock and a badge-controlled door restrict physical access, as required by HS-SYS-SE-31 (data/standards/csta-2026-statements.txt:157 and data/progressions/computer-science.csv:162).

Edit: docs/courses/computer-science-grade-9/frame.md:257 | `a locked room, a screen lock, a badge` | `a locked room, a cable lock, a badge-controlled door`

Edit: data/plans/computer-science-grade-9/days.csv:51 (day 50, goal) | `a locked room, a screen lock, a badge` | `a locked room, a cable lock, a badge-controlled door`

Ripple: data/plans/computer-science-grade-9/days.csv:51. Recorded copies: docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:3170, docs/reviews/frame-computer-science-grade-8-codex-2026-11-25.md.log:4428, docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:1873,2576.

### 12. docs/courses/computer-science-grade-10/frame.md:243 g10-breach-causes | align | content

Why: HS-SYS-SE-32 asks for impacts on four groups (data/standards/csta-2026-statements.txt:158). Day 27 already names the four groups and identifies the hospital case as invented, and day 28 labels further real-case harm as possible (data/plans/computer-science-grade-10/days.csv:28-29).

Edit: docs/courses/computer-science-grade-10/frame.md:243 | `an industry (the hospital)` | `an industry (health care providers across the region coordinate service recovery)`

Edit: docs/courses/computer-science-grade-10/frame.md:243 | `a government (the rules that apply)` | `a government (the public health agency diverts staff time to coordinating the response)`

Ripple: Recorded copies: docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:964,1691,2395, docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:2295,5599,6138, docs/reviews/frame-computer-science-grade-8-codex-2026-11-25.md.log:6124, docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:2470,4691,5170.

### 13. data/progressions/computer-science.csv:201 g12-human-vs-ai | align | standards

Why: The words column names consciousness, while the debate instruction asks about ethics and responsibility alone. HS-SOC-HU-44 and the existing three-part case already require an implication for consciousness and protect the student's own view (data/standards/csta-2026-statements.txt:150, docs/courses/computer-science-grade-12/frame.md:274 and scope-and-sequence.md:69-72).

Edit: data/progressions/computer-science.csv:201 (g12-human-vs-ai, notes) | `A structured debate on how human and artificial intelligence differ and what that means for ethics and who is responsible, with two views and dated sources. Students argue the side they are given, then write which point moved them. Depth: reasoned argument from cases already met, no claims about machine minds.` | `Compare two sourced positions on what a difference between human and artificial intelligence would imply for a claim about consciousness. Use one case to debate the ethical consequence and who bears responsibility. Students argue the side they are given using dated sources, then write which point moved them. Score the reasoning and evidence. Leave personal beliefs private and the question of machine consciousness open.`

Ripple: Recorded copies: docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:3271, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1463.

### 14. data/progressions/computer-science.csv:199 g12-diverse-teams | align | standards

Why: HS-SOC-CE-45 includes using computing technology to express ideas (data/standards/csta-2026-statements.txt:142). The reading guide and scoring prompts already ask for the tool, problem, idea and contribution of different perspectives (docs/courses/computer-science-grade-12/scope-and-sequence.md:166-170 and data/plans/computer-science-grade-12/days.csv:60,64).

Edit: data/progressions/computer-science.csv:199 (g12-diverse-teams, notes) | `and met a barrier at work and opened the field to others.` | `and met a barrier at work and opened the field to others. Across the two accounts and the project log, identify a computing tool the team used, the problem it helped solve, and one idea the team expressed or helped another person express through it. Cite a decision that shows what different perspectives contributed.`

Ripple: Recorded copies: docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:3245, docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1461, docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:6711.

### 15. data/progressions/computer-science.csv:159 g9-emerging-differences | owner | standards

Why: Grade 9 already asks students to name one deployment or regulatory choice, but the report also proposes a separate consequence for people (docs/courses/computer-science-grade-9/frame.md:258 and data/plans/computer-science-grade-9/days.csv:61). Grade 10 explicitly evaluates the risks, benefits and long-term effects for people at four decision points (data/progressions/computer-science.csv:173).

Edit: data/progressions/computer-science.csv:159 (g9-emerging-differences, notes) | `how each changes what the system can and cannot do.` | `how each changes what the system can and cannot do. For the encryption case, identify one human choice about when to deploy or regulate the technology. Grade 10 owns the full evaluation across use, design, deployment and regulation in g10-human-choices.`

Ripple: Recorded copies: docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1421, docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:3014.

Options: Mirror the existing grade 9 choice prompt, or also require a consequence for people in that same ten-minute introduction.

Recommend: Mirror the choice prompt and leave evaluation of consequences with grade 10, where the full standard is owned.

Owner list:

- Finding 2. On either shorter grade 11 calendar, let pairs choose their digit task before training, or give partial credit for the assigned task. Recommend the choice.
- Finding 6. For the grade 12 model comparison, require equal-sized groups or teach students to compare rates when group sizes differ. Recommend rates for unequal groups.
- Finding 15. Should grade 9 name an encryption decision, or also explain one consequence for people? Recommend naming the decision in grade 9 and evaluating consequences in grade 10.
