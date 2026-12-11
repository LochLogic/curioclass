STATUS: PASS
Line: unit computer-science-grade-6 4

I read docs/courses/computer-science-grade-6/s04.md in full with its facts from data (plan_facts.py). I checked it against the frame (unit 4 row, Swap or leave out, Devices, Sensitivity reads, the year-end check's unit 4 items), the scope and sequence (unit 4), the days.csv rows for days 40 to 46, the progression rows g6-ml-hypothesis and g6-hcd-evaluate with their assumes and hands_on rows, the computer science APPROACH, the lens and UNIT-PLAN. Days, kinds (3, 1, 1, 1, 1), codes, retrievals, device days (41 and 42) and unplugged days (40, 43, 44), the leave-out path, the day 45 items and every hidden-output key I traced (item 1, X, Y, X, Y; the exits for days 40 to 44; the respond retry) are consistent. Timings fit: day 45, 3 + 3 + 16 + 16 + 3 + 4 = 45; days 41 and 42, 3 + 3 + 6 + 24 + 5 + 4 = 45; day 44, 3 + 5 + 24 + 8 + 5 = 45; day 46, 5 + 8 + 26 + 6 = 45. The read found no FIRM, so the verdict as found is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:14 | SOFT | wording | "pupils" is British usage | Change it to "students" |
| s04.md field 8 | SOFT | broken link | It links TOOL-ASKS.md, which does not exist in the course folder yet | Point the link at frame.md#for-the-lead only, or keep it until the file exists |
| s04.md field 8 | SOFT | tool name | It says "`code-editor` workbench's toy classifier", but the frame calls it "a toy classifier in the page" | Use the frame's wording |
| s04.md field 6, letter A | SOFT | source | The source is given as "Computer science lens, common misconceptions", but the lens marks that list "from memory" | Add "(from memory)" |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day list word for word against days.csv; header days, school days 95 to 111 and weeks 19 to 23
- Retrievals for days 40 to 44 match days.csv `retrieves`
- The day 45 items match the frame and the days.csv note (hypothesis, chosen inputs, outputs, revision; two principles with evidence and the user most affected); paper path part met
- Keys traced for item 1, the exits for days 40 to 44 and the respond retries
- Timing arithmetic; device and station plan for 30 students and 15 devices
- Leave-out path (days stay in the calendar, day 63 swap, grade 7 readiness checks); family note
- Sensitivity guard for days 43 and 44; no people pictures; offline tool
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-6:4": {"docs/courses/computer-science-grade-6/s04.md": "d47cda57ebddbc01"}} -->
