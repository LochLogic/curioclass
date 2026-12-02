STATUS: DONE
Source: _scratch\codex-night\reports\v60-progx-computer-science.md
Counts: align 9, owner 2, stale 0, disagree 0.

### 1. data/progressions/computer-science.csv:13 k-public-private | align | safety

Why: The kindergarten sort authorizes telling a trusted adult a password. The grade 1 course already models declining the request and telling an adult about it on paper (data/plans/computer-science-grade-1/days.csv:5).

Edit: `data/progressions/computer-science.csv:13` (skill_id k-public-private, column notes) | `Children sort picture cards into what is fine to tell anyone (a favorite color) and what only family or a trusted adult should know (a home address, a password).` | `Use picture cards only. A favorite color may be shared. An invented address is private. A pretend account password stays with its account holder. Tell a trusted adult about a request for the password without giving the password.`

Edit: `docs/courses/computer-science-kindergarten/frame.md:190` | `a picture-card sort of what is fine to tell anyone (a favorite color) and what only family or a trusted adult should know (a home address, a password).` | `use picture cards only to sort public and private information. A favorite color may be shared. An invented address is private. A pretend account password stays with its account holder. Tell a trusted adult about a request for the password without giving the password.`

Edit: `docs/courses/computer-science-kindergarten/frame.md:166` | `what anyone may know and what only family or a trusted adult should` | `what may be shared, what is private and how to get help about a password request`

Edit: `docs/courses/computer-science-grade-1/frame.md:174` | `what anyone may know and what only family or a trusted adult should` | `what may be shared, what is private and how to get help about a password request`

Edit: `data/plans/computer-science-kindergarten/days.csv:5` (day 4, column goal) | `Sort picture cards into what is fine to tell anyone and what only family or a trusted adult should know` | `Sort picture cards into public and private information. With a pretend password card, practice telling a trusted adult about a request while keeping the password private.`

Ripple: `docs/courses/computer-science-kindergarten/frame.md:166`, `docs/courses/computer-science-kindergarten/frame.md:190`, `docs/courses/computer-science-grade-1/frame.md:174`, `data/plans/computer-science-kindergarten/days.csv:5`. Historical copies at `docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:901`, `docs/reviews/frame-computer-science-grade-2-codex-2026-11-25.md.log:2658`, `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1275`, `docs/reviews/frame-library-and-research-skills-grade-3-codex-2026-11-25.md.log:6257`.

### 2. docs/courses/computer-science-grade-7/scope-and-sequence.md:11, docs/courses/computer-science-grade-8/scope-and-sequence.md:43 g7-lists, g8-text-project | align | downstream boundary

Why: Cory expressly counted list work outside the middle school standards (docs/agents/decisions/DESK-ANSWERS.md:1731). The two middle school revisit codes can stay on the days, and the existing allocations give 3 of 50 days in grade 7 and about 4 list-day equivalents in grade 8 (docs/courses/computer-science-grade-7/frame.md:32, docs/courses/computer-science-grade-8/frame.md:77).

Edit: `docs/courses/computer-science-grade-7/scope-and-sequence.md:11` | ``- Days outside the standards (bar C1): none. The three list days 11 to 13 go past the middle school boundary on lists, but their row uses ~MS-PRO-VD-16 again (owned in grade 6), written in `codes`, so they count as standard content (begun and used-again ids are standard content), not as outside the standards. 0 of 50 teaching days. Teaching days are the 64 less the end-of-unit, check and respond days.`` | `- Days outside the standards (bar C1): list days 11 to 13, 3 of 50 teaching days on the full path (6%). The same days revisit ~MS-PRO-VD-16, owned in grade 6. Teaching days are the 64 less the end-of-unit, check and respond days.`

Edit: `docs/courses/computer-science-grade-7/scope-and-sequence.md:97` | `- **Bar C1 on the shorter path:** no day falls outside the standards on either path (0 of 46 teaching days, 0 of 45 with the fifth fold-in), since the list days carry ~MS-PRO-VD-16.` | `- **Bar C1 on the shorter path:** Count list time on days 11 and 12, including the loop trace folded into day 12, plus the retained loop-change minutes on day 16. Count each minute once. Divide the total list minutes by 45 for day-equivalents, then by 46 teaching days after four folds or 45 after the fifth. The fold plan gives no separate minute count for the loop change.`

