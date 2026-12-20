STATUS: PASS
Line: delta unit:social-studies-grade-5:1
RIPPLE: none

The parent diff changes one scope and sequence line, the Sensitivity line, which now also names days 13, 37, 42, 58, 73, 92, 95, 104, 107, 108, 114 to 116, 125 and 143 as carrying "sensitivity read" in their note (added at the final read). This unit holds day 13 (the unit 1 end-of-unit assessment). I checked data/plans/social-studies-grade-5/days.csv: each of those days' note does carry the sensitivity read, so the parent's claim holds for this unit. The node's own copy, the generated "Day list (from days.csv, do not edit)" in docs/courses/social-studies-grade-5/s01.md, predates those notes and leaves them out. That is a lagging generated table, not a fault a teacher or child meets: the production step lives in days.csv and the sensitivity brief, and the plan's field 10 already lists the sensitivity read as still to make. unitplan.py checks only day numbers and kinds in the day list and passes. No other day, code, count or key the node takes from the parent moved. Verdict: PASS with SOFT notes; RIPPLE none.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/s01.md:235 | SOFT | stale generated copy | The "Day list (from days.csv, do not edit)" row for day 13 lacks the note's closing "sensitivity read (docs/pipeline/briefs/sensitivity-read.md) with the unit plan: the unseen sources" that days.csv now holds and the parent now names. The production step lives in days.csv, so no teacher or child is affected. | Regenerate the day list from days.csv with the skeleton tool (never by hand), so the day 13 note ends "...; sensitivity read (docs/pipeline/briefs/sensitivity-read.md) with the unit plan: the unseen sources". |

Counts: 0 FIRM, 1 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:social-studies-grade-5:1": {"docs/courses/social-studies-grade-5/s01.md": "078441ccf8ef30b5"}} -->
