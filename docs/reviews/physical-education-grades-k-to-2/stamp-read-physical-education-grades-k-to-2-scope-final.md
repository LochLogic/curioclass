STATUS: PASS
Line: ss physical-education-grades-k-to-2 (trusted final read)

Read cold: docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md in full and all 240 rows of data/plans/physical-education-grades-k-to-2/days.csv (scope columns only), against the green frame (frame.md, its frames.csv and course-list.csv rows), the 48 owned K, 1 and 2 rows of data/progressions/physical-education.csv, the PE lens, STANDARD.md, APPROACH.md, the edges file and the AGENTS.md read rules (no DEFAULTS.md exists for this course). The scope matches the frame on unit count, order, names, day spans, check and respond days, weeks, minutes, dose, seams, cross-subject retrievals, cultural picks and water controls. Every owned row is taught before it is assessed and every assumes order holds. The read found 2 FIRM faults, both about frame controls that were missing from the scope's home: the frame's new cloth-cover rule for balloons, and unit 5's smaller rope purchase. Both are fixed. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 24 to 34, 46 to 59, 68 to 70, 113 to 122, 148 to 150; scope-and-sequence.md unit 3 (line 114), unit 5, unit 11, the "Safe space and equipment" bullet, the logic model | FIRM | safety control (choking, latex) | Balloons are used (days 26, 46, 47, 55, 116, 117, 120, 148) but no note says they must be in a cloth cover. The notes say only "balloon allergy check". The frame (Space, weather and equipment; units 3, 5, 11) and rows k-catch, k-short-strike and g1-hand-strike say no bare balloons under age 8 | In every affected note, "balloon allergy check..." now reads "Balloons in a cloth cover only, never bare (choking risk under age 8), and a latex allergy check before any balloon." Day 26's own sentence now says "Latex allergy check; a soft ball instead." The rule is added to the scope's equipment bullet and to the unit 3, 5 and 11 paragraphs, and the logic model input now reads "balloons in cloth covers" |
| days.csv days 46 to 59; scope-and-sequence.md unit 5 paragraph, logic model | FIRM | quantity versus frame | The unit 5 notes list "ropes matched to the child", which reads as one rope for each child. The frame's fixed unit 5 buys only one station of 8 ropes ($16, counted in unit 18's 30) | The equipment in the unit 5 notes now reads "one station of 8 ropes matched to the child (the frame's unit 5 purchase; the class takes turns there)". The unit 5 paragraph names the 8-rope station and the $16 purchase, with string ropes making up the rest. The kindergarten logic model input reads "one station of 8 ropes" |
| days.csv day 156 goal | SOFT | wording | "the next rung ... ('a helper and a check') named for grade 2" sits awkwardly beside the note and the SEL card, where that rung is grade 1's | Accepted (unit plan can word it) |
| days.csv days 16, 19 to 22 | SOFT | precision | The Space notes do not repeat that knee balances need a soft surface. Day 15, day 43 and the scope's unit 2 paragraph carry the rule | Accepted |
| days.csv day 29 | SOFT | sequencing | The gentle partner toss is first met on a Fluency day, which the shorter path drops. Day 30 still teaches it before the day 32 check | Accepted |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none.
For the layers below:
- Unit 9 plan (grade 1): rope work (days 94 to 98) has only unit 5's 8 ropes until grade 2 buys 30, so the plan should run ropes as stations or with string ropes.
- Unit 5 plan: day 51's still-rope hop can use tape lines or string ropes for the children not at the rope station.
- Day 156 wording on the goal-steps rung (see the table).

Checked:
- Days 1 to 240 are numbered with no gaps. Kinds are U 69, F 84, A 19, Check 41, Respond 27.
- Unit spans match the frame: 13, 10, 11, 8, 14, 8, 10 / 10, 11, 11, 10, 10, 12, 10 / 10, 10, 10, 10, 9, 6, 7, 12. That is 74 unit days a year plus 6 course-level days (C on days 43 to 45, 68 to 70, 123 to 125, 148 to 150, 201 to 203, 226 to 228).
- Check-day counts match the frame: 2 days for units 1, 3, 5, 9, 10, 13 and 22, 1 day for the rest. Every unit has a respond day except unit 20.
- school_day equals 160y + 2n on all 240 rows. Weeks are ceil(2n/5). Course checks fall in weeks 18/28 (K and grade 1) and 17/27 (grade 2), and grade 2's respond days in weeks 18 and 28. Unit weeks match the frame and the cross-subject weeks.
- All 48 owned rows are placed. Each owned (non-~) code is taught before its first assessed day. All assumes orders hold, and every retrieves id was taught earlier. All SHAPE codes exist in shape-pe-2024.txt.
- Every "several in-place tasks" indicator owned here (S1.2.6 to S1.2.14) has a second task recorded at a closure watch (days 31, 40, 56, 120, 178, 210).
- Shorter path: 16 Fluency days a year, at most 3 per unit, none a unit's last Fluency day, every unit keeps a Fluency day, and every dropped day's note says so. The 10-day list is a subset of the dropped days. Codes on dropped days are taught on an earlier Understanding day, apart from the S3 reviews the scope names.
- Course-level samples match the frame's check table, and the list of codes not sampled at any course-level check is correct.
- Safety controls match the frame and rows: mats and Required access, striking swing space, foam balls, no-elimination tag, rope length and soft floor, water dry-land only with real child life jackets, heart counts never compared, and food talk never good, bad or about body size.
- Cultural picks and source notes match the frame, including Mugunghwa's source still being unconfirmed. Team-talk steps match health g2-v-settle-it-with-words, and the shared cards match the SEL STANDARD "Shared steps".

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv: the cloth-cover and latex rule is now in the notes of the 41 balloon-unit and balloon-check days (24 to 34, 46 to 59, 68 to 70, 113 to 122, 148 to 150). scope-and-sequence.md: the rule is added to the equipment bullet, the unit 3, 5 and 11 paragraphs and the logic model.
2. days.csv days 46 to 59: equipment now reads one station of 8 ropes. scope-and-sequence.md: the unit 5 paragraph names the 8-rope station ($16, counted in unit 18's 30), and the logic model is updated.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "e7cb37915e9a2e35", "data/plans/physical-education-grades-k-to-2/days.csv": "6a4b5b8947787d32"}} -->
