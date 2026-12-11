STATUS: FAIL
Line: unit health-grades-6-to-8 16

The cold read covered s16.md and its rendered facts, the Unit 16 frame and scope entries, all six ledger rows, the three owned progression skills and their immediate handoffs, and the named standards and health planning guidance. As found, the day list was accurate, but the file was a starter: a teacher had no prompts for the two retrievals, no way to teach or assess the skills, and no bilingual home task. Seven unit-level faults were fixed. One conflict between the green layers remains. Table locations refer to the files as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:349 | FIRM | Day 78 kind | The frame calls unit day 4 Fluency. Scope lines 197 to 200 and the day 78 ledger row call it Understanding because NHES.S5.8.4 is first taught here. The frame itself requires first teaching on an Understanding day. | In the frame's Unit 16 row change “Day 4 (Fluency)” to “Day 4 (Understanding)”. Keep the decision card and the retrieval. |
| s16.md:5 | FIRM | Pacing | The header gives about one meeting a week. The frame and scope give three meetings every two weeks. The title also omits the unit name. | Restore the scope title and the three-meeting cadence. Distinguish band school days 250 to 267 from grade 7 school days 90 to 107. |
| s16.md:10 | FIRM | Skill progression | Fields 2 and 3 give writer prompts in place of the model, rehearsal, withdrawal, decision facts, objectives and handoffs. The source field gives no usable fact reference. | Model the five-level influence check on day 75, withdraw it on 76, compare invented profiles on 77, return the decision card on 78 and withdraw it on 79. State the behavior outcomes, sourced facts and named returns. |
| s16.md:35 | FIRM | Retrieval | The two rows are on the right days but give neither a task to try nor an action on a miss. | Supply a linked-influences prompt on day 75 and a decision-process prompt on 78, each with a key, miss and immediate repair. |
| s16.md:45 | FIRM | End-of-unit assessment | All three scored indicator rows are empty. No unseen case, key, fact application or valuing item can be administered. | Write two unseen cases with seven prompts, all owned by section 16.1. Give look-fors and contrasting answers for every prompt, with a private, card-free response path. |
| s16.md:51 | FIRM | Daily evidence | The goal map is a placeholder. None of the five teaching days has an individual exit to demonstrate its goal before the check. | Map days 75 to 79 to distinct practice and individual exit tasks. Supply the case, prompt, look-fors and two responses for each exit. |
| s16.md:57 | FIRM | Marking and response | No error is defined and the response allocation is blank. There is no way to identify a missed step, act on it, or fit that work into a day with no separate respond period. | Define errors A to E, give each a repair and allocate the 45 minutes, including the private self-check, teacher scan and same-day response. |
| s16.md:73 | FIRM | Food sensitivity and home task | The ledger promises a bilingual day 75 home task and food safeguards. The plan gives the teacher a placeholder rather than the task or a usable application of the unit 6 guards. | Supply both language versions with a chosen school-adult option. Name the private case swap and help route, offer school meal information to everyone and state how to handle a disclosure. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: In docs/courses/health-grades-6-to-8/frame.md:349, Unit 16, change “Day 4 (Fluency)” to “Day 4 (Understanding)”. Day 78 introduces judgment of wider effects. Its scope entry, ledger kind and note, and the frame's first-teaching rule at lines 76 to 78 already agree.

For the layers below: none.

Checked:

- Compared all six day-list rows word for word with the CSV. Confirmed section 16.1, kinds, skills, codes, school days and assessment ownership. The only assessed day is 80. Days 75 and 78 retrieve earlier work.
- Traced the two grade 6 prerequisites and three grade 8 handoffs, the grade 7 year-end check on day 95, and the boundaries with grade 7 math and PE. Checked all three NHES ids and all four HECAT outcomes against the named standards files.
- Followed each case from modeling to independent evidence. Solved both check cases, including the rental comparison: $54 and $18 at $6 per skater fund nine and three turns, a difference of six. Checked the fact items against the CDC HECAT 2021 Food and Nutrition and Physical Activity modules. The case figures are invented.
- Checked the two private self-checks, card withdrawal, alternate case, bilingual note, disclosure route, and limits on food, body and personal information. Unit 16 is a core unit with a food flag.
- Counted day 80 for 30 students: 3 minutes for directions, 14 and 16 for the two cases, 4 for self-check, 7 for response and 1 to collect, totaling 45. The teacher's 12-minute scan overlaps independent work. Final marking is 30 papers at 3 minutes each outside class.
- The initial unitplan.py check reported unfilled writer fields, missing Spanish and a missing goal map on s16.md. The final line was “PASS docs/courses/health-grades-6-to-8/s16.md”. Neither run reported a Unit 16 section-file line.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Corrected the title and meeting cadence in the header.
2. Completed fields 2, 3 and 10 with the teaching arc, decision facts, sources and handoffs.
3. Added both ten-minute retrievals and their immediate repairs in field 4.
4. Completed the two-case, seven-item check and scoring guidance in field 5.
5. Added all five teaching-day exits, their goal map and sample responses in field 5.
6. Connected field 6 errors to field 7 response moves, the class record and a timed paper path using field 8 supplies.
7. Added the food safeguards in field 2 and the English and Spanish home task in field 9.

unitplan.py check: 0 failures on s16.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-6-to-8:16": {"docs/courses/health-grades-6-to-8/s16.md": "3e718a0400d798a1"}} -->
