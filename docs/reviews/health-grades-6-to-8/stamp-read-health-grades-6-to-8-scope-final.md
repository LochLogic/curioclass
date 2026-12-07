STATUS: PASS
Line: ss health-grades-6-to-8 (trusted final read)

I read the scope cold: docs/courses/health-grades-6-to-8/scope-and-sequence.md in full and all 144 rows of data/plans/health-grades-6-to-8/days.csv (scope columns only). I judged them against the green frame (frame.md, its frames.csv and course-list.csv rows), the 66 grade 6 to 8 rows of data/progressions/health.csv, STANDARD.md section 4 and the NHES 2024 codes. Units, day spans, school days, weeks, the course-level check codes, the readiness and retrieval placements, the owned-indicator ladder and the HECAT coverage all agree with the frame. The frame's fix today changed the practiced indicators of sensitive units 28 to 30, and days.csv had not caught up: units 28, 29 and 30 still carried the old `~` codes. Days 138 and 140 also lacked the leave-out bridge that the scope's leave-out bullet says they name. All four FIRM faults are fixed in days.csv. Result after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 136, 137 | FIRM | contradicts frame/progression | Unit 28 practiced ~NHES.S4.8.8; ~NHES.S4.8.9. The frame and g8-v-dating-and-assault give S4.8.4 (unit 14) and S4.8.3 (unit 11) | codes set to `~NHES.S4.8.4; ~NHES.S4.8.3` |
| days.csv days 138, 139 | FIRM | contradicts frame/progression | Unit 29 practiced ~NHES.S4.8.7. The frame and g8-meh-suicide-help give S4.8.10 (unit 24) and S4.8.3 (unit 11) | codes set to `~NHES.S4.8.10; ~NHES.S4.8.3` |
| days.csv days 140 to 142 | FIRM | contradicts frame/progression | Unit 30 practiced ~NHES.S4.8.8 and ~NHES.S4.8.9. The frame and g8-sh-prevention-and-health give S3.8.3 (unit 13) and S4.8.3 (unit 11) | day 140 `~NHES.S3.8.3`; days 141 and 142 `~NHES.S3.8.3; ~NHES.S4.8.3` |
| days.csv days 138, 140 (against scope-and-sequence.md, Shorter path, leave-out bullet) | FIRM | scope and days.csv disagree; leave-out control | The scope says units 28, 29 and 30 name the leave-out bridge, but days 138 and 140 retrieved units 19 and 21 "where taught" with no bridge for a school that left those units out | Day 138 note adds: "if it was left out, the leave-out bridge: the help steps from unit 11 in the first ten minutes, claiming nothing of unit 19". Day 140 note adds: "if it was left out, the leave-out bridge: one plain scene on consent and respect in the first ten minutes, claiming nothing of unit 21" |
| scope-and-sequence.md, Sensitivity and leave-out | SOFT | precision | The flag list does not match the notes exactly. The sensitive units carry a "Sensitive unit (...)" header instead of a "Sensitivity flag:" line. Days 2, 21, 56 and 69 use other area names (home and sleep; vaccines; safety and loss; body and ongoing conditions), and units 1, 5 and 15 are not in the list. Every control is present | none (accepted) |
| scope-and-sequence.md, For the lead 3 | SOFT | stale | sequence.py no longer prints the day 117 note | none (accepted) |
| scope-and-sequence.md, Coverage | SOFT | form | STANDARD.md section 4 asks for unit names in the cells; the scope gives unit numbers | none (accepted) |

Counts: 4 FIRM, 3 SOFT.

For the layer above: the health frame's PE table gives PE unit 11 as grade 7 weeks 13 to 16 and PE unit 14 as weeks 27 to 31. The PE 6 to 8 frame (lines 389 and 392) gives weeks 12 to 15 and 26 to 31. days.csv days 51 and 71 follow the PE frame, which looks right, so the health frame's PE table needs correcting. No scope change made.
For the layers below: the unit 28 to 30 plans must use the corrected practiced codes and the two new leave-out bridges (days 138, 140).

