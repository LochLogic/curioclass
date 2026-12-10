STATUS: FAIL
Line: unit english-language-development-grades-k-to-2 3

Read cold: docs/courses/english-language-development-grades-k-to-2/s03.md in full with its plan_facts.py output, against the frame (unit 3 row, course in brief, model table, science host table, mid-year check row), the scope and sequence (unit 3 section, course-level checks, shorter path, For the lead item 1), days.csv rows 62 to 85 (and 61, 92, 95, 115, 136, 274 where the plan points to them), progression rows k-sc-inform, k-si-narrate, g1-sc-inform, the WIDA words for the four codes, APPROACH.md, the lens, UNIT-PLAN.md and AGENTS.md "What a read fails on" and "Layers align up". There is no DEFAULTS.md for this course, and the plan does not claim one. The plan matches the layers above. The header kinds (7 U, 7 F, 7 A, 2 C, 1 R = 24), hosts, codes per day, readiness and retrieval days (62, 63, 66), carried text map, SI Narrate and SI Explain uses, change of audience (day 79), self-check (day 80), withdrawal days and the mid-year carry all agree. The day list matches days.csv word for word (24 rows). As found, there was one FIRM: the end-of-unit N item allowed the three chart squares the class had already told on days 66 and 67, against the frame's unseen-items rule. It is fixed. Timing fits: day 83 is 3+7+15+3+2 = 30, day 84 is 3+15+10+2 = 30 and day 85 is 3+4x5+5+2 = 30.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:63 | FIRM | check item reuses practice | N says "Follow these three squares from our chart" with "actual chart values", so the squares could be the week told on days 66 and 67. The frame's end-of-unit sitting is "unseen items" (course in brief), and UNIT-PLAN rule 4 says no item reuses a worked example. | Added: "Use three dated squares the class did not tell on days 66 and 67." (done) |
| s03.md:60 | SOFT | item clarity | I2 asks the child to "Mark the kind and its clue" and shows "separate icons for each clue", but each choice already pairs a kind with its clue. The two-part wording reads like two asks. | "I2. 'What kind of thing did the writer see?' Show three plant pictures, each with its kind and clue read aloud: ..." |
| s03.md:92 | SOFT | timing detail | Each one-minute turn holds T, N and a comment, but the split is not given (unit 4 gives one). | Add: "about 25 seconds for T, 25 for N and 10 for the comment." |
| s03.md:138 | SOFT | entry-point move | The plan names only the school's progress check. The frame also moves a child when the sheet shows the look-fors "seen" here and in one course-level check. | "Entry point changes follow the sheet ("seen" here and in the mid-year check) or the school's progress check." |
| s03.md:154 | SOFT | Spanish frame | «Hoy hace ___» takes sol and viento but not rain (llueve), and the unit teaches rainy. This is for the pending Spanish read. | Spanish read to settle, for example «Hoy hace ___ / Hoy llueve». |
| s03.md:158 | SOFT | source detail | "records for days 10 and 32 to 34". The linked plant record is for science days 32, 33 and 41. | "records for days 10, 32, 33 and 41". |
| s03.md:13 | SOFT | wording | "light with plants and food animals take in with animals" is hard to read. | "light with plants, and food with animals." |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none. (Scope "For the lead" item 1, the frame's unit 3 end days, is already logged there. The frame row and the plan both say days 83 and 84.)
For the layers below: none. No u03 section plan exists yet. When one is written, it must give N three chart squares that were not told on days 66 and 67.

Checked:
- Header kinds and count, hosts, section 3.1, minutes, day span against days.csv and the frame row.
- Day list against days.csv with a script: 24 rows, all six columns identical.
- Codes per day, owned and carried codes, WIDA words for the four codes. The parts table covers every part with an item.
- Retrieval days 62, 63 and 66 against days.csv `retrieves` and notes. "Retrieval only" first line. Kindergarten builds on nothing earlier.
- Forward links: day 61 (respond, time words), 92, 95, 115, 136 and grade 1 band day 274 (k-sc-inform retrieval) all hold.
- Withdrawal per entry point against the progression row, the days.csv day 77 and 81 notes and the scope "Help withdrawn" line.
- End test: I1 to I3 keys and distractor letters, T, N and W look-fors with two samples per entry point, delayed-host weather version, error letters A to I (one misconception each, all used, all with a remedy).
- Science facts: plants need water and light, animals need food, both need air (K-LS1-1 clarification named as source). The host plant record exists at the linked path.
- Time: day 83 = 30, day 84 = 30, day 85 = 30. Marking 20 and 15 minutes are named. The W draft (day 83) gets feedback before it is finished and scored (day 84).
- APPROACH unit fields 1 to 10 and "Across the unit" items are present. Newcomer, long-term learner and disability notes are there. The home language is never marked wrong. No host text on migration, war or loss is assigned. Personal stories stay optional. The disclosure link resolves.
- Links: no tracking parameters. No em dashes. "Curio Class" appears in full.
- unitplan.py check: PASS s03.md before and after the fix.

Late leans:
- k-sc-inform leans on science:sk-living-needs (science K unit 4, week 15; note says first used week 13): (d) stands as written. The plan holds needs until day 73 (week 15, the host's first week) and works on the retrieved weather watch before that. Its "If science starts needs late" line covers a later host.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:63 (N item): added "Use three dated squares the class did not tell on days 66 and 67." No minutes changed. The day 83 sum is still 3+7+15+3+2 = 30.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:3": {"docs/courses/english-language-development-grades-k-to-2/s03.md": "67a6b58599efa2cc"}} -->
