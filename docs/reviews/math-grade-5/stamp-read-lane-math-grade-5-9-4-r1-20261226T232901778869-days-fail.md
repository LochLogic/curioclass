STATUS: FAIL
Line: days math-grade-5 131-134

I read all four days in order, the complete section and unit plans, all five section pieces, the supporting records and relevant earlier teaching, the specified course rules and the linked assessment data. The days are not ready for final read. The principal faults are missing independent practice, a shortened repair, a mechanical failure on the day 132 exit, and incomplete directions for day 134. The assessment sequence itself is coherent. Day 133 preserves the saved evidence and keeps revision separate from the new computation check.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d131.md:49–51,114–116 | FIRM | lost | Section plan u09-4.md:145 assigns three missing multipliers before the 8/8 explanation and a backward reconstruction after the fifths question. P131-4 and P131-5 omit all four tasks. Students outside the repair groups receive only the 8/8 sketch for ten minutes and one division fact with a label for the next eight. | Restore the three multiplier questions and the backward reconstruction in the corresponding independent blocks. Keep the 8/8 explanation, the fifths question, both teacher groups and the private revision. Add the missing item rows below. |
| d131.md:84 | FIRM | timing | The short path reduces the ten-minute X130 repair in handbacks.csv:150 and u09-4.md:102,145 to eight. Its 16 minutes are already allocated as 8 + 5 + 3. Restoring the promised repair requires 10 + 5 + 3 = 18 minutes before any summary. | Use 5 Warm-up, 10 Teach, 5 Together, 20 On your own and 5 Exit ticket. In the opening, combine tracing yesterday's copy with retrieval. In the 20 minutes retain 10 for the split practice, 5 for the parallel work and tens conference, 3 for M1 and 2 for the fold summary. Include the comparison of old and new parts in Together. |
| d132.md:62,82 and items.csv:526 | FIRM | mechanical | `lesson.check_day` reports that a sentence in `s09-X132` is 22 words against the grade 5 limit of 15. The closing curly quotation mark prevents the checker from separating the two claims. | Replace the four curly quotation marks in the stem with straight double quotation marks. Preserve both claims and their lettering. The in-memory check then counts the two claims as 9 and 13 words and reports no day failure. |
| d132.md:50,116 | FIRM | lost | Section plan u09-4.md:163 requires the independent group to test four proposed names for 4/11, explain the two different errors and generate another equivalent name. P132-5 asks only for a self-selected multiplier on any positive amount. The independent critique of additive and denominator-only changes is lost immediately before S1. | Restore all four proposed names, their classification and the two explanations. Have students finish by applying their own multiplier to 4/11. Keep the nine-minute repair and the full 8 + 12 minutes for S1. |
| d134.md:55–59,141–153 | FIRM | lost | Section plan u09-4.md:201 specifies 10 minutes of application, 8 of rewriting and 11 of testing, including making, solving and exchanging a new case. The page substitutes 10 + 12 + 7 and stops after changing representation. The student-generated transfer and check disappear. | Restore 10 + 8 + 11. In the last 11 use 4 minutes for another representation, 4 to invent and solve a new case and 3 to exchange and check it. Keep the first 26 minutes independent and give the final comparison its own directions. Preserve the secure counterexample. |
| d134.md:55,75–85,147 | FIRM | handoff | The home application says to read the matching task. P134-16 requires a displayed plot. Only the classroom teacher's line 55 supplies its data. The parent view has neither those data nor a direction to construct that plot. The student assigned the plots application cannot carry out the named task from the home materials. LESSON-DAY.md:250–255 requires the same day's items to work at home. | Add the plot preparation to Swap. Draw a line from 0 to 1 liter in eight equal steps, with two dots at 1/2 and one at 1/8. Specify that this is the practice plot and that question 7 uses the different plot on One question. |
| d131.md:76–80 | SOFT | ladder | The home demonstration counts the pieces but never explicitly writes the multiplication by one that the exit asks the child to explain. The classroom demonstration does this at lines 37–39. | After unfolding, write `(1/3) × (5/5) = 5/15` and ask why the five rows still make one whole height. |
| d132.md:86 | SOFT | timing | The 45-minute path adds correctly, 3 + 4 + 4 + 29 + 5 = 45. It leaves only three opening minutes and eight combined teaching and guided minutes, against the 45-minute guidance in LESSON-DAY.md:179–181. The protected assessment and repair account for 20 + 10 = 30 minutes. | State explicitly how the two contrasts and the doubling check serve as the short synthesis. Resolve the shorter-period allocation with the lead as noted below. |
| d134.md:32–34 | SOFT | one-adult | One minute contains opening folders, circling routes, retrieving decimal comparison, showing the first differing place, scanning every comparison and privately checking every route. Even two seconds per private route would use 30 × 2 = 60 seconds. The teacher has already checked the routes before class, so the second private check can be avoided. | Precheck the numbers against the record during setup. Have everyone show the decimal comparison simultaneously. Check only a reported mismatch privately during the move to tables. |
| d134.md:59,89 | SOFT | one-adult | The individual reading offer omits the several-reader procedure in u09-4.md:227. Three minutes allow 180 ÷ 30 = 6 seconds per child if every child needs an individual reading. Some prompts require substantially longer. | Include the section plan's group reading option, with answer spaces covered and students following only their assigned number. On the short path begin this during the last part of rewriting so the three testing minutes remain available. |

