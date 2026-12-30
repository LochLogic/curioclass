STATUS: FAIL
Line: section math-grade-7 2.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all four supporting pieces, the unit plan, the relevant course rules and ledger rows, and days 13 through 16. I walked the classroom schedules for one adult and 30 students, including the shortened and folded versions. The section has one blocking timing fault. Its allowance for reading several separate calculations treats them as one written answer. The problem recurs on three days and survives the shortened schedules.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:97,139,162,186,222` | FIRM | timing | The common rule allows 150 seconds to read the remaining calculations. Day 14 explicitly requires all three length divisions. That costs 30 × 3 × 5 = 450 seconds inside a 180-second task. Even crediting the last factor already scanned leaves 30 × 2 × 5 = 300 seconds. Both bunch totals then require at least 30 × 2 × 3 = 180 seconds against 150 allowed. Day 15's two written divisions cost 300 seconds, consuming the entire five-minute correction block before modeling, showing the key or filing. Day 16's two written scale checks cost 300 seconds against 240. Folded day 15 inherits day 14's 450-second read inside 300 seconds. The 40- and 45-minute paths retain these guided blocks. | Replace the common five-seconds-per-paper rule with separate checks of individual results. On day 14 retain the last-factor scan in the opening. Give 180 seconds to scan the other two large quotient results separately, 120 to rebuild and check divisions, 180 to scan the two bunch totals separately and 120 to model, correct and recheck. Keep the initial 300-second cart block. Have students check the full written divisions against a displayed model. On days 15 and 16 scan two large results in 180 seconds, leaving 120 and 60 seconds respectively for the remaining teacher actions. On folded day 15 use the two remaining large results for 180 seconds and reserve 120 for guided correction, checking and filing. Change the matching day directions together. |
| `u02-1.md:87,95,114`; `materials.csv:20-25` | SOFT | other | The opening depends on the returned plaza ticket, and all four days use the board and teacher key. The materials ledger includes the new slips, folder supplies and measuring kit, but does not explicitly identify the earlier plaza ticket or the shared display and key. These resources exist in the earlier exit row and the generated lesson pages, so the lesson can still run. | Identify the returned plaza ticket in day 13's materials and the ledger. Add a room-level materials entry for the board and daily teacher keys, including the day 14 display and key used on folded day 15. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: Add these `materials.csv` rows, using the existing column order and matching the material names in the applicable day headers.

```csv
plaza ticket,12,12 13,private folder,student,Keep the day 12 exit for private return and tracing on day 13.,no
board and teacher key,13,13 14 15 16,teacher desk,room,Display prompts in parts. Keep each daily key private until checking. Prepare the day 14 display and key on folded day 15.,no
```

For the layer above: none. The unit's 50-minute allocation and the scope and sequence's ten-minute folded rate block can accommodate the revised checks.

For the layers below: Revise the guided checks on days 14 through 16 and folded day 15 as specified above. The days report identifies additional independent-work and preparation issues.

Checked / not checked:

- Read `lessons.txt` first, followed by the section plan, `batches.md`, `family.md`, `opener.md`, `record.md`, the four day files and their supporting data.
- Checked the 50-, 45- and 40-minute schedules, the folded calendar, home versions, paper alternatives, ruler handling, preparation, marking and repair arrangements.
- Confirmed the measuring kit exists and the original and copy paths have the stated dimensions in the SVG source.
- Ran the specified `dayshape.py shape` query. Mechanical reports, question quality, key accuracy and general handoff review belong to the other readers under the narrowed assignment.
- No once-a-week schedule is specified for this course. No outside source or memory-derived factual claim was needed. Student task-duration estimates are desk estimates, untested with a class.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, its four pieces, the unit plan and the supporting course records. I checked the questions against their keys, earlier teaching and student materials. Two FIRM findings remain. The measurement sheet supplies a decision students are asked to make, and exit 13 leaves a required part of its argument implicit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u02-1/batches.md:27–34`, `items.csv:131`, `d013.md:52` | FIRM | key | `s02-P13-5` asks what students would measure. The sheet already tells them to measure from each dot to the bend and from the bend to the end. Its table identifies both arms, and the teacher gives the same directions. That supplies the first answer in the key, including the decision that distinguishes it from error C in `wrongs.csv:126`. This breaks lessons 29 and 38. The numerical measurements themselves remain undisclosed. | Show the unmarked paths first. Ask students to mark the lengths they would compare and explain their choice. Only after everyone commits, give the endpoint directions and the two-row recording table. Use the same sequence at home. |
| `docs/courses/math-grade-7/u02-1.md:46–48`, `items.csv:83`, `ledger.csv:260` | FIRM | key | Exit 13 requires comparison across the record, and the ledger explicitly requires both earlier readings. The question asks for an argument explaining why the first check missed the error. A student can correctly answer that 27/6 gives 4.5 m/s, so 12 seconds should give 54 m rather than 56 m, without examining the middle reading. That answers the printed question but misses required evidence. This breaks lesson 41. | Replace the last sentence with “Compare the unit rates for all three readings. Explain why checking only the first pair missed the error, and correct the last distance.” Keep the existing mathematical requirements and accept equivalent product checks that establish all three comparisons. |
| `courses/math-grade-7/u02-1/batches.md:17–25`, `u02-1.md:114` | SOFT | key | The sheet handed out for the prediction contains the correct 8-to-20 pair under a cover. The competing 8-to-24 pair is also printed and neither is identified as correct, so the complete answer cannot simply be copied. The arrangement nevertheless weakens the open prediction and conflicts with the precaution in lesson 50. | Keep the prediction table on the sheet. Display the two candidate panels only after predictions are recorded, using the existing board alternative. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: In `items.csv`, revise `s02-X13` as specified above. In `s02-P13-5`, use “Mark the lengths you would compare to test the copy. Explain your choice. Then measure and record them in millimeters.” Retain both corresponding pairs and the 1 mm tolerance in the key. Update the item versions. If the panels move to the board, update the `Batches and bends` note in `materials.csv:24`.

