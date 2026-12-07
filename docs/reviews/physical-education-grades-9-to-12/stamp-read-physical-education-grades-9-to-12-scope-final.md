STATUS: PASS
Line: ss physical-education-grades-9-to-12 (trusted final read)

Read cold: scope-and-sequence.md in full and all 320 rows of days.csv (scope columns only), against frame.md (re-read after today's 8 fixes), the frames.csv and course-list.csv rows, the 48 owned progression rows of physical-education.csv (grades 9 to 12) and the SHAPE 2024 codes named. The scope is sound in its arithmetic (320 days, 74 + 6 a year, every unit's span, count and weeks), its course-level checks, its codes (all 43 owned span-12 indicators placed, taught before they are assessed, and sampled as stated) and its safety and sensitivity controls. It had not carried two of the frame's fixed readiness seams (unit 1 on day 1, unit 7's g8-fitness-dance-apply on day 81). Unit 23's fallback readiness left out one row. The 64-session path dropped the only teaching day of the survival float and stroke (day 138). All four FIRMs are fixed in the scope's home, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:31; days.csv days 1, 2 | FIRM | contradicts frame | Frame (unit 1 cell and Seams rows g7-effort-aerobic, g7-fitt-principles) sets a readiness check in the last ten minutes of day 1, after the hook. Scope and day 1 said "No readiness check", and day 2 retrieved both grade 7 rows. | Day 1: assess=readiness, note names the check on g7-effort-aerobic and g7-fitt-principles. Day 2: those two rows removed from retrieves; note says it builds on day 1's check. Scope unit 1 paragraph and "The day" bullet rewritten to match. |
| scope-and-sequence.md:51; days.csv days 81, 82 | FIRM | contradicts frame | Frame (unit 7 cell; Seams row g8-fitness-dance-apply, "Readiness ... in the last ten minutes of day 1") puts g8-fitness-dance-apply in day 81's readiness check. Scope and days put it in day 82's retrieval instead. | Day 81's readiness note names g8-fitness-dance-apply and g7-skill-fitness-use. Day 82: g8-fitness-dance-apply removed from retrieves; note says it builds on day 81's check. Scope unit 7 sentence rewritten. |
| days.csv day 294 | FIRM | contradicts frame | Frame unit 23: a student without grade 11 gets readiness on g10-mixed-plan, g10-fitness-life and g10-choose-active-apply. Day 294 left out g10-mixed-plan. | g10-mixed-plan added to day 294's readiness note. |
| days.csv days 136, 138, 139; scope-and-sequence.md:63 and absorb table | FIRM | short path drops first teaching | Day 138, dropped on the 64-session path, was the only day that taught what a survival float and a stroke are (S2.12.17). The frame forbids dropping a first-teaching day. | Survival float and stroke moved to day 136 (goal; codes add SHAPE.S2.12.17). Day 138 now only practices them in the scenes, and its note sends its practice to day 139. Day 139's note absorbs one emergency scene on the short path. Scope unit 11 arc updated; absorb table row "138 / 139 / S2.12.17" added. |
| scope-and-sequence.md "Grade outcomes" | SOFT | precision | The frame says the scope copies the per-standard grade outcomes and adds the indicators each year works on. The scope gives a one-paragraph summary and points to the frame. | Accepted (passable by pointing). |
| scope-and-sequence.md "The day" bullet | SOFT | precision | "Retrieval sits in the second day's instant activity", but unit 12's retrieval is on day 144, its third day. | Accepted. |
| days.csv days 33, 47, 87, 168, 302 | SOFT | short path | On the 64-session path these dropped days take the target golf course (day 33) and the only conduct-record practice for a reviewed `~` S3 code (units 4, 7, 13, 23). No kept day is named to absorb them. | Accepted. The reviewed codes are owned and recorded elsewhere. Worth an absorb line at unit-plan time. |

Counts: 4 FIRM, 3 SOFT.

