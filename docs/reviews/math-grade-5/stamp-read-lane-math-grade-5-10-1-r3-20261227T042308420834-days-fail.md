STATUS: FAIL  
Line: days math-grade-5 135-137

I read days 135, 136 and 137 in full and in order, including their student and home versions, all 23 practice items and three exits, the incoming day 134 handoff and the receiving day 138 provisions. The full-length lessons meet the four engine invariants in substance. The scored questions have teaching support and fresh cases. One shared FIRM remains in the shortened schedules, counted once at its first occurrence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d135.md:85`, `d136.md:89`, `d137.md:83` | FIRM | timing | `scope-and-sequence.md:164` reserves 5 minutes for retrieval, 10 for first teaching and a model-to-symbol example, 15 for independent work, 10 for synthesis and 5 for the exit. `source-map.csv:119-121` expressly retains synthesis on each original day. Day 135 allocates 10 + 5 + 5 + 20 + 5 = 45. Day 136 allocates 5 + 5 + 5 + 25 + 5 = 45. Day 137 allocates 7 + 5 + 4 + 23 + 6 = 45. Each cuts Teach to five minutes and drops Partners without specifying a replacement synthesis. Even crediting every Together minute to synthesis leaves only 5, 5 and 4 minutes respectively. The remaining minutes are already assigned to retrieval, independent work, repairs or exits. | Rewrite all three shortened paths against the protected 5 + 10 + 15 + 10 + 5 allocation. Identify which repeated cases are omitted or moved, retain the checked model and every-student retry, and give an explicit synthesis task for each day. Use the shared-zero construction on 135, distance labels on 136 and comparison of unit widths on 137. Preserve the scheduled multiplication and repair obligations. Where those obligations prevent the prescribed allocation, obtain a specific upstream short-path exception instead of silently cutting first teaching or synthesis. |
| `d135.md:14-17,49` | SOFT | handoff | The owed day 134 question and its plot are named in the lesson and dependencies, but the materials and print lines do not tell the teacher to retain a clean copy of One question. Yesterday's copies were collected. The linked master makes recovery possible. | Add “Keep a clean copy of One question, including its plot, for each student owing day 134's exit.” Keep the matching teacher key private. |
| `d137.md:65` | SOFT | content | On the no-copy path, “Number both axes by ones every two spaces” immediately follows the directions for reading the practice grids. Those grids actually use four spaces per unit. The exit grid is the intended two-space grid. | Write “On the loose exit grid only, number both axes by ones every two spaces. Keep four spaces per unit on the two practice grids.” |

Counts: 1 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 135 | 1 | 1 |
| 136 | 0 | 0 |
| 137 | 0 | 1 |

The shared shortened-path finding affects all three days and is counted on day 135 only.

Data fixes for the lead: Add day 135 to `materials.csv:422`, `One question`, in `used_days`, making the cell `134 135`. Retain its existing master and private assignment directions. The C1(b) discrepancy is recorded in the section report.

For the layer above: Reconcile the 45-minute rule with the protected repair work, particularly on day 136. On the path requiring both repairs, the two five-minute contrasts plus fifteen actual solo minutes consume 25 minutes. Adding five minutes of multiplication, ten of first teaching, ten of synthesis and five for the exit gives 55 minutes. If the lead intends a different allocation for such days, specify it in the shorter-path rule and the corresponding source-map rows, including which activities may serve synthesis and which may move. Preserve independent evidence, multiplication feedback and both repairs.

Checked / not checked:

- **Day 135, engine and timing.** Retrieval at line 31 includes grade 4 lines and the decimal midpoint. Lines 43-45 require every sheet and a retry after refitting the edges. Lines 49-51 leave 5 + 10 = 15 independent minutes after the five-minute repair. Lines 61 and 93 collect every exit and route B, C and A to day 136. Full day: 10 + 10 + 8 + 20 + 7 + 5 = 60.
- **Day 136, engine and timing.** Line 31 retrieves multiplication with feedback. Lines 43-45 check both boundary stops and repeat the zero move. Lines 49-55 preserve 5 + 10 = 15 independent minutes even for students requiring both five-minute repairs. Lines 65 and 97 collect the individual route and send reversed readings to day 137. Full day: 5 + 10 + 8 + 25 + 7 + 5 = 60.
- **Day 137, engine and timing.** Line 31 retrieves a quotient and earlier coordinates. Lines 39-41 scan each response and repeat the bracketed unit. Lines 45-49 leave 5 + 13 = 18 independent minutes after repair. Lines 59 and 91 collect both boundary readings and route A, D and E to day 138. Full day: 7 + 10 + 8 + 23 + 6 + 6 = 60.
- **One adult and handoffs.** The fifteen pairs operate simultaneously. Two one-minute turns leave five, five and four minutes respectively for drawing or comparison. Each full-class exit reserves 30 seconds for distribution and 30 for collection, leaving four, four and five minutes for directions and responses. Marking is 30 × 16 seconds = 480 seconds, or eight minutes per day. Confirmed the day 134 return at `d134.md:107`, the intervening repair routes and the day 138 receipt and boundary work at `d138.md:25,31,47`.
- **Reading load.** Using `lesson.words()`, the student pages contain 173, 113 and 121 words. Adding the current exit, relevant student pieces and longest assigned previous exit gives conservative totals of 228, 165 and 194 words respectively. Day 134's menu requires only the assigned question. All three remain below 350. Each home schedule totals 35 minutes.
- **Mechanical checks.** Both requested day-shape reports completed without a finding for these days. The frame check returned zero failures. The full lesson check stopped for lack of a writable temporary directory. Direct `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks returned no failures. Printed page and slip fit remain unverified.

