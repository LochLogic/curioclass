STATUS: PASS
Line: unit social-and-emotional-learning-grades-9-to-12 11

Read cold: docs/courses/social-and-emotional-learning-grades-9-to-12/s11.md in full, with its facts from data (plan_facts.py), against the frame's unit 11 row and every frame line naming unit 11 (seams, Inside the band, Cross-subject ELA and PE, AASL, Safety, Disclosure, Sensitivity), the scope's unit 11 section, How to read this, Course-level checks and Shorter path, days.csv days 105 to 129, the eight g10 progression rows (and their g9 and g11 hops), SEL STANDARD sections 2 to 7, APPROACH, the lens, UNIT-PLAN.md fields, DEFAULTS.md, AGENTS.md read rules and the eight CASEL codes in casel-5.txt. Verdict as found: no hard fault. The day list matches days.csv word for word; sections, kinds, codes, retrieval days, end-evidence days (115 Application, 116 Check on RS4, SM5, RS7), respond day 117, the ELA and PE seams, the AASL placements, the day 127 SM5 sample and the grade 11 return days all agree with the layers above. Every item has one case, look-fors, a meeting and a missing answer, and is scored only after its group was modeled, rehearsed and its card withdrawn. The minute sums hold (day 115: 5 + 2 + 10 + 22 + 1 = 40; day 116: 5 + 20 + 8 of 10 + 5 = 40; 11 + 4 = 15 pairs; respond day 117: 5 + 24 + 8 + 3 = 40; short path and 30-minute path also sum). Safety and disclosure controls are complete.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:70 | SOFT | time | Each pair gets 120 seconds, with two 30-second turns. In that time each student must plan a decision, lead it with input, ask for feedback, follow and judge. That is tight, but a probe on 111 and a written overflow are in place. | Keep the probe. If it runs over, allow the overflow to be written first. |
| s11.md:76 | SOFT | evidence form | On the short path, item 5 is done as written pairs for the whole class. The frame marks the watched rehearsal in the Application session. | "Watch as many pairs as fit in the 8 minutes, and give the rest written exchanges." |
| s11.md:21 | SOFT | wording | "health unit 21" does not say which health course. | "health 9 to 12 unit 21 (grade 9)". |
| s11.md:165 | SOFT | sensitivity list | The frame asks for the places used so far. The plan lists only Ghana and Japan, but units 3 and 9 already used Ireland, Australia and Finland. No custom is added, so there is no risk. | "Places used so far: Ghana, Japan, Ireland, Australia and Finland." |
| s11.md:15 to 17 | SOFT | clarity | The step-card headings carry "Day 109/112/115" but do not say what the day is for. | "(withdrawn on day 109)" and so on. |
| s11.md:33 | SOFT | time | Each retrieval opening asks two or three multi-part prompts in three minutes of partner talk. | Allow one phrase for each prompt. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no section plans u11-* exist yet, and unitplan.py prints no section lines)

Checked:
- The day list against days.csv, cell by cell (script); header days, sections and kinds
- Codes for each day, owner sections, assessed days (115 end, 116 Check), respond day 117, and the sampled SM5 on day 127 (scope)
- The retrieval rows and days against the days.csv retrieves column, the leave-out bridge and the "Retrieval only:" line
- The seams: ELA e10-w-research after this unit, PE g10-challenges-leadership before it, AASL III.D.2 and V.D.1 begun, and the grade 11 return days (139, 166, 174, 177, 185, checked in days.csv)
- The skill arc: modeled on 107, 110 and 113; cards in pairs on 108, 111 and 114; withdrawn on 109, 112 and 115 before solo work
- Every item and exit: one new case, look-fors, a meeting and a missing answer, an error letter matching the register, and kind against the verb; the item 4 timeline and delay logic traced
- Minutes for 30 students on every day, the short path and the 30-minute path
- The APPROACH fields: before you teach, cue, family note EN/ES with leave-out ids, fidelity checklist, self-check, sources and logic model line
- Safety: invented cases, no personal disclosure, no clinical words, a card or adult plays the pressure, disclosure steps, and the health handoff
- unitplan.py check: PASS on s11.md

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:11": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s11.md": "fdc414752ce45c7a"}} -->
