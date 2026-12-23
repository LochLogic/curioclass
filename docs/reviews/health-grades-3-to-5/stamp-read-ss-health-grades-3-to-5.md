STATUS: PASS
Line: delta ss:health-grades-3-to-5

RIPPLE: none

No hard fault. In this layer one cell changed: day 5's note. Nothing else in this layer changed; the packet shows no other row and no change to the scope page. The frame above changed in two places, and both agree with this layer.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| data/plans/health-grades-3-to-5/days.csv:10 (day 9, `note`) | SOFT | The frame's unit 2 row serves PHW HBO1, HBO5 and HBO6. With HBO6 moved off day 5, the unit's only HBO6 tie is on its check day, and no teaching day names it. | Add PHW.HBO6 to day 7 or day 8, where added sugar and smoke are taught. |

Counts: 0 FIRM, 1 SOFT.

**Changes read**
- days.csv:6 (day 5): "HECAT.PHW.HBO6" becomes "HECAT.PHW.HBO1, HBO5".
- frame.md:309 (unit 2 row): HBO5 is added, so the row now reads "HECAT.PHW.HBO1, HBO5, HBO6".
- frame.md:77: the spoken-step rule gains "(in unit 18, half the class on day 78 and the other half on day 79, as its row, scope and days.csv set)".

**Are they right**
- HBO1 is keeping clean and HBO5 is stopping the spread of germs (data/standards/hecat-topics.txt). Day 5 teaches how family, friends, media, school and place shape health, using the influence check on a healthy habit. The tie is general but fair, and both numbers are in the frame's unit 2 row. HBO6 (lowering the risk of long-term illness) fits day 5 less well.
- The code NHES.S2.5.1 (how various things shape health) is right for day 5 and did not change.
- Unit 18: day 78 says "heard from half the class", day 79 says "the rest of the class", scope-and-sequence.md:234 says the same, and so does the frame's unit 18 row. All four agree.

**Minutes**
- Day 5: no minutes changed. A 5-minute retrieval leaves 25 of 30 for the case and the model.
- Unit 18: half of 30 is 15 children on each day. In pairs that is 7 or 8 pairs, two or three stations at a time, so three or four rounds. At about 3 minutes a round it is 9 to 12 minutes, which fits beside the day's other work.

**Safety:** nothing changed. Day 5 still says never to ask about a child's own family.

**For the lower layers:** nothing found. I did not open the lower pages for this node.

Not checked: rows and columns the packet does not show as changed, except days 6 to 9 and 77 to 79 for fit.

<!-- read-kind delta -->
<!-- read-hashes {"ss:health-grades-3-to-5": {"data/plans/health-grades-3-to-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "f7fd1db46d9bce5b", "docs/courses/health-grades-3-to-5/scope-and-sequence.md": "c4c26e3e297ecdbd"}} -->
