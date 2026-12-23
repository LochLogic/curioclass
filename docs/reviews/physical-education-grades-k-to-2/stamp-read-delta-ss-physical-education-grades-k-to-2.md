STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2
RIPPLE: yes. Rows and what sits under them (each unit has one section, uNN-1):
- Marking words "shown, shown with help, not yet seen" (note or goal): rows 2, 11, 12, 13 (unit 1); 22 (2); 32, 33 (3); 41 (4); 57, 58 (5); 66 (6); 79, 80 (7); 89 (8); 99, 100 (9); 110, 111 (10); 121 (11); 134 (12); 145, 146 (13); 159, 160 (14); 169 (15); 179, 180 (16); 189 (17); 199 (18); 211 (19); 218 (20); 219, 224 (21); 238, 239, 240 (22); and the course respond days 45, 70, 125, 150, 203, 228. So all 22 units are touched. The plans already use these words.
- `assess` blank to observe: rows 10 (unit 1), 21 (2), 31 (3), 40 (4), 48, 55, 56 (5), 65 (6), 78 (7), 88 (8), 109 (10), 118, 119, 120 (11), 133 (12), 158 (14). Each of these days with a page holds its end items there.
- Codes: rows 10 (adds S3.2.3; unit 1), 34 (adds S3.2.7; unit 3), 109 (adds S3.2.2; unit 10), 122 (adds S4.2.9; unit 11).
- Check time: rows 32, 33 (unit 3) and 110, 111 (unit 10).
- Conduct carried from day 109: rows 109, 110, 111 (s10.md, u10-1.md, d109 to d111).
Nothing below must change for these rows to hold.

The scope and sequence now uses the course's one marking scale. Sixty rows of days.csv changed: the scale words, 16 observation days, four code cells, the group time on days 32, 33, 110 and 111, and unit 10's conduct marks. No hard fault found.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv rows 21, 40, 48, 78, 133, 158, `codes` | SOFT | Now marked observe, but the conduct item recorded that day is not in the row's codes: S3.2.4 (21), S3.2.3 (40, 78), S3.2.7 (48, 133), S3.2.5 (158). Rows 10, 31, 65, 88, 109 and 118 do list theirs. | Add the reviewed code with "~" when the rows are next edited. |
| days.csv rows 178, 210, `assess` | SOFT | The goal records a second task carried to the check, the same as rows 31, 40, 56 and 120, but `assess` is still blank. No items exist for units 15 to 22 yet. | Set observe when units 16 and 19 are built. |
| days.csv row 98, `assess` | SOFT | Unit 9's mat-handling mark (S3.2.7) is carried from practice, but its item is dated day 99 and no practice day is marked observe. | Decide where it is recorded when unit 9 is next edited. |
| days.csv row 13, `codes` | SOFT | Exits ask S3.2.3 and S3.2.4, but the row lists only S1.2.2 and S2.2.1. Rows 34 and 122 were given this same repair. | Add SHAPE.S3.2.3; SHAPE.S3.2.4. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none. frame.md lines 68 to 82 and its unit 10 row agree with the scale, the five minutes and the day 109 conduct marks.
For the lower layers:
- d040, d065, d078, d118, d119, d120 and d133 have no `assessment: observe` line in the front matter; d010, d021, d031, d048, d055, d056, d088 and d109 do.
- s10.md splits day 109 as 3, 4, 20, 2, 1 minutes; d109.md runs 2, 5, 1, 18, 3, 1. Both make 30 and both hold the 18-minute watch.

Checked:
- All 60 changed rows, old against new, cell by cell; the JSON's new side matches the file on disk.
- All 16 observe rows have at least one end item on that day in items.csv.
- Days 32 and 33: 320 seconds a group times 3 is 16 minutes, the length of the focus block. "About five" is right.
- Days 110 and 111: 5 min 15 s times 3 is 15 min 45 s of 17. Encouragement and kindness are items s10-E6 and s10-E7 on day 109; the feeling card is s10-E5 and s10-E5r in the checks.
- Rows 34 and 122: the exits and the pages return the added codes.
- Goal, codes and note in all 222 day-list rows of the 22 unit plans match days.csv exactly.
- No "partly", "met, partly" or bare "not yet" mark is left in days.csv, frame.md, scope-and-sequence.md, the unit or section plans, or the built pages.
- unitplan.py check: PASS on every unit and section plan.
Not checked: day pages for units 14 to 22 (none built); pages whose row changed only in scale words were searched, not read in full; the gate was not run.
Fixed and re-checked: none.

<!-- read-kind delta -->
<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "437a76b3cfd41580", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
