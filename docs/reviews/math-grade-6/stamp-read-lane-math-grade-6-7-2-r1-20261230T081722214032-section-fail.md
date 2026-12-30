STATUS: FAIL
Line: section math-grade-6 7.2

## Reader: clock (its own verdict: fail)

I read the section plan, all eight pieces, the unit plan, the relevant course rules and data, and the incoming repair arrangements from section 7.1. Two recurring timing problems prevent a pass. The opening requires more checking than one teacher can complete, and the independent assignments leave substantial periods without named work for students who finish promptly. Both problems remain on the 45-minute path.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u07-2.md:68,89,114,140,157-161` | FIRM | timing | The section requires the teacher to scan all 30 answers after **each** question and check corrections before moving on. The first question has 120 seconds. Even treating a numerical result as one large mark, 30 × 3 seconds + 10 × 3 seconds for corrections = 120 seconds. That leaves zero seconds to open folders, act on feedback, calculate, show the working or revise. Allowing just 15 seconds for folders, 45 to solve, 30 to model and 30 to revise brings the first question to 240 seconds. The algorithm's 180 seconds likewise lose 120 to checking, leaving only 60 for solving and feedback. This affects all three days on both classroom paths. | Limit the mandatory individual teacher scan to Together. For mixed practice, use the preceding section's routine of 15 seconds for folders, 45 to solve, 30 to model and 30 to revise, followed by 90 seconds for the algorithm, 60 to model and 30 to revise. Have students check against displayed working. Retain visible written retrieval from everyone and the full teacher check before independent work. Amend the opener and all three Warm-ups together. |
| `docs/courses/math-grade-6/u07-2.md:92,117,143` | FIRM | one-adult | The independent assignments do not sustain the allocated time. The day pages give additional directions, but the gaps persist. On day 124, P6 and P7 each receive 300 seconds. A prompt reader can spend 20 seconds reading, 40 annotating or marking, 60 checking another way and 30 comparing with feedback, leaving **150 seconds per item**. On day 125, P7 receives 600 seconds. Allow 30 to inspect the scale, 120 to locate and label two positions, 60 to copy, 60 to align, 120 to verify another way and 60 to check, leaving **150 seconds**. On day 126, P6 receives 600 seconds. Allow 60 for the gaps, 60 to establish the scale, 150 to draw, 30 to label, 90 to match and 60 to check, leaving **150 seconds**. The initial five-minute alternatives are also thin. For example, folding, marking and matching the single midpoint on day 125 can take 120 seconds, leaving 120 before the fifth-minute feedback. There is no general instruction to advance immediately or a sufficient sequence of further tasks. Lessons 25, 59 and 70 apply. | Keep the 20-minute block and its five-minute repair. Let students without a repair proceed immediately after their first task. Give a continuous sequence with written verification and changed cases. On day 124 have students construct and interpret additional independent scale readings. On day 125 have them repeat the span construction with a changed distance and a different scale. On day 126 have them construct another pair of fictional debt records, restore the missing entries and check both orders with lengths. Supply the cases, answers and self-check point on both paths. Returning students omit the additional case if necessary. Preserve the original explanations and exits. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead: No existing numerical keys or day totals need changing. Add matching practice and wrong-answer rows in `items.csv` and `wrongs.csv` for the new independent cases when written. Keep the existing item IDs and five-minute repair allocations.

For the layer above: none. The unit plan's two-minute and three-minute opening allocations can stand with a workable feedback routine.

For the layers below: Apply both findings to days 124-126. The day report separately identifies the retry-minute conflict and preparation and materials issues.

Checked / not checked:

- Checked the section's full and shortened schedules against `s07.md`, `DEFAULTS.md`, the relevant frame and sequence lines, the explicit engine, and applicable lesson rules.
- Checked all practice, retry and insert pieces, the shared component record, and relevant materials and handback rows.
- Checked the combined calendar for days 122 and 123 and the resulting obligations on days 124 and 125. There is no once-a-week route for this course.
- The timing estimates are desk simulations using the brief's checking rates, not measured classroom results. No outside factual source or memory-based claim was needed.
- Ran the read-only day-shape lookup. Mechanical reports, question quality and general handoff review were excluded by this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all eight non-day pieces, the unit plan and the relevant course rules and data rows. The three exit questions have defensible answers and require new applications. Four faults in the planned practice and its printed materials allow students to reproduce answers already supplied. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-2.md:115-117, practice-125.md:24, d125.md:42-44,58,147 | FIRM | key | The teacher demonstrates `\|-14\| = 14`, folds the strip and labels +14. Independent item `s07-P125-8` asks what those same bars mean and where else the player could land. Both answers have been demonstrated. This breaks lessons.txt 46, which requires a new independent case. | Keep the model and error D at -14. Change the independent expression to `\|-17.5\|` and ask for another landing with that distance. Require 17.5 units from zero and +17.5. Change the section plan, practice master, day 125 confirmation and item together. |
| u07-2.md:90-92 | FIRM | key | Teach shows +3 and -3 dollars as opposite changes immediately after demonstrating the directions of increase and decrease. The independent task `s07-P124-5` asks students to decode those same changes and draw those directions. The section plan prescribes the worked case again, contrary to lessons.txt 46. The day itself already leaves the labels for independent work. | Demonstrate +8 and -8 dollar changes in the plan. Keep +3 and -3 for the student task. Keep the distinction between a movement and a balance. |
| practice-124.md:16-18, d124.md:126-128 | FIRM | key | `s07-P124-3` asks students to label the shallower dot in meters. The SVG prints -20 directly beside that dot, the only dot with its numerical label already supplied. Students can copy the requested label. They still have to find the other elevation and compare the two, but one requested answer is exposed. This breaks LESSON-DAY.md:217 and lessons.txt 38. | Remove the -20 text and its distinctive major tick from both SVG copies. Keep the dot, two-meter intervals and the endpoint labels 0 and -28. Require both the -20 m label and a true symbolic comparison. |
| practice-126.md:18-22 | FIRM | key | The last table row asks students to recover the amount owed for -25 dollars. Immediately below the blank the sheet prints `38 > 25`. This supplies the missing debt amount and the result of the length comparison before students complete the rows. The separately written student page avoids this disclosure, but the practice master does not. | Replace the first sentence on line 22 with “Draw both debt lengths from zero on the same scale. Which is longer?” Give `38 > 25` for checking only after both gaps and lengths are complete, as d126.md:59 already directs. |

Counts: 4 FIRM, 0 SOFT

Data fixes for the lead: In `data/plans/math-grade-6/items.csv:1434`, retain `s07-P125-8` and replace -14 with -17.5 in the stem. Change the answer, required steps and positive sample to say that the distance from zero is 17.5 units and the other landing is +17.5. In the negative sample and `wrongs.csv:1443`, change the incorrect length to -17.5. Advance the item and day versions. Keep the demonstration and error D ledger entries at -14.

For the layer above: none

For the layers below: Carry the four corrections above into the named day copies. The days report lists the additional question and key faults, counted separately.

Checked / not checked:

- Checked the section's exit prompts, solutions, error examples, practice cases and six reserved assessment items against `s07.md:64-66,91-93,107-109,115-117,236-238`.
- Read all five SVG drawings in the practice masters and their copies on the student pages. Checked scale intervals, endpoints, dots, labels and the three-row exit insert.
- Checked `sources.csv:80-82`, `source-map.csv:110-112` and the matching ledger rows against the published lessons on [signed changes](https://im.kendallhunt.com/MS/teachers/1/7/5/index.html), [absolute value](https://im.kendallhunt.com/MS/teachers/1/7/6/index.html) and [order versus distance](https://im.kendallhunt.com/MS/students/1/7/7/index.html). The fictional records and quantities are curriculum examples. The error predictions are identified in the repository as from memory.
- Did not run mechanical checks or evaluate timing and handoffs, as assigned to the other readers. Did not inspect rendered output or earlier reports.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all eight accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the handoffs from section 7.1 into section 7.3. The three exit prompts match their item rows, and the first repairs cover the registered exit errors. The section loses previously scheduled follow-ups, omits the combined-calendar return and provides no second attempt for several unsuccessful repairs. It is not ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-2.md:90,115` | FIRM | handoff | `u07-1.md:61`, `u07-1/opener.md:32-35` and `handbacks.csv:138-139` reserve two minutes of day 124 Teach for persistent C from E122 and two minutes of day 125 Teach for persistent C from E123. Neither teaching block receives these assignments. The section opener omits them too. | Carry forward the earlier opener. On day 124 replace repeated pencil movement with `s07-P123-14` for flagged students. On day 125 replace final retracing with `s07-P123-15`. Give one minute to reconstruct and one to check each. Keep the newer exit's five-minute repair separate. Include these substitutions on the corresponding day and home pages. |
| `u07-2.md:16,89-92` | FIRM | handoff | `u07-1.md:161-163`, `d122.md:98`, `d123.md:88` and `handbacks.csv:137-139,163-164` promise a different day 124 after the combined calendar. The section receives only E123. It loses the E122 thermometer slip and insert, the priority rule when both are missed, and the alternative starred B, P or L assignment. | Add the combined-calendar branch to the plan, opener and day 124. Return both slips in the first mixed minute. Check both against one cue, thermometer first when both missed. Use one five-minute order repair with the fraction retry. In the two-minute Teach substitution use the assigned `s07-P123-11`, `-12` or `-13` instead of the ordinary C follow-up. Carry persistent order errors to day 125. |
| `u07-2.md:51-58,68` | FIRM | handoff | `lessons.txt:31` requires a second place when the changed try fails. The plan supplies first attempts for E124 C/A, E125 D and E126 D/E, but no second assignment with its own minutes. The conditional D repair on day 127 requires another error on E126. A student who fails the day 126 D retry but answers E126 correctly has no follow-up. `d127.md:54` and `d128.md:54` likewise contain no follow-up for failed E126 repairs. | Give each failed retry a private flag and a changed follow-up with one minute to attempt and one to check. Place E124 C/A follow-ups on day 126, E125 D on day 127 and E126 D/E on day 128, replacing identified repeated practice while preserving the newer exit repair. Give each letter a distinct task and key. Carry the assignments into the receiving section, day pages, home directions and handback notes. |
| `practice-124.md:12-32`, `practice-125.md:16-28`, `practice-126.md:12-26` | FIRM | lost | The named practice masters drop required actions from their corresponding item rows. Examples include the symbolic elevation comparison and change arrows on day 124 (`items.csv:1420,1422`), the midpoint check and alternative landing on day 125 (`1432,1434`), and the opposite-sign explanation and absolute-value entry on day 126 (`1438,1440`). The day headers identify these as the practice masters. A student using the separate master receives different work from a student using the embedded page. | Make the masters carry the complete corresponding item prompts, including the required comparisons, checks and explanations. Preserve the existing figures and table. Use one authoritative set of prompts for the masters and embedded student pages. |
| `opener.md:10` | FIRM | lost | `LESSON-DAY.md:32-34` assigns the section opener the adult explanation and plain-language error register. The opener gives general procedures but omits the section's A, C, D and E contrasts and the corresponding repair moves from `u07-2.md:51-58`. It also omits the distinction in line 12 between signed elevation and depth, and between credit magnitude and debt. | Add a short explanation of position versus distance and a four-row error register with each wrong example, correction, receiving day and changed try. Include the follow-up directions and combined-calendar exception above. |
| `u07-2.md:90-94` | FIRM | lost | `s07.md:134,293` explicitly assigns students the work of labeling contextual zeros during practice. Day 124's plan supplies the balance zero through teacher explanation and the water zero through a given scale. Students first have to supply both meanings themselves on E124. | During Teach have students label zero on the stall strip. During Together have them label the water reference on the vertical scale. Check these labels with the position work. Keep E124's new cases and both zero interpretations. |
| `u07-2.md:68,114,140`, `handbacks.csv:140-142` | FIRM | handoff | The plan returns E124, E125 and E126 in the following warm-ups. The ledger gives five minutes in On your own and mentions opening folders in a note, but allocates no warm-up minute for any of those returns. The day pages say only “as they start.” This leaves the return and action on the cue without the matching slot required by `DEFAULTS.md:11` and `lessons.txt`, lesson 27. | Reserve the first mixed minute for opening the prefiled slip, acting on its cue and beginning the first retrieval. Name the split on both sending and receiving pages. Add the three corresponding warm-up rows while retaining the five-minute independent repair rows. |
| `materials.csv:243-244` | SOFT | other | The E124 and E125 material notes refer to attached drawings. Neither exit has an insert or a drawing in its item row. The actual prompts are self-contained. | Replace the drawing instruction on these two rows with “Number the half slip and return privately.” Keep the attachment instruction for E126. |