Edit: `docs/courses/computer-science-grade-8/scope-and-sequence.md:40` | `- **Days outside the standards (bar C1).** One day: day 61, the year look-back, which has no progression row or` | `- **Days outside the standards (bar C1).** About 4 list-day equivalents plus day 61, about 5 of 52 (9.6%) on the full path.`

Edit: `docs/courses/computer-science-grade-8/scope-and-sequence.md:41` | `  code. That is 1 of the 52 teaching days, about 2 percent, under the 10 percent limit. On the shorter path day 61` | `  Count days 13 and 14 and the list portions of days 16, 17 and 20. Day 61 is the year look-back and has no progression code.`

Edit: `docs/courses/computer-science-grade-8/scope-and-sequence.md:42` | `  folds into respond day 64, so none of the 48 teaching days (42 with the spare list) falls outside the standards.` | `  With four folds, the look-back moves to respond day 64 and the list days remain, about 4 of 48 teaching days (8.3%).`

Edit: `docs/courses/computer-science-grade-8/scope-and-sequence.md:43` | `  The list work past the middle school boundary (days 13, 14 and the list parts of days 16, 17 and 20) is not counted` | `  With all six spare folds as well, day 17 folds into days 16 and 20. Count the list minutes actually retained on each host day once.`

Edit: `docs/courses/computer-science-grade-8/scope-and-sequence.md:44` | ``  here: its row uses ~MS-ALG-PS-01 and ~MS-PRO-RD-17 again, written in `codes`, so those days are standard content`` | `  Divide retained list minutes by 45 for day-equivalents and use the 42 remaining teaching days as the denominator.`

Edit: `docs/courses/computer-science-grade-8/scope-and-sequence.md:45` | `  (begun and used-again ids are standard content).` | `  The project also revisits ~MS-ALG-PS-01 and ~MS-PRO-RD-17. Keep both codes on the scheduled days.`

Edit: `data/plans/computer-science-grade-8/days.csv:15` (day 14, column note) | `List changes; ~MS-ALG-PS-01 and ~MS-PRO-RD-17 used again, so not a C1 day.` | `The list changes count toward C1. The lesson also revisits ~MS-ALG-PS-01 and ~MS-PRO-RD-17.`

Edit: `data/plans/computer-science-grade-8/days.csv:62` (day 61, column note) | `No progression row and no code: the one grade 8 day outside the standards (bar C1).` | `No progression row or code. On the full path count this day under C1 in addition to the list work in unit 2.`

Ripple: `docs/courses/computer-science-grade-7/scope-and-sequence.md:11`, `docs/courses/computer-science-grade-7/scope-and-sequence.md:97`, `docs/courses/computer-science-grade-8/scope-and-sequence.md:40-45`, `data/plans/computer-science-grade-8/days.csv:15`, `data/plans/computer-science-grade-8/days.csv:62`. Historical copies at `data/plans/defects.csv:2647-2650`, `docs/reviews/scope-group-computer-science-fixes-2026-11-26.md:36`, `docs/reviews/scope-group-computer-science-fixes-2026-11-26.md:39-40`, `docs/reviews/scope-group-computer-science-fixes-2026-11-26.md:54`.

### 3. data/progressions/computer-science.csv:180, data/progressions/computer-science.csv:181 g11-training-data-review, g11-build-ml-model | align | prerequisite order

Why: Grade 11 already reviews the data on day 38, trains a baseline on day 40, compares runs on the same cases on days 41 and 42, and opens the sealed cases on day 44 (docs/courses/computer-science-grade-11/scope-and-sequence.md:49). This preserves the order of HS-ALG-ML-07 and ML-08 while putting the Specialty comparison after the baseline exists.

Edit: `data/progressions/computer-science.csv:180` (skill_id g11-training-data-review, column notes) | `In-grade order for grade 11: this row before g11-build-ml-model, which builds on the data review written here. Specialty I addition (S1-AIN-DD-02): after the review, students change the training set (add, remove or rebalance examples) and show with the same test-table whether fairness and accuracy of the output improved or worsened.` | `Review the source, quality, representation and privacy first. Specialty I addition (S1-AIN-DD-02): after the first build, change the training examples and compare baseline and rebalanced runs on the same comparison cases. Record overall and group results in the test-table and use them to judge changes in fairness and accuracy.`

