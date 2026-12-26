STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:12
RIPPLE: none

Re-read after the fourth set of fixes, against the text as it stands now. The day 135 heartbeat retry (s12-X135e) now asks for the place directly and its key also counts the neck or wrist. The unit plan itself did not change and still fits.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/s12.md:87 | SOFT | Knowledge is asked by half-class after the motor watch, not in the same group visit as the usual one-day check. It fits the minutes. | Optional. Add "Knowledge runs by half-class after the motor watch." |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none

For the lower layers: none

Checked:

- The goal, codes and note of every row in the unit plan day list were compared by script with days.csv in the first read and all matched.
- Scope rows compared: day 134 changed in its marking words only (shown, shown with help, not yet seen). Skill tasks and knowledge prompts agree with the plan. The third and fourth sets of fixes touched no day-list row, code or minute total.
- Unit prompts 1 to 3 match items s12-E1, E2 and E3. "Use the kick we practiced." is now in s12-E1, s12-X127a and s12-X133c.
- Unit item 5 asks "in this unit", so its key stays with the chest. The retry on 135 does not limit the place, so its wider key is right. Error E (the knee) still misses in both.
- Day 134: 2+3+12+8+2+2+1 = 30. Group: 5x20+20 = 120 seconds. Knowledge: 2 x 4 one-minute rounds = 8 minutes.
- Read: the changes, the assessment, marking and day-list parts, the frame row and the scope part for this unit. The rest of the unit plan was not read end to end.

Fixed and re-checked: none.

unitplan.py check: PASS for s12.md.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:12": {"docs/courses/physical-education-grades-k-to-2/s12.md": "679a545c8c818a5f"}} -->
<!-- read-kind delta -->
