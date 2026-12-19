STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:3
RIPPLE: none

Two lines changed in s03.md: assessment item 8 now gives two unlabeled invented notices (a paid supervised work-plus-coursework agreement, and an associate degree over four full-time semesters) and asks students to name each route, and the day 40 exit now gives a timed clinic-entrance case. Both keys are right, the item now needs the skill (the route names are withheld), and the exit is a fresh transfer case for practice 11. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/career-exploration-grades-6-to-8/s03.md:105 | SOFT | "Leave both route labels blank" is a printing instruction sitting in the look-fors cell. | Move it to the prompt cell as "(print without route labels)". |
| docs/courses/career-exploration-grades-6-to-8/s03.md:135 | SOFT | Day 40 exit key accepts 9:30; any slot from 9:00 to 10:50 works, worth saying so markers accept it. | "e.g., 9:30 (any slot from 9 to 10:50)". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Item 8 A describes an apprenticeship (paid work under supervision plus related instruction under one agreement), taught on day 35 (goal map) and day 41; B: four full-time semesters = two years, an associate degree; key "two-year degree" correct.
- ALL1.K7 still requires linking the stated school result (algebra, lab science) to each route; ALL2.K5 requires naming the route, now not given in the notice, so not gameable.
- Day 40 exit: receiving 8 to 11, busy 8 to 9, ten-minute delivery; 9:30 keeps the entrance clear and fits receiving hours. Codes and day kinds unchanged against days.csv.
Fixed and re-checked: none. unitplan.py check: PASS (s03.md, unchanged).

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:3": {"docs/courses/career-exploration-grades-6-to-8/s03.md": "fef49a1651b07d0b"}} -->
<!-- read-kind delta -->
