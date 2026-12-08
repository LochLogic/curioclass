STATUS: PASS
Line: section social-studies-grade-5 7.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u07-1.md in full (days 97 to 99); the section has no pieces yet. As found it had two FIRM faults: day 97 never co-wrote the supporting questions that the days.csv goal and s07 field 2 call for, yet E97 asks each child to write one; and its scale applied "throughout this unit", which included day 111, where s07 field 7 marks each idea 1 or 0. Both are fixed in the plan. Days, codes, minutes, exits and facts otherwise agree with the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-1.md:63 | FIRM | layer above / untaught | Day 97 sorted evidence needs and said "not whole supporting questions", but the days.csv goal says "write the supporting questions together" (s07 field 2 says co-write them), and E97 then asks for a supporting question that was never modeled | Hook now has the class co-write s07's three supporting questions on the question board, and the teacher models one investigable question |
| u07-1.md:24 | FIRM | contradicts layer above | "One scale ... throughout this unit" (shown / with help / not yet) covered day 111, but s07 field 7 marks each idea 1 or 0 | Scale now applies to exits; day 111 is marked 1 or 0 per required idea as s07 field 7 sets |
| u07-1.md:22 | SOFT | ownership | The section takes Q1b and leaves Q1a to 7.2, but s07's Owner column says "section 7.1" for every item (a placeholder). The section follows s07's daily evidence links | Fix the Owner cells upstream (see below) |
| u07-1.md:27 | SOFT | error letter | E97 reuses H (an argument error) for unsupported importance | Optional: give the error its own letter |
| u07-1.md:64 | SOFT | layer above routing | s07 routes a retrieval miss to five minutes on day 98; the section repairs it on 97, and 98 repairs E97 | Name the retrieval miss as a candidate priority in day 98's repair |
| u07-1.md:26 | SOFT | one ask | E97 and E98 each have two asks | None required |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: s07 field 5: Owner cells all read "section 7.1". Set Q1b to 7.1; Q1a, Q1c, Q1d, Q1e, Q2a and Q2b to 7.2; Q3 to 7.3; Q4a, Q4b, Q5 and Q6 to 7.4 (this matches s07's daily evidence links). s07 field 5 map note and field 10: Northern Unfreedom's abolition dates are in note 40, not note 39 (checked on the NPS page).
For the layers below: Pieces still to make: source cards, X97 to X99 cards, map layers, the private record.

Checked:
- Plan read in full against s07.md (all fields), days.csv rows, DEFAULTS.md, UNIT-PLAN.md section fields, rules and length, AGENTS.md read rules.
- Day minutes summed to 40 on every day; teacher holds and paper path for about 30 children.
- Exits: keys, wrong letters, transfer case, assessed only after teaching; unit assessment ownership against s07 daily evidence links.
- Facts and dates in the plan's exits and teaching lines; sensitivity and safety controls (no reenactment, no disclosure, non-graphic).
- No pieces exist for this section (stamp.py lists the plan only).
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked: 1. u07-1.md day 97 Hook: the class co-writes s07's supporting questions and the teacher models one.
2. u07-1.md section 3: the three-level scale is for exits only; day 111 is marked 1 or 0 per idea (s07 field 7).
Checks: unitplan.py check: PASS for this file; plan.py check: no lines naming this file; gate.py --course social-studies-grade-5: 0 failing findings, 0 new orphans, no "changed upstream" line; printday.py and keypages.py check: no FAIL. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:7.1": {"docs/courses/social-studies-grade-5/u07-1.md": "9012d02983ee4213"}} -->
