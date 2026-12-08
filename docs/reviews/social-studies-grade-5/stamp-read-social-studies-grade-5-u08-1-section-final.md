STATUS: PASS
Line: section social-studies-grade-5 8.1 (trusted final read)

Read docs/courses/social-studies-grade-5/u08-1.md in full (days 113 to 116); the section has no pieces yet. E114 to E116 match s08's daily evidence. The South Carolina "March 4" and fugitive-return passages, and Lincoln's 1856 and 1858 dates, are right. One FIRM: day 113 never co-wrote the supporting questions that days.csv and s08 field 2 call for. It only sorted topics. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:73 | FIRM | contradicts days.csv / s08 | Day 113's goal is "write the supporting questions" (s08: co-write questions), but the question board only sorted topics | The class now co-writes s08's three supporting questions, then sorts topics under them |
| u08-1.md:27 | SOFT | ownership | s08's Owner column says "section 8.1" for all items (a placeholder); the sections split them following the daily links | Fix upstream |
| u08-1.md:30 | SOFT | error letter | E113 reuses G (copied details) for preference | Optional own letter |

Counts: 1 FIRM, 2 SOFT.

Items whose printed task or key changed: none
For the layer above: s08 field 5 Owner cells: Q1 reasoning to 8.1; Q2 and Q3 to 8.2; Q1 combined, Q4 and Q6 to 8.3; Q5 and Q7 to 8.4.
For the layers below: Pieces still to make: print masters, X113 to X116 cards, record.

Checked:
- Plan read in full against s08.md (all fields), days.csv rows, DEFAULTS.md, UNIT-PLAN.md section fields, rules and length, AGENTS.md read rules.
- Day minutes summed to 40 on every day; teacher holds and paper path for about 30 children.
- Exits: keys, wrong letters, transfer case, assessed only after teaching; unit assessment ownership against s08 daily evidence links.
- Facts and dates in the plan's exits and teaching lines; sensitivity and safety controls (no reenactment, no disclosure, non-graphic).
- No pieces exist for this section (stamp.py lists the plan only).
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: 1. u08-1.md day 113 Question board: the class co-writes s08's supporting questions before sorting topics.
Checks: unitplan.py check: PASS for this file; plan.py check: no lines naming this file; gate.py --course social-studies-grade-5: 0 failing findings, 0 new orphans, no "changed upstream" line; printday.py and keypages.py check: no FAIL. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:8.1": {"docs/courses/social-studies-grade-5/u08-1.md": "634985eb354e5e7e"}} -->
