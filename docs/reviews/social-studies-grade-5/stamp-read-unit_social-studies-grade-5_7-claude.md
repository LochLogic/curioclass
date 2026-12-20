STATUS: PASS
Line: delta unit:social-studies-grade-5:7
RIPPLE: none

The parent diff changes one scope and sequence line, the Sensitivity line, which now also names days 13, 37, 42, 58, 73, 92, 95, 104, 107, 108, 114 to 116, 125 and 143 as carrying "sensitivity read" in their note (added at the final read). This unit holds days 104, 107 and 108. I checked data/plans/social-studies-grade-5/days.csv: each of those days' note does carry the sensitivity read, so the parent's claim holds for this unit. The node's own copy, the generated "Day list (from days.csv, do not edit)" in docs/courses/social-studies-grade-5/s07.md, predates those notes and leaves them out. That is a lagging generated table, not a fault a teacher or child meets: the production step lives in days.csv and the sensitivity brief, and the plan's field 10 already lists the sensitivity read as still to make. unitplan.py checks only day numbers and kinds in the day list and passes. No other day, code, count or key the node takes from the parent moved. Verdict: PASS with SOFT notes; RIPPLE none.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/s07.md:254 | SOFT | stale generated copy | Day list row 104 lacks days.csv's "; sensitivity read ... with the unit plan: Native content; removal from the nations' own pages". | Regenerate the day list from days.csv (not by hand). |
| docs/courses/social-studies-grade-5/s07.md:257 | SOFT | stale generated copy | Day list row 107 lacks "; sensitivity read ... with the unit plan: hard history". | Regenerate the day list from days.csv (not by hand). |
| docs/courses/social-studies-grade-5/s07.md:258 | SOFT | stale generated copy | Day list row 108 lacks "; sensitivity read ... with the unit plan: Douglass's account of enslavement". | Regenerate the day list from days.csv (not by hand). |

Counts: 0 FIRM, 3 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:social-studies-grade-5:7": {"docs/courses/social-studies-grade-5/s07.md": "8ef6f8597d9679bc"}} -->
