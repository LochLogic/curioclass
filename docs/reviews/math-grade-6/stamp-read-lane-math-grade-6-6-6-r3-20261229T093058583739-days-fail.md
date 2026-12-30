STATUS: FAIL  
Line: days math-grade-6 115-117

I read days 115, 116 and 117 in order, including their teacher, home and student paths, referenced pieces, earlier teaching and incoming handoffs. The two independent sittings preserve the intended mathematical coverage. Day 115 fails the requested mechanical check, and day 116 risks losing the link between a student and the continuation of the assessment. The section-origin findings above also affect implementation and are counted there once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d115.md:54–57` | FIRM | mechanical | `lesson.py check` reports “At home parts add to 45 minutes; a teaching day runs 30 to 40”. The day remains Application in `days.csv`, despite its check-engine override. The home blocks total 40 + 5 = 45. | Keep all nine P1 prompts in the 40-minute home assessment. Remove the separate five-minute home reading block and make silent checking available to early finishers within the 40 minutes. Keep the paper and written-comment instructions. Preserve the classroom's 45-minute assessment. |
| `d116.md:15–16,36–38,46,102–104` | FIRM | handoff | The first numbered slip is collected separately. Only Side 2 is printed for the continuation, and the generated name line is on Side 1. Side 2 asks students to number their answers but never identifies the owner. The teacher must later match 30 continuations with 30 slips and saved jottings. This breaks the returned-paper identification requirement in kit lessons 37 and 58 and puts the individual record at risk. | Pre-number each continuation and jot sheet with the same private folder number as the slip. Direct students to verify the number before writing. Collect by row and match by number before folding the continuation around the slip. |
| `d115.md:79–87` | SOFT | other | The student page begins directly with directions. `LESSON-DAY.md:206` calls for the goal in student words. | Add the section's goal, “I can defend my choice using equations, tables and graphs.” |
| `d116.md:59`, `d117.md:72–80` | SOFT | handoff | The home adult is told to choose a letter using the repair list. The generated home questions provide answers, but the home directions do not identify where to find the letter-to-error mapping. | Name the Unit 6 error register or supply a short adult-only letter guide with the assessment key. Explain how to select one risk for secure work. |
| `d117.md:58,64,104–122` | SOFT | other | A secure student receives a risk, while the retry asks how the solution fixes a marked step. The section explicitly allows explaining how the risk was avoided, but the student directions do not say this. | Add “If your work was already correct, explain how you avoided the marked mistake.” |
| `d117.md:68` | SOFT | other | The no-copy path says to use individual masters and blank paper without explaining how several students on the same route receive the same diagram or concealed retry. | Specify reusable sets prepared in advance or give an explicit board-and-paper fallback for each assigned route, including Q's axes and S's stacked fraction. Keep retries concealed until the exit. |

**Counts:** 2 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 115 | 1 | 1 |
| 116 | 1 | 1 |
| 117 | 0 | 2 |

The shared independent-work, S2a release, retry S, marking and error N findings are counted in the section report.

**Data fixes for the lead:** None additional to the section report. Preserve day 115's Application classification and the existing assessment ownership. The paper-identification fix can use the existing numbered folders and materials.

**For the layer above:** Resolve the section-report conflicts concerning fresh Respond work, marking, N and retry S. The academic demand of P1 and S1–S9 should remain intact.

**Checked / not checked:**

- The original filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only rerun with browser printing disabled returned the day 115 FAIL above and zero failures for days 116 and 117 and all section pieces. Independent scoped checks confirmed those results. `frame.py check math-grade-6` returned zero failures. Both requested day-shape reports returned zero faults.
- Day 115's check override is justified at `u06-6.md:103–108`. Day 116 uses the default check exception. Neither requires a separate guided Show or exit. Both have visible retrieval, independent assessment and private collection.
- Day 117 uses the approved `Show: mark the page` at lines 38–42. Thirty group numbers at three seconds each take 90 seconds within the two-minute comparison-reading interval. The teacher redirects mismatches and rechecks widespread misses. The independent-work substance fails at the section level as recorded above.
- The full classroom paths total 50 minutes each. Days 115 and 116 retain 40 + 5 on the short path. Day 117 retains 5 + 5 + 5 + 20 + 10 = 45. The scheduled omissions preserve the returns and exits.
- Day 116's private check totals 60 + 20 + 180 + 40 = 300 seconds. Day 117's first group interval uses 120 + 90 + 90 = 300 seconds. Its individual feedback costs 30 × (20 + 5 + 5) = 900 seconds, exactly the 15 minutes from minutes 3 through 17. No spare feedback time remains.
- Using `lesson.words()`, the student pages contain 156, 327 and 123 words. Day 115's grid adds three. Day 116's folded key adds 66, bringing the page and key to 393 before the read-aloud allowance. Day 117's longest assigned Repair and Retry pair adds 105. I did not establish the total rereading burden of every possible returned-paper combination.
- Checked fictional-money safeguards, seated work, paper alternatives, private feedback and access provisions. No unsafe activity or required personal disclosure found.
- Day 114's E114, P and Q instructions at `d114.md:90–92` reach `d115.md:69`, `d116.md:73` and `d117.md:40–60`. Days 118 and 119 are unwritten. Their planned handoffs agree with `handbacks.csv:131` and the course-level day rows, but receipt on actual pages remains unverified.

### Assessment and exit trace

The following checks cover teaching and potential answer exposure. References to earlier days are to the corresponding course day files.

| Item | Earlier teaching | Where the answer was checked for exposure |
|---|---|---|
| P1a | `d112.md:43–49` | Day 115 directions and student prompt. The quantities are given, but students define and assign the variables. |
| P1b, P1c | `d112.md:45,55` | Day 115 student page and comparison grid. Neither equation is supplied. |
| P1d, P1e | `d112.md:41,55–59` | The rates and requested inputs appear, without calculated rows. |
| P1f, P1g | `d113.md:41–49,55–59`, `d114.md:41–53` | The grid is blank. Students choose scales and construct both graphs. |
| P1h | `d113.md:43,55` | Earlier examples use other relationships. No completed point explanation is printed. |
| P1i | `d113.md:43`, `d114.md:41–53` | The rates are givens. The three-hour amounts and decision remain independent. |
| S1 | `d097.md:41–49,55` | First display, slip, opening and folded key. No solution is displayed before collection. |
| S2a | `d097.md:43,55–59` | The continuation contains the expression. The incomplete-slip exposure is recorded in the section report. |
| S2b | `d097.md:41–43`, `d098.md:49` | The continuation supplies the equation but leaves the solving and justification to students. |
| S3a | `d098.md:47–49`, `d099.md:41,55` | Continuation and opening. No equal operation or solution is supplied. |
| S3b | `d098.md:49`, `d099.md:43–45,55` | Fractional scaling was taught on different quantities. |
| S4a | `d101.md:49` | No completed subtraction expression appears before submission. |
| S4b | `d101.md:41–45,55–61` | The grouped translation is independent. |
| S5 | `d101.md:41–49,55–61` | The headings identify requested vocabulary, without filling the six boxes. |
| S6a | `d109.md:46`, `d110.md:40–46,52` | Both formulas are authorized givens. Substitutions, results and units remain independent. |
| S6b | `d109.md:44`, `d110.md:52` | No worked order line is supplied. |
| S7a | `d105.md:43–45`, `d106.md:41–43` | The continuation supplies only the original expression. |
| S7b | `d107.md:41–43` | No common factor is supplied. Alternative valid factors are accepted. |
| S7c | `d105.md:47–51`, `d106.md:53–57` | Students must preserve the constant and explain the property. |
| S8a | `d104.md:45–47`, `d105.md:45` | Both expressions are givens. The property argument remains independent. |
| S8b | `d104.md:47`, `d111.md:56` | No counterexample is given before submission. |
| S9a | `d109.md:42` | The opening supplies no zero-power answer. |
| S9b | `d108.md:44`, `d109.md:40,56` | The product is given. Its power notation and value remain independent. |
| S9c | `d108.md:44`, `d109.md:50`, `d110.md:42` | Decimal repeated multiplication was taught on different values. |

For E117, I compared each assigned retry against its matching worked contrast, its independent practice question, earlier unit examples, the day 117 display and the spoken model. The previous work is put away at `d117.md:60–64`.

| Retry | Teaching line | Exposure result |
|---|---|---|
| A | `d097.md:41–43` | Fresh substitution trials. |
| B | `d097.md:45–49` | Fresh strict-boundary decision. |
| C | `d097.md:43,55` | Both outputs must be calculated. |
| D | `d098.md:47`, `d099.md:41` | Fresh decimal equation. |
| E | `d099.md:43–45` | Fresh fractional length. |
| F | `d101.md:49` | Fresh ordered subtraction. |
| G | `d101.md:43–45` | Fresh outer-term identification. |
| H | `d096.md:47`, `d102.md:51` | Fresh coefficient substitution. |
| I | `d105.md:45` | Fresh expansion. |
| J | `d107.md:41–43` | Fresh factor choice. |
| K | `d105.md:47–51` | Fresh collection with a constant. |
| L | `d104.md:47` | Fresh pair requiring a counterexample. |
| M | `d108.md:44`, `d110.md:42` | Fresh decimal cube. |
| N | `d109.md:50`, `d111.md:40–42` | Fresh coefficient and square. |
| O | `d109.md:44` | Fresh operation-order case. |
| P | `d112.md:45`, `d113.md:43` | Input is given. The dependence explanation remains independent. |
| Q | `d113.md:41–43` | Correctly scaled blank axes. The requested point is unmarked. |
| R | `d113.md:45`, `d114.md:43` | The modeled additions are 9 and 23. The retry uses 16. |
| S | `d100.md:41,53` | The printed 4.14 case is fresh. The conflicting unit version is recorded above. |
| T | `d102.md:41–43` | Fresh percent equation. |
| U | `d096.md:37,47–53`, `d097.md:53` | Fresh part and whole values. |
| V | `d111.md:40–42`, `d112.md:53` | The repair uses fours. The retry requires a new repeated-factor correction with threes. |

No additional same-question answer exposure or demonstrably incorrect mathematical key was found. This was a contributor page read, not a complete blind key read. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-6:115": {"courses/math-grade-6/u06-6/d115.md": "f9ff6dabaf296228"}, "day:math-grade-6:116": {"courses/math-grade-6/u06-6/d116.md": "a5bfeda03426b878"}, "day:math-grade-6:117": {"courses/math-grade-6/u06-6/d117.md": "a5e312b71df6b491"}} -->