Edit: `data/progressions/computer-science.csv:181` (skill_id g11-build-ml-model, column notes) | `Students build a small model for a chosen task from a supplied dataset using a browser tool, split the data into training and test, and report accuracy and where it fails.` | `Set aside training, comparison and sealed final cases from the supplied dataset. Use a browser tool to train a small model for the chosen task. Retrain on training cases and compare the runs on the same comparison cases, using the results to choose changes. Freeze the model, then open the final cases once for the claim. Report accuracy and where the model fails.`

Edit: `data/progressions/computer-science.csv:181` (skill_id g11-build-ml-model, column notes) | `After g11-training-data-review.` | `Build after the written data review in g11-training-data-review. Its rebalance uses the baseline built here.`

Edit: `data/progressions/computer-science.csv:181` (skill_id g11-build-ml-model, column notes) | `(choose data, split, train, test, report)` | `(choose data, split, train, compare, freeze, final test, report)`

Edit: `docs/courses/computer-science-grade-11/frame.md:259` | `(choose data, split, train, test, report)` | `(choose data, split, train, compare, freeze, final test, report)`

Edit: `docs/courses/computer-science-grade-11/frame.md:259` | `Unit 4 (sessions 5 to 8 follow the lines)` | `Unit 4 (sessions 5 to 9 follow the lines)`

Edit: `docs/courses/computer-science-grade-11/frame.md:317` | `One optional` | `The`

Edit: `docs/courses/computer-science-grade-11/frame.md:318` | `   wording for the lead: g11-build-ml-model's notes say "split the data into training and test"; unit 4 now splits` | `   g11-build-ml-model notes now match unit 4. Students split the cases`

Edit: `docs/courses/computer-science-grade-11/frame.md:319` | `   into three piles (training, comparison, final test) so the final claim rests on unseen examples. Replacement` | `   into training, comparison and sealed final test piles. They choose changes on the comparison cases,`

Edit: `docs/courses/computer-science-grade-11/frame.md:320` | `   text if wanted: "split the data into a training set, a comparison set for judging changes and a final test set` | `   freeze the model, then use the final cases once to test the claim`

Edit: `docs/courses/computer-science-grade-11/frame.md:321` | `   kept unseen until the model is frozen".` | `   against previously unseen examples.`

Ripple: `docs/courses/computer-science-grade-11/frame.md:259`, `docs/courses/computer-science-grade-11/frame.md:317-321`. Historical copies at `docs/reviews/progression-computer-science-2026-11-19.md:69`, `docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:6034`, `docs/reviews/frame-computer-science-grade-2-codex-2026-11-25.md.log:3023`, `docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:3648`, `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1442`, `docs/reviews/frame-computer-science-grade-5-codex-2026-11-25.md.log:3946`, `docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:2880`, `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7174`, `docs/reviews/frame-computer-science-grade-8-codex-2026-11-25.md.log:3720`, `docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:3715`, `docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:5663`, `docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:2004`, `docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:4061`.

### 4. data/progressions/computer-science.csv:151 g9-det-vs-prob | align | wrong content

Why: The grade 9 searches can reach the same target by different routes. Days 26 to 28 distinguish the random choice in a run from a fixed classifier's repeatable error (docs/courses/computer-science-grade-9/scope-and-sequence.md:120, data/plans/computer-science-grade-9/days.csv:27).

Edit: `data/progressions/computer-science.csv:151` (skill_id g9-det-vs-prob, column notes) | `Students say which is deterministic (same output every time) and which probabilistic, and one use of each (a spreadsheet total against a recommended list or a game dice roll).` | `With the same complete input and starting state, a deterministic algorithm follows the same steps. A probabilistic algorithm makes a random choice during its run. Trace two searches that both find the same item and mark where the randomized search makes its choice. Give one use of each kind of algorithm, such as a spreadsheet total and a game dice roll.`

Edit: `data/progressions/computer-science.csv:151` (skill_id g9-det-vs-prob, column notes) | `Builds on g8-ml-evaluate (an output that differs and errs), not on the one-screen generated-text day.` | `Retrieve g8-ml-evaluate: a fixed classifier can be wrong in exactly the same way each time.`

Edit: `docs/courses/computer-science-grade-9/frame.md:188` | `Days 26 and 29: an output that differs and errs` | `Days 26 and 29: a fixed classifier can repeat the same wrong prediction`

