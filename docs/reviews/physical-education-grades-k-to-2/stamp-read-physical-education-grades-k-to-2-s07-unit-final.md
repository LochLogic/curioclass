STATUS: FAIL
Line: unit physical-education-grades-k-to-2 7

Read docs/courses/physical-education-grades-k-to-2/s07.md in full with its plan_facts output, against the frame's unit 7 row and every line naming it, the scope's unit 7 section, course-level checks, shorter path and safety rules, days.csv days 71 to 80 (and days 60 to 70, 136, 137, 154, 219, 220 to confirm cross-references), progression rows k-express-feel, k-jump-land, k-share-space, k-class-chances, g1-together-favorites, the PE APPROACH, lens, STANDARD headings, UNIT-PLAN fields and the four SHAPE codes. The plan agrees with the layers above on day span, kinds, codes, retrieval days, the check, the respond day, the 64-session and 10-days-short folds and the handoff to g1-together-favorites; the day list matches days.csv word for word. One FIRM was found: item 3 told the teacher to "score" the landing on day 71, which days.csv and the scope hold as an unscored baseline. Fixed. Note: plan_facts' generated tilde-code lines say "begun here; owned later" for ~S1.2.2 and ~S3.2.3, which are review codes owned in unit 1 (a script wording issue, not the plan's).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:43 | FIRM | contradicts layer above | "On days 71 and 79, score the landing" makes the day 71 baseline scored; days.csv day 71 and the scope ("nothing on day 1 is scored") say unscored. | Replace with "Mark the landing on the child's own spot on day 79 against the unscored day 71 baseline." (done) |
| s07.md:88 | SOFT | safety | Review stations reuse units 3 and 5 (roll and catch, striking), which used balloons; the scope's cloth-cover and latex-check rule is not restated. | Add: "Any balloon at a review station is in a cloth cover, after a latex allergy check." |
| s07.md:98 | SOFT | wording | "un paseo de animales" reads as taking animals for a walk. | "inventen juntos una forma de caminar como un animal". |
| s07.md:82 | SOFT | time | 20-minute day 79: 24 seconds a child for a jump and two open replies, with 30 seconds spare for 30 children. Tight. | Move the 30 spare seconds into the group visits, or name day 80's opening for any missed replies. |
| s07.md:92 | SOFT | sensitivity | "the school's disclosure procedure" where APPROACH says PE uses health's steps word for word. | "health's 'If a student tells you something' steps, as carried on the teacher page". |
| s07.md:8 | SOFT | activity | Day 71: other groups march in place through six group watches. | Send waiting groups to a familiar review station instead. |
| s07.md:10 | SOFT | layer match | days.csv says a slow and a fast song (music track or drum); field 10 "Use a live beat" drops the track option. | "Use a live beat or a music track." |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: plan_facts.py tilde-code text ("begun here; the full expectation is owned and assessed later") is wrong for review codes ~SHAPE.S1.2.2 and ~SHAPE.S3.2.3 (tooling, not a layer).

Checked:
- Day span 71 to 80, section 7.1, kinds (U2 F5 A1 C1 R1), codes per day, assess day 79, respond day 80 against days.csv.
- Day list word for word against days.csv (script compare).
- Retrieval days 71, 73, 76 match the retrieves column; no readiness check is owed (scope).
- Check: skill task, two knowledge prompts and conduct from practice match the frame; each item has look-fors and Meets and Partly samples; taught before assessed; cue card withdrawn day 75.
- Time: day 79 3+3+18+3+3 = 30 (five children x 30 s + 30 s change = 3 min a group); 20-minute version 1+2+13.5+0.5+2+1 = 20; day 80 5+18+4+3 = 30.
- Shorter path folds (72, 74, 76 into 77; 74 alone into 76) match the scope rule.
- Safety: space, surface, heat, wet days, room with nothing, medical needs, partner spacing, body talk, emotions and counselor.
- APPROACH unit fields 2, 5, 7, 8, 9, 10 present; cross-references to days 67 to 70, 136, 137, 154, 219, 220 confirmed.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:43, item 3: "score" on days 71 and 79 replaced by a day 79 mark against the unscored day 71 baseline.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "4695ba5410623d9a"}} -->