For the layer above: The frame's unit 1 readiness on g7-effort-aerobic disagrees with the skeleton's one-hop count. PE 6 to 8 day 194 retrieves that row in grade 8. sequence.py now prints a rule 2 note, "g7-effort-aerobic wants retrieval", the same kind of note it already prints for unit 21. The frame governs and the note does not block. Separately, sequence.py's rule 2 note for unit 7 ("g7-skill-fitness-use") appears only because the skeleton does not recognize a year's first-day readiness check after unit 1. That is a tool note, not a scope fault.

For the layers below: Unit 11's plan teaches the survival float and stroke on day 136, with day 138 as scene practice. Unit plans should give a conduct-record absorb day for the short-path drops listed in the SOFT row.

Checked:
- 320 rows, days 1..320 with no gaps. school_day = 2 x day on every row. Every unit's day span, count and weeks match the scope headers and the frame. Weeks: grade 9 unit 1 is weeks 1 to 6; every mid-year check is in week 16; grade 9 to 11 year-end checks are in week 32 and grade 12's in week 28 (school day 616 - 480 = 136, week 28); unit 24 runs weeks 29 to 32.
- Year totals: 74 days in units and 6 course-level days each year. Kinds are all valid (109 Application, 75 Understanding, 59 Check, 45 Fluency, 32 Respond). Units of 10 days or fewer have one check day (11, 15, 18, 21, 24); the others have two. Every check is followed by a respond day.
- All 43 codes used exist in shape-pe-2024.txt. Each owned code is taught before its unit check. Course-level check codes in the scope table equal days 38, 78, 118, 158, 198, 238, 278 and 308. The "owned codes not sampled" list holds.
- Product draft, feedback and revision days match the frame's unit-day numbers in units 5, 6, 8, 9, 12, 15, 16, 19, 20, 22, 23 and 24.
- Readiness days: 24, 52, 81, 91, 106, 120, 134, 161, 241, 254, 269, 280, 294 and 310 match the frame's Seams. Retrieval days match each unit's "Opens with retrieval", including unit 23's g11-fitting-challenge (day 296).
- Shorter path: 16 days dropped each year, within the caps (unit 11 at 1, units 3, 10 and 12 at 4). The last Fluency day before each check is kept. Fold-in lists are subsets of the dropped days. Minutes: 225 of 3,600 a year, 900 of 14,400 across the band, 450 at 20 days short. The unit 24 short form is days 311, 314, 316 and 320.
- Cross-course anchors: PE 6 to 8 days 25 (fifteen-second count), 194 and 268 (cold water). The health 6 to 8 conflict-steps wording matches its scope. Facts: the 1896 Olympic revival, the 1863 football laws, the Virginia reel from English country dance, bhangra from Punjab, sepak takraw from Southeast Asia.
- Safety and sensitivity: no maximal lift; water work stays on dry land; the safety read is named for units 13 and 22; private records; no body, weight or calorie talk; counselor and disclosure steps are named; candidate status for bhangra and sepak takraw is kept.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. Unit 1 readiness on day 1: days.csv days 1 and 2; scope-and-sequence.md "The day" bullet and the unit 1 paragraph.
2. Unit 7 readiness: g8-fitness-dance-apply moved to day 81, out of day 82's retrieval; scope unit 7 paragraph.
3. Unit 23 fallback readiness: g10-mixed-plan added on day 294.
4. Unit 11 short path: survival float and stroke taught on day 136; day 138 practice only; day 139 absorbs one scene; scope arc and absorb table updated.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures (3 rule 2 notes, one new for unit 1, noted above); frame.py check: 0 failures for this course; gate: 0 new failing lines (1 new note line, not blocking). Result after fixes: PASS.

<!-- read-hashes {"ss:physical-education-grades-9-to-12": {"docs/courses/physical-education-grades-9-to-12/scope-and-sequence.md": "c7dbd5985d8217dd", "data/plans/physical-education-grades-9-to-12/days.csv": "c5ea1e42be19fa13"}} -->