Counts: 7 FIRM, 1 SOFT.

Data fixes for the lead:

- In `materials.csv`, change `used_days` for Exit slip 122 and Exit ticket 122 insert, rows 241 and 308, to `122 123 124`. Preserve their existing combined-calendar notes. Correct the two unnecessary attachment notes on rows 243 and 244.
- In `handbacks.csv`, retain rows 140-142 and append the following return rows.

```csv
from_day,to_day,what,where,minutes,error,note
124,125,s07-X124,Warm-up,1,,First mixed minute. Open the private folder and box one reference.
125,126,s07-X125,Warm-up,1,,First mixed minute. Open the private folder and identify the quantity inside the bars.
126,127,s07-X126,Warm-up,1,,First mixed minute. Open the private folder and underline the evidence used to judge closeness.
```

- Append the failed-retry destinations to the notes on rows 140-142 respectively. Specify day 126 for C/A, day 127 for D and day 128 for D/E, two minutes each, using one assigned reconstruction and check. Add the corresponding distinct practice items and wrong-answer rows when the receiving tasks are written. Do not add a third paper return.
- The existing E122 and E123 follow-up items `s07-P123-11` through `s07-P123-15` already have keys. Preserve those IDs.

For the layer above: none. The unit goals and reserved evidence can be retained.

