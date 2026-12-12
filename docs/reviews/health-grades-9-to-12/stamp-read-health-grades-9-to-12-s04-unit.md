STATUS: PASS
Line: unit health-grades-9-to-12 04

I read the complete Unit 4 plan with its rendered facts against the frame, scope and sequence, four day rows, progression handoff, named standards, health guidance and course defaults. As found, the starter failed. Its calendar and day list matched, but 22 writer placeholders and the missing merged section left six gaps in teaching, safety and assessment. Locations below refer to the original file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:1-22 | FIRM | Skill sequence | The starter never turns the two carried routines into a taught access skill before the independent check. | Use the frame's Getting care question, tie the cases to both outcomes, model help on day 12, rehearse on day 13 and model source checking and withdraw both supports on day 14. Name the handoffs and date the decision facts in field 10. |
| s04.md:35 | FIRM | Entry | The seven-minute retrieval has no actual prompt or same-day repair for a missing prerequisite. | Ask which service Kai needs help arranging, model the request, record misses and retry within 2 + 3 + 2 minutes. |
| s04.md:39-48 | FIRM | Assessment | Empty rows cannot assess any of the three indicators or supply evidence of valuing. | Give section 4.1 a new case, three resource cards, eight prompts, look-fors and paired samples. Test each fact in use and judge the route by its reason alone. |
| s04.md:50,80 | FIRM | Daily evidence | The goal map and required merged section are absent. There is no independent attempt between the scaffolded work and the check. | Map Trace, Map and Judge to produce exits. Supply U3 through U11 including new cases and independent work after withdrawal. |
| s04.md:56-64 | FIRM | Response | The plan has no usable record or route from a missed step to the specified retry. | Assign errors A through F, mark privately after class, preserve both self-checks and return one new retry per student on day 17. |
| s04.md:68-78 | FIRM | Safe access | The school list, local confidentiality limit, protections for families and required bilingual home task have no implementation. | Specify the local list and state source, fictional history only, private help and disclosure steps, and a day 12 task in English and Spanish with a school adult option and direct delivery at 18. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Section 4.1, days 12 to 15, three Understanding days and one Check. Exact string comparison of all four day rows passed before and after. No instrument or goal slot in the grade 9 unit.
- Grade 8 services to grade 9 access, no outgoing progression row. Day 35 samples both S3 indicators, day 79 samples none of this unit. Checked the later-grade readiness variant separately.
- NHES.S1.12.9, NHES.S3.12.1, NHES.S3.12.2, HECAT.PHW.HBO10 and HBO11. Checked federal sources linked in field 10 for early detection, cost and transportation, and confidentiality. The school supplies local contacts and state rules. The separate expert, sensitivity and answer-key reads remain pending.
- Thirty students in 15 concurrent pairs. Day 12 takes 3 + 7 + 15 + 14 + 6 = 45. Day 13 takes 3 + 5 + 15 + 15 + 7 = 45 including the previous retry. Day 14 takes 3 + 9 + 10 + 12 + 6 + 5 = 45. Day 15 takes 5 + 4 + 9 + 6 + 6 + 4 + 4 + 2 = 40 plus 5 for self-check. Teacher marking takes an estimated 30 × 3 = 90 minutes outside class.
- Initial unitplan.py check on rendered s04.md reported TODO(writer) at 27, 28, 29, 30, 33 and 34 with further placeholders, missing Spanish at 109, FAIL (7) and FAIL exit-kind for the missing goal map. No u04 section errors. Final output was PASS docs/courses/health-grades-9-to-12/s04.md.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Fields 1 to 3 and 10 now set the question, skill, dated facts, limits, modeling, withdrawal and returns.
2. Field 4 now gives the day 12 retrieval and repair.
3. Field 5 now holds Rowan's full day 15 assessment and guide.
4. Field 5 and U3 through U11 now give the goal map, practice, exits, timing and supports.
5. Fields 6 and 7 now route recorded errors to the day 17 retry.
6. Fields 8 to 10 and U9 to U11 now specify materials, family communication, privacy and local checks.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.
<!-- read-hashes {"unit:health-grades-9-to-12:4": {"docs/courses/health-grades-9-to-12/s04.md": "18814e81d61e2145"}} -->
