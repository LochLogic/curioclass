STATUS: PASS
Line: section math-grade-2 8.2

Read cold: docs/courses/math-grade-2/u08-2.md in full and the 16 pieces in courses/math-grade-2/u08-2/ (opener, array-mat, row-column-record, key-checks, key-practice, exit-137 to exit-140, facts-137 to facts-140). I read them against s08.md, the days.csv rows for 137-140, the items.csv and handbacks.csv rows, DEFAULTS.md and ENGINES.md. The plan agrees with days.csv (days, kinds, minutes, opens, holds, handbacks) and copies items.csv word for word (stems, keys, wrong answers, error letters). The F fact arithmetic and every wrong answer check out (19-5, 12-4, 17-3, 18-15, 11-9, 14-2, 20-11, 16-13 and the added-operand wrongs). The exit pictures match their keys: 8 vanes at 4 row starts; 3 rows of 2 buttons, twice; 2 rows of 5 stamps against the four sum choices; 5 dots on top with 4 lower row starts. No piece prints a key. unitplan.py check PASSes. I found no FIRM in the plan or pieces. The only mechanical FAILs are four days.csv `shows` mismatches, which only a CSV change can fix (see Data fixes).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/u08-2.md section 6, Day 140 Independent line | SOFT | other | "five-by-four closing array" can be read as the day 140 exit, which is five by five. It means the day 143 end item s08-A (5 by 4). | None made. Plan wording is clear enough for the teacher, and nothing else in the section uses it. |
| docs/courses/math-grade-2/u08-2.md section 8 | SOFT | other | The section lists many "planned only" retrievals from other sections (K 2.3, 1.4, 1.1, 5.1) that no day page uses. | None. It is a retrieval map and makes no claim about the day pages. |
| docs/courses/math-grade-2/u08-2.md section 3, Day 139 and Day 140 Shape lines | SOFT | other | "Practice generates its own sums" and "Practice uses visible arrays" restate the shape without naming the practice items. | None. P139-1/2 and P140-1 carry them. |
| data warm-ups P138-a/b vs P140-a/b | SOFT | other | Day 140's written warm-up repeats day 138's two calculations (74-43, 33+26) with new wording only. | Data, not edited: use new numbers on day 140. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
1. data/plans/math-grade-2/days.csv, rows 137, 138, 139, 140, column `shows`: daycheck FAILs "shows phrase 'Add and subtract mentally within 20' is not in the goal" on all four rows. Delete the trailing clause "; Add and subtract mentally within 20 = s08-F1xx-1 s08-F1xx-2 s08-F1xx-3 s08-F1xx-4" (xx = 37, 38, 39, 40), since each goal is array-only and the F items are owned and assessed as observed facts (field 5 of the unit plan). Alternative: if the F slips must stay in `shows`, widen each goal, which sits above the plan.
2. items.csv rows s08-P140-a and s08-P140-b repeat s08-P138-b and s08-P138-a (74-43 = 31, 33+26 = 59). Change P140-a/b to new numbers within 100, for example "Take 52 from 87." (35) and "What is 46 plus 28?" (74), and update the key and computed value.
For the layer above:
1. docs/courses/math-grade-2/s08.md, F table rows for days 137-140 (about lines 66-69), do not match data/plans/math-grade-2/items.csv. s08.md lists day 137 as 8+7, 6+9, 15-8, 16-9; day 138 as 7+6, 9+8, 13-7, 17-9; day 139 as 6+5, 8+9, 11-6, 14-8; day 140 as 9+7, 5+6, 16-7, 12-5. items.csv holds day 137: 6+9, 19-5, 2+0, 12-4; day 138: 5+7, 17-3, 0+9, 18-15; day 139: 0+8, 11-9, 7+9, 14-2; day 140: 0+1, 20-11, 7+8, 16-13. The section follows items.csv, which is the data. The unit plan's table (and its G/H prose, which names 8+7, 7+6, 6+5, 5+6 for G) should be regenerated or edited to the items.csv sets. G appears in items.csv only on s08-F140-3 (7+8), and H on four items.
For the layers below: none (the day pages follow the plan; see the days report).
Checked / not checked:
- Checked: plan against s08.md, days.csv, items.csv, handbacks.csv; all F and exit keys and pictures; piece text for key leaks, grade 2 fit, spelling, em dashes (none) and product names (only the CC BY credit).
- Not checked: art quality; other sections' files; anything under docs/reviews, git or earlier reports.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: unchanged from the start. 4 daycheck FAIL lines (days.csv `shows`, data only); unitplan.py PASS; dayshape triage clean for 137-140.

<!-- read-hashes {"section:math-grade-2:8.2": {"courses/math-grade-2/u08-2/array-mat.md": "03c3da21f82281a7", "courses/math-grade-2/u08-2/exit-137.md": "eee0e24f9151e5da", "courses/math-grade-2/u08-2/exit-138.md": "bb75a2f65108fed6", "courses/math-grade-2/u08-2/exit-139.md": "d2a00e6274ac92e2", "courses/math-grade-2/u08-2/exit-140.md": "e7b1cdb202216632", "courses/math-grade-2/u08-2/facts-137.md": "a0ac62ab05ab2787", "courses/math-grade-2/u08-2/facts-138.md": "de84ca7f3b173df9", "courses/math-grade-2/u08-2/facts-139.md": "47a90e320d4e9740", "courses/math-grade-2/u08-2/facts-140.md": "2523741607368c6b", "courses/math-grade-2/u08-2/key-checks.md": "dff4abf45a22e9af", "courses/math-grade-2/u08-2/key-practice.md": "7e0b0dfd522d6bbc", "courses/math-grade-2/u08-2/opener.md": "b7025aa6e5f7488b", "courses/math-grade-2/u08-2/row-column-record.md": "ccd65ae92fc6444c", "docs/courses/math-grade-2/u08-2.md": "6d535969f4d1d22c"}} -->
