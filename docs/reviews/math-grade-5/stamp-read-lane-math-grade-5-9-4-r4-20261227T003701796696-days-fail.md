STATUS: FAIL  
Line: days math-grade-5 131-134

I read all four days in order, the full section and unit plans, all five section pieces, the relevant course rules, ledger rows, earlier teaching and hand-offs. The mathematical sequence, independent assessment questions and principal repair routes hold. Two FIRM findings remain. Day 132 abandons the course's shorter timetable, and day 131 exceeds the section's explicit paper allocation. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-5/u09-4/d132.md:84-86` | FIRM | timing | The page requires 60 minutes and expressly rejects a 45-minute period. `scope-and-sequence.md:164-166` requires a shorter path that retains assessment products on their named days. `source-map.csv:117` specifically schedules five minutes of repeated work for day 134. Even dropping Partners leaves 5 + 10 + 5 + 29 + 5 = 54 minutes. Day 134's short path already uses 5 + 10 + 20 + 10 = 45 minutes and receives none of that work. | Replace the refusal with a timed short route agreed with the lead. Keep five minutes of retrieval, five of Teach, five of Together, five of independent repair, twenty of S1 and five of exit. Begin the ten-minute repair with four minutes of the equivalent-parts demonstration, continue for one minute in Together and finish with five independent minutes. Retain the zero check and retry. Use the remaining Together time to summarize the rule. Resolve the conflicting shorter-period allocations identified below before adopting this route. |
| `courses/math-grade-5/u09-4/d131.md:10-15,25,61` | FIRM | content | `u09-4.md:127` specifies one new sheet except on day 132. Day 131 explicitly prints two separate items, using 30 grid sheets plus 15 sheets of half slips. That is 45 sheets for 30 students, against the specified 30. The materials exist and the mathematics works, but the day contradicts the section's allocation. | Print the half-slip prompt on the reverse of each fresh drawing grid, following day 120's existing arrangement. Set `new_print: 1`. Keep the combined sheet covered until the exit, collect one sheet per student and update the return instructions on days 131 and 132 to refer to its two sides. |
| `courses/math-grade-5/u09-4/d134.md:32-34` | SOFT | timing | The opening minute includes opening folders, circling a private number, writing and marking a decimal comparison, showing every notebook, scanning and potentially retrying. At one second per notebook, two complete scans consume 30 × 1 × 2 = 60 seconds before any writing or retry instruction. Simultaneous visual scanning could be faster, so this is a timing risk rather than a demonstrated impossibility. | Have the comparison and both decimal numbers already displayed. Ask students to write only the comparison sign and mark the deciding digits. Use a simultaneous scan and make the retry a single marked response. Keep private route verification inside the four revision minutes as written. |
| `courses/math-grade-5/u09-4/d134.md:127` and `data/plans/math-grade-5/items.csv:662` | SOFT | content | The direction “Match the halves of 3 and 5 liters to their wholes” can mean taking half of 3 liters and half of 5 liters. The intended task is matching the amounts 3 and 5 liters to tanks holding 6 and 10 liters. The ambiguity matters especially at a table working without the teacher. | Change the second sentence to “Match each half-full amount, 3 or 5 liters, to its full tank.” Keep the existing answers and error D. |

**Counts: 2 FIRM, 2 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 131 | 1 | 0 |
| 132 | 1 | 0 |
| 133 | 0 | 0 |
| 134 | 0 | 2 |

**Data fixes for the lead:**

- `items.csv:662`, `s09-P134-5`, replace the stem with “Tanks hold 6 and 10 liters when full. Match each half-full amount, 3 or 5 liters, to its full tank.” Preserve its answer, computation, value and error mapping. Increment its version if adopted.
- `source-map.csv:117`, `IM G5 U6 L20`, replace the instruction to move five minutes to day 134 with the agreed shorter-period disposition. The proposed disposition is to omit those duplicate practice cases after keeping a representative case on day 132.
- `handbacks.csv:151`, `s09-X131`, retain the ordinary nine-minute allocation and append the approved short-period split to `note` if the proposed schedule is adopted. No change to the ordinary `days.csv` minutes.

**For the layer above:**

The shorter-period requirements need one explicit exception for day 132. `scope-and-sequence.md:164` allocates 5 + 10 + 15 + 10 + 5 = 45 minutes. The retained S1 alone needs twenty independent minutes under `s09.md:59-60,77`. Substituting those twenty for fifteen raises the template to fifty minutes before accommodating the separate repair. The proposed receiving warm-up in `source-map.csv:117` also conflicts with the five-minute feedback opening in `s09.md:159`, four minutes of which belong to C1 revision. Adding that practice to the existing short day 134 produces fifty minutes. Specify a day 132 exception that combines the repair with instruction, shortens synthesis and omits duplicate practice without reducing S1, moving assessment evidence or displacing day 134 feedback. The proposed 45-minute allocation in the first finding is a candidate for that decision.

**Checked / not checked:**

- **Mechanical checks.** Both requested verbose `dayshape.py` reports completed. The four reported exceptions concern days 52, 75, 76 and 97, outside this read. The requested shape command confirmed the 15-minute independent-work floor. `frame.py check math-grade-5` returned zero failures.
- **Sandbox limitation.** The filtered `lesson.py check` stopped because no writable temporary directory was available. Direct read-only calls to its `check_day`, `new_day_gates` and `check_piece` functions returned zero failures for these four days and five pieces. Printed page counts and rendered slip fit remain unverified.
- **Mechanical notes.** Day 132's apparent missing 120 is accounted for by two separate 30 × 2-minute marking allocations. Day 135 has no written day page yet. Its plan at `u10-1.md:80,83` provides for returned slips and a subsequent repair group.
- **Engines.** Day 131 retrieves fraction products, checks every board for the multiplier and gives the previous exit group a named repair. The minimum solo route includes 7 + 5 + 3 + 3 = 18 minutes. Day 132 retrieves distribution, checks every student's zero example and preserves twenty independent S1 minutes. Day 133 correctly uses the Check exceptions. Day 134 retrieves decimal comparison during the sort, checks private assignments, groups by need and gives a fresh independent application. Its ordinary route retains at least 10 + 8 + 1 + 4 = 23 independent minutes before the optional reading and partner exchange.
- **Ordinary minutes.** Day 131 totals 8 + 10 + 6 + 23 + 8 + 5 = 60. Day 132 totals 5 + 10 + 5 + 29 + 6 + 5 = 60. Day 133 totals 4 + 7 + 24 + 14 + 6 + 5 = 60. Day 134 totals 5 + 10 + 6 + 29 + 10 = 60. The other three short paths total 45 each. Home paths total 34, 39, 45 and 35 minutes respectively.
- **One adult and marking.** Fifteen simultaneous pairs permit both one-minute explanations without thirty sequential turns. The teacher's conferences have parallel written work. The published after-class budgets reconcile to 10, 130, 120 and 70 minutes. The longer days explain their additional scoring. Timing is a desk calculation, untested with a class.
- **Reading load.** Used `lesson.words()` with expanded items and the separate sheets. The student pages contain 210, 157, 58 and 325 words respectively. Adding required sheets and slips stays within 350 on the assigned routes. Day 134 explicitly limits students to their own repair, matching application and one menu question. Its longest assigned combination is 174 words including the common directions and menu overhead, before the returned work.
- **Data and pieces.** Checked the section's `days.csv` columns, items, wrong answers, standard parts, errors, materials, handbacks, ledger, source records and hard-to-see rows. All printed S1, C1 and twelve menu stems match their item rows. Checked the earlier multiplication sheet, drawing grid and both unit records. The supplied question 7 plot has equally spaced fourths and the required three dots. No factual picture error found. Visual quality was outside this read.
- **Sources.** The public [Illustrative Mathematics grade 5, unit 6, lesson 20](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/lesson.html) supports the distribution retrieval, product comparisons and correction of general rules. Its footer identifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Day 132 carries the linked adaptation credit. Days 131, 133 and 134 are identified as original. The unit's anticipated misconceptions are marked from memory in the plan. No outside factual conclusion in this read relies on memory.
- **Safety and access.** The activities use paper, pencils, folds and supplied measurements. No unsafe handling or personal disclosure was identified. Checked the alternate rooms, missing-work provisions, private return sequence and removal of aids before independent evidence.

**Question-by-question teaching and answer check**

Line references below are to the numbered day files unless another file is named. I checked the teacher's spoken and displayed examples, student prompts, separate sheets, returned work and visible materials for answers to the same questions.

| Question | Where the required work was taught | Where I checked for the answer |
|---|---|---|
| X131 | `d131:37-45` connects unchanged area, equal recutting, both counts and multiplication by one. | `d131:31-61,104-130` and the blank drawing grid. The modeled thirds and fourths do not supply the requested sevenths proof. |
| S1a | `d127:37-51`, `d129:40-52` and `d130:38-54` establish the other factor's role, whole copies and comparison with one. | `d132:26-52,104-118` and `copies.md:11`. The four comparisons with 5/9 are reserved. |
| S1b1 | `d127:37-51`, `d129:40-52` and `d130:38-44` teach partial, complete and additional copies. | `d132:52-54` and `copies.md:11`. The student's own S1a reasons are expressly permitted. No supplied copy argument appears. |
| S1b2 | `d129:40-42`, `d130:60-64` and `d132:44-46` teach the positive-start condition and zero exception. | `d132:32-54` and `copies.md:11`. Doubling zero is an earlier case. The complete corrected rule remains the student's work. |
| S1b3 | `d131:37-45` and `d132:36-38` teach multiplication by one and the effect on pieces. | `d132:32-54` and `copies.md:11`. The given equation is the object to explain. Its repartitioning explanation is absent. |
| X132(a) | `d129:50-52,62` changes the reference factor for the same product. `d130:38-44` explains the resulting change. | `d132:32-62`, the practice rows and `copies.md:11`. No prior response supplies both comparisons for 9/10 and 5/4. |
| X132(b) | `d131:37-45` and `d132:36-38` establish why smaller pieces can preserve a share. | The same day 132 materials and returned day 131 grid. No worked sixths-to-eighteenths explanation appears. |
| C1a1 | `d119:39-43`, `d120:39-41` and `d124:49` teach equivalent addends and common-unit sums. | `d133:25-51`, `expressions.md:11` and the returned scaling sheet. No worked sum is available during computation. |
| C1a2 | `d120:41,49-57` teaches renaming and subtracting equal-sized parts. | The same day 133 materials. The subtraction and its result are absent from the earlier revision sheet. |
| C1b1 | `d120:39-41` teaches addition across a whole. `d122:37-49` teaches renaming mixed amounts in common units. | The same day 133 materials. Neither mixed-number rewrite is supplied. |
| C1b2 | `d122:37-55` teaches exchanging a whole and the equivalent improper-fraction method. | The same day 133 materials. Short results appear after independent checking, with original work preserved and independent method evidence required for credit. |
| X134a | `d119:39-43`, `d124:49`, `d134:42` cover common parts and addition. | `d134:38-69,111-161`, returned papers and `menu.md:11`. No worked 7/10 + 5/12. |
| X134b | `d131:37-45`, `d132:36` and `d134:42` cover both changing counts. | Same response-day materials. No completed ninths-to-twenty-sevenths equality. |
| X134c | `d122:37-55` and `d134:43` teach the exchanged whole. | Same materials. The repair uses fourths and halves, leaving the exit's sixths and eighths unsolved. |
| X134d | `d123:42` and `d134:43` distinguish amounts measured against different wholes. | Same materials. The tank example does not supply the two ribbon lengths. |
| X134e | `d120:39-41`, `d122:37-39` and `d134:43` teach estimates, exact subtraction and comparison. | Same materials. Neither the exact strip remainder nor its difference from the estimate is supplied. |
| X134f | `d125:34-42`, `d126:34` and `d134:44` teach equal intervals, units and plotted marks. | Same materials. The practice scale and menu plot differ from the required inch scale across one. |
| X134g | `d125:42-54`, `d126:32-48` and `d134:44` teach reading, totaling and redistribution. | Same materials and the menu SVG. The plot gives the required measurements only. The total and equal share must be derived. |
| X134h | `d127:39-41`, `d129:40-52` and `d134:45` teach comparison with a positive copy. | Same materials. No completed comparison using 9/13. |
| X134i | `d131:37-39`, `d132:36-38` and `d134:45` distinguish addition from multiplicative renaming. | Same materials. The displayed repair uses 2/7. The student must refute and replace the new equality. |
| X134j | `d127:57`, `d129:42` and `d134:45` establish scaling an empty amount. | Same materials. Empty whole copies teach the idea without answering the improper-factor case. |
| X134k | `d061:60-74`, `d063:55-61`, `d131:51` and `d134:55` teach the algorithm, zero places and tens-row value. | Same materials and `rows.md:11`. The returned products and conference example differ from 708 × 36. |
| X134l | `d121:39-51`, `d124:49` and `d134:42` establish validity of larger common multiples. | Same materials. The thirty-sixths repair does not supply either renaming or the requested sum using 56. |

The earlier P1 and P2 records are reused without a new collection. Their teaching is visible at `d120:39-41`, `d122:37-55`, `d123:38-58`, `d125:38-54` and `d126:32-58`. P0 remains background only. M1 remains separate from the unit assessment. No additional FIRM ladder gap, answer giveaway or key that rejects a correct answer was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:131": {"courses/math-grade-5/u09-4/d131.md": "8e49c253e0e7b4f5"}, "day:math-grade-5:132": {"courses/math-grade-5/u09-4/d132.md": "e5571a1f06fb3dff"}, "day:math-grade-5:133": {"courses/math-grade-5/u09-4/d133.md": "e46b2bb01d000df5"}, "day:math-grade-5:134": {"courses/math-grade-5/u09-4/d134.md": "b109864334890d35"}} -->
