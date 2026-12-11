STATUS: FAIL
Line: unit computer-science-grade-6 3

I read docs/courses/computer-science-grade-6/s03.md in full with its facts from data (plan_facts.py). I checked it against the frame (unit 3 row, Devices, Safety, Sensitivity reads, the mid-year course-level check, Cross-subject math), the scope and sequence (unit 3, Readiness and retrieval, Course-level checks, Shorter path), the days.csv rows for days 26 to 39, the four owned progression rows and their assumes and hands_on rows, the computer science APPROACH, the lens and UNIT-PLAN. The day list, kinds, codes, retrievals, device and unplugged days, the shorter path folds and the day 37 item minutes all agree with the layers above. Items 1 to 3 key correctly on tracing. Before the fix, item 4 (MS-DAT-DC-24) reused the numbers of the day 36 worked comparison: two observed counts of 4 and 6, a blank for the other group's only row, a fill of 5, and totals of 10 against 15. Only the story was new, so a student who remembered day 36 could answer it from memory (UNIT-PLAN rule 4). That is one FIRM, now fixed. The verdict as found was FAIL, and it is PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-6/s03.md:71 | FIRM | item reuses worked numbers (rule 4) | Item 4's Bead Tray used the same numbers as day 36 (4 and 6, a blank, a fill of 5, totals 10 and 15), so the remembered answer was the key | Rows changed to (ticket 4, Amber, 7) twice, (ticket 7, Amber, 5), (ticket 8, Blue, blank); typical count 6; key, both samples and totals changed to 12 and 18 (done) |
| s03.md:96 (field 8) | SOFT | tool field | The built-in properties view (days 29 and 37) has no key or light mark. The link goes to the frame's For the lead, not to a course TOOL-ASKS.md (the file does not exist yet) | Mark the properties view "(key)" on days 29 and 37, and link TOOL-ASKS.md once it exists |
| s03.md:40 (supporting questions) | SOFT | device fit | "Each student edits and compares two copies" on day 36 sits uneasily with one device per pair | Say "each pair edits two copies; each student writes the comparison" |
| s03.md:33 | SOFT | device fit | Day 33's individual chart and step trace (9 minutes) does not say whether it is done on paper or at the pair device | Add "on paper" to the individual evidence |
| s03.md:119 (field 10) | SOFT | source detail | The FDA 2013 guidance is cited with "Read the continuous monitoring section". I did not confirm that section exists | Mark it "source to check" until the section is confirmed |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: any item or answer-key file built from item 4 for day 37 must use the new Bead Tray numbers (Amber 7, 7, 5; Blue blank; fill 6; totals 12 and 18), and its key read should run again.

Checked:
- Day list word for word against days.csv (days 27 to 36: kind, goal, codes, note, school day); days by kind 8 and 2; weeks 13 to 17
- Retrieval rows and days match days.csv `retrieves` and the scope's readiness table; no readiness check is needed (every assumed row is grade 5)
- Day 37 items against the frame and the days.csv note (5, 5, 14 and 10 minutes; 3 + 4 + 34 + 4 = 45; the 40-minute version is 33 minutes); MS-DAT-IM-28 is not scored
- Keys traced: item 1 (cell counts 4 and 8; 0.4 off), item 3 (sorted 2, 3, 5, 6, 7, 9; clay Top 5, Lower 6), item 4 (12 and 18), and the retrieval keys
- Timing arithmetic for days 33, 36, 37 and 39
- Device, cord, paper path and part-met lines; day 30 sensitivity and the invented profiles; the shorter path matches the scope
- Field 2 anchor, carried and withdrawn steps, 5 unplugged days counted, practices by day; the error register has one mistake per letter
- FTC page: "May 2026" date confirmed (one web fetch)
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md line 71, item 4: new Bead Tray counts (7, 7, 5, blank; typical 6), with the key and both samples changed to totals of 12 and 18.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-6:3": {"docs/courses/computer-science-grade-6/s03.md": "1dbebdc7c5a73044"}} -->
