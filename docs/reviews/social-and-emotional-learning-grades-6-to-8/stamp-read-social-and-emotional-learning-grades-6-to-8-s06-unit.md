STATUS: FAIL
Line: unit social-and-emotional-learning-grades-6-to-8 6

Unit 6, Our class proposal, was read with its generated facts, course frame and scope, day ledger, the eight grade 6 progression rows and their grade 5 and 7 handoffs, the named standards and the SEL planning guidance. As found, s06.md was a starter: its day list was accurate, but its teaching, assessment and safety fields were placeholders. The unit now passes its mechanical check. One scheduling contradiction between the scope and the other parent records still prevents a passing contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:70 | FIRM | Safety and disclosure | The copied day notes mention health and the paper chat, but the teacher has no directions for a disclosure, a private rehearsal or running the proposal safely. | Give school and home reporting steps, assign only helper roles, allow private or written turns, and specify an in-school audience, teacher supervision and permission for displays. |
| s06.md:7 | FIRM | Skill progression | The title repeats “Unit 6.” The section names, instruction, handoffs and model withdrawal are missing, leaving no path from the eight skills to individual use. | Restore the scope title and section names. Model on 54/57/60, rehearse on 55/58/61 and withdraw on 56/59/62. Name the grade and course handoffs. |
| s06.md:36 | FIRM | Retrieval | All nine prompts and responses to a miss are placeholders. A teacher cannot retrieve the assigned steps or deliver both leave-out bridges inside the opening. | Supply the nine cases and responses to misses, with the two conditional bridges inside day 54's first ten minutes. |
| s06.md:48 | FIRM | Assessment and key | The plan stops at the absence of an in-unit Check row. It supplies no year-end items, individual Application evidence, watched task, keys or teaching-day exits. | Put SM6/SM7 on 56 and RS7/RS3 on 59. Split the RS9 rehearsal across 62/63. Supply six written items on 63, their owners, look-fors and two samples, plus a goal map and nine fresh exits. |
| s06.md:58 | FIRM | Response and timing | The empty register and marking directions leave no way to organize 30 students' turns or reteach the missed step on day 64. | Key the errors, budget the turns and writing, separate teacher marking from instruction, and use the check sheet for up to four response groups before discarding it. |
| s06.md:78 | FIRM | Source | Day 57 requires one invented teammate's habit to draw on a cited education or cultural source. None is supplied. | Ground Ren's quiet writing in the silent written exchange described on the Chalk Talk source page. Attribute the practice to this character only. |
| s06.md:74 | FIRM | Family note | Neither language has the required summer activity or leave-out notice. | Supply both versions, the goal-card words, a summer goal and first step, and all eight omitted sub-skill IDs. |
| scope-and-sequence.md:72 | FIRM | Course timing | “After health units 7 and 8” puts Unit 6 after Health Unit 8 has ended. Unit 6 begins in week 27, Health Unit 8 runs through week 28, and the frame and day 54 explicitly say they overlap. | Change the scope's order line to “After health unit 7 (weeks 22 to 24). Health unit 8 (weeks 25 to 28) runs alongside the opening goal work.” |

Counts: 8 FIRM, 0 SOFT.

For the layer above: In scope-and-sequence.md:72, replace the order line with “After health unit 7 (weeks 22 to 24). Health unit 8 (weeks 25 to 28) runs alongside the opening goal work.” The unit uses the frame and day 54 timing. No unit-plan edit can also put its week 27 opening after week 28.

For the layers below: none.

Checked:

- Compared the nine day-list rows word for word with days.csv and verified 6.1, 6.2 and 6.3, kinds, codes, skills, retrievals, three Application evidence points and the separate course Check and Respond.
- Traced eight grade 5 to 6 to 7 handoffs, the annual card wording, core and health links, library teamwork placement, the Friday cue, disclosure, paper-only cases and both family-note versions. No band DEFAULTS.md is present.
- Solved the fresh page and exit tasks against the keys. Four unit items and two prior-unit samples fit the full-path page. Ten of 15 pairs get one-minute slots on 62 and five on 63. Sixteen minutes of written work plus one minute away for a turn fits the 20-minute work block. These are planning estimates.
- Read the full Chalk Talk web page and its reuse terms for the one source-dependent work habit. The classroom scene is original. https://pz.harvard.edu/resources/chalk-talk
- The initial unitplan.py check named s06.md for writer placeholders, the missing Spanish note and the missing goal map. The last run printed PASS for s06.md and no line for a Unit 6 section file.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2, 5 and 8 give the reporting, role, access and project safeguards.
2. The header and fields 2 and 3 restore the title, section sequence, grade-depth steps, handoffs and unaided days.
3. Field 4 supplies every assigned retrieval and fits the optional bridges into day 54.
4. Field 5 supplies the Application evidence, the year-end page, rehearsal, samples, accommodations and nine-day goal map.
5. Fields 5 to 7 allocate project, rehearsal, writing, marking and response time on the full and shorter paths and key the response groups.
6. Fields 2 and 10 give the sourced day 57 scene, attribution and sensitivity check.
7. Field 9 supplies the bilingual family note and leave-out information.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The scope timing in finding 8 needs a change in the layer above.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:6": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s06.md": "dcdebcc2f295bb7b"}} -->
