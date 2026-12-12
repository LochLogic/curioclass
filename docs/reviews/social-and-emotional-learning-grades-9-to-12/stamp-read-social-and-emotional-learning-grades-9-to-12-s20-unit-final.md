STATUS: FAIL
Line: unit social-and-emotional-learning-grades-9-to-12 20

Read cold: docs/courses/social-and-emotional-learning-grades-9-to-12/s20.md in full with its plan_facts output, against the frame's unit 20 row and every line naming the unit (models carried, the mid-year check sample, the ELA core link, the PE seam, the health units in the teacher notes, the AASL placement), the scope's unit 20 section, course-level checks and shorter path, days.csv days 203 to 213, the six g12 owner rows and their g11 assumes rows in data/progressions/sel.csv, SEL STANDARD (sections 2, 3, 5, 7), APPROACH, UNIT-PLAN, the SEL lens, DEFAULTS, health APPROACH ("If a student tells you something") and the casel-5 lines for SA3, SA8, SM1, SM2, SM3, SM5. Days, sections, kinds, codes, evidence points (SM3 and V.D.1 on 208; SM5, SA8 and V.D.2 on 211; SA3, SM2 and SM1 on 212), retrieval openings, short path and minutes all agreed with the layers above. Two FIRMs were found. First, the disclosure steps left out parts of health's steps: telling the student who the next adult is, and the home route's hotline and 988 by purpose. That matters in a stress unit. Second, four items' look-fors judged parts their prompts never ask for, against "each item asks for every part of each sub-skill it lists". Both were fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:25 | FIRM | safety, disclosure | The disclosure steps left out "tell the student who the next adult is", and the home route did not name the national child abuse hotline and the 988 crisis line by purpose or say a disclosure is never handled alone. Health APPROACH and STANDARD 5.4 require these (the home route is part of health's steps) | Added the next-adult step and "At home, use the national child abuse hotline for abuse concerns, the 988 crisis line for distress and emergency help for immediate danger; never handle a disclosure alone (health APPROACH, ...)" (fixed) |
| s20.md:53, 63, 65, 88 | FIRM | item asks / look-fors | Look-fors judged parts the prompt never asks. Item 1: cost (1a) and a retry of the hard diagram (1b, the only AASL.V.D.1 evidence). Item 2: cost. Item 3: cost (3a). Item 6: help source and trade-off. days.csv (212) and the frame say each item asks for every part of each sub-skill it lists | Item 1 now asks to "name what it costs" and to "plan how Ari tries the blank diagram again". Item 2 adds "what the new plan costs". Item 3 adds "with what it costs". Item 6 adds "with a place to ask for help and what it costs" (fixed) |
| s20.md:159 | SOFT | sensitivity list | Places used so far names only Ghana and Japan, but band units 9 and 16 (and s19) list Ireland, Australia and Finland as well. The unit adds no custom | "Previous places include Ghana, Japan, Ireland, Australia and Finland." |
| s20.md:63 | SOFT | item | The item 2 stem gives the fix (the office takes rent on the 5th at noon) | Leave out the accepted time and give the office hours instead |
| s20.md:20 | SOFT | content | The coping plan model does not name the plain-words help list from days.csv 206 (campus or workplace office, community service, doctor, family or friends) | Add the list to the 206 model line |
| s20.md:41, 53, 65 | SOFT | cases | The names Jo, Ari and Sam are reused from unit 19's cases for different people | Rename in the new cases |
| s20.md:130 | SOFT | teacher load | About 150 minutes of marking after class plus written turns, for a teacher with no prep time | Mark the 208 and 211 items by step on the sheet only |
| s20.md:97-107 | SOFT | goal map | The goal map leaves out the Application days 208 and 211 (unitplan.py accepts it), while s19 lists its Applications | Add rows for 208 and 211 pointing to items 1 to 4 |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (section plans, days and items not opened)

Checked:
- Header kinds (U 3, F 3, A 3, C 1, R 1) and sections 20.1 (203 to 205), 20.2 (206 to 208) and 20.3 (209 to 213). The day list matches days.csv (unitplan.py).
- Evidence points per day match days.csv and the scope. Item owners are the teaching sections. SM2 at 208 is private and unscored and is assessed on 212.
- Retrieval only: 203, 206 and 209 each cover two g11 unit 14 rows at grade 11 depth in 5 minutes (1 + 2 + 2). The leave-out bridge is described. No Given: check.
- Skill arc: modeled on each Understanding, pairs on each Fluency, cards withdrawn on 205, 208 and 211 and kept off the Check. The partly wrong supervisor candidate is on 205.
- Minutes: ordinary days 5/28/5/2. 208: 5+15+6+12+2. 211: 5+2+31+2, with 11 pairs in 22 minutes. 212: 5+20+10+5, with 4 pairs in 8 minutes, so 15 pairs = 30 students. 213: 5+24+6+5. Short path Application 40 and Check-Respond 5/15/13/7, matching the scope.
- Item arithmetic: Shift Swap dates, Packing Log (4 to 1 = three fewer) and the Missed Module log are consistent with their meets answers.
- Safety: invented cases, card plays the sharp correction, plain body skills, no clinical words. The health units (7 and 21; 12; 19 and 20) are named. The PE seam (unit 21 opens with the response plan) is named.
- APPROACH fields: before you teach, cards and steps, withdrawn days, core link ela:e12-routine-writing, cue "What fits here?", family note in English and Spanish with leave-out ids including the AASL ids and the 18+ line, tools none, supplies (sample month, folders), fidelity checklist, sources with from-memory and C16.
- unitplan.py check: PASS on s20.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s20.md line 25: the disclosure steps now include telling the student who the next adult is, plus the home route by purpose (hotline, 988, emergency help, never alone), cited to health APPROACH.
2. s20.md lines 53, 63, 65 and 88: items 1, 2, 3 and 6 now ask for every part their look-fors judge (cost; the retry of the hard diagram; the help source).
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:20": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s20.md": "e6a62e0495cf3a2d"}} -->
