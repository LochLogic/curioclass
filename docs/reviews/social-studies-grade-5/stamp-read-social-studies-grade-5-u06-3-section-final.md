STATUS: PASS
Line: section social-studies-grade-5 6.3 (trusted final read)

Read docs/courses/social-studies-grade-5/u06-3.md in full (days 87 to 88) against s06.md, days.csv rows 87 to 88 and the course rules. No pieces exist. Dates are right (Constitution's 1812 victories, August 1814 burning, Treaty of Ghent signed December 1814, New Orleans January 1815). As found it FAILED on one contradiction: E87 replaced s06's invented X87 with a historical summary of the very causes taught that day, so the exit stopped being a new case. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3.md:24 | FIRM | contradicts layer above; exit not transfer | X87 rewritten as a British/United States historical summary | Restored s06's invented X87 (a navy blocks trade and seizes sailors; settlers demand governed land) |
| u06-3.md:36 | SOFT | sourcing | Q3c's Native-allies outcome still source to check | Data verifies from a nation's own account |
| u06-3.md:12 | SOFT | sourcing | Tecumseh alliance note awaits a source row | Data adds it |

Counts: 1 FIRM, 2 SOFT.

Items whose printed task or key changed: none.
For the layer above: Owner column: Q3a to Q3c belong to 6.3.
For the layers below: cause and event cards, X88 captions, component records.

Checked:
- Days, goals, codes; E87, E88 against s06; errors J, W, D, Z, M, N, T.
- Sensitivity: no battle enactment, no invented Native participant.
- Minutes 40 per day.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u06-3.md E87: X87 aligned to s06.
Checks: unitplan.py PASS for u06-3.md; plan.py no lines naming the file; gate.py 0 failing findings. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:6.3": {"docs/courses/social-studies-grade-5/u06-3.md": "881e308121bcba83"}} -->
