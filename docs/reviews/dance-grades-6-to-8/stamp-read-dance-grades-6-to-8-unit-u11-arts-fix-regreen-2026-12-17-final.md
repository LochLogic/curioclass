STATUS: PASS
Line: delta unit:dance-grades-6-to-8:11
RIPPLE: none

The unit plan did not change (empty diff). The parent change is in days.csv rows 46, 49, 50, 72 to 82 (section 5.1 to 5.2), 115, 129, 132, 147 and 178, and in scope-and-sequence.md (unit 4 arc, unit 5 calendar with sections 5.1 and 5.2, unit 9 arc and dropped candidate, unit 10 candidate line, candidate table). None of these rows or lines belongs to this unit (days 163 to 176, section 11.1), and its unit 5 retrieval (day 165) names unit 5 without a section; its unit 9 safety rules (no lifts, contact by agreement, floor rule) are untouched by day 129 dropping the second site dance; its unit 10 retrieval (day 170) is untouched by day 147 adding the Grand Union performance date. The unit's Day list still matches its days.csv rows word for word. Verdict: PASS, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | | |

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Every changed days.csv row and scope line in parent_diff, field by field; none falls in this unit's days or section.
- Grep of s11.md for every changed name, day, section and candidate (Green Table, Sogdiana, Dance Theatre of Harlem, 5.1/5.2, Weave, Juice, site dance, Latin America, Grand Union, Charleston, day 46, day 129): no dependent line, or the dependent line is unaffected as stated above.
- This unit's days.csv rows: day numbers, unit and section match the plan; every goal text appears verbatim in s11.md.
Fixed and re-checked: none. unitplan.py check: PASS (read only, no file changed).

<!-- read-hashes {"unit:dance-grades-6-to-8:11": {"docs/courses/dance-grades-6-to-8/s11.md": "9c12638e2bbb183e"}} -->
<!-- read-kind delta -->
