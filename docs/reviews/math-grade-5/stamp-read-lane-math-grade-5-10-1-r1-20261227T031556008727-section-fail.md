STATUS: FAIL
Line: section math-grade-5 10.1

I read the complete section plan, all seven pieces, the unit plan, the applicable course rules and the supporting ledger rows. The sequence builds coherently from constructing axes to interpreting fractional coordinates. All four grid masters agree with their intended mathematical content. One mathematical error in the description of the reserved assessment prevents a pass.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-1.md:22 | FIRM | content | C1(b) is described as giving “two parallel lines” whose intersection locates a point. Distinct parallel lines cannot intersect. Both s10.md:59 and items.csv:704 specify one line parallel to each of the two perpendicular axes. | Replace the second sentence about C1(b) with “C1(b) describes two perpendicular lines, each parallel to a different axis. Students name their intersection and explain its distance from each axis.” |
| u10-1.md:26,40,42 | SOFT | content | The complete exit wording required by UNIT-PLAN.md:249-252 differs slightly from items.csv:680,682. Both sheet directions are absent. The E137 key also omits the option of naming the new point by its pair. | Restore “Use the T dots sheet.” and “Use the R and S grid.” before their respective prompts. Accept a new letter or the ordered pair for the projected point. |
| opener.md:10-16 | SOFT | lost | The opener explains coordinate errors A through E but omits multiplication error L from the section register. LESSON-DAY.md:32-33 calls for the register in plain words. | Add the day 136 tens-row contrast and explain how to label the multiplier's place value before adding the partial products. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: The downstream assessment row `s10-C1b` in items.csv:704 uses 13 and 14, while s10.md:59,72 uses 4 and 6. Following upward alignment, restore x = 4, y = 6, D(4,6), four units from y and six from x in the stem, answer and samples. Change wrongs.csv:1462 to `D is (6,4).` Retain error A, increment the item version and synchronize u10-4/axes.md:11. This discrepancy is outside the section's own three exits.

For the layer above: none. The unit's mathematical description of the intersecting lines is correct.

For the layers below: Day 136 has a repair-group sequencing gap. Day 137 lacks a plotting opportunity for students who spend the full first independent interval in repair. See the days report.

Checked / not checked:
- Read lessons.txt first, then the complete section plan and opener, family note, record, practice grid, T dots, Two readings and R and S grid.
- Checked the unit's standards, retrieval, reserved assessment, error register, model withdrawal, supports, materials and section handoffs against the relevant CSV rows.
- Verified the SVG geometry directly. T permits the required origin with two spare spaces on each side. The reading grids show A(2¾,1) and B(4,½). R and S share x = 5½ and have heights zero and 2½.
- Both dayshape reports completed with no finding for section 10.1. The frame check returned zero failures. The scoped lesson check returned zero failures for all seven pieces. Browser print measurements were disabled to preserve read-only operation.
- Verified the public preparation pages for [lesson 1](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-1/preparation.html), [lesson 2](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-2/preparation.html) and [lesson 3](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-3/preparation.html), including their [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) notices. Their sequence supports the adaptation.
- The anticipated student errors are from memory, as the plan declares. Timing is untested. No classroom observation, login-gated source inspection or visual-quality review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.1": {"courses/math-grade-5/u10-1/aligned.md": "45ef251cf39c7848", "courses/math-grade-5/u10-1/dots.md": "8bd57b7203693525", "courses/math-grade-5/u10-1/family.md": "be5c28a5abb72fd2", "courses/math-grade-5/u10-1/opener.md": "edbde0a5da295814", "courses/math-grade-5/u10-1/practice.md": "d50dad5a4d4270a7", "courses/math-grade-5/u10-1/read.md": "9acd6bb5c3462a1c", "courses/math-grade-5/u10-1/record.md": "0d9829088e4619e3", "docs/courses/math-grade-5/u10-1.md": "4003280bfd00f5e6"}} -->
