STATUS: FAIL
Line: days math-grade-6 112-114

## Reader: clock (its own verdict: fail)

I read all three days in order, the seven section pieces, the section and unit plans, and the relevant course rules and data. I walked the full, shortened, home and no-copy paths for one adult, including the repair branches. Two recurring timing faults prevent a pass. The response routines omit time for students to produce their codes, and the independent repair routes leave some students without enough work while the teacher meets a group.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d112.md:35,49; d113.md:35,49; d114.md:35,47 | FIRM | timing | The codes are revealed **after** calculation. Warm-up already spends 15 + 15 + 90 + 75 + 90 + 15 = 300 seconds. Even five seconds per reveal, selection, writing and raising brings it to 310. Together spends 60 + 90 + 60 + 30 + 30 + 30 = 300 seconds before that same action, bringing it to 305. Both scans require the full 30 × 3 = 90 seconds. The second Together scan correctly allows 10 × 3 = 30. The 43- and 45-minute paths retain these overruns. | In Warm-up allow 10 seconds to open and mark, 15 to calculate, 5 to show and 90 to scan. Then allow 70 to calculate, 5 to show, 90 to scan and 15 to confirm. In Together allow 60 to work, 10 to reveal and show, 90 to scan, 50 to model or cue, then 30 each to revise, recheck and confirm. Both totals are 300 seconds. |
| d112.md:53,122; d113.md:53; d114.md:51 | FIRM | one-adult | The teacher is occupied for 300 seconds. Independently flagged students have a cue, a contrast and one correction. A student fixing a sign, variable heading or axis label can spend 30 seconds reading, 45 comparing, 45 correcting and 30 checking, leaving 300 − 150 = **150 seconds without assigned work**. Day 112 expressly excludes these students from P112-10. Day 113's secure students can trace the two marked points and check two divisions in 2 × (30 + 30) = 120 seconds, leaving 180 seconds. This breaks kit lessons 25 and 59 on every classroom length. | Give independent repair students a continuation immediately after correcting their slip. On day 112 allow them to begin P112-10 and complete as many new pairs as time permits. On day 113 have early finishers redraw both points on changed scales, label them and verify both readings. On day 114 have them make backward tables to zero for both lower records and check each start by substitution. Put these directions on the displayed student page and give the teacher group the same continuation whenever released early. |
| d112.md:63; d113.md:63; d114.md:61 | SOFT | timing | The exit scan allows two seconds per student. The brief's glance allowance is 30 × 3 = 90 seconds, compared with the stated 60. This can fit during independent writing. Collection still allows only 30 ÷ 30 = 1 second per student if the teacher collects individually, especially tight for the two-piece exits. | Allow 90 seconds for the overlapping attempt scan. Have students keep each numbered pair together and pass work forward face down in six simultaneous rows of five. Allow 15 seconds for passing and 15 for the teacher to gather six stacks. |
| d113.md:18-19,67; d114.md:18-19,65 | SOFT | other | The no-copy route calls for grid paper with blank exit axes on the reverse. The supplies cells in days.csv identify grid paper, and both grid masters exist. The teacher materials and materials.csv list the printed pieces and generic paper without specifying the substitute stock or how the reverse is prepared. | Specify one double-sided sheet of grid paper per student on the no-copy route. Use the existing grid masters to show the required blank axes. Have students draw those axes on the reverse during preparation for the graph work, before the exit, without supplying scales or labels. Reveal the exit prompt on the board for numbered half sheets. |

**Counts: 2 FIRM, 2 SOFT**, counting each recurring pattern once.

- Day 112: 2 FIRM, 1 SOFT.
- Day 113: 2 FIRM, 2 SOFT.
- Day 114: 2 FIRM, 2 SOFT.

**Data fixes for the lead:** In `materials.csv:199`, retain the Unit 6 paper row and append to its note, “On days 113 and 114 without copies, supply one double-sided sheet of grid paper per student for practice and the blank exit axes.” No change to the scheduled part totals or handback rows.

**For the layer above:** `s06.md:265` specifies 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes. Replace the unit's home allocation with five opening, ten model, five guided, fifteen independent and five exit minutes, matching all three 40-minute home pages. In `opener.md:12`, change the two-second scan to three seconds per mark to match `u06-5.md:126`.

**Checked / not checked:**

