STATUS: FAIL  
Line: days math-grade-5 131-134

I read all four days in order, the complete section plan and its five pieces, the unit plan, the relevant course rules and ledger rows, and the earlier lessons needed to trace instruction and handoffs. The full-length lessons carry their goals, assessment evidence and repair routines. One FIRM remains in the shortened schedule for day 132. The assessment and exit questions have identifiable teaching antecedents, and I found no answer given away to the same question.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d132.md:86–92 | FIRM | timing | `scope-and-sequence.md:164–166` protects ten minutes of synthesis on the 45-minute teaching path. The page explicitly shortens synthesis to one minute. Its arithmetic is 5 Warm-up + 5 Teach + 5 Together + 5 independent repair + 8 S1a + 12 S1b + 5 exit = 45. Restoring the missing nine synthesis minutes makes 54. Even counting the entire Together block as synthesis gives only five minutes. The full S1 collection and the ten-minute repair are separately protected by `s09.md:59–60` and `handbacks.csv:151`. | Obtain an explicit day 132 exception in the shorter-path specification as described below. Preserve the complete assessment, repair and exit. Then print the authorized synthesis allocation and its substance on this page. |
| d131.md:49–53,84–88 | SOFT | content | A student assigned both the partial-copy repair and the tens-row conference can spend the entire independent block on those earlier needs, label checking and M1 revision. That student gets the equivalence model and guided multiplier check, but no independent attempt at connecting the new cuts to multiplication by one before the exit. This weakens the model-to-equation practice promised in `source-map.csv:171`. | In the seven-minute individual strip task, have students finish by showing why keeping all eight eighths preserves the restored copy, using `s09-P131-4`. Keep the three-minute M1 revision intact. |
| d133.md:51 | SOFT | one-adult | The alternative marking procedure protects students who still owe work, but the page prepares only one covered set of results. With 29 completed papers, 300 ÷ 29 gives about 10 seconds per private showing before allowing anything for signals or collection. The alternative is fragile if the teacher has to carry the results around individually. | Prepare a covered results strip in each completed folder when this arrangement is needed. Have students uncover their strips simultaneously after pencils go down. Keep the strip out of any unfinished folder. |
| d134.md:26,38,47 | SOFT | handoff | The page has every student locate a table from a preassigned number, then instructs secure students to stay at their seats and assigns them 8 or 12. Those numbers also send students needing repair to two different tables. A secure student's number alone does not distinguish the two destinations. | Put a private seat instruction beside the number for secure students when preparing folders. Choose the matching counterexample and exit number before the opening sort. |

**Counts: 1 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 131 | 0 | 1 |
| 132 | 1 | 0 |
| 133 | 0 | 1 |
| 134 | 0 | 1 |

**Data fixes for the lead:** No incorrect item values or handback rows found. If the day 132 schedule exception is authorized, update `source-map.csv:117`, `IM G5 U6 L20`, in the `why` field to record the approved 45-minute allocation and preserve the five-minute repeated-practice transfer to day 134.

**For the layer above:** Resolve the day 132 shorter-path conflict in `docs/courses/math-grade-5/scope-and-sequence.md:164–166`. The ordinary pattern reserves 5 + 10 + 15 + 10 + 5 = 45 minutes. S1 alone needs 20 independent minutes, five more than that pattern allows, before accounting for the independent portion of the previous exit's repair. The full-length unit plan itself gives day 132 five synthesis minutes (`s09.md:77`). I recommend an explicit retained-assessment exception for this day, authorizing the page's 5 + 5 + 5 + 5 + 20 + 5 schedule, including its one-minute synthesis inside Together. This is a decision for the higher layer. No assessment demand should be reduced.

**Checked / not checked:**

