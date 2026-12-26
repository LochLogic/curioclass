STATUS: PASS
Line: delta ss:science-grade-8
RIPPLE: none
Nodes read: ss:science-grade-8

## What changed
- `git diff 4fbbb3bfb HEAD`: scope-and-sequence.md is unchanged. In days.csv (160 rows before and after), the only counted cell that changed is day 18 `retrieves`: empty to `s7-define-design-problem`.
- Days 18 to 26 also changed in supplies, safety, opens, opens_min, holds, by_hand, exit, shows and check_min. All are section-layer columns that the scope stamp leaves out (LOWER_COLS in scripts/stamp.py). No goal, skill, code, assess or note cell changed.

## Does day 18 bring the skill back?
Yes. The Warm-up (7 minutes, 5 of student work) is on criterion and constraint. s01-P18-1 sorts two lines from last year's land-use plan; s01-P18-2 has students write one criterion and one constraint for a lunch bag. Both items carry the skill id in items.csv. The teacher page says it is review from last year's land-use plan. The day's note, unchanged, already said "Retrieval task inside the day: s7-define-design-problem."

## Is the skill real, and taught in grade 7?
Yes. It is a grade 7 row in data/progressions/science.csv (MS-ETS1-1), which names s8-design-evaluate, day 18's own skill, as what it leads to. Grade 7 science teaches it on days 102, 104 and 107, uses it on days 122 and 124 to 126, and assesses it in the day 127 to 128 window. The land-use plan that day 18 names is that grade 7 work.

## Does the scope agree?
Yes, nothing to add.
- Earlier-grade table: "| s7-define-design-problem | 7, design criteria including days 102 to 107 | Retrieval day 3 and design opening day 18 |". It already lists day 18.
- Unit 1 coverage row s8-design-evaluate: days 18 to 24. Day 18 is included.
- Practice coverage, unit 1, Q (Asking Questions and Defining Problems): 4, 8, 18, 19. Day 18 is included.
- Unit 1 prose and assessment paragraph: no conflict. The retrieval sits inside the day and adds no days or readiness check.

## Faults
None.

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-8": {"data/plans/science-grade-8/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "fcdffce85685c228", "docs/courses/science-grade-8/scope-and-sequence.md": "a92fa714d8eb5c95"}} -->
