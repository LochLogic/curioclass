STATUS: PASS
Line: unit social-studies-grade-3 02 (trusted final read)

Read cold: docs/courses/social-studies-grade-3/s02.md in full, against the frame's unit 2 row, seams and checks, the scope's unit 2 section, days.csv days 25 to 48, the progression rows ss3-levels-of-government, ss3-rules-rights, ss3-taking-part, ss3-deliberation, ss3-state-constitution, ss1-voting and ss1-group-roles, and the named codes in the standards files. As found, the read was FAIL on two FIRM faults: the Day list no longer matched days.csv (days 33, 35 and 46), and six goal-map exit shapes named different exits from the exit table. Both are fixed in s02.md. The inquiry arc (a question with several defensible answers: elected leaders, direct votes or a balance), readiness on day 24, the day 26 retrieval and repairs, the day 47 coverage of all 15 codes, the minutes and the controls on the real class vote and the tribal constitution all agree with the layers above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:288, 290, 301 | FIRM | data mismatch | The generated Day list differed from days.csv. Day 33's goal is now "Trace a town law back to the problem it solves, and say what it protects", day 35's goal is shorter, and day 46's note now begins "compressible (shorter block)" | Day list rows rebuilt from days.csv for this unit only (done) |
| s02.md:166, 170, 176, 178, 181, 183 | FIRM | self-contradiction | Goal-map exit shapes named exits the exit table does not give: a Larkfield case (E25 is a bus rider), a form comparison (E29 tells councillor from manager), a coat bin case (E35 is a bus shelter), a three-setting comparison (E37 is the Rilla election card), why the minority is heard first (E40 is Hugo's double-counted ballot), and the clause's year and part (E42 asks only the right) | The six rows reworded to describe E25, E29, E35, E37, E40 and E42 (done) |
| s02.md:20 | SOFT | wording | "The local C3 file holds identifiers only" is untrue: c3-indicators.txt holds ids and our own words | Replace with "Part wordings are our own words (data/standards/c3-indicators.txt)." |
| s02.md:96 | SOFT | new case | Q8 asks the day 45 closing question again with the Class record, which is the same class-made record used on day 45. Only the Local record is unseen | Pair the fresh Local record with an unseen made-up meeting card instead of the Class record |
| s02.md:83, 95, 138, 146 | SOFT | item shape | Q1 (four asks), Q7 (two), E26 (two cases) and E34 (three) are not one ask each | Split the extra asks into practice, or into separate items with their minutes |
| s02.md:155 | SOFT | guessable | E43 is a yes/no question ("Must it copy three branches?"), which can be passed by guessing | Ask "Name the two branches the Menominee constitution sets up" |
| s02.md:98-100 | SOFT | codes | D1.1, D1.2 and D1.4 are scored on day 47 although days.csv day 47 does not list them (the frame lists D1 as practiced in unit 2) | Mark these rows "practice record, not scored", or ask the scope owner to add them to day 47 |
| s02.md:270 | SOFT | check set | The frame says Tennessee's grade 3 civics is read at this unit plan. The row says it was read from STANDARD.md only | Read Tennessee 2024 grade 3 and record what it adds |
| s02.md:68 | SOFT | shorter path | Day 46 (25 minutes of scored revision) is on the scope's 150-day fold list, into day 47's opening, which has no free minutes | See "For the layer above" |

Counts: 2 FIRM, 7 SOFT.

For the layer above:
- scope-and-sequence.md, "Shorter path", the about-150-days list: replace "46 (review, into 47's opening)" with "32 (our own town's pages, into 31)". Day 46 holds 25 minutes of scored revision, and the full 40-minute day 47 cannot absorb them.
- frame.md unit 2 "What students learn" and the ss3-rules-rights row both say "a school rule and a town law traced to the problem each solves". days.csv day 33 now traces only a town law. Owner call: restore "Trace one school rule and one town law back to the problem each solves, and say what each protects" in days.csv day 33, or drop the school rule from the frame and the row.

For the layers below: section 2.3 should follow day 33's town-law goal and day 35's shorter goal. Section 2.6's day 46 is now marked compressible.

Checked:
- Header: span, weeks, sections and kind counts (14, 1, 7, 1, 1).
- Day list against days.csv for every field (after the fix).
- Readiness items match the day 24 note (ss1-leaders, ss1-voting, ss1-group-roles) and the codes MA.1.T1.2, T1.5 and T1.6. The day 26 retrieval of ss1-elected-leaders and ss1-citizens has repairs on days 27 and 34, as the scope says.
- Biography on day 35.
- Day 47: all 15 codes have an item or a judged record, and the minutes total 30. Days 40, 46, 47 and 48 total 40 minutes each.
- Facts: the 1780 Massachusetts constitution, mainly by John Adams; Colorado 1876; the Constitution drafted in 1787 and ratified by the states; the First Amendment proposed by Congress and ratified by the states; the Menominee Restoration Act of 1973.
- Controls: the class vote is on a real class choice; the tribal government is described without a three-branch template; no family or political disclosure.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md Day list: days 33, 35 and 46 rebuilt from days.csv.
2. s02.md goal map rows 25, 29, 35, 37, 40 and 42 aligned with their exits.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-3:2": {"docs/courses/social-studies-grade-3/s02.md": "63019877dd5d805f"}} -->
