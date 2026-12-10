STATUS: FAIL
Line: unit physical-education-grades-k-to-2 16

Read cold: docs/courses/physical-education-grades-k-to-2/s16.md in full with plan_facts.py, against the frame (unit 16 row, grade 2 outcomes, assessment, readiness, shorter path, seams, models carried), the scope and sequence (unit 16 section, assessment pattern with day 178's second task, shared cards, course-level checks, shorter path), days.csv days 171 to 180 (and 112, 201, 202, 226, 227, 234 for the named handoffs and returns), progression rows g2-overhand-throw and g2-goals with one hop (g1-send-receive, g1-do-well), the PE APPROACH, lens, UNIT-PLAN fields and the SHAPE codes named. As found, the unit agreed with the layers above on span, kinds (U2 F5 A1 C1 R1), codes, retrieval days (171, 173), baseline, check, respond, short path (172, 174, 177; 177 folded first), cue and goal card withdrawal, and conduct (S3.2.7). One FIRM: the plan had no throw to a partner. Its "partner send" was a throw to a floor patch while the partner watched from behind the line. The frame's settings ("to a wall, a partner and a target"), the progression row and days.csv day 178 ("recording a throw to a partner as a second in-place task (S1.2.9)") all name a throw to a partner. That left S1.2.9's two tasks as two target throws. It is fixed in the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:36, 54, 89 | FIRM | contradicts layer above | The "partner send" was a throw to a landing patch with the partner watching behind the line. No throw goes to a partner, but the frame (unit 16 settings), the g2-overhand-throw row and days.csv days 174 and 178 name one, and day 178's carried second S1.2.9 task is "a throw to a partner". | The receiving partner stands on the partner patch at the target end, in the same throwing direction, facing the thrower with ready hands, and catches or lets the soft ball drop. Aim at the hands, never the face. Misses are fetched on the signal. Changed in section 5 (line 36), goal map day 174 (line 54) and safety (line 89). |
| s16.md:77 | SOFT | time | Day 179 turns are 30 seconds each for a goal statement, three throws marked on three cues, and the check. Six groups of 3 minutes make 18 minutes, which fits, but each turn is tight. | Have the child state the goal while the previous thrower finishes, or mark cues on a pre-printed tick strip. |
| s16.md:77 | SOFT | layer match | Waiting groups do "brisk in-place steps behind the line". days.csv day 179 says the others work at review stations. | Name a short review station behind the line (for example empty-hand throwing rehearsal). |
| s16.md:109 | SOFT | APPROACH field | The teacher page's counselor is not named (APPROACH, Sensitive ground, Emotions). Only the disclosure steps and changing arrangements are named. | Add "and names the school counselor". |
| s16.md:13 | SOFT | wording | "Which foot steps when you switch throwing hands?" is an odd lead question for days 172 and 174. | Ask "Which foot steps when you throw?" |
| s16.md:3 | SOFT | header | The header gives no school days (342 to 360). | Add them. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: any section plan text for days 174 and 178 that describes the partner send as a throw to a floor patch with the partner watching from behind the line should change to a throw to a receiving partner (not opened).

Checked:
- Header, span, weeks and kinds against days.csv. The day list matches word for word (unitplan.py).
- Codes per day, retrieves (171 g1-send-receive, 173 g1-do-well), and handoff and return days (112, 160, 201 and 202, 226 and 227, 234).
- End test against the frame and days.csv day 179: three throws marked per cue, the say-the-goal-and-show-the-check prompt, conduct S3.2.7 from practice, and day 178's carried second task. Each item has look-fors and meets and miss samples. Nothing is scored on day 171.
- Skill arc: a cued demonstration, first tries watched in six groups, one cue per round, wall to partner to target to new distances, cue card withdrawn before day 178.
- Minutes: day 179 at 2+5+18+3+1+1 = 30 (6 groups x (5 x 30 s + 30 s) = 18 minutes). Day 178's watch is 30 turns x 15 s = 7.5 minutes plus resets, within 10. Day 180 sums to 30.
- APPROACH fields: standards in our own words, cues, settings, outcome checks, marking, space with sock and small-room versions, wet weather and heat, injury and nurse guidance, movement words and frame, English and Spanish family note, sources.
- Throwing cues and safety (one direction, fetch on signal, soft objects, no human targets) are right. No web fetch used.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s16.md section 5 (line 36): the day 178 send now goes to a receiving partner on the partner patch who catches or stops the soft ball and becomes the next thrower. Misses are fetched on the signal.
2. s16.md goal map day 174 (line 54): "Make one throw to a partner standing on a new patch and show the cue the partner watched."
3. s16.md section 8 safety (line 89): the receiving partner stands at the target end in the same throwing direction with ready hands. Aim at the hands, never the face. Misses are fetched on the signal, and roles are traded behind the line.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:16": {"docs/courses/physical-education-grades-k-to-2/s16.md": "5bbe756309c09354"}} -->
