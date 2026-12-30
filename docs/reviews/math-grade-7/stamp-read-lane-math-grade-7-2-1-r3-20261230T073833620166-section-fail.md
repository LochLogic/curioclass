STATUS: FAIL
Line: section math-grade-7 2.1

Read the complete section plan, Batches and bends, the opener, bilingual family note and private record against the unit plan, relevant course rules and data rows. The progression from equivalent ratios to constant multipliers, nonexamples and rate interpretation is coherent. The assessment cases are reserved and the measurement diagram is mathematically correct. One allocation conflict needs repair before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:138,162,185 | FIRM | content | `frame.md:19` allows connected geometry minutes to count as major work only when the grade 7 major-code activity and its time are explicit. `days.csv:15-17` allocates 45 major minutes each, and `s02.md:26` deducts geometry only on day 25. The last two independent minutes on each of days 14, 15 and 16 are standalone 7.G.A.1 calculations (`items.csv:138,145,150`). These ask for a length only. Even granting every other core minute, that establishes at most 43 of the claimed 45 minutes on each day, six minutes short across the three days. | Keep the three geometry calculations and their two-minute slots. Explicitly connect each to 7.RP.A.2b by having students recover and label the constant from the completed length pair. Check the quotient alongside the length. Carry the addition through the plan, items, keys and day directions, including the shorter paths. |
| u02-1.md:21-44 | SOFT | other | Field 3 repeats the four assessment prompts despite `UNIT-PLAN.md:250-253` assigning the full assessment items to the unit plan. The repeated copies currently agree with the item stems. | Retain the M2 and M3 ownership, shapes, reservation instructions and day 21 reference. Remove the four duplicate prompts. |
| u02-1.md:203 | SOFT | lost | The extension asks for a third length that breaks a pattern. The day extensions at `d013.md:85`, `d014.md:83`, `d015.md:85` and `d016.md:81` do not explicitly assign that construction. No scored evidence depends on it. | Put the construction on day 13 after the two products, as an optional three-minute extension for a longer meeting. Supply a new original length and ask for a copy length that breaks doubling, with an explanation. |
| u02-1.md:209-218 | SOFT | handoff | The 45-minute schedule specifies the destination and replacement minutes for day 15's omitted rows. The other deferred checks and written exchange have no equally precise destination. The ordinary retrieval tasks still exercise these skills. | Identify the later opening and parallel example replaced for each deferred task, or distinguish optional repetitions that can be omitted entirely from required returns. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s02-P14-6` (line 138). Retain the 29 cm doubling question. Append “Use the two lengths to find the copy centimeters per original centimeter.” Add the labeled quotient `58/29 = 2` to the answer, append `|58/29` to `compute` and `|2` to `value`. Raise version 2 to 3.
- `items.csv`, `s02-P15-7` (line 145). Retain the reverse scale question. Append “Check your answer by finding the copy centimeters per original centimeter.” Add `65/13 = 5` with units to the answer, append `|65/13` to `compute` and `|5` to `value`. Set version 2.
- `items.csv`, `s02-P16-5` (line 150). Retain the map distance question. Append “Recover the meters per drawing centimeter from your answer.” Add `180/12 = 15` with units to the answer, append `|180/12` to `compute` and `|15` to `value`. Set version 2.
- Retain the original geometry evidence and explicitly identify the accompanying proportional-rate work in the section plan. Preserve the existing day allocations.

For the layer above:

- `s02.md:110` and `errors.csv:11` attribute the fixed-gap misconception to the lesson 2 preparation narrative. The [lesson 2 narrative](https://im.kendallhunt.com/MS/teachers/2/2/2/preparation.html) supports the fixed-multiplier explanation and reciprocal directions. It does not give the stated additive misconception. Change the source of error A to “Ours, anticipated error. Fixed-multiplier comparison informed by base lesson 2.” Keep the mathematically sound example.
- `s02.md:178,214` requires the invented-case label on each printed task, while `LESSON-DAY.md:235-239` explicitly removes that label from student-facing math output. Align the unit instruction with the renderer by requiring the label in the source rows and teacher directions, with student printing governed by the shared rule. The section follows the existing unit instruction.

For the layers below:

- Carry the three rate checks into the day pages and shorter schedules.
- Day 16's promised repair is missing from the receiving day 17. Counted once in the days report.

Checked / not checked:

- Read all four pieces, the section and unit plans, relevant frame and scope lines, DEFAULTS, the named engine and writing rules, and the relevant days, items, wrongs, parts, errors, materials, handbacks, hard-to-see, ledger and source rows.
- Verified the SVG directly. The calibration line is 100 mm. The original arms are 17 and 31 mm and the copy arms are 34 and 62 mm. The directions and tolerance agree.
- Checked M2a and M2b against `directions.md:18-24`. The first table permits a constant of 4.5. The second fails at 37/8. Days 13-15 teach row testing and `d020.md:46,56` supplies the limit on extrapolation before assessment.
- Checked M3a against the unit-price reasoning taught on `d013.md:40-42` and `d014.md:42-54`. Checked M3b against equal-group interpretation on `d015.md:42,48-50` and the actual three groups of five in `directions.md:26-30`. The reserved assessment cases were absent from the reviewed practice.
- Verified source alignment and attribution through [lesson 1](https://im.kendallhunt.com/MS/teachers/2/2/1/preparation.html), [lesson 2](https://im.kendallhunt.com/MS/teachers/2/2/2/preparation.html) and [lesson 3](https://im.kendallhunt.com/MS/teachers/2/2/3/preparation.html). Day 14 is correctly credited as original. The anticipated C and H errors are marked from memory in the course records. No finding rests on my memory.
- Both verbose dayshape reports returned zero engine mismatches, including zero among 128 teaching plans. The general interleaving summary was report-only and named no individual reviewed day.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-7` returned zero failures. Direct read-only execution of the lesson and piece checking functions returned no failures for the eight files.
- Physical print fit, actual paper calibration and classroom timings were not tested. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.1": {"courses/math-grade-7/u02-1/batches.md": "85eb20a0b0b53e63", "courses/math-grade-7/u02-1/family.md": "9ef5cc8d1df84af7", "courses/math-grade-7/u02-1/opener.md": "ae8ad3243fb71408", "courses/math-grade-7/u02-1/record.md": "c04250cfcb2720ed", "docs/courses/math-grade-7/u02-1.md": "e02b50244e20f940"}} -->
