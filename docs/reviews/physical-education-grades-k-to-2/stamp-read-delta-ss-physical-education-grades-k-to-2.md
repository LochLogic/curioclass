STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2
RIPPLE: none

The marking words changed across the scope and the day notes, days 10 and 109 became observe days, and codes changed on days 34, 109, 110, 111 and 122. Each added code is practiced, watched or carried where it is claimed, and the frame, scope and days.csv agree.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| data/plans/physical-education-grades-k-to-2/days.csv days 32 and 33, note | SOFT | The note says two to three minutes a group. Unit 3 allows three minutes of tasks plus reserves, and the day pages allow 320 seconds a group. The day still fits. Unit 10 had the same gap and was corrected. | Old: "two to three minutes a group". New: "about five minutes a group, reserves included". Refresh the s03.md day list after it. |
| data/plans/physical-education-grades-k-to-2/days.csv day 31 (also 21, 40, 56, 118, 119, 120 and others), assess | SOFT | Days 10 and 109 now say observe, but other days that hold a carried end item are blank. The day 31 page itself says "assessment: observe". | Set assess to observe on day 31, then sweep the other days that hold an end item. |
| data/plans/physical-education-grades-k-to-2/days.csv day 10, codes | SOFT | The note records the takes-turns conduct mark, but S3.2.3 is not in the codes, unlike day 109, which lists both of its conduct codes. | Old: "SHAPE.S3.2.4". New: "SHAPE.S3.2.3; SHAPE.S3.2.4". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none

Checked:
- Day 34: S3.2.7 matches the goal ("an equipment rule") and exit s03-X34d.
- Day 109: S3.2.2 and S3.2.5 are both watched (s10-E6, s10-E7) after teaching on days 103 and 106.
- Days 110 and 111: S3.2.2 and S3.2.5 are carried from day 109, and S3.2.1 is asked live (s10-E5, s10-E5r).
- Day 122: S4.2.9 matches the goal ("a calm step") and exit s11-X122c.
- A script compared every unit plan day list with days.csv: goals, codes and notes match with no differences.
- A search of days.csv finds no old marking words. No space, equipment, balloon or allergy wording changed in the rows.

Fixed and re-checked: none (reader edits nothing).

<!-- read-kind delta -->
<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "f6e1eea4a98fff21", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
