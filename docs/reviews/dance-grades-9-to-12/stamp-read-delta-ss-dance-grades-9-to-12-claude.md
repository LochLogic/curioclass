STATUS: PASS
Line: delta ss:dance-grades-9-to-12
RIPPLE: none (the unit plans for units 5, 7, 10, 12, 14, 15 and 18 already match the frame, the scope and days.csv; nothing below needs a change)

The ss node's own diff since its last read is empty: neither scope-and-sequence.md nor the read columns of days.csv changed. The parent diff is the frame: change-log items 1 to 8 (unit 7 Benguelê wording; one concert week, week 31, in the unit 5, 10 and 15 rows and lines 168-169; unit 12 led-rehearsal look-for rotating across days 356, 360 and 362; unit 14 end as showing with revision record, peer discussion, kept pieces). I read the frame's Units table rows for units 5, 7, 10, 12, 14, 15 and 18 and the Course-level checks bullet in full. I checked them against the scope's unit 5, 7, 10, 12, 14, 15 and 18 sections, the Course-level checks table and the Shorter path lines, and against days.csv days 154, 170, 313, 356, 360 to 363, 437 to 439, 464 to 474, 586 to 596 and 612 to 615 (goal, assess, note). Every scope line agrees with the frame and the data:
- Concerts: day 154, day 313 and days 471 and 472 are all "week 31", the same in the frame, the scope and the days.csv notes. No "weeks 31 and 32" is left in the scope.
- Unit 7: scope line 205 names only "Benguelê's setting", so it has no ground or aerial claim to contradict day 170's new goal.
- Unit 12: scope lines 300 to 302 give ten leaders a day on days 356 (revision), 360 (dress rehearsal) and 362. This matches the frame row and the day 362 note: 10 × 2 min = 20 min.
- Unit 14: scope lines 339 to 341 (437 showing and revision record, 438 peer discussion, 439 kept pieces) match the new frame row id by id.
- Unit 15: scope lines 360 to 362 put 15 turns of 90 seconds on day 467 (the rehearsal before the technical runs 468 and 469) and 15 on check day 470, with marks closed on day 470. This matches the frame's "half the class on the rehearsal day before the technical runs and half on the check day" and the day 467 note: 22.5 min. Short path line 521 keeps day 467's turns in the 467+468+469 merge, and day 470 stays whole.
- Unit 18: scope line 420 gives five 5-minute turns on days 587, 589, 591, 593 and 595 and the last five on day 596, marks closed on day 596. This matches the frame's "a few a day on the led-rehearsal days before it, the last on the checkpoint day" and the days.csv notes: 25 of 28 teaching minutes.
- Unit plans: s07, s11, s12, s15 and s18 carry the same wording and rotations.
- Mechanical check: `python -X utf8 scripts/unitplan.py check dance-grades-9-to-12` gives PASS for s01 to s19 and exits 0.

Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/frame.md:360 (unit 15 row) | SOFT | wording | The end-of-unit parenthetical reads "(the concerts, then the capstone)". The scope (line 360, "End over four days") and days.csv day 470 open the end with the led rehearsal. The row's body does name the led rehearsal, so the row does not contradict the scope. | Optional: "End-of-unit assessment (a led rehearsal, the concerts, then the portfolio and capstone)". |
| docs/courses/dance-grades-9-to-12/scope-and-sequence.md:476 | SOFT | wording | "the unit ends with its concert the day before the year-end sitting" is loose. The concerts are on days 154, 313 and 471 to 472, but the units end on days 158, 318 and 478. It is true only of the unit's last day, not of the concert. | Optional: "the unit ends, after its concert, the day before the year-end sitting". |

Counts: 0 FIRM, 2 SOFT.
Data fixes for the lead: none
For the layers below: none
Fixed and re-checked: none (final read)

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"ss:dance-grades-9-to-12": {"data/plans/dance-grades-9-to-12/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "3bf76092272e647f", "docs/courses/dance-grades-9-to-12/scope-and-sequence.md": "e4237c6a62ed199c"}} -->
