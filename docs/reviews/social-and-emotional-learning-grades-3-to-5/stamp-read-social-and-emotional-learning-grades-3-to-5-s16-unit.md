STATUS: PASS
Line: unit social-and-emotional-learning-grades-3-to-5 16

The cold read found an unfinished unit plan. All 11 day-list rows matched the ledger, but a teacher had no usable retrieval prompts, assessment or response plan. Five assessment rows assigned the skill to the wrong section. The findings below cite the plan as found. All eight were fixed in s16.md. The contributor read passes on the revised text.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:85 | FIRM | Safety | “Health's steps” in the copied day note gives the teacher no reporting route. The sensitivity field leaves the moving, exclusion and pressure scenes without guidance for using them. | Give the school and home disclosure routes, private alternatives and safe roles. Reserve the exclusion demand for the teacher and both pressure lines for a card. Name the scenes to examine. |
| s16.md:11 | FIRM | Skill ladder | The heading, three sections and teaching fields are placeholders. No worked scene shows how the eight skills move from modeling to independent use. | Name the unit and sections from the frame, write the invented hook, specify the card words and limits, and place modeling, partner turns and withdrawal on each section's three days. List the print materials and their sources. |
| s16.md:36 | FIRM | Retrieval and handoffs | None of the eight grade 4 prerequisites has a prompt or a response to a miss. The grade 5 return and grade 6 handoffs are blank. | Put three prior-form prompts on 159, three on 162 and two on 165. Give a key and a specific modeling move for each. Identify the prior units, leave-out bridge, cross-subject seams and day 180 return. |
| s16.md:47 | FIRM | Assessment | All eight items are placeholders. The check could produce no evidence for its codes. | Supply four numbered page items, the two-push refusal rehearsal, and the care, talk and help evidence from 161, 164 and 167. Give a prompt, observable look-fors, meeting and missing examples, and an access route. |
| s16.md:50 | FIRM | Section ownership | The check is hosted by 16.1, but five rows also assign that section skills taught by 16.2 or 16.3. | Assign Relationship Skills.1, .5 and .2 to 16.2, and .8 and .6 to 16.3. Keep day 168 as the check for all eight codes. |
| s16.md:58 | FIRM | Daily evidence | All nine goal-map exits are absent, leaving no way to check a teaching day's goal independently. | Map 159 to 167 to a fresh, single-turn task with a practice shape, look-fors and sample responses. Use the named Application rehearsals on 161, 164 and 167. |
| s16.md:72 | FIRM | Timing and response | The error register and marking plan are empty. A teacher cannot allocate observations across 15 pairs or group students by a missed step. | Connect eight errors to repair moves. Budget both students' turns, the concurrent page, after-class marking, written feedback, retries and the day 169 response. |
| s16.md:80 | FIRM | Family and leave-out | Day 169 promises a keep-in-touch activity. The note in both languages and the required notice about omitted skills are missing. | Give the shared talk-turn words and the activity in English and Spanish, with all eight leave-out IDs. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: In frame.md:208, change “the grade 4 rows (units 7, 10 and 11)” to “the grade 4 rows (units 7, 9, 10 and 11).” The frame seam at line 92 places g4-soc-their-view in unit 9, and day 159 already retrieves it. The unit can follow the existing row and seam.

For the layers below: none.

Checked:

- Read s16.md in full with plan_facts.py, the frame and scope provisions, the unit's days.csv rows, eight matching standard lines and eight progression rows with their grade 4 and grade 6 neighbors. Read the SEL standard, approach, lens, unit-plan fields and read-severity rules. The course has no DEFAULTS.md.
- Compared all six displayed cells of all 11 day rows word for word. Checked the dates, three sections, kinds, skills, retrievals, assessment day and day 180 samples. Verified all eight evidence owners against the teaching rows.
- Checked invented roles, school and home disclosure routes, language and body-tool access, step-only evidence, bilingual family practice, sources and disposal. The hook and assessment cases are original fiction.
- For 30 students, seven pairs at two minutes use 14 minutes on 167. Eight pairs take 16 minutes on 168, within a 20-minute block. Even a pair called during that block has 18 minutes for the 15-minute page. Marking and day 169 reteaching have separate budgets.
- The initial unitplan.py check flagged unfinished fields, the missing Spanish note and the missing goal map. Final unit line: `PASS docs/courses/social-and-emotional-learning-grades-3-to-5/s16.md`. No u16 section-file lines were reported.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Added safe roles and disclosure routes at s16.md:21 and the sensitivity scope at s16.md:139.
2. Restored the title, section names and teaching arc at s16.md:1 and s16.md:11, with supplies and sources in fields 8 and 10.
3. Restored handoffs at s16.md:25 and eight prior-grade retrievals at s16.md:35.
4. Wrote the four page items, three earlier observations and final refusal rehearsal at s16.md:50.
5. Corrected the five section owners in the assessment table at s16.md:52.
6. Added nine goal-matched exits, prompts and scoring examples beginning at s16.md:65.
7. Added the error register at s16.md:94 and the observation, marking and response budgets at s16.md:111.
8. Wrote the bilingual family activity and leave-out notice beginning at s16.md:125.

unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:16": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s16.md": "2062ac23133dd0ae"}} -->
