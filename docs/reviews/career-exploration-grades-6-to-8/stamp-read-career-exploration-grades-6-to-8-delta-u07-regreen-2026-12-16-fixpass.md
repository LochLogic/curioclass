STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:7
RIPPLE: none

Three lines changed in s07.md: the day 91 closing claim now runs in each student's chosen sub-cluster with the trail-map print rule for the mapping packet only (now matching days.csv day 91, "one task from my chosen sub-cluster"), the readiness repair names the second meeting (86, or 88 in eight meetings), and the day 93 intro adds a private check that S3 has a verified school and state program pair for the student's plan job, holding S3 pending otherwise. Meeting counts match scope-and-sequence, and the S3 procedure keeps the item keyed to real lists without scoring missing coverage against the student. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/career-exploration-grades-6-to-8/s07.md:12 | SOFT | "the chosen branch" is not defined in the unit plan (the section plan uses it for the chosen sub-cluster packet). | "in the student's chosen sub-cluster". |
| docs/courses/career-exploration-grades-6-to-8/s07.md:32 | SOFT | In eight meetings the repair runs on 88 (skill day), but flagged students' peers "trace a course entry", course work that sits on 89 and 91 on that path. | "while others start the day's task". |
| docs/courses/career-exploration-grades-6-to-8/s07.md:36 | SOFT | The S3 paragraph is long procedure for a unit plan ("the owner rules on documented absence" leaves "owner" undefined). | Name the decider, e.g. "the course lead". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Two-session path folds 85 into 87 and 86 into 89 and 91 (scope-and-sequence unit 7), so meetings are 87, 88, ...: 88 is the second; the 86-session year folds nothing in unit 7, so 86 is the second. days.csv day 86 holds the ten-minute reteach.
- Repair 5 + 5 = 10 minutes; threshold more than ten of thirty unchanged.
- Day 91 change agrees with days.csv day 91 (task from the chosen sub-cluster's template); portfolio rubric's mapmaking example still applies to the mapping packet.
- S3 (ALL2.K6) is taught on day 86 from the school's and state's lists (days.csv); the new text keys it to the actual dated guide, consistent with days.csv ("course choices come from the school's own guide") and the frame's no-invented-offerings stance. Day 93 minutes unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (s07.md, unchanged).

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:7": {"docs/courses/career-exploration-grades-6-to-8/s07.md": "ce0e9c753ad9b705"}} -->
<!-- read-kind delta -->
