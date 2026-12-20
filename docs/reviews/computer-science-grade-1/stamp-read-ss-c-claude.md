STATUS: PASS
Line: delta ss:computer-science-grade-1
RIPPLE: none

One row changed: days.csv day 14 (Respond, week 14). Its note gained one passage naming the fresh-evidence items: s02-X14 (the ribbon reason) and s02-X14a1 to s02-X14a10, each with a one-word label, with "record each assigned retry separately by date" and "leave unassigned rows open". Goal, codes, rows leaned on, school day and the day 13 and day 15 rows around it did not change, and scope-and-sequence.md did not change (its assessments paragraph and check table still describe day 14 as the response time). I checked every id against items.csv: all 11 exist on day 14, and the labels match their items (a1 parts PS-01, a2 order PS-01, a3 order effect IM-03, a4 systems ML-02, a5 guess ML-02, a6 sort HU-15, a7 private SE-12, a8 help SE-12, a9 permission IM-13, a10 effect IM-13; X14 is the spoken HU-15 reason about ordering four ribbons). That matches the row's own goal: fresh evidence on the missed items in a new form, across all six codes. The layers below already agree: handbacks.csv row 42 says the same thing, and d014.md and key-folds.md use these ids. Day numbers, codes and minutes are unchanged. No em dashes, no product names, US spelling. `unitplan.py check computer-science-grade-1` passes on all ten plans. Verdict: PASS. One SOFT: the term "ribbon" is not explained in the row.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/computer-science-grade-1/days.csv:15 | SOFT | clarity | "s02-X14 checks only the ribbon reason" uses a section-plan term the row never explains. A reader of days.csv or the scope alone cannot tell what the ribbon task is. | Replace with "s02-X14 checks only the spoken reason for who can order four ribbons by length (E1-SOC-HU-15)." |

Counts: 0 FIRM, 1 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"ss:computer-science-grade-1": {"data/plans/computer-science-grade-1/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "a8d719e987b7240f", "docs/courses/computer-science-grade-1/scope-and-sequence.md": "cd2dace9e2a7983d"}} -->
