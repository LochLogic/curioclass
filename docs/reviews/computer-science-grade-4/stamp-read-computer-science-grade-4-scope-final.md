STATUS: PASS
Line: ss computer-science-grade-4 (trusted final read)

Read cold: docs/courses/computer-science-grade-4/scope-and-sequence.md in full and every row of data/plans/computer-science-grade-4/days.csv (scope columns day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves; the file holds no day-layer columns), against the green frame (frame.md in full, frames.csv and course-list.csv rows), the 16 grade 4 rows of data/progressions/computer-science.csv (19 E4 ids), the computer science lens, AGENTS.md read rules, and the CSTA id and statement files for every code named. The scope and days.csv agree with each other and with the frame on units, order, names, spans, checks, respond days, minutes and weeks; every owned row and id is placed, taught before it is assessed and retrieved as the frame's seams set. Two FIRM faults were found in days.csv notes and fixed: day 21's note still contradicted the frame's Day kinds bullet, and day 26 (the frame's unit 5 session 1 device day) lacked the frame's Safety lines. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 21 (note) | FIRM | contradicts frame | Note says "Kind: Understanding, not the frame's Fluency ... (For the lead 2)"; the frame's Day kinds bullet now sets unit 4 session 3 as Understanding, and the scope's For the lead 2 is the calendar item (stale pointer); the scope page itself says the frame now agrees | Replaced with "Kind: Understanding, as the frame's Day kinds bullet sets: the session modifies a working program, but the test-table and the piece-by-piece method are first taught today." |
| days.csv day 26 (note) | FIRM | safety control missing | The frame lists unit 5 session 1 as a device day (one-screen sorter) and says the scope copies the Safety lines into each device day; the scope page lists day 26 as a device day once the sorter exists; day 26's note carried no Safety line | Added "Safety, once the one screen is used: the device is carried with two hands and cords stay behind the table; students never touch a power cord or a wall socket, never open a case and never change a setting the teacher did not stage." |
| scope-and-sequence.md:170-171 | SOFT | precision | "every other teaching day is the only day of its id" is not literally true (days 7 and 9 share E4-ALG-PS-01, days 14 and 15 share E4-DAT-DI-10); the fold choice still holds (7 and 9 are the trace and make steps, 14 and 15 the investigation and its revised report) | Optional: name those steps in the list of reasons |
| days.csv day 25 (codes) | SOFT | precision | Skills list g4-team-document but codes omit E4-PRO-PD-05 and E4-PRO-RD-07 (scored from day 23, not re-asked on day 24, so nothing is lost) | Optional: drop g4-team-document from skills or add the two codes |
| scope-and-sequence.md:74, days.csv day 10 | SOFT | style | Curly apostrophes ("organizer’s", "user’s") where the rest uses straight ones | Accept |
| days.csv days 26 to 28 | SOFT | seam placement | The frame's seam row puts g3-why-build under both g4-ml-learning and g4-history-limits; its timeline retrieval sits on day 28, not on day 26 or 27, which fits what it retrieves | Accept |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Units, names, order and spans match the frame: 6 + 4 + 2 + 6 + 5 + 2 + 7 = 32 days; 22 teaching days (4, 4, 4, 5, 5; day 23 also carries the kept-work `end`) + 3 end-of-unit sittings (5, 17, 31) + 2 checks (11, 24) + 5 respond days (6, 12, 18, 25, 32) = 32; frames.csv: 5 units, 32 days, 40 minutes, 1 a week, 32 weeks.
- Minutes: 40 - 3 retrieval - 4 device close = 33; 30-minute path 30 - 3 - 4 = 23; year-end sitting 5 + 5 + 10 + 6 = 26; short year 2 folds x 40 = 80 minutes, 30 sessions.
- school_day = 5n for days 1 to 32 with no gaps; day 11 week 11, day 24 week 24, days 5, 17, 31 in weeks 5, 17, 31; weeks 11 and 24 avoid the core check weeks 8 to 10, 12, 16, 19, 21, 23, 27, 30 to 32.
- All 16 grade 4 rows and 19 E4 ids placed and taught before their assessed day; every code exists in csta-2026-ids.txt and is used for its statement; no Specialty id, no grade 3 or grade 5 id claimed; each row's assumes is retrieved on or before its first day.
- Device days 1, 13 to 15, 19 to 23, 26 = 10 of 22, as the frame; each carries four ways and Safety (day 26 after fix); E4-DAT-DC-09 and E4-DAT-DI-10 part met without a device; pretend paper logins, no home-device questions, no student data, invented cases, no food, teams never picked in the room.
- Provisional credit days 1, 13, 14, 16, 19 to 23 match the frame's Source map; later.csv L148 and L149 exist and say what the scope cites.
- Facts: Annie Easley at NASA's Lewis (now Glenn) center; Mary Golda Ross of the Cherokee Nation, honored on the 2019 Native American one-dollar coin; Jerry Lawson and the cartridge game console; the first programmers of an early electronic computer; EPA electronics donation and recycling page. All correct.
- sequence.py check computer-science-grade-4: 0 failures (before and after). frame.py check: computer-science-grade-4 0 failures (one Pending marker note, docs/sources/BASE-TEXTS.md#teach-computing-curriculum).

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 21 note: the stale "not the frame's Fluency ... (For the lead 2)" sentence now says Understanding as the frame's Day kinds bullet sets.
2. days.csv day 26 note: the frame's Safety lines added for when the one screen is used.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 failing lines for computer-science-grade-4 (so 0 new), though the gate reported no stored baseline for the course and 2 uncommitted files (days.csv, frame.md); gates index-reports and plan-links exited non-zero without any line naming this course. Result after fixes: PASS.

Final message to the lead: STATUS PASS, 2 FIRM (fixed), 4 SOFT. Changed data/plans/computer-science-grade-4/days.csv only (day 21 note: kind sentence aligned to the frame's Day kinds bullet; day 26 note: Safety lines added for the one-screen sorter); every other row is byte-identical, quoting kept. sequence.py check 0 failures; frame.py check 0 for this course; gate.py --course: 0 failing lines, but it found no stored baseline and flagged frame.md and days.csv as uncommitted, so commit before the next gate run.

<!-- read-hashes {"ss:computer-science-grade-4": {"docs/courses/computer-science-grade-4/scope-and-sequence.md": "782bafdb7f32c507", "data/plans/computer-science-grade-4/days.csv": "a123f7508edc6c50"}} -->
