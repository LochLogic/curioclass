STATUS: PASS
Line: delta unit:health-grades-k-to-2:6
RIPPLE: none

The change moves item 7, the marking paragraph and the day 29 and day 32 day-list rows to "shown, shown with help, not yet seen", with the middle mark covering a step seen on some tries or only on a successful prompted retry. This fits DEFAULTS.md and the frame, and suits the day 29 to 32 routine record well (repeated snack observations). Day list matches days.csv. Pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s06.md:65 | SOFT | Item 7 look-fors still say "meets both", "meets washing" and "is not yet using their own cup", old-scale words beside the new marks. | Optional: "shown for both", "shown for washing, not yet seen for own cup". |
| docs/courses/health-grades-k-to-2/s06.md:67 | SOFT | "Keep the independent mark; use shown with help ..." can read as two marks for one step. | Optional: "Mark from independent evidence; use shown with help ...". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md scale and frame.md line 74 definition match the changed lines.
- Day list rows 29 to 32 match days.csv field by field.
- Day 32 minutes unchanged (3 + 4 + 7 + 4 + 4 + 3 + 5 = 30).
- "Meets/Misses" in the item table are sample labels, not marks.
Fixed and re-checked: none. unitplan.py check: PASS (not edited).

<!-- read-hashes {"unit:health-grades-k-to-2:6": {"docs/courses/health-grades-k-to-2/s06.md": "30f2ccf156614e4c"}} -->
<!-- read-kind delta -->
