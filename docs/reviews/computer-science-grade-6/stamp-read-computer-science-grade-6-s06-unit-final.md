STATUS: PASS
Line: unit computer-science-grade-6 06

Read s06.md (Systems, history and choices, days 54 to 61) cold with its plan_facts view, against the frame row for unit 6, the frame's year-end check and sensitivity lines, the scope's unit 6 section and course-level checks, days.csv rows 54 to 64, and the progression rows the unit places. The day list matches days.csv; kinds (4 understanding, 4 application), codes, practices, retrieval days, the day 62 course-check lesson one standing for the end test, day 61's unscored claim and the sensitivity controls (Dorothy Vaughan's segregation as sourced fact, photo case with health's steps, no home-device questions, no companies) all agree. The greenhouse loop key (24 off, 25 on, 23 off; first mismatch at 25 under "above 25") traces correctly, and every timing sums to 45. Two facts I doubted were checked at source: the WR-40 weather memo (August 1969, after 1958 NMC machine charts improved by forecasters, figures 3 and 4) and the IMLS FY2019 table S1 (299,445 computers, 224.0 million sessions). Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-6/s06.md:38 | SOFT | readiness | Day 59 retrieval (g6-careers-ct) gives no expected answer | Add the expected answer, e.g. "Both go one step at a time in order and stop at the first place it goes wrong." |
| docs/courses/computer-science-grade-6/s06.md:49 | SOFT | look-for | Item 2 look-for asks for the task, but the meeting sample never states the bakery cabinet's task | Add "so the bread stays fresh" (or the stated job) to the sample |
| docs/courses/computer-science-grade-6/s06.md:97 | SOFT | time | 30 seconds per written analysis answer is tight for items 3 and 4; day 63's marking is not counted anywhere | Allow about 90 minutes for day 62, and name day 63's marking time once |
| docs/courses/computer-science-grade-6/s06.md:105 | SOFT | supplies | The frame's unit 6 supplies cost ($4) is not carried | Add "about $4 in printing" to the supplies line |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day list vs days.csv (unitplan.py check PASS); kinds; codes and skills per day; retrieves 54 to 61 (incl. g6-cia-practice on 60)
- Day 62 items against the frame's lesson one (four ids, about 10 minutes each: 3 + 40 + 2 = 45); unseen cases, not reused from exits or the era pack
- Exits 54 to 61 and items 1 to 4 keyed with look-fors and two samples; error letters one mistake each
- Timings: day 57 (3+3+8+12+10+5+4 = 45), four-device rotation (16 places for 15 pairs), day 64 (5+12+15+10+3 = 45)
- Facts: NASA Vaughan account, ARPANET 1969, IMLS FY2019 (fetched), WR-40 (fetched), FTC 2022 statement named with date; SSA kept as browser check
- Sensitivity and safety controls per frame; APPROACH fields present (seven unplugged days counted, paper path, tech-staff line)
- Standards grep: MS-SYS-HW-30, MS-SYS-HW-31, MS-SOC-HI-38, MS-SOC-HU-43

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-6:6": {"docs/courses/computer-science-grade-6/s06.md": "848e8dc0aaa4b22f"}} -->
