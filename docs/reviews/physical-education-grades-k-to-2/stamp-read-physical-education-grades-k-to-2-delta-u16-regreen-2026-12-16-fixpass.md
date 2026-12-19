STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:16
RIPPLE: none

The change is a scale-wording switch only. The day 179 cue marks become shown (three tries), shown with help (one or two, or only after a cue) and not yet seen (zero). Day 180 and the days rows for 179 and 180 now use the same words. The meaning matches DEFAULTS.md and the K to 2 middle-mark rule in frame.md and scope-and-sequence.md, and the rows match days.csv rows 179 and 180, including the "not yet seen" cue. No FIRM. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s16.md:79 | SOFT | "the same scale for all, some or none of the look-fors" does not say which mark goes with which. The order implies shown, shown with help, not yet seen. | Optional: "(shown for all, shown with help for some, not yet seen for none)". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 179 minutes: 2+5+18+3+1+1 = 30. Per group: 5 x 30 s + 30 s = 180 s, and 6 x 3 min = 18. Day 180 minutes: 2+5+18+3+1+1 = 30.
- The scale matches DEFAULTS.md:11, frame.md:68 and scope-and-sequence.md:51. days.csv row 179 (Check, SHAPE.S1.2.9; SHAPE.S4.2.6, school day 358) and row 180 ("not yet seen" cue) match the unit's rows.
Fixed and re-checked: none. unitplan.py check: PASS (s16.md, no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:16": {"docs/courses/physical-education-grades-k-to-2/s16.md": "3a7fba8c721d2f15"}} -->
<!-- read-kind delta -->