- **Mechanical checks.** Both verbose `dayshape.py report` commands completed with no finding naming these days or their section plan. The requested filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-5` returned zero failures. Direct read-only calls to `lesson.check_day`, `new_day_gates` and `check_piece` returned no failures for these four days and five pieces. Printed page and slip fit remain unverified.
- **Engine and minutes.** The full-day totals are 8 + 10 + 6 + 23 + 8 + 5 = 60, 5 + 10 + 5 + 29 + 6 + 5 = 60, 4 + 7 + 24 + 14 + 6 + 5 = 60, and 5 + 10 + 6 + 29 + 10 = 60. All four shorter schedules total 45. Home schedules total 34, 39, 45 and 35 minutes. Day 131 checks every multiplier at lines 43–45. Day 132 checks every starting number at lines 42–46. Day 133 uses the Check exemptions. Day 134 retrieves decimals and checks the private sort at lines 32–34. The independent work meets the engine floors on the full schedules, excluding partner exchanges and summaries.
- **One adult and marking.** The 15 simultaneous pairs allow one minute per partner. Each five-minute exit uses 1 + 3.5 + 0.5 minutes. Exit sorting takes 30 × 20 seconds = 10 minutes. The four after-class budgets of 10, 130, 120 and 70 minutes agree with the named feedback and scoring tasks. The longer marking loads are disclosed. Classroom timings remain untested.
- **Reading load.** Using `lesson.words()`, the student frames with their practice prompts contain 210, 157, 58 and 325 words respectively. The saved sheets contain 108 and 51 words. Day 134 directs students to read only their assigned practice and exit, with a longest regular assigned route of 174 words including shared directions and the student frame. The relevant individual reading paths fit the 350-word limit. Kit 21's teacher-page ceiling applies under `voice.txt:1–5` and `lesson.py:602–606`.
- **Copies, materials and safety.** The 20 printed S1, C1 and numbered exit prompts match their corresponding item stems under the lesson reader. The day 131 grid provides room for a seven-by-three region. The menu plot has equally spaced fourths and dots at 1/4, 3/4 and 1 liter. No hazardous handling or personal disclosure is required.
- **Handoffs.** I traced X130 and M1 into day 131, X131 into day 132, S1 into day 133, and X132, M1, S1 and C1 into day 134. The earlier P1 and P2 judgments remain separate from formative P0 and algorithm maintenance. Day 135 is unwritten. Its section plan at `u10-1.md:80` provides the returning-slip opening, but the receiving day cannot yet be verified.

**Scored-question teaching and answer search**

| Item | Where the demand was taught | Where I checked for the answer |
|---|---|---|
| X131 | d131:37–45,49–51, area partitions, both counts, unchanged endpoint and multiplier | Returned X130, folds, fourths display, practice rows, blank grid and slip. No supplied proof of 4/7 = 12/21. |
| S1a | d127:37–51, d129:38–52,62, comparing with either reference through the other factor | Day 132 practice, returned grid and `copies.md:11`. The four comparisons remain unsolved. |
| S1b1 | d127:33–51, d129:40–42,52, d130:38–44, partial and whole copies | The visible S1a work is the student's own evidence, expressly allowed by the plan. No supplied copy arguments. |
| S1b2 | d127:57, d129:40–42,56–58, d132:44–46, positive starts and zero | The doubling example supplies one case. The complete general rule still has to be constructed independently. |
| S1b3 | d131:37–45, d132:36–38,50, repartitioning and multiplication by one | The stem supplies the specified equality and multiplier as required. The explanation of unchanged value is reserved. |
| X132(a) | d129:50–52,62, switching the reference factor, and d130:38–44 | Day 132 teaching, practice, collected S1 and partner examples. The two comparisons for this product are fresh. |
| X132(b) | d131:37–39,57, d132:36–38,50, smaller pieces and unchanged quantities | Returned grid, seventh-part contrasts, practice and slip. No worked sixths-to-eighteenths explanation. |
| C1a1 | d119:39–43, d120:39–41, common-unit addition | `expressions.md:11`, student directions and returned S1. No supplied sum or common denominator before collection. |
| C1a2 | d120:41,49–57, common-unit subtraction | Same materials. The backward-jump teaching uses different fractions. |
| C1b1 | d120:39–41, d122:37–49, mixed quantities and equivalent counts | Same materials. The two mixed addends and their equivalent sum are reserved. |
| C1b2 | d122:37–55, exchanging a whole and improper-fraction subtraction | Same materials. Short results appear only after independent work. The scoring rule requires evidence beyond a displayed result. |
| X134a | d119:39–43, d134:42,123, joining equal parts | Assigned contrast, fifths application and menu. Fresh sum. |
| X134b | d121:39–41,55, d131:37–39, d134:42,125 | Repartitioning contrast and menu. The missing numerator is unsupplied. |
| X134c | d122:37–55, d134:43,127 | The supplied exchange uses fourths. The new subtraction and exchange remain independent. |
| X134d | d123:42, d134:43,129 | Tank comparison and menu. No supplied ribbon lengths or combined fraction answer. |
| X134e | d120:39–41, d122:37–39, d134:43,131 | Estimate contrast and tank application. The strip loss requires a new estimate and exact calculation. |
| X134f | d125:34–42,68, d126:34, d134:44,133 | Repair scale, application plot and menu. Students must build the new scale across one inch. |
| X134g | d125:42,50–54, d126:38–40, d134:44,135 | Both practice plots and the printed menu plot. The three readings are supplied, while the sum and equal shares remain unsupplied. |
| X134h | d127:39–41, d128:35–41, d134:45,137 | Covered-length contrast and five-box application. Fresh fractional product. |
| X134i | d131:37–39, d132:36–38, d134:45,139 | Earlier additive-error examples and menu. The new false equality and its replacement require a new argument. |
| X134j | d127:57, d129:42, d134:45,141 | Empty-length pictures and application. Multiplication by 13/8 is a new case. |
| X134k | d062:56–58, d063:55–61, d131:51, d134:55,143 | Returned M1, tens-row contrast and 416 application. No answer to 708 × 36 is supplied. |
| X134l | d121:39–41,51–61, d134:42,145 | Thirty-sixths contrast, counterexample task and menu. The denominator choice and sum using 56 remain independent. |

- **Sources.** Verified the public [Illustrative Mathematics Grade 5, Unit 6, Lesson 20](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/lesson.html), its [preparation narrative](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/preparation.html) and the linked [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). The lesson supports generalizing product-size comparisons. The day credits the adaptation. The other three days and the checks are identified as original. The anticipated error register is explicitly from memory. I did not independently establish error prevalence or classroom performance.
- **Limits.** This was a contributor page read with targeted key checks. No blind key-read pass, rendered-image review, classroom trial or final stamp is claimed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:131": {"courses/math-grade-5/u09-4/d131.md": "0d34248ec78d8524"}, "day:math-grade-5:132": {"courses/math-grade-5/u09-4/d132.md": "cfa53ce2dc1c2f1f"}, "day:math-grade-5:133": {"courses/math-grade-5/u09-4/d133.md": "e46b2bb01d000df5"}, "day:math-grade-5:134": {"courses/math-grade-5/u09-4/d134.md": "4916a358784a0768"}} -->
