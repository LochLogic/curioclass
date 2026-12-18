STATUS: PASS
Line: delta unit:health-grades-k-to-2:13
RIPPLE: none

The change rewords the section 7 marking rule (shown with help for a step seen on some tries or only on a successful prompted retry) and the day 66 day-list row ("not yet seen"). Both agree with DEFAULTS.md and the frame; the day list matches days.csv. Pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s13.md:111 | SOFT | "Note partial work" beside a middle mark that covers "some tries" leaves partial work on a single try slightly unclear. | Optional clarification. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Scale words match DEFAULTS.md line 11 and frame.md line 74.
- Day list rows 62 to 66 match days.csv field by field.
- Day 68 response minutes untouched: 4 + 6 + 14 + 4 + 2 = 30.
Fixed and re-checked: none. unitplan.py check: PASS (not edited).

<!-- read-hashes {"unit:health-grades-k-to-2:13": {"docs/courses/health-grades-k-to-2/s13.md": "106af6f447dec8df"}} -->
<!-- read-kind delta -->