For the layer above: none. The existing unit goal and evidence can be preserved by changing the presentation and question wording below it.

For the layers below: Day 13 needs the two corresponding changes above. Day 15 has a separate retry giveaway detailed in the days report.

Checked / not checked:

- Checked the section-owned M2 and M3 prompts and keys against `s02.md:62–63,76–78`. Their reserved cases are absent from the earlier practice. The day 21 assessment artwork is outside this read.
- Checked both SVGs in code. The measuring bar is 100 mm. The original arms measure 17 and 31 mm, and the copy arms measure 34 and 62 mm. The ruler has 1 mm intervals.
- Verified the mapped teaching sources against [lesson 1 on equivalent ratios](https://im.kendallhunt.com/MS/teachers/2/2/1/preparation.html), [lesson 2 on proportional tables](https://im.kendallhunt.com/MS/teachers/2/2/2/preparation.html) and [lesson 3 on conversion and speed](https://im.kendallhunt.com/MS/teachers/2/2/3/preparation.html). Day 14 is recorded as original.
- Error C and H expectations are marked as memory-derived in the unit register. I treated them as hypotheses about student mistakes. The mathematical conclusions were independently calculated.
- Mechanical checks, timing and hand-off audits were excluded by the narrowed reader assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, Batches and bends, the family note, opener and private record against the unit plan, course rules, relevant ledger rows and receiving pages. The assessment reservations, retrieval sequence and folded calendar are traceable. The 45-minute calendar leaves a promised written exchange without a receiving opening. The section needs a fix before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:211-220` | FIRM | handoff | The shorter calendar promises to put deferred repeats into later openings. Day 14 defers a second written exchange. Neither the subsequent openings in this section nor the remaining unit plans assign that exchange. Day 15's deferred rows, by comparison, have an explicit receiving slot on day 16. | Assign the deferred exchange to a named opening. On the 45-minute path, have students retain day 14's numbered panel-rate work and exchange it during day 15's opening scan, marking the divisor heading and returning it before Teach. State the allotted time, what parallel checking it replaces and the paper to retain on both pages. |
| `u02-1.md:205`, `s02.md:270` | SOFT | lost | The section supplies a useful two-quantity sentence frame. The unit's longer frame, which also asks for a conclusion, has no explicit placement in this section. The mathematical explanations remain present. | Add the unit's “For each ___, there are ___, so ___.” to the opener as an optional frame for explaining the failed product on day 15. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: none. The deferred exchange can use the existing rate folder and numbered scrap.

For the layer above: `s02.md:178,214` requires the invented-practice label to print on every case. `LESSON-DAY.md:235-239` and `scripts/practice_label.py:64-71` remove it from student-facing math output. Replace the unit's printing requirement with an instruction to retain the label in source records and teacher directions. Make the corresponding wording change at `u02-1.md:23`. This is a conflict in the governing instructions.

For the layers below: Restore the promised paper exits on the no-copy path, day 13's extension, the table directions and error A repair, and the day 16 to 17 repair and retry. See the days report.

Checked / not checked:

- Traced the section and unit promises through all four days, including the preceding plaza return and the next section's opening.
- Checked the named materials, use days, record columns, source assignments, error letters and assessment ownership. M2 and M3 reach day 21 and their comparisons reach day 22.
- Both verbose day-shape reports returned zero engine mismatches. The frame check returned zero failures.
- The full lesson check stopped because the sandbox had no writable temporary directory. The read-only course check with print rendering disabled returned zero failures for all four pieces and four days.
- No rendered-page inspection or independent timing and question review. No outside source verification was requested for this assignment. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-7:2.1": {"courses/math-grade-7/u02-1/batches.md": "85eb20a0b0b53e63", "courses/math-grade-7/u02-1/family.md": "9ef5cc8d1df84af7", "courses/math-grade-7/u02-1/opener.md": "ae8ad3243fb71408", "courses/math-grade-7/u02-1/record.md": "c04250cfcb2720ed", "docs/courses/math-grade-7/u02-1.md": "a3b2c41f459c8478"}} -->
