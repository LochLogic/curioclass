STATUS: PASS
Line: unit health-grades-9-to-12 14

I read docs/courses/health-grades-9-to-12/s14.md in full, with its facts rendered by plan_facts.py. I judged it against frame.md (the unit 14 row, the doing-indicator rule, the goal thread, the safety section and the sensitivity reads), scope-and-sequence.md (the unit 14 section, response time, the shorter path and the end-of-course carry), the days.csv rows for days 51 to 56, the progression rows g9-fn-habits-groups, g6-fn-eating-patterns and g8-phw-habits-personal-community, APPROACH.md, the health lens, DEFAULTS.md and UNIT-PLAN.md. The day span, kinds and codes match. So do the HECAT FN outcomes, the readiness check in day 51's last ten minutes and its reteach in day 52's first ten, the retrieval on day 52, the per-student station record on day 53 carried to day 54, goal slot 10 with a 30-minute sitting on day 54, and the return of marked sheets on day 56. The food and station controls all match the layers above: no weighing, calories or good and bad foods, allergies checked first, no knives, a food-free station, optional eating, soap and water in place of sanitizer, and a no-sink path. All the arithmetic in the cases is right: item 1 ($63 against $56), item 2 ($18 + $18 + $16 = $52 and the time fits), the day 52 flyer ($21 against $22), exit 52 ($15 against $16) and the readiness key ($5). The 20-second hand-washing method and the food-safety facts are accurate and dated. The plan found no FIRM. The read passes, with SOFTs only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-9-to-12/s14.md:1 | SOFT | header | The title reads "Unit 14: Unit 14" instead of the unit's name. | "# Unit 14: Meals that work for a group" |
| docs/courses/health-grades-9-to-12/s14.md:3 | SOFT | leftover | The skeleton's instruction comment ("Replace every marker line ...") is still in the file. | Delete the comment line. |
| docs/courses/health-grades-9-to-12/s14.md:69 | SOFT | wrong answer filed under the wrong letter | Item 5's miss "Dry hands on a towel and serve" is filed under C, "Rinsing alone removes the risk", which does not describe it. | Make the miss "Rinse quickly with water and serve." (C) |
| docs/courses/health-grades-9-to-12/s14.md:70 | SOFT | item wording; wrong answer filed under the wrong letter | Item 6 does not say what choice the cousin faces. Its miss ("because I say so") is filed under E, which is about appearance. | Name the choice: "The cousin can add a corn side or a second helping of stew on Saturday." Make the miss "because it looks nicer" (E). |
| docs/courses/health-grades-9-to-12/s14.md:43 | SOFT | passable by elimination | In the readiness item, the cold lentil salad is the only cold dish, and salad plus fruit is exactly $5, so the item nearly gives its answer. | Add a second cold option (for example, a bean wrap at $3) so more than one pattern works. |
| docs/courses/health-grades-9-to-12/s14.md:158, 163 | SOFT | time is tight | Each station turn of 5.5 minutes holds a 3-minute wash for six students, a 90-second guided dish and a 1-minute independent repeat, while the teacher records four practices for six students (5 x 5.5 = 27.5 minutes). It can run only if the independent minute serves as the redo after a written cue. | Say so in the rotation: "the last minute is the redo after the cue, and it is what the record scores." |
| docs/courses/health-grades-9-to-12/s14.md:124 | SOFT | home task close to the exit | The family talk about how a fictional club shares a meal on a short break is near the day 52 exit (a two-person art club lunch). | Make the home talk about a fictional household's busy-night supper plan. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (no section plans for unit 14 exist yet).

Checked:
- Header, day span 52 to 54, one section, kinds (understanding 2, check 1). The day list matches days.csv (unitplan.py PASS).
- Codes NHES.S7.12.2 (day 52) and S7.12.4 (day 53), both checked on day 54. HECAT FN HBO1 and 8 on day 52, HBO10 and 11 on day 53. Standards in our own words only.
- Field 4: given on day 51 (its first line), with a 2 + 6 + 2 minute item and a 10-minute reteach on day 52 under the more-than-a-third rule. The retrieval task matches the days.csv retrieves column. Unit 13's plan now points to this item (fixed in s13.md).
- The goal-plan step card has 8 steps with frames. The teacher models on day 52, pairs work on days 52 and 53, the card is withdrawn for day 53's last task and is absent on day 54.
- Doing indicator: four practices each recorded per student on day 53, with written cues and a redo before day 54's scoring. A diagram alone never earns the mark. The optional assembly cannot lower the result. Day 79 carries the record without re-scoring it.
- Safety and sensitivity controls follow the frame, scope and days.csv. The family note is in English and Spanish, with the 18-or-over rule.
- Time: day 52 is 5+5+5+8+15+7=45; day 53 is 5+4+27.5+5+3.5=45; day 54 is 10+5+25+5=45, with a 30-minute sitting. The short path is 40 on each day, with a 25-minute sitting on day 54, as the scope sets.
- The APPROACH fields are present: standards, outcomes, three objectives, one skill with steps, F1 and F2 dated, scenarios, teacher-views note, help, words and frames, access.
- unitplan.py check: PASS.

Not checked: section plans, days, items. The source URLs were not opened (hosts refused by the network in this session).

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-9-to-12:14": {"docs/courses/health-grades-9-to-12/s14.md": "e42f52a79a4f6e6b"}} -->
