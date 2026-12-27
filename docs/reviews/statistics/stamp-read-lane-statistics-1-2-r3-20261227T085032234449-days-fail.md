STATUS: FAIL  
Line: days statistics 5-9

I read `d005.md` through `d009.md` in order, including the teacher, student and At home blocks, their 25 practice items and five exits, supporting records, and the handoffs from day 4 through day 10. All five days have the expected explicit-engine headings and minute totals. Day 7 fails I2 in substance because the teacher completes the same whisker decision used to establish independent readiness. I found no incorrect scored exit key, missing lettered repair slot or other day-level FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d007.md:40–46` | FIRM | engine | `ENGINES.md:53,57–63` requires a check of every student's attempt before release. The teacher draws and modifies the box for `s01-P7-2`, including stopping at the eligible observations and marking the outlier. The subsequent board check asks for the high tip of that same item. Its answer, 22, has already been drawn. The numbered model is not covered until line 50. Students can reproduce the teacher's decision without deciding which observation qualifies. | During Teach, model the unmodified box, both fences and the low whisker. Leave the high whisker and high flag unfinished. Before moving the maximum, have everyone independently mark the high tip and flag for `s01-P7-2`. Scan all thirty boards, trace back from 24 if many miss, then complete the model and move the maximum. Keep the existing six-minute Teach and nine-minute Together blocks. |
| `d005.md:36–40` | SOFT | ladder | The tile retrieval and its retry precede the explicit left-closed bin convention. The first list contains both 6 and 10 on boundaries, and the retry contains 6. Students who use another consistent endpoint convention can miss the intended counts before hearing the convention. | State the convention during the three-minute repair, before the retry. Trace 6 to the interval beginning at 6 and 10 to the interval beginning at 10. Keep the first attempt unscored. |
| `d005.md:44–46` | SOFT | engine | Both parks in the board question are at 25. With the supplied ten-unit intervals, neither lies on a boundary. The prescribed response to double counting therefore checks a different difficulty from the one the example most directly exposes. | Check that both copies contribute to the twenties bin. If many count only one, match each dot to a separate leaf and tally. Retain the boundary reminder from the opening. |
| `d006.md:44–50` | SOFT | one-adult | The five-minute task for students outside the repair group is to verify `s01-P6-3`, whose four squares they have just completed together. The two middle squares are zero. This is thin coverage for a five-minute independent interval. | Have those students independently verify the result a second way using the raw-square identity already taught, compare the two calculations and explain why the answer returns to meters. Keep the five-minute bin repair and the subsequent eight plus three minutes. |
| `d006.md:20,30`, `d009.md:20,30` | SOFT | other | The print directions retain a room reference or master, while `materials.csv:20,24` schedules the root strip and folded feedback per student. The display supplies a workable alternative, but the distribution instructions disagree. | State that students retain their own reference strips, with one enlarged teacher copy for modeling. For the feedback master, expose only the current row. |
| `d008.md:46` | SOFT | content | The initial direction says to check row B's median and IQR before the later instruction to repair the row. The erroneous and corrected lists have the same median of 14, but their IQRs are 33.5 and 25. The first instruction leaves the intended list unclear. | Say “For the first five minutes use the source column of row B to find its median and IQR. Then locate the error in the typed column and verify the corrected summary.” |
| `d009.md:40–48`, `items.csv:96` | SOFT | content | The teacher calls for comparison of medians and tails as well as middle spans and flags. The printed `s01-P9-4` asks only for middle spans, flags and divisors. The spoken instruction and fresh exit preserve the goal, but the independent page does not carry the full comparison. | Add the median and shape comparison to `s01-P9-4` and its answer as specified below. Keep the calculation and comparison in the existing seven-minute interval. |

Counts: 1 FIRM, 6 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 5 | 0 | 2 |
| 6 | 0 | 2 |
| 7 | 1 | 0 |
| 8 | 0 | 1 |
| 9 | 0 | 1 |

The shared reference-distribution finding is counted once on day 6. The day 8 repeated-observation contingency is counted only in the section report.

Data fixes for the lead:

- No CSV change is needed for the FIRM. The existing `s01-P7-2` numbers and answer work when the teacher leaves the high endpoint for students to decide.
- For the SOFT on `items.csv:96`, keep `item_id=s01-P9-4`. Replace `stem` with “Compare the seasonal shapes and medians in degrees. Use the quartiles to compare middle spans and check for flags. Name each population divisor.” Replace `answer` and `steps` with “Winter's median is 49°F and summer's is 82°F. Winter has a wider middle span, 12°F against 9°F. Winter extends farther on both sides of its median. Winter fences are 25 and 73°F, summer fences 64.5 and 100.5°F. Neither has flags. Divisors are 90 and 92. Accept other supported shape comparisons.” Update the meeting sample to match, retain the existing wrong-divisor sample, and raise the item and day versions if adopted.

For the layer above: none.

Checked / not checked:

- **Mechanical checks.** `dayshape.py shape --course statistics` confirms the explicit engine and 13-minute solo floor. Both verbose day-shape reports returned zero off-engine days or plans. The aggregate earlier-unit practice note is informational in unit 1.
- **Sandbox limitation.** The full `lesson.py check` stopped because no writable temporary directory was available. The non-rendering full retry had not finished at reporting time. `frame.py check statistics` passed, and the scoped non-rendering `lesson_course.py statistics 5 9` returned zero failures across all five days and ten pieces. The five notes concern `kit: 21`. Printed pagination and half-slip fit remain unverified.
- **Timing.** The following totals include the stated opening returns and final collection. The short path drops only Partners. All home paths total 35 minutes.

| Day | Full classroom minutes | Short path | Solo minutes | Guided board evidence |
|---|---|---|---:|---|
| 5 | 8 + 6 + 10 + 16 + 5 + 5 = 50 | 45 | 16 | `d005.md:46`, both park readings |
| 6 | 8 + 6 + 10 + 16 + 5 + 5 = 50 | 45 | 16 | `d006.md:46`, population divisor |
| 7 | 6 + 6 + 9 + 15 + 5 + 9 = 50 | 45 | 15 | `d007.md:46`, same modeled answer, FIRM above |
| 8 | 6 + 14 + 16 + 5 + 9 = 50 | 45 | 16 | `d008.md:42`, corrected count |
| 9 | 6 + 15 + 15 + 5 + 9 = 50 | 45 | 15 | `d009.md:42`, common axis step |

- **One adult.** Fifteen simultaneous pairs use 2 × 1 minute for speaking and 3 minutes for individual revision. Days 5 and 9 split four minutes of paired inspection into two turns of two minutes. The individual board checks are visual scans. At one second per board, 30 × 1 = 30 seconds for a single feature. The day 5 one-minute check is tight but possible. Day 6 splits independent work 5 + 8 + 3, day 8 splits it 5 + 8 + 3, and day 9 splits it 3 + 7 + 5 with the five-minute teacher group inside the seven-minute task. The stated marking estimate is 30 × 20 seconds = 600 seconds, or ten minutes. These are feasibility estimates, not observed classroom times.
- **Handbacks.** Verified day 4 C into day 5 solo work, day 5 D into day 6 solo work, day 6 F into day 7 Warm-up, day 7 E and G into distinct day 8 Warm-up and solo slots, day 8 E and F into distinct day 9 Warm-up and solo slots, and day 9 G into `d010.md:36`. All eight routes agree with `handbacks.csv:10–17`. The 45-minute paths retain them.
- **Reading load.** Used `lesson.words()` on the student frames, stems, slips and relevant pieces. On days 5–8, conservative counts including the listed reference sheets are 210, 300, 302 and 279 words respectively. Day 9 requires distinguishing the current feedback row, recalled records, numerical plots and teacher-read exclusions from independent reading. The assigned work fits the course's 450-word ceiling. The section's tighter 320-word target depends on using the references selectively as directed.
- **Safety and access.** Seated issue, dry hands, clear cords, private returns, paper alternatives and public passing are present. The state comparison uses published aggregates and exclusions. No student is asked for personal commuting, household or money information.

**Scored questions, teaching and answer exposure**

| Exit | Where the required work is taught | Where I looked for the same answer and what I found |
|---|---|---|
| `s01-X5` | `d005.md:36,40,44–52,84` covers stacked dots, ordered leaves, keys, intervals, shape, middle, range and unusual observations. | Checked tile retrievals, the park record, class examples, student practice and `strip.md:14–32`. The strip grid is blank. Its five readings and two empty interior bins are a fresh case. |
| `s01-X6` | `d006.md:36,40,44–50,82` teaches the mean, ordered halves, IQR, squared distances, population divisor, square root, calculator frequencies and interpretation. | Checked the spool and length examples, `station.md`, `roots.md` and `pins.md:12–33`. The pin grid supplies inputs and totals, with no completed summaries. The station feedback concerns another dataset. Both pin rows recompute correctly. |
| `s01-X7` | `d007.md:40,44,50` teaches the modified box, fences, observed tips, retained flags and resistant choices. Day 6 supplies the quartiles and IQR. | Checked the modeled box, selected station readings, moving-maximum practice and equality question. The winding-time case is new. Its fences are 31 and 39, with the eligible high tip at 36 and flag at 70. The guided-check FIRM does not invalidate this exit's key. |
| `s01-X8` | `d006.md:40–50`, `d007.md:40–50` and `d008.md:40–46` teach and rehearse the summaries, entry audit, population output, fences and whisker endpoints. | Checked the saved model, park plots, `audit.md:12–26`, root strip and all practice prompts. The stamp depths are new. Their mean is 49.125, population deviation approximately 14.59, and low flag 11. No answer to the stamp case is supplied. |
| `s01-X9` | `d005.md:44,84`, `d006.md:40–50`, `d007.md:40–44` and `d009.md:40–52` supply shape, resistant center, middle spread, flags and common-scale comparison. | Checked the seasonal dots and folded summaries, state card, feedback row, practice prompts and `varnish.md:15–23`. The varnish plots give observations only. The medians are 44 and 48 minutes, both IQRs are 2 minutes and only 68 is flagged. No completed comparison is visible. |

- The folded summaries serve unscored practice and feedback. None contains the answer to its day's scored exit. The day 7 finding concerns the required pre-release check itself.
- The public-data verification and remaining source limits are recorded in the section report. No external factual finding rests on memory. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:statistics:5": {"courses/statistics/u01-2/d005.md": "3747957afd4095f9"}, "day:statistics:6": {"courses/statistics/u01-2/d006.md": "734992e6744dc394"}, "day:statistics:7": {"courses/statistics/u01-2/d007.md": "6cd90faae74e9dee"}, "day:statistics:8": {"courses/statistics/u01-2/d008.md": "f364d2fd69380180"}, "day:statistics:9": {"courses/statistics/u01-2/d009.md": "3b8c05790a530900"}} -->
