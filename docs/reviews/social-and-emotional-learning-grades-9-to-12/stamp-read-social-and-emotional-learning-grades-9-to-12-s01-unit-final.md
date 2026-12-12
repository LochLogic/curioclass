STATUS: FAIL
Line: unit social-and-emotional-learning-grades-9-to-12 1

Read cold: docs/courses/social-and-emotional-learning-grades-9-to-12/s01.md in full with its facts from data (plan_facts.py), against the frame (Units row 1, Models carried, seams, Course-level checks, health, ELA and computer science seams, Leave-out, Safety, Disclosure), the scope (Unit 1 section, How to read this, Course-level checks), days.csv days 1 to 10 (and later retrieves of the unit's rows), the six g9 progression rows with their g8 assumes and g10 hands_on, SEL STANDARD (sections 2, 3, 5, 7), APPROACH, the lens, UNIT-PLAN.md and DEFAULTS.md. The plan agrees with the layers above: days 1 to 10 in sections 1.1 (1 to 4) and 1.2 (5 to 10), kinds 2/4/2/1/1, retrieval openings on days 1 and 5 on the six g8 rows with keys, the no-SEL bridge in day 1's first ten minutes (10 + 2 + 21 + 5 + 2 = 40), the shared card words quoted as STANDARD section 7 gives them, models withdrawn on the Application days 4 and 8, end evidence on day 8 (SO7, RS8, SA9) and the Check on day 9 (RS8, SM3, SM5), Respond on day 10, comes-back days that match days.csv (11, 30, 75, 91, 99, 107, 110, 124), private SA7 and SA9 pages, invented cases throughout, and the disclosure steps of health's approach. The day list matches days.csv word for word. One FIRM was found: items D (SM3) and E (SM5), taught in section 1.1, were marked as owned by section 1.2 (unit 2 and the math model own an item by its teaching section). It is fixed; the verdict after the fix is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:71-72 | FIRM | item owned by the wrong section | Items D (~CASEL.Self-Management.3) and E (~CASEL.Self-Management.5) are taught in section 1.1 (days 1 to 4) but their Owner cell read "1.2", so section 1.2's plan would own items on skills it never teaches | Owner cell of D and E set to "1.1, taken in 1.2's Check" (done) |
| s01.md:66 | SOFT | timing (tight) | Day 9 page: C, D and E in 20 minutes (6 + 9 + 5). The sample answers come to about 280 words. At about 15 words a minute of handwriting that is about 19 minutes, plus about 2 minutes to read the stems and logs, so about 21 minutes for 20. In note form (about 160 words) it fits, at about 13 minutes. Item E (7 look-fors in 5 minutes) is the tightest | Say that note-form answers meet the look-fors, or give E 7 minutes and C 5 |
| s01.md:106 | SOFT | marking time | "One minute per written sheet per student" after day 9 covers three items (C, D, E) with about 20 look-fors, which is about 20 seconds an item. This is probably too little | Allow 2 to 3 minutes a student after day 9 (60 to 90 minutes for 30) |
| s01.md:58 | SOFT | timing (tight) | Day 8 rehearsal gives 90 seconds a pair, so 45 seconds a student for the ask, the "I can't handle this one" turn and the fallback. Unlike unit 2, the plan sets no timed probe | Name a probe day (day 6 or 7) to set how many pairs day 9 takes |
| s01.md:58 | SOFT | unseen card reused | One recurring-worry card is used for 12 pairs in one room, so later pairs may overhear earlier turns | Rotate two or three equivalent cards |
| s01.md:129 | SOFT | family note wording | The leave-out line names progression ids (g9-sm-plan-and-tidy and others), which families cannot read | Add the plain skill names beside the ids |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no u01-*.md section plans exist yet). When written, u01-1 owns items D and E and u01-2 owns A, B, C and the rehearsal; section field 1 carries the disclosure steps on day 5.

Checked:
- Header, sections and days, kinds; day list against days.csv (scripted, word for word)
- Codes and skills per day, assessed days (8 end, 9 Check, 10 Respond), scope's check codes (RS8, SM3, SM5) and the mid-year check's samples (RS8, SM3)
- Field 4: Retrieval only on days 1 and 5, as days.csv retrieves; the bridge arithmetic; the leave-out rule
- Skill arc: modeled on days 1 and 5, pair rehearsal on 2, 3, 6 and 7, card withdrawn on Application days 4 and 8
- Items A to E, rehearsal and B: one ask each, new invented cases, look-fors and two samples, error letters match the register, nothing personal scored, SA9 page uncollected
- Time: days 4, 8, 9 and 10 sum to 40 and the rehearsal pair counts (12 + 3 = 15); the once-a-week path (5 + 15 + 13 + 7)
- Shared card words (goal plan page, six-step stop-think-choose, the four sizes) against STANDARD section 7
- Safety and sensitivity: invented cases, pressure on the card or the teacher, disclosure steps with the home route (the 1-800-422-4453 hotline and 988 numbers are right)
- APPROACH fields: before you teach, carry-out cue, family activity, fidelity checklist, self-check page, sources with the logic model line, from-memory marks
- unitplan.py check: PASS s01.md

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md lines 71 and 72: the Owner cell of items D and E changed from "1.2" to "1.1, taken in 1.2's Check".
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:1": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s01.md": "c08e8da97dad9061"}} -->
