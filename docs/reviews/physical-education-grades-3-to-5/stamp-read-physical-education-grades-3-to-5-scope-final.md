STATUS: PASS
Line: ss physical-education-grades-3-to-5 (trusted final read)

Read cold: docs/courses/physical-education-grades-3-to-5/scope-and-sequence.md in full and all 240 rows of data/plans/physical-education-grades-3-to-5/days.csv (scope columns only), against the frame (in full), the course's frames.csv and course-list rows, the 49 grade 3 to 5 rows of data/progressions/physical-education.csv, the PE lens, STANDARD.md, APPROACH.md, the edges file and AGENTS.md "What a read fails on" and "Layers align up". Units, day spans, counts, weeks, course-level checks, readiness days, ownership, the ladder and the short path all agree with the frame and the rows. The read found 5 FIRM, all safety or sensitivity controls that today's frame fixes added and the days did not yet carry: the unit 11 emotions control, and mat controls for the mat parts of unit 15, unit 24 and the grade 3 and grade 4 year-end checks. All 5 are fixed in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 103, 107; scope-and-sequence.md:99 | FIRM | sensitivity control | The frame's unit 11 control ("a left-out or heated moment is talked through in general terms, never about a named child") was on no unit 11 day, and the scope's Sensitivity bullet listed emotions flags for units 6 and 24 only | Added "Emotions flag: a left-out or heated moment is talked through in general terms, never about a named child." to the notes of day 103 (left-out player, team talk) and day 107 (heated game, calm card); the bullet now reads "Emotions (units 6, 11 and 24)" |
| days.csv day 147 | FIRM | safety control | Unit 14's sequence (rolls, feet-to-hands) is redone in unit 15, but unit 15's space line has no mats, no no-mats path and no medical rule. The frame's unit 15 row requires mats (Required access) with a standing version | Note now says the sequence is redone on mats from stock, inspected and secured, one child per mat section, no inverted balances; with no mats, or for a child whose guidance excludes rolls or hands-down shifts, the standing version, recorded as an adaptation |
| days.csv days 235, 237, 238, 239 | FIRM | safety control | Unit 24's review stations (grade 4 chain, a chosen growth station) have no mat control. The frame's unit 24 row says "Roll and feet-to-hands stations on mats (Required access)" | Added the mat line (on mats from stock, inspected and secured, one child per section, no inverted balances; no mats or guidance excludes: the standing version, recorded as an adaptation) to the four days where those stations can run |
| days.csv day 64 | FIRM | safety control | The grade 3 year-end roll on a mat had no inspected or secured mats, no no-mats path and only a partial medical rule, though the frame's Required access now covers the grade 3 year-end check | Note now says: mats from stock, inspected and secured, one child per mat section; with no mats, or where family or nurse guidance excludes rolling, no roll is done and the standing balance task replaces it, recorded as an adaptation |
| days.csv day 143 | FIRM | safety control | The grade 4 year-end chain and feet-to-hands shift "on new mats" had no inspection, no no-mats path, no inverted-balance rule and no medical rule, though the frame's Required access covers the grade 4 year-end check | Note now says: on mats from stock, inspected and secured, one child per section, no inverted balances; with no mats, or for a child with a wrist, neck or back concern, the standing version the nurse allows, recorded as an adaptation |
| scope-and-sequence.md:88 | SOFT | agreement | The Equipment bullet did not list which units and checks use mats | Now lists the mat units and checks as the frame does (one-line change in the bullet already being edited for the controls above) |
| scope-and-sequence.md For the lead 1 | SOFT | stale note | It asks the frame to allow Application drops in grades 3 and 4. The frame now does (one Application day in any unit of 6 or more days, every grade) | Strike item 1 at the next pass |
| days.csv days 217, 221 | SOFT | code style | SHAPE.S2.5.6 (owned in grade 4, unit 15) is written without `~` on grade 5 days, while the note says "in review". The note makes clear it is not a claim, but the scope's `~` convention is only applied to the S3 conduct reviews | Consider `~SHAPE.S2.5.6` at the next pass |
| days.csv days 203, 223 | SOFT | code style | The grade 5 course-level checks write sampled grade 3 and 4 codes plain. The scope's table names them as samples and the notes say "used in new settings", so this is not an ownership claim | None needed; noted for consistency |
| days.csv day 74 | SOFT | source | "a US country dance from English and Irish roots": references link the Virginia Reel to English country dance (Sir Roger de Coverley), with Scottish and Irish links varying by source. The dance is still a candidate for the sensitivity agent | Let the sensitivity agent's source fix the wording |

