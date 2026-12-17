STATUS: PASS
Line: delta unit:dance-grades-6-to-8:1
RIPPLE: none

The unit plan did not change (empty diff). The parent change is in days.csv rows 46, 49, 50, 72 to 82 (section 5.1 to 5.2), 115, 129, 132, 147 and 178, and in scope-and-sequence.md (unit 4 arc, unit 5 calendar with sections 5.1 and 5.2, unit 9 arc and dropped candidate, unit 10 candidate line, candidate table). None of these rows or lines belongs to this unit (days 1 to 18, section 1.1), and no line of it names units 3, 4, 5, 8, 9, 10 or 12 or their works; its Latin America range line (vals criollo, day 3) is its own and unaffected by the dropped unit 9 candidate. The unit's Day list still matches its days.csv rows word for word. Verdict: PASS, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | | |

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Every changed days.csv row and scope line in parent_diff, field by field; none falls in this unit's days or section.
- Grep of s01.md for every changed name, day, section and candidate (Green Table, Sogdiana, Dance Theatre of Harlem, 5.1/5.2, Weave, Juice, site dance, Latin America, Grand Union, Charleston, day 46, day 129): no dependent line, or the dependent line is unaffected as stated above.
- This unit's days.csv rows: day numbers, unit and section match the plan; every goal text appears verbatim in s01.md.
Fixed and re-checked: none. unitplan.py check: PASS (read only, no file changed).

<!-- read-hashes {"unit:dance-grades-6-to-8:1": {"docs/courses/dance-grades-6-to-8/s01.md": "ad8c3cb204a7b03a"}} -->
<!-- read-kind delta -->