**Counts: 6 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 131 | 2 | 1 |
| 132 | 2 | 1 |
| 133 | 0 | 0 |
| 134 | 2 | 2 |

### Data fixes for the lead

- **items.csv, s09-X132.** Change only the quotation marks in `stem` as described above. Raise `version` to 2 and retain the existing answer, samples and wrong-answer rows.
- **items.csv, day 131.** Add `s09-P131-8` for the three missing multipliers in `3/8 = 15/40`, `2/9 = 14/63` and `5/8 = 45/72`. Key `5/5, 7/7, 9/9`. Add `s09-P131-9` for the original fraction when eight of forty-four pieces are shaded after cutting each old piece into four. Key `2/11`, because `8 ÷ 4 = 2` and `44 ÷ 4 = 11`. Use `5.NF.B.5b`, practice, board, `m5-scaling`. Include computed checks and corresponding wrong-answer rows.
- **items.csv, s09-P132-5.** Raise `version` to 2. Restore the four candidates `12/33, 6/13, 4/33, 20/55` for `4/11`. The first and last preserve value through `3/3` and `5/5`. The second adds two to both counts and the third changes only the denominator. Require another valid multiplier and explanation. Update `answer`, `steps`, `samples` and the associated wrongs.csv rows for errors I and B.
- **items.csv, day 134.** Add a teacher-judged practice row `s09-P134-20` for making, solving and exchanging a new case on the assigned skill. Require a genuinely different case, a correct solution and a check of the partner's reasoning. Include matching samples and a wrong-answer row. Keep the assigned exit separate.

### For the layer above

- **UNIT-PLAN.md:98–102, s09.md:56–57,107 and u09-2.md:77,146.** The fraction rule requires both the given pair and the answer to be new. C1b2 repeats P1a's result of `29/12`. X134e repeats the day 124 worked result `37/24` and its comparison with `1 1/2`. These are different questions, and I found no same-question answer available to copy on the days under review. The numerical repetitions originate above the day pages. Change C1b2 to `5 1/6 − 1 3/4`, giving `62/12 − 21/12 = 41/12 = 3 5/12`, with the reversal error `4 7/12`. Change X134e's loss to `2/3` meter, giving `57/24 − 16/24 = 41/24` meters, with an estimate of 2 meters using `2 1/2 − 1/2`. Neither proposed result appears as an existing Unit 9 computed answer. Coordinate the plan, item, wrong-answer, reserve, printed sheet and key changes through the lead.
- **scope-and-sequence.md:164–166 and source-map.csv:117.** Reconcile the generic 45-minute pattern with the protected day 132 work. Five retrieval minutes, ten teaching minutes, twenty S1 minutes, ten repair minutes and five exit minutes already require 50 minutes before separate synthesis. Specify the day 132 exception and which synthesis occurs within the retained parts. The proposed five-minute practice transfer to day 134 also has no dedicated opening slot there. Its opening already holds one minute of retrieval and routing plus four minutes of C1 revision. Retire that duplicate practice transfer or identify a replacement within application.

### Checked / not checked

- Read the complete section plan, five pieces, days 131–134, unit plan, defaults, required course rules, relevant CSV rows and supporting sheets. Checked the incoming day 130 hand-off and the planned day 135 opening. Day 135 has no written lesson yet. Its section plan at u10-1.md:80–83 provides the return and repair.
- Both verbose day-shape reports completed. Neither names these four days or section 9.4. The reported exceptions concern days 52, 75, 76 and 97. `frame.py check math-grade-5` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox supplied no writable temporary directory. I ran its non-rendering day and piece check functions in memory. They produced the X132 failure above and no other failure in scope. Printed page and slip fit remain unverified.
- The full classroom totals are 131 `8+10+6+23+8+5`, 132 `5+10+5+29+6+5`, 133 `4+7+24+14+6+5` and 134 `5+10+6+29+10`. Each totals 60. All four short paths total 45. Home totals are 34, 39, 45 and 35. Paired turns run simultaneously. Exit sorting costs `30 × 20 seconds = 10 minutes`. The separate retained-work marking allowances reconcile to 10, 130, 120 and 70 minutes.
- Checked actual reading paths with `lesson.words()`. Student-page counts are 161, 139, 58 and 282. Even counting the entire classroom page, the new assessment or grid and the exit before excluding aloud reading, days 131–133 stay under 350 words. On day 134 the longest assigned practice and exit route uses 113 words including the common student frame, before the short menu directions. Students read only their own number. Kit 21's teacher-prose allowance applies.
- I1–I4 are present on the two ordinary teaching days, subject to the practice and short-path findings. The day 131 and 132 board checks include a teacher response at lines 45 and 46 respectively. The check-day exceptions in ENGINES.md:107 apply on day 133. Day 134 retrieves and checks during the sort, uses parallel applications and ends with an independent assigned exit.
- The paper grid and plot support the stated mathematics. The menu plot has equally spaced fourths with marks at `1/4`, `3/4` and `1`. I found no unsafe handling, required personal disclosure or key that rejects a correct equivalent result. Art quality and a separate blind key read were outside this read.
- Verified the day 132 attribution against [Illustrative Mathematics, grade 5, unit 6, lesson 20](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/lesson.html) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The public lesson supports distribution, comparison and testing scaling rules. The course identifies the error register as from memory. Classroom timing remains untested.

