STATUS: PASS
RIPPLE: yes (unit 1 plan, sections u01-1 and u01-2: their generated day tables will now print the check_min run in the Kind column for days 1 to 11 when they are next rebuilt by scripts/plan.py; a look at that rebuild is all they need)

Line read: delta ss:math-grade-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| data/plans/math-grade-2/days.csv:2-12 (days 1-11, check_min) | none | I checked each new check_min value. Each adds to 60, which matches the scope's 60-minute day (scope-and-sequence.md:5). Each is the 5-minute warm-up (scope:49), then the `opens` parts in order, so it matches opens_min. Then come the `by_hand` parts, so it matches word for word apart from the trailing full stop. tool_min is 0 on every row, so no tool part is missing. Days 7-10 have "Category arithmetic 10" plus a 5-minute warm-up, which gives the 15 major minutes their focus note states. Days 1-6 and 11 leave the 55-of-60 focus allocation as it was. Exit minutes match (7; 9 on day 6). | none needed |
| days.csv:2 (day 1, check_min) | SOFT | The first part is called "Warm-up hook 5", but the warm-up's mixed facts already run as "Mixed facts 5" in opens. The label could be read as counting the facts warm-up twice. The minutes are still 60, and in the scope only units 2-9 name a hook (scope:45). | Optional: rename it to "Hook 5" or "Warm-up 5" so it reads like days 2-11. |
| days.csv:2-12 (check_min on teaching days) | SOFT | check_min was used before only on Check days (day 19). scripts/lesson.py:433 checks it only when kind is Check, so on these teaching days nothing enforces it. scripts/plan.py:1345 appends it to the Kind cell of a generated unit-plan table on any day. The minutes are correct; this is a convention change, not a fault. | none; noted under RIPPLE |

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
- Unit 1 plan and sections (u01-1, u01-2): when they are rebuilt, the day table shows "Kind (Warm-up 5, ...)" for days 1-11. Check that it still reads cleanly. The lesson files for days 1-11 should follow the same part order and minutes as check_min; it agrees with the opens_min gate lesson.py already applies.

## Checked / not checked
Checked: the node diff, which changes days 1-11 and only their check_min column (days 12-19 are unchanged, and day 19's check_min, also unchanged, adds to 60). For each changed row I re-added the minutes against opens/opens_min, tool_min, by_hand, exit and the 60-minute day. I checked the warm-up and focus-allocation statements in scope-and-sequence.md (lines 5, 45, 49, 51, 65) and how the scripts use check_min. The parent diff is empty. scope-and-sequence.md did not change.
Not checked: the shows column (not judged), unit plans and lessons (lower layers), days past 19.

<!-- read-kind delta -->

<!-- read-hashes {"ss:math-grade-2": {"docs/courses/math-grade-2/scope-and-sequence.md": "e182f72d7eef4047", "data/plans/math-grade-2/days.csv#-shows": "b4b8c3bb0f942c04"}} -->
