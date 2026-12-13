STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:20

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s20.md:130 | SOFT | "Pass the paper record to grade 3." was cut from Response time. The year-end handoff that the days.csv 480 note requires ("the year's sheet and this unit's record go on to the grade 3 teacher") is still in line 39 ("Day 480 is the last day of the band. Send the paper record to the grade 3 teacher ...") and in the day-list row 480 (line 188), copied word for word. Nothing a layer above requires was lost. | None needed. |

## Fixed and re-checked
None: no FIRM was found. The 480 minutes still add up: 3 + 4 x 5 + 5 + 2 = 30. No minutes, ids, keys, codes or day-list rows changed. `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2` gives `PASS .../s20.md` and `PASS .../u20-1.md`.

## For the layer above
None.

## For the layers below
None.

## Checked / not checked
Checked: the one hunk in context (field 7), the days.csv rows 456 to 480 (the 477 to 480 notes in particular), the grade 3 handoff in lines 39 and 188, and unitplan.py check. Parent diff empty. Not checked: unchanged lines, and frame.md and scope-and-sequence.md (unchanged).

## Late leans
None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:20": {"docs/courses/english-language-development-grades-k-to-2/s20.md": "ca31f2b6ef105072"}} -->
