STATUS: PASS
RIPPLE: none

delta unit:social-studies-grade-5:6

The diff in docs/courses/social-studies-grade-5/s06.md has three changes. The D1.1 line now reads "practiced (day 80 exit), not assessed". The Owner column of the day 95 table changed from "section 6.1" on every row to each code's own section. The marking time went from three to four minutes per student. The parent diff only adds days to the scope's sensitivity list; days 92 and 95 already carry their notes. No FIRM found.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| docs/courses/social-studies-grade-5/s06.md:20 | SOFT | "(Lemay, 2026-12-18, as unit 5)" puts a person's name and date in a plan page. s05.md:20 does the same, so it is consistent with the course, but a teacher-facing copy should not carry it. | Optional: `Practiced (day 80 exit), not assessed in this unit, as in unit 5.` Keep the attribution in the decision log. |

## For the layer above

None. Day 95's codes (days.csv) do not list D1.1, and the scope's unit 6 codes do not either, so "not assessed in this unit" matches both.

## For the layers below

None. Item s06-X80 (exit, D1.1.3-5, part importance, day 80) exists and matches the day 80 exit at s06.md:107.

## Checked and not checked

Checked:
- The Owner column against days.csv. Each owner is the last section that teaches the code, the same rule s07.md and s05.md use:
  - MA.5.T4.1: days 81 to 83, last day 83 is in 6.2.
  - MA.5.T4.2: 6.2.
  - MA.5.T4.3, 3a, 3b: days 87 to 88, 6.3.
  - MA.5.T4.4, D2.Eco.6, 8, 13 and D2.Geo.11: days 89 to 93, 6.4.
  - D2.His.16 and D4.1: day 94, 6.5.
  All correct.
- Marking: 4 x 30 = 120. The day 96 response still totals 40 minutes (5 + 30 + 5).
- s06.md:14 (the hook) still frames D1.1 as practice.
- `scripts/unitplan.py check social-studies-grade-5`: PASS.

Not checked: rows of the table outside the Owner cells (their text did not change).

## Fixed and re-checked

Nothing fixed.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-5:6": {"docs/courses/social-studies-grade-5/s06.md": "67130f2a0dc218a0"}} -->
