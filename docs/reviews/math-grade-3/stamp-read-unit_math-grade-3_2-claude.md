STATUS: PASS
Line: delta unit:math-grade-3:2
RIPPLE: none

One line changed in docs/courses/math-grade-3/s02.md (field 10, "Still to make", line 135); the parent did not change. The old rule, "one question with at most two parts, using a fresh figure to measure the whole daily goal", became "one ask for one response on a fresh figure. Capture the full goal with labeled work and retain any distinct independent evidence separately." I read the change in context against the rest of the plan and against the exit and item rules in docs/pipeline/kits/unit-read.md (check 3: each exit and check item is one ask on a new case) and docs/pipeline/briefs/section-write.md (rule 7: an exit asks one thing). The new wording follows those rules more closely than the old two-part allowance did. It does not conflict with the goal map in field 5. Exits like day 32 (solve and sketch), day 35 (find the area by cutting two ways) and day 36 (find a missing side, then the area) still work as one ask ("find the area") whose labeled work shows the full goal. The section 2.3 plan's exit shapes (u02-3.md lines 42 to 48) already follow that pattern, so nothing below needs another look. The minutes, days, codes, items and returns are unchanged. The line has no em dashes, uses US spelling and names no products. `python -X utf8 scripts/unitplan.py check math-grade-3` passes for s02.md and u02-1 to u02-3. Verdict: PASS.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/math-grade-3/s02.md:135 | SOFT | "retain any distinct independent evidence separately" is vague for a teacher. It does not say which evidence it means (for example, a component that cannot be seen in the single response) or where to keep it (the record sheet). A plainer version: "record any separate component on the record sheet". | not fixed (SOFT) |

For the layer above: none

Data fixes for the lead: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:math-grade-3:2": {"docs/courses/math-grade-3/s02.md": "25c05b039b298302"}} -->
