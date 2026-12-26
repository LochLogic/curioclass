STATUS: PASS
Line: delta unit:career-pathways-grades-9-to-12:1
RIPPLE: yes (u01-1.md line 28, the Readiness 2 shape line, reads "Avoid four-label retrieval", but s01 readiness item 2 is now a four-field caption: amount, year, unit, occupation and area. The section reader should align that shape note up to the plan.)

The Codex plan-fix changed only s01.md and the parent is unchanged. It reworded readiness item 2 into a four-field wage caption. It turned assessment items 3, 6, 7, 8, 10 and 11 into question stems with named answer fields; item 10 is now a correction of a clinic flyer and item 11 is a blank six-step record with the weighted workings shown in the key. It also rewrote the goal-map exit shapes for days 2 and 8. Look-fors, Meets and Miss examples and error letters stayed the same. I read the full diff and each changed row in context. Then I checked each change against its keys, the error register, the day list from days.csv, the u01-1 exits (E2 on line 58 and E8 on line 98) and the day 11 minutes. The keys still match the new stems. The item 11 arithmetic is right (3 × 4 + 1 × 2 = 14; 1 × 4 + 4 × 2 = 12; unweighted 4 against 5 gives error P). The fields in item 8 still contain the six-step record that Miss (L) lacks. The new day 8 shape ("Rule on a nomination using task fit and a disputed vote count") matches E8, and the new day 2 shape matches the day 2 goal and E2. Error letters A, N, O, P and Q are still used correctly, and the 20 unseen-item minutes on day 11 are unchanged. The text has no em dashes and no product names, and it uses US spelling. `scripts/unitplan.py check career-pathways-grades-9-to-12` passes for every page. Verdict: PASS. No FIRM was found and no file was edited.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/career-pathways-grades-9-to-12/u01-1.md:28 | SOFT (lower layer, ripple) | The Readiness 2 shape says "Avoid four-label retrieval", but s01:48 item 2 now prints four labelled fields | not fixed (another reader's node; the lower page aligns up) |
| docs/courses/career-pathways-grades-9-to-12/s01.md:89 | SOFT | The day 2 exit shape says "in a private goal pair", but E2 (u01-1:58) is an invented, non-private goal pair. This wording comes from before the fix | not fixed (taste) |
| docs/courses/career-pathways-grades-9-to-12/s01.md:76 | SOFT | Item 7's fields leave out the revised course-plan line itself. The stem asks for it ("What revision ... follows") and the Meets example has it | not fixed (taste) |

For the layer above: none

Data fixes for the lead: none

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:career-pathways-grades-9-to-12:1": {"docs/courses/career-pathways-grades-9-to-12/s01.md": "3e53695b79b17b03"}} -->
