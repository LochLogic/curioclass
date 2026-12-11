STATUS: FAIL
Line: unit health-grades-6-to-8 19

Read docs/courses/health-grades-6-to-8/s19.md in full with its plan_facts output. I checked it against the frame's unit 19 row and the sensitive-unit, safe-messaging and family-note bullets, the scope's unit 19 section and its leave-out lines, days.csv days 86, 89, 90 and 138 to 139, the progression rows g7-meh-self-harm-help, g6-meh-stress-coping and g8-meh-suicide-help, STANDARD.md section 5, APPROACH.md and UNIT-PLAN.md. The plan agrees with the layers above on these points: days, kinds, codes, the retrieval, the handoffs, its exclusion from course checks, the help card with 988 named by purpose, the adult plan, the counselor on call, written scripts only and no method detail. It runs in the minutes. One FIRM was found: the first-page leave-out note did not say who is affected by leaving the unit out, which STANDARD.md section 5 rule 5 requires. It is fixed. Result after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s19.md:8 | FIRM | sensitivity control (layer above) | The leave-out note gives what the unit covers, the outcomes, what the course still meets and who decides (field 9), but not who is affected by leaving it out (STANDARD.md 5 rule 5, frame "Sensitive units") | After "removes practice with that situation", add ", which matters most for students whose friend may one day tell them about self-harm" (done) |
| s19.md:51, :55 | SOFT | item shape | Items 1 and 5 each have two asks (the cue words plus an adult; the message plus the backup) | Split each item or score the two parts as separate look-fors |
| s19.md:47, :53 | SOFT | item gives away | The community center case says the cousin "wants to talk to a crisis counselor about how to support Tavi", so half of item 3's answer is in the stem | Make it "Tavi's older cousin is worried and does not know how to help Tavi" |
| s19.md:83 | SOFT | time | Day 89 gives 6 minutes to the three facts, the four-step model and six words taught in depth. That is tight, though possible because the facts are short | Move 2 minutes from setup to the model, or teach the words through the hook |
| s19.md:87-89 | SOFT | response | "Return a private prompt for gaps first seen on the assessment" has no class time: day 91 opens unit 20 | Name when it happens (for example, the opening of day 91 or a private note) |
| s19.md:117 | SOFT | source | The SAMHSA 988 fact sheet refused an automated read on 2026-12-11. A search confirms the file exists, but the year 2025 is unconfirmed | Mark it "browser check" until opened |
| s19.md:115-119 | SOFT | sources named by frame | The frame names "a national suicide prevention resource center's safe-messaging guidance for schools" for the planner to name with page and date before the expert read. The plan uses the Action Alliance framework (undated Safety page) instead | Add the exact page and date of the frame's named guidance before the expert read |
| s19.md:116 | SOFT | source date | The NHS Manchester page is undated (Mind, 2025, carries the same fact) | Keep Mind as the dated source for the secrecy fact |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (section 19.1 not opened)

Checked:
- Header: days 89 to 90, band school days 297 and 300, grade 7 school days 137 and 140, week 28. These match days.csv and the scope.
- The day list against days.csv, word for word (unitplan.py PASS). Kinds, goals, codes (~NHES.S3.8.1, ~NHES.S4.8.3), assess end on day 90, and HBOs MEH.HBO6 and V.HBO10.
- Retrieval only: g6-meh-stress-coping on day 89, used the year before, matching days.csv `retrieves`. No readiness check is placed, and the frame places none.
- Seams: unit 11 and grade 6 unit 2 help steps, and the hand-on to unit 29 (days 138 and 139, with the bridge from unit 11 help steps matching day 138's note). Course checks exclude the unit, and the leave-out extends unit 11.
- Sensitive controls: the leave-out note on the first page (fixed), the help card with 988 by purpose and the counselor, the adult plan, the counselor on call, the family note on day 86 (10 school days ahead) in English and Spanish with an opt-out, the 18-or-older route, the unit 21 note on day 90, the disclosure steps, the national child abuse hotline (number confirmed against its 2026 disclosure guide), no method detail, written scripts only, and no prompts about students' own feelings.
- Skill arc: help steps modeled with a frame for each step, pair practice with the card, the card withdrawn before the day 89 exit, and the check taken without the card.
- Items: each of the three facts has a facts-in-use item (1, 2, 3), the valuing item is scored on the reason and not the choice, and every item has look-fors and a meets and a miss sample. The cases are new, and the errors are lettered one per mistake.
- Facts: the secrecy and tell-an-adult facts were checked against the Mind page (June 2025, review 2028). The 988 help for someone worried about another person is well established, but the fact sheet is listed as a SOFT.
- Time: day 89 is 5+10+5+6+10+6+3 = 45. Day 90 is 3+8+20+4+7+3 = 45. Twenty minutes for two short cases and six short written items is about 2.5 minutes an item plus reading, and it fits.
- APPROACH fields: the standards in our own words, the outcomes, the three objectives, one skill with its steps, the dated facts, six situations, six words, the home task, the sources.
- unitplan.py check: PASS on s19.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s19.md line 8: the leave-out note now names who is affected by leaving the unit out.
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-6-to-8:19": {"docs/courses/health-grades-6-to-8/s19.md": "55eefa6dc18f541e"}} -->
