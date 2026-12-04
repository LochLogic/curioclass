STATUS: FAIL
Line: scope dance-grades-3-to-5 (trusted final read, align up)

Read the scope and sequence (461 lines) and all 192 rows of days.csv in full against the green frame, its frames.csv row and the da grade 3 to 5 progression rows. Structure, day counts, check weeks, ids, school days, weekly sessions and minutes all match the frame. The read fails on one rule: three Cn10 own-life tasks at day level (one of them scored) carry no invented or public option marked the same.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/plans/dance-grades-3-to-5/days.csv:96 (day 95) | FIRM | Cn10 own-life option | Day 95's scored written item for DA:Cn10.1.4a (words file: "Link a dance's main idea to your life and say how they match") reads "an unseen described dance main idea linked to an experience, alike or different", and the note carries only the minute budget. No invented option and no "marked the same" appear in the row. The frame's unit 6 evidence line requires "(the student's own or the invented child's, marked the same)", and day 87 and day 31 carry it. The scope's line for it (scope-and-sequence.md:236-237, "day 95, written (DA:Cn10.1.4a, DA:Cn11.1.4a)") does not carry it either. | In day 95's goal, after "linked to an experience", add ", the student own or an invented child's, marked the same,". At the end of its note, before "Weekly path: session 15.", add "The invented-child option is marked the same; health steps if a student tells something." Optionally, on scope line 237, change "day 95, written (DA:Cn10.1.4a, DA:Cn11.1.4a)" to "day 95, written (DA:Cn10.1.4a with the invented-child option marked the same, DA:Cn11.1.4a)". |
| data/plans/dance-grades-3-to-5/days.csv:30 and :94 (days 29 and 93) | FIRM | Cn10 own-life option | Days 29 (codes DA:Cn10.1.3a; DA:Cn11.1.3a) and 93 (codes DA:Cn10.1.4a; DA:Cn11.1.4a) have every student say the like-me frame aloud in pairs ("The dance shows ___. It is like ___."). That frame ties the dance to the student's own life (Cn10.1.3a "your own relationships"; Cn10.1.4a "your life"). Neither row offers the invented-child or story-character line, though the frame's like-me model is defined "with an invented child's line beside it". The notes say only "The frames were met on days 5 and 7 of the unit" and "The frames were met on days 6 and 7". | In day 29's goal, change "The like-me and two-ties frames said aloud" to "The like-me frame (the student own relationship, an invented child's or a story character's, marked the same) and the two-ties frame said aloud". In day 93's goal, change "The like-me and style-and-era frames said aloud" to "The like-me frame (the student own experience or an invented child's, marked the same) and the style-and-era frame said aloud". |
| data/plans/dance-grades-3-to-5/days.csv:114 (day 113) | SOFT | show items | Day 113 asks each student for two show items at the teacher's spot: one artistic trait shown in a move (DA:Re9.1.4a) and the class phrase as locking and as popping (DA:Re7.1.4b). The frame's Scored evidence bullet allows "at most one a student a day". The frame's own unit 7 evidence line assigns both, so the scope is not wrong against the frame. | Add to day 113's note: "The trait move and the locking-and-popping phrase are one show turn of about 2 minutes a group; the trait is seen inside the two-ways phrase." Or move the trait show item to a look-for on day 112. |
| docs/courses/dance-grades-3-to-5/scope-and-sequence.md:409 | SOFT | scope vs days (weekly path) | Line 409 says that "on the merged path the rehearsal follows the critique inside the same session", but days.csv does not do this in three units. Unit 2 has its critique on day 26 (session 12) and the rehearsal on day 27 (session 13). Unit 6 has days 90 (session 12) and 91 (session 13). Unit 9 has days 139 (session 5) and 140 (session 6). Nothing is dropped, so what is taught does not change. | Change "inside the same session" to "inside the same session (units 1, 3 to 5, 7, 8 and 10 to 12) or at the start of the next (units 2, 6 and 9)". |
| data/plans/dance-grades-3-to-5/days.csv:34 (day 33) | SOFT | wording | The minute line reads "cool-down 4, cool-down and room back 4". The sum is right (40), but the cool-down is listed twice. | Change it to "a seated cool-down 4 (year 3 has no goal line), stretch and room back 4". |

