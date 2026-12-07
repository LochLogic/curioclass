STATUS: PASS
Line: ss computer-science-grade-8 (trusted final read)

Read docs/courses/computer-science-grade-8/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-8/days.csv (scope columns only), against the green frame (frame.md, frames.csv and course-list.csv rows), the 18 grade 8 rows of data/progressions/computer-science.csv, and the named CSTA codes. The scope carries the frame's 5 units, 64 days, check and respond days, readiness and retrieval days, seams, device days and safety lines faithfully, and every owned row is placed and assessed after it is taught. The read found three FIRM faults: the pool temperatures on days 30 and 31 contradicted the frame's Fahrenheit values and were wrong or ambiguous for a US class; the C1 count used 52 teaching days where the frame has 51, which also threw off the shorter-path figures; and unit 5's weeks were given as 27 to 30 where the frame has 27 to 31. All three are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 30 | FIRM | fact / contradicts frame | "predict visitors on a 31 degree day": the frame says an 88 degree Fahrenheit day. A US reader takes 31 degrees as a freezing pool day. | "predict visitors on an 88 degree Fahrenheit day" |
| days.csv day 31 | FIRM | fact / contradicts frame | "a 45 degree day": the frame says a 113 degree Fahrenheit day (the out-of-data input). In Fahrenheit, 45 is cold and inside the plausible range, so the judgment loses its point. | "a 113 degree Fahrenheit day" |
| scope-and-sequence.md:40-44 | FIRM | arithmetic / contradicts frame | C1 says "5 of 52 (9.6%)", but the frame and the days give 51 teaching days (10+12+11+10+8). The fold counts follow from the wrong base: "4 of 48 (8.3%)" and "42 remaining". | "5 of 51 (9.8%)"; "4 of 47 teaching days (8.5%)"; "41 remaining teaching days" |
| scope-and-sequence.md:19 | FIRM | contradicts frame and own heading | "unit 5 weeks 27 to 30", but day 61 is school day 152, which is week 31. The frame and the unit 5 heading both say 27 to 31. | "unit 5 weeks 27 to 31" |
| days.csv day 43; scope Unit 4 Leans | SOFT | precision | "math teaches it on school days 93 to 115, before this day": math's unit runs until day 115, after school day 107. The definition itself is taught on days 93 to 96 (math days.csv), so "met" holds. | (accepted) could read "defines a function on school days 93 to 96" |
| days.csv day 9 | SOFT | consistency | "a team on the device path tries the change on the sign-up page", but the note has no cords/carry safety line. Day 9 is not a frame device day. | (accepted) |

Counts: 4 FIRM, 2 SOFT.

For the layer above: none
For the layers below: day 30 and 31 pages, exits and keys (if written) should use 88 and 113 degrees Fahrenheit; s03.md does not quote the old values (grep found none).

Checked:
- 64 rows, days 1..64 with no gaps. school_day matches the formula 5(ceil(k/2)-1)+2/+4 on every day except the six pins (26→65, 27→68, 28→70, 62→155, 63→158, 64→160), which match the frame.
- Unit spans: 1-12, 13-25, 29-41, 42-53, 54-61, which is 12, 13, 13, 12 and 8 days. Checks are on 26/27 and 62/63, respond days on 28 and 64. Teaching days: 10, 12, 11, 10 and 8, 51 in all. Weeks per unit are right after the fix.
- All 18 grade 8 progression rows are placed. The 13 owned ids are taught before they are assessed on 11, 25/26/27, 40, 52 and 62/63. The 7 "~" ids are marked "used in a new setting, not claimed". Every `assumes` row is retrieved on the frame's Seams day, and readiness checks sit on days 1, 12, 28, 41 and 53.
- All 20 codes exist in csta-2026-ids/statements. 10 of 13 owned codes are on course-level checks, as stated.
- Kinds match the frame's Day kinds list (day 47 Fluency; days 14, 22 and 57 Understanding).
- Leans: scatter plots on math days 56-69, before school day 72. Function definition on math days 93-96, before 107. ELA unit 3 ends on day 88, before 92.
- Facts: FCRA 1970; ASPE 2022 report on 2021 telehealth use (video less common for older, lower-income adults); LBNL December 2024 data center report; Mitchell and others 2019 model cards; 45 C = 113 F and 31 C ≈ 88 F.
- Shorter path: 4×45=180 and 10×45=450 minutes; 60 and 54 of 64 days.
- Safety: the toy-system and "If a student tells you something" lines are on days 1 and 3-5. Cords/carry lines are on every frame device day. There is no student tool use or accounts (day 48 is on the teacher's screen or saved outputs), and the disability test-condition line is present.
- sequence.py check: 0 failures. frame.py check: computer-science-grade-8 0 failures (note: 1 Pending marker, the base text).

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv day 30 goal: 31 degree → 88 degree Fahrenheit.
2. days.csv day 31 goal: 45 degree → 113 degree Fahrenheit.
3. scope-and-sequence.md C1 bullet: 52/9.6% → 51/9.8%, 48/8.3% → 47/8.5%, 42 → 41.
4. scope-and-sequence.md year-at-a-glance: unit 5 weeks 27 to 30 → 27 to 31.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 failing lines for the course now, so 0 new. The gate also reported "no baseline" because there are uncommitted files, contrary to the brief. Result after fixes: PASS.

<!-- read-hashes {"ss:computer-science-grade-8": {"docs/courses/computer-science-grade-8/scope-and-sequence.md": "a1d01636d3783ecb", "data/plans/computer-science-grade-8/days.csv": "25f9bd211455abb6"}} -->