Ripple: `docs/courses/computer-science-grade-9/frame.md:188`. Historical copies at `docs/reviews/progression-computer-science-2026-11-19.md:57`, `docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:6022`, `docs/reviews/frame-computer-science-grade-2-codex-2026-11-25.md.log:3011`, `docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:3636`, `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1413`, `docs/reviews/frame-computer-science-grade-5-codex-2026-11-25.md.log:3934`, `docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:2868`, `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:7162`, `docs/reviews/frame-computer-science-grade-8-codex-2026-11-25.md.log:3708`, `docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:1804`, `docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:3101`, `docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:4649`, `docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:4049`.

### 5. data/progressions/computer-science.csv:153 g9-algorithm-impacts | align | downstream boundary

Why: Days 31 and 32 already compare two sign-up rankings, collect an unscored claim with two views and ask for one rule change (data/plans/computer-science-grade-9/days.csv:32 and :33). Grade 11 already assesses a refinement for each algorithm and a limit of the audit (docs/courses/computer-science-grade-11/scope-and-sequence.md:60).

Edit: `data/progressions/computer-science.csv:153` (skill_id g9-algorithm-impacts, column notes) | `Unplugged day. A rule-based algorithm and a data-driven one are audited on the same cases, and students compare where each could discriminate. Owned in grade 11; grade 9 only introduces auditing a rule-based case.` | `Unplugged day. Using supplied outputs on the same invented cases, trace the rule-based ranking and compare it with a data-trained ranking. Name one observed disparity, support the claim with case evidence and two views, and suggest one change to the rule. This is guided, unscored practice. Grade 11 owns the independent evaluation of both algorithms, proposed refinements for each and the limits of the evidence.`

Edit: `docs/courses/computer-science-grade-10/frame.md:181` | `A rule-based algorithm audited for where it could discriminate, on a benefit-risk-chart` | `A rule-based ranking compared with a data-trained ranking on a benefit-risk-chart, with one suggested change to the rule`

Ripple: `docs/courses/computer-science-grade-10/frame.md:181`. Historical copies at `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1415`, `docs/reviews/frame-computer-science-grade-9-codex-2026-11-25.md.log:2408`, `docs/reviews/frame-computer-science-grade-10-codex-2026-11-25.md.log:902`, `docs/reviews/frame-computer-science-grade-11-codex-2026-11-25.md.log:2233`.

### 6. data/progressions/computer-science.csv:107 g6-compare-systems | align | standard depth

Why: MS-SYS-HW-30 names societal, environmental and ethical impacts (data/standards/csta-2026-statements.txt:197). The grade 6 course already uses shared-kiosk privacy on day 54 and asks for two types of impact in the day 55 justification (data/plans/computer-science-grade-6/days.csv:55 and :56).

Edit: `data/progressions/computer-science.csv:107` (skill_id g6-compare-systems, column notes) | `Unplugged day. Two computing systems that do the same job for different users (a phone and a desktop, a library kiosk and a home device) are compared against user needs and requirements, then for cost, energy and environmental effects. Students build a system-diagram for each and say which fits whom.` | `Unplugged day. Compare two systems that do the same job, such as a library kiosk and a home device, against stated user needs and requirements. Build a system-diagram for each. Give evidence for a societal effect such as cost or access, an environmental effect such as energy use, and an ethical effect such as unnecessary collection of identifying information. Use those differences to justify which fits each user.`

Ripple: No additional course file. Historical copies at `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1369`, `docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:2552`.

### 7. data/progressions/computer-science.csv:102 g6-procedures, g9-optimize-procedures, g10-analyze-code | owner | downstream boundary

Why: Grades 6 and 7 explicitly promise both skills in grade 9, whose unit 2 teaches parameters and tests unchanged output (docs/courses/computer-science-grade-9/scope-and-sequence.md:97). Grade 10 already teaches the return to the caller (data/plans/computer-science-grade-10/days.csv:3), so the decision is whether to honor the earlier promise or place the first explicit return trace in grade 10.

Edit: `data/progressions/computer-science.csv:102` (skill_id g6-procedures, column notes) | `Parameters and return values wait for high school (g9-optimize-procedures).` | `Grade 9 introduces parameters in g9-optimize-procedures. Grade 10 teaches students to follow a returned value to the caller in g10-analyze-code.`

Edit: `docs/courses/computer-science-grade-6/frame.md:262` | `no procedures with parameters or return values (high school's g9-optimize-procedures)` | `no procedures with parameters (grade 9, g9-optimize-procedures) or return-value traces (grade 10, g10-analyze-code)`

