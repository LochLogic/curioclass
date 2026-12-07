STATUS: PASS
Line: unit social-studies-grade-3 01 (trusted final read)

Read cold: docs/courses/social-studies-grade-3/s01.md in full, against the frame's unit 1 row, seams, models and checks, the scope's unit 1 section and course-level lines, days.csv days 1 to 24, the progression rows ss3-map-skills, ss3-globe-grid, ss3-home-region, ss3-land-changes, ss3-inquiry-questions, ss3-claim-evidence, ss3-biography and ss1-leaders, the lens, STANDARD.md, DEFAULTS.md and the named codes in the standards files. As found, the read was FAIL on three FIRM faults: a wrong answer key (Q2's scale bar), a Day list that no longer matched days.csv (days 16 and 22), and goal-map exit shapes that named different exits from the exit table. All three are fixed in s01.md. The inquiry arc, readiness, retrieval, end-of-unit coverage (all 14 day 23 codes), minutes (days 22, 23, 24) and sensitivity controls agree with the layers above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:75 | FIRM | wrong key | Q2's key says the bar for one square is labeled 15 meters, but packet G (line 67) says one square is 10 meters, and the Q2 rubric (line 94) says 10 m | "labeled 15 meters" changed to "labeled 10 meters" (done) |
| s01.md:253, 259 | FIRM | data mismatch | The generated Day list differed from days.csv. Day 16's note lacked "the local nation's own page is taught in the day and not checked by an exit", and day 22's note lacked "compressible (shorter block)" | Day list rows rebuilt from days.csv for this unit only, with unit_skeleton.swap_day_list (done) |
| s01.md:114, 142, 146, 147, 153 | FIRM | self-contradiction | The goal map's exit shapes named different exits from the exit table: day 2 "new bike rack case" vs E2 on our own town; day 3 "circles ... writes one globe fact"; day 7 "Clover Court map, bar count" vs E7 garden map key and north; day 8 "Reed Pond, names a feature" vs E8 bar count only; day 14 "four lettered places" vs E14 river and lake | E2 rewritten as the New Bike Rack Card transfer case; goal-map rows 3, 7, 8 and 14 reworded to describe E3, E7, E8 and E14 (done) |
| s01.md:20 | SOFT | wording | "The local C3 file holds identifiers only. The paraphrases above..." is untrue: data/standards/c3-indicators.txt holds ids and our own words, and no paraphrases appear above the line | Replace with "Part wordings in field 5 are our own words (data/standards/c3-indicators.txt)." |
| s01.md:80, 81 | SOFT | item shape | Q7 has two asks and Q8 has three (map, Elwha, Boat Parade), with Q8 given 3 minutes | Split Q8's Boat Parade part into the day 18 practice, or give Q8 4 minutes and Q9 3 |
| s01.md:117, 121 | SOFT | item shape | E5 (cell and line kind) and E9 (caption and E9b map) each ask two things | Move the second ask into that day's practice |
| s01.md:113 | SOFT | code fit | E1 is coded D1.1.3-5 but measures how a person made a change (ss1-leaders, biography), not why the question matters to others | Recode E1 as "biography thread (ss3-biography); H" |
| s01.md:225-229 | SOFT | check set | The frame says California, Tennessee and New York are read unit by unit at the unit plan. Tennessee has no row | Add a Tennessee 2024 grade 3 row once it has been read, or "not read; to read" |
| s01.md:62 | SOFT | shorter path | Day 22 is now compressible, and the scope folds it into day 23's opening on the 150-day route. Day 22 holds the only scored revision minutes, and nothing says where they go | See "For the layer above"; until then, add a sentence saying day 22 does not fold |

Counts: 3 FIRM, 6 SOFT.

For the layer above: scope-and-sequence.md, "Shorter path", the about-150-days list: day 22 (review, into 23's opening) cannot fold. Day 22 holds 20 minutes of scored feedback and independent revision, and day 23 is a full 40-minute assessment. Suggested change: replace "22 (review, into 23's opening)" with "10 (the school-grounds map, into 9 as a short sketch)", which already has its fold described. That keeps ten folds.
For the layers below: section plans should use the corrected Q2 key (10 m), the bike rack E2, and the day 16 note that the local nation's page is taught but not checked by an exit.

Checked:
- Header: day span, weeks, sections and kind counts (14, 3, 5, 1, 1) match days.csv.
- Day list against days.csv for every field (after the fix).
- Readiness on day 1 (ss1-leaders) and the day 2 reteach; retrieval rows for days 3, 7, 16 and 19 match the days.csv notes.
- Day 23: every one of the 14 codes has an item or a judged record. Minutes add up: 5 + 30 (2 + 28) + 5 = 40. Day 22: 5 + 15 + 18 + 2 = 40. Day 24: 5 + 20 + 5 + 10 = 40.
- Five-region convention: all 50 states placed once.
- Map facts: Maputo (Africa, S and E), Accra (N and W). Elwha facts: two dams, removal from September 2011 to 2014, more than 70 miles of river.
- Standards codes and part wordings, including MA.1.T1.3 and MA.1.T1.4.
- Frame safety lines: no home maps or addresses, Native nations named as present, no sacred material.
- Biography thread: day 1, with the fallback card.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:75, Q2 key: 15 meters changed to 10 meters.
2. s01.md Day list: days 16 and 22 rebuilt from days.csv.
3. s01.md:114 E2 rewritten as a new-case bike rack exit; goal map rows 3, 7, 8 and 14 aligned with E3, E7, E8 and E14.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-3:1": {"docs/courses/social-studies-grade-3/s01.md": "18416460ad03feca"}} -->
