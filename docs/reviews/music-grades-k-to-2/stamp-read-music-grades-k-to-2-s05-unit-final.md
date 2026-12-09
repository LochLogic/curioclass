STATUS: FAIL
Line: unit music-grades-k-to-2 05 (trusted final read)

The trusted final read of the text the contributor passed (docs/reviews/music-grades-k-to-2/stamp-read-music-grades-k-to-2-s05-unit.md) found 2 FIRM. The fixes were made in the unit plan in the same change and are re-checked in music-grades-k-to-2-s05-unit-final-recheck.md. The full read follows.


Read docs/courses/music-grades-k-to-2/s05.md in full through plan_facts.py, against the frame (unit 5 row, seams, models carried, checks, sensitivity and safety rules), the scope and sequence (unit 5 section and the year 1 checks that sample it), days.csv days 65 to 80 (every column), the progression rows mu-g1-read and mu-g1-respond (one hop to mu-k-read, mu-k-respond, mu-g2-read, mu-g2-respond) and the arts context. The Day list matches days.csv word for word; the day 66 retrieval, the critique (76), revision (77), showing and kept log page (78), check (79) and respond (80) agree with the layers above, and every id has an item on a new case. As found, two hard faults: the Vivaldi recording played on day 73 had no rights line (days.csv day 73 asks the unit plan to check it; the plan left "browser check"), and the safe-use lines left several singing, playing and listening days without their rules. Both are fixed and the plan passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s05.md:22, 108, 110 | FIRM | rights / contradicts layer above | days.csv day 73 note: "a public domain score in a recording whose rights line the unit plan checks"; the plan had "recording rights need browser check" | Fixed: recording by John Harrison, violin, with the Wichita State University Chamber Players (2000), CC BY-SA, credited when played, checked at https://commons.wikimedia.org/wiki/File:Vivaldi_-_Four_Seasons_1_Spring_mvt_1_Allegro_-_John_Harrison_violin.oga; sources and still-to-make lines updated |
| s05.md:98 | FIRM | safety | Voice rules only for day 70, percussion only 74, 77, 78, space only 65, 75, 78; singing days 66, 71, 74, 76 to 78, 80, playing days 76 and 80 and listening days 72, 78 lacked their lines | Fixed: space days 65, 66, 75, 78; volume days 65, 69, 72, 73, 78, 79; percussion days 74, 76 to 78, 80; voice "every singing day: 66, 70, 71, 74, 76 to 78, 80" |
| s05.md:58 | SOFT | K to 2 says, not writes | Not-yet sample "writes 'I like Piece 2'"; the log reason is dictated | "says 'I like Piece 2'" |
| s05.md:7 | SOFT | pipeline note | "Proposed section breaks (for the lead...)" is a pipeline note inside the plan | Move to the pull request or lead notes |
| s05.md:102 | SOFT | clarity | Family note runs leaving out the unit with leaving out singing, so a child who plays percussion reads as having all five ids unclaimed | Split: leaving out the unit names the five ids not claimed; leaving out singing, the child plays or listens and is marked the same |
| s05.md:19, 108 | SOFT | rights line page | Marine Band rights "checked at" the band's home page, not the recording's page | Link the recording's own page |
| s05.md:109 | SOFT | sources | Native-run source on the flute and the Japanese-language source for the "Sakura Sakura" read-aloud guide are required (frame) but not named | Name both sources in field 10 |
| s05.md:110 | SOFT | still to make | The day 79 unseen recording from a culture not studied is still "browser check" | Pick and check it in the section plan |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: section breaks proposed at days 65 to 72 and 73 to 80 follow days.csv (section 5.1 is 16 days); the day 79 unseen recording, the read-aloud guide and the Native-run flute source go in the section plan.
For the brief: where a days.csv note says "the unit plan checks" a recording's rights, the plan must name the recording and its rights page; "browser check" does not meet it (open recordings on the public media archive often exist). Safe-use lines must cover every singing, playing and moving day.

Checked:
- Day list against days.csv by script (16 rows).
- Kinds count, day numbers, retrieval on day 66, checks on day 97 (MU:Pr4.2.1b) and day 113 (MU:Re9.1.1a) named in "Comes back".
- Ids against the words file; at most two talk items a child; no note values (lesson 13).
- Day 79 time: 3 set-up + 5 self-check + 4 play + 24 groups + 4 clean-up = 40.
- Web: R. Carlos Nakai born 1946, Navajo and Ute, Canyon Trilogy 1989, no death listed (Wikipedia, read September 2026); Vivaldi recording license CC BY-SA, performers and date from its file page.
- unitplan.py check: PASS on s05.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:22, 108, 110, the Vivaldi recording named with its open license and checked page.
2. s05.md:98, safe-use day lists cover every singing, playing, moving and listening day.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-k-to-2:5": {"docs/courses/music-grades-k-to-2/s05.md": "2e277840d4ea62f5"}} -->
