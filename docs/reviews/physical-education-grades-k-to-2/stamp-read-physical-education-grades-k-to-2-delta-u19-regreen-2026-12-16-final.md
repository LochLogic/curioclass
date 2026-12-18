STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:19
RIPPLE: none

The scale switches in the day 204 baseline, the field 5 marking rule (the middle mark now "incomplete or prompted", as DEFAULTS.md and frame.md:68 intend), the day 212 groups and the day list row 211. Item 2 now asks safety and fairness as two separate oral questions. Field 3 now says SEL unit 13 is planned only and has the teacher model who a rule helps. The current day 211 schedule (a fix pass changed it from the JSON) has the child hit, park the bat and answer both prompts quietly in a 30-second turn while the rest of the group marches out of earshot. Unfinished answers go to closure with bats down. The arithmetic holds. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s19.md:15 | SOFT | "SEL unit 13 is planned only" sits under "Strong handoffs", which reads oddly. | Could move it to the weak-handoff sentence. |
| s19.md:65 | SOFT | A 30-second turn holding a hit, the bat park and two spoken reasons is tight. Closure catches any overflow. | Optional. |
| s19.md:65 | SOFT | "Mark the two reasons separately" repeats the field 5 intent but doesn't say how the two reasons roll into the one knowledge mark. | Optional. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 211: 2 + 3 + 3 + 18 + 2 + 2 = 30. Each visit is 5 x 30 + 30 = 180 s, and six visits = 18 minutes. One adult hears one child at a time.
- Safety holds during the check: the other groups march outside the lanes and no one else swings.
- The scale matches DEFAULTS.md, frame.md:68 and scope:51. The day 212 groups cover all three marks. Day list row 211 matches days.csv.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:19": {"docs/courses/physical-education-grades-k-to-2/s19.md": "2abb6667210b9b4a"}} -->
<!-- read-kind delta -->
