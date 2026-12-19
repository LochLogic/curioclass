STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:6
RIPPLE: none

Five lines changed in s06.md:
- The Carried line now moves the plan-and-portfolio model to 69 on the eleven-meeting path.
- The readiness repair now names the second meeting on each path: 70 on the regular and 86-session years, 71 on the eleven-meeting path.
- Items 2 and 3 are reworded ("justify one paperwork assignment using training and reporting line"; "justify a replacement with its cost per plate").
- The two-session budgets for 69 and 71 are re-split.

The parent diff is empty. The current file matches the JSON's "+" side. Both folded days sum to 45 minutes, the second meetings are right for each path, and the keys hold.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s06.md:117 | SOFT | "5 for Q repair" uses error letter Q, which is not in the unit's error register (A to P). Q is defined only in u06-1. | Optional: add Q (setting taken for duty) to field 6, or say "map-placement repair". |
| s06.md:117 | SOFT | "15 to teach in three five-minute turns" assumes groups of three; days.csv allows "two or three classmates", so a group of four would need 20 minutes. | Optional: "in groups of three". |
| s06.md:28 | SOFT | "Model and withdraw a line and portfolio choice" is terse: "a sample plan line" read more clearly. | Optional wording. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: u06-1 uses error Q, which the unit plan's register lacks; add it to the register or rename it on the next unit-plan touch.
Checked:
- Two-session day 69: 5 + 12 + 5 + 5 + 5 + 5 + 3 + 2 + 3 = 45. Day 71: 10 + 5 + 2 + 15 + 5 + 3 + 5 = 45. Three five-minute turns cover groups of three (30 students = ten groups).
- The two-session path folds 70 into 69, so 71 is its second meeting and the 69 model placement is consistent. The 86-session year keeps 70 (scope: "Day 70 stays") and folds only 77 and 80, so 70 is the second meeting.
- Item 3: (58 + 18) / 20 = $3.80 < $4; B is (58 + 30) / 20 = $4.40; the current side is $4.20. The key, swap to C, is correct. Item 2: the PTA works within the PT's plan and the activity was PT-set, so the key is correct. Both items still match days.csv day 83 ("a routing by scope, a cost per plate").
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:6": {"docs/courses/career-exploration-grades-6-to-8/s06.md": "e3e3e0929733a16e"}} -->
<!-- read-kind delta -->
