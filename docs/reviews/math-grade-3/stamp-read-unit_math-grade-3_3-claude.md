STATUS: PASS
Line: delta unit:math-grade-3:3
RIPPLE: none

One line changed in docs/courses/math-grade-3/s03.md (line 71, the Sitting paragraph): the closing exit rule "Future exits use one fresh question with at most two parts, covering the full daily goal" became "Future exits use one fresh ask for one response. Retain separate independent evidence when needed to cover the full daily goal." The parent is unchanged. I read the diff and the whole plan in context, the goal map (lines 75 to 95), "Still to make" (line 139) and the day table, and set the new line against the kit (docs/pipeline/kit/day.txt and data.txt: one ask per stem; a "mark and say why" stem is two items) and the built exits in data/plans/math-grade-3/items.csv. All 19 exits for days 39 to 57 (s03-X39 to s03-X57) are already single items with one ask each, so the change moves the plan up to the rule the days and data already follow; nothing below needs a change. The minutes, the day-58 scoring, the reserved operands and the day-57 formative record in the same paragraph are untouched and still agree. The wording uses US spelling with no em dashes and is fine for a teacher to read. `scripts/unitplan.py check math-grade-3` gives PASS for s03.md. No FIRM fault was found.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/math-grade-3/s03.md:77-95 | SOFT | Several goal-map exit shapes still read as two asks (day 40 "Solve a new addition story and name a table pattern"; 41 and 45 "...and say why"; 44, 51, 54, 57). The new sentence at line 71 settles this: these shapes describe the evidence the day needs, not one stem. The built exits are single asks, so a teacher or child never meets the conflict. A later edit could tighten these shapes to the single ask. | not fixed (SOFT) |
| docs/courses/math-grade-3/s03.md:71 | SOFT | "Retain separate independent evidence" does not say where that evidence comes from (practice record, a spoken check). Tolerable in a plan. | not fixed (SOFT) |

For the layer above: none

Data fixes for the lead: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-3:3": {"docs/courses/math-grade-3/s03.md": "1852a0c03ae403a8"}} -->