- Checked the 50-minute classroom path, the 43-minute path without Partners, the 45-minute path with two additional explanation minutes, and the 40-minute home path. The course meets five times weekly. No once-a-week path is specified.
- Checked prefilled returns, widespread opening repairs, smaller groups, independent corrections, concurrent partner turns, exit collection, unfinished work and marking allocations. The marking budgets give 30 seconds per day 112 slip and 40 seconds per set on days 113 and 114.
- Checked the physical pieces, numbered slips, private record, materials rows and classroom safety. No unsafe action found.
- Ran `dayshape.py shape --course math-grade-6`. The mechanical reports, question and key review, and cross-page promise review were outside this reader's assignment.
- Timing estimates are desk estimates using the brief's allowances, untested in a classroom. No outside sources or memory-based curriculum claims were needed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all three days, the seven section pieces, the section and unit plans, the relevant course rules and data rows. I solved all 27 practice items and three exits, including the home versions, and checked the drawings against their keys. Two practice questions expose answers before students respond. All three exits use fresh cases and have mathematically correct answers. Days 112 and 113 need fixes before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d112.md:45,49,77-78`, `items.csv:1190` | FIRM | content | The last question in `s06-P112-6` asks which letter represents the chosen quantity. Immediately beforehand, the teacher labels independent hours `h` and dependent dollars `p`. Students also label their own Rate table at `rate.md:23`. The home prompt confirms hours. A student can copy `h` without deciding whether a missing input changes its role. The two numerical blanks are fresh. This breaks lessons.txt 29 and the same-question rule in AGENTS.md:114-117. | Keep the numerical blanks. Replace the final question with “On another copy, let a stand for dollars and b for hours. Which letter represents the input when the dollars are given?” Key `b`. Change the response codes to A `(40,7,a)` and B `(40,7,b)`. Confirm `b` and connect it back to `h` after attempts. |
| `cart.md:16,18`, `d113.md:53-55,67,79`, `items.csv:1199-1200` | FIRM | content | `s06-P113-7` asks students to read the marked pairs. Both answers, `(8,40)` and `(6,42)`, are printed directly above the plots and have just been sorted by rule in `s06-P113-6`. A student can take the eight-second row from the five-meter group and the six-second row from the seven-meter group without reading either vertical coordinate. The section plan at `u06-5.md:91` explicitly requires recovery of **unprinted coordinates** from tick marks. The same exposure occurs at home. | Give the sorting task four different rows, `(7,35)`, `(7,49)`, `(9,45)` and `(9,63)`. Keep the existing equations, plotted points, scales and graph-reading question. Update the sorting key and section plan together. |
| `items.csv:1223`, `d112.md:53,122` | SOFT | key | `s06-P112-10` asks students to check the multiplier using two rows. Its required steps specify two **new** rows. The preceding sentence suggests those rows, but the qualification is absent from the actual instruction. | End the stem with “Check the multiplier using two of your new rows.” |

**Counts: 2 FIRM, 1 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 112 | 1 | 1 |
| 113 | 1 | 0 |
| 114 | 0 | 0 |

**Data fixes for the lead:**

- `items.csv`, `s06-P112-6`. Replace the final sentence as specified above. Update `answer`, `steps` and the meeting sample to give 40 dollars, seven hours and `b` because hours remain the chosen quantity. Keep the numerical computation and values. Raise version 2 to 3.
- `items.csv`, `s06-P112-10`. Apply the stem clarification above. Raise version 1 to 2.
- `items.csv`, `s06-P113-6`. Update `answer`, `steps` and the meeting sample to assign `(7,35)` and `(9,45)` to `d = 5t`, and `(7,49)` and `(9,63)` to `d = 7t`. Set `compute` to `5*7|5*9|7*7|7*9` and `value` to `35|45|49|63`. Change the nonmeeting sample to “Both rows with input seven go together.” Set version to 2.
- `wrongs.csv`, `s06-P113-6`. Change `shown` to “Both rows with input seven go together.” Retain error `x` and the existing explanation.

**For the layer above:** `docs/courses/math-grade-6/u06-5.md:91` names the four sorting rows that include both supposedly unprinted graph answers. Replace only those sorting rows with the four proposed above. Keep the plotted coordinates and graph-reading requirement. The two instructions otherwise conflict on the shared sheet.

**Checked / not checked:**

