STATUS: FAIL
Line: unit computer-science-grade-7 2

Unit 2 had an accurate 12-day list and 28 writer placeholders. On the cold read, a teacher could tell when students would build and test a program, but could neither give the checks nor score the work. The revised unit supplies those materials and passes the unit-plan checker. Two faults persist in the required merged view of the plan. The shared renderer gives the wrong assessment budget and reproduces three standards statements verbatim.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:105 (rendered, after fixes) | FIRM | Assessment time | Field 5 instructs the teacher to fit the items into 8 minutes. The day 21 note gives 8 for the trace, 7 for the reference entry and 20 for testing. That is 35 working minutes. | Render the complete assessment-time sentence from the day 21 note. Remove the instruction to fit all items into the first duration found. |
| s02.md:13 (rendered, after fixes, through line 15) | FIRM | Standards wording | The rendered field 2 repeats the source statements for ~MS-PRO-VD-16, MS-PRO-PD-13 and MS-PRO-TR-19. STANDARD.md limits a plan to the id and a task-specific description. | In the computer science branch of the fact renderer, show the ids and ownership. Use the unit's own field 2 for the actions and limits. The authored assessment table now uses task-specific wording. |
| s02.md:51 (as found) | FIRM | Individual assessment | The end-of-unit table had two empty items and omitted the list trace. Nothing could elicit the first failing test or a documented recheck. | Supply the unseen list, new reference entry, test design, ordered replay and repair log. Separate the replay strip from the test-planning prompt. Key all five tasks. |
| s02.md:59 (as found) | FIRM | Product evidence | The day 20 product had no scoring criteria or samples. A partner's successful run could stand in for the student's use of both references. | Score each student's lookup and guide-based repair from their turn slips. Score the pair's response to written review and rerun from the revised product. Give meeting and missing samples for both. |
| s02.md:31 (as found) | FIRM | Readiness and retrieval | Day 10 named four prerequisites and supplied no usable items. Six opening prompts were placeholders. | Give four keyed items in the ten-minute sitting, a day 11 worked route and a prompt with a repair for each named teaching-day retrieval. |
| s02.md:11 (as found) | FIRM | Teaching sequence and handoffs | Fields 2 and 3 gave no tracker to trace, worked bug to repair or point at which an individual begins unaided work. | Supply the shelf tracker and bug versions, the fading sequence, the two unplugged days, practices and limits, and the return to testing on days 32 and 36. |
| s02.md:61 (as found) | FIRM | Goal map | The ten teaching goals lacked the required map to student evidence. | Give days 11 to 20 one row each with the goal verb, exit kind, exit shape and a distinct practice shape. |
| s02.md:67 (as found) | FIRM | Respond day | The plan promised reteaching by error letter but gave neither errors nor repairs. It allocated no time to collect fresh evidence before the next unit's readiness check. | Add a lettered register, matching repair moves, marking time and a 35-minute response followed by the reserved ten minutes. |
| s02.md:80 (as found) | FIRM | Delivery and evidence limits | Fields 8 to 10 left the editor's job, evidence obtainable with fewer devices, and the status of the partial base to the next writer. | Name the requested editor, device rotations, printed materials and the partial-credit rule. Supply the family note and identify the base lessons, pending rights check, privacy controls and remaining production work. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: No change to the progression, frame, scope or day rows. In the shared renderer used by plan_facts.py, preserve the whole day 21 allocation (8 + 7 + 20 = 35) and suppress verbatim CSTA statements in the rendered computer science standards block. Re-render and re-read this unit after those changes.

For the layers below: none.

Checked:

- Compared all 12 day-list rows word for word with days.csv, including the notes. Matched section 2.1, day kinds, daily skills and codes, both assessments, retrieval days, the science connection, the day 32 check and grade 6 and 8 handoffs.
- Read the named standard statements and the subject and unit-plan requirements. Checked the partial-base status against the frame's source map. The unit has no society case. There is no course DEFAULTS.md.
- Executed both printed Python programs. The tracker prints Tide then Dune. The unseen program prints sun, wind, rain. Traced the empty, singleton and two-title guards, the product examples and the parcel tests. At input 6 the original parcel program fails. After the repair, 4, 6 and 9 give hold, dispatch and dispatch.
- Checked individual versus team evidence, the unseen item keys, the two samples for each open scored part and the ten-row goal map. Checked invented data, the offline and paper routes, equipment placement and peer-review language.
- For 30 students in parallel, day 21 takes 5 + 8 + 7 + 20 + 5 = 45 minutes. Device days budget 26 minutes for two turns. Day 22 uses 35 minutes for response and 10 for readiness. These are planning estimates.
- Initial unitplan.py check named s02.md lines 32, 33, 34, 35 and 38 for writer placeholders, line 39 for 23 more, and field 5 for a missing goal map. No output named a unit 2 section file. Final output: PASS docs/courses/computer-science-grade-7/s02.md.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies five timed, keyed day 21 tasks.
2. Field 5 now scores the revised team product and each student's documentation work separately.
3. Field 4 now supplies the four-item readiness check, worked repair and daily retrievals.
4. Fields 2 and 3 now carry the worked tracker through tracing, modification, independent calls, paired building, review and revision.
5. Field 5 now maps all ten teaching goals to evidence.
6. Fields 6 and 7 now connect the assessment errors to timed repair and fresh evidence.
7. Fields 8 to 10 now identify the instrument, device and paper evidence, family note, sensitivity controls and source status.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-7:2":{"docs/courses/computer-science-grade-7/s02.md":"75baf0b0a260c4af"}} -->
