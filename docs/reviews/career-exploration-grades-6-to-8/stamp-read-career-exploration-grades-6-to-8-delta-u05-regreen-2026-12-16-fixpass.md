STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:5
RIPPLE: none

Two lines changed in s05.md: the readiness repair now names the second meeting on each path (60 on the full and 86-session years, 62 on the seven-meeting path) and places it in On your own on 60, and the private item 8 prompt now asks students to explain how one learning experience changed their self-view. The meeting counts match scope-and-sequence's folds, the repair fits a named part, and item 8's look-for is unchanged. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/career-exploration-grades-6-to-8/s05.md:41 | SOFT | "(60, including the 86-session year)" is awkward. | "(60 on the full and 86-session years)". |
| docs/courses/career-exploration-grades-6-to-8/s05.md:41 | SOFT | On 62 (seven meetings) the repair opens the day, while days.csv day 62 says the day opens with percent retrieval; the unchanged shorter-path line 94 already orders repair then retrieval, so this is only a note for the section plan. | none needed here. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Two-session path keeps 59, 62, 63, 65 to 68 (line 6 and scope-and-sequence unit 5 folds), so 62 is the second meeting; 86-session year folds 61 into 59 and 64 into 63 only, so 60 stays the second meeting; full year 60. days.csv day 60 note holds the ten-minute reteach.
- Day 60 is Understanding with On your own at least 11 minutes (DEFAULTS), so ten minutes of small group there fits; shorter-path line 94 gives 10 minutes on 62 for the repair.
- 10 of 30 threshold and 5 + 5 split unchanged.
- Item 8 still private, teacher only, scored only for a reason; ALL2.K2 taught on 60 (days.csv).
Fixed and re-checked: none. unitplan.py check: PASS (s05.md, unchanged).

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:5": {"docs/courses/career-exploration-grades-6-to-8/s05.md": "f34f6f3048e5b5dd"}} -->
<!-- read-kind delta -->
