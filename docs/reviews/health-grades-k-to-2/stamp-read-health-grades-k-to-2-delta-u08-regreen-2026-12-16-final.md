STATUS: PASS
Line: delta unit:health-grades-k-to-2:8
RIPPLE: none

The change rewrites the marking paragraph (s08.md:87) onto the scale "shown, shown with help, not yet seen" and switches the day 45 response note (s08.md:119) to "not yet seen". On disk, the marking paragraph has a later fix: "Mark shown with help for a step seen on some tries or only on a successful prompted retry". That agrees with frame.md:74 and scope-and-sequence.md:27, and the scale matches DEFAULTS.md. The shortened error-pattern guides A to I still match the section 6 error table and the items. The day 45 row matches days.csv exactly. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s08.md:87 | SOFT | "Note partial work" now overlaps with the middle mark; it reads as an extra note. | none |
| s08.md:87 | SOFT | Terse imperatives ("For D link influence to effect") read clipped but clear. | none |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 45 minutes: 2 + 6 + 4 + 5 + 6 + 2 collect + 5 rehearsal = 30.
- Marking budget: 60 minutes for 30 sheets is 2 minutes a sheet, the same as before.
- Guides A to I map to items 1 to 10 (A to C items 1 to 3, D items 4 and 5, E item 6, F item 7, H item 8, I item 9, G item 10); "the action the seller wants" fits item 8's poster.
- s08.md:119 equals days.csv day 45 (school day 223, Check, goal, codes, note) exactly; the response goes to the year-end respond day (day 56).
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/health-grades-k-to-2/s08.md.

<!-- read-hashes {"unit:health-grades-k-to-2:8": {"docs/courses/health-grades-k-to-2/s08.md": "a985ee3b1d7639db"}} -->
<!-- read-kind delta -->
