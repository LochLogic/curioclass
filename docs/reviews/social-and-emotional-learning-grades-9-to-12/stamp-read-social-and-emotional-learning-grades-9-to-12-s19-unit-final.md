STATUS: FAIL
Line: unit social-and-emotional-learning-grades-9-to-12 19

Read cold: docs/courses/social-and-emotional-learning-grades-9-to-12/s19.md in full with its plan_facts output, against the frame's unit 19 row and every line naming the unit (seams, models carried, course-level checks, ELA core link, CS lean), the scope's unit 19 section, How to read this, course-level checks and shorter path, days.csv days 193 to 202, the five g12 owner rows and their g11 assumes rows in data/progressions/sel.csv, SEL STANDARD (sections 2, 3, 5, 7), APPROACH, UNIT-PLAN, the SEL lens, DEFAULTS and the casel-5 lines for SA1, SA2, SA5, SA7, SA9. The plan matched the layers above on days, sections, kinds, codes, evidence points (SA5 on 196, SA9 on 200, SA1, SA2, SA7 on 201), retrieval openings, carry-out, family note, leave-out ids and disclosure steps, and every minute budget adds to 40. One FIRM was found: item 2 (SA9) was set on an invented graduate only, while days.csv day 200, the progression row and the frame have each student privately complete their own next-step plan (make-up allowed), and the unit's carry-out (the student's own next-step date) rests on that plan. Fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s19.md:103 | FIRM | contradicts days.csv / progression; self-contradiction | Item 2 had students "Complete a fresh private plan for an invented graduate". But days.csv 200 says "each student privately completes the next-step plan", g12-sa-what-interests-me says "privately the student plans a next step", and the carry-out (field 9, day 202) needs the student's own next-step date | Replaced with "Complete your private next-step plan, or one for an invented graduate if you prefer." (fixed) |
| s19.md:151 | SOFT | exit | The day 193 exit (Coat Check) samples only the SA2 match of a three-skill goal, and "identical covers, different numbered tags" points straight to the key | Add a one-line loop or sketch prompt, or make the deciding clue less obvious |
| s19.md:175-183 | SOFT | register | Some "met on day" days come after exits that already use the letter: D (exit 193, met 194), I (exit 195, met 197), F (exit 197, met 199) | Change each "met on day" to the first day its wrong example is shown |
| s19.md:145 | SOFT | short year | The fold-in gives the changed case 5 minutes (a 10-minute opening that includes 5 calm). The scope moves the changed case into the Application's first 10 minutes | Give the changed case 10 minutes after the calm start and take the 5 from Piano Bench or the workshop |
| s19.md:133 | SOFT | item | The item 5 stem already says the shift lead can arrange a make-up session, so the fallback is handed over | Name only "other staff" in the stem |
| s19.md:187 | SOFT | teacher load | About 165 minutes of marking after class (15 + 60 + 90) is heavy for a teacher with no prep time | Mark the Application papers by step only, without written feedback, on the class sheet |
| s19.md:33 | SOFT | wording | "Tell the student who comes next" is vaguer than health's "tell the student who the next adult is" | Use health's words |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (section plans, days and items not opened)

Checked:
- Header kinds (U 2, F 4, A 2, C 1, R 1), sections 19.1 (193 to 196) and 19.2 (197 to 202), and the day list word for word against days.csv. unitplan.py checks the day list.
- Codes and evidence points per day; items 1 to 5 owned by the section that teaches them; nothing scored on a first-teaching day; practice on 196 and 200 gets feedback only.
- Retrieval only: the 193 and 197 openings cover all five g11 rows at grade 11 depth in 5 minutes. No Given: check, matching the frame and scope. The leave-out bridge is described.
- Skill arc: modeled 193 and 197, pairs 194, 195, 198 and 199, cards withdrawn before 196 and 200, and kept off the Check.
- Items: each is new to the unit, has look-fors and a meets and a miss sample, and uses a character's feelings only. SA9 is checked by ticks only and never collected.
- Minutes: 193 to 199 (40), 196 (40), 200 (40, with 10 pairs at 120 s), 201 (40, with 5 pairs in 600 s, so 15 pairs = 30 students), 202 (40), short path meetings 1 to 6 and the fold-in (40 each, matching the scope's 5/15/13/7).
- Safety: invented cases, no family or culture asked by name, home language welcome only on characters, no role casting, no clinical words. The disclosure steps match health APPROACH (reporting route, counselor, hotline and 988 at home).
- APPROACH fields: before you teach, skill names and steps, carried and withdrawn days, core link (ela:e12-narrative), cue, family note in English and Spanish with leave-out ids and the 18+ line, tools none, fidelity on paper, sources with from-memory and C16, places used so far.
- unitplan.py check: PASS on s19.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s19.md line 103 (item 2): the private plan is now the student's own next-step plan, with an invented graduate as an option, matching days.csv 200, g12-sa-what-interests-me and the carry-out.
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:19": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s19.md": "4a7de18cebf20c3c"}} -->