**Scored questions and answer exposure**

| Question | Where taught | Where checked for the answer | Result |
|---|---|---|---|
| `s10-X135` | `d135.md:35-39` establishes perpendicular axes, shared zero, equal steps and ordered readings. Lines 45 and 49-51 require missing labels, independent construction and plotting. | Hook, worked rectangle, guided blanks, notebook corners, partner directions, student page, family note, Practice squares and T dots. | The supplied dot does not supply the axes. No earlier task gives the construction around T. Correct origin is nine spaces left and three below T. |
| `s10-X136` | `d135.md:39` introduces coordinate order. `d136.md:37-39,45,51-55` teaches reversed routes, zero travel and the meaning of both projections. | Multiplication feedback, returned grid, finger walks, spoken pairs, written guides, partner work, student page and exit stem. | The faulty route is the problem to correct. The taught routes use other pairs. The student must explain six right along x and eleven up along y. |
| `s10-X137(a)`, R | `d136.md:45` establishes zero travel. `d137.md:35,41,45-49` teaches fractional scales, axis points and reading plotted positions. | Returned route, the two model scales, guided boundary dot, independent plots, Two readings, partner comparison and R and S grid. | R is at (5½,0). Reading the supplied graph is the assessed skill. No ordered pair for R is supplied. |
| `s10-X137(a)`, S | `d137.md:35,45-49` teaches fractional coordinates and reading two independent grids. | Both model grids, practice plots, student page, Two readings and the exit grid. | S is at (5½,2½). Neither practice reading gives that pair. |
| `s10-X137(b)` | `d136.md:39,45,53-55` teaches the fixed horizontal reading, boundary stops and guides to both axes. `d137.md:41,45-47` applies zero travel and fractional plotting. | Earlier projections, boundary examples, independent plots, partner comparison and the labeled R and S grid. | The required point is (0,2½). It is absent from the supplied grid. Students must preserve S's height and mark the vertical axis themselves. |

The public source checks are listed in the section report. No safety or compelled-disclosure issue surfaced. The timing judgments are calculations from the written directions, without a classroom trial. No separate blind key read or rendered-art review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:135": {"courses/math-grade-5/u10-1/d135.md": "2f6c21cffd4dd847"}, "day:math-grade-5:136": {"courses/math-grade-5/u10-1/d136.md": "b4a0954f1d5bc6fe"}, "day:math-grade-5:137": {"courses/math-grade-5/u10-1/d137.md": "1f2d701959af0125"}} -->
