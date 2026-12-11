STATUS: PASS
Line: unit computer-science-grade-9 03

Read cold: docs/courses/computer-science-grade-9/s03.md in full with its plan_facts view, the frame's unit 3 row and every frame line naming unit 3 or days 25 to 35 (models carried, assumed rows, sensitivity reads, costs, mid-year check row), the scope's unit 3 section, unit 2 assessment line and mid-year check row, days.csv rows 24 to 35, the progression rows g9-det-vs-prob, g9-ai-tour, g9-algorithm-impacts, g8-ml-evaluate, g8-modify-for-bias and their hands_on rows, APPROACH.md, UNIT-PLAN.md rules and fields, the AGENTS.md read bullets, and the three CSTA statements. The day list, kinds, sections, codes, retrievals, shorter path, assessment (day 33 for the unit, day 34, respond day 35), practices, sensitivity and safety controls match the layers above. Every trace, ranking and timing sum checks out. The verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:149 | SOFT | field 8 | The tool link goes to the scope's For the lead, not to the course's TOOL-ASKS.md as APPROACH field 8 asks. That file does not exist yet. | Once TOOL-ASKS.md exists, link "[Course tool asks](TOOL-ASKS.md)". |
| s03.md:143 | SOFT | field 7 | The marking step does not use UNIT-PLAN field 7's set words. It uses after-class marking at 2 minutes a paper. | Optional. Keep it, since the items are teacher-judged by component. |
| s03.md:173 | SOFT | sources | "then NIST and two more sources": the two other sources are not named. | Name them, or drop "and two more sources". |
| s03.md:88 | SOFT | key wording | The key restores "mark this slot checked" but the listing reads "Mark the slot checked." | Use the listing's exact line in the key. |
| s03.md:41 | SOFT | where it sits | "The chart returns for data collection (41 and 42)": day 42's end test uses no benefit-risk chart. | "(41)". |
| s03.md:71 | SOFT | timing | Day 33 spends 13 of 45 minutes on independent reading. This is allowed but a weak use of time. | Optional: name a quiet task tied to the unit. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: Frame line 201 to 202 ("beside the grade 8 items for students who did not take grade 8") and scope-and-sequence.md line 112 ("the grade 8 rows for a student who did not take grade 8") disagree with days.csv day 25's note ("Every student also sits the grade 8 items"). The unit plan follows days.csv. Suggested owner call: change the frame and scope to "beside the grade 8 items, sat by every student", or change the days.csv note to match the frame.
For the layers below: none (section plans not opened).

Checked:
- Day list against days.csv, word for word (unitplan.py also checks it). Sections 3.1 (26 to 28) and 3.2 (29 to 32). Kinds 4 understanding, 1 fluency, 2 application. Codes and the begun ids (~ML-06, ~IM-10) are kept unscored.
- Retrievals per day match the days.csv `retrieves` cells. The day 25 readiness check (chance plus two grade 8 items) takes 10 minutes and repairs on days 26 and 31. Rule 6 holds: 2 of 3 items serve 3.1.
- Day 33 matches the frame and scope mid-year row: two algorithms (P and Q), two traces, one randomized with the same output by another path, about 30 minutes inside 45. Day 34 and day 35 timings sum to 45.
- Traces and keys: P checks 1, 2, 3 and returns 3. Q checks 2, 3 and returns 3. Item 2's broken run and repair are right. In the day 28 four-slot case, orders take 1 and 4 checks against 3 for fixed order. The average-tie claim holds only for equal positions, as the days.csv key requires. The case packet gives distance J, L, K and model K, J, L. Every retrieval answer (Rake, 2, Wood, 0 and 4, Flint/Vale/Cedar) is right.
- Minutes: days 26, 27, 31, 32, 33, 34 and 35 each sum to 45. Day 27 keeps 3 minutes to open, 4 to save and a screen break. The tally of 15 pairs x 2 runs gives 30 dots.
- APPROACH fields: parts by verb and limits, practices CT6, CT7, ESR1 and IC3 on their days, the anchor carried and withdrawn, six non-device days counted, a debug item with look-fors and samples plus a paper version, lettered bugs, tools with mark, job and staff line, and dated sources for the society cases.
- Sources: the NCIL "Access to Transportation" resolution is dated June 2004 (confirmed by fetch). NIST SP 1270 is dated March 2022.
- unitplan.py check: PASS on s03.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-9:3": {"docs/courses/computer-science-grade-9/s03.md": "bea7efa374a84f45"}} -->
