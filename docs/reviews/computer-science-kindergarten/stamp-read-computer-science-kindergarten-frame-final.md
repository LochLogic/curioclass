STATUS: PASS
Line: frame computer-science-kindergarten (trusted final read)

Read cold: docs/courses/computer-science-kindergarten/frame.md in full, against its frames.csv and course-list.csv rows, the 14 grade K rows of data/progressions/computer-science.csv (and the grade 1 rows its hands_on name, one hop), the computer science lens, STANDARD.md, APPROACH.md, the edges file, AGENTS.md's read rules, the CSTA EK ids and statements, math kindergarten's frame and calendar rows for the leans, and `frame.py check` and `frame.py calendar`. As found, the frame agrees with frames.csv (5 units, 32 days, 30 minutes, 1 a week, 32 weeks, year). It places every owned row once, in an order that holds every model_in. Its handoffs match the grade 1 assumes, and its standards, safety and privacy lines match the rows. Three hard faults were found. The Day kinds bullet calls a session that first teaches k-people-steps Fluency, which goes against GLOSSARY's definition that the bullet itself cites. The practices summary leaves out unit 5's IC3, which the Units table gives it. The For the lead calendar line omits an arts check that also falls in week 27. All three are fixed in frame.md. The verdict as found was FAIL; it is PASS after the fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:72 | FIRM | contradicts the layer above (GLOSSARY, cited by the bullet) | Unit 2 session 2 is listed as Fluency, but it is the first teaching of k-people-steps (EK-ALG-IM-03, EK-SOC-HU-15). GLOSSARY says a day that first teaches is Understanding and a Fluency day teaches nothing new | Drop it from the Fluency list and add "unit 2 session 2 is a modify task but first teaches k-people-steps, so it is Understanding" |
| frame.md:50 | FIRM | internal contradiction | The practices summary gives IC3 to "units 2, 3, 4", but the Units table gives IC3 to unit 5 as well | "(units 2, 3, 4, 5)" |
| frame.md:222 | FIRM | wrong fact | The line says `frame.py calendar` shows week 27 shared "with health and library". Grade K arts also has a check in week 27 | "health, library and an arts course" |
| frame.md:93 | SOFT | precision | "about five sixths of the year's time away from a device": 4 of the 32 days are device days, so at least seven eighths of the time is away from a device | "about seven eighths", or name the optional device checks in unit 3 sessions 4 and 5 |
| frame.md:81-83 | SOFT | internal precision | The Evidence bullet says "one spoken answer per child", but each course-level check hears two spoken look-fors per child (IM-03 with HU-15, and DI-09 with IM-10) | "one or two spoken answers per child" |
| frame.md:203 (year-end check) | SOFT | load | The year-end paper task holds about eight items (graph mat placing, two circles, five sampled items including glued arrow cards) in "about 15 minutes" for kindergarten. It is tight but has a fallback (the respond day's first 10 minutes) | Name which sampled items are optional, or move one to the respond day |
| frame.md:203 (Cross-subject) | SOFT | code precision | The lean is written "mk-shapes-positions (K.G.A.1: position words)", but the math row claims only partial ~K.G.A.1 | "(~K.G.A.1, its position words)" |
| frame.md:179 | SOFT | consistency | The Models table says block-program is used again in the year-end check ("a new short program read"), but that check's RD-06 item uses arrow cards | Write "a new short program read (arrow cards or blocks)" |
| frame.md:192 (unit 5 Why) | SOFT | wording | "which the core check weeks hold at week 27" reads backwards (the core weeks 29 to 32 push the check to week 27) | "which sits in week 27, before the core check weeks 29 to 32" |
| frame.md:149, 172 | SOFT | unclear reference | "(lesson 16)" is cited with no source named | Name the doc that holds lesson 16 |

Counts: 3 FIRM, 7 SOFT.

For the layer above: none.
For the layers below: none confirmed. The scope and sequence was not opened. Unit 2 day 2's `kind` in days.csv should be Understanding, to match the fixed frame.

Checked:
- frames.csv row 22: 5 units, 32 days, 30 minutes, 1 a week, 32 weeks, year; the course-list `rows` are grade:K. Unit days are 6+5+9+4+4 = 28, plus 2 checks and 2 respond days = 32.
- Teaching days are 4+5+7+4+2 = 22. Day map: unit 1 is days 1-6 (assessment day 5, respond day 6); unit 2 is days 7-11; the mid-year check is day 12 with respond day 13; unit 3 is days 14-22 (assessment day 21, respond day 22); unit 4 is days 23-26; the year-end check is day 27 with respond day 28; unit 5 is days 29-32 (assessment day 31, respond day 32). The week references (10, 15-16, 14-22, 23-26) all fall in their units' ranges.
- All 14 grade K rows are placed exactly once. There are no assumes. The model_in order holds: step-card (unit 2) comes before unit 3, block-program (unit 3 session 3) comes before session 4, and picture-graph comes before k-data-decide.
- All 15 hands_on targets exist, and each lists its K row in its assumes.
- The 16 EK ids exist, their statements fit the units, and no Specialty or ~ code is claimed.
- The 30-minute session budget (3 minutes retrieval, 4 minutes clean-up, 23 minutes teaching) follows APPROACH Pacing. Five groups of 6 make 30 children, which matches the five graph mats. Costs add to 3+4+8+5+2 = $22.
- The core check weeks in grade K are 14-17 and 29-32 (math 17/31, ELA 16/32, science 14/29, social studies 15/30).
- Math kindergarten (calendar.csv): unit 2 is days 19-44, weeks 4-9; unit 3 is days 45-63, weeks 9-13; the year-end check stands for unit 8 and is followed by 5 review days. K.MD.B.3 and K.G.A.1 fit the leans.
- Safety and privacy match the rows: eyes open, no blindfolds, cleared space, tape flat, a toy or desk-mat option, picture cards only for public and private, no real details, and no accounts.
- The health page holds the "If a student tells you something" steps.
- Teach Computing Year 1 lesson titles: "Using computer technology" is lesson 2 (confirmed on the raspberrypi.org archived page), and the Moving a robot and Grouping data lesson lists match.
- The Section508.gov "ICT Hardware Overview" URL exists.
- No em dashes.
- `frame.py check` for this course: 0 failures, with notes only (the 2 Pending markers).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Day kinds (frame.md:72-73). The new text reads: "kindergarten has little of it (unit 3 session 6 and the retrieval openings; unit 2 session 2 is a modify task but first teaches k-people-steps, so it is Understanding)."
2. Practices summary (frame.md:50). The new text reads: "IC3 explain and give feedback (units 2, 3, 4, 5)".
3. For the lead 1 (frame.md:222-223). The new text reads: "week 27 with health, library and an arts course;".

`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-kindergarten": {"docs/courses/computer-science-kindergarten/frame.md": "26984d8c193478f0"}} -->
