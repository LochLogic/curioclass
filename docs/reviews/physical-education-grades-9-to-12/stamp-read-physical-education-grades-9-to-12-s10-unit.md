STATUS: PASS
Line: unit physical-education-grades-9-to-12 10

I read s10.md in full with plan_facts, the assigned PE guidance and defaults, frame, scope and sequence, day rows, four progression skills and their immediate handoffs, and the named indicator lines. As found, the unit failed. It was a starter with 30 writer placeholders. The schedule was intact but a teacher could neither teach nor assess the unit from it. I completed and rechecked the missing work in the single-section plan. Locations below refer to the original file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:87,95-97 | FIRM | Safety | The repeated route note leaves no operating procedure for separation, unsuitable footing, limited space or restricted movement. | Set route checks, boundaries, stop and signal, weather fallback, medical roles and access in field 8 and U5/U9. Name sources and pending safety and sensitivity reads in field 10. |
| s10.md:10-22 | FIRM | Skill sequence | No watched first try, alignment criterion, model withdrawal or transition from individual practice to group navigation. | Model on 121, record alignment in six rotations, change conditions through 130 and withdraw prompts on 131. Connect the grade 9 and mid-year handoffs to the later checks. |
| s10.md:30-42 | FIRM | Prerequisites | Day 120 has no actual items or keys for either older row. Neither retrieval has a prompt or repair. | Give two five-minute tasks, combine repairs in the moving opening of 121 and supply the 122 and 127 prompts and responses. |
| s10.md:51-66 | FIRM | Assessment | Eight empty cells leave all four indicators unassessed, including the conduct record and baseline comparison. | Use parallel forms on 132 and 133, with individual leads, reasoned route and food plans and one conduct mark from practice. Give keys, examples, look-fors and adaptations. |
| s10.md:68,91,99 | FIRM | Daily evidence | No goal map or merged section fields connect teaching to exits. The required day 131 card has no family note. | Add all eleven transfer rows, U3 through U11, the short-path conduct watch and the English and Spanish note for the card. |
| s10.md:74-83 | FIRM | Response | No error descriptions or repair tasks connect marks to day 134. | Map each error to a new task, separate marking from response and reserve the last ten minutes for unit 11. |
| s10.md:1 | SOFT | Title | The starter repeats the unit number without a topic. | Use the frame title Outdoors. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: In days.csv day 133 replace the first sentence of the note with “Groups 4 to 6 do the skill task, watched about five minutes a group, while groups 1 to 3 write the knowledge task.” Its goal and the scope already specify that swap. In day 120's note replace “last used in grades 8 and 7” with “owned in grades 8 and 7” because plan_facts lists grade 8 day 201 as the last use of g7-eat-move-well. Both placements still require day 120 readiness.
For the layers below: none

Checked:
- Matched all 14 rendered day-list rows word for word to the CSV. Section 10.1 has 5 Understanding, 3 Fluency, 3 Application, 2 Check and 1 Respond. Checked skills, codes, retrieval, assessment and course-level checks.
- Checked the shared map cue, individual growth, all four indicators, teacher samples, accommodations, health links, dry-land limits, weather, equipment and room alternatives. Consulted the three guidance sources linked in field 10. Local policies and pre-release specialist reads remain separate.
- Day 121 fits 5 minutes of repair plus 18 minutes of observation in 29 focus minutes, leaving 6 for modeling and transitions. On the short path 6 groups × 4 minutes fit the 29-minute focus on 131.
- Each check runs 4 + 6 + 16 + 15 + 2 + 2 = 45 minutes. The first 26 allow 23 active minutes. Three groups × 5 minutes run alongside two five-minute written items plus five minutes to read and review. Five leads × 50 seconds plus 50 seconds to rotate fit each group. Marking after class takes 35 minutes per check day. Day 134 uses 35 + 10 minutes.
- Initial unitplan.py check reported s10.md writer markers at rendered lines 32 to 35 and 38 plus 25 more, missing Spanish at 141 and missing goal map. No u10 section lines. Final output was PASS docs/courses/physical-education-grades-9-to-12/s10.md.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Added safety, supplies, source limits and accessible versions in fields 8 and 10 and U5/U9.
2. Built the watched skill sequence and handoffs in fields 2 and 3 and U6.
3. Completed both readiness rows and both retrieval tasks in field 4.
4. Filled the two check forms and shared teacher guides in field 5.
5. Added the goal map, daily evidence, merged section fields and bilingual family note.
6. Linked field 6 errors to field 7 marking and day 134 repairs.
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:10": {"docs/courses/physical-education-grades-9-to-12/s10.md": "aecedea1c5f8cd9b"}} -->
