STATUS: PASS
Line: unit health-grades-6-to-8 2

As found, Unit 2 failed the contributor read. Its four day rows matched the ledger, but the starter left the teaching sequence, assessment and response as instructions to a future writer. I read s02.md in full with its rendered facts, the applicable frame and scope passages, the four day rows, the two owned progression rows and their immediate handoffs. All six hard faults could be fixed in the unit plan. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:45 | FIRM | Assessment | The two day 9 rows had no items, keys or scoring criteria. None of the three teaching days had a usable exit. | Write five prompts on three unseen cases, with ownership, look-fors and contrasting answers. Map each teaching goal to a fresh individual exit. |
| s02.md:10 | FIRM | Skill and facts | The plan listed the two codes but gave no teaching sequence for reaching help, no sourced decision facts and no instructions for withdrawing the cards. | Model the help request, rehearse it with three helpers and feedback, then practice removing an access barrier. Specify the outcomes, privacy controls, sources and withdrawal before the check. |
| s02.md:35 | FIRM | Retrieval and handoffs | The two retrieval rows had neither a prompt nor a repair. A teacher could not tell whether a newcomer had the earlier skill. The handoffs were placeholders. | Give a day 6 checkup case and a day 8 information case, with a key and same-day repair for each. Identify the SEL handoff, day 25 sampling and the returns in units 13 and 22. |
| s02.md:56 | FIRM | Marking and response | Only a blank error letter and the length of the period were supplied. There was no way to mark the work or respond to a missed step. | Define five errors with distinct repairs. Collect item 1 first, use the class record to group students, reserve 12 minutes for response and budget after-class marking. |
| s02.md:68 | FIRM | Access and home task | The day 6 ledger required a local help sheet and a bilingual home task. Fields 8 and 9 provided neither. | Give the helper roles, the purpose of crisis support, a local contact fallback, paper materials and a character-based task in English and Spanish with a school-adult option. |
| s02.md:5 | FIRM | Calendar | The header described roughly one meeting per week. The scope specifies three meetings every two weeks. The title also repeated the unit number. | Use the frame's title and meeting rhythm. Retain course days 6 to 9, school days 20 to 30, weeks 4 to 6 and section 2.1. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Matched all four day-list rows, including codes and notes, word for word to days.csv. Confirmed skills, kinds, section ownership, retrieval on days 6 and 8, assessment on day 9, and the day 7 short-path rehearsal.
- Checked NHES.S3.8.1 and NHES.S3.8.2, HECAT.PHW.HBO10, HECAT.PHW.HBO11 and HECAT.S.HBO7. Checked the grade 5 prerequisites, the grade 7 and 8 handoffs and the grade 6 mid-year sample against the layers above.
- Applied the health standard, lens, approach, shared unit-plan fields and read rules. The course has no DEFAULTS.md. Confirmed that the core help route survives either grade 6 sensitive-unit leave-out. Checked the character-only practice, disclosure response, private self-checks and family note.
- Checked the three decision facts, the sources in field 10, the step-card sequence, and all exits and check prompts against their keys. The valuing item scores the reason. The local directory and dated expert read remain later work.
- Checked 15 simultaneous pairs on day 7. On day 9, 3 + 7 + 16 + 4 + 12 + 3 = 45 minutes. Thirty first slips at 30 seconds take 15 minutes within the 16-minute independent block. Access support takes priority, and unfinished marking moves after class.
- Initial unitplan.py check reported s02.md writer placeholders at rendered lines 26, 27, 28, 29 and 32, with the remaining placeholders summarized at line 33. It also reported a missing Spanish note at line 109 and a missing goal map. The final output was `PASS docs/courses/health-grades-6-to-8/s02.md`. No output line named a unit 2 section file.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now has the day 9 assessment, samples, accommodations and three teaching-day exits.
2. Fields 2 and 10 now give the skill arc, objectives, behavior outcomes, sourced facts and safety limits.
3. Fields 3 and 4 now state the handoffs, retrieval prompts, keys and repairs.
4. Fields 6 and 7 now connect each error to feedback and give separate marking and response times.
5. Fields 8 and 9 now supply the help sheet, rehearsal materials and bilingual home task.
6. The header now matches the unit name and schedule in the layers above.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.
<!-- read-hashes {"unit:health-grades-6-to-8:2": {"docs/courses/health-grades-6-to-8/s02.md": "1ac64082d55c8ab0"}} -->
