STATUS: PASS
Line: unit computer-science-grade-12 3

Read docs/courses/computer-science-grade-12/s03.md in full with its facts from data (plan_facts.py). I judged it against the frame's unit 3 row, Seams, Models carried, Devices, C1 and Evidence lines; against the scope's unit 3, Readiness, Standards and Shorter path sections; against days.csv days 22, 25 and 26 to 46; and against the progression rows g12-team-workflow and g12-capstone-build, plus g11-evaluate-vs-spec one hop back. Context was APPROACH.md, STANDARD.md, the lens, UNIT-PLAN.md, DEFAULTS.md, and the statements for HS-PRO-PD-15 and S1-SWD-PP-08. Verdict as found: no FIRM. These all match the layers above: the day span and school days (64 to 114), the kinds (understanding 6, fluency 1, application 12, check 1, respond 1), the readiness split (grade 9 items on day 22, grade 11 items on day 25), the practices by day, the S1 minutes (days 29 and 30 about 5 each, all of day 31), the part-met version control, the end-of-unit shape (team program scored after day 43, presentation trace on 44, 40-minute sitting on 45) and the respond day 46 with unit 4 readiness. I traced every program and key and found them correct: keep([17,23,19]) gives [17], [17], [17,19]; rain gauge None gives "-", so the answer is Return; room(n)=n<6 against n<=6; the retrieval arithmetic (9 against 7, 14 against 16, 81, 22). Timings add up: sitting 5+3+35+2; day 29 5+38+2; day 44 8x4+6 inside 38; day 46 5+24+6+10; readiness 3+3+2+2 and 4+4+2.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:34 | SOFT | time | Day 26 allows ten minutes per grade 11 gap, so up to 20 minutes whole-class. Rule 6 sets a ten-minute reteach. In the worst case the hook keeps about 18 of 38 minutes. | "Day 26 after retrieval, spend up to ten minutes in all on grade 11 gaps (C first, I folded into day 29's opener)." |
| s03.md:28 | SOFT | key | Item 1's wrong answer "two unrelated jobs miss the link" is filed under A ("passes the wrong kind of value"). The letter's text does not describe it. | File it as "Count passes nothing to display, or the wrong kind (A)", or add a letter for an unlinked split. |
| s03.md:15 | SOFT | wording | "Seven unplugged teaching days (26 to 31 and 44)". Day 44 is a presentation that may use one screen, not an unplugged teaching day. Only day 31 is unplugged in the frame. | "Six off-device teaching days (26 to 31; day 31 unplugged) and a paper or one-screen presentation on 44." |
| s03.md:46 | SOFT | wording | The day 31 retrieval row's middle column reads "g11-evaluate-vs-spec, review". The other rows copy the days.csv note. | Copy day 31's note: "Opens with a five-minute retrieval trace or predict task: one review decision (sign off or return) on a short new submission (day 30)." |
| s03.md:145 | SOFT | link | The link goes to TOOL-ASKS.md, which does not exist in docs/courses/computer-science-grade-12/. | Write the course's TOOL-ASKS.md (lead), or mark the link "to write". |
| s03.md:145 | SOFT | consistency | The template is listed for "day 29 and days 32 to 44 and 46". U6 uses T only on days 33 to 43. | Align field 8 with U6 ("days 29 and 33 to 43"). |
| s03.md:240 | SOFT | time | Day 44 gives each member about one minute to present a module trace on a new input. That is thin for a scored trace. | Have each student write the trace during the six preparation minutes and score the written trace. The talk shows it. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: the section plan u03-1 was not opened. Carry the day 26 repair cap, the day 44 written-trace option and field 8's template days into the section and day pages.

Checked:
- Header, day span, school days, weeks and kinds against days.csv; the day list (unitplan.py).
- Field 2: own-words parts, practices by day (IC4 27, CT6 29, IC5 30, CT7 and CT8 28, CT9 build days), carried model shown on 27, withdrawn after 30, first solo work on 33, limits, S1 minutes.
- Field 4: readiness placement (days 22 and 25), item keys, minutes, repairs, every retrieval prompt traced.
- Field 5: team program rubric with meets and does-not-meet samples; sitting items, keys, minutes and look-fors; paper path; frame's three sitting parts.
- Goal map, error register (one mistake per letter), U3 exits (one ask, new case, keys traced), U4 pairs.
- Fields 7, 8, 9 and 10 and U5 to U11 against APPROACH.md fields, the device four ways, safety lines, costs ($8), technical staff line, family note and leave-out rule.
- Python facts (`len(2)` raises an error; a return ends the call); no society case, no company names, no em dashes.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-12:3": {"docs/courses/computer-science-grade-12/s03.md": "f418e2d4450f58d7"}} -->
