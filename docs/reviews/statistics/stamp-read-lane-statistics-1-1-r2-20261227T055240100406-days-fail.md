STATUS: FAIL  
Line: days statistics 1-4

I read `d001.md` through `d004.md` in order, including the teacher, student, home and shorter paths, every associated practice and scored row, the pieces students hold, and the receiving lines on day 5. All four full-length schedules total 50 minutes. The regular lessons have visible retrieval, an actionable board check, individual practice and an exit. Four hard faults remain, including one credit problem shared by two days and two omissions on day 3. I found no incorrect scored answer or directly copyable answer to a scored question.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/statistics/u01-1/d001.md:56,75` | FIRM | timing | The shorter path drops five minutes of Teach but retains “At minute 40 open Seed tray.” The course's 45-minute path preserves all ten readiness minutes (`scope-and-sequence.md:128`, `s01.md:44`). The shorter schedule reaches readiness at 4 + 8 + 13 + 7 + 1 + 2 = 35 minutes. Waiting until 40 leaves only 45 − 40 = 5 minutes. The reference to replacing the second state in Together also removes an activity that is actually in the deleted Teach part. | Explicitly open readiness at minute 35 on the shorter path. Give the retained eight minutes of Together a split of two minutes for the reveal and population explanation, two for classification and the model fraction, two for boards and retry, and two for simultaneous pair turns. Keep the 13 solo minutes and all 20 closing minutes. |
| `courses/statistics/u01-1/d001.md:23,87` and `d002.md:21,90` | FIRM | content | Both days claim adaptation from the archived 2020 textbook. `sources.csv:12-16` records bibliographic or reference-only use, says the original archive was refused, and specifies original tasks. `LESSON-DAY.md:298-312` distinguishes a documented adaptation from a source used only to learn. The published attribution claims a use the ledger does not establish. This is one shared fault. | For the original work documented in the ledger, use `credit: ours` and identify the mapped sections under Credit as “Informed by” with the reference titles. If the writers actually adapted the archived edition, retain the adaptation credit only after the lead verifies the edition and records the actual adapted material and rights. |
| `courses/statistics/u01-1/d003.md:36-40` | FIRM | handoff | `s01.md:52` requires a grouping decision for **each** readiness gap. The page gives all students the seed reconstruction and margin work, then provides the threshold branch only for masking beans. `s01-P3-1`, the alternative table, appears only in that masking branch. A student who missed only the table or the marginal or joint share has no corresponding targeted reminder while the other students audit the second table. This loses the specifically assigned readiness grouping, beyond a missing repair for an unlettered daily error. | Use the circled R1–R4 marks to identify the students for each stage. In the first two minutes coach intersection errors while others start the notebook table. In the next three coach omissions of the grand total and incorrect whole-table bases while others verify both notebook margins. In Teach use three minutes for the restricted row and the final two for the fresh tag retry. Apply the more-than-ten branch separately at each stage. |
| `courses/statistics/u01-1/d003.md:52-54,76-78` | FIRM | lost | Dropping Partners deletes the only exchange in which students challenge each other's “among” and “of all.” `s01.md:21` explicitly assigns that inquiry to day 3, and the section repeats it at `u01-1.md:157`. The shorter path gives 5 + 5 + 13 + 17 + 5 = 45 minutes but preserves no time for the assigned exchange. | On the 45-minute path keep 5 Warm-up, 5 Teach, 13 Together, 13 On your own, 4 Partners and 5 Exit ticket. Reduce the solo claim set to two contrasting claims plus the strip correction. Retain the chart repair, calculator check and independent work. Use one minute per partner and two for individual revision. |
| `courses/statistics/u01-1/d001.md:38,42` | SOFT | content | The opening asks the teacher to read the endpoints while the short column is still hidden. Reading all eight intervals would undermine the planned reveal. | Say to read only the four long-trip intervals before the prediction and the short-trip intervals after uncovering them. |
| `courses/statistics/u01-1/d002.md:36` | SOFT | one-adult | While the teacher coaches the tile group, the other students have one short correction, `6/28` to `6/18`, for the entire five-minute slot. They have a named task, but its duration is doubtful for grade 12. | Have the other students verify the tile cue, repair the folder fraction, explain the two possible denominators and sketch the eligible group before showing their work. |
| `courses/statistics/u01-1/d003.md:50` | SOFT | engine | On the whole-class chart-repair branch, 17 − 5 = 12 minutes remain for independent work, or 24% of the full block. That is below the nominal 13-minute floor but within the five-percentage-point tolerance in `ENGINES.md:81`. | Make the first minute of the chart repair an independent correction before teacher modeling. Preserve at least 13 actual individual minutes on the full path. |
| `courses/statistics/u01-1/d004.md:36` | SOFT | one-adult | Finding the denominator in `s01-P4-1` is a single short decision for students already secure on error A. The page does not use the remainder of their five-minute opening as effectively as it could. | Ask secure students to write the two possible book fractions, label their different reference groups and verify their returned reel fraction before showing the denominator. |
| `courses/statistics/u01-1/d004.md:66-69` | SOFT | ladder | The home path skips `s01-P4-3`, the item explicitly asking for both within-state comparisons. The parent is told to add counts before comparing rates. The exit still tests separate and pooled comparisons, but the home rehearsal of the separate comparisons is thin. | Use the first eight minutes to calculate and compare the two rates in each state through `s01-P4-3`. Then predict the swap and use `s01-P4-4` independently. |

Counts: 4 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 2 | 1 |
| 2 | 0 | 1 |
| 3 | 2 | 1 |
| 4 | 0 | 2 |

The shared credit finding is counted once on day 1 and requires changes on both days.

Data fixes for the lead: Change the `Seed tray` note in `materials.csv` as specified in the section report. No numerical key, wrong-answer, goal or handback row needs changing. If original authorship is confirmed, the existing reference-only source rows can stand.

For the layer above: The unit's conditional credit instruction at `s01.md:157-159` can stand for verified adaptations. Reconcile any actual adaptation with `sources.csv:12-16` before publishing the two credits. No change to the statistical goals or assessment design is needed.

Checked / not checked:

- **Mechanical checks.** `dayshape.py shape --course statistics` confirmed the explicit engine, including 13 individual minutes and the Together board check. Both verbose reports returned zero off-engine days and plans. `frame.py check statistics` returned zero failures.
- **Sandbox limit.** The requested filtered `lesson.py check` stopped with `FileNotFoundError` because no writable temporary directory was available. The nonprinting `lesson_course.py statistics 1 4` fallback reported zero failures across four days and six pieces. Its notes about `21` concern the kit number. Printed sides and slip fit remain unverified.
- **Source credits.** The [2020 catalog](https://nru.oer4pacific.org/id/eprint/177/) identifies a CC BY edition. The current reference pages for [1.1](https://openstax.org/books/statistics/pages/1-1-definitions-of-statistics-probability-and-key-terms), [1.2](https://openstax.org/books/statistics/pages/1-2-data-sampling-and-variation-in-data-and-sampling), [1.3](https://openstax.org/books/statistics/pages/1-3-frequency-frequency-tables-and-levels-of-measurement) and [2.1](https://openstax.org/books/statistics/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs) do not establish use of the [archived textbook](https://d3bxy9euw4e147.cloudfront.net/oscms-prodcms/media/documents/Statistics-WEB.pdf). Its recorded access refusal remains a browser check.
- **Reading load.** Using `lesson.words()` on the student text, expanded prompts, supplied tables, exits and relevant returned checks gave conservative totals before aloud exclusions of 300, 191, 423 and 302 words. All meet the 450-word course cap. Day 3's specified aloud reading of the state context, tag retry and exit setting matters for the section's tighter target.
- **Safety and access.** The lessons use state aggregates, keep personal travel and money private, issue supplies seated, provide paper alternatives and allow public passing. The opener and day 1 direct the family note to adult students. No unsafe activity or factual picture discrepancy found.
- **Evidence limits.** Timing judgments are desk estimates for one adult and 30 students. Error-frequency expectations are from memory as recorded in the plan. No live classroom trial or separate blind key read was performed.

**Engine and timing checks**

| Day | Full lesson arithmetic and engine evidence | Hand-off |
|---|---|---|
| 1 | 4 + 5 + 8 + 13 + 20 = 50. The prediction retrieves the relationship between counts and shares. Lines 46–48 check every total and classification before the simultaneous pair turns. The first group's selection comes from those boards. The exit block is 7 + 1 + 2 + 10. | E1 returns on day 2. Readiness returns on day 3. Marking is 30 × (20 + 10) seconds = 15 minutes. |
| 2 | 6 + 6 + 9 + 15 + 5 + 9 = 50. Lines 36 and 44–46 retrieve and check the base. Line 50 names yesterday's group and the others' chart work. Five partner minutes allow two simultaneous one-minute turns and three minutes of revision. | E2 returns on day 3 with its own five-minute slot. |
| 3 | 5 + 5 + 13 + 17 + 5 + 5 = 50. The first ten minutes divide into 2 + 3 + 3 + 2. Lines 44–46 give the board check and remasking response. The grouping and shorter-path findings above remain. | E3 error A goes to day 4 Warm-up and B to day 4 On your own. The slots are distinct. |
| 4 | 6 + 15 + 15 + 5 + 9 = 50. Lines 36 and 40–42 check the restricted base and both pooled numerators. Line 46 supplies the B repair while others annotate weights. | E4 error C is received at `u01-2/d005.md:36,50`, including the five-minute unequal-strip repair. |

For days 2–4, marking is 30 × 20 seconds = 10 minutes each. Regular preparation is 4 + 3 + 2 = 9 minutes. Partner responses run in 15 simultaneous pairs. No part requires the teacher to hear 30 sequential oral responses. The home paths total 37, 35, 35 and 35 minutes.

**Scored questions, teaching and answer exposure**

| Item | Teaching or prerequisite | Where I looked for the answer and what I found |
|---|---|---|
| `s01-X1` | `d001.md:46,52` teaches numeric labels, numerical quantities, frequency, tallying and shares. | Checked the state table, folder tally, teacher model, student prompts and family note. No tile solution is supplied. The keyed counts are 3 and 2 out of 5. |
| `s01-R1` | `s01.md:44-52`, `frame.md:34,75` designate prior two-way-table knowledge for diagnosis. | Checked the folded seed sheet and earlier day 1 work. Counts are supplied, but the completed table and margins are absent. |
| `s01-R2` | The same prior S-ID.B.5 readiness requirement covers joint relative frequency. | Seed context and R1 supply observations for calculation. Neither prints the answer 12/30 as the joint share. |
| `s01-R3` | The same readiness requirement covers marginal relative frequency. | Checked the seed counts and preceding prompts. Students must obtain 18/30. |
| `s01-R4` | The same readiness requirement covers conditional relative frequency. | Checked the seed counts, preceding questions and day 1 fraction model. Students must select the pea denominator and obtain 12/15. |
| `s01-X2` | `d002.md:36,40,44,50` teaches restricted totals, percent conversion, axis scale and common-base bars. | Checked the visit table, worked park fraction, axis repair, folder example and returned tile slip. No matte-cover chart is supplied. Gold is 18/50, giving 36%. |
| `s01-X3` | `d003.md:36,40,44,50,82` teaches intersections, margins, restricted groups and consecutive percent segments. | Checked the returned seed and chart papers, tag grid, state table, worked model and practice. The reel answers remain independent. The three fractions are 6/50, 18/50 and 6/20, with wide segments of 60% and 40%. |
| `s01-X4` | `d003.md:44,50` and `d004.md:40,46,50` teach pooling counts, conditional rates and changed weights. | Checked the state tables, swap prediction, reel repair and partner discussion. No kiln comparison is supplied. Rust leads in both kilns. Pine leads overall 80% to about 44.4%, explained by the hot kiln's unequal contributions. |

The readiness questions intentionally diagnose earlier learning before the day 3 reminder. Their timing before that reminder is appropriate. The reserved day 16 cases were checked against the section's teaching and practice for duplication, without treating day 16 itself as a day under review.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:statistics:1": {"courses/statistics/u01-1/d001.md": "4ddf115f5f7db693"}, "day:statistics:2": {"courses/statistics/u01-1/d002.md": "bb3a38e8cc1fe5df"}, "day:statistics:3": {"courses/statistics/u01-1/d003.md": "b1c5bfc795122c55"}, "day:statistics:4": {"courses/statistics/u01-1/d004.md": "b4ae8e061f748a1c"}} -->
