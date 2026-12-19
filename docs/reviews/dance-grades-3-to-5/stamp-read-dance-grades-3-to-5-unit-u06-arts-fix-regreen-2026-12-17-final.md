STATUS: PASS
Line: delta unit:dance-grades-3-to-5:6
RIPPLE: none

Only the day 86 row of the Day list changed: the sensitivity note now allows a reference-work page with South African Tourism's page as the fallback. It matches days.csv row 86 word for word and the frame's unit 6 row, and the unit's Works and Sources already use the South African Tourism page. No item, minute or code moved. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s06.md Works studied, gumboot | SOFT | The gumboot piece by a named living group is still "to be named" (listed under Still to make); unchanged by this delta and allowed as an open make item. | none |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- s06 day 86 row equals days.csv row 86 goal and note exactly.
- Frame unit 6 row names South African Tourism's page as the fallback; s06 field 10 links https://www.southafrica.net/... and its sensitivity read starts there.
- `python -X utf8 scripts/unitplan.py check dance-grades-3-to-5`: s06, s07, s08, s09, s11 PASS; `sequence.py check` and `plan.py check`: 0 failures.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:6": {"docs/courses/dance-grades-3-to-5/s06.md": "01e968c4b3a2a8ac"}} -->
<!-- read-kind delta -->
