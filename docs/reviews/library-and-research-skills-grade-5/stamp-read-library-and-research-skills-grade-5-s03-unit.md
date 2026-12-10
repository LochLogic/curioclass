STATUS: FAIL
Line: unit library-and-research-skills-grade-5 3

I read the written plan and its generated facts against the grade 5 library frame, scope and sequence, day rows, progression and library guidance. The written plan matches the unit's scope and passes its checks. The generated read view still contradicts the course on the ownership of four carried standards and on the time available for the assessment.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:6, rendered lines 13 to 17 | FIRM | Standards ownership and depth | The generated block calls all five codes begun here and names the whole standard for each. The frame and progression revisit I.B.1 and IV.B.4 from grade 4, VI.B.2 from grade 2 and VI.A.2 from grade 4. II.B.2 begins here with factual differences and its grade 7 owner assesses perspectives. | Derive revisit or begun from the owning row and show the carried part and its limits. Use the same ownership rule when the assessment view renders carried items. |
| s03.md:43, rendered line 83 | FIRM | Assessment time | The generated direction tells the teacher to fit all four code rows in 12 minutes. Day 19, the frame, the scope and field 5 give 13 minutes to part 1 and 12 to part 2. | Render the complete 25-minute sitting with its two part budgets. The written plan already gives the full schedule. |
| s03.md:53 | FIRM | Evidence notes, fixed | The draft asked for answer-only notes but did not explicitly ask students to restate the evidence or tell the teacher how to score copying. | Item 1a now asks for notes in the student's own words, requires brief independent wording and assigns copied sentences to B. |
| s03.md:107 | FIRM | Shorter session, fixed | The original working blocks for days 15, 18 and 20 could exceed the shorter session's 26 working minutes. | Give days 15, 18 and 20 explicit 26-minute paths. Keep the inquiry share, reflection and individual response try. |

Counts: 4 FIRM, 0 SOFT. Two FIRM fixed and two remain in the generated view.

For the layer above: The frame, scope, day rows and progression already give the correct timing and ownership. Correct the shared renderer directions at `scripts/unit_skeleton.py:1772`, `scripts/unit_skeleton.py:2026` and `scripts/unit_skeleton.py:2058` as described above. No course data change is needed.

For the layers below: none.

## Late leans

- The school-year pack lists no late or overlapping progression lean for unit 3. The ELA rainforest notes can be reused, and science's later water question is an optional reuse. The closed redwood set carries the full inquiry independently.

Checked:

- The scope and sequence is green and Unit 3 was open. Section 3.1 owns all six days and every item. The day list matches the starter byte for byte. Checked both grade 4 retrievals, the day 18 source choice and lateral check, the grade 6 handoffs, and the use of notes and bibliography in unit 4 and on day 28.
- Followed the skill card from the models through paired practice and withdrawal. Checked the novel daily cases against the two earlier plans, independent assessment cases, sample answers, error letters, rubric and response moves. No factual estimate in the invented cases is presented as measured field data.
- In a 35-minute session, day 17 fits 5 + 10 + 4 + 5 + 5 working minutes with reteaching. Fifteen pairs work at once. Day 18 uses 5 + 8 + 8 + 4 + 4, including 2 minutes per partner. Day 19 uses 3 + 13 + 12 + 4 + 3. Day 20 uses 3 + 4 + 15 + 5 + 5 + 3. Marking is 60 minutes after class and each student gets five minutes to revise and five for a fresh try.
- Checked the bilingual family note, closed paper path, privacy, stop rule, private correction, disclosure response and maker representation. The photo's source page supplies its maker, subject, consent statement and CC0 dedication. The separate thumbnail returned a tool error and the image was not visually inspected. Browser check for the thumbnail only. No source fact was left from memory. [Photo and rights](https://commons.wikimedia.org/wiki/File:Man_in_front_of_Redwood_tree_at_Portola_Redwoods_State_Park.JPG)
- `python -X utf8 scripts/unitplan.py check library-and-research-skills-grade-5` prints PASS for s03.md and exits 1 because the separate s04.md starter is incomplete. `python -X utf8 scripts/check_safety.py` reports all tools clean. The runner owns the gate runs.

Not checked: section plans, days, items. The continuum file and the classroom's actual rainforest sources were not part of the read.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Item 1a requires independently worded notes and sends copied sentences to B.
2. The shorter-session directions now fit the available working time on days 15, 18 and 20.

unitplan.py check: 0 failures on s03.md. Result after fixes: FAIL because the two generated directions remain.

<!-- read-hashes {"unit:library-and-research-skills-grade-5:3": {"docs/courses/library-and-research-skills-grade-5/s03.md": "d8344b6576ee71ce"}} -->
