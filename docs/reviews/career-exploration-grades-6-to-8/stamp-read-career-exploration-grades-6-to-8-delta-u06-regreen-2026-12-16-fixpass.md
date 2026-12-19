STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:6
RIPPLE: none

Five lines changed in s06.md: the Carried line moves the plan and portfolio model to 69 in eleven meetings, the readiness repair names the second meeting per path (70, or 71 in eleven meetings), item 2 and item 3 prompts on day 83 are reworded to ask for a justification, and the two-session timings for 69 and 71 are rebuilt. The timings sum to 45, the meetings match scope-and-sequence's folds, and the day 83 keys hold. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/career-exploration-grades-6-to-8/s06.md:117 | SOFT | "5 for Q repair" names error Q, which s06's own register (A to P) does not hold; Q is defined only in u06-1.md (E69's misplacement). | "5 for the E69 repair" or add Q to the register. |
| docs/courses/career-exploration-grades-6-to-8/s06.md:69 | SOFT | "worker’s" uses a curly apostrophe; the file elsewhere uses straight ones. | Straight apostrophe. |
| docs/courses/career-exploration-grades-6-to-8/s06.md:45 | SOFT | "On 70 other students read the day 70 comparison cards" repeats the day. | "On 70 other students read the comparison cards". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Two-session path folds 70 into 69 (scope-and-sequence unit 6), so 71 is the second meeting; the 86-session year keeps 70 ("Day 70 stays"), so 70 is the second meeting there and on the full year. days.csv day 70 holds the ten-minute reteach.
- Day 69 short path: 5 + 12 + 5 + 5 + 5 + 5 + 3 + 2 + 3 = 45. Day 71 short path: 10 + 5 + 2 + 15 + 5 + 3 + 5 = 45; 15 minutes = three five-minute turns for trios (day 71 lesson to two or three classmates).
- Carried line (model on 69 in eleven meetings) agrees with the 69 timing (3 for the portfolio and plan model).
- Item 3: (58 + 18) / 20 = $3.80 under $4; B (58 + 30) / 20 = $4.40; current (58 + 26) / 20 = $4.20 over; key right. Item 2 still requires a chosen role plus training and reporting line; look-fors unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (s06.md, unchanged).

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:6": {"docs/courses/career-exploration-grades-6-to-8/s06.md": "e3e3e0929733a16e"}} -->
<!-- read-kind delta -->
