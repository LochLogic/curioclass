STATUS: PASS
Line: delta unit:theater-grades-3-to-5:2
RIPPLE: none

Unit 2's own text is unchanged. The only changed line above that touches it is the new scope sentence naming content notes for units 3, 6 and 12 only; s02 states no content note is needed (Sensitive ground and the family letter, English and Spanish), which agrees. Kyogen stays in the scope sensitivity list for unit 2. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | | |

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- parent_diff (identical for all five nodes) changes days.csv rows 1, 37, 71, 103, 145, 169, 183 (units 1, 3, 5, 7, 10, 11, 12) and scope-and-sequence.md lines 55 to 59 (sensitivity list, new content-note sentence) and the unit 12 arc; no changed days.csv row belongs to this unit, so its Day list quotes are untouched.
- grep of the unit for every changed name (Scala, Holder, wayang/dalang, FastHorse, Mummenschanz, Laedza, Rhodopis, Zuni): no hits, so nothing in it quotes a changed fact.
- unitplan.py check theater-grades-3-to-5: all twelve files PASS (no edits made).
- s02.md:22, 118, 120: no content note, matching scope's list of units 3, 6, 12.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:theater-grades-3-to-5:2": {"docs/courses/theater-grades-3-to-5/s02.md": "cc389da9c7445091"}} -->
<!-- read-kind delta -->
