STATUS: PASS
Line: unit physical-education-grades-9-to-12 17

I read unit 17 with its rendered facts against the progression and adjacent rows, frame, scope and sequence, day rows, standards paraphrases, PE guidance, lens, defaults and unit plan rules. The first read found a timing contradiction. The corrected plan fits the scheduled days and preserves both choices, the independent cue and the practice record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:149 | FIRM | time | The teaching and response blocks totaled 44 minutes while the plan stated 45. | Give focus 26 minutes including 21 active minutes. |
| s17.md:55 | SOFT | conduct | The first record did not say how a revised welcome would count. | Update the 221 record after feedback during the 222 exchange and mark once on 225. |
| s17.md:133 | SOFT | calendar | Yesterday could be a nonmeeting day. | Refer to the previous session in E220. |

Counts: 1 FIRM, 2 SOFT.

For the layer above: No curriculum change needed. In the generated facts for field 2, derive ownership from progression rows. The frame and scope give S4.12.1 and S4.12.2 to unit 12 and S3.12.1 to unit 1. The display treats units 17 and 22 as owners because it counts unmarked elective uses.

For the layers below: none.

Checked:
- All 11 day rows match days.csv verbatim. Day 218 retrieves the unit 12 log. The late-entry provision stays before the unit.
- Compared the baseline, feedback, withdrawal on 224, swapped tasks, welcome and individual retries. Checked all eight exits, responses by error letter, invitation, access and short paths.
- Re-added the teaching, assessment and shortened schedules at 45, 45, 35 and 40 minutes. Three groups of five per assessment day give 30 watches across the two days.
- Checked space, contact, mats, weather, medical roles, privacy, family languages and equipment alternatives. Safety guidance used the Nova Scotia physical education guide and Ontario secondary rhythmic activity page cited in field 10. No browser checks remain. Error examples and teaching timings are from memory.
- Safety scan passed. The course unit plan command also reports unfinished s18.md outside this read.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. U6 now assigns 26 minutes to focus. The sum including materials is 2 + 4 + 5 + 26 + 3 + 2 + 3 = 45. Rechecked the assessment and short schedules separately. Both SOFT findings were also addressed.

unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:17": {"docs/courses/physical-education-grades-9-to-12/s17.md": "3d91fbaaf021dfec"}} -->
