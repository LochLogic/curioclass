STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2
RIPPLE: yes, listed by row here. No unit plan is out of step now: the goal, codes and note of all 222 unit rows match the day lists in s01.md to s22.md word for word, so the look below is a check, not a known fault.
- Row 10: unit 1, section 1.1, day 10 (observe, S3.2.3 added).
- Row 21: unit 2, section 2.1, day 21 (observe).
- Row 31: unit 3, section 3.1, day 31 (observe). Rows 32 and 33: unit 3, section 3.1, days 32 and 33 (new group timing). Row 34: unit 3, section 3.1, day 34 (S3.2.7 added).
- Row 40: unit 4, section 4.1, day 40 (observe).
- Rows 48, 55 and 56: unit 5, section 5.1, days 48, 55 and 56 (observe).
- Row 65: unit 6, section 6.1, day 65 (observe).
- Row 78: unit 7, section 7.1, day 78 (observe).
- Row 88: unit 8, section 8.1, day 88 (observe).
- Row 109: unit 10, section 10.1, days 109, 110 and 111 (observe, S3.2.2 added, goal, note and shows). Rows 110 and 111: the same unit and days (note: about five minutes a group, conduct carried from day 109).
- Rows 118, 119 and 120: unit 11, section 11.1, days 118, 119 and 120 (observe). Row 122: unit 11, day 122 (S4.2.9 added).
- Row 133: unit 12, section 12.1, day 133 (observe).
- Row 158: unit 14, section 14.1, day 158 (observe; no day page is written yet).
- Marking words only ("met, partly or not yet" became "shown, shown with help or not yet seen"), nothing to do below: rows 2, 11, 12, 13, 22, 41, 57, 58, 66, 79, 80, 89, 99, 100, 121, 134, 145, 146, 159, 160, 169, 179, 180, 189, 199, 211, 218, 219, 224, 238, 239 and 240, and the course-level respond rows 45, 70, 125, 150, 203 and 228.
- Not affected beyond those words: units 9, 13, 15, 16, 17, 18, 19, 20, 21 and 22. Of the 22 units, 12 are affected: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12 and 14.

What changed: the 16 observation days are now marked `observe`, codes were added on days 10, 34, 109 and 122, days 32 and 33 state the real group time, day 109's goal and note name the two conduct marks, days 110 and 111 follow, and the marking words match the one scale in frame.md and DEFAULTS.md. All of it is right and nothing above contradicts it.

**Rows changed.** The 18 rows named in the task are all changed. The JSON shows 60 changed rows, so 42 more differ: 34, 110, 111 and 122 in substance, and the 38 marking-words rows listed above. scope-and-sequence.md also changed in three places, all marking words. The JSON leaves out the `shows` column, so day 109's shows were read from the file on disk.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| data/plans/physical-education-grades-k-to-2/days.csv, days 21, 40, 48, 78, 133, 158, `codes` | SOFT | Each day records a carried conduct item whose code is not in its row: S3.2.4 (s02-E4), S3.2.3 (s04-E6), S3.2.7 (s05-E8), S3.2.3 (s07-E4), S3.2.7 (s12-E8), S3.2.5 (s14-E6). Day 10 and day 109 now list theirs. These six are review codes, and the notes of the check days name them as review from practice (days 22, 41, 57, 79, 134, 159), so nothing is contradicted. | Optional. If wanted, add the code with a `~` to each row in one pass, with the matching day list lines. Leaving them is sound. |

Counts: 0 FIRM, 1 SOFT.

For the layer above: frame.md lines 73 to 77 name only unit 10 as taking about five minutes a group. Unit 3 also takes about five once changes and reserve time are counted. Its tasks still take three minutes, so the frame's "two to three minutes" holds. A few words for unit 3 would make it plain.

For the lower layers:
- The front matter of d040, d065, d078, d118, d119, d120 and d133 has no `assessment: observe`. The pages do hold and watch the item.
- Day 158 has no page yet and its `shows` is empty. Its items (s14-E1a, s14-E6) and the watch are in s14.md and u14-1.md.

Checked:
- `assess` = observe: all 16 days have at least one `end` item in items.csv, and no day with an `end` item is left blank. The 15 written day pages place the item and watch it. The unit plans carry it to the check: day 10 to 11 and 12, 21 to 22, 31 to 32 and 33, 40 to 41, 48, 55 and 56 to 57 and 58, 65 to 66, 78 to 79, 88 to 89, 109 to 110 and 111, 118 to 120 to 121, 133 to 134, 158 to 159.
- Added codes: day 10 S3.2.3 fits s01-E3a and s01-E3b. Day 109 S3.2.2 fits s10-E6. Day 34 S3.2.7 fits the equipment rule in its goal and errors F to I in s03.md. Day 122 S4.2.9 fits the calm step in its goal.
- Days 32 and 33: tasks are 30 + 30 + 75 + 15 + 30 = 180 seconds, three minutes. With 90 of reserve and 50 of changes a group takes 320 seconds, about five minutes. Three groups take 960 seconds, the 16 minutes in s03.md, d032.md and d033.md. Groups 1 to 3 and 4 to 6 agree in all of them.
- Day 109: goal, codes and note match the frame's unit 10 row ("recorded on the last Fluency day and carried"). The shows map the encouraging word or gesture to s10-E6 and the kind act to s10-E7. s10.md items 6 and 7 and d109.md use the same prompts. Thirty turns of 32 seconds plus six changes of 10 make 17 of the 18 minutes.
- Days 110 and 111: s10.md gives 5 minutes 15 seconds a group, "about five", as frame.md says.
- unitplan.py check for the course: PASS on every unit and section plan.

Fixed and re-checked: none. Nothing was edited.

<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "437a76b3cfd41580", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
<!-- read-kind delta -->
