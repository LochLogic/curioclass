STATUS: FAIL  
Line: days math-grade-5 131-134

I read days 131–134 in order, the complete section plan and its five pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching and handoffs used by these days. The mathematics and scored questions are sound. The ordinary teaching days have substantive retrieval, checks of every student and independent work. The section needs a fix round for the shorter schedule, the opening of day 134 and one practice requirement that students receiving reading support cannot complete as directed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d132.md:84–86` | FIRM | timing | The page explicitly withdraws the 45-minute path required by `scope-and-sequence.md:164–166` and `source-map.csv:117`. There is a genuine conflict above the day. Five opening minutes, ten teaching minutes, twenty for S1, ten for synthesis and five for the exit already total **50 minutes**, before any separate repair. The source map also sends five practice minutes to day 134, whose entire opening is already allocated. | Refer the allocation to the lead as specified below. Keep the full S1 and exit intact. Once the shorter allocation is settled, write the actual sequence and receiving practice slot on both pages. |
| `d134.md:30–34,95` | FIRM | one-adult | Section plan `u09-4.md:198` requires the teacher to scan the circled routes and redirect mismatches. The page adds checking the marked decimal comparison privately alongside those routes. Even allowing only two seconds per student for the combined inspection gives **30 × 2 = 60 seconds**. The same minute must first accommodate opening folders, circling numbers, writing comparisons and marking places. Four minutes of C1 revision consume the remainder of the five-minute part on both paths. | Verify the assigned numbers against the record during preparation. Use the opening minute for a simultaneous comparison on paper, with the hundredths marked and a visible retry if needed. Check the privately circled routes while students revise C1 independently, redirecting mismatches before movement. Make the corresponding change to the section plan's sort instructions. |
| `d134.md:61–65,161` | FIRM | lost | `items.csv:679`, `s09-P134-20(b)`, requires students to check a partner's reasoning. Its look-fors explicitly require a specific check of the other solution. The day instead directs students needing the group reading to check their own cases. The last three minutes are entirely occupied by reading, leaving **3 − 3 = 0 minutes** for the required exchange. The same mismatch applies to an unpaired student. | Give the reading group its three-minute reading during the preceding four-minute representation interval, leaving one minute to label the alternative representation. Keep four minutes for inventing and solving and three for the exchange. Form one group of three when necessary, with each student checking the next paper. Keep the separate short-path omission of the entire new-case task. |
| `d131.md:84–86` | FIRM | handoff | `source-map.csv:116` sends five minutes of day 130's repeated scaling practice to this shorter opening. The page gives yesterday's copy three minutes and the unrelated fraction-product retrieval two. The five-minute return loses **5 − 3 = 2 minutes**. Day 130's shorter page explicitly drops its final factor correction (`d130.md:90`). | Use all five opening minutes for the earlier scaling practice and returned slip. Integrate the day 38 product retrieval and check into the first two minutes of the ten-minute area-model explanation, using the remaining eight for the folds, equation and endpoint. Preserve the independent work, S1 preparation and exit. |
| `d132.md:74–82,96` | SOFT | handoff | The home block asks the parent to read *Copies and changes*, but the generated home print list names only the student page and exit. Its question table contains none of the S1 prompts. The home instructions also omit the written cue needed for tomorrow's revision. The separate sheet exists. | Tell the parent to obtain *Copies and changes* and its teacher key before starting, cover the lower questions, and privately flag one step after collection without supplying the answer. |
| `d131.md:76–78` | SOFT | ladder | The home explanation counts the smaller pieces and points to the boundary, but leaves the connection to multiplication by one for the child to infer from the later questions. The classroom explanation at lines 37–39 supplies that connection directly. | After counting, have the parent write `(1/3) × (5/5) = 5/15` and explain that all five rows make one whole height. |
| `d132.md:44–50` | SOFT | handoff | Students whose day 131 work is incomplete for a reason other than changing only the denominator have a nine-minute repair slot, but only the denominator error has explicit directions. A correct drawing with no explanation of why the multiplier equals one is a plausible example. | Add a branch asking those students to label the complete set of rows, write the fraction equal to one and connect it to the unchanged boundary. |
| `d134.md:85–91` | SOFT | handoff | The home block refers to the matching application and assigned number without telling the parent how to choose either. The routing instructions appear on the classroom page. | Give the parent the number-to-application mapping and direct them to choose the first unresolved difficulty, with 8 or 12 for a secure child. |

**Counts: 4 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 131 | 1 | 1 |
| 132 | 1 | 2 |
| 133 | 0 | 0 |
| 134 | 2 | 1 |

**Data fixes for the lead:**

- `data/plans/math-grade-5/days.csv:131`, day 130, `shows`. The course-level trace reports `FAIL day 133: the items shows names miss part(s) 5.NBT.B.5 (a) of parts.csv`. The multiplication products exist and are administered on day 130. The trace omits them. Appending `s09-M1a s09-M1b` after `s09-X130` clears the failure in an in-memory trace check. The lead should also distinguish the maintenance evidence from the scaling goal in the trace convention. Keep M1 outside day 133's assessment judgment, as `s09.md:61,71` specifies. This originates in section 9.3 and is outside the requested day-file failure filter.
- `data/plans/math-grade-5/source-map.csv:117`, `why`. Reconcile the shorter-period instruction with the retained S1 window and the occupied day 134 opening. The required decision is below.

**For the layer above:**

- `scope-and-sequence.md:164–166`, `source-map.csv:117`, `s09.md:77,159` and `u09-4.md:160–165,198–202`. Resolve day 132's shorter-period conflict explicitly. The ordinary shortened teaching pattern provides fifteen independent minutes, while S1 alone requires twenty. Day 134's existing opening requires one minute for sorting and four for revision, leaving **5 − 1 − 4 = 0 minutes** for the proposed incoming practice. I recommend specifying a full 60-minute meeting for day 132 in the shorter timetable, retaining the repeated practice there and removing the transfer to day 134. This is a scheduling decision for the lead. If every meeting must remain 45 minutes, the assessment and teaching allocations need a coordinated redesign above the day.
- `u09-4.md:198`. Coordinate the private route verification with the independent revision as described in the day 134 finding. Keep the five-minute opening and all four revision minutes. Counted once above.

**Checked / not checked:**

- Read `lessons.txt` first, then the specified plans, pieces, days, applicable engine and lesson rules, defaults, course rules, relevant CSV rows, records, grid and multiplication sheet. Checked the incoming day 130 directions and the planned day 135 transition.
- Both verbose `dayshape.py report` runs produced no finding for these days or their section plan. The reported shape faults concern days 52, 75, 76 and 97. `frame.py check math-grade-5` returned zero failures.
- `lesson.py check` could not create its temporary print file in the sandbox. The full rerun with browser printing disabled returned zero file failures for all four days and all five pieces. The repository-wide exit was 1. The separate course trace failure is identified above. Printed page counts and slip fit remain unverified.
- Day 132's mechanical note about 120 minutes is informational. Its two marking allocations are each 30 × 2 = 60 minutes, plus ten minutes for exits. Day 135 is unwritten, so its receipt of day 134's work cannot yet be verified.
- The engine checks pass in substance apart from the findings above. Day 131 has at least 18 solo minutes on the full repair path and 15 on the short path. Day 132 preserves twenty independent S1 minutes. Day 133 correctly uses the Check exceptions. Day 134 retains 26 independent minutes before the trade on the ordinary path and at least 17 on the short reading-support path.
- Full-day totals are 60 minutes each. The stated shorter totals are 45 for days 131, 133 and 134. Day 133's short calculation is 4 + 7 + 24 + 5 + 5 = 45. Home totals are 34, 39, 45 and 35 minutes respectively. After-class marking totals are 10, 130, 120 and 70 minutes.
- Checked reading load using `lesson.words()`. Student-page totals are 210, 157, 58 and 325 words before prescribed oral reading and route selection. Checked the additional papers and assigned reading separately. There is no demonstrated breach of the 350-word independent-reading limit. Kit 21's teacher-prose ceiling explains why the current checker accepts the longer teacher pages.
- Checked the printed S1, C1 and twelve menu prompts against their corresponding item stems. Checked the grid and the liter plot for mathematical content. The plot has equal fourths with marks at 1/4, 3/4 and 1. No unsafe handling, required personal disclosure or incorrect mathematical answer was found.
- Verified day 132's adaptation against [Illustrative Mathematics, Grade 5, Unit 6, Lesson 20](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/lesson.html) and its [preparation narrative](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/preparation.html). The distribution review and generalization about product size match the public lesson. The other three days identify their work as original. The error register identifies its examples as from memory. Classroom timing is an estimate, not an observed trial.

**Scored-question teaching and disclosure check**

| Question | Teaching evidence | Where the answer was checked for disclosure |
|---|---|---|
| X131 | `d131.md:37–45` connects the cuts, unchanged boundary, multiplier and endpoint. | The folded thirds, recut fourths, practice rows, blank grid and slip. No completed four-sevenths proof is supplied. |
| S1a | `d127.md:37–51`, `d129.md:38–52` teach positive copies and comparison with one, including whole copies. | Day 132's opening and practice, returned grid and the uncovered top of *Copies and changes*. No four-product answer list is supplied. |
| S1b1 | `d127.md:39–51`, `d130.md:38–44` teach partial and additional copies. | S1a is intentionally visible. Students may reuse their own reasoning. No supplied copy arguments answer these four cases. |
| S1b2 | `d129.md:38–42,56–58`, `d132.md:44–46` teach the three factor ranges and zero. | The doubling question and printed false rule. The zero example does not supply the complete corrected rule. |
| S1b3 | `d131.md:37–39`, `d132.md:36–38` teach repartitioning through multiplication by one. | The earlier thirds and sevenths examples and the printed fifths equality. The student must still explain the cuts and preserved value. |
| X132(a) | `d129.md:50–52,62` explicitly changes the reference factor for one product. | Day 132's practice, collected S1 and partner examples. No worked comparison of this product against both factors. |
| X132(b) | `d131.md:37–39`, `d132.md:36–38` teach why smaller pieces can preserve an amount. | Returned grid, sevenths work and the printed objection. No completed sixths-to-eighteenths explanation. |
| C1a1 | `d119.md:39–43`, `d120.md:39–41` teach common parts and addition. | *Common parts*, S1 revision, directions and covered results. No supplied equivalent sum. |
| C1a2 | `d120.md:41,49–51`, `d121.md:39–41` teach subtraction using equal units. | The same assessment materials. No supplied twenty-fourths expression. |
| C1b1 | `d120.md:37–41`, `d122.md:47–49` teach mixed-number addition and rewriting whole amounts in fractional units. | All four printed C1 expressions and the closed prior work. No completed mixed sum. |
| C1b2 | `d122.md:37–39,47–55` teaches exchanging a whole and subtracting equivalent fractions. | The adjoining mixed addition, prior work and results display. Results are withheld until completion and cannot alone earn credit. |
| X134a | `d119.md:39–43`, `d134.md:42` teach joining common parts. | Route 1, fifths application and menu. No sixtieths solution. |
| X134b | `d131.md:37–45`, `d134.md:42` teach multiplying both counts. | Route 2 and the endpoint sort. No completed ninths-to-twenty-sevenths equation. |
| X134c | `d122.md:37–39`, `d134.md:43` teach the exchange. | Route 3 and tank application. The supplied fourths example does not solve the new subtraction. |
| X134d | `d123.md:42`, `d134.md:43` teach identifying incompatible wholes. | Route 4, tank application and ribbon question. No ribbon lengths are worked out for the student. |
| X134e | `d120.md:39–41`, `d122.md:37–39`, `d134.md:43` teach estimation and comparison with an exact remainder. | Route 5 and the recovery problem. Neither supplies the strip remainder. |
| X134f | `d125.md:38–42`, `d126.md:34`, `d134.md:44` teach equally spaced eighths. | Route 6, application plot and menu. The new inch scale across one is not supplied. |
| X134g | `d125.md:50–54`, `d126.md:38–40` teach totaling readings and redistribution. | Route 7, application plot and printed fourths plot. The plot supplies the data only. |
| X134h | `d127.md:39–41`, `d134.md:45` teach a proper fraction of a positive copy. | Route 8, box application and secure example. No comparison using 9/13 is supplied. |
| X134i | `d131.md:37–39`, `d132.md:36–38` teach why additive renaming fails. | Route 9 and box application. The earlier sevenths example uses a different numerator and change. |
| X134j | `d127.md:57`, `d129.md:42`, `d134.md:45` teach the empty start. | Route 10 and box application. The general zero rule is taught, with a fresh improper factor on the exit. |
| X134k | `d061.md:60`, `d062.md:58`, `d131.md:51` teach the tens row and partial-product alignment. | Returned M1, route 11 and the 416 application. No product or tens row for 708 × 36 is supplied. |
| X134l | `d121.md:39–41,49–51`, `d134.md:42` teach the validity of larger common multiples. | Route 12, fifths application and counterexample. Neither the choice of 56 for this pair nor the completed sum is supplied. |

The retained P1 and P2 evidence is reused without fresh collection. P0 remains formative, and M1 remains separate maintenance evidence. I found no same-question answer giveaway or additional teaching gap in the scored questions. This was a contributor page read, not the separate blind key read or rendered-image review.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:131": {"courses/math-grade-5/u09-4/d131.md": "b455cd0b1e82ccaa"}, "day:math-grade-5:132": {"courses/math-grade-5/u09-4/d132.md": "e5571a1f06fb3dff"}, "day:math-grade-5:133": {"courses/math-grade-5/u09-4/d133.md": "e46b2bb01d000df5"}, "day:math-grade-5:134": {"courses/math-grade-5/u09-4/d134.md": "2731ad4ed9cf1c5e"}} -->
