STATUS: FAIL
Line: days math-grade-6 115-117

I read Days 115, 116 and 117 in order, including teacher, student and home instructions, their 78 item rows, wrong-answer records, materials, handbacks, assessment record and relevant preceding lessons. Days 115 and 116 correctly use independent assessment sittings, and Day 117 returns the three records and supplies matching individual retries. Day 115 has a confirmed mechanical failure and misses an earlier marking commitment. The common section faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d115.md:56–57` | FIRM | mechanical | The required lesson check reports `FAIL courses/math-grade-6/u06-6/d115.md: At home parts add to 45 minutes; a teaching day runs 30 to 40`. The home parts total 40 + 5 = 45 minutes. `scripts/lesson.py:354,362` tests the Application classification despite the documented Check engine and end assessment. | Have the lead correct assessment recognition in the home check and generated home view for this Application day carrying the end assessment. Preserve the 45-minute product required by `s06.md:60,247,265`. Rerun the filtered lesson check. |
| `d115.md:28,69–71` | FIRM | handoff | `d114.md:11,90–92` promises the second fifteen-set E114 marking batch after Day 115. Day 115 files those slips and specifies only the 60-minute P1 marking session. The missing batch costs another 10 minutes. The afternoon requires 60 + 10 = 70 minutes, even though the comparisons themselves take 60. | Add the second E114 batch explicitly to Tomorrow. Finish the fifteen sets, record R and copy unresolved P and Q cues, then refile the slips with Grid 114. State 70 minutes that afternoon and distinguish the 282-minute Section 6.6 allocation from the 292 minutes actually scheduled across these three afternoons including inherited work. |
| `d115.md:77–85` | SOFT | other | The student page begins with table directions and omits the student-word goal required by `LESSON-DAY.md:206`. | Add “I can defend my choice using equations, tables and graphs.” above the table directions. |
| `d116.md:59,73` | SOFT | handoff | The parent is directed to choose a priority letter using “the repair list,” but the home instructions do not identify a usable list connecting mistakes to letters. The supplied short key gives mathematical results only. | Identify the teacher's error-letter key by its printed title and direct the parent to the matching mistake and letter. Give the same fallback for secure work as in Tomorrow. |
| `d117.md:40–42,110–118` | SOFT | other | The new material fits the reading cap, but a student receiving extensive feedback could interpret the instructions as requiring a complete reread of all three returned papers. The earlier P1 and S stems alone contain 385 words after removing the practice labels. | Tell students to locate the marked steps and read only their flagged questions and cues. Give any extra reading support privately without supplying answers. |

**Counts:** 2 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 115 | 2 | 1 |
| 116 | 0 | 1 |
| 117 | 0 | 1 |

**Data fixes for the lead:** None additional to the section report. Preserve Day 115's `Application` kind, `end` assessment designation, nine P1 components and existing assessment minutes.

**For the layer above:** `scripts/lesson.py:354,362,2573` should recognize the explicitly declared Check engine on the end-assessment Application day for home timing and presentation. The present check conflicts with the unit's required home assessment budget. The separate section-level conflicts are listed above.

**Checked / not checked:**

- Both verbose day-shape reports passed. The original lesson command encountered a traceback. With browser printing disabled, the filtered check returned the Day 115 failure above, zero Day 116 and Day 117 failures, and zero piece failures. The targeted `lesson_course.py` check independently returned one failure in three days. The structural frame check passed.
- **Day 115 engine.** The section explicitly justifies the Check override at `u06-6.md:105–108`. `ENGINES.md:107` exempts that sitting from guided Show and a separate exit. The classroom schedule is 5 + 40 + 5 = 50 minutes, with 40 + 5 = 45 on the shorter calendar. The product divides into 10 + 8 + 12 + 10 minutes, then four minutes of private reading and one for collection. The comparison grid supplies 40 vertical spaces against the required minimum of 36.
- **Day 116 engine.** The four independent blocks total 3 + 1 + 1 + 5 = 10, 3 + 7 = 10, 6 + 4 = 10 and 6 + 4 = 10 minutes. Opening and private checking add ten minutes on the full calendar. The shorter calendar omits the opening. The S2 exchange is tight, but simultaneous row collection and release make impossibility unproved.
- **Day 117 engine.** The schedule is 5 + 5 + 5 + 5 + 20 + 10 = 50 minutes, or 45 without the opening. The return scan takes 30 × 3 = 90 seconds within two minutes. The second scan has the same allowance. Group repair uses 120 + 90 + 90 = 300 seconds for the teacher's group and 90 + 120 + 90 = 300 seconds for concurrent pairs. The revision circuit uses 30 × (20 + 5 + 5) = 900 seconds, exactly minutes 3 through 17. The fresh-work deficiency is counted in the section report.
- **Reading and safety.** Using `lesson.words()` with resolved question references, Day 115's page and grid contain 159 words, Day 116's page and short key contain 388, and Day 117's longest new-material route contains 228. Returned-work reading is addressed above. No personal earnings disclosure, cutting hazard, unsafe movement or compulsory public explanation was found.
- **Handoffs.** Checked `handbacks.csv:128–131`, the Day 114 return, the retained P1 record, short-paper return, individual retry and planned audit release. Days 118 and 119 have ledger rows but no written day pages yet. Their eventual receipt remains unverified and is not counted as a failure here.

### Assessment and exit evidence

The following locations establish the taught work. I checked the matching stems, student pages, teacher directions, retained papers, supplied grids, contrasts and available keys for answers students could copy.

| Item | Teaching evidence | Answer exposure |
|---|---|---|
| P1a | `d112.md:43–49`, quantity definitions, units and dependence | The supplied rates establish the situation. Students must define their own letters and roles. |
| P1b, P1c | `d112.md:45,55`, `d113.md:43`, rate equations | Neither required pay equation is supplied. |
| P1d, P1e | `d112.md:41,55`, `d114.md:41,53`, constructing and checking rows | Inputs and rates are supplied. Outputs remain independent. |
| P1f, P1g | `d033.md:40–42,62`, `d047.md:45–49`, `d113.md:41–55`, `d114.md:43,53` | The grid has no supplied axes, scales, points or lines. |
| P1h | `d113.md:43,55,63`, linking a point, row and equation | No completed point explanation appears in the student material. |
| P1i | `d046.md:40–44`, `d112.md:45–49`, `d114.md:41–53` | The three-hour amounts and comparison are absent. The teacher's marking guidance stays private. |
| S1 | `d097.md:41–55`, substitution and strict comparison | Neither the trial results nor the solution sets are supplied before submission. |
| S2a, S2b | `d097.md:43,55–59`, `d112.md:45`, variable set and fixed unknown | Collection precedes release of the equation containing the expression. |
| S3a, S3b | `d098.md:47–59`, `d099.md:41–55`, equal operations and substitution checks | Both length cases use fresh quantities. |
| S4a, S4b | `d101.md:43–49,55–57`, order and grouping | Neither translation is supplied. |
| S5 | `d101.md:41–45,55–57`, grouped factors, terms, coefficient and quotient | The headings identify requested categories. Students supply the mathematical parts and reason. |
| S6a, S6b | `d109.md:40–46`, `d110.md:40–52`, fractional substitution, units and order | Required formulas are supplied as planned. Substitutions, results and operations remain independent. |
| S7a, S7b, S7c | `d105.md:43–51`, `d106.md:41–53`, `d107.md:41–53` | No expanded, factored or collected answer is supplied before the private key. |
| S8a, S8b | `d104.md:45–47`, `d111.md:56`, proof and counterexample | The verdicts and reasons remain independent. |
| S9a, S9b, S9c | `d108.md:42–44`, `d109.md:40–50`, `d110.md:42` | The zero-power value and evaluated products are absent before submission. |
| E117 A, B, C | `d097.md:41–55`, matching repair sheets A–C | Fresh candidates, boundary and input set. |
| E117 D, E | `d098.md:47–59`, `d099.md:41–55`, sheets D–E | Fresh decimal equation and fractional-length situation. |
| E117 F, G, H | `d096.md:47`, `d101.md:41–57`, sheets F–H | Fresh translation, grouped expression and substitution. |
| E117 I, J, K | `d105.md:43–51`, `d106.md:47–53`, `d107.md:41–53`, sheets I–K | Fresh expressions in all three directions. |
| E117 L | `d104.md:47`, `d111.md:56`, sheet L | The contrast teaches the test. It does not supply this pair's verdict. |
| E117 M, N, O | `d108.md:42–44`, `d109.md:40–50`, `d110.md:42–52`, sheets M–O | Fresh power, coefficient and precedence cases. |
| E117 P, Q, R | `d112.md:43–49`, `d113.md:41–55`, `d114.md:41–47`, sheets P–R | The retry grid is labeled and unmarked. None of the three assigned answers is printed. |
| E117 S | `d100.md:41–53`, sheet S | The printed fraction matches the current item row and has a distinct quotient. The parent-plan conflict is counted above. |
| E117 T | `d102.md:41–53`, sheet T | The student must produce the new percent equation. |
| E117 U | `d096.md:37,47–53`, sheet U | The ribbon quantities differ from the worked tape. |
| E117 V | `d111.md:40–56`, `d112.md:53`, sheet V | The student must expand and correct a different equality. |

The common E117 explanation is prepared through `d117.md:48–58`. The repair examples are put away before the retry at line 60. I found no additional same-question answer giveaway or key that rejects a mathematically valid response. This was a contributor page read, not a blind key pass.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:115": {"courses/math-grade-6/u06-6/d115.md": "bf9968276b337d28"}, "day:math-grade-6:116": {"courses/math-grade-6/u06-6/d116.md": "f92e01285a61e326"}, "day:math-grade-6:117": {"courses/math-grade-6/u06-6/d117.md": "105432dd04f1a059"}} -->
