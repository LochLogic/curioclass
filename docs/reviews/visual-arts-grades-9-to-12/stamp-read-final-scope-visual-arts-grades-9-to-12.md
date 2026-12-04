STATUS: FAIL
Line: scope visual-arts-grades-9-to-12 (trusted final read, align up)

Read scope-and-sequence.md and all 640 rows of days.csv against the green frame, the frames.csv row, the 24 va-g9 to va-g12 progression rows and the arts lens and APPROACH sections. Structure, counts, checks, evidence days, ids, merges and fold-ins all align. One FIRM fault: a Cn10 own-life task in unit 18 has no invented or public option.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/plans/visual-arts-grades-9-to-12/days.csv:572 (day 571, 18.11) | FIRM | Cn10 own-life option | The VA:Cn10.1.IIIa goal "Naming the social, cultural, historical and personal knowledge that steers a making choice" asks for the student's personal knowledge. The row has no invented or public option and its note is empty. The frame's unit 18 row and its Sensitivity reads require "(the student's own, or an invented or public person's, marked the same)". Day 565's brief has no option either, and day 562's invented option is for the audience, not the knowledge. | Change the goal to: "Naming the social, cultural, historical and personal knowledge (the student's own, or an invented or public person's, marked the same) that steers a making choice, with sources cited as in the essay" |
| days.csv:169-170 (days 168, 169); scope-and-sequence.md:153-155 | SOFT | frame drift (medium) | The frame's unit 7 row gives "drawing, ink wash or foam-plate print", with foam-plate step cards and a ballpoint free path. Days 168 and 169 change the option to collagraph and keep foam-plate only as the reteach. This sits inside the frame's printmaking line ("foam-plate and collagraph, Levels 1 and 2") but not inside its unit 7 row. | Either offer the one-color foam-plate print as a fourth medium choice on day 168, or record the swap for the lead under For the lead so the frame's unit 7 row can be updated. |
| days.csv:207, 367, 405 (days 206, 366, 404) | SOFT | baseline days | The scope (line 38) says every unit takes its baseline look on two practice days, one group each, with both days named in the notes. Units 8, 13 and 14 name only one "Baseline look begins" day and no second group. | Add "Baseline look, second group" to the note of one later practice day in each unit, for example day 208 (8.8), day 367 (13.7) and day 408 (14.10). |
| days.csv:417 (day 416, 14.18) | SOFT | Cn10 option wording | "the personal or invented thread added": the invented option is there, but "marked the same" is missing on this row. | Change it to "the personal or invented (or public person's) thread added, marked the same". |
| days.csv:170 (day 169) | SOFT | safety wording | The collagraph steps say "seal it and let it dry" but do not name the sealer, and the frame bans solvents. | Change to "seal it with diluted white glue or a water-based acrylic medium labeled non-toxic". |
| days.csv (unit 2, days 13-44) | SOFT | day kinds vs frame | The frame says the shortest paired unit (32 days) runs 8 understanding, 5 fluency and 14 application days. Unit 2 runs 10, 6 and 11. | Either note the variance in the scope's unit 2 line, or retag two of its later understanding days as application where they are making or drafting. |
| days.csv (units 17, 18, 19) | SOFT | fluency count | The frame's Day kinds line asks for five or six fluency days a unit in high school. Units 17, 18 and 19 have 3 each. | Add a line in the scope that Level 4's student-led units take fewer fluency days, or retag two drill-like application days in each unit as Fluency. |
| days.csv:636 (day 635, 19.35) | SOFT | code vs skill | The code VA:Cr2.1.IIIa sits under the skill va-g12-exhibit, whose standard does not hold that id. | Set skills to "va-g12-exhibit; va-g12-studio", or leave the code off this unassessed studio day. |
| scope-and-sequence.md:52 | SOFT | retrieval table | The table says va-g8-show is retrieved on unit 1 day 9. Day 9's retrieves cell holds va-g8-look, va-g8-museum and va-g8-craft, not va-g8-show. | Change it to "Unit 1 day 9 (va-g8-museum), unit 5 day 2 (day 122)", or add va-g8-show to day 9's retrieves. |
| days.csv:511 (day 510, 16.30) | SOFT | inherited wording | Checkpoint 2 scores "the first works and their critique record", but the first critique of the series comes on day 31, after the checkpoint. The frame's own text has the same order. | Change it to "the first works and their revision notes", or raise the order with the lead. |

Counts: 1 FIRM, 9 SOFT.

Checked:
- frames.csv row: 19 units, 640 days, 45 minutes, 5 a week, 128 weeks. Units 1 to 19 and their day counts (12, 32, 34, 40, 38; 6, 34, 36, 40, 40; 6, 34, 36, 40, 40; 50, 28, 40, 38) match the frame, at 156 unit days and 4 check days a level.
- Course-level checks fall on level days 79/80 (Level 1 and Level 4), 77/78 (Levels 2 and 3) and 159/160 (all levels), in weeks 16 and 32. The ids sampled on each check day match the frame's check table exactly.
- Mid-unit and end-unit days match the frame for every unit, with the correct ids on the sitting and showing days. The curating units' shows fall on level day 155 and their respond days in week 32. Unit 19 opens on level day 149, week 30. Level 4 checkpoints fall on days 10/30, 8/25 and 15, each followed by its critique as the respond day.
- Each unit's owned ids appear in days.csv in the right level. All 24 progression rows are placed in their level. Level 4 carries .IIIa ids only, and no grade 8 id is claimed.
- Ladder: every assessed code has an earlier Understanding day and an earlier practice day. The scripted check found no gaps.
- Short path: all 19 units' merges compute to the frame's counts. No merge holds a check, respond or critique day.
- Fold-ins: all 40 fold-in days and the senior folds are Fluency days with no baseline look and no assessment. The senior arithmetic holds.
- The shared critique and opening days in the two-levels-in-one-room section match the days.csv unit days.
- Retrieval sits on day 2 of every paired unit, and units 6 and 11 cover all eight rows. The scope's day references in each unit paragraph match days.csv.
- Check sittings are 3 + 38 + 4 = 45 minutes with no paint, ink or clay out. No day was shown to overrun its 45 minutes.
- Safety: no blades for students, an adult hangs work and handles lights, no ladders, damp-wipe charcoal, ventilation for ink, moist clay. scripts/check_safety.py reports all tools clean.
- Facts were checked for dates, holders and makers of the works named, including Melencolia I, The Bedroom, the Migration Series, Mining the Museum, the Fairey case settled in 2011, Warhol v. Goldsmith in 2023, Operation Night Watch from 2019, and America Tropical (1932, conserved by the Getty, shown from 2012). The Getty's own pages were confirmed by search. No museum links appear in either file.
- frame.py check: visual-arts-grades-9-to-12 has 0 failures (19 units, 640 days). frame.py calendar printed no line for this course. stale.py check: 0 failures.

Not checked:
- unit plans, sections and days pages (below; align up)

<!-- read-hashes {"ss:visual-arts-grades-9-to-12": {"data/plans/visual-arts-grades-9-to-12/days.csv": "312e4c68542e4eef", "docs/courses/visual-arts-grades-9-to-12/scope-and-sequence.md": "5c9b433a68c637f6"}} -->
