STATUS: PASS
Line: unit statistics 5

Read cold: docs/courses/statistics/s05.md in full with its facts from data (plan_facts.py), against the frame's unit 5 row and every line naming the unit, the scope and sequence's unit 5 section, course-level checks and For the lead 4, days.csv days 57 to 79 and 90 to 92, 109, 129 and 149, the progression rows stat-random-variables, stat-binomial-geometric, stat-expected-value-decisions and their one hop (alg1-center-spread, stat-probability-rules, stat-position-normal), the S-MD lines and CUR-ST.9 and CUR-ST.10, and the context pages. The verdict as found is PASS. The day span (19 days, 58 to 69 and 72 to 78, with the investigation's days 70 and 71 left out), the sections, the kind counts (14, 2, 2, 1), the two sittings, the response in the first 15 minutes of day 72, the retrieval in day 58's 5-minute opening, the practices (MP8 day 62, MP4 day 73, MP1 day 76), the tools, supplies, cost ($43) and sensitivity controls all match the layers above. I reworked every key and they are all correct, for example X in {0, 2, 4} with mean 2 and SD √2, 12 − 2X giving 8 and 2√2, X ± Y giving 3, the mural mean 1.82, the binomial values 0.216/0.432/0.288/0.064 with scores 6 and 2.4, 0.8³ × 0.2 = 0.1024, the normal approximation 0.9032 against an exact 0.9033, the wheel at −1 with a fair price of 4, the policies at $200 and $210, 18/116 ≈ 15.5%, 68/952 ≈ 7.1%, 6/48 = 12.5%, and tie chances of 0.13 and 0.21. Both sittings add up to 50 minutes, and so do days 72 and 78. The bead retrieval is correct. The fact rests on a named source: a Florida Pick 3 $1 straight paying $500 at 1 in 1,000 gives a $0.50 expected loss.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/statistics/s05.md:63 | SOFT | check logistics | Item 5 says to reveal the exact binomial result (0.9033) only after students record their estimate. With 30 students working at different speeds in one sitting, one teacher cannot time that. | Print "The exact binomial result is 0.9033" in the item-5 stem after the estimate line, or on a slip handed out with the item. |
| docs/courses/statistics/s05.md:74 | SOFT | one ask | Item 5 adds a second case (p = 0.03) on top of the approximation. | Optional: keep it, or move the p = 0.03 judgment to day 78's redo. |
| docs/courses/statistics/s05.md:193 | SOFT | sensitivity list | The frame asks for every person and place the problems show, but the list names only a studio, choirs and a rink. It leaves out the chimes, mural, ribbons, scans, lanterns, wheel, rivets, soccer team and the Florida lottery. | "Settings include a studio, choirs, a rink, a soccer team, a rivet line, a mural, chimes, ribbons, lanterns, a prize wheel and one state lottery's published table." |
| docs/courses/statistics/s05.md:165 | SOFT | field 8 | There is no link to a course TOOL-ASKS.md (UNIT-PLAN rule 10), and the course has no such file. | Add the link once the course's TOOL-ASKS.md exists. |
| docs/courses/statistics/s05.md:159 | SOFT | time | Day 72's response gives 7 minutes of repair to eight error groups (A to H) across six codes. The scope sets the 15 minutes, so this is tight but allowed. | Optional: say that the printed repairs carry groups beyond the largest two, with the rest finished at home. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section plans u05-1 to u05-3 do not exist yet, so the exit questions and the wrong worked examples are still to write. plan_facts.py prints "code not found" for CUR-ST.9 and CUR-ST.10, which are in data/standards/curio-math-electives.txt lines 30 and 31 (a script issue).

Checked:
- Header, sections, kinds and weeks against days.csv, the frame and the scope
- Field 2: the parts by verb for all 11 codes, the limits, the models tied and withdrawn (histogram 58 to 63, tree 75 to 76), the practices and a language goal for each section
- Field 3: the handoffs and the earlier-course minutes (5, on day 58)
- Field 4: the retrieval only, timed (2 + 2 + 1)
- Field 5: every key reworked, both sittings' minutes, no item before its teaching day, no reuse of taught numbers, look-fors and two samples on each teacher-judged item, accommodations
- Goal map: 16 teaching days
- Error register: one mistake per letter
- Response allocation: days 72 and 78 at 50 minutes each
- Tools, supplies and cost against days.csv and the frame
- Family note in English and Spanish
- Sources and credit lines; one web check (not needed in the end); the Florida payout fact
- Day list against days.csv
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:statistics:5": {"docs/courses/statistics/s05.md": "d23b3cdaa8bc35e6"}} -->
