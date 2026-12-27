STATUS: PASS  
Line: section math-grade-5 10.1

I read the complete section plan and all seven pieces against the unit plan, applicable course rules, assessment data and teaching evidence. The section establishes coordinate notation, distinguishes the two axis distances and develops fractional readings in a coherent sequence. Its three exits require transfer, and the supplied figures support their correct answers. Two SOFT findings remain. A separate discrepancy in the unit assessment needs the lead's attention.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-1.md:26,40` | SOFT | content | The quoted E135 and E137 questions omit the opening directions in `items.csv:680,682`. The accompanying descriptions identify the correct sheets, so the questions remain runnable. | Begin E135 with “Use the T dots sheet.” Begin E137 with “Use the R and S grid.” Keep the remaining wording unchanged. |
| `u10-1.md:28` and `dots.md:11` | SOFT | key | The anticipated reversal puts T three spaces right and nine up. The supplied array has only seven vertical intervals, with five below T. A child cannot complete that particular reversed construction on the sheet. The correct construction fits. | Describe error A as counting three spaces left from T for the vertical axis and attempting to count nine down for the horizontal axis. Accept an unfinished reversed construction as diagnostic evidence when the student's marks establish that intention. |

Counts: 0 FIRM, 2 SOFT.

Data fixes for the lead: In `wrongs.csv:1424`, replace the `shown` cell for `s10-X135` with “Counts three spaces left from T and tries to count nine down.” Make the identical replacement in the corresponding wrong sample in `items.csv:680`. Preserve error A and the correct answer.

For the layer above: `s10.md:59,72` specifies D(4,6) for C1(b), four units from y and six from x. `items.csv:704`, version 2, instead specifies D(13,14), with the corresponding reversal in `wrongs.csv:1462`. The section correctly refers to the unit plan without reproducing either pair. Reconcile the assessment implementation with the governing unit plan before administering it. Restore x = 4, y = 6, D(4,6) and the corresponding distances in the item and meeting sample, and D(6,4) in its wrong sample and wrongs row, unless the lead establishes an authorized change to the governing plan. Preserve the construction and explanation requirements.

For the layers below: The shortened schedules on days 135 to 137 omit the protected synthesis allocation. See the days report.

Checked / not checked:

- Read `u10-1.md`, `aligned.md`, `dots.md`, `family.md`, `opener.md`, `practice.md`, `read.md` and `record.md` in full, including the figures and record table.
- Checked the applicable standards, error register, instrument, materials, terminology, routines, handbacks, item rows, wrong answers, source rows and unit assessment reservations.
- Checked the figure geometry. T permits an origin nine intervals left and three down with two spare intervals on each side. The reading grids give A(2¾,1) and B(4,½). The exit grid gives R(5½,0) and S(5½,2½).
- Both requested day-shape reports completed. Neither named section 10.1 or its days. `frame.py check math-grade-5` returned zero failures.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct nonprinting lesson and piece checks returned no failures for the seven pieces or three days.
- Verified the public base lessons and their attribution notices against [Explore the Coordinate Grid](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-1/preparation.html), [Points on the Coordinate Grid](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-2/preparation.html) and [Plot More Points](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-3/preparation.html). All three identify the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- The plan identifies anticipated errors as drawn from memory. Their classroom frequency and the proposed timings remain untested. I did not inspect rendered print layout or conduct a separate blind key read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.1": {"courses/math-grade-5/u10-1/aligned.md": "45ef251cf39c7848", "courses/math-grade-5/u10-1/dots.md": "8bd57b7203693525", "courses/math-grade-5/u10-1/family.md": "be5c28a5abb72fd2", "courses/math-grade-5/u10-1/opener.md": "edbde0a5da295814", "courses/math-grade-5/u10-1/practice.md": "d50dad5a4d4270a7", "courses/math-grade-5/u10-1/read.md": "9acd6bb5c3462a1c", "courses/math-grade-5/u10-1/record.md": "0d9829088e4619e3", "docs/courses/math-grade-5/u10-1.md": "66a6bbbb4ce462b7"}} -->