Edit: `docs/courses/computer-science-grade-7/frame.md:264` | `procedures with parameters or return values (grade 9)` | `procedures with parameters (grade 9, g9-optimize-procedures) or return-value traces (grade 10, g10-analyze-code)`

Edit: `data/plans/computer-science-grade-7/days.csv:5` (day 4, column note) | `Procedures with parameters or return values are out (grade 9).` | `Grade 9 introduces parameters in g9-optimize-procedures. Grade 10 teaches return-value tracing in g10-analyze-code.`

Ripple: `docs/courses/computer-science-grade-6/frame.md:262`, `docs/courses/computer-science-grade-7/frame.md:264`, `data/plans/computer-science-grade-7/days.csv:5`. Historical copies at `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1364`, `docs/reviews/frame-computer-science-grade-5-codex-2026-11-25.md.log:2148`, `docs/reviews/frame-computer-science-grade-6-codex-2026-11-25.md.log:1381`, `docs/reviews/frame-computer-science-grade-7-codex-2026-11-25.md.log:988`, `docs/reviews/frame-computer-science-grade-8-codex-2026-11-25.md.log:4087`, `docs/reviews/frame-social-and-emotional-learning-grades-6-to-8-codex-2026-11-25.md.log:5905`.

Options: Keep the grade 9 promise and add an explicit trace of a returned value there, or assign the first explicit return trace to grade 10 and correct the earlier handoffs.

Recommend: Keep parameters in grade 9 and make the first explicit return trace a grade 10 lesson, where students already follow it on day 2.

### 8. data/progressions/computer-science.csv:62 g4-ml-learning | align | wrong content

Why: The grade 3 sorter already works from a small training set (data/progressions/computer-science.csv:47). Grade 4 can compare how a child learns a word with how its particular sorter fits a pattern, using the existing one-property trial and two-column chart (docs/courses/computer-science-grade-4/frame.md:252).

Edit: `data/progressions/computer-science.csv:62` (skill_id g4-ml-learning, column notes) | `Then compare how a child learns a word and how a machine learns from labeled examples: people use meaning and a few examples, a machine needs many and has no understanding.` | `A child can ask what a word means and use it in context. Our sorter uses the features and labels people supplied to fit a pattern. Try a small set and a more varied set of the same size. Record what changes in its predictions.`

Edit: `docs/courses/computer-science-grade-4/frame.md:252` | `Session 2: compare how a child learns a new word (meaning, a few examples, asking why) and how a machine learns from many labeled examples with no understanding; a two-column chart and a written sentence of each kind.` | `Session 2: compare the two processes using the predictions recorded in session 1. A child can ask what a word means and use it in context. Our sorter uses the features and labels people supplied to fit a pattern. Use a two-column chart and write one sentence about each process.`

Edit: `data/plans/computer-science-grade-4/days.csv:28` (day 27, column goal) | `How a child learns a new word (meaning, a few examples, asking why) set beside how a machine learns from many labeled examples with no understanding, on a two-column chart, with one written sentence of each kind.` | `Compare how a child learns a word with how the class sorter learned its pattern. A child can ask what a word means and use it in context. Our sorter uses the features and labels people supplied to fit a pattern. Refer to day 26's predictions and write one sentence for each side of the two-column chart.`

Ripple: `docs/courses/computer-science-grade-4/frame.md:252`, `data/plans/computer-science-grade-4/days.csv:28`. Historical copies at `docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:6161`, `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1011`, `docs/reviews/frame-computer-science-grade-5-codex-2026-11-25.md.log:1804`, `docs/reviews/frame-computer-science-grade-12-codex-2026-11-25.md.log:6232`.

### 9. data/progressions/computer-science.csv:24 g1-changing-things | align | wrong content

Why: The unqualified name card can reasonably go in either pile, while the course asks for an unambiguous sort (docs/courses/computer-science-grade-1/frame.md:236). A pictured triangle and an invented date of birth give the existing lesson and check stable examples without asking about a child.

Edit: `data/progressions/computer-science.csv:24` (skill_id g1-changing-things, column notes) | `a birthday, a name` | `a date of birth, the number of sides on this triangle`

Edit: `docs/courses/computer-science-grade-1/frame.md:236` | `a name, a birthday` | `a date of birth on an invented card, the number of sides on this triangle`

