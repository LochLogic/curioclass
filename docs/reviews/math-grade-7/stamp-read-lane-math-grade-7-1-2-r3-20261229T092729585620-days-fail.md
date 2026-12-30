STATUS: FAIL  
Line: days math-grade-7 4-6

I read days 4 through 6 in order, the complete section and unit plans, all four section pieces, the relevant course rules and CSV records, and the adjoining handoffs. The mathematical sequence is sound, and all three exits use fresh cases with correct answers. Two FIRM findings prevent readiness for the final read. The shortened lessons count existing retrieval and correction work as new main-task minutes, and day 7 does not consistently deliver the whole-class repair promised by day 6.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d004.md:35-39,87`, `d005.md:35-39,91`, `d006.md:35-39,85` | FIRM | timing | `scope-and-sequence.md:148` requires 3 minutes of retrieval, 32 of main work, 5 of synthesis and 5 of exit on the 45-minute path. All three pages relabel opening minutes 4 and 5 as main work without changing their instructions. The retrieval scan costs 30 × 4 seconds = 120 seconds, occupying minutes 3 and 4. Minute 5 corrects yesterday's ticket. Actual main work is 12 + 18 = 30 minutes. The two missing minutes cannot also hold the specified opening work. | Write a separate short opening. Use minute 1 for folders and the repair model, minute 2 for retrieval, and minute 3 for a single-focus scan at 30 × 2 seconds while students check their returned work. Start the new task in minute 4, carrying the repair into its first two minutes through the day's arrows, tiles or labeled plan. Allocate 14 Together, 18 alone, 5 synthesis and 5 exit. Preserve the minute-six retry and every guided check. Count this shared defect once. |
| `d006.md:93` → `u01-3/d007.md:35-39` | FIRM | handoff | Day 6 promises the most common repair when nearly and not yet **together** exceed a third. Section plan `u01-2.md:51` requires the same response. Day 7 instead requires more than a third to miss **one feature**. With 30 students, six E misses, four C misses and two H misses on separate papers give 12 misses overall, but no feature exceeds 10. The promised whole-class repair disappears. | Preserve day 6's rule. On the receiving page replace the condition with “If nearly and not yet together exceed a third of the class, model the most common day 6 repair for everyone during this review. Otherwise students follow their own cues.” Keep the existing heading and square repairs. The edit belongs on day 7. |
| `d004.md:45-47,59-61` | SOFT | content | The guided reviews establish the examples beginning at 10, but the partner check lacks a named moment to confirm the reverse entries beginning from a copy of 16. Students can check by division, so the task remains runnable. | During each existing 20-second review, after students commit, confirm the original lengths of 8, 32 and 16 cm respectively. Keep this confirmation on the short path. |
| `d005.md:53` | SOFT | content | “Verify each pair multiplies to one” follows the length pairs 2 to 4 and 4 to 8. The intended pair is the two arrow factors. The preceding instruction makes that interpretation available, but the wording invites multiplication of the lengths. | Replace the sentence with “Check that the two arrow factors multiply to one.” |

**Counts: 2 FIRM, 2 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 4 | 1 | 1 |
| 5 | 0 | 1 |
| 6 | 1 | 0 |

The shared short-path finding is counted at day 4 and applies to all three days. The day 6 finding concerns its outgoing handoff.

**Data fixes for the lead:** none.

**For the layer above:**

- `docs/courses/math-grade-7/u01-2.md:84` should say `new_print: 2`. Day 4 uses one backed student sheet and one exit slip. Its header correctly counts two under kit 21's paper rule.
- `docs/courses/math-grade-7/u01-2.md:41` should reproduce the current `items.csv` stem for `s01-X6`, including the request to explain how the scale affects area. The unit plan at `s01.md:166` requires that explanation. The day and item already preserve it.

**Checked / not checked:**

- Both requested verbose `dayshape.py` reports found zero engine faults. The earlier-unit practice notice is informational in this first unit.
- The filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. `frame.py check math-grade-7` returned zero failures. The scoped nonprinting `lesson_course.py math-grade-7 4 6` check returned zero failures across all three days and four pieces. Its three notes concern the kit number 21.
- All three full days follow the explicit engine in substance. Each has visible retrieval, a boards check with a teacher response, 20 minutes allocated to individual work with a group chosen from yesterday's evidence, and an individual exit. The normal sequence totals 5 + 15 + 20 + 5 + 5 = 50 minutes.
- Day 4's guided block fits exactly with 120 seconds for the first attempt, 3 × (120 + 30 + 20 + 50) seconds for scans, changes, reviews and rechecks, and 120 seconds for the exchange. Days 5 and 6 each allocate 300 + 150 + 180 + 90 + 180 = 900 seconds. Retry checks fit within three minutes at 30 × 5 = 150 seconds. Marking is 30 × 20 seconds = 10 minutes.
- The home paths total 35, 37 and 40 minutes. Conservative reading counts using `lesson.words()`, including backing sheets, current exits and returned prompts, were 355, 248 and 304 words respectively, below 400.
- Checked the fraction-strip partitions, tile-grid dimensions, hall outline, calibration bar, notch and divider placement from their source geometry. No content error found. Checked materials, seated tool use, tile storage, privacy and public-space contexts. Physical print fit and classroom execution were not tested.

**Question-by-question evidence:**

| Question | Where taught | Answer and exposure check |
|---|---|---|
| `s01-X4` | `d002.md:38,44,60-62` establishes multiplication and reciprocal arrows. `d004.md:39,43-55` retrieves fraction division and practices both directions. | \(7/5\) cm, reverse \(4/7\), recovering \(4/5\) cm. Checked the earlier practice, distance tests, fraction strips, student page, spoken examples and retries. No matching worked round trip. |
| `s01-X5` | `d005.md:43-49,53-59` connects array dimensions to products and explicitly reasons backward through a reduction. | A 2 by 3 tiled rectangle, \(2\times3=6\) square units. Rotation is accepted. Checked both enlargement examples, the blank grid, the student table and the previous ticket. No reduced exit array or answer is supplied. |
| `s01-X6(a)` | `d002.md:38` retrieves decimal multiplication. `d006.md:43-55` connects drawing lengths to actual lengths using the same rate. | 32 m and 15 m. Checked the hall plan, notch example, table directions, divider and student prompts. The garden dimensions and rate remain fresh. |
| `s01-X6(b)` | `d005.md:49,57-59` establishes the two factors. `d006.md:57-61` applies them to actual floor area and distinguishes linear and square units. | \(32\times15=480\text{ m}^2\), with a factor of 10 on each dimension. Checked the floor subtraction, square-centimeter model, patch question and retry. None supplies the garden answer. |
| Reserved day 11 items `s01-E1`, `s01-E2` | `d006.md:43-57` and `d005.md:43-59` supply the length and area reasoning. | The 6.5 cm trail at 7 m per cm and the 5.5 by 2.5 cm planting bed at 4 m per cm remain off these practice pages. Day 11 itself was outside this read. |

The adaptation credits and stated mathematical purposes agree with the opened first-edition preparation narratives for [Lesson 5, The Size of the Scale Factor](https://im.kendallhunt.com/MS/teachers/2/1/5/preparation.html), [Lesson 6, Scaling and Area](https://im.kendallhunt.com/MS/teachers/2/1/6/preparation.html) and [Lesson 7, Scale Drawings](https://im.kendallhunt.com/MS/teachers/2/1/7/preparation.html). The unit register identifies the stretch and unit-label error examples as originating from memory. Their mathematical correctness was checked directly. No finding relies on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-7:4": {"courses/math-grade-7/u01-2/d004.md": "2fc47c09f15dbc99"}, "day:math-grade-7:5": {"courses/math-grade-7/u01-2/d005.md": "6e27be417ee7c680"}, "day:math-grade-7:6": {"courses/math-grade-7/u01-2/d006.md": "d8cd9399e9ef8a03"}} -->
