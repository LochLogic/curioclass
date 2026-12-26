STATUS: PASS
Line: section math-grade-3 3.1

I read the section plan docs/courses/math-grade-3/u03-1.md in full, all 11 pieces (opener, record, cue, family, place-chart, units, mirror-sums, tables, jumps, trades, two-sums, column) and the six days, against s03.md, the days.csv, items.csv, wrongs.csv, errors.csv, handbacks.csv and materials.csv rows, DEFAULTS.md and ENGINES.md. I re-derived every figure and solved every exit and practice key (39 to 44): all keys are right and the wrong answers match wrongs.csv. Pictures were counted: trades.md draws 229 and 167 exactly; units.md and jumps.md are true (ten spaces from 100 to 200). Part minutes add to 60 every day and meet the explicit floors. The plan agrees with days.csv, goals, kinds, exits, tools and handbacks, and passes unitplan.py (PASS). The verdict is PASS: no FIRM in the plan or pieces. One FIRM was in a day (day 40) and is in the days report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md section 3, s03-X43 (copy of items.csv stem) | SOFT | content | The stem asks how the "first record" shows both small ones, but in two-sums.md the first record (400 + 110 + 12) has no small ones; they sit in the second record. A child can still answer from the numbers. | Data fix, not a plan edit (the plan must match the item): see below. |
| u03-1.md section 1, MP6 day 42 | SOFT | other | The plan puts MP6 on day 42; s03.md says MP6 develops on day 52 only. Day 42 has the "I exchanged ___ for ___" frame but no part judging it. | Keep; or drop MP6 from day 42 if the owner prefers one place. |
| u03-1.md section 6 days 41, 42, 44 | SOFT | other | 326 + 145 is the model on days 41, 42 and 44; 356 + 287 on days 42, 43 and 44. Reuse reduces the transfer demand of the day 44 Together. | Optional: new numbers for day 44 Together. |

Counts: 0 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: data/plans/math-grade-3/items.csv s03-X43 stem (and plan section 3 copy after): change "how does the first record show both small ones?" to "how does the second record show both small ones, and where does each come from in the first?" Key is unchanged. Optional: s03-P42-2 key says "One ten joins six tens in 475"; fine as is.
For the layer above (s03.md):
- Section 6 error register lists A to F; errors.csv and u03-1.md use G (places a group under the wrong heading, day 40). Add row G to s03.md section 6 (the plan already asks "Register add G").
- Section 3 ends "The last day file's Tomorrow line was unavailable." This is a stray generator note; delete it.
- Goal map rows for days 39 and 42 say "with blocks"; section 8 says "No blocks ... are needed". Reword to "drawn units" (SOFT).
For the layers below: day 40 text told teachers to follow "a column down from 31" on Changing sums, which has one row only (FIRM, fixed; see days report).
Checked / not checked:
- Checked: all keys, wrongs, minutes, floors, handbacks, tools, materials against pieces, safety (no scissors for children; adult cuts), family note English and Spanish, spelling, no em dashes, reserved day 58 operands not used.
- Not checked: art quality (not judged); grade 2 section citations beyond that the files exist.
The read found 0 FIRM in the section. Fixed and re-checked: none needed in plan or pieces.
Checks after fixes: clean (daycheck 0 FAIL; unitplan PASS u03-1; dayshape triage ok).

<!-- read-hashes {"section:math-grade-3:3.1": {"courses/math-grade-3/u03-1/column.md": "0b5ad98bea269367", "courses/math-grade-3/u03-1/cue.md": "0eb8301e32ebca3d", "courses/math-grade-3/u03-1/family.md": "23c18b06c90cc111", "courses/math-grade-3/u03-1/jumps.md": "afe5295f3ce57ee6", "courses/math-grade-3/u03-1/mirror-sums.md": "88258fb365b082c6", "courses/math-grade-3/u03-1/opener.md": "b5e58c472b4ed6ea", "courses/math-grade-3/u03-1/place-chart.md": "207b989b3e8da051", "courses/math-grade-3/u03-1/record.md": "b7f8805c59a5d615", "courses/math-grade-3/u03-1/tables.md": "1f884065bda71af2", "courses/math-grade-3/u03-1/trades.md": "9ef90ae91a1aa7ed", "courses/math-grade-3/u03-1/two-sums.md": "6edd774da72db473", "courses/math-grade-3/u03-1/units.md": "7194a1258e52d221", "docs/courses/math-grade-3/u03-1.md": "385bdb693c0bd080"}} -->