For the layers below: Carry the seven section findings into the affected day pages. The days report lists additional faults originating on the day pages.

Checked / not checked:

- Checked all section pieces, the complete unit plan, section-specific curriculum data, relevant frame and scope rules, engine requirements, neighboring handoffs and the day 130 and day 140 assessment keys.
- Both verbose day-shape reports returned zero engine mismatches. The frame check returned zero failures.
- The full lesson check stopped because the read-only sandbox had no usable temporary directory. The course-filtered check with printing disabled reported zero failures across the three days and eight pieces.
- Day 140's key and planned items were available. Its day page was absent. Printed layout was not checked.
- This was the promises and mechanical-check read. Independent timing and question-solving reviews were outside this assignment. No outside factual claims or memory-derived findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-6:7.2": {"courses/math-grade-6/u07-2/insert-126.md": "47bafd0b87d4bb60", "courses/math-grade-6/u07-2/opener.md": "5ddfdedb2c39d5c2", "courses/math-grade-6/u07-2/practice-124.md": "ca680b5c75a1ba15", "courses/math-grade-6/u07-2/practice-125.md": "648aef3b76b3fd2d", "courses/math-grade-6/u07-2/practice-126.md": "d3b7e5a0c5a73216", "courses/math-grade-6/u07-2/route-124.md": "5b372fabd6aac388", "courses/math-grade-6/u07-2/route-125.md": "27f31ddc45506e06", "courses/math-grade-6/u07-2/route-126.md": "801379e82facc04d", "docs/courses/math-grade-6/u07-2.md": "29b30d6543ffabd9"}} -->
