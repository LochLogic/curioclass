STATUS: PASS
Line: section math-grade-6 8.4

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and data, and the four receiving day pages. The section is ready for its final read. The progression from ordered position to center choice, quartiles and box plots is coherent. The exit questions match their item rows, the numerical examples work, and the section preserves the assessment cases. Two minor improvements remain. The day-level findings are reported separately.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-4.md:47 | SOFT | content | The L repair uses 16 and 24. Students who completed the preceding J repair have already found the mean of those two readings and their distances from 20 in `s08-P151-8`. Folding is a different task, but those students can remember both numerical results. | Use the interval 16 to 26 for the changed fold. Its midpoint is 21, five steps from either end. Update the opener, day 152 and corresponding data together. |
| u08-4.md:99 | SOFT | content | The statement about a middle width describing the cluster can encourage students to think the quartile interval always stays within the cluster. With the section's convention, the changed list 3, 19, 20, 21, 22 has quartiles 11 and 21.5. Its lower quartile lies in the gap. | Say that a middle width can be less affected by the distant reading. Explain that the exact endpoints depend on the ordered positions. Keep formal calculation on day 153. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: For the optional L change, update `errors.csv` row 127, `if_many`, to use 16 and 26. Update `items.csv` row 1882, `s08-P152-7`, to use endpoints 16 and 26, midpoint 21 and distances 5, with compute `(16+26)/2`, value `21`, matching steps and samples. Change `wrongs.csv` row 1897 to 42 for the unhalved sum. Retain the item ID and increment its version.

For the layer above: none.

For the layers below: Day 152's K repair disagrees with its printed key instruction. The receiving day 157 omits the promised Band folder page from its handback. See the days report.

Checked / not checked:

- Read `lessons.txt` first, then the complete section plan, `opener.md`, `numbers.md`, `ends.md`, `halves.md` and `outlines.md`. Checked the applicable engine, lesson, unit-plan, frame, scope and sequence, defaults and repository rules.
- Checked `days.csv` rows 151 to 154 in all columns and the applicable item, wrong-answer, error, handback, material, standard-part, ledger, hard-to-see and source-map records.
- Both verbose day-shape reports returned zero days or plans off their engine. The report-only interleaving summary names the course as a whole. All four plans actually specify an earlier-unit item.
- The ordinary lesson check stopped because the sandbox provided no usable temporary directory. Its rerun with print rendering disabled reported zero failures for all five pieces. `frame.py check math-grade-6` returned zero failures.
- Checked all four exit stems word for word against `items.csv` rows 1676 to 1679. Reviewed the reserved assessment shapes against F3, F4 and P1c through P1h.
- Checked the figures mathematically. The upper outline has edges 12 and 18 and median 15. The lower outline correctly represents the six saved readings, including the zero-length left whisker and median 18.5.
- Verified the lesson sequence and credit basis against the [Illustrative Mathematics grade 6 unit 8 source](https://im.kendallhunt.com/MS/teachers/1/8/index.html). The section's data are invented for practice. The error predictions are explicitly from memory.
- No physical printing, classroom trial, independent blind key read or visual-quality review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.4": {"courses/math-grade-6/u08-4/ends.md": "0d636651657e8ed7", "courses/math-grade-6/u08-4/halves.md": "b81e664539f11930", "courses/math-grade-6/u08-4/numbers.md": "ee4419216755b6ce", "courses/math-grade-6/u08-4/opener.md": "b5e86bd2aaf6dac4", "courses/math-grade-6/u08-4/outlines.md": "c7efb8466546a87e", "docs/courses/math-grade-6/u08-4.md": "bd03a5c85d39736f"}} -->