- Checked every practice and exit stem, answer, required step, sample, wrong answer and applicable home prompt, including the alternative observation and repair paths.
- Traced the exit teaching to `d112.md:41-55`, `d113.md:41-55` and `d114.md:41-53`. Checked earlier ratio, plotting, percent, algorithm and exponent instruction.
- Read all SVG code. The marked points and scales agree with the keys. Grid 113 has 32 vertical intervals and Grid 114 has 20. Both accommodate the required points without revealing them.
- Verified source rows 112A, 113A and 114A against [Lesson 16](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [Lesson 17](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [Lesson 18](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html). The linear substitution for Lesson 18 is explicitly recorded in `source-map.csv:104`. The numerical stories are invented. The error predictions are marked from memory in `errors.csv`.
- The optional science observation depends on an actual classroom record, which was unavailable. The supplied fallback is correct.
- Mechanical checks, timing and handoffs were left to the assigned readers. No unsafe question found. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 112 to 114 in full against the section plan, all seven pieces, the unit plan, the relevant course rules and ledger rows, and the handoffs from day 111 through day 117. The exit questions, paper returns and principal repair routes are present. One incorrect mapping of practice questions to standard parts reaches the teacher's materials. The days need that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-6/items.csv:1185-1187,1223` | FIRM | content | Four day 112 questions carry the wrong standard part. P112-2 asks for decimal division but names addition, according to `parts.csv:30-33`. P112-1 asks for a missing ratio entry, and P112-3 and P112-10 ask for plotted pairs, but all three name table construction under `parts.csv:10-12`. This contradicts the work specified in `u06-5.md:66,68,128`. The incorrect parts feed the teacher header and answer key through `scripts/lesson.py:2641-2642,2712`. | Correct the four `part` cells listed below. Preserve the questions, answers and item IDs. |
| `courses/math-grade-6/u06-5/d114.md:92` | SOFT | handoff | The outgoing page and `handbacks.csv:128` assign separate comparison revision minutes to R, P and Q. The receiving `u06-6/d117.md:54` explicitly names only the one-minute graph correction. The written assignments on the returned slip and the eight comparison minutes still provide a route for P and Q, but the receiving teacher page could be clearer. | On day 117, direct students to read the back of the returned ticket and use comparison minute 1 for R, minute 2 for P and minute 3 for Q when flagged. Keep the eight-minute total. |

**Counts:** 1 FIRM, 1 SOFT.

- Day 112: 1 FIRM, 0 SOFT.
- Day 113: 0 FIRM, 0 SOFT.
- Day 114: 0 FIRM, 1 SOFT.

**Data fixes for the lead:** In `data/plans/math-grade-6/items.csv`, change only these `part` cells.

| item_id | Current | Correct |
|---|---|---|
| `s06-P112-1` | a | b |
| `s06-P112-2` | a | d |
| `s06-P112-3` | a | c |
| `s06-P112-10` | a | c |

**For the layer above:** `docs/courses/math-grade-6/s06.md:265` prescribes 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257` require 30 to 40 minutes on teaching days. Replace the unit's home allocation with five minutes Warm-up, ten Teach, five Together, fifteen On your own and five Exit ticket, totaling 40 minutes. All three day pages already follow that allocation.

**Checked / not checked:**

- Traced the planned parts, retrieval, questions, routines, sentence frame, contrasts, materials, extensions, first cuts and exit goals. All 30 day-item IDs are present. The three exit stems match the section plan.
- Traced E111 through E114, including the original grids, marking arrangements, V/P/Q/R repairs, priority retries and persistent-error records. Day 119 is unwritten, so its receipt of outstanding needs remains unverified.
- Checked home, alternative-room, shorter-period and later-science-calendar instructions against the named pieces and exits.
- Both verbose `dayshape.py` reports passed. The full `lesson.py check` stopped because the sandbox had no writable temporary directory. The filtered course checker with printing disabled returned zero failures for all three days and seven pieces. `frame.py check math-grade-6` returned zero failures.
- Printed dimensions were not checked. Independent timing and question-quality judgments were outside this reader's assignment. No outside-source verification was required for these handoffs. No findings rest on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:112": {"courses/math-grade-6/u06-5/d112.md": "735022f50b458595"}, "day:math-grade-6:113": {"courses/math-grade-6/u06-5/d113.md": "69af5025229caf3e"}, "day:math-grade-6:114": {"courses/math-grade-6/u06-5/d114.md": "0691e42179de96cb"}} -->