Checked:
- Days 1 to 144, numbered with no gaps. school_day = ceil(10n/3) on every row. Course days 25, 26, 47 and 48 of each year fall on school days 84, 87, 157 and 160 (weeks 17, 18, 32, 32). Every "Days a to b, weeks x to y" claim in the scope matches by computation.
- Unit day counts match the frame's Days column (5, 4, 6, 5, 4, 5, 5, 5, 2, 3 / 5, 6, 6, 3, 4, 6, 4, 4, 2, 2, 2 / 5, 7, 6, 6, 7, 6, 2, 2, 3). That is 44 unit days a year plus 4 course days, 144 in all. frames.csv gives 30 units, 144 days and 45 minutes.
- All 46 owned indicators are placed in their own grade year. Each is taught on a non-assessed day before its first end or course check, and each is sampled on a course-level check. The six course-check code sets match the frame word for word. Every code exists in nhes-2024.txt, and no `~` code is counted as owned.
- The assumes order holds. The readiness checks fall on days 59, 65 and 97 (assess readiness). Retrieval of the year-before rows sits on each unit's first or second day. The grade 6 band-entry reteach line is present.
- Leave-out targets match the frame: 9 to 7, 10 to 1, 19 and 21 to 11, 20 to 14, 28 and 29 to 24, 30 to 27. Family notes go home two weeks ahead (days 38, 41, 86, 87, 90, 133, 134, 137). The scripts-only rule, the disclosure route, safe messaging with the 988 line and a counselor on call are present.
- HECAT coverage claims were checked against every unit's HBO list (PHW all; FN 1 to 9, 11, 12; MEH all with 6 sensitive; PA 1, 2, 5, 7; S all; V; T; AOD; SH 1 to 10 sensitive).
- Facts: CDC sleep ranges (9 to 12 hours at ages 6 to 12, 8 to 10 at ages 13 to 18). Back seat until age 13. 2.6 percent current use means about 97 in 100 had not (matches the frame). Supplies $15, $12 and $4 match the frame. The day 59 and 65 sittings fit: 5 + 25 + 5 + 10 = 45 minutes.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. days.csv days 136 and 137: codes changed to ~NHES.S4.8.4; ~NHES.S4.8.3.
2. days.csv days 138 and 139: codes changed to ~NHES.S4.8.10; ~NHES.S4.8.3.
3. days.csv days 140 to 142: codes changed to ~NHES.S3.8.3 (day 140) and ~NHES.S3.8.3; ~NHES.S4.8.3 (days 141 and 142).
4. days.csv days 138 and 140: leave-out bridge clauses added to the notes.
All edits were made with Python's csv module. The file round-trips byte-identical outside the seven edited rows.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (two rule 2 notes for unit 22's readiness rows); frame.py check: 0 failures for this course. Gate: 0 failing lines for health-grades-6-to-8 now, so 0 new failing lines. The brief said a baseline exists, but the gate found none for this course and printed "no baseline ... cannot tell new lines from old" (2 gates exited non-zero, index-reports and plan-links, with no line naming this course). Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 4 FIRM (all fixed), 3 SOFT accepted. Changed: data/plans/health-grades-6-to-8/days.csv only. Units 28 to 30 now carry the frame's practiced codes (S4.8.4/S4.8.3, S4.8.10/S4.8.3, S3.8.3/S4.8.3), and days 138 and 140 now carry the leave-out bridge the scope promises. sequence.py check 0 failures. Gate: 0 failing lines for the course, but it found no stored baseline (the brief said one exists), so please store one after committing. For the frame: its PE table weeks for PE units 11 and 14 disagree with the PE 6 to 8 frame.

<!-- read-hashes {"ss:health-grades-6-to-8": {"docs/courses/health-grades-6-to-8/scope-and-sequence.md": "c2cfa37f1f75e81f", "data/plans/health-grades-6-to-8/days.csv": "74e4eb5562df8c3a"}} -->
