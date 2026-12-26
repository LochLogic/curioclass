STATUS: PASS
Line: unit theater-grades-9-to-12 18

Fourth read of docs/courses/theater-grades-9-to-12/s18.md as it now stands. The file matches the output of fix3.py exactly, all 6 swaps in place. Each swap was followed through every line of the plan that names the same thing. The one hard fault of read 3 is closed, nothing is newly contradicted, and the plan holds together. No fix4.py is needed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

For the layer above: as in read 3, a student whose pick is not yet checked reads another role aloud on day 559. No change to days.csv is needed.
For the layers below: the day 559 plan must keep the rule that only a ready role or a Unit 16 play is read aloud that day.

Checked:
- Day 559's read-aloud rule (192) against the role choice and role check (61, 63), the role slip (54, 176), the goal map row, the leave-out rows, the owed-work order (236) and the short path, which runs the same day. The slip and exit are on the student's own pick, and the pick is first read aloud after the check. Line 63's "works on a ready role" until settled agrees
- That Unit 16's plays are safe to read before the check: s16.md lines 28, 63 and 310 bar violence, sexual harm, self-harm and drug use, and its teacher checks each issue
- The writer's yes before reading aloud (61) against 54 and 236. It also covers a classmate's play read as a stand-in on day 559
- The *Uncle Vanya* and *The Post Office* row (243) against the strips, the pairing step and day 559's exit: the key fits "I picked ___ because this person wants ___"
- "Everything collected, except" (233) against lines 55, 56, 177 and 178: they agree
- The private-strip gate (236) against day 560's partners on both paths (244): they agree
- Clocks: every day, both paths and the short year's day 567, sums to 45. No clock number changed
- Marking: unchanged, none over 15 minutes on either path

Not checked: section plans, days, items (none written). No source page was opened again for this read.

unitplan.py check: 0 failures on s18.md, run on the plan with fix3.py applied.

<!-- read-hashes {"unit:theater-grades-9-to-12:18": {"docs/courses/theater-grades-9-to-12/s18.md": "9f5bf232d036f92d"}} -->
