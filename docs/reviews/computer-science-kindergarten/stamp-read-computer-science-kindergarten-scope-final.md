STATUS: PASS
Line: ss computer-science-kindergarten (trusted final read)

Read docs/courses/computer-science-kindergarten/scope-and-sequence.md in full and every row of data/plans/computer-science-kindergarten/days.csv (scope columns), against the frame (green), its frames.csv and course-list.csv rows, the 14 grade K rows of data/progressions/computer-science.csv, the lens, APPROACH.md Pacing, the AGENTS.md read bullets and the 16 EK codes in the CSTA id and statement files. Unit count, names, order, day spans (6, 5, 9, 4, 4 plus checks 12/27 and responds 13/28), 32 days, 30 minutes, one session a week, school_day = 5n, device and floor-grid days, owned-row placement and codes all agree. The read found 6 FIRM: one day-kind contradiction with the frame and progression (day 8), one scope/days.csv contradiction in the retrieval account, and four sensitivity controls the frame places on a unit that were missing from days showing that content. All six are fixed in the scope's home; the read now passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 8; scope-and-sequence.md:21, 83-85 | FIRM | contradicts frame and progression | The frame's Day kinds bullet says unit 2 session 2 "is a modify task but first teaches k-people-steps, so it is Understanding", and the k-people-steps row's notes open with exactly day 8's task. days.csv had day 8 as Fluency on k-follow-steps only, and the scope called day 9 the first teaching of k-people-steps | Day 8: kind Understanding, skills `k-follow-steps; k-people-steps`, codes `EK-ALG-PS-01; EK-SOC-HU-15`, and the note says it first teaches k-people-steps. Scope lines 21 and 83-86 changed to match; day 9 keeps IM-03 and HU-15 |
| scope-and-sequence.md:36 | FIRM | scope vs days.csv | The scope said "Inside unit 3, days 16, 18, 20 and 21 bring back units 1 and 2". Day 21 is a check with no retrieval, and day 14 retrieves k-follow-steps | Changed to "days 14, 16, 18 and 20" |
| days.csv days 5, 6; scope:74 | FIRM | sensitivity control | Unit 1's line about tools and disability (talk about what a tool lets a person do, never about a classmate; the sensitivity read's wording) was missing on day 5. That day's person cards include "a person who needs bigger print", and respond day 6 reteaches the same items | Added the line to the day 5 and day 6 notes; scope now reads "days 1, 3, 5 and 6" |
| days.csv day 7; scope:96 | FIRM | sensitivity control | The frame's food control ("Food in the snack line ... picture cards only, no food handled") covers session 1's snack-line routine, but only day 9 carried it | Added "food (the snack line) on picture cards only, no food handled" to day 7's note; scope now reads "days 7 and 9" |
| days.csv day 20; scope:76 | FIRM | sensitivity control | Day 20's retrieval is k-public-private, but its note had no online-safety line. The scope's list of days where the public-and-private cards come back left day 20 out | Added the public-and-private sensitivity line to day 20's note; day 20 added to the scope's list |
| days.csv days 24, 26, 28, 32 | FIRM | sensitivity control | The scope says unit 4's line covers days 23 to 28. Day 24 and day 26 each carried only part of it, with no "a child's dot is not named" and no "data about things, never people", and day 28 carried none of it. Unit 5's line was missing on day 32, the respond day that reteaches the home, school and work pictures | Gave days 24, 26 and 28 the full unit 4 line and day 32 unit 5's line; scope unit 5 now reads "days 29 to 32" |
| days.csv day 3 | SOFT | day kind | Day 3 is Application, which the frame's Day kinds examples do not list (it is a first turn under the rules) | none (accepted) |
| days.csv day 16 | SOFT | lean | The scope says the k-sequence-commands math lean sits on days 15 and 16, but only day 15's note states it. The lean is met before this unit, so no bridge is needed | none (accepted) |
| scope:86, 77 | SOFT | style | Two edited lines run past the file's usual wrap width | none (accepted) |

Counts: 6 FIRM, 3 SOFT.

For the layer above: none. (Minor: the k-data-decide row gives "what to cook" as an example of a decision made from counts, while the frame says "how many chairs to set out". The frame's choice is the safer one under the no-food rule, and the scope follows the frame.)
For the layers below: the unit 2 plan (s02, not opened) should treat session 2 / day 8 as Understanding and as the first teaching of k-people-steps, if it says otherwise. Teacher pages for days 5, 6, 7, 20, 24, 26, 28 and 32 should carry the sensitivity lines now in the notes.

Checked:
- Days numbered 1 to 32 with no gaps. Stretch values are 1 to 5 plus C, units are N.1, and every kind is valid. Teaching days: 4 + 5 + 7 + 4 + 2 = 22. Unit spans are 6, 5, 9, 4 and 4, which makes 28, plus 4 days of checks and responds, for 32 in all.
- school_day = 5n, so week = n. Checks fall in weeks 12 and 27 and their respond days in weeks 13 and 28, all outside the core check weeks 14 to 17 and 29 to 32. Unit 3 runs in weeks 14 to 22, and the frame allows those weeks because the unit has no course-level check.
- Minutes: 30 - 3 retrieval - 4 put-away = 23. Short path: 20 to 25 - 2 - 4 = 14 to 19. The fold-ins are 2 x 30 = 60 minutes, which is 2 sessions out of 10 lost school days.
- Each of the 14 owned K rows is taught before it is assessed, on days 5, 12, 21, 27 and 31. No row has an `assumes` cell, so there are no readiness rows. No code from another grade appears. All 16 EK ids exist in csta-2026-ids.txt. No day first teaches a row and scores it.
- The scope's retrieval list matches the `retrieves` column on every day, and every day retrieves a row taught earlier.
- Device days are 1, 3, 16 and 20, each with the device lines and the four ways. Floor-grid days 14 to 20 and 22 each carry the full safety line. The day 21 sitting uses a table mat.
- The base-text lesson numbers in the day notes match the frame's Source map and the scope's placement record.
- Check contents for days 5, 12, 21, 27 and 31 match the frame's items and look-fors, including how each id's parts are asked.
- sequence.py check: 0 failures. frame.py check: computer-science-kindergarten has 0 failures and notes only (2 Pending markers).

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. days.csv day 8: kind changed to Understanding, k-people-steps and EK-SOC-HU-15 added, note updated. scope-and-sequence.md lines 21 and 83-86 updated to match.
2. scope-and-sequence.md line 37: the unit 3 retrieval days now read 14, 16, 18 and 20.
3. days.csv days 5 and 6: unit 1's tools sensitivity line added. Scope line 75 now reads days 1, 3, 5 and 6.
4. days.csv day 7: the food (snack line) control added. Scope line 97 now reads days 7 and 9.
5. days.csv day 20: the public-and-private sensitivity line added. Scope line 77 now lists day 20.
6. days.csv days 24, 26 and 28: the full unit 4 line. Day 32: unit 5's line. Scope line 160 now reads days 29 to 32.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures. Gate: 0 failing lines for the course, and `gate.py compare` of the pre-edit run against the post-edit run shows 0 new failing lines (1 index note line). The gate also printed "no baseline for computer-science-kindergarten, and it has 3 uncommitted file(s)": no stored baseline exists, despite what the brief said, so the comparison used a pre-edit run saved before any change. Result after fixes: PASS.

<!-- read-hashes {"ss:computer-science-kindergarten": {"docs/courses/computer-science-kindergarten/scope-and-sequence.md": "3ee3e086ff80bbeb", "data/plans/computer-science-kindergarten/days.csv": "0fcea1bd38ac7c57"}} -->
