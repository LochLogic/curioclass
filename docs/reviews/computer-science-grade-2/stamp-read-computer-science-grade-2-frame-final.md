STATUS: PASS
Line: frame computer-science-grade-2 (trusted final read)

Read cold: docs/courses/computer-science-grade-2/frame.md in full, against its frames.csv and course-list.csv rows, the 14 grade 2 rows of data/progressions/computer-science.csv, one hop to the grade 1, grade 3 and kindergarten rows its seams and models name, the CSTA E2 statements, the edges file, the lens, STANDARD.md, APPROACH.md and the AGENTS.md rules. The frame agrees with frames.csv (5 units, 32 days, 30 minutes, 1 a week, 32 weeks, year), places every owned row once in an order its assumes allow, and its seams and handoffs match the rows both ways. As found it had three FIRM faults: the end-of-unit sitting kept a three-minute retrieval that APPROACH.md bars from check sittings, and with the frame's own four-minute card clean-up that budget came to 32 of 30 minutes; the frame said retrieval starts "from the second session on" while its own unit 1 session 1 and seam table open day 1 with retrieval (and APPROACH.md says every teaching session); and it said all ten models go on to grade 3, but no grade 3 row takes attribute-cards. All three are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-2/frame.md:88-89 | FIRM | minutes; contradicts APPROACH.md | End-of-unit sitting budget includes "the three-minute retrieval" (APPROACH.md "How a day opens": a check sitting opens with settling, not retrieval); with line 18's four-minute card clean-up it comes to 32 of 30 minutes | Replace with settling 2 minutes, cards collected inside the paper part's 10 minutes, 2 + 10 + 15 = 27 of 30, last three put the picture task away (done) |
| docs/courses/computer-science-grade-2/frame.md:16-17 | FIRM | self-contradiction | "retrieval task from the second session on" against unit 1 session 1 ("after retrieving grade 1's part names") and the seam row for g2-io-parts; APPROACH.md Pacing says every teaching and respond session | "every teaching and respond session opens with a three-minute retrieval task" (done) |
| docs/courses/computer-science-grade-2/frame.md:237 | FIRM | claim the layer above does not support | "All ten go on to grade 3": no grade 3 row has attribute-cards in model_in or model_out | "Nine go on to grade 3; attribute-cards ends in unit 4 session 4 ..." (done) |
| frame.md:243 (unit 1 cell) | SOFT | precision | The E2-SYS-HW-11 spoken look-for in sessions 3 and 4 names sessions and children but not minutes, which the Evidence line says every cell names | Add "(about 5 minutes each)" after "fifteen children a session" |
| frame.md:108-109 | SOFT | quantity | "about 100 minutes of device time": 12 plus five sessions of 10 to 20 minutes is 62 to 112 | "about 60 to 110 minutes" |
| frame.md:256 (year-end check) | SOFT | load | About seven paper items read aloud in 10 minutes is tight at grade 2 | Name which item moves to the spoken part or drops if the paper part runs long |
| frame.md:245 (unit 3 end-of-unit) | SOFT | clarity | "lay block cards for a new given algorithm ..., acted out by the teacher": unclear whether the teacher acts out every child's laid program | Say the teacher acts out the given algorithm once and checks each laid program against the key |
| frame.md:245 (unit 3 session 5) | SOFT | ordering wording | E2-PRO-RD-06's block look-for is scored in session 5, before session 6 first teaches g2-explain-build; the frame's reason (taught in sessions 2 and 3) holds but the row is not yet taught | Say the block look-for rests on the trace and predict of sessions 2 and 3 (g2-code-loops) |
| frame.md:93-94 | SOFT | consistency | E2-SYS-IM-13 ("Describe") is not in the list of explain or describe ids met by a spoken answer, and its look-for is drawn or pointed | Name IM-13 as met by drawing or pointing on the chart |
| frame.md:246 (unit 4 tools) | SOFT | privacy precision | The optional one-screen picture sorter may use a camera; the line does not say no child is in view | Add "the camera shows only the cards, never a child" |
| frame.md:247 (unit 5) | SOFT | consistency | "Inca" in the sensitivity cell, "Inka" elsewhere | Use one spelling, as the sensitivity read settles |

Counts: 3 FIRM, 8 SOFT.

For the layer above: none
For the layers below: none found (the scope and sequence was not opened)

Checked:
- frames.csv: 5 units, 32 days, 30 to 30 minutes, 1 a week, 32 weeks, year; course-list rows grade:2.
- Day map: unit 1 days 1 to 6 (end-of-unit 5, respond 6), unit 2 days 7 to 10, check 11, respond 12, unit 3 days 13 to 20 (end-of-unit 19, respond 20), unit 4 days 21 to 25, check 26, respond 27, unit 5 days 28 to 32 (end-of-unit 31, respond 32); 6 + 4 + 8 + 5 + 5 = 28, plus 4 = 32; teaching days 4 + 4 + 6 + 5 + 3 = 22. Cross-subject week references (7 to 9, 14 to 17, 18 to 19, 21 to 23) fall in their units. Calendar.csv rows for weeks 11, 12, 26 and 27 match.
- All 14 grade 2 rows placed once; 16 E2 ids each in one unit, all exist in csta-2026-ids/statements, none in specialty. Intra-grade orders hold (g2-algorithm-loops before g2-code-loops; benefit-risk-chart before g2-online-consequences; data-table before g2-data-questions; attribute-cards in, training-set out).
- All 15 seam assumes match the grade 2 rows and each grade 1 row's hands_on; all 14 handoffs match grade 3 assumes; edges file agrees. Models' kindergarten origins (k-follow-steps, k-sequence-commands, k-ask-and-count, k-sort-attributes, k-then-now) checked.
- Practice codes exist in STANDARD.md section 3; per-unit practice list matches the cross-year summary.
- Devices: 6 device sessions, 26 away; 15 devices for 30; four-way device versions; no id needs a device; privacy (no microphone, no accounts, nothing sent).
- Costs sum to $28. Spoken sittings: five groups of six, about 3 minutes each, 15 minutes. Unit 4 DI-09: 15 children x 20 seconds fits 5 and 7 minutes.
- Facts: Louis Braille, blind teenager in France, code from the 1820s; abacus in China and Japan; khipu of the Andes; touchscreen as input and output; England's Year 3 = US grade 2 age; Year 3 unit and lesson titles of the archived curriculum; core check weeks union 14 to 16, 18 to 20, 28, 29, 31, 32.
- `frame.py check`: 0 failures for computer-science-grade-2 (one Pending note, the base-text store).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Check-sitting minutes (lines 88 to 90): now "The sitting opens with two minutes of settling and instructions, not a retrieval task (APPROACH.md, "How a day opens"), and the cards are collected inside the paper part's 10 minutes, so 2, 10 and 15 make 27 of 30 and the last three put the picture task away."
2. Retrieval from day 1 (lines 16 to 17): now "every teaching and respond session opens with a three-minute retrieval task (APPROACH.md, Pacing)".
3. Models to grade 3 (line 238): now "Nine go on to grade 3; attribute-cards ends in unit 4 session 4, where the labeled cards become the training set (no grade 3 row takes attribute-cards)."
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-2": {"docs/courses/computer-science-grade-2/frame.md": "ce81a9a849be6d95"}} -->
