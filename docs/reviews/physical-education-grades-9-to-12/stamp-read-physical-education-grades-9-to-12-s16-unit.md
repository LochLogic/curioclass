STATUS: PASS
Line: unit physical-education-grades-9-to-12 16

I read the full Unit 16 plan with its rendered facts against the frame, scope and sequence, day records, progression, named indicators and PE requirements. As found it failed. The starter had 27 writer placeholders and no usable assessment or practice sequence. The day list itself matched. Locations below refer to the original file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:79,87-89 | FIRM | Safety and access | The day list names resistance equipment but leaves supervision, surfaces, weather, injury roles and privacy controls unspecified. | Supply the field 8 controls, accessible equivalents, no-gear path and safety and sensitivity sources in fields 10 and U9. |
| s16.md:11-18,45-48 | FIRM | Skill progression and ownership | No first watch, cue guide or withdrawal precedes the check. The starter assigns indicator ownership to the elective. | Teach and watch a return to the starting spot on 201, carry through 212, remove on 213 and repeat on 214 or 215. Give owner units 6, 8 and 1. |
| s16.md:22-36 | FIRM | Handoff and retrieval | Neither prior plan can be retrieved from a placeholder. No repair or onward use is given. | Put both prompts and repairs on 202, distinguish the late-entry exception and trace the program through the year-end check and grade 12. |
| s16.md:40-59 | FIRM | Assessment | Seven empty rows give no task, scoring evidence, samples or timed swap. | Use the revised program and summary, a watched session and one practice conduct record. Rotate three groups each day, reverse on 215 and give look-fors and paired samples. |
| s16.md:61,89-91 | FIRM | Teaching and evidence | Section 16.1 is the only section. No merged teaching sequence, exit evidence, goal map or written feedback procedure supports the scored work. | Supply U3 to U11, map 201 to 213, return written feedback before 203 and 212 and keep the short-path practice. |
| s16.md:67-75 | FIRM | Response | No mark can be routed to a repair on 216. | Map errors A through H to private cue groups and new practice, separate marking from the single response day and pass the remaining cue to 217. |
| s16.md:7,83 | FIRM | Required plan fields | The starter leaves the section-length decision and required bilingual family note unfilled. The checker rejects both placeholders and missing Spanish. | Retain 16.1, give a possible break after 207 for the lead and supply both family summaries with the adult-student rule. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Read the PE standard, lens, approach, unit fields, course defaults and supplied read rules. Checked g11-plan-for-self with its grade 10 source and three grade 12 handoffs, the other retrieval row and the four named SHAPE paraphrases.
- Compared all six printed columns of all 16 rows exactly with days.csv. Checked 16.1, kinds, skill, assessed days, retrieval, shorter paths, SEL goal steps and course checks. The day 215 goal and scope make the swap clear despite the repeated note.
- The facts renderer still infers ownership from unmarked days. The plan explicitly applies the progression and frame instead. No change to higher-layer data is needed.
- Checked transfer, individual cue evidence, teacher examples, accommodations, product feedback and privacy. Safety sources for later specialist review are identified, not claimed as opened.
- Baseline is 6 x 3 = 18 minutes inside 23 active focus minutes. Each check uses 4 + 6 + 15 + 14 + 3 + 3 = 45 minutes. Three groups of five per day give 30 watches across both days. Five times 40 seconds leaves 100 seconds per group. A parallel five-minute writing turn leaves 10 + 14 active minutes for writers.
- Initial unitplan.py check reported TODO(writer) at rendered lines 11, 30 to 33 and 22 more, Spanish missing at 126, FAIL s16.md (7) and FAIL exit-kind for the missing goal map. Final output was PASS docs/courses/physical-education-grades-9-to-12/s16.md. No u16 section lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Fields 8, 10 and U9 give operating limits, sources, privacy and adaptations.
2. Fields 2 and 5 identify indicator owners, matching baseline and check cues and withdrawal.
3. Fields 3 and 4 place handoffs, both retrieval prompts and repair.
4. Field 5 supplies the two-day assessment, rubrics, samples and timing.
5. Field 5 and U3 to U11 supply the goal map, practice, feedback, exits and shortened schedules.
6. Fields 6 and 7 connect marks to repairs on 216.
7. The header and field 9 resolve the section placeholder and bilingual note.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:16": {"docs/courses/physical-education-grades-9-to-12/s16.md": "fbc70b126a6c43e7"}} -->
