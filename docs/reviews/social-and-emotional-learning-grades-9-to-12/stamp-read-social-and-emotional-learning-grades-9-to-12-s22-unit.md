STATUS: PASS
Line: unit social-and-emotional-learning-grades-9-to-12 22

I read s22.md in full with plan_facts.py, the frame, scope and sequence, the eleven days.csv rows, the eight grade 12 progression rows and their grade 11 prerequisites, the named standards and the shared SEL and unit guidance. As found, FAIL. The file was a starter with a correct day list but no runnable instruction or assessment. Locations below refer to that original file. The repaired plan passes this contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:17,106-108 | FIRM | Safety | The limits and preparation notes are blank. The day notes alone omit the ban on casting the excluded student, the home disclosure route and the distinction between ruling and implementation. | Restrict roles to mentors, supply private alternatives and both disclosure routes, credit the federal exhibit and distinguish legal protection from compliance. |
| s22.md:42-78 | FIRM | Evidence | Empty items cannot demonstrate any owned skill. All Check items are assigned to 22.3 although its teaching is SA6 and RS3. The Application tables also fail to distinguish practice from owner evidence. | Judge SO8 on 226, RD6 on 229 and SA6 and RS3 on 232. Give 22.1 the SO6 and RD7 Check items and 22.2 the SM7 and RS9 items. Run RS9 across 232 and 233. Supply new cases, requests, look-fors and both samples. |
| s22.md:1-23 | FIRM | Skill sequence | The title, named groups, supporting questions, models, withdrawal and handoffs are missing. There is no route to independent performance. | Restore the frame title and groups, model on 224, 227 and 230, rehearse in pairs next session, withdraw on 226, 229 and 232 and place the year-end return on 255. |
| s22.md:29-38 | FIRM | Retrieval | Only the first prerequisite in each group appears in the task table and there is no prompt or repair. | Use one five-minute scene per opening with three, three and two prompts respectively. Model missed steps inside rehearsal. |
| s22.md:80 | FIRM | Daily evidence | All six teaching days lack a goal map and any specified transfer task. | Pair six production exits with distinct practice and provide fresh cases, observable steps and contrasting answers. |
| s22.md:84-98 | FIRM | Feasibility | No error moves, rehearsal capacity, marking time, supplies or Respond allocation are given. The 30 individual turns cannot all fit the Check's ten minutes at 45 seconds each. | Start ten pairs on 232, cap the Check at five pairs, allow written turns, supply paper materials and route A through H to four rotations on 234. |
| s22.md:102 | FIRM | Leave-out | No family note provides the required activity, coverage limits or adult student's choice. | Give both languages, the local feedback activity, all eight omitted IDs and the age 18 rule. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- The initial unitplan.py check reported TODO(writer) at expanded lines 11, 34, 35, 36 and 37 plus 29 more at 40, no Spanish family note at 168 and a missing Goal map. The last run printed PASS docs/courses/social-and-emotional-learning-grades-9-to-12/s22.md and no u22- lines.
- All eleven printed rows match days.csv exactly. Checked sections, kinds, codes, skills, opening and assessment days, cross-subject links, shared cards and the unit 24 sample. No new readiness day.
- The generated time hints pick up the five-minute opening. The day 233 note gives 5 + 20 + 10 + 5 = 40. At 2 x 45 + 15 = 105 seconds per pair, ten take 17:30 within 19 on 232 and five take 8:45 within 10 on 233. These are planning estimates. Day 234 uses 5 + 4 x 7 + 5 + 2 = 40.
- Checked the Library of Congress exhibit sections 204 and 205 and the interview description, plus the written-comment reference in field 10. The linked interview video was unseen. Oyez https://www.oyez.org/cases/1964/515 remains browser check for the lead as assigned in the frame.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Fields 2, 5 and 10 now specify safe roles, disclosure, access and source limits.
2. Field 5 distinguishes practice, owner evidence and Check ownership, with timed tasks and samples.
3. The header and fields 2 and 3 now carry the title, sequence, withdrawal dates and handoffs.
4. Field 4 covers all eight prerequisites and repairs.
5. Field 5 includes all six exits and their practice shapes.
6. Fields 5 to 8 now budget rehearsals, marking and response and name the paper materials.
7. Field 9 gives the bilingual activity, leave-out coverage and adult choice.

unitplan.py check: 0 failures on s22.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:22": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s22.md": "f73d7d92dc07727e"}} -->
