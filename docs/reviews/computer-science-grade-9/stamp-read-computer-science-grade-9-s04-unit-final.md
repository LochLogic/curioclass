STATUS: PASS
Line: unit computer-science-grade-9 04

Read cold: docs/courses/computer-science-grade-9/s04.md in full with its plan_facts view, the frame's unit 4 row and frame lines naming unit 4 (assumed rows, models carried, sensitivity reads, costs), the scope's unit 4 section, days.csv rows 35 to 43 plus the forward rows 48, 51, 52 and 63 that the plan names, the progression rows g9-data-dictionary, g9-simulate-data, g9-data-and-people, their g8 assumes rows and their g10/g11 hands_on rows, APPROACH.md, UNIT-PLAN.md, and the CSTA statements. The day list, kinds, sections, codes, practices, device and safety lines, sensitivity controls and the day 42 budget (18 + 15 + 2) match the layers above. I ran every seeded program shown, and every queue wait was recomputed. All are right. The verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:163 | SOFT | field 8 | `[TOOL-ASKS.md](TOOL-ASKS.md)` links to a file that does not exist yet. The line does say it is still to make. | Keep it until the file exists, or link the scope's For the lead in the meantime. |
| s04.md:41 | SOFT | where it sits | "its two selection programs": unit 3's programs are a fixed-order search and a random-pick search. | "its two search programs". |
| s04.md:157 | SOFT | field 7 | The marking step does not use UNIT-PLAN field 7's set words. It uses after-class marking at 2 minutes a student. | Optional. Keep it, since the items are teacher-judged. |
| s04.md:180 | SOFT | sources | "rider- and immigrant-led accounts of fare privacy" are asked for but none are named in field 10. | Name them when the sensitivity read records them. |
| s04.md:177 | SOFT | source date | The fare program policy header says updated Nov. 10, 2025, as cited, but its revision history lists Nov. 13, 2025 (checked by fetch). | Optional: "updated Nov. 2025". |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (section plans not opened).

Checked:
- Day list against days.csv (unitplan.py also checks it). Sections 4.1 (36 to 37), 4.2 (38 to 40) and 4.3 (41 to 43). Kinds: understanding 3, fluency 1, application 2, check 1, respond 1. School days 89 to 107.
- The readiness check sits on day 35 (every student, the three g8 rows) and fits 1 + 4x2 + 1 = 10 minutes. Rule 6 holds: 2 of 4 items serve 4.1. Repairs fall on days 36, 38 and 41 as days.csv places the retrievals. The bad-row opener runs on days 38 to 40. Day 37 retrieves unit 1's record, day 39 the library call.
- Programs (run in Python 3.13):
  - seed(4) with randint(0,2) x3 gives [0, 1, 0], waits 0, 2, 3. With 0 to 6 it gives [1, 2, 0], max wait 2.
  - seed(23) gives [9, 8] for 2a, and [12, 10, 10, 14, 12] for 2b, waits 0, 2, 2, 4, 4.
  - seed(5) gives 8 then 6.
  - seed(31) gives 17, 18, and [20, 21, 20] for day 43, waits 0, 1, 1.
  - The coat check gives max 6 and 1.
- Keys: crate rows Q, S and T fail, R is valid, and each miss maps to the right letter. Spool rows: the last three fail. Interpolation gives 30 and 7. The tokens trace gives 14.
- Minutes: day 42 is 3 + 3 + 33 + 4 + 2 = 45, and the two groups' device rotation fits 15 devices. Day 43 is 5 + 7 + 23 + 10 = 45 (9 + 9 + 5 inside the 23), and its 40-minute versions sum.
- The end test covers every part of DC-22 (name, type, allowed values, relationship) and of DC-21 (generated for a simulation, result read). The paper path is recorded as "part met without a device".
- APPROACH fields are present: limits, practices CT7, CT8, HCD12 and ESR2, carried models, three unplugged days counted, the staff line, the device rules, the $4 cost, and dated two-view sources for both cases. The agency is not named to students, no company is named, and the "If a student tells you something" steps are named.
- Forward claims hold: retrieval on days 48, 51 and 52, day 63's dictionary at 7 minutes, and the device-only records carried unscored.
- unitplan.py check: PASS on s04.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-9:4": {"docs/courses/computer-science-grade-9/s04.md": "1c69aaffc7caf34f"}} -->
