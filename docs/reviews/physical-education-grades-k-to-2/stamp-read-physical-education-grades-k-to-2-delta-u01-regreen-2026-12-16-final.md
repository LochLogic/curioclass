STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:1
RIPPLE: none

The change switches the marking scale to "shown, shown with help, not yet seen" in the Marking paragraph, the day 13 paragraph and the day list (which matches days.csv row for row), and adds a day 10 observation row for ~SHAPE.S1.2.1. The new Marking sentence keeps its meaning (shown with help covers partial or prompted, as frame.md and DEFAULTS.md define it). The day 10 row agrees with the indicator table ("Day 10 station watch"), the days.csv codes for day 10 and the section plan (two waves of five at 40 seconds in On your own's last two minutes). Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s01.md:39 | SOFT | Item 5 sits above items 1 to 4 and is numbered 5, so the table reads out of order. | Move the row below the day 12 rows, or say why it leads. |
| s01.md:39 | SOFT | "see up to ten children not yet seen" does not say the two waves of five at 40 seconds in the last two minutes (the section plan says it). | Add "two waves of five at 40 seconds". |
| s01.md:39 | SOFT | "Record with help or not yet seen" clips the mark name "shown with help". | "Record shown with help or not yet seen". |
| s01.md:84 | SOFT | "shown with help when begun or prompted again (partial or prompted)" says the same thing twice. | Drop the parenthesis. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day list rows 1 to 13 match days.csv exactly (school day, kind, goal, codes, note), including the new scale wording on days 2, 11, 12 and 13.
- The Marking scale matches DEFAULTS.md ("shown, shown with help, not yet seen") and frame.md (the middle mark covers partial and prompted).
- Day 10 observation: two waves of five at 40 seconds = 80 seconds, inside the last two minutes of the 5-minute On your own (3-minute repair + 2 minutes), with one adult seeing one wave at a time (u01-1 day 10). ~S1.2.1 is taught on days 4 to 9 before it is observed, and nothing is graded.
- Days 11 and 12: 2+3+4+16+2+2+1 = 30 minutes; focus 9 + 7 = 16; 5 children x 30 seconds + 30 seconds = 3 minutes a group x 3 = 9 minutes.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:1": {"docs/courses/physical-education-grades-k-to-2/s01.md": "be939ca5fce95dd0"}} -->
<!-- read-kind delta -->
