STATUS: FAIL  
Line: section math-grade-5 10.1

I read the complete section plan and all seven pieces against the unit plan, applicable course rules and data rows. The coordinate mathematics, instructional sequence, assessment separation and supplied figures are sound. One scheduling fault remains in the independent work for students needing both repairs on day 136. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-1.md:100 | FIRM | engine | Day 136 explicitly schedules ten minutes with the grid group and five with the multiplication group. A student attending both gets only 25 − 10 − 5 = 10 minutes of independent plotting, drawing and checking. The required floor is 15 minutes under DEFAULTS.md:6 and ENGINES.md:54,91. The plan explicitly postpones that student's independent work until the final ten minutes. The same allocation survives the shorter lesson. | Keep the ten-minute grid repair period. Use its first five minutes for guided repair and its second five for independent construction and checking of the two grids while the teacher observes. Keep the separate five-minute multiplication group and the final ten independent minutes. This gives the overlapping student 5 + 10 = 15 independent minutes. Carry the split into d136.md:47–51,85. |
| u10-1.md:24–28, dots.md:11 | SOFT | key | The anticipated reversal for E135 puts T three right and nine up. The supplied array has eight rows, with only five spaces below T. A student cannot complete that particular incorrect construction on the supplied dots. The correct construction fits exactly. | Describe the observable reversal as starting the vertical axis three spaces left of T and then running out of room below T. Keep the correct grid and scoring requirements. |
| u10-1.md:26,40,42 | SOFT | other | The exit transcriptions omit the opening sheet directions in items.csv:680,682. The E137 key also leaves acceptance of the ordered pair alone less explicit than the data key. | Add “Use the T dots sheet.” and “Use the R and S grid.” to the respective prompts. State that the new point may be named with any new letter or its ordered pair. |
| opener.md:10–18 | SOFT | content | The opener explains errors A through E but omits L, although the section owns a multiplication repair on day 136. LESSON-DAY.md:32–33 calls for the section's error register in plain words. | Add a sentence explaining that an unshifted tens row loses place value and that the teacher should label the tens multiplier and compare the partial products with the estimate. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: In wrongs.csv:1424, retain `s10-X135` and error A, but change `shown` to “Start the vertical axis three spaces left of T and run out of room trying to count nine down.” Make the matching change to the A example in items.csv:680 `samples`. No change to the correct answer, goal or assessment demand.

For the layer above: none.

For the layers below: Carry the independent-work correction into day 136. Also address the day-specific multiplication allocation and named repair in the days report. The day 135 private feedback cue needs clarification.

Checked / not checked:

- Read lessons.txt first, the full section and unit plans, all seven pieces, the relevant ledger, item, wrong-answer, standards, material, source and handback rows, the specified course lines and the engine and lesson rules.
- Both verbose day-shape reports completed. Neither named section 10.1 or its days. The four reported exceptions concern earlier sections.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The scoped check without browser printing reported zero failures for all seven pieces and three days. The frame check reported zero failures.
- Checked the SVG geometry directly. T is nine spaces right and three up from a feasible origin with two spare spaces on each side. The reading grids give A(2¾,1) and B(4,½). The exit grid gives R(5½,0) and S(5½,2½).
- Verified the public base lessons and their attribution against [Explore the Coordinate Grid](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-1/preparation.html), [Points on the Coordinate Grid](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-2/preparation.html) and [Plot More Points](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-3/preparation.html). All three identify the [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- The anticipated misconceptions are identified as from memory in the plan and error register. Their frequency and the classroom timing remain untested. Printed pagination and physical slip fit were not verified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.1": {"courses/math-grade-5/u10-1/aligned.md": "45ef251cf39c7848", "courses/math-grade-5/u10-1/dots.md": "8bd57b7203693525", "courses/math-grade-5/u10-1/family.md": "be5c28a5abb72fd2", "courses/math-grade-5/u10-1/opener.md": "edbde0a5da295814", "courses/math-grade-5/u10-1/practice.md": "d50dad5a4d4270a7", "courses/math-grade-5/u10-1/read.md": "9acd6bb5c3462a1c", "courses/math-grade-5/u10-1/record.md": "0d9829088e4619e3", "docs/courses/math-grade-5/u10-1.md": "ddd9a1be9f1505a2"}} -->
