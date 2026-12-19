STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:16
RIPPLE: none

Pure scale switch: the day 179 cue marking (shown at three tries, shown with help at one or two or only after a cue, not yet seen at zero), the day 180 grouping ("those marked shown") and the day 179/180 days.csv rows ("not yet seen" cue). The meaning and grammar hold. The wording agrees with DEFAULTS.md and matches days.csv word for word. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s16.md:79 | SOFT | "(or only after a cue)" allows prompting on a check whose field 5 says the cue guide is not shown during the assessment. That is not a contradiction (a prompted throw is marked down, not met), but the plan does not say when a cue may be given on day 179. | Optional: "or all three only after a spoken cue". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Lines 79, 81, 125 and 126 use the DEFAULTS.md scale. Lines 125 and 126 match the days.csv day 179 and 180 notes and goal word for word.
- The day 179 minutes are unchanged: 2+5+18+3+1+1 = 30, and 6 x (5 x 30 s + 30 s) = 18 min.
- Three-try thresholds (3 / 1 to 2 / 0) still cover every outcome.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:16": {"docs/courses/physical-education-grades-k-to-2/s16.md": "3a7fba8c721d2f15"}} -->
<!-- read-kind delta -->
