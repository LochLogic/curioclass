STATUS: PASS
Line: frame computer-science-grade-8 (trusted final read)

Read docs/courses/computer-science-grade-8/frame.md in full against its frames.csv and course-list.csv rows, the 18 grade 8 rows of data/progressions/computer-science.csv (13 owned ids, 5 used-again rows), the one-hop grade 7, 9, 10 and 11 rows its seams name, computer-science-edges.md, STANDARD.md, APPROACH.md, the lens, the CSTA id and statement files, docs/courses/CALENDAR.md and data/plans/calendar.csv. As found the frame failed on two FIRMs. A handed-on cross-reference gave grade 10 unit 3 the wrong course days. Unit 3's pool temperatures carried no unit, so a US reader takes "a 31 degree day" as below freezing, which is impossible as an in-data pool prediction. The structure, day arithmetic, ownership, seams, handoffs, models and safety controls all hold. Both FIRMs are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-8/frame.md:239 | FIRM | wrong fact (cross-reference) | "g10-network-of-networks (grade 10 unit 3, course days 22 to 29)": grade 10 unit 3 runs course days 21 to 28 (calendar.csv and grade 10 days.csv); 29 and 30 are its check | "grade 10 unit 3, course days 21 to 28" |
| docs/courses/computer-science-grade-8/frame.md:293 | FIRM | wrong quantity for the audience | Unit 3 day 30 "predict visitors on a 31 degree day" with no unit: in a US course 31 degrees reads as Fahrenheit (below freezing), not a day inside the pool data; day 31's "45 degree day" outside input has the same ambiguity | "an 88 degree Fahrenheit day"; "a 113 degree Fahrenheit day" |
| docs/courses/computer-science-grade-8/frame.md:66-68 | SOFT | precision | "Five more rows use seven ids": the five used-again rows carry six ~ids; the seventh, ~MS-SOC-HU-43, rides on the owned g8-emerging-debate row | "Five more rows, and the debate row, use seven ids owned in grades 6 and 7" |
| docs/courses/computer-science-grade-8/frame.md:146-147 | SOFT | internal wording | Devices says "For the lead 7 asks whether that rule changes", but For the lead 7 records the rule as decided (Cory 2026-11-26) | "For the lead 7 records the decision to keep it" |
| docs/courses/computer-science-grade-8/frame.md:124 | SOFT | minutes | End-of-unit sittings are "about 35 minutes on paper or device", but a device lesson teaches about 33; day 40's tool item is the only device part | "about 35 minutes on paper (about 33 where a part runs on a device)" |
| docs/courses/computer-science-grade-8/frame.md:136-139 | SOFT | completeness | Devices list omits the device options of day 36 (toy model on the teacher's screen or a pair's device), day 40's tool item and day 26's code items | Add "day 36's toy model and day 40's tool item where devices allow; day 26's code items where the class has one per pair" |
| docs/courses/computer-science-grade-8/frame.md:291 | SOFT | load | Day 11's sitting holds a map redraw, three incidents, a design change and a justification in about 35 minutes; tight | Name per-part minutes in the scope and sequence, or trim to two incidents |
| docs/courses/computer-science-grade-8/frame.md:76-79 | SOFT | clarity | C1 counts day 61 (the look-back) as a day outside the standards without saying why | Add "(a look-back tied to no row)" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none

For the layers below:
- data/plans/computer-science-grade-8/days.csv days 30 and 31 still read "a 31 degree day" and "a 45 degree day"; change them to "an 88 degree Fahrenheit day" and "a 113 degree Fahrenheit day" to match the frame.

Checked:
- frames.csv: 5 units, 64 days, 45 minutes, 2 per week, 32 weeks, year; course-list rows grade:8.
- Units 12+13+13+12+8 = 58, plus 4 check and 2 respond days = 64. Unit ranges 1-12, 13-25, 26-28 (check and respond), 29-41, 42-53, 54-61, 62-64. Teaching days 10+12+11+10+8 = 51. 64/18 rows is about 3.56.
- Weeks and school days: days.csv school_day agrees with every week the frame names (26/27/28 = 65/68/70, weeks 13/14; 37 = 92; 62/63/64 = 155/158/160). The core grade 8 check days named (civics 48, 49, 96, 97, 145, 146; ELA 89, 90, 125, 126; math 70, 116; science 75) match calendar.csv, and none falls on a CS check day before week 32.
- Cross-subject: math unit 4 = days 56-69 and unit 6 = days 93-115; ELA unit 3 ends on day 88 and unit 1 = days 1-30. The week numbers given for days 29-33, 43-44, 37-39 and 57-59 are right.
- All 13 owned ids are placed once, with codes that exist and fit their statements. The 7 ~ids are owned in grade 6 or 7 as the frame says (NT-35, PS-01, RD-17 and HI-39 in grade 7; HW-30, HU-43 and CE-44 in grade 6). None is a specialty id, and no partial code is claimed as complete.
- Seams: 19 distinct grade 7 assumes, all in the table. Every grade 7 unit and its day range matches grade 7's days.csv. Every hands_on matches edges.md, and each later row's assumes names the grade 8 row back. g10-design-hcd exists.
- Models: all 16 have the earliest model_out stated. packet-strip, test-table and data-visualization are the only ones with no grade 9 model_in, as the frame says.
- Minutes: device lesson 45-5-3-4 = 33, paper 40. Check sittings: 25 and 20 minutes (days 26 and 27), 30 and 30 minutes (days 62 and 63), with per-part sums that agree.
- C1: 4/51 is about 8 percent; 5/51 = 9.8 percent.
- Facts: the Fair Credit Reporting Act dates from 1970. The ASPE 2022 report on 2021 telehealth found video less used by older and lower-income adults. The LBNL report on data center energy came out in December 2024. Mitchell and others, "Model Cards for Model Reporting", is arXiv 1810.03993 (2019). The W3C, ASAN, NCDJ and CISA sources are named correctly. The archived unit is titled "Year 9 – Introduction of cybersecurity", and its six lesson titles are right (web check). The attack types map to the CIA goals correctly, and the safeguards named are preventive, kept apart from backup recovery.
- Safety and privacy: toy systems only, no student accounts, PS-05 run on the teacher's screen or saved outputs, health's disclosure steps included, and no task asks about family, health or homes. All of this matches the row notes and STANDARD.md "Generated-text tools".

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Line 239, handed-on table: now reads "g10-network-of-networks (grade 10 unit 3, course days 21 to 28)".
2. Line 293, unit 3 days 30 and 31: now reads "predict visitors on an 88 degree Fahrenheit day" and "(a 113 degree Fahrenheit day, or a day the pool is closed for repairs)".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-8": {"docs/courses/computer-science-grade-8/frame.md": "e77bc630948926da"}} -->
