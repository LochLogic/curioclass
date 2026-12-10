STATUS: FAIL
Line: unit career-exploration-grades-6-to-8 1

Read s01.md in full with its plan_facts view, against the frame's unit 1 row, models carried, readiness bullet, short path table and check 1; the scope's unit 1 section, readiness table and short-path folds; days.csv days 1 to 16; the cte.csv rows named; APPROACH.md, the lens, UNIT-PLAN.md and AGENTS.md read rules. The day list matches days.csv word for word; kinds (9 U, 5 A, 1 Check, 1 Respond), the scored set, the readiness items, the retrievals and the minutes all agree with the layers above. The three handbook figures were checked live. One FIRM was found: s01 gave its own unit 2 readiness items for day 16, and they differ from the items in unit 2's field 4 (s02.md), so the two files contradicted each other. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:71 | FIRM | plans contradict each other | The "Day 16 readiness for unit 2" paragraph gave R3 (76 and 48 openings) and R4 (Training Survey 2022), but s02.md field 4, which owns unit 2's readiness check, gives different items (Lee's calls, a 2023 wage on a 2026 card) | Replaced with: "Use the final ten minutes for the two items in unit 2's field 4 (s02.md), which also holds their reteach on full-path day 18 or the short path's second session." (done) |
| s01.md:69 | SOFT | short path | "Keep days 5, 10 and 13 to 16 as separate sessions" leaves out day 9, which keeps its own session (frame short session 5; scope folds only days 2, 4, 6, 8 and 12). Without it the count comes to 10, not 11 | Read "Keep days 5, 9, 10 and 13 to 16 as separate sessions." |
| s01.md:172 | SOFT | time | Fifteen three-minute turns take 15 x 3 = 45 minutes, the whole session, with no time for changeovers or collecting. The frame's "about three minutes" allows a shorter turn | Read "15 turns of about two and a half minutes (about 38 minutes with changeovers)" |
| s01.md:54 | SOFT | code | R2 (and s02 item 2) is coded CD3.K1, but it tests reading a data year, not why career information matters | Code it as the readiness reading skill (a dated figure) or note "reading a dated figure" |
| s01.md:101 | SOFT | wording | The Q5 not-yet answer says "all four", but the item asks for six kinds | "tells me all six" |
| s01.md:172 | SOFT | field 8 | The tool has no verdict (rule 10) and no TOOL-ASKS link | Add "Fits as an offline sort; verdict in TOOL-ASKS.md" |
| s01.md:186 | SOFT | field 10 | Sources are a list, not a table with read status | Make a short table |
| s01.md:43 | SOFT | field 3 | The core link is a grade 7 row (m7-unit-rate-fractions). Unit 1 leans on no grade 8 core row, so this is defensible | Note "no grade 8 core lean in this unit" |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none. (Frame, unit 1 Devices: 15 pairs x "about three minutes" = 45 minutes fills the whole session. If the owner wants slack, say "about two and a half minutes". This is an option, not a fault.)
For the layers below: none (no section plans exist yet).

Checked:
- Day list against days.csv by script: 16 rows, identical
- Kinds, sections, codes per day, assessed days, readiness (day 1) and next-unit readiness (day 16), retrievals (days 4, 5, 7, 9 to 13)
- End test: day 15, 4 + 19 + 14 + 5 + 3 = 45; days 13, 14 and 16 and all short-path days sum to 45
- Arithmetic: R1 6, reteach 7, $665 and $31,920, 24%, D2 $38,000
- Handbook figures checked on bls.gov (pages modified 2026-11-30): web developers $92,650, graphic designers $62,960, technical writers $90,390, May 2025, bachelor's degree typical; profile 150 words
- APPROACH fields 1 to 10, error register A to D, family note in two languages with the trusted-adult and invented-worker option, privacy, practice 5's paper path
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md field 4, "Day 16 readiness for unit 2": the separate R3 and R4 items removed and pointed to s02.md field 4.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:1": {"docs/courses/career-exploration-grades-6-to-8/s01.md": "c196b01e33067831"}} -->
