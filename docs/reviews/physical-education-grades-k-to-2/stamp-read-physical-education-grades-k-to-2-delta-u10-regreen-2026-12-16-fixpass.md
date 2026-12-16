STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:10
RIPPLE: none

The diff switches the marking in field 7 to shown (unaided), shown with help (partial or prompted), not yet seen, and records accuracy and form separately. The kindergarten handoffs are now marked "(planned only)", and the plan adds "retrieve, demonstrate and retry each routine before relying on it". The skill bar (three catchable sends with the cues) is unchanged and agrees with days.csv row 110 ("three of five"). The scale matches DEFAULTS.md and days.csv rows 110 and 111. No FIRM.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s10.md:93 | SOFT | The old rule for a partial skill (accuracy or form alone) is gone. The item-level mark when only accuracy or only form is shown is now implied, not stated. | Optional: "accuracy or form alone is shown with help". |
| s10.md:25 | SOFT | "Strong handoffs (planned only)" reads oddly. The hedge is right, but "strong" and "planned only" sit awkwardly together. | none |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Assessment-day timing is unchanged: 3+3+4+17+2+1 = 30. Groups: 5 x (24+6) + 30 = 180 s, x 3 = 9 min.
- The scale matches DEFAULTS.md, frame.md line 68 and days.csv rows 110 and 111.
- Line 18 ("Kindergarten unit 3 covers rolling and catching (planned only)") agrees with line 25 and the line 35 retrieval.
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s10.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:10": {"docs/courses/physical-education-grades-k-to-2/s10.md": "304063c459655f5a"}} -->
<!-- read-kind delta -->
