STATUS: PASS
Line: unit physical-education-grades-6-to-8 1

I read the Unit 1 plan with its rendered facts against the course frame, scope and sequence, days.csv, the three progression rows and their handoffs, and the four 2024 PE indicators. I used the PE approach, standard, and reader lens to check the assessment, spacing, heat, water and access decisions. The revised plan passes the contributor read.

| file:line | FIRM or SOFT | kind | what was wrong | the exact fix |
|---|---|---|---|---|
| s01.md:38 | FIRM | safety | The day 2 retrieval preceded the safety repair, leaving the order of ball use unclear for students who missed the safety item. | Repair safety first and have students with a safety miss shadow the retrieval until the repair is complete. |
| s01.md:52 | FIRM | evidence | The sidearm check was described as another game observation, with no clear teacher-observed drill for that form. | Use the five throws as a drill without game points. Carry the separate day 10 game observation and keep the day 12 game round for conduct. |

Counts: 2 FIRM, 0 SOFT.

For the layer above: none.

For the layers below: none.

Checked

- The generated Day list matches the starter exactly. The plan is UTF-8 with LF and has ten teaching-day Goal map rows.
- Day 1 has the two readiness rows in its final ten minutes. Day 2 has both grade 5 retrieval rows. Cue and analysis cards are withdrawn on day 9. The shorter paths retain both practice and independent evidence.
- The four form marks use drill and game evidence, with the roll and underhand evidence carried from day 9. Day 10 includes written feedback and retry time before the score. Day 11 uses a new three-frame picture. Day 12 closes conduct from both game settings and checks students' named safety actions.
- Both assessment sessions and day 13 add to 45 minutes. The assessment watches six groups at four minutes each. Cue growth compares two baseline and two closing attempts on the roll and underhand throw.
- Safety steps name all thirteen days. The source notes identify the public standards and safety guidance used. No fact remains marked browser check. The illustrative error cases are labeled from memory. The activity setup and target dimensions are author choices.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. The course runner handles the full gate.

Not checked: section plans, days, items. The pre-existing Unit 2 starter is outside this read.

The read found two FIRM issues. Both were fixed in the unit plan and rechecked against the rendered plan and upstream records.

unitplan.py check: 0 failures on s01.md. The course command returned 1 on the out-of-scope s02.md starter. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:1": {"docs/courses/physical-education-grades-6-to-8/s01.md": "a99e88e039ee94c2"}} -->
