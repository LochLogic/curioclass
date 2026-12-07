STATUS: PASS
Line: frame computer-science-grade-4 (trusted final read)

Read docs/courses/computer-science-grade-4/frame.md in full, cold, against its frames.csv and course-list.csv rows, the 16 grade 4 rows of data/progressions/computer-science.csv (with the grade 3 rows named in assumes and the grade 5 rows named in hands_on, one hop), the computer science lens, STANDARD.md, APPROACH.md, the edges file, AGENTS.md's read rules and the CSTA id and statement files. The frame agrees with frames.csv (5 units, 32 days, 40 minutes, 1 a week, 32 weeks, year), places all 16 owned rows once and claims all 19 E4 ids correctly, its seams and handoffs match both neighboring grades' rows, its day and week references all fall in range, and its safety, privacy and device controls match the rows' notes. As found, one FIRM: For the lead 2 credited grade 3's selection id E3-PRO-PD-04 to g3-algorithm-combo, which owns E3-ALG-PS-01; the row that owns E3-PRO-PD-04 is g3-make-improve. The verdict as found was FAIL on that one fact, now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-4/frame.md:303 | FIRM | wrong fact (row attribution) | "(g3-algorithm-combo, E3-PRO-PD-04)": g3-algorithm-combo owns E3-ALG-PS-01; E3-PRO-PD-04 is owned by g3-make-improve (the grade 3 block program with a choice) | "(g3-make-improve, E3-PRO-PD-04)" (done) |
| docs/courses/computer-science-grade-4/frame.md:24 | SOFT | internal precision | "four programming rows and five ids, three of them device days": all five unit 4 sessions are device days (Devices line) and all four rows are device days; "three" has no clear referent | "five ids, all five sessions device days with a trace, compare, modify and make order" |
| docs/courses/computer-science-grade-4/frame.md:251 | SOFT | internal consistency | Practices column says IC5 roles "switch at the halfway signal"; sessions 4 and the Sensitive column say "switch on the timer" (row: every few minutes); a halfway switch in a team of three leaves one member never driving | "(driver and navigator roles that switch on the timer)" |
| docs/courses/computer-science-grade-4/frame.md:252 | SOFT | clarity | Session 2 "compare the two processes" never names them (how a person learns and how the sorter learns), though it is the only session teaching E4-SOC-HU-18 | "Session 2: compare how a person learns and how the sorter learns, using the predictions recorded in session 1." |
| docs/courses/computer-science-grade-4/frame.md:252 | SOFT | garbled wording | Why column: "so it can follow the year-end check, which the core check weeks 27 and 30 to 32 hold at week 24" reads backward | "so it can follow the year-end check, which sits at week 24 because core checks hold weeks 27 and 30 to 32" |
| docs/courses/computer-science-grade-4/frame.md:251 | SOFT | load | Session 3 holds a piece-by-piece rebuild, a second buggy build, and bugs in four construct places in about 33 teaching minutes; tight for grade 4 | Let the scope and sequence carry the fourth bug (choice) into session 4's tests if time runs short |
| docs/courses/computer-science-grade-4/frame.md:250 | SOFT | load | Day 17 sitting has two device tasks per student with pairs taking turns at one device plus a paper case card in about 30 minutes | Name the order: one partner at the device while the other does the case card, then switch |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none

For the layers below:
- Unit 4 session 3 is labeled "(device, modify)" in the Units table and Understanding in Day kinds; the scope and sequence should carry the Day kinds label.
- Pair switching: the scope and sequence should state one switch rule for teams of three (timer), consistent with APPROACH's halfway signal for pairs.

Checked:
- frames.csv: 5 units, 32 days, 40 to 40 minutes, 1 a week, 32 weeks, year; course-list rows grade:4.
- Day arithmetic: unit days 6 + 4 + 6 + 5 + 7 = 28, plus 2 checks and 2 respond days = 32; teaching days 4, 4, 4, 5, 5 = 22. Ranges: unit 1 days 1 to 6 (EOU 5, respond 6), unit 2 7 to 10, check 11, respond 12, unit 3 13 to 18 (EOU 17, respond 18), unit 4 19 to 23, check 24, respond 25, unit 5 26 to 32 (EOU 31, respond 32). Cross-subject weeks 2, 8, 14, 22 and 23 fall in their units.
- Check weeks: core weeks 8, 9, 10, 12, 16, 19, 21, 23, 27, 30, 31, 32; weeks 11 and 24 free; free weeks after 24 are 25, 26, 28, 29 as stated.
- Minutes: 40 less 3 retrieval less 4 device put-away is 33 (APPROACH Pacing); year-end sitting 5 + 5 + 10 + 6 = 26 minutes.
- Devices: 1 + 3 + 5 + 1 = 10 of 22 teaching sessions; 12 of 22 away from a device, about half as APPROACH says for grades 3 to 5.
- All 16 grade 4 rows placed once; 19 E4 ids exist in csta-2026-ids.txt and their statements fit the unit content; no Specialty or X + CS id claimed; E4-DAT-DC-09 and E4-DAT-DI-10 marked part met on paper as the rows say.
- No intra-grade assumes; every grade 4 row's assumes is a grade 3 row listed in Seams, each grade 3 row's hands_on names the grade 4 row; every grade 5 row named in Handed on assumes the grade 4 row; model_in and model_out sources in Models carried match the rows.
- Grade 3 unit day ranges in Seams match the grade 3 frame's day counts (6, 4, 9, 4, 5).
- Facts: wired and wireless comparison; authentication and authorization; pattern 1, add 3, reaches 22; Year 5 maps to US grade 4; Annie Easley at NASA Lewis (now Glenn); Mary Golda Ross, Cherokee Nation, 2019 Native American dollar; Jerry Lawson and the cartridge console; Common Core and NGSS codes 4.OA.C.5, 3.MD.B.3, RI.4.3, 4-PS4-3 fit their uses; g5-network-parts names access point and modem; g6-sort-filter-tool exists.
- Safety and privacy: staged faults teacher-set, no cords, sockets or cases; yarn at waist height, walked; pretend paper logins; no account or off-device storage; class data about things; invented case people; health's "If a student tells you something" steps exist in docs/courses/health/APPROACH.md.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. FIRM, wrong row attribution, For the lead 2 (line 303): "(g3-algorithm-combo, E3-PRO-PD-04)" became "(g3-make-improve, E3-PRO-PD-04)".

`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-4": {"docs/courses/computer-science-grade-4/frame.md": "a4933683d9c27c12"}} -->