Edit: `docs/courses/computer-science-grade-1/frame.md:236` | `temperature, score, height, time, name, birthday` | `temperature, score, height, time, date of birth, number of sides on this triangle`

Edit: `docs/courses/computer-science-grade-1/scope-and-sequence.md:121` | `temperature, score, height, time, name, birthday` | `temperature, score, height, time, date of birth, number of sides on this triangle`

Edit: `data/plans/computer-science-grade-1/days.csv:16` (day 15, column goal) | `a name, a birthday` | `a date of birth on an invented card, the number of sides on this triangle`

Edit: `data/plans/computer-science-grade-1/days.csv:22` (day 21, column goal) | `temperature, score, height, time, name, birthday` | `temperature, score, height, time, date of birth, number of sides on this triangle`

Ripple: `docs/courses/computer-science-grade-1/frame.md:236`, `docs/courses/computer-science-grade-1/scope-and-sequence.md:121`, `data/plans/computer-science-grade-1/days.csv:16`, `data/plans/computer-science-grade-1/days.csv:22`. Historical copies at `docs/reviews/sequence-computer-science-grade-1-2026-11-26.md:68`, `docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:963`, `docs/reviews/frame-computer-science-grade-2-codex-2026-11-25.md.log:2669`, `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1286`.

### 10. docs/courses/computer-science-grade-10/scope-and-sequence.md:28 g8-network-failure, g9-network-sketch, g10-network-of-networks | align | model handoff

Why: Grade 9 day 49 retrieves routing on a printed network diagram (data/plans/computer-science-grade-9/days.csv:50). The grade 10 frame already places the strip's last use in grade 8 and gives every student the strip item on day 20 (docs/courses/computer-science-grade-10/frame.md:189 and :190).

Edit: `docs/courses/computer-science-grade-10/scope-and-sequence.md:25` | `for a student who took grade 9 they are the year-before retrieval` | `for a student who took grade 9 the items drawn from that course are year-before retrieval`

Edit: `docs/courses/computer-science-grade-10/scope-and-sequence.md:28` | `day 1). g8-network-failure was last used on grade 9 day 49, so it is a year-before row: the packet-strip item on day` | `day 1). Grade 9 day 49 retrieved routing on a network diagram. The packet-strip was last used in grade 8.`

Edit: `docs/courses/computer-science-grade-10/scope-and-sequence.md:29` | `20 is a retrieval for a student who took grade 9 and readiness for the rest. Readiness days: 1, 11, 20,` | `Give every student the short packet-strip readiness item on day 20 before tracing packets between networks on day 24. Readiness days: 1, 11, 20,`

Edit: `data/plans/computer-science-grade-10/days.csv:21` (day 20, column note) | `Last ten minutes: unit 3 readiness check for every student (for a student who took grade 9 the items are the year-before retrieval, and the teacher reads them to find who needs the worked example): the packet-strip item (g8-network-failure, last used on grade 9 day 49, so the year before: a retrieval for a student who took grade 9, readiness for the rest), g9-network-sketch (read a given diagram) and g9-security-measures (one measure and its cost to users).` | `Last ten minutes: give every student the short packet-strip readiness item (g8-network-failure, strip last used in grade 8). Grade 9 day 49 retrieved routing on a network diagram. The other two items are g9-network-sketch (read a given diagram) and g9-security-measures (one measure and its cost to users). These two are year-before retrieval for students who took grade 9. Use the results to identify who needs the worked example.`

Edit: `data/plans/computer-science-grade-10/days.csv:25` (day 24, column note) | `The packet strip comes back from grade 8 by way of grade 9 day 49 (day 20's readiness item, g8-network-failure).` | `The packet strip returns from grade 8 after day 20's readiness item for everyone. Grade 9 day 49 retrieved the route on a network diagram.`

Ripple: `data/plans/computer-science-grade-10/days.csv:21`, `data/plans/computer-science-grade-10/days.csv:25`. Historical copies at `data/plans/defects.csv:2668-2672`, `docs/reviews/scope-group-computer-science-2026-11-26.md:152`, `docs/reviews/scope-group-computer-science-2026-11-26.md:159`, `docs/reviews/scope-group-computer-science-fixes-2026-11-26.md:80`.

### 11. data/progressions/computer-science.csv:25 k-devices-places, g1-computing-around | owner | repeated demand