Counts: 5 FIRM, 5 SOFT.

For the layer above: none. (Side note, not this course's fault: health 3 to 5 places its unit 18 in weeks 17 to 19, but its own school_day 383 sits in about grade 5 week 13 on a 5-day count. The PE scope copies the frame's "week 17", and its day 203 at week 18 still comes after either reading.)
For the layers below: the unit plans for 15 and 24 should name the mat stations and their standing versions, and the grade 3 and 4 year-end check pages should do the same; the safety agent reads the mat parts of units 15 and 24 (frame Safety read).

Checked:
- Days 1 to 240 with no gaps; school_day = 2 x day for every row (2 to 480); each unit's weeks from ((school_day - 1) mod 160) // 5 + 1 match the scope's headings (for example unit 7 days 66 to 72 fall in weeks 27 to 29; mid-year days 43 to 45 in week 18; year-end days 63 to 65 in week 26).
- Unit day counts match the frame: grade 3 11+11+10+10+9+8+7+8 = 74, grade 4 10+11+11+10+9+8+8+7 = 74, grade 5 14+13+9+6+9+8+7+8 = 74, plus 6 course-level days a year = 240. stretch and unit values match the 24 units; the course-level days are stretch C. Kinds are all valid (U 71, F 62, A 35, Check 42, Respond 30).
- All 57 span-5 codes exist in shape-pe-2024.txt. Each is claimed only by its owning row's grade, and each is taught on a teaching day before its first Check (no ladder gap). Begun codes are written with `~` (days 18, 73 to 79, 193, 195).
- One-check units (10 days or fewer) and two-check units (1, 2, 10, 11, 17, 18) follow the frame. Every unit has a respond day. Unit 17's check days 172 and 173 are unit days 12 and 13.
- Readiness checks fall on days 153, 196, 205 and 225, matching the frame's grade 4 day 73 and grade 5 days 36, 45 and 65. g1-heart-muscle is retrieved on day 33.
- Each course-level check's skills, knowledge and conduct match the frame's table, plus the scope's own declared additions.
- Short path: 16 drops a year (grade 3: 12 Fluency + 4 Application; grade 4: 14 + 2; grade 5: 9 + 5 game days + 2). No unit drops more than 3. Each unit keeps its last Fluency day, and no check, respond, baseline, readiness or first-teaching day is dropped.
- The SEL goal card grows on its day 54 = school day 134, the same as PE day 67. Health K to 2 day 72's and health 3 to 5 day 77's conflict-step wording is quoted correctly.
- Safety controls: no human targets, one throwing direction, swing space, no elimination, no inverted balances, pulse counts private, neck pulse on one side only, no weighing or body or diet talk, allergies respected, water on dry land only with no child entering water. The rescue steps are sourced to the county page and CDC is limited to life jackets and supervision.
- sequence.py check: 0 failures (3 notes, all on choices the frame makes on purpose). frame.py check: 0 failures for this course.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. days.csv days 103 and 107: unit 11 emotions flag added; scope-and-sequence.md Sensitivity bullet now lists units 6, 11 and 24.
2. days.csv day 147: unit 15 mat line (mats inspected and secured, no inverted balances, standing version as an adaptation).
3. days.csv days 235, 237, 238 and 239: unit 24 mat line for the roll and feet-to-hands stations.
4. days.csv day 64: grade 3 year-end roll mat line with the no-mats and medical paths.
5. days.csv day 143: grade 4 year-end chain and feet-to-hands mat line with the no-mats and medical paths.
SOFT fixes applied: the scope's Equipment bullet now lists the mat units and checks. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS PASS. 5 FIRM found and fixed, 5 SOFT. All 5 FIRM were frame-fix controls the days did not yet carry: the unit 11 emotions flag (days 103, 107) and mat controls for unit 15 (day 147), unit 24 (days 235, 237 to 239) and the grade 3 and 4 year-end checks (days 64, 143). Files changed: data/plans/physical-education-grades-3-to-5/days.csv (9 notes) and docs/courses/physical-education-grades-3-to-5/scope-and-sequence.md (Equipment and Sensitivity bullets). sequence.py: 0 failures. frame.py: 0 failures for this course. gate: 0 new failing lines.

<!-- read-hashes {"ss:physical-education-grades-3-to-5": {"docs/courses/physical-education-grades-3-to-5/scope-and-sequence.md": "df5c44ce9283e99e", "data/plans/physical-education-grades-3-to-5/days.csv": "39ad9ac7b1caf521"}} -->
