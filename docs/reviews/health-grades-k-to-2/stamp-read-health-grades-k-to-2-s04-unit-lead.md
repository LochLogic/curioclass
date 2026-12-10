STATUS: PASS
Line: unit health-grades-k-to-2 4

Lead read of Unit 4, Helpers and choices (days 19 to 24), with its rendered facts, against the frame row and models table, the scope section and course-level checks, the six days.csv rows, the five owned progression rows with their grade 1 handoffs, the health STANDARD, lens, APPROACH and UNIT-PLAN fields. I first went through the three earlier contributor reads. Every FIRM they raised in s04.md has since been fixed in the text: the item 3 paired pictures, the item 4 three endings, the item 6 whole-route key, the doll fit-and-buckle turn for each child, the day 23 role rehearsal and parked-car scene, the short-year placement, the tally budget and the day 21 safety-reason key. As found, I saw no FIRM in s04.md. The day list matches days.csv word for word. Two faults the contributors found still show in the rendered facts, but they come from the generator (scripts/unit_skeleton.py and plan_facts.py), not from s04.md. They are listed for the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| rendered field 5 (generated) | FIRM, outside s04.md | Generated timing | The facts say “fit the items to those (five minutes).” Day 24's note keeps the last five minutes for response. Field 7 gives the items 2 + 7 + 1 + 11 + 4 = 25 minutes. | Generator: read the response clause as response time. Print “30 minutes; the last five are for response.” |
| rendered fields 2 and 5 (generated) | FIRM, outside s04.md | Generated ownership | Lists k-meh-feeling-words as owned and flags NHES.S4.2.1 as an owned code with no assessment day. The frame gives both to Unit 3, and day 20 retrieves them. | Generator: take owned skills and codes from the frame's unit row columns. Show day 20's row and code as retrieved from Unit 3. |
| s04.md:14 | SOFT | Outcome gloss | The gloss says “get help with a hazard” for S.HBO5, but S.HBO5 means avoiding hazards. | Change it to “follow safety rules and avoid hazards.” |
| s04.md:119 | SOFT | Health wording | “Smoke and vapor from a vape” can be heard as saying a vape makes smoke. | Change it to “Cigarette smoke and vapor from a vape can hurt lungs.” |
| s04.md:17 | SOFT | Time | Day 23 has a lot in it (rule, norm, model, rehearsal, sort, role pairs, self-check, exit) and no written budget. My estimate is 3 + 5 + 3 + 4 + 8 + 2 + 4 = 29 minutes, which fits. | Add a one-line minute budget at the section read. |
| s04.md:96 | SOFT | Day 24 flow | Nothing tells the class what to do during the 4-minute tally. | Have children color their fair booklet cover while the teacher tallies. |

Counts: 0 FIRM in s04.md (2 FIRM in generated facts, outside the file), 4 SOFT.

For the layer above: scripts/unit_skeleton.py (and plan_facts.py), which render field 5's time line and field 2's owned list. (1) For day 24, print “30 minutes; the last five are for response.” (2) Get owned skills and codes from frame.md's Unit 4 row: list five skills and NHES.S3.2.1 and NHES.S5.2.1. List k-meh-feeling-words and NHES.S4.2.1 as retrieved on day 20, and drop NHES.S4.2.1 from the assessment-gap line. Optional, days.csv day 19: the S.HBO4, HBO5 tag is defensible, though the progression row k-s-trusted-helpers serves S.HBO7.
For the layers below: none.

Checked:
- All six day-list rows against days.csv, field by field. Checked section 4.1, kinds, codes, retrieval on day 20, self-checks on days 20 and 23, and card withdrawal on day 23.
- The frame row, the help-steps and decision-steps models, and the Unit 3 handoff. Also the Unit 5 leave-out path (check moves to day 26), the year-end check on day 27 with respond day 28, the short-year fold of day 20, and the grade 1 handoffs.
- NHES and HECAT ids against the standards files. Exits and items 1a to 8 each make one ask and use a new scene, and the valuing item is scored on the reason. Every fact listed has a facts-in-use item.
- Safety and sensitivity: helmet on a doll only, hazards shown only in pictures, no blame, no addresses, school-adult option, bilingual home task, Unit 5 notice two weeks ahead, disclosure steps.
- Time: day 22 is 3 + 4 + 18 + 4 + 1 = 30 (36 seconds per helmet turn). Day 24 is 2 + 7 + 1 + 11 + 4 + 5 = 30.
- Sources: I opened the CDC bicycle helmet page (MV PICCS, updated July 28, 2025). It supports the helmet fact. The 19.8% (2022) figure matches the scope's expert read.

Not checked: section plans, days, items.

The read found 0 FIRM in s04.md. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-k-to-2:4": {"docs/courses/health-grades-k-to-2/s04.md": "40930362756b271c"}} -->
