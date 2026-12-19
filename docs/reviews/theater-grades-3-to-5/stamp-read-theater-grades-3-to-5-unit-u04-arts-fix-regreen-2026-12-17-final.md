STATUS: PASS
Line: delta unit:theater-grades-3-to-5:4
RIPPLE: none

Unit 4's own text is unchanged. The new scope sentence says unit 4's retelling leaves out the Grimms' attack on the robber, so it needs no content note. s04 says no content note is needed, the robbers are chased off by noise and a scare played by the teacher or chairs, and no student plays being hurt; nothing in s04 describes the animals scratching, biting or kicking the robber. Agrees. PASS.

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
- s04.md:21, 58, 81, 104, 105: robbers scared off by noise toward chairs or the teacher; no attack in the retelling; no content note stated, matching scope.
- grep for scratch/kick/bite/claw/attack: no hits.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:theater-grades-3-to-5:4": {"docs/courses/theater-grades-3-to-5/s04.md": "70215bd4bfac1021"}} -->
<!-- read-kind delta -->
