STATUS: PASS
Line: delta unit:health-grades-k-to-2:7
RIPPLE: none

The change rewords the section 7 marking rule (middle mark for a step seen on some tries or only on a successful prompted retry) and the day 38 day-list row ("not yet seen"). Both agree with DEFAULTS.md and the frame; the day list matches days.csv. Nothing else depends on the change. Pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s07.md:96 | SOFT | "Keep the independent mark; use shown with help ..." can read as two marks for one step. | Optional rewording. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Scale words match DEFAULTS.md line 11 and frame.md line 74.
- Day list rows 33 to 38 match days.csv field by field.
- Marking time and hearing arithmetic untouched by the change (75 s per hearing, ten on day 37, eight on day 38, twelve in the classroom routine).
Fixed and re-checked: none. unitplan.py check: PASS (not edited).

<!-- read-hashes {"unit:health-grades-k-to-2:7": {"docs/courses/health-grades-k-to-2/s07.md": "3d6db457deed79f1"}} -->
<!-- read-kind delta -->