### Scored questions, teaching and answer exposure

| Question | Where the required thinking was taught | Where I checked for its answer |
|---|---|---|
| X131 | d131:37–45, area, unchanged endpoint and multiplier | Both modeled rectangles, practice rows, blank grid and slip. Neither model supplies the requested proof. |
| S1a | d127:37–51, d129:38–52 | Day 132 board work, practice and Copies and changes. The four comparisons are reserved. |
| S1b1 | d127:37–51, d129:40–42, d130:40–44 | S1a remains visible as authorized. Students supply their own copy arguments. |
| S1b2 | d129:40–42,58 and d132:44–46 | The doubling question covers zero. It does not supply the complete corrected rule for all factors. |
| S1b3 | d131:37–45 and d132:36–38 | The sheet supplies the specified equality and multiplier. Students must explain the new partitions and unchanged amount. |
| X132(a) | d129:50–62 and d132:58 | Checked both reference choices in prior practice, the saved sheet and the exit. No worked comparison of the assigned pair. |
| X132(b) | d131:37–39 and d132:36–38,50 | Checked the seventh examples and saved fifths explanation. The sixths case remains fresh. |
| C1a1 | d119:39–43, d120:39–41 | Common parts and prior equivalent sums. Results appear only after independent work closes. |
| C1a2 | d120:41–51 | Same check of the difference, with no denominator supplied. |
| C1b1 | d120:39–41, d122:37–49 | Mixed-number models and Common parts. No answer supplied. |
| C1b2 | d122:37–49 and d123:38–40 | Checked the saved length work and Common parts. The earlier numerical result is addressed above. The new equivalent expression remains independent. |
| X134a | d119:39–43, d134:42 | Equal-parts contrast, endpoint application and menu. New sum. |
| X134b | d131:37–39, d132:36, d134:42 | Repartitioning examples and menu. New missing numerator. |
| X134c | d122:37–39, d134:43 | Returned computation and exchange contrast. New mixed difference. |
| X134d | d123:42, d134:43 | Tank examples and menu. Students must translate the different ribbon wholes. |
| X134e | d122:37–39, d124:43, d134:43 | Estimate contrast, application and menu. Earlier numerical repetition addressed above. |
| X134f | d125:34–42, d134:44 | Eighths repair, application plot and blank response space. New readings. |
| X134g | d125:42–54, d126:56–58, d134:44 | Two practice plots and menu plot. The latter supplies observations only. Students calculate the total and equal share. |
| X134h | d127:39–41, d129:40–42, d134:45 | Covered-length example, five-box application and menu. New comparison. |
| X134i | d131:37–39, d132:38, d134:45 | The additive example uses `2/7`. The student must refute a different equality and construct a replacement. |
| X134j | d129:42, d132:46, d134:45 | Empty-copy examples and five-box application. The improper-factor case is new. |
| X134k | d062:54–64, d131:51, d134:55 | Returned multiplication paper, tens-row conference and menu. The new full product is absent from practice. |
| X134l | d121:39–51, d134:42 | Thirty-sixths contrast, counterexamples and menu. The specified denominator and sum require a new defense. |

The retained P1 and P2 records were checked against d123:58,70 and d126:56–64. Day 133 correctly reuses those records, keeps P0 formative and separates M1 maintenance from the unit judgments. I found no additional teaching gap or same-question answer exposure.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:131": {"courses/math-grade-5/u09-4/d131.md": "235e531ac3545ef3"}, "day:math-grade-5:132": {"courses/math-grade-5/u09-4/d132.md": "5d9d50ccc8edd1d3"}, "day:math-grade-5:133": {"courses/math-grade-5/u09-4/d133.md": "e46b2bb01d000df5"}, "day:math-grade-5:134": {"courses/math-grade-5/u09-4/d134.md": "be7473745bf1274c"}} -->
