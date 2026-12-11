STATUS: FAIL
Line: unit computer-science-grade-7 01

Read s01.md in full with its plan_facts view, against the frame's unit 1 row, Seams, Models carried, Course-level checks and Cross-subject lines, the scope's unit 1 section, days.csv days 1 to 10 (and 11 to 23, 34, 35, 63 for handoffs), the progression rows g7-analyze-code, g7-design-with-variables and the assumed grade 6 rows, APPROACH.md, UNIT-PLAN.md and the lens. Day list, kinds, codes, readiness day, retrieval rows, unplugged count (1, 3, 4, 6, 8), practices (CT7 day 3, IC3 day 4, CT6 day 6, IC5 day 7) and the anchor's arc all agree with the layers above. Both end-of-unit items trace correctly (Loading Signal: 8 gives five Tick, Load, Tick, 38; 7 gives five Tick, Wait, Tick, 37; Exhibit Crate Counter: Ready Kelm 31, Hold Tiv 30), each with look-fors and two samples, and day 9 fits 5 + 17 + 18 + 5 = 45. One FIRM as found: field 4 carried its own day 10 readiness table for unit 2 with four items that differ from the items unit 2's own plan (s02.md field 4) gives for the same ten minutes, so the two unit plans contradicted each other. Fixed; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:53 | FIRM | plans contradict each other | "Day 10, unit 2 readiness" table gave four items (count = 82, show_gate, bell at 73, navigator) different from s02.md field 4's four items (label oak/ash, chime, counter 4 to 7, driver roles) for the same ten minutes; unit 2's readiness check belongs to unit 2's plan. | Replaced the table with: "The last ten minutes of day 10 hold unit 2's readiness check. Its items, keys and repairs are in unit 2's plan (s02.md, field 4)." Done. |
| s01.md:90 | SOFT | item design | Item 2's stem spells out nearly every step (create three values, replace label, add delivery, set flag at 31, show Ready or Hold), so it checks turning a spec into pseudocode more than designing. | Give the problem and the three values needed; leave the update order and flag rule to the student. |
| s01.md:64 | SOFT | time | Item 1 asks roles of five constructs plus two full traces (six totals, eight output lines each) in 17 minutes; tight for grade 7. | Keep, or ask the full trace for one input and the final output only for the second. |
| s01.md:138 | SOFT | tool verdict | "fits when available" is not one of fits, partly fits, does not fit; no "spec only" mark; no TOOL-ASKS.md link (the course has none yet). | "Verdict: fits (spec only). Asks: TOOL-ASKS.md, pending." |
| s01.md:18 | SOFT | wording drift | Day 6 pairs change the seed tray design's "readiness rule"; days.csv names the new requirement as adding a "goal met" value or a second rate. | Name the pair change as adding a value, as days.csv does. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: frame.md unit 1 row, session 5, calls the debugging routine "the four-step routine (predict, run, find the first line where the run differs from the trace, change one thing and rerun)"; scope-and-sequence.md and days.csv day 5 say "six steps" (predict, run, compare, find the first place it goes wrong, change one thing, test again). Suggested change: in the frame, "the six-step routine (predict, run, compare, find the first place it goes wrong, change one thing, test again)".
For the layers below: none (no section plans exist yet for this unit).

Checked:
- Header days, kinds and counts; day list against days.csv (gate passes).
- Readiness (day 1, 5 + 3 + 12 + 12 + 3 + 10 = 45) and retrieval rows against days.csv retrieves and the progression codes (MS-PRO-VD-16, MS-PRO-PD-12, MS-ALG-PS-02).
- Both end-of-unit items traced; samples and error letters; 15-line program; timing.
- Error register one mistake per letter; response day 10 arithmetic (3 + 10 + 8 + 10 + 4 + 10 = 45).
- APPROACH fields 2, 5, 6, 8, 10; device rooms (two stations, 8 rounds x 3 min = 24 min for 15 pairs); safety lines; privacy; family note.
- Python facts (assignment, while, if/else, def and call); unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md field 4: the duplicate unit 2 readiness table replaced by a pointer to s02.md field 4.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

Generator note (not against the unit): the plan_facts view of field 5 reads "The note budgets its own minutes (17 minutes)", taking one item's minutes from the day 9 note as the whole budget (the note gives 17 and 18).

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-7:1": {"docs/courses/computer-science-grade-7/s01.md": "68a68c3ca0b6c65e"}} -->
