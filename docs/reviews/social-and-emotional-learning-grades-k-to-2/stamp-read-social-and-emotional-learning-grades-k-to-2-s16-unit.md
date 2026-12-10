STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 16

The cold read found an unfinished starter for Standing up, speaking up. Its eight day rows matched the course ledger, but a teacher could neither teach the two sections nor administer the end-of-unit assessment from the plan. The initial verdict was FAIL. The corrected plan passes the contributor read. Locations in the table refer to the original s16.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md:17 | FIRM | Disclosure and role safety | The day list names the school routes, but the teacher field gives no action on disclosure at home and no instructions for staging the missing scenes. | Place the targeted character on paper, assign every push to the adult and give the day 164 school reporting, counselor and bullying routes and the home reporting route. |
| s16.md:45 | FIRM | Missing assessment | All eight rows on days 166 and 167 are empty. There is no second push, no independent scene page and no answer a teacher can judge. | Supply unseen scenes, a second push voiced by the teacher, a covered reply for the first-idea item, and a look-for with meeting and missing samples for each row. Count the observed refusal once per child. |
| s16.md:47 | FIRM | Section ownership | The refusal observations and the choice-results item are assigned to 16.2. The frame and days 161 to 163 place instruction for RS6 and RD4 in 16.1. | Set both RS6 owner cells and the RD4 owner cell to section 16.1. Keep the observations on day 166 and the check on day 167. |
| s16.md:11 | FIRM | Teaching sequence | A generic title and writer prompts stand in for the two named sections, the models, partner practice and the first unaided turns. The teacher has no hook, materials or source record for these moves. | Name both sections, teach refusal and choice on days 161 to 163 and speak-up, care and checking a guess on days 164 to 166. Give the original scene text, card words, rehearsal roles, withdrawal days and materials in fields 2, 8 and 10. |
| s16.md:36 | FIRM | Retrieval and handoffs | The only retrieval row has no prompt or response to a miss. Field 4 omits the three day 164 retrievals. The handoff and return fields are blank. | Supply the two grade 1 recalls on day 161 and the three on day 164, with earlier-depth keys, a modeled retry and the leave-out bridge. Name the health and ELA links, day 180 sampling, day 181 response and grade 3 handoffs. |
| s16.md:62 | FIRM | Daily evidence | The six teaching days have no goal map or exits. The required move cannot be checked on a fresh case. | Give days 161 to 166 one fresh exit each with the goal verb, response kind, look-for, two samples and a different practice task. |
| s16.md:68 | FIRM | Marking and response | A blank error register and allocation leave no way to see 30 individual refusals, mark four page items or decide what to reteach on day 168. | Split the 15 pairs across both assessment sessions, budget the read-aloud page separately, and use five specific errors to form at most four response groups. Give the one-child path, private record and disposal time. |
| s16.md:84 | FIRM | Family participation | The family field is empty in both languages. Families receive neither the pretend-dare activity nor the five sub-skills affected by leaving the unit out. | Give parallel English and Spanish notes with the reason and offer, second-push steps, recess cue, adult-led game and RS6, RD4, RS9, SO3 and SA6. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Read s16.md in full and with plan_facts.py, the frame and scope placements, all eight days.csv rows, the five named SEL codes and their grade 1 and grade 3 progression handoffs. Checked the SEL standard, lens, approach, shared unit fields and read rules. No course DEFAULTS.md was present.
- Compared the day list word for word with the six displayed CSV columns. All eight matched. Confirmed sections, kinds, retrieval, assessment days, section ownership and course-level sampling.
- Followed the adult and child roles through rehearsal and assessment. Checked independent work on unseen scenes, neutral first ideas, private response options, reporting routes, the private self-check, class-sheet disposal and both family notes. The cases are original. The plan makes no research claim of effect.
- Day 166 uses 4 + 2 + 11 + 3 = 20 minutes. Twelve pairs at 55 seconds take 11 minutes. Day 167 uses 4 + 3 + 10 + 3 = 20 minutes, including three more pairs and the whole-class scene page. Marking the written responses has separate time before day 168.
- Initial unitplan.py check on the fact-expanded s16.md reported writer markers at lines 11, 31, 32, 33 and 34, with 23 more summarized at line 37. It also reported the missing Spanish note at line 136 and missing field 5 goal map under exit-kind. Final output was `PASS docs/courses/social-and-emotional-learning-grades-k-to-2/s16.md`. Neither check reported a u16 section line.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 puts the adult in charge of pressure and gives school and home disclosure steps.
2. Field 5 supplies the observation and scene page, including independent responses, keys, samples and accommodations.
3. Field 5 credits section 16.1 with RS6 and RD4 on the scheduled assessment days.
4. The header and fields 2, 8 and 10 name the sections, cases, teaching steps, card withdrawal, supplies and sources.
5. Fields 3 and 4 specify the grade 1 retrievals, modeled retries, leave-out bridge and later uses.
6. Field 5 matches all six teaching days to an exit and its practice.
7. Fields 6 and 7 allocate time for observation, marking and response and give each error a repair.
8. Field 9 supplies the English and Spanish family activity and leave-out information.

unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:16": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s16.md": "0e48c408977d4586"}} -->
