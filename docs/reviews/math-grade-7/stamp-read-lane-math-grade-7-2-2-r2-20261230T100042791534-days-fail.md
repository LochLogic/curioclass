STATUS: FAIL
Line: days math-grade-7 17-22

I read days 17 through 22 in full and in order, including the teacher, home and student pages, their referenced items, the incoming day 16 hand-off and the available outgoing day 23 records. The explicit teaching days have substantive retrieval, individual response checks, independent work and fresh exits. Day 21 uses the Check exception correctly. Day 22 preserves separate assessment and earlier-exit repair opportunities, but its home instructions give an incorrect target for one of those repairs. The two shared section faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d022.md:85` | FIRM | key | The home cue for `s02-P22-10` gives “230 at 10, 253 at 11.” The F prompt requires a **conflicting** output at 11. The matching multiplier is 23, so 23 × 11 = 253 is precisely the output that cannot answer F. This contradicts `items.csv:233`, `d022.md:54` and `u02-2.md:267`. For C, 230 is the prediction against which the supplied 231 must be tested. | Replace the parenthetical with “For C, 231 differs from the predicted 230. For F, accept any output other than 253 at 11, with an explanation.” Keep both the five-minute separate repair and the assessment retry. |
| `d017.md:36,44` | SOFT | ladder | The retrieval scan identifies students who missed the dependent variable. The subsequent general review of variable labels does not explicitly tell the teacher to reconnect those students' cart letters to their quantities, as `s02.md:51` specifies. The later bead model does recover the underlying distinction. | Add a short direction during the label review to point from `t` to minutes and `d` to distance for students who missed the opening, then repeat that connection with the bead variables. |
| `d018.md:42-50` | SOFT | lost | The section's planned question about what one means after reversing the arrow appears in the home block at line 80 but is implicit in the classroom directions. The lesson still teaches the intended relationship. | Ask the same question during the classroom heading reversal and have students identify the new one-unit quantity before showing their labeled rate. |
| `d020.md:52-56,125-131` | SOFT | content | Students may start the factor-29 extra case immediately after the first check. The subsequent `s02-P20-6` prompt says only “At input 15,” which can leave those students unsure which record to extend. The teacher's expected values belong to the factor-13 record. | Before `s02-P20-6`, explicitly direct students back to the record beginning at `(5,65)`. Keep the two possible continuations undisclosed until after attempts. |
| `d021.md:54-56` | SOFT | other | The one-child home instructions switch to “the class” and describe comparing the two tables without restating that the child makes both decisions independently. The preceding directions establish independent assessment, so this does not invalidate the check. | Use “Give your child 14 minutes to decide and justify each table independently.” |
| `d022.md:45` | SOFT | handoff | The instruction to trace a marked contrast assumes that students outside the teacher group can find the appropriate worked comparison. Private feedback supplies cue meanings, while the worked calculations are on the teacher page. | Explicitly display the appropriate worked contrasts during the first five repair minutes, after makeups and before the fresh prompts. Direct each student to the contrast matching the assigned cue. |

**Counts:** 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 17 | 0 | 1 |
| 18 | 0 | 1 |
| 19 | 0 | 0 |
| 20 | 0 | 1 |
| 21 | 0 | 1 |
| 22 | 1 | 1 |

**Data fixes for the lead:** None. The `s02-P22-10` CSV answer is correct. Correct the home prose.

**For the layer above:** None additional to the section report.

**Checked / not checked:**

- **Mechanical checks.** Both requested day-shape reports passed for this slice. The full lesson check could not complete because the sandbox had no usable temporary directory. The frame check passed. In-memory `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` found no failures. The day 18 and 19 notes about 21 arise from the plan's kit number. Day 23 is unwritten, so its receipt of `s02-X22` and disposition of `s02-P22-7` remain unverified.
- **Engines and minutes.** Days 17–20 each total 50 minutes with 15 guided and 20 independent minutes. Their opening scans allow 90 seconds for 30 marks. The Together scans use 30 × 5 = 150 seconds on days 17–19 and 30 × 3 = 90 seconds on day 20. Fifteen pairs work simultaneously. Short teaching paths total 45 or 40 minutes and retain the exit and retry. Day 21 totals 5 + 18 + 14 + 8 + 5 = 50. Its marking allocation is 30 × (90 + 40 + 30 + 20) seconds = 90 minutes. Day 22 totals 5 + 5 + 10 + 20 + 5 + 5 = 50. Its second repair interval totals 30 + 90 + 90 + 45 + 30 + 15 = 300 seconds. The verification scan takes 30 × 8 = 240 seconds on the full day and 30 × 5 = 150 seconds on the shortest path. The latter fits the three-minute late-starter verification interval.
- **Reading load.** Used `lesson.words()` with the student questions, exits and additional assigned work. The six student pages alone count 216, 211, 187, 205, 178 and 136 words respectively. I found no required individual reading path demonstrably above 400 words. Home blocks count 88, 89, 86, 83, 124 and 161 words and each allocates 40 minutes.
- **Scored questions and answer exposure.** Checked each question against the following instruction and searched its day's preceding displays, practice, student text, returned work and applicable pieces for a supplied answer.

| Question | Where taught | Answer exposure check |
|---|---|---|
| X17 | `d017.md:42-58` teaches variables, multiplier, equations and substitution. `d016.md:49-51` supplies rate units. | The bead, wheel, band and supplied-rule examples do not give the volume-table equation or its three checks. |
| X18 | `d018.md:42-58` teaches the two directions, reversal and reciprocal product. | The flow, seam and round cases do not give the belt's equations. |
| X19 | `d017.md:44-58` teaches rule construction. `d019.md:42-56` teaches use and independent batch checking. | The loom orders do not supply the cutter's rule or predicted totals. |
| X20 | `d020.md:42-60` teaches quotient tests, counterexamples and limits on inference. | The earlier records and alternative endings do not settle either exit table. |
| M1a | `d017.md:42-58`, `d018.md:42` | The dispenser data provide the observations. The forward equation and labeled coefficient are absent. |
| M1b | `d018.md:42-56` | No reverse dispenser equation or coefficient is supplied. |
| M1c | `d019.md:42-52` | The target volume is given. Its time is not. |
| M2a | `d014.md:43-51`, `d020.md:46-54` | The first table is unmarked. No quotient or decision is printed. |
| M2b | `d020.md:42-54` | The changed final pair is visible as data. No contradiction or verdict is supplied. |
| M3a | `d014.md:45-57`, `d016.md:49-57` | The cord statement supplies batch cost and length without the unit price. |
| M3b | `d015.md:43-51`, `d017.md:42-44` | Counting the visible equal groups is the assessed skill. No numerical label gives the answer. |
| X22 | `d018.md:42-50`, `d022.md:45-59` | The earlier flow and direction repairs teach the correction method. The fresh exit's corrected rule and unit pair are absent. |

- **Hand-offs and safety.** Checked the day 16 promise against day 17, the subsequent slip returns, the deferred day 20 repair, both numbered assessment scraps and the day 22 change record. Day 21 clears models and withholds results through makeups. The materials are paper-based, with no actual cutter, moving belt, dispenser operation or personal financial disclosure required.
- **Limits.** The source verification is recorded in the section report. No print rendering, classroom trial or independent full blind key read was performed. No additional content judgments rest on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:17": {"courses/math-grade-7/u02-2/d017.md": "232ec2f1483868fd"}, "day:math-grade-7:18": {"courses/math-grade-7/u02-2/d018.md": "4ac3d05e102d9999"}, "day:math-grade-7:19": {"courses/math-grade-7/u02-2/d019.md": "f1c5446f27356667"}, "day:math-grade-7:20": {"courses/math-grade-7/u02-2/d020.md": "43681c6b8dbf291b"}, "day:math-grade-7:21": {"courses/math-grade-7/u02-2/d021.md": "bf0d5632e8c411a4"}, "day:math-grade-7:22": {"courses/math-grade-7/u02-2/d022.md": "4fd6b33143cc06c5"}} -->
