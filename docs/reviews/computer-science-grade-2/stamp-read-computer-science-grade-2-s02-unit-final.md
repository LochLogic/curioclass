STATUS: FAIL
Line: unit computer-science-grade-2 2

Read docs/courses/computer-science-grade-2/s02.md in full, with its facts from plan_facts.py. I judged it against:
- the frame's unit 2 row, Models carried (step-card), the mid-year check row and the math cross-subject bridge
- the scope's unit 2 section, course-level checks and shorter path
- days.csv days 7 to 12
- the progression rows g2-algorithm-loops and g2-algorithm-peers, one hop to g1-split-task and g1-change-steps
- APPROACH, the lens, UNIT-PLAN and the two CSTA statements

The day list matches days.csv word for word (checked by script). Kinds, codes, practices (CT6, CT8, IC3, ESR1), the 2-to-4 repeat count and the unplugged count all agree. The mid-year check items match the frame: a fence with post, rail and repeat; the helper nearest the door; unit 1 sampled with a new part and a new post. Every trace checks:
- flag, repeat 3 [post, rail]
- Dot finishing at 2 and Ring at 3, then Ring at 2
- the swapped-cards token landing one space right
- the square inside a repeat 4

Time sums:
- Day 9: 3 + 8 + 7 + 5 + 3 + 4 = 30, and in the shorter year 5 + 6 + 7 + 5 + 3 + 4 = 30.
- Day 11: 2 + (5 + 2 + 3) + 15 + 3 = 30.
- Day 12: 3 + 10 + 13 + 4 = 30, and at 25 minutes 3 + 8 + 10 + 4 = 25.

The read found 2 FIRM, both fixed in the unit plan:
- The word teaching that days.csv places on day 7 sat under day 8.
- A handoff line named "dance cards from grade 1", which the grade 1 rows do not hold (they hand on step-cards).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:9-10 | FIRM | contradicts days.csv | The plan put the six words (event, when, algorithm, repeat, times, loop with its two meanings) under day 8. days.csv day 7 says "Words taught: repeat, loop (two meanings), event, when, algorithm, times". | Fixed: moved the two sentences on the six words and the string loop from the day 8 bullet to the end of the day 7 bullet. |
| s02.md:17 | FIRM | fact not supported by the progression | "Reintroduce the dance cards from grade 1". g1-split-task and g1-change-steps hand on step-cards (model_out step-card), not dance cards. | Fixed: "Reintroduce the step-cards from grade 1." |
| s02.md:40 | SOFT | item cue | Mid-year item 2's stem "The computer sends a map to the printer" gives away the direction, so the printer's output role is stated. It is also the same part as day 5's print path. | Use a new part with a neutral stem, for example "A child prints a map. Place the printer," or use headphones or a projector. |
| s02.md:61 | SOFT | item reuse | The day 9 exit uses a flag signal. The day 11 fence item also starts on a flag. | Use a whistle or a door knock on day 9. |
| s02.md:17 | SOFT | wording | "Weak handoff from unit 1" labels retrieval of unit 1 rows as a handoff. Unit 2's rows assume no unit 1 row. | Write "Retrieval from unit 1." |
| s02.md:68-75 | SOFT | error register | Error C (repeat 3 run four times) is in no item's miss sample. It is used only on day 12. | Optionally add it as a miss on the day 7 exit. |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Header, day span, kinds, sections and the day list against days.csv (script comparison: four rows identical)
- Codes and skills per day; the retrieval rows match `retrieves`; "Retrieval only" as the frame and scope set; day 12 is treated as the unit's respond day, as the scope says
- The frame's unit 2 row:
  - anchor of eight cards becoming a repeat
  - worked repeat 3
  - modify, then make, then fairness
  - out-of-scope limits
  - the drawing alternative
  - seated and hands-only moves
  - discussion only of the pictured players
  - the NCDJ wording waiting on the sensitivity read
- Mid-year check: section ownership, unseen items, E2-SYS-IM-13 carried unscored, the 25-minute version
- The anchor shown (day 7), withdrawn (day 9), and first built alone (day 9 pair, day 11 individual); all four days unplugged
- Every exit and check item: one goal, a new case, keys traced, look-fors and meets and misses samples
- Time arithmetic on days 9, 11 and 12 (re-summed above; no re-timing change made)
- Supplies for 30, the $4 cost, safety (in place, eyes open), the technical-staff line
- Sources: no links, so no tracking parameters. Also checked: US spelling, no em dashes, no product names.
- unitplan.py check before and after the fixes

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md section 2: the sentences "Show all six words on the cards as they are used: ... Trace a loop in a piece of string, then trace a loop of steps." moved from the day 8 bullet to the end of the day 7 bullet, matching days.csv day 7.
2. s02.md section 3: "dance cards from grade 1" changed to "step-cards from grade 1".

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-2:2": {"docs/courses/computer-science-grade-2/s02.md": "2bbcf13b4bc0e4bc"}} -->
