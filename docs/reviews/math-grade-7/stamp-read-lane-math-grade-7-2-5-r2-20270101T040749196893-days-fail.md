STATUS: FAIL
Line: days math-grade-7 30-33

I read all four day files in order, their embedded item references, student materials, assessment record and incoming and outgoing repair arrangements. The explicit teaching days have real retrieval, visible checks and independent work. Day 32 provides an independent assessment with appropriate separation from instruction. The principal day-level faults are two mechanical material omissions, unavailable home retry questions and a day 33 repair conflict for students who need both cleaning and assessment support.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d030.md:16-20,30,36`, `materials.csv:39` | FIRM | mechanical | The scoped lesson check reports that day 30 names Graph 29 but its material row lists only day 29. The material note itself promises its return and repair on day 30. | Change Graph 29's `used_days` from `29` to `29 30`. Keep the existing return and repair directions. |
| `d030.md:16-20,30`, `materials.csv:55` | FIRM | mechanical | The scoped lesson check separately reports that day 30 names graph exit cards but the corresponding row ends at day 29. The handwritten route needs those cards on day 30. | Change graph exit cards' `used_days` from `26 27 28 29` to `26 27 28 29 30`. |
| `d030.md:81`, `d031.md:92`, `d033.md:86-88` | FIRM | lost | The home routes promise specific retries but do not supply them. Day 30 refers to a classroom solo prompt, day 31 to an assigned retry, and day 33 to a fresh cleaning check. The generated parent views contain none of `s02-P29-13/14`, `s02-P31-9/10/11` or `s02-P33-10/11/12`. These are absent from the corresponding student pages too. `LESSON-DAY.md:248-269` requires the home view to identify the questions actually used. The promised repairs in `handbacks.csv:44,91,93` cannot be completed from the supplied home materials. Counted once at the first occurrence. | Supply a labeled repair bank on the relevant student page or named take-home piece, with one branch per error. Give the parent the matching item references and answers, using the existing rows. On day 30 explicitly provide the prior day's two stored prompts. On day 33 distinguish the three cleaning checks from the assessment retries. Keep only the assigned branch within each existing repair slot. |
| `d033.md:48-54,58`, `d032.md:86` | FIRM | handoff | Day 32 promises teaching the assessment feature missed by more than a third. `u02-5.md:253` also requires applying the assigned assessment contrast before retrying. Day 33 coaches the largest **cleaning** group. A student with both a cleaning flag and an assessment error spends minutes 1 to 4 locating and tracing the cleaning issue, minute 5 matching that flag and reading a contrast, minutes 6 to 7 correcting cleaning, minute 8 checking, minute 9 taking the fresh cleaning check and minute 10 checking and filing. That uses all 10 minutes. Only students without a cleaning flag are explicitly directed to rebuild an assessment component. The dual-need student receives no scheduled application of the assessment contrast before the independent retry. The short routes also consume the first two minutes with the private sort. | Reserve minute 5 for everyone to apply the assigned assessment contrast to one feature of the returned assessment. Complete the cleaning flag selection in minutes 1 to 4. In minute 5 model the most common assessment error while other students use their printed contrast. Keep cleaning correction, fresh check and filing in minutes 6 to 10. Specify this sequence on both short routes and at home. |
| `d030.md:48,58`, `bands.md:18-25` | SOFT | content | The point contrast immediately supplies the graph's two-second reading of 4 meters before independent comparison. The student still has to convert the other record and make a second comparison, so the full answer is not supplied. | Use a different point for the coordinate reversal contrast, retaining the travel graph's two-second reading for independent work. |
| `d031.md:49-51,65,97` | SOFT | timing | The short route leaves little time to formulate an outcome condition before the teacher starts reading it. Five minutes minus 30 × 8 seconds leaves 60 seconds before the scan starts. The regular route leaves 120 seconds. Both depend on students writing the outcome condition early. | Direct students to write the outcome condition first, then develop the numerical comparison and justification while the teacher scans. Retain all 30 checks. |
| `d032.md:19,29,77-86` | SOFT | other | The two assessment sheets are accounted for, but the additional 30 Private feedback forms are described as already available. The preparation line does not establish whether these were previously printed or are included in the seven-minute copying allocation. | State when the 30 feedback forms are prepared and stored with the class record. Include them in the copying estimate if newly produced. |
| `d033.md:42-44,94` | SOFT | engine | The full route uses `Show: cards.` and checks the folded responses against the record. The short route preserves the actual signal and scan but drops the part containing the formal `Show:` line. | Put `Show: cards.` in the retained repair part as well, explicitly tying it to the first two minutes on shortened days. |

Counts: 4 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 30 | 3 | 1 |
| 31 | 0 | 1 |
| 32 | 0 | 1 |
| 33 | 1 | 1 |

The shared home-route finding is counted under day 30. The day 31 allocation and graph-insert faults are counted in the section report only.

Data fixes for the lead:

- `data/plans/math-grade-7/materials.csv:39`, material `Graph 29`, set `used_days` to `29 30`.
- `data/plans/math-grade-7/materials.csv:55`, material `graph exit cards`, set `used_days` to `26 27 28 29 30`.
- Preserve the existing repair item IDs and keys when supplying the home prompts. No new mathematical cases are needed for that correction.
- Apply the day 31 item changes specified in the section report.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- `dayshape.py shape` sets the 50-minute explicit independent floor at 13 minutes. Both verbose reports returned zero mismatches. The full lesson check stopped because no writable temporary directory was available. The fallback frame check passed. The scoped `lesson_course.py math-grade-7 30 33` check with printing disabled returned the two materials failures above, zero day-file failures and zero piece-file failures.
- The day 34 file is unwritten. Its receiving plan, `u03-1.md:19,101-103`, explicitly returns the correction and reserves five independent minutes for testing the intercept and two positive inputs. `handbacks.csv:45-46` agrees. This is a pending receiving-day verification, not a lost handoff.
- Checked the home views by generating their content in memory without writing files. Checked the classroom and home item paths, print instructions, access options, privacy and ruler safety. No water trials, household spending reports or personal disclosure are required.
- Counted student-facing text using `lesson.py`'s `words()` method, distinguishing teacher-read assessment prompts, assigned retry branches and reusable records from text everyone must read independently. No demonstrated breach of the 400-word independent-reading limit was found. The scoped check reported home prose counts of 113, 115, 130 and 134 words respectively.
- Day 30 opens with 60 + 60 + 90 + 90 = 300 seconds. Together uses 45 + 150 + 15 + 150 + 150 + 60 + 90 + 240 = 900 seconds. The shortened version removes 120 seconds of guided work. The repair path retains the individual retry, 30-second covered redo, 90-second scan and ten-minute unit comparison. The partner route uses 1 + 2 + 1 + 1 minutes with fifteen simultaneous pairs.
- Day 31 opens with 60 + 60 + 90 + 90 = 300 seconds. Together uses 180 + 180 + 150 + 60 + 300 + 30 = 900 seconds. Independent work uses 5 + 5 + 6 + 2 + 2 = 20 minutes, or 5 + 3 + 5 + 2 + 2 = 17 on the short route. The allocation problem is recorded in the section report.
- Day 32 opens with 60 + 60 + 150 + 30 = 300 seconds. The independent assessment has 10 + 12 + 8 + 10 = 40 minutes including collection, followed by five minutes of private reflection. The Check engine is exempt from an instructional `Show:` and separate exit. Marking uses 85 + 75 + 50 + 65 + 25 = 300 seconds per record, or 150 minutes for 30. The page specifies two 75-minute marking periods and provision for unfinished work.
- Day 33 opens with 60 + 20 + 40 + 60 + 20 + 90 + 10 = 300 seconds. The full comparison uses 5 × 25 + 150 + 25 = 300 seconds. The private retry scan uses 30 × 10 = 300 seconds during minutes 6 to 10. The 40-minute route totals 5 + 10 + 17 + 3 + 5 = 40 minutes. The overlapping repair obligation is recorded above.
- Daily marking calculations are 30 × 20 seconds = 10 minutes, 30 × 30 seconds = 15 minutes and 30 × 24 seconds = 12 minutes for days 30, 31 and 33. These are planned estimates, not observed marking times.

**Scored-question teaching and answer audit**

| Item | Where the required reasoning was taught | Where the answer was checked for prior disclosure |
|---|---|---|
| `s02-X30` | `d017.md:45-53`, `d027.md:43-61`, `d030.md:44-58` teach multiplier tests, coordinate meanings and comparison of representations. | Day 30 teaching, student page, Bands and travel and Graph 30. The graph supplies evidence. Students must identify the inconsistent equation, correct it and interpret the point. |
| `s02-X31(a)` | `d020.md:45-51`, `d027.md:43-53`, `d031.md:43-63` teach whole-record tests, final readings and steady-rate equations. | School cleaning plans, classroom examples and Graph 31. The irregular record is new. The final readings are data to interpret. |
| `s02-X31(b)` | `d031.md:65-73` teaches matched jobs, starting soil, settings and a common outcome standard. | Recommendation work, partner discussion and Graph 31. The unequal areas are new, requiring application of the fairness conditions. |
| `s02-E1a` | `d015.md:43-45`, `d020.md:45-51` teach testing all rows and limiting conclusions to the data. | `linked.md:12`, assessment page and earlier unit items. The three-row table requires a fresh quotient test. |
| `s02-E1b` | `d020.md:45-51` teaches disproof by one conflicting pair. | `linked.md:12` and E1a. The last output differs and must be tested independently. |
| `s02-E1c` | `d026.md:51-65` connects straight alignment through zero to a proportional rule. | Graph C in `linked.md:12`. No classification is printed. |
| `s02-E1d` | `d023.md:45-47`, `d026.md:63-65` teach testing the zero-input quantity. | Graph D in `linked.md:12`. The nonzero start is the evidence students must read. |
| `s02-E1e` | `d026.md:53,63-65` teaches the separate straightness test. | Graph E in `linked.md:12`. The curve is shown without its conclusion. |
| `s02-E2a` | `d014.md:43-51`, `d015.md:43-45` teach output divided by input with units. | The mass table in `linked.md:14`. No quotient is printed. |
| `s02-E2b` | `d027.md:45-61`, `d028.md:47-51` teach extracting a unit rate from labeled axes. | The volume ray in `linked.md:14`. The marked pair supplies the data for division. |
| `s02-E2c` | `d017.md:45-53` teaches the coefficient's role and quantity labels. | `linked.md:18`. Identifying the coefficient and interpreting its units is the assessed skill. |
| `s02-E2d` | `d015.md:49`, `d017.md:45-47,59-65` teach equal groups and the meaning of one group. | The four packet outlines in `linked.md:20-22`. Counting and interpreting the picture is the required work. |
| `s02-E2e` | `d013.md:43-45`, `d014.md:43-51` teach finding the amount per one input from a verbal situation. | `d032.md:120` and earlier rate cases. The price per meter must be calculated. |
| `s02-E3a` | `d017.md:45-61`, `d031.md:43-51` teach an equation from the input-output relationship and an explanation of its coefficient. | Pump description in `linked.md:24-26` and the blank response spaces. Neither the equation nor its coefficient is supplied. |
| `s02-E3b` | `d017.md:53-61`, `d031.md:55-63` teach substitution and prediction. | Pump description and the rest of the packet. The numerical value 45.5 also occurs as a mass-table datum, but that table neither identifies the pump result nor supplies its calculation. |
| `s02-E4a` | `d027.md:43-45`, `d030.md:48` teach general coordinate meanings and reversal errors. | `linked.md:30` gives a disputed reversed annotation. The student must decide and correct it. |
| `s02-E4b` | `d026.md:63-65`, `d027.md:59-61` teach zero input and its contextual interpretation. | `linked.md:30` includes the proposed origin annotation as required by `s02.md:74`. The student must decide whether to retain it using graph evidence. |
| `s02-E4c` | `d027.md:59-61`, `d028.md:49-51` teach unit-point meaning and rate. | The disputed annotation and ray in `linked.md:30`. The proposed interpretation is reversed. |
| `s02-E4d` | `d027.md:43-53`, `d028.md:47-51` teach interpreting a marked pair and deriving its rate. | The labeled evidence point in `linked.md:30`. Its contextual interpretation is not printed. |
| `s02-X33` | `d015.md:43-45`, `d023.md:45-47`, `d026.md:63-65`, `d033.md:124-128` teach quotient, equation and graph tests. | Returned assessment, repair contrasts, Evidence retry and Graph 33. The offset tank and combined three-reason justification are new. `d033.md:69-73` closes the earlier work before the exit. |

No additional wrong-key, copied-answer, mathematical-content or safety FIRM was established. The assessment and exit keys accept appropriate equivalent reasoning. Rendered print output and actual classroom timing remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:30": {"courses/math-grade-7/u02-5/d030.md": "ae53a28a5132f84a"}, "day:math-grade-7:31": {"courses/math-grade-7/u02-5/d031.md": "d0257ed19366df4d"}, "day:math-grade-7:32": {"courses/math-grade-7/u02-5/d032.md": "7e166d2a3f8762fd"}, "day:math-grade-7:33": {"courses/math-grade-7/u02-5/d033.md": "873a8e9b1c3b7109"}} -->
