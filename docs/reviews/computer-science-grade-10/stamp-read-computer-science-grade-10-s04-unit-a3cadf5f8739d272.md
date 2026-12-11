STATUS: FAIL
Line: unit computer-science-grade-10 4

The cold read covered s04.md with its generated facts, the grade 10 frame and scope, the unit's day records, the named progression rows and their immediate handoffs, and the subject and unit requirements. The ten day rows matched the ledger. The plan as found was a starter: a teacher had neither a worked data sequence nor items to administer on days 31 and 40. Six findings were fixed in the plan. The full read remains FAIL because three shared facts still render incorrectly. Locations below refer to the original s04.md. For generated text, the line points to the field heading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:55 | FIRM | End-of-unit assessment | Both items were placeholders. Neither owned code had a task, a key or evidence attributable to one student in a pair. | Supply an independent trace, an editor task with alternate lists, and a comparison on a fresh table. Give the keys, two sample responses for each judged item, access options and a rotation for 30. Fixed. |
| s04.md:48 | FIRM | Generated assessment timing | Field 5 tells the reader to fit the items into three minutes. The day 40 note spends all three opening devices. That would leave zero item minutes in the stated window. | In the shared renderer, count only time explicitly allocated to items as an item limit. For day 40 show 45 total, three to open and four to close. The plan now budgets the sitting correctly. The generated instruction still conflicts. |
| s04.md:11 | FIRM | Teaching sequence and handoffs | The hook, model withdrawal, practice, depth and handoff prompts were empty. Students had no table or worked transformation to trace before independent cleaning and charting. | Supply the invented garden table, dictionary and slips. Model, withdraw and test the cleaning and chart examples on their assigned days. Place the grade 9 retrievals, grade 11 handoffs and year-end sample. Fixed. |
| s04.md:31 | FIRM | Readiness and retrieval | Day 31 had no items or keys for either named prerequisite. The later retrievals provided no prompts or response to a miss. | Give both keyed items to all students in the ten-minute window. Route misses to day 32 or 36 and give the opening prompts and repairs on the other named days. Fixed. |
| s04.md:60 | FIRM | Daily evidence | The goal map was an instruction to the writer. None of the eight teaching days had planned exit evidence. | Supply each day's goal verb, exit kind, fresh task and distinct practice. Key fixed results and supply contrasting responses for judgments. Fixed. |
| s04.md:66 | FIRM | Reteaching | The error register and response allocation were empty. Day 34 had no five-error key and day 41 had no way to group students or establish a correction before unit 5 readiness. | Define the five cleaning errors and the verification and interpretation errors. Separate teacher marking from day 41, allocate 35 minutes to feedback and repair and reserve the final ten for readiness. Fixed. |
| s04.md:79 | FIRM | Device evidence and materials | The supplies, family and source fields were writer prompts. Teachers lacked the offline and paper procedures, a source for the anchor and a way to distinguish a student's tool run from watching one. | Specify each instrument's day, job and status, the four room configurations, supplies and privacy controls. Credit the invented materials, supply the family note and identify the materials still to make. Fixed. |
| s04.md:8 | FIRM | Standards wording | The generated field displays all three standards statements verbatim, contrary to STANDARD.md lines 42 to 49. The two editable assessment rows also copied their statements under “own words.” | The stored rows now state their tasks in original language. Have the shared renderer output the IDs, ownership and task-based descriptions for computer science. The generated quotations remain. |
| s04.md:77 | FIRM | Generated supply days | Field 8 says supplies appear on days 32 to 35 and 37 to 40. Day 36 explicitly names verification task cards in days.csv. | Include day 36 in the shared supply-day extraction. The unit now includes the cards in its preparation list, but the generated roster still omits them. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: The frame, scope, days.csv and progression already provide the needed facts. In the shared unit-facts renderer, distinguish device setup from item time, render computer science standards by ID and original task description, and recognize day 36's verification task cards when listing supply days.

For the layers below: none.

Checked:

- The day list matches all ten days.csv rows word for word across the six printed columns. Section 4.1 owns days 32 through 41. The kinds, skills, codes, assessed days, prerequisite checks, practice codes, device days and year-end carry match the layers above. There is no grade 10 DEFAULTS.md.
- The chart is a grade 10 first look. The garden table yields three distinct sign-ups. The two cleaning forms each yield three distinct station/crop pairs. In the verification key, the dictionary flags K1, K2 and K3. Comparison with the slips flags K1 and K4.
- Five default days are away from devices, including the respond day. Device work uses invented data, local files, switching roles, safe carrying and cord placement. The paper path records partial cleaning evidence. This unit has no society case or battery activity.
- The two students in each of 15 pairs each have 16 minutes at a device and 16 on paper. Day 40 totals 3 + 2 + 16 + 2 + 16 + 2 + 4 = 45 minutes. The 40-minute version totals 3 + 2 + 14 + 1 + 14 + 2 + 4. Day 41 totals 5 + 10 + 12 + 8 + 10 = 45. Marking is separate, 30 students at two minutes each.
- Before edits, unitplan.py named s04.md at merged lines 29, 30, 31, 32, 35 and 36 for writer markers, summarized 22 further marker lines, and reported a missing field 5 goal map. After edits it printed `PASS docs/courses/computer-science-grade-10/s04.md`. Neither run named a unit 4 section file.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now contains the three keyed assessment items, sample work and the two-student timing.
2. Fields 2 and 3 now supply the worked anchor, model withdrawal, limits and handoffs.
3. Field 4 now gives the readiness items, retrieval prompts and repairs.
4. Field 5 now maps all eight teaching days to distinct practice and exit evidence.
5. Fields 6 and 7 now connect error letters to repairs and a fresh retry within the respond day.
6. Fields 8 through 10 now set the delivery options, evidence limits, materials, family note and sources.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL. Three findings remain in the generated facts.
<!-- read-hashes {"unit:computer-science-grade-10:4":{"docs/courses/computer-science-grade-10/s04.md":"a3cadf5f8739d272"}} -->
