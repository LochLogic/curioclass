STATUS: FAIL  
Line: days math-grade-5 131-134

I read all four days in order, the section plan and its five pieces, the unit plan, the relevant course rules and ledger rows, and earlier teaching and hand-off pages. The 60-minute lessons carry the intended mathematics, assessment evidence and response sequence. One FIRM remains on the shorter path. Day 132 explicitly drops a practice hand-off required by the source map, and day 134 has no receiving slot for it. The shorter schedule needs reconciliation before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d132.md:86-92`, `d134.md:95` | FIRM | handoff | `source-map.csv:117` requires five minutes of repeated independent practice from lesson 6.20 to move to day 134's warm-up. Day 132 explicitly omits it. Day 134 uses all 45 minutes already, with 5 return and revision + 10 repair + 20 application + 10 exit and recording. Its first five minutes contain one minute of retrieval and sorting plus four protected C1 revision minutes. Adding the promised practice makes 50 minutes. The scope's shorter-path exception at `scope-and-sequence.md:164` concerns a receiving warm-up already occupied by multiplication maintenance, which day 134 does not have. | Resolve the receiving slot with the lead as specified below. Replace the conditional permission to omit the practice with the agreed shorter schedule. Name the actual practice item, receiving part and five minutes on both pages if the transfer stands. Preserve S1, C1 revision and every exit. |
| `d131.md:76-78` | SOFT | ladder | The home version counts the pieces and checks the unchanged boundary, but leaves the parent to infer the connection to the multiplication equation. That connection is the central goal in `days.csv:132`. The following multiplier question provides some support. | After counting the pieces, have the parent write `(1/3) × (5/5) = 5/15` and ask why all five rows represent one whole. Keep this inside the ten-minute Fold part. |
| `d132.md:44-50` | SOFT | handoff | The nine-minute group has a clear repair for changing only the denominator. A student who drew correct partitions but omitted the equation or the reason also enters the group. The page leaves the teacher to choose that student's repair. The student still has a repair slot. | Have those students label the old and new counts on their returned drawing, write the matching multiplier and explain why it equals one before checking their marks. |
| `d133.md:25,51` | SOFT | one-adult | The fallback when someone still owes work calls for private results inside completed folders. Preparation names one covered set of results. With one outstanding paper, 29 completed papers would leave at most 300 ÷ 29 = 10.3 seconds each for individual presentation, before four signals and collection. A simultaneous private method would make the fallback more dependable. | Prepare the four short results on a covered insert in each folder. Have only students with completed papers uncover it on the signal. Keep outstanding students' inserts covered until completion. |
| `d134.md:32-34` | SOFT | timing | The first minute combines opening folders, circling a route, writing the decimal comparison, marking hundredths, showing the work and potentially retrying. Even allowing just 20 seconds for opening and writing leaves 40 seconds for two scans of 30 responses, about 0.67 second per response. The simultaneous display makes this possible but leaves little margin. | Put the comparison on the board before arrival and have students mark prewritten numerals on loose paper. Keep the route verification during the four-minute revision and use a simultaneous correction signal for the decimal retry. |
| `items.csv:662` (`s09-P134-5`), `d134.md:127` | SOFT | content | “Match the halves of 3 and 5 liters to their wholes” can be read as asking for half of 3 and half of 5. The intended quantities are already the half-tank amounts. The opening sentence and the key establish the intended reading. | Replace the second sentence with “One half-full tank holds 3 liters. The other holds 5 liters. Match each to its full capacity.” Keep the existing answer and error D. |

**Counts: 1 FIRM, 5 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 131 | 0 | 1 |
| 132 | 1 | 1 |
| 133 | 0 | 1 |
| 134 | 0 | 2 |

The day 132 to 134 hand-off is counted once, where it starts.

**Data fixes for the lead:**

- `items.csv:662`, `s09-P134-5`, optional wording fix. Retain the first sentence and replace the remainder as specified above. Raise the item version if changed.
- `source-map.csv:117`, `IM G5 U6 L20`, `why` field. The five-minute transfer needs the scheduling decision below. No change to the assessment rows, answers or error letters is warranted.

**For the layer above:**

- `scope-and-sequence.md:164-166`, `source-map.csv:117`, `s09.md:77,159`. Resolve the shorter-period allocation for day 132. The general pattern requires 5 retrieval + 10 first teaching + 15 independent + 10 synthesis + 5 exit = 45 minutes. S1 alone requires 20 independent minutes, so even substituting S1 for all 15 independent minutes gives 50. The actual shorter page uses 5 opening + 5 Teach + 5 Together + 5 independent repair + 20 S1 + 5 exit = 45, with only one explicit synthesis minute. The proposed receiving opening on day 134 is already occupied. I recommend an explicit assessment-window exception for day 132 that retains the page's ten repair minutes across Teach, Together and independent work, the full S1 and exit, and the shorter synthesis. Replace the source-map transfer sentence with “On the 45-minute path, omit the final five minutes of repeated practice after retaining an independent rule test on day 132. Day 134 keeps its feedback, revision and targeted repair.” This requires a lead decision because the present source map promises the transfer. The days should not grant themselves that exception.

**Checked / not checked:**

- **Mechanical checks.** Both requested `dayshape.py report` commands ran. No finding names section 9.4 or days 131 to 134. The other findings concern days 52, 75, 76 and 97. `frame.py check math-grade-5` returned zero failures.
- **Lesson check.** The repository-wide `lesson.py check` exited 1, with zero FAIL lines in `courses/math-grade-5/u09-4/`. All four days and five pieces passed their scoped checks. The day 132 NOTE about 120 minutes is accounted for by two separate 30 × 2-minute marking tasks. The remaining NOTES concern unwritten day 135. Browser-dependent print and slip fitting were disabled to keep the check read-only.
- **Engines and minutes.** Day 131 totals 8 + 10 + 6 + 23 + 8 + 5 = 60. Its retrieval, board scan, independent repair and exit appear at lines 31-33, 43-45, 49-53 and 61-63. Day 132 totals 5 + 10 + 5 + 29 + 6 + 5 = 60, with the corresponding moves at lines 32, 42-46, 50-54 and 62-64. Both name the previous exit group and work for everyone else. The 15 simultaneous pairs require two speaking minutes, without serial teacher hearings.
- **Check and response.** Day 133 totals 4 + 7 + 24 + 14 + 6 + 5 = 60. The Check engine expressly exempts retrieval, `Show:` and a separate exit. Day 134 totals 5 + 10 + 6 + 29 + 10 = 60. Its opening includes retrieval, a simultaneous mark and a teacher response. Its four-table limit, independent application, differentiated exit and record are present. Removing the three-minute trade and even the optional three-minute group reading leaves 23 of the 29 application minutes, above the 15-minute floor.
- **Short paths.** Day 131 totals 5 + 10 + 5 + 20 + 5 = 45 and receives day 130's omitted factor correction. Day 133 totals 4 + 7 + 24 + 5 + 5 = 45. Day 134 totals 5 + 10 + 20 + 10 = 45. The missing day 132 transfer is reported above. Home plans total 34, 39, 45 and 35 minutes respectively.
- **Marking and returns.** Exit sorting takes 30 × 20 seconds = 10 minutes. After-class totals are 10, 130, 120 and 70 minutes. The longer marking days identify the additional retained work. I traced X130, X131, X132, M1, S1 and C1 against `handbacks.csv:150-158`. Day 135 has a planned return and repair in `u10-1.md:80-86`, but its actual day page is absent.
- **Reading load.** Using `lesson.py`'s `words()`, the student pages contain 210, 157, 58 and 325 words respectively. Even including the new prompts read aloud, day 131's page, grid, exit and multiplication sheet total 256 words. Day 132's page, scaling sheet and exit total 296. Day 133's directions and both assessment sheets total 217. Day 134 assigns only one contrast, application and exit. The longest assigned current-day route totals 174 words including shared directions. The returned papers are for the student's own revision and inspection. The 350-word independent-reading limit holds on those paths. Kit 21's teacher-page allowance in `voice.txt:1-4` supersedes the older 900-word default.
- **Materials and safety.** Checked the grid, saved multiplication sheet, scaling sheet, computation sheet, menu, plot, private records and paper alternatives. The supplied exit plot places its three marks correctly at 1/4, 3/4 and 1 liter. No unsafe handling or compulsory disclosure found. Rendered appearance and classroom timing were not tested.
- **Source.** Verified the public [grade 5, unit 6, lesson 20](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-20/lesson.html) and its [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/). The distribution opening, product comparisons and generalization are supported. The assessment cases are original. No login-gated material was consulted. The error register identifies its anticipated misconceptions as from memory. Timing estimates are untested.

**Item-by-item teaching and answer checks**

I compared the student-facing prompts, earlier instruction, spoken directions, retained work, relevant practice rows and supplied pieces with each assessed demand. I found no answer a student could copy to the same question and no key that excludes a correct equivalent response.

| Item | Teaching evidence | Where I checked for the answer |
|---|---|---|
| X131 | `d131.md:37-45` connects the unchanged region, equal splits, multiplier and equation. | The two class rectangles, practice rows, grid and slip. Students must construct the sevenths proof themselves. |
| S1a | `d127.md:37-41`, `d129.md:38-52` teach copy size and comparison using the other factor. | `d132.md:32-52`, practice rows and `copies.md:11`. The four comparisons with 5/9 remain unanswered. |
| S1b1 | `d129.md:40-52,62`, `d130.md:38-44` teach partial, whole and additional copies. | The visible S1a work is the student's own reasoning. The remaining sheet asks for its justification. |
| S1b2 | `d129.md:40-42,58`, `d132.md:44-46` distinguish positive starts from zero. | The doubling example supplies a particular case. The student must formulate the general corrected rule. |
| S1b3 | `d131.md:37-45`, `d132.md:36-38` teach multiplication by one and repartitioning. | The supplied equation is the object to explain. The fifths-to-twentieths explanation is absent from instruction and the sheet. |
| X132(a) | `d129.md:50-52,62` changes the reference factor for the same product. | The scaling sheet, partner prompt and spoken examples. None supplies both comparisons for the exit's product. |
| X132(b) | `d131.md:37-39`, `d132.md:36-38` teach why smaller pieces can preserve area. | The returned grid, practice and scaling sheet use different fractions. |
| C1a1 | `d119.md:39-43`, `d120.md:39-41` teach joining common parts. | `expressions.md:11`, day 133 directions and the returned scaling sheet. |
| C1a2 | `d120.md:49-55` teaches subtraction in equal units. | The same computation sheet and directions. No equivalent expression is supplied. |
| C1b1 | `d119.md:41`, `d120.md:37-41` connect wholes and fraction parts through a sum crossing a whole. | The computation sheet and earlier saved questions. Students supply both renamed quantities and the result. |
| C1b2 | `d122.md:37-55` teaches exchanging a whole and comparing subtraction methods. | The computation sheet, scaling revision and marking directions. Short results appear only after completion. Independent work remains required for credit. |
| X134a | `d119.md:39-43`, `d134.md:42` teach matching units before joining. | Contrast 1, Equal parts application and menu 1 use separate cases. |
| X134b | `d131.md:37-45`, `d132.md:36` teach changing both counts. | Contrast 2, Equal parts application and menu 2. |
| X134c | `d122.md:37-39,53-55`, `d134.md:43` teach the exchanged whole. | Returned C1, contrast 3, Context application and menu 3 use different subtractions. |
| X134d | `d123.md:42`, `d134.md:43` distinguish shares of different wholes. | Contrast 4, Context application and menu 4. The original ribbon lengths require a fresh comparison. |
| X134e | `d120.md:39-41`, `d122.md:37-39`, `d124.md:43` teach estimates, exact results and their comparison. | Contrast 5, Context application and menu 5. |
| X134f | `d125.md:38-42`, `d126.md:34` teach equally spaced eighths and measurement marks. | Contrast 6, practice plot and menu 6. The student constructs the inch scale independently. |
| X134g | `d125.md:50-54`, `d126.md:40` teach totals and redistribution. | Contrast 7 and the two distinct practice and exit plots. Reading the supplied exit marks is part of the skill. |
| X134h | `d127.md:39-41`, `d129.md:40` teach comparison for a fractional copy. | Contrast 8, Scaling application and menu 8. |
| X134i | `d131.md:37-39`, `d132.md:38` teach valid repartitioning and the additive error. | Contrast 9, Scaling application and menu 9. The replacement fraction remains to be produced. |
| X134j | `d129.md:42,58`, `d132.md:46` teach the empty starting quantity. | Contrast 10 and Scaling application use different multipliers. |
| X134k | `d062.md:34,56-58`, `d063.md:55`, `d131.md:51` teach the standard algorithm and tens placement. | Returned M1, contrast 11, Tens application and menu 11. The required product is fresh. |
| X134l | `d121.md:39-41`, `d122.md:53` teach why larger common multiples work. | Contrast 12, Equal parts application, secure counterexample and menu 12. The specified sum remains unsolved. |

The previously collected P1a and P1b draw on `d120.md:37-41`, `d122.md:37-39` and `d123.md:38-56`. P2a draws on `d125.md:38-42`, P2b on line 50, P2c and P2d on lines 50-52, and P2e on line 54 and `d126.md:40`. Day 133 retains those judgments without fresh collection. P0 stays formative. M1 remains separate maintenance evidence.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-5:131": {"courses/math-grade-5/u09-4/d131.md": "0d34248ec78d8524"}, "day:math-grade-5:132": {"courses/math-grade-5/u09-4/d132.md": "7945ef0a195065c4"}, "day:math-grade-5:133": {"courses/math-grade-5/u09-4/d133.md": "e46b2bb01d000df5"}, "day:math-grade-5:134": {"courses/math-grade-5/u09-4/d134.md": "b109864334890d35"}} -->
