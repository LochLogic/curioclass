STATUS: PASS
Line: unit computer-science-grade-2 5

I read docs/courses/computer-science-grade-2/s05.md (Unit 5: People who made computing tools, days 28 to 32, one section 5.1) in full, alongside its plan_facts output. I judged it against the frame's unit 5 row and the lines that name the unit, scope-and-sequence unit 5 and its course-level checks, days.csv rows 28 to 32, the progression rows g2-people-solve and g2-interests-careers with one hop each way, APPROACH.md, UNIT-PLAN.md, the lens, STANDARD.md (practices, privacy, real cases) and the three CSTA statements. The day list matches days.csv word for word. Kinds, codes, skills, retrieval rows (28, 29, 30, 32), the assessed day 31 and respond day 32, practices per day, vocabulary, the compelling question, the anchor, the span rule for case cards, the abacus open left edge, and the sensitivity and safety controls all agree with the layers above. Every day sums to 30 minutes. Day 31 is 3 + 10 (3 + 6 + 1) + 15 (five groups of six at 3 minutes each, which is 20 seconds a child plus 1 minute to switch) + 2 = 30. Days 28 to 30 are 3 + 9 + 8 + 7 + 3 = 30. Day 32 is 3 + 8 + 14 (5 paper + 9 spoken, 30 x 15 s = 7.5 + 1.5) + 3 + 2 = 30. I traced the facts I doubted to their sources: punch cards 1890 to 1950 (Census Bureau transcript), the Seaton device "first used in 1872 ... and then again in 1880" (Census Bureau page), and the abacus page with its 1946 Tokyo contest and continued use (Computer History Museum). Each holds. Verdict as found: no FIRM, PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-2/s05.md:55,57 | SOFT | field 5 owner | The HU-15 and CE-16 rows have four cells under a five-column header, so their Owner cell is missing (UNIT-PLAN field 5 asks for the owning section). | Append ` section 5.1 \|` to the end of lines 55 and 57. |
| s05.md:57 | SOFT | exit passable | Each picture card already pairs an interest with its job (birds and a wildlife worker), so the interest-to-job link (error E) is given away. Only the computing use is truly asked. | Offer the interest pictures and the job pictures as separate sets, and have the child pick one of each. |
| s05.md:56 | SOFT | stem gives away | The picture shows a hole by 7 in an "Age in years" row and the count for 7 going up, which nearly states the meets answer. | Show the punched card and the machine without the row label, and let the child say what the hole stands for. |
| s05.md:51 | SOFT | time, tight | In 6 minutes, grade 2 children must hear the case read, mark two endpoints, place the card and draw or write two ideas. That fits but is tight. | Accept a spoken explanation to the teacher during the spoken rounds when drawing runs over. |
| s05.md:15 | SOFT | teachable without prep | The Inka period and Tupicocha's documented use are to be marked as spans, but the plan gives no dates for either, so a teacher cannot draw them from the plan. | Give the period each source states (for example, the Inka period as MALI's 2020 page words it, and Tupicocha as still in use per the 2019 resolution) in field 10's khipu line. |
| s05.md:14-16 | SOFT | APPROACH field 2 | Practices are named only by code. APPROACH asks for the code plus our label. | Write "ESR1 (ethics and social responsibility), HCD10 (human-centered design), IC3 (inclusive collaboration)" once, at the day 28 bullet. |
| s05.md:73 | SOFT | retry item | The day 32 thermostat and ticket-machine matches give no pictured need choices, unlike day 31. | Add three pictured needs, one of them a same-setting distractor (error A). |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none. (Note only: the frame and days.csv name the Smithsonian khipu page as the khipu source. That page is still a browser check, and the plan carries the khipu facts on opened Museo de Arte de Lima and Peru Ministry of Culture sources instead. This fits the frame's "where the sources say so" and needs no change. I opened both Computer History Museum URLs, the frame's calculators/1/1 and the plan's analog-digital/1/1, and both serve "The Versatile, Venerable Abacus".)
For the layers below: section 5.1 should carry the span dates for the Inka period and Tupicocha, and the separate interest and job card sets if the spoken item is changed. unitplan.py printed no lines for any uNN-*.md file.

Checked:
- Day list against days.csv (goal and note text word for word; kind, codes, skills, school day, assess, retrieves)
- Header, sections, days by kind, the timeline as the carried model, practices per day against scope
- Retrieval-only field 4: rows and days match `retrieves`, prompts, answers and repairs
- End-of-unit items: one ask each, new cases (elevator and scale, punch card, new job cards), look-fors and meets and misses samples, error letters, all three ids covered, minutes
- Goal map, daily evidence, timing for 30 children on all five days, marking and response minutes
- Error register (one mistake per letter), response allocation by letter, grade 3 hand-on note
- Tools: none, zero devices, no accounts. Supplies, safety on days 28 to 32, no blindfolds, no family-job questions, khipu as living Andean practice, braille as made by a blind teenager
- Facts: census punch cards 1890 to 1950 and Seaton device 1872 and 1880 (Census Bureau pages), the abacus page (Computer History Museum); others read for plausibility
- Family note (swap rule, ids named if the unit is left out), sources dated, no company names, no em dashes, links free of tracking parameters
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-2:5": {"docs/courses/computer-science-grade-2/s05.md": "813d6661f087f168"}} -->
