STATUS: PASS
Line: delta unit:science-grade-7:4
RIPPLE: yes. Section 4.2 only: docs/courses/science-grade-7/u04-2.md:27 (E12) and day 80 still carry the old sorting exit in this copy. Sections 4.1, 4.3, 4.4 and 4.5 are not affected.

Read at 584c8bcdf and again at df1843441, from `stamp.py line "delta unit:science-grade-7:4"` (accepted, no refusal; it says the unit was read and passed). 0 FIRM, 0 SOFT. The three SOFT left at 584c8bcdf (line 144, line 187 and the day 88 row) are fixed and hold. Nothing was edited.

## What was read and checked

All changed lines of s04.md and the change to its parent. The parent change is one sentence about unit 2, day 40, and does not touch unit 4.

| s04.md line | Change | Judgment |
| --- | --- | --- |
| 7 | Section title | Right. Matches the section plan and opener. The old title is nowhere else in docs, data or courses. |
| 49 | Day 70 response | Right. 5 + 5 + 10 minutes is still 20, and it matches day 70. |
| 60 | Day 69 retrieval | Right. Matches s04-P69-1 and s04-P69-2. |
| 134 | Day 70 exit and practice | Right. |
| 135 | Day 71 exit | Right. |
| 136 | Day 72 exit | Right. |
| 144 | Day 80 exit | Right. A new task, no longer a repeat of day 70. |
| 187 | Supplies | Right. Matches day 72 and the materials row. Days 86 and 87 reuse the same cups, and u04-4.md agrees. |
| 204 | Willow record on day 76, fig tree on day 73 | Right. u04-2.md:66 uses the willow on day 76, and nothing asks for it on day 73. |
| 242 | Day 88 row | Right. Now the same as days.csv, and plan.py no longer notes a mismatch. |

Not run: the course gate.

## Findings

| file:line | FIRM or SOFT | issue | exact fix |
| --- | --- | --- | --- |
| none | | | |

## For the lower layers

- **u04-2.md:27 (E12, day 80), SOFT.** Its writer has the new wording; it is not in this copy yet. It sorts lamp light, carbon dioxide and water into energy and matter. s04-X70 sorts the same three, and s04.md:144 now asks for a different exit. Keep the lettuce farm and print: "Which one of these cannot supply atoms to the sugar in the lettuce? Explain why." Answer: "Lamp light. It is energy and has no atoms. Carbon dioxide and water are matter, and their atoms go into the sugar." Wrong: "Water, because it only keeps the leaves wet." Its "Shape" should say "produce".

## For the layer above

None.

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-7:4": {"docs/courses/science-grade-7/s04.md": "57d2e3138b68d7db"}} -->
