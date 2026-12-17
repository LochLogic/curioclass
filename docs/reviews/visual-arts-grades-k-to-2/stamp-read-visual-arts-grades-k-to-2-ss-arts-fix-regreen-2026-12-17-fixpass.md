STATUS: PASS
Line: delta ss:visual-arts-grades-k-to-2
RIPPLE: none

Scope columns of days.csv and scope-and-sequence.md changed as follows. Day 19 and day 129 notes: Kandinsky and Monet are now "described and linked". Day 34: adds VA:Cr1.2.Ka to the codes, adds a partner-bridge retry to the goal, and adds a scissors/tape safety note. Day 61: the Pr6.1 card is now "scored after the end-of-unit session on day 62", which fixes the old "with the showing". Day 103: the goal names the plate and the note says vessel (a jar or a plate). Day 190: the goal and note use the inside/outside-school Pr6.1.2a wording. Scope text for units 7 and 12 follows. Everything agrees with the frame. Cr1.2.Ka on day 34 is a retry of a code taught on days 25 to 31 and checked on day 33, so it is valid. sequence.py, plan.py and unitplan.py all pass. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv:104 | SOFT | The day 103 goal says "plate" and the note keeps the frame's "vessel (a jar or a plate)" wording. That is consistent but repeats itself. | none |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none (units 2, 4, 7, 9 and 12 quote the new rows; s12's end-of-unit lead-in line was fixed in its own node)
Checked:
- Day 34: Cr1.2.Ka was taught on days 25 to 31 and assessed on day 33, so a respond-day retry is valid; scissors and tape are already in the unit's supplies.
- Day 61 to day 62: the kept card is made on day 61 and scored after the day 62 session, matching s04's item table.
- Day 103 plate is consistent with the frame's "jar or plate" and the scope's "a jar or a plate".
- Day 190 matches frame unit 12 end-of-unit evidence.
- sequence.py: 0 failures; plan.py: 0 failures.
Fixed and re-checked: none. unitplan.py check: PASS (not edited).

<!-- read-hashes {"ss:visual-arts-grades-k-to-2": {"data/plans/visual-arts-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "e639f59b5b4cfd8c", "docs/courses/visual-arts-grades-k-to-2/scope-and-sequence.md": "5e13c6716035d866"}} -->
<!-- read-kind delta -->
