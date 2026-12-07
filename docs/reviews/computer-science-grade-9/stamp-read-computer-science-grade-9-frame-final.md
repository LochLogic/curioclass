STATUS: PASS
Line: frame computer-science-grade-9 (trusted final read)

Read cold: docs/courses/computer-science-grade-9/frame.md in full, against its frames.csv row (6 units, 64 days, 45 minutes, 2 a week, 32 weeks, year) and course-list row (`grade:9`), all 17 grade 9 rows of data/progressions/computer-science.csv, the grade 8 and grade 10/11 rows its seams name (one hop), the computer science lens, STANDARD.md, APPROACH.md, the edges file, CALENDAR.md's grade 9 rows and the CSTA id and statement files. The arithmetic, ownership, ordering, seams, checks and facts hold. As found the read failed on four FIRMs, all internal contradictions or claims the source does not support: a "five rows" count that lists six begun ids, IC5 claimed for unit 2 when unit 2's practices cell does not name it, unit 3's anchor putting a real class list of student names into a program (against STANDARD.md "Privacy and safety"), and "All go on to grade 10 or later" for a model table that includes named-box, which no grade 10 to 12 row uses. All four are fixed in frame.md and the read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-9/frame.md:68 | FIRM | self-contradiction | "Five rows begin ids a later grade owns" then lists six ids (ML-06, NT-34, HU-43, IM-10, IM-27, CE-46); the six rows are g9-ai-tour, g9-network-sketch, g9-emerging-differences (~HS-SOC-HU-43), g9-algorithm-impacts, g9-data-and-people, g9-career-interests | "Six rows begin ids a later grade owns (HS-ALG-ML-06, HS-SYS-NT-34 and HS-SOC-HU-43 in grade 10, ..." |
| docs/courses/computer-science-grade-9/frame.md:84 | FIRM | self-contradiction | Year list puts IC5 in units 1 and 2; unit 2's Practices cell names CT6, CT7, CT8, CT9, IC4, IC3, no IC5 | "IC5 pair roles that switch (unit 1)" |
| docs/courses/computer-science-grade-9/frame.md:255 | FIRM | privacy control | Unit 3 anchor runs programs "on the same class list: one names the same student every time": a student's name goes into a program, against STANDARD.md "Privacy and safety" and the frame's own unit 1 note | "run five times on the same made-up class list of invented names: one names the same name every time, one does not" |
| docs/courses/computer-science-grade-9/frame.md:247 | FIRM | claim not supported | "All go on to grade 10 or later" is false for named-box: no grade 10 to 12 row has it in model_in or model_out | "All but named-box go on to grade 10 or later (named-box is last used here); none is new in grade 9." |
| docs/courses/computer-science-grade-9/frame.md:29 | SOFT | precision | "unit 5 owns three ids ... two of them device rows": the rows call only g9-device-limits a "Device day" (operating systems and security are unplugged days with a toy page) | "one of them a device row, with toy pages on two more" |
| docs/courses/computer-science-grade-9/frame.md:218 | SOFT | precision | g9-operating-systems: "the system-diagram's OS layer is used again in grade 10's network diagrams"; no grade 10 row carries system-diagram (next is g11-infrastructure-impact) | name g11-infrastructure-impact, or say the OS layer is recalled informally |
| docs/courses/computer-science-grade-9/frame.md:212 | SOFT | uncited claim | g9-det-vs-prob "returns as review where grade 10 and 11 rows use randomness" names no row | name the rows or drop the clause |
| docs/courses/computer-science-grade-9/frame.md:84 | SOFT | label | IC5's label "pair roles that switch" is not STANDARD.md's "Be a reliable, respectful teammate and reflect on the team's work" | use the STANDARD label |
| docs/courses/computer-science-grade-9/frame.md:255,257 | SOFT | day kinds | Days 27 and 46 "trace", day 61 "unplugged, private" and day 10 "design, Application" use words outside GLOSSARY's kinds | name the kind (Understanding, Application) beside them |
| docs/courses/computer-science-grade-9/frame.md:241,244 | SOFT | table | "Used again here" column holds grade 10 rows for data-visualization and network-diagram | write "None here; grade 10 (...)" |
| docs/courses/computer-science-grade-9/frame.md:232,235,240 | SOFT | precision | Model origins name a right-grade row that is not the first (text-program g6-variable-types, trace-table g3-variable-trace, data-table g2-data-types) | acceptable; or name the first row |
| docs/courses/computer-science-grade-9/frame.md:255 | SOFT | key note | Day 28's random-pick versus front-to-back claim is right; the key should say a random order finds a target in about (n+1)/2 checks on average wherever it sits | add one line to the unit 3 key |

