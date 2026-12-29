STATUS: FAIL
Line: days math-grade-6 112-114

I read days 112, 113 and 114 in order, including teacher, student and home directions, all 27 practice items and three exits, their wrong-answer rows, the relevant materials and handbacks, and the receiving instructions on adjacent days. All three days meet the explicit engine's structural requirements. Day 112 loses part of its specifically assigned science teaching. Days 113 and 114 pass individually.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d112.md:43-45`, `items.csv:1188` | FIRM | lost | `days.csv:113` requires connecting the science points to dependent and independent quantities. `u06-5.md:11,66` specifically requires distinguishing a measured observation from a prediction and naming elapsed time as input and recorded temperature as output. The day asks students to match one observation, then teaches the variable roles only on the invented pay table. Neither the teacher direction nor P112-4 makes the required distinction on the science record. | In the existing Teach minutes, replace line 43 with “For [[s06-P112-4]], keep one cup, trial, date, conditions and units. Name elapsed time as input and recorded temperature as output. This is a measurement. Do not predict another temperature. Without a suitable point use Rate table.” On the fallback, distinguish a supplied row from a calculated prediction for a missing row. Trim repeated wording elsewhere to stay within 750 teacher words. |
| `items.csv:1185-1187,1223` | SOFT | content | Several practice rows use part `a` regardless of the actual operation. `parts.csv:10-12,30-33` distinguishes missing ratio values, plotting and decimal division. The student mathematics and exit coverage remain intact, but the ledger gives misleading component information. | Set `s06-P112-1` to part `b`, `s06-P112-2` to `d`, and `s06-P112-3` and `s06-P112-10` to `c`. Keep the existing codes and questions. |
| `d112.md:53,92` | SOFT | handoff | Day 111's Tomorrow promises to record persistent needs for day 117. Day 112 repairs V, but its recording direction mentions only P. Day 117 still has a V group and retry, so the repair route exists. | End the E111 repair with “Record any remaining V for day 117.” Use the existing private record. |
| `d113.md:53-55` | SOFT | other | Secure students spend the first five minutes tracing both marked points and checking distances, then P113-7 asks them to read the same points again. They have already done much of that task themselves. | Have secure students use the first five minutes to relabel the upper cart plot at a different scale and verify the same distance. Leave the two lower marked points for P113-7. |
| `d113.md:63,67`, `d114.md:61,65` | SOFT | other | The no-copy instructions specify grid paper and separate numbered slips, but leave preparation of the blank exit axes and the separate prompt implicit. The ordinary printed path is complete. | In each no-copy paragraph, specify blank grid paper with the exit axes prepared before class, numbered folder paper for written answers, and the exit prompt displayed only at the signal. |

Counts: 1 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 112 | 1 | 2 |
| 113 | 0 | 2 |
| 114 | 0 | 0 |

The shared no-copy finding is counted once on day 113.

Data fixes for the lead:

| CSV row | Column | Current | Replace with |
|---|---|---|---|
| `items.csv`, `s06-P112-1` | `part` | `a` | `b` |
| `items.csv`, `s06-P112-2` | `part` | `a` | `d` |
| `items.csv`, `s06-P112-3` | `part` | `a` | `c` |
| `items.csv`, `s06-P112-10` | `part` | `a` | `c` |

The FIRM can be repaired in teacher prose without changing P112-4's question, answer or standard.

For the layer above: The unit's home-minute conflict is recorded in the section report. No further change to the unit plan, course goals or assessment is needed.

Checked / not checked:

- **Engine and minutes.** All three days use Warm-up 5, Teach 10, Together 5, On your own 18, Partners 7 and Exit ticket 5, totaling 50. Removing Partners gives 43. Adding two independent explanation minutes gives 45. Each home path totals 40.
- **I1.** Each ordinary opening budgets 15 seconds for the return, 15 for the first calculation, 90 for the first scan, 75 for the algorithm, 90 for the second scan and 15 for confirmation. This totals 300 seconds. At two seconds per raised mark, 30 students require 60 seconds of each 90-second scan. The widespread-error alternative replaces the opening with one five-minute repair.
- **I2.** `d112.md:49`, `d113.md:49` and `d114.md:47` each use `Show: boards` with a full-class scan, a specific widespread-error model, individual cues and revision. The allocation is 60 + 90 + 60 + 30 + 30 + 30 = 300 seconds. Rechecking ten codes at two seconds each needs 20 of the allocated 30 seconds.
- **I3.** Each 18-minute block gives the teacher five minutes with the previous exit group and leaves 5 + 5 + 3 = 13 minutes of independent work for those students, exactly the floor. The other students have named work during the group. Fifteen pairs work simultaneously, so one minute per speaker requires two elapsed minutes.
- **I4.** Each exit is individual. Thirty attempt scans at two seconds require 60 seconds concurrently with student writing. Collection takes the final 30 seconds. Marking allocations are 30 × 30 seconds = 15 minutes for E112 and 30 × 40 seconds = 20 minutes each for E113 and E114. E114 is divided across two evenings. These are planned estimates, not observed times.
- **Reading load.** Using `lesson.words`, the student page, principal worksheet and new exit total 388 words on day 112, 284 on day 113 and 250 on day 114, including the numbered grids. On day 112 the repair path removes the 29-word extension and can add the 17-word previous exit and 16-word V contrast, reaching 392 before read-aloud exclusions. The corresponding paths on days 113 and 114 remain below 400.
- **Safety and access.** Checked the fictional-money restriction, seated paper work, blank-grid accommodations, optional color substitutes, private folders and public speaking alternatives. No safety or disclosure fault found.

**Exit-by-exit teaching and answer search**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| E112(a) | `d112.md:41,45,49,55` connects corresponding values, variable roles, a rate equation and a fresh multiplicative rule. | Checked the student page, Rate table, returned E111, V contrast, teacher model, partner problem and exit stem. None supplies the printer equation. |
| E112(b) | `d112.md:41,45,49,55` and `d031.md:39-41` establish headings, corresponding rows and skipped inputs. | The displayed pay and pattern rows do not supply the printer's three rows. The key accepts equivalent correct work. |
| E113(a) | `d113.md:41-49,55`, `d112.md:45` and `d033.md:40-42` establish scales, coordinate order, constant-speed equations and linked rows. | Checked Cart grids, the returned printer slip, P contrast, both speed rules, student prompts and Grid 113. The robot rate and its resulting table and points are fresh. The blank grid accommodates the keyed scale. |
| E113(b) | `d113.md:43,49,55` traces a row to a point, calculates the output and checks the product. | No practice explanation gives the robot's matching row and product. The key accepts any correctly explained row. |
| E114(a) | `d113.md:45,55` and `d114.md:41-47,53` establish the two rule forms, recovering rows, plotting and identifying starts. | Checked Two records, the returned robot graph and slip, the Q contrast, teacher examples, partner descriptions and Grid 114. None supplies the two requested tables and point sets. |
| E114(b) | `d113.md:45` and `d114.md:41-47,53,57` distinguish a multiplier from a fixed start and connect each to a unit change. | The worked examples use different rules. The given equations are the mathematical objects students must interpret. They do not supply the completed comparison. |

- **Handbacks.** Checked `handbacks.csv:125-128` against days 111 through 117. Days 115 and 116 explicitly hold the earlier evidence. Day 116 includes it in priority selection. Day 117 returns all three records, provides the P/Q/R repair group, revision and one independent retry, and carries persistent needs forward. Day 119 is unwritten, so its actual receipt cannot yet be verified.
- **Sources.** Checked the credited [lesson 16](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [lesson 17](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [lesson 18](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html) against the source map. The error forecasts are the register's stated memory-based predictions.
- **Mechanical checks.** `dayshape.py shape`, both requested verbose reports and `frame.py check math-grade-6` completed successfully. The repository's filtered `lesson_course.py math-grade-6 112 114` wrapper ran the lesson checks with browser printing disabled and reported zero failures. The two kit-number notes and unwritten day 119 note are informational. The literal full-course `lesson.py check` and rendered print-fit checks were not run because they create temporary or build files. No file was changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:112": {"courses/math-grade-6/u06-5/d112.md": "cebf94645c8d5e5b"}, "day:math-grade-6:113": {"courses/math-grade-6/u06-5/d113.md": "69af5025229caf3e"}, "day:math-grade-6:114": {"courses/math-grade-6/u06-5/d114.md": "0691e42179de96cb"}} -->
