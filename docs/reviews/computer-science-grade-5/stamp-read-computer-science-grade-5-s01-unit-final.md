STATUS: FAIL
Line: unit computer-science-grade-5 1

Read docs/courses/computer-science-grade-5/s01.md in full with its plan_facts view, against the frame's unit 1 row, models-carried and retrieval rows, the scope and sequence unit 1 section, course-level checks and shorter path, days.csv days 1 to 5, the progression rows g5-hardware-software, g5-network-parts, g5-cia-triad and the three assumed grade 4 rows, the CSTA statements for E5-SYS-HW-12, E5-SYS-NT-14 and E5-SYS-SE-13, and the computer science APPROACH, lens and UNIT-PLAN fields. The day list matches days.csv word for word; days, kinds, codes, retrieval rows, check day, respond day, safety and sensitivity controls agree with the frame and scope; every timed day sums to 40 minutes; the three day 4 items fit 25 minutes (8 + 8 + 9) and their keys are right. As found, one FIRM: item 2 scored the difference between a local route and the provider connection (look-for, the short sample marked H, and error H), which the frame's unit 1 row puts Out ("no difference between local networks and the internet").

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:46 | FIRM | contradicts the frame | Item 2 look-for asks for "the distinction between the local route and the provider connection", and the short sample is marked H for putting the modem on a local path; the frame's Out line excludes the difference between local networks and the internet | Look-for now "both link types, the shared jobs and a correct job for each of the seven cards"; short sample now gives the access point the modem's job and is marked G |
| s01.md:78 | FIRM (same fault) | contradicts the frame | Error H ("the modem must carry every message even within the same local network") rests on the excluded local versus internet distinction | H now "The end device decides which network the drawing goes to next" (router's job given to an end device) |
| s01.md:93 | SOFT | follows the FIRM | E to H response ran one message inside and one out to the provider to reteach the excluded distinction | Now "Run one message through the model network and name each part's job as it passes" |
| s01.md:98 | SOFT | field 8 | No link to the course's TOOL-ASKS.md (APPROACH field 8); the file does not exist yet | Add the link when the course's TOOL-ASKS.md is written |
| s01.md:9 | SOFT | wording | The hook reveals a prepared copy; say plainly that it stands for a sent copy so students are not led to think it was sent | One clause in the teacher page |
| s01.md:125 | SOFT | source | FTC Net Cetera cited as "p. 18" but linked to #page=11; check the page label | Confirm the page and make the two agree |
| s01.md:63 | SOFT | exit | Day 3's privacy part offers two details, so the choice is passable by elimination; the reason carries the evidence | Ask for the reason first or add a third detail |
| s01.md:19 | SOFT | field 2 | Unplugged days counted only for days 2 and 3; days 4 and 5 are also unplugged | "Days 2 to 5 are unplugged; day 1 is in part" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: the section 1.1 plan should drop any local versus internet teaching from day 2's practice and day 5's E to H move, matching the revised error H.

Checked:
- Day list against days.csv, word for word (script).
- Days, kinds, codes, retrieval rows and check and respond days against frame, scope and days.csv.
- Course-level check sampling (day 18: E5-SYS-HW-12, E5-SYS-SE-13; day 25: E5-SYS-NT-14) and "Comes back" days 7, 12, 17, 24.
- Items: one ask each, unseen cases, keys traced, all four triangle sides covered with at least one threat each, error letters tie to samples.
- Time: days 1 to 3, 4, 5 and the shorter-year day 4 all sum to 40; marking 30 x 90 s = 45 minutes; station rotation 5 turns x 3 or 4 stations covers 15 pairs.
- Safety: devices, cords, yarn on the floor, paper accounts, disclosure steps, no home devices asked.
- APPROACH fields 2, 5, 6, 8, 10; unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM (one fault in two lines). Fixed in the unit plan and re-checked:
1. s01.md:46, item 2 look-for and short sample rewritten to score jobs and link types only (short sample now error G).
2. s01.md:78, error H replaced by a router-job error that does not rest on the local versus internet distinction (and line 93's response move aligned).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-5:1": {"docs/courses/computer-science-grade-5/s01.md": "19068993a1086594"}} -->