Why: Kindergarten already teaches who uses each device and for what, then checks a device match and one use (docs/courses/computer-science-kindergarten/scope-and-sequence.md:148 and :153). Grade 1 mentions benefits in practice but its day 31 check accepts the same answer, so requiring a task and its result changes what earns credit (docs/courses/computer-science-grade-1/frame.md:238).

Edit: `data/progressions/computer-science.csv:25` (skill_id g1-computing-around, column notes) | `Children draw one place and one use.` | `Retrieve the device match. In pictured home, school and community tasks, describe what a person does with the device and what that lets the person accomplish. For example, the librarian scans the book so its loan can be recorded.`

Edit: `docs/courses/computer-science-kindergarten/frame.md:167` | `A picture tour of devices in the community and what each is used for` | `Describe a pictured task and what the device lets the person accomplish`

Edit: `docs/courses/computer-science-grade-1/frame.md:184` | `A picture tour of home, school and town: who uses a device there and for what` | `Retrieve the device match and describe a person's action and its result in pictured home, school and town tasks`

Edit: `docs/courses/computer-science-grade-1/frame.md:211` | `g1-computing-around: devices at home, school and in the town` | `g1-computing-around: what a person does with a device at home, at school or in town and what it accomplishes`

Edit: `docs/courses/computer-science-grade-1/frame.md:238` | `each child draws one place and one use and says it to a partner.` | `each child draws one pictured task and tells a partner what the person does with the device and what that accomplishes. For example, the librarian scans the book so its loan can be recorded.`

Edit: `docs/courses/computer-science-grade-1/frame.md:238` | `and say who uses one of them and for what (E1-SOC-CE-16)` | `and, for one fresh pictured task, say what the person does with the device and what it lets them accomplish (E1-SOC-CE-16)`

Edit: `docs/courses/computer-science-grade-1/scope-and-sequence.md:157` | `who uses a device at home, school and in town, and for what` | `retrieve the device match, then describe what a person does with it and what that accomplishes in pictured home, school and town tasks`

Edit: `docs/courses/computer-science-grade-1/scope-and-sequence.md:163` | `and spoken, who uses one of them and for what` | `and one spoken answer describing the person's action and its result for a fresh pictured task`

Edit: `data/plans/computer-science-grade-1/days.csv:30` (day 29, column goal) | `each child draws one place and one use and says it to a partner.` | `each child draws one pictured task and tells a partner what the person does with the device and what that accomplishes. For example, the librarian scans the book so its loan can be recorded.`

Edit: `data/plans/computer-science-grade-1/days.csv:32` (day 31, column goal) | `spoken, who uses one of them and for what` | `spoken, for one fresh pictured task, what the person does with the device and what that lets them accomplish`

Edit: `docs/courses/computer-science-grade-2/frame.md:192` | `Devices in the community and what each is used for` | `How a person uses a device for a task and what that lets the person accomplish`

Ripple: `docs/courses/computer-science-kindergarten/frame.md:167`, `docs/courses/computer-science-grade-1/frame.md:184`, `docs/courses/computer-science-grade-1/frame.md:211`, `docs/courses/computer-science-grade-1/frame.md:238`, `docs/courses/computer-science-grade-1/scope-and-sequence.md:157`, `docs/courses/computer-science-grade-1/scope-and-sequence.md:163`, `data/plans/computer-science-grade-1/days.csv:30`, `data/plans/computer-science-grade-1/days.csv:32`, `docs/courses/computer-science-grade-2/frame.md:192`. Historical copies at `docs/reviews/sequence-computer-science-grade-1-2026-11-26.md:72`, `docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:911`, `docs/reviews/frame-computer-science-grade-2-codex-2026-11-25.md.log:1155`, `docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:5163`, `docs/reviews/frame-computer-science-grade-4-codex-2026-11-25.md.log:1287`.

Options: Keep the current spoken user-and-use answer as sufficient in grade 1, or retrieve the device match and require the child to describe one pictured action and what it accomplishes.

Recommend: Use the action and its result for grade 1, keeping the three settings, the existing short spoken turn and both grades' standards.

Owner list:

- Finding 7. Should students first follow a result back to the code that requested it in grade 9 or grade 10? Recommend grade 10, with inputs to procedures still introduced in grade 9.
- Finding 11. Should a first grader name a device and its use, or also say what the person accomplishes with it? Recommend asking for the action and its result.