Counts: 4 FIRM, 8 SOFT.

For the layer above: none

For the layers below: none found without opening them (scope and sequence not opened); the scope and sequence should carry the unit 3 anchor's invented names.

Checked:
- frames.csv: 6 units, 64 days, 45 minutes, 2 a week, 32 weeks, year; 2 x 32 = 64.
- Units 13+12+7+8+11+7 = 58, plus 4 check days and 2 respond days = 64. Ranges: U1 1-13, U2 14-25, U3 26-32, check 33-34, respond 35, U4 36-43, U5 44-54, U6 55-61, check 62-63, respond 64. Teaching days 11+10+7+6+9+7 = 50.
- Weeks (days 2w-1, 2w): 33-34 week 17, 35 week 18, 62 week 31, 63-64 week 32, U4 weeks 18-22, U6 weeks 28-31, days 26-28 weeks 13-14, 38-40 weeks 19-20; a unit 1 of 12 days would put day 32 in week 16. Grade 9 core check weeks (ELA 13/20/32, Algebra I 12-13/22/32, Biology 9/16/32, World History I 10/18-19/32) and ELD week 17 match CALENDAR.md; stagger rule 4 for 9 to 12 is the finals week only.
- Check sitting minutes: day 33 25+5, day 34 10+8+12, day 62 5+12+12, day 63 8+7+7+8, all about 30 of 45. Device lesson 45-5-3-4 = 33.
- All 17 grade 9 rows placed once; 12 owned ids (ALG 3, PRO 2, DAT 2, SYS 3, SOC 2) match STANDARD.md's 12 for grade 9; ~ ids never claimed as complete; no grade 9 owned id begun in an earlier grade (only ~MS-PRO-VD-16 appears below). Orders: VD-16 before PS-01; g9-modular after both unit 1 rows; unit 3 random before unit 4 generator.
- Seams: every assumes is a grade 8 row, units match grade 8's frame; every hands_on matches the later row's assumes (g10-analyze-code, g10-evaluate-algorithms, g10-apis-docs, g10-choose-ai-type, g10-design-hcd, g10-clean-text, g10-verify-consistency, g10-visual-data, g11-data-scale-ethics, g10-network-diagram, g10-network-of-networks, g10-breach-causes, g10-history-policy, g10-emerging-impacts, g10-human-choices, g10-career-skills); empty hands_on rows marked none.
- All 20 named CSTA codes exist; statements fit the content. Three device-only ids match STANDARD.md "Devices and rooms". No Specialty id claimed.
- m7-chance-probability is math grade 7 unit 8, days 139 to 157.
- Facts: GPS a 1970s defense project; 1983 airliner shootdown (all aboard killed) and the civilian-access promise; Selective Availability ended 2000; NIST post-quantum standards published 2024; NIST SP 1270 (2022) title; first computer weather forecasts 1950s; qubit measurement gives 0 or 1; a seed makes Python's random repeatable; random-order search beats front-to-back when targets sit near the end.
- Costs 6+5+6+4+6+4 = 31. No em dashes, no UK spelling, "Curio Class" in full, no company names.
- `frame.py check`: computer-science-grade-9 0 failures.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 68: "Six rows begin ids a later grade owns (HS-ALG-ML-06, HS-SYS-NT-34 and HS-SOC-HU-43 in grade 10, HS-ALG-IM-10 and HS-DAT-IM-27 in grade 11, HS-SOC-CE-46 in grade 12)".
2. Line 84: "IC5 pair roles that switch (unit 1)".
3. Line 255 (unit 3 anchor): "two "who goes first" programs run five times on the same made-up class list of invented names: one names the same name every time, one does not".
4. Line 247: "All but named-box go on to grade 10 or later (named-box is last used here); none is new in grade 9."
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-9": {"docs/courses/computer-science-grade-9/frame.md": "8c37c5930acd4eaa"}} -->
