STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2

RIPPLE: none

The one FIRM from my earlier read is resolved. The frame (frame.md:74-75) now gives unit 10 about five minutes a group while the others step on personal spots in view, and days 110 and 111 say the same. No other hard fault.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| data/plans/physical-education-grades-k-to-2/days.csv:110 (day 109) against :111 (day 110) | SOFT | Day 110 carries the S3.2.2 and S3.2.5 marks from day 109. Day 109's row lists only S3.2.5, has no `assess` value and does not mention the marks. Left open by the lead. | Day 109: add SHAPE.S3.2.2 to `codes`, set `assess` to observe, and add to the note "Conduct marks for S3.2.2 and S3.2.5 recorded today and carried to days 110 and 111." |
| days.csv:112 (day 111) | SOFT | The note does not say where groups 4 to 6 get their conduct marks and feeling card. Left open by the lead. | Add "Conduct marks carried from day 109 and the feeling card asked, as on day 110." |

Counts: 0 FIRM, 2 SOFT.

**Carried over from my earlier read.** The fresh packet's diff and hashes for this layer are identical to the earlier packet's, so nothing here changed since. I did not re-read these:
- all 43 changed rows of days.csv: `note` on 31 (days 110 and 111, and mark names on the other 29), `goal` on 11 (mark names), `assess` on 1 (day 10 gains observe);
- the 3 changed places in scope-and-sequence.md (lines 51, 67 and 255, mark names).

**Read fresh:** the frame's Assessment paragraph and unit 10 row, against days 110 and 111. The packet's own parent diff is empty, so I read the frame change from the frame file and the frame's packet.

**Minutes:** 3 groups x about 5 = 15 (15:45 at the section's 5:15), inside 17 focus minutes: 30 - 3 - 3 - 4 - 2 - 1 = 17. Two days x 15 children = 30.

**Safety and codes:** as before. One tossing lane, soft balls, never at faces, everyone else in view. S3.2.1, S3.2.2, S3.2.5 and ~S1.2.9 are right.

**For the lower layers:** nothing to list.

Not checked: rows the packet does not show as changed.

<!-- read-kind delta -->
<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "d9caa872bbdf97c3", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
