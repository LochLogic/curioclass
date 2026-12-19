STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:5
RIPPLE: none

The change switches the scale in the day 46 baseline line, the record line for items 4 to 6 and the day 57 and 58 day-list notes. It also rewrites the day 49 closure-guide row so that contact, lane direction and the child's tally are recorded separately, with a worked example (one hit down the lane, one off line, one miss = two contacts, one in-lane send, child marks two). The example adds up, and it agrees with the day 49 goal-map exit (three turns, private tally) and the miss column. The day list matches days.csv. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s05.md:100 | SOFT | The day 49 "Look-for" cell now holds a recording instruction, unlike the other rows' cue names. | "Contact counted honestly (contact, lane and tally recorded separately)". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 49 example: 1 lane hit + 1 off-line hit = 2 contacts, 1 in-lane send; the miss example (3 swings beside the ball counted as 3) is consistent.
- The scale wording for items 4 to 6 ("begins the cue or needs a new prompt" as the middle mark) matches frame.md's partial-or-prompted definition.
- Day list rows 46 to 59 match days.csv exactly.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:5": {"docs/courses/physical-education-grades-k-to-2/s05.md": "5c8e436ce4e2678b"}} -->
<!-- read-kind delta -->
