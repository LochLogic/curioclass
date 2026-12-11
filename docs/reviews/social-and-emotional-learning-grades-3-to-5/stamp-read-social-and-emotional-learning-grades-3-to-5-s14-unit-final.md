STATUS: PASS
Line: unit social-and-emotional-learning-grades-3-to-5 14

Read docs/courses/social-and-emotional-learning-grades-3-to-5/s14.md in full with its facts (plan_facts.py), against the frame's unit 14 row and the lines naming unit 14 (leave-out bridge for the goal steps card and focus plan, ELA and health seams), the scope's unit 14 section, shared cards, course-level checks and shorter path, days.csv days 139 to 148, the six g5 progression rows and their g4 and g6 neighbors, CASEL codes SA7, SA8, SA9, SM3, SM4 and SM5, and AASL V.D.1 and V.D.2 (data/standards/aasl-words.txt). The day list matches days.csv word for word. Sections, kinds, codes, the four-week goal and three-week record timing (weekly checks 140, 142, 144 and 146 fall in weeks 6, 7, 8 and 9), the check mapping by code and the privacy controls on SA7 and SA9 agree with the layers above. The cards (goal steps; the focus plan with its try-again step) match the shared cards and unit 6. The Check fits: 8 pairs on 146 plus 7 on 147 = 15 pairs, 14 teacher minutes inside the 20-minute parallel block. Days 146, 147 and 148 each add to 30. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:9-13 | SOFT | no minute budget | Days 139 and 143 each model three sub-skills, and 139 also starts the goal, planner and record. No minutes are given for either day, nor for the Fluency days. They are feasible but unshown. | Add a teaching-pace line, for example 139: 5 open + 3 hook + 12 model three cards + 6 start goal and record + 4 exit = 30. |
| s14.md:13 | SOFT | day goal part missing | days.csv day 144 has pairs "answer a put-down from an invented practice record". The plan's 144 has the drummer's purpose and a backup plan, not the put-down. | Add "and answer a put-down from a short record" to the 144 sentence. |
| s14.md:25 | SOFT | inconsistent detail | Says to show a made-up four-week log in day 139's first case, but the 139 first case (Lou and Min) has no log. | Name the log in the Lou and Min case or drop the sentence. |
| s14.md:50 | SOFT | team product scored per student | SM5 evidence is the 142 team recovery ("each team's recovery", line 10), but the look-for says "each student moves a dated job". | Say "each student marks the job they moved on the team planner". |
| s14.md:23-36 | SOFT | returns not listed | The three-minute returns on 140 to 146 (calm-down plan, situation questions, chain, goal steps, planner, focus plan) are not named in the plan's own text, only in the day list. | One line under field 4 naming them. |
| s14.md:105 | SOFT | missing frame element | The frame's provisional cost (about $10 printing) is not stated. | Add "Provisional cost for 30: about $10 printing." |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: Generator note, not a unit fault: scripts/plan_facts.py and unit_skeleton.py print "AASL.V.D.1/V.D.2: code not found" because they read only casel-5.txt. Both codes are in data/standards/aasl-words.txt (lines 60 and 61). Section plans for 14.1 and 14.2 should carry the 144 put-down rehearsal from days.csv.

Checked:
- Header, sections and days, kinds count, weeks 6 to 10, against days.csv and the frame row.
- The day list against days.csv: identical, all 10 rows.
- Codes per day and the check mapping by code: SA7 page 1; SA8 and V.D.2 page 2; SM4 page 3; SM3 and V.D.1 the rehearsal; SM5 the planner seen 142 with note and revision; SA9 the private steps-only boxes, 146.
- Retrieval rows on 139 and 143 against `retrieves`, at grade 4 depth (shared goal, team timeline, partner tips, two paths, feedback, purpose for others), and the opening minutes 1 + 3 + 1 = 5.
- Seams: grade 4 units 8 and 12, the day 157 SA7 sample, unit 17's goal steps, grade 6 units 1, 2, 3 and 6, and the health log and ELA research lines.
- The skill arc: modeled 139 and 143, pairs 140, 141, 144 and 145, card withdrawn 142 and 146.
- Items: one ask each, look-fors and two samples, error letters one per misconception, unseen cases. Exit cases for each teaching day. The goal map.
- Minutes on 146, 147 and 148, marking (30 minutes), the short year (141 folded, repeated 142), and the once-weekly five-session form.
- Privacy (SA7 a character's, SA9 completion only, no record of own answers), growth as practice and help, the disclosure route, body tools beside desks, no product names, the family note in English and Spanish with left-out codes, sources with the logic model line.
- unitplan.py check: PASS on s14.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:14": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s14.md": "ae56411db15fb9fe"}} -->
