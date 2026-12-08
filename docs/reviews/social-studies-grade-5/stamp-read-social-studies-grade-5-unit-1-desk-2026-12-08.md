STATUS: PASS
Line: unit social-studies-grade-5 1 (trusted final read)

Read docs/courses/social-studies-grade-5/s01.md in full against the frame (unit 1 row, seams, models carried, sensitivity, course-level checks, cross-subject lean), the scope and sequence (unit 1 section and course-level lines), the days.csv rows for days 1 to 14 (all scope columns), the progression rows ss5-colonial-encounters and ss5-colonial-regions with their six grade 4 assumes, the social studies lens, STANDARD.md, DEFAULTS.md, AGENTS.md "What a read fails on" and "Layers align up", and the codes MA.5.T1.1 to 4, D1.1.3-5, D3.4.3-5 and D4.1.3-5. Day span, sections, kinds (10, 2, 1, 1), goals, codes, the day 13 end-of-unit assessment and the day 14 readiness for unit 2 match. The compelling question can be honestly answered more than one way from the unit's sources, and the war days pair English and Native accounts. The checked facts hold: the 1629 and 1663 charter clauses, Penn's Frame II and III and Laws XXXIV and XXXV, Easton's 1675 land-document grievance, Underhill on Mystic, and Hutchinson's banishment. The assessment adds to 34 minutes and day 14 to 40. One FIRM was found: the day 13 minutes in field 7 contradicted days.csv. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:168 | FIRM | contradicts layer above | "Day 13: directions one minute, assessment 34, checking and collection five." days.csv day 13 check_min is "Return and repair 5; Directions 1; End-of-unit assessment 34" (opens_min 6). The plan drops the return and repair, and adding it back to the plan's parts gives 45 minutes. | Now reads "Day 13: return and repair five, directions one minute, assessment 34; collect papers as children finish." (5 + 1 + 34 = 40) |
| s01.md:54 | SOFT | item wording | The Q4d stem says "northern enslavement symbol", but card 5's table (lines 72 to 73) has all four labor arrangements, enslaved labor included, in the Middle colonies. The key credits Massachusetts only. The printed map (u01-4/map-assessment.svg) shows one symbol, so it scores correctly in use. | Next edit: "Circle one New England enslavement symbol on card 5" (items.csv and section 1.4 together). |
| s01.md:115 | SOFT | weaker exit | The X11a stem gives away three of the four answers ("earns wages", "owes a bound term", "enslaves"). | Describe each arrangement without its label word. |
| s01.md:117 | SOFT | weaker exit | The X12 stem names the crop and labor ("wheat and enslaved people"), so the exit checks key-making only, not reading the inset. | Have the child read crop and labor from the inset's record. |
| s01.md:57 | SOFT | item fit | Q7 asks why a made-up path decision matters. The days.csv goal says "why the unit question matters to others". The transfer case reaches the land question only by analogy. | Add "Connect it to our land question" to the key's look-fors. |
| s01.md:213 | SOFT | check set | Tennessee is not compared (its PDF refused automated reading). | Lead opens it in a browser (standing rule) and records the comparison. |
| s01.md:216 | SOFT | process state | The sensitivity study is listed as required and not completed. The frame and the days.csv notes call for the sensitivity read with the unit plan. The plan flags it correctly, but the study is still open. | Run the sensitivity read before days are signed off. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below:
- Section 1.4 map-assessment.svg prints one labor symbol and no crop symbols. s01 card 5 says all four labor arrangements occur in each region and gives crops as map data. Section 1.4 read to judge.
- If Q4d is reworded later, items.csv s01-Q4d and u01-4 assessment.md and key-assessment.md move with it.

Checked:
- Day span, sections, kinds, goals, codes and notes against days.csv; Day list table.
- Compelling question, supporting questions, the closing claim at grade 4 depth (frame: before unit 3).
- Every Q and X item: one ask, new case, key, error letters, owner section.
- Assessment timing (6+4+3+12+1+6+2 = 34), day 13 and day 14 minutes.
- Retrieval rows against days.csv notes and the progression assumes; models carried (timeline, scale, key, region, perspective).
- Safety and sensitivity: no reenactment, no graphic account, nations in the present tense, no child represents a group.
- Facts: charters, Penn, Easton, Underhill, Hutchinson; source table.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:168, the day 13 minutes now follow days.csv (return and repair 5, directions 1, assessment 34).
unitplan.py check: 0 failures on s01.md. gate.py --course social-studies-grade-5: 0 new failing lines (1 new note line, the prose word count). Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-5:1": {"docs/courses/social-studies-grade-5/s01.md": "a019afef950e522d"}} -->