Counts: 2 FIRM, 3 SOFT.

Checked:
- Unit order, unit day counts (16, 16, 16, 12; 16, 16, 16, 12; 17, 17, 14, 12), and per-year (64) and band (192) totals against the frame and frames.csv (12 units, 192 days, 40 minutes, 2 a week, 96 weeks).
- Every one of the 63 grade 3 to 5 ids from the 24 da progression rows sits in days.csv, and only in its own grade's year. Skills columns are in the right year.
- Ladder: every code on every unit check day and course-level check day appears on an earlier teaching day (scripted, no gaps).
- school_day: recomputed from the scope's own formula for all 192 rows, all match. Week mapping gives check weeks 17 and 26 (years 3 and 4) and 18 and 26 (year 5).
- Check days: the unit checks are the third-last and second-last days. Units 4 and 8 have one showing. Unit 12 has two showings (190, 191). Respond days follow.
- Course-level check codes on days 33, 51, 97, 115, 163 and 179 match the frame's table item by item, including the parts left unsampled and why. The 42-of-63 unsampled count and lists are correct.
- Minutes: showing day 40, written day 37, retrieval day 40, mid-year check 40, year-end check 38. The shorter-period (30 minute) budgets fit.
- Written items are three or fewer on every written day.
- Once-a-week path: every unit's session merges match the scope table and the frame's counts (8, 8, 7, 5; 9, 8, 6, 5). Check sessions fall in weeks 17/18 and 26, with respond one week later. Unit 12's five sessions match the frame's list.
- Fold-in days (6, 9, 22, 42; 72, 85, 104, 122; 142, 150, 159, 167) are unassessed practice days. Moving them out drops nothing assessed.
- Retrieval on day 2 of each unit matches the frame's seams. Year 3 carries the by-course-order reteach.
- Cross-subject weeks against data/plans/calendar.csv:
  - science grade 4: units 1 to 2 run weeks 1 to 10, unit 3 runs weeks 11 to 14.
  - science grade 5: unit 1 runs weeks 1 to 4.
  - ELA grade 3: unit 1 runs weeks 1 to 8.
  - ELA grade 5: unit 3 runs weeks 17 to 25.
- Cn10 rows: day 21, day 31, day 51 and day 87 carry the option. Days 29, 93 and 95 do not (FIRM above). Cn10.1.x b and Cn10.1.5a tasks are not own-life.
- Safety and sensitivity lines in day notes match the frame's unit hazards (hazards and controls on every day 1; spins, jumps, found sound, outdoors, light, umbrellas, rooftop).
- Dated facts restated in the scope and days.csv match the frame and are correct from known record: Esplanade 1975, Accumulation 1971, Triadic Ballet 1922, Beach Birds 1991, Stomp 1991, The Firebird with Tallchief and Chagall, Fuji Musume's shamisen and on-stage costume change, the frevo umbrellas. Neither the scope nor days.csv has a museum link.
- Scripts: frame.py check gives "dance-grades-3-to-5: 0 failure(s)". frame.py calendar, stale.py check (0 failures) and check_safety.py (clean) print no line naming this course.

Not checked:
- unit plans, sections and days pages (below; align up)
- web lookups of the works (none of the dated facts restated here were in doubt; the frame's own facts are its layer's)

<!-- read-hashes {"ss:dance-grades-3-to-5": {"data/plans/dance-grades-3-to-5/days.csv": "60f2c8b64aafae8c", "docs/courses/dance-grades-3-to-5/scope-and-sequence.md": "555e66a3679215cc"}} -->
