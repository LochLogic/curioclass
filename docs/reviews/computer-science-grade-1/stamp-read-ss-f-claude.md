STATUS: PASS
Line: delta ss:computer-science-grade-1
RIPPLE: none

One row changed: data/plans/computer-science-grade-1/days.csv day 14 (Respond, week 14). Its note now names the fresh-evidence items for the respond day: s02-X14 (the spoken ribbon reason) and s02-X14a1 to s02-X14a10, each with a one-word label. It also says to record each assigned retry separately by date and to leave unassigned rows open. scope-and-sequence.md has no hunk in the diff and was not changed. The goal, codes, minutes, leans_on and the day 13 and day 15 rows around it are unchanged. I checked all 11 ids against items.csv: each exists on day 14 under unit 2, section 2.1. The labels match the items: a1 parts and a2 order (E1-ALG-PS-01), a3 the cup-and-bead order effect (E1-ALG-IM-03, labeled "reversal"), a4 systems and a5 guess (E1-ALG-ML-02), a6 sort and X14 reason (E1-SOC-HU-15), a7 private and a8 help (E1-SYS-SE-12), a9 permission and a10 effect (E1-SYS-IM-13). Together they cover all six of the row's codes, which fits the goal "gather fresh evidence on the missed items in a new form". The layers below already use these ids and the same rule: handbacks.csv row 42 ("date each attempt separately"), d014.md (lines 44 to 87, "leave unassigned"), wrongs.csv and materials.csv. The scope's line 95 and its check table still call day 14 the response time. Day numbers and codes still match, and minutes are unchanged. The row has no em dashes, no product names and no UK spellings. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/computer-science-grade-1/days.csv:15 | SOFT | clarity | "s02-X14 checks only the ribbon reason" uses a section-plan term this row never explains. | Replace with "s02-X14 checks only the spoken reason for who can order four ribbons by length (E1-SOC-HU-15)." |
| data/plans/computer-science-grade-1/days.csv:15 | SOFT | wording | The label "reversal" for s02-X14a3 differs from the item's own tag "effect" (items.csv:84), and "effect" is already used for s02-X14a10. | Optional: "order effect s02-X14a3" and "partner effect s02-X14a10". |

Counts: 0 FIRM, 2 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"ss:computer-science-grade-1": {"data/plans/computer-science-grade-1/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "a8d719e987b7240f", "docs/courses/computer-science-grade-1/scope-and-sequence.md": "cd2dace9e2a7983d"}} -->
