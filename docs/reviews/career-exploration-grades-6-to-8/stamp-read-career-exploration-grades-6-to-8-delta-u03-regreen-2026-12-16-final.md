STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:3
RIPPLE: none

Two rows changed in s03.md. Item 8 (ALL2.K5, ALL1.K7) now gives two invented notices with no route names: A describes paid supervised shifts with related coursework under one agreement; B is a college program awarding an associate degree after four full-time semesters. Students must name each route (apprenticeship; two-year study, worked out from four semesters) and tie it to its school result. The day 40 exit now gives clinic timing data (van at 8 a.m., ten-minute delivery, receiving 8 to 11, entrance busy 8 to 9) and asks how a delivery change protects access. The parent diff is empty. The current file matches the JSON's "+" side. Both rows are sound: the item can no longer be answered by copying a label, its key is correct, and the exit is answerable from the data given.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s03.md:105 | SOFT | "Leave both route labels blank." sits in the look-fors column, but it is an instruction for printing the item, not something to look for. | Optional: move it into the prompt or the note above the table. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Item 8 key: four full-time semesters = two years, so "two-year degree" is right. Notice A is an apprenticeship (paid work plus related instruction under one agreement). Both routes are taught before day 44: apprenticeship on day 35 (its exit is "paid apprenticeship") and the seven routes, including two-year study, on day 41. The C miss is unchanged.
- Item 8 still matches days.csv day 44 ("ALL2.K5 and ALL1.K7 (two routes compared, unranked)").
- Day 40 exit: the 9:30 sample falls inside receiving hours (8 to 11) and outside the 8 to 9 rush, and the ten-minute delivery ends by 9:40. It matches the days.csv day 40 goal (effects list, propose one change for a better effect) and practice 11.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:3": {"docs/courses/career-exploration-grades-6-to-8/s03.md": "fef49a1651b07d0b"}} -->
<!-- read-kind delta -->
