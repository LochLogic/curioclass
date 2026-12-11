STATUS: PASS
Line: unit physical-education-grades-3-to-5 20

I read the full unit plan with its data facts against the course frame, scope and sequence, day rows, progression handoffs, named indicators and PE planning guidance. As found, the six day rows were accurate, but the unit was a starter with no usable checks or response plan. Six hard faults were fixed in s20.md. The revised plan passes the contributor read. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:10 | FIRM | Skill progression | The teacher has no demonstrated routine, observable baseline cue or point at which children work independently. | Model the three stations on day 197, observe the easy-to-medium and return-to-easy transitions, vary the starting station on day 199 and withdraw the cue card before the longer circuit on day 200. |
| s20.md:21 | FIRM | Handoffs | The plan gives no instructions for carrying day 196's result into the opening, using the day 200 family card or passing on the unit record. | Identify the weak grade 2 handoff and stronger within-band handoffs, give the private card a bilingual home use, carry day 201 unscored at midyear, and name the distinct day 224 and grade 7 returns. |
| s20.md:30 | FIRM | Readiness | Day 196 is correctly placed but the picture sort has no item or key. There is no way to decide who needs the day 197 recap. | Supply four pictures, two sorting labels and a key. Use up to five minutes for the missed food or water distinction and five for a fresh application in the circuit. Give the day 197 retrieval prompts and repairs. |
| s20.md:50 | FIRM | Evidence | The day 201 table contains no skill, knowledge or conduct item a teacher can administer. The four teaching days have no exits. | Give section 20.1 three distinct tasks, observable criteria, meeting and missing examples, and access options. Map each teaching goal to an individual exit with a fresh case. |
| s20.md:61 | FIRM | Marking and response | No error or mark leads to a repair, and no time is reserved to observe 30 children. The required day 202 grouping cannot run from the placeholders. | Give each error a letter and a repair. Fit six groups of five into day 201, allocate the teacher's marking time and use the resulting cue marks for day 202 practice and the field-day extension. |
| s20.md:73 | FIRM | Safe access and sources | The day notes name water and an indoor option, but there is no safe circuit layout for a bare room or alternative for a child under movement restrictions. The safety and food guidance fields are blank. | Specify spaced, noncontact stations, an in-place indoor version, spill and heat controls, pictures in place of real food, and participation or deferral under school and family guidance. Name the safety guidance used and the food and accessibility sources still to check. |
| s20.md:1 | SOFT | Title | “Unit 20: Unit 20” omits the name teachers see in the scope. | Use the frame and scope title, “Fuel for moving.” |

Counts: 6 FIRM, 1 SOFT.

For the layer above: In frame.md, unit 20 row, replace “Before the mid-year check so the check can sample it” with “Before the mid-year check, which carries this unit's record unscored. The year-end knowledge check samples it.” The frame's check table, scope and day rows already give this placement.

For the layers below: none

Checked:

- Section 20.1, days 197 to 202, day kinds, g5-food-drink, the owned and reviewed codes, assess and retrieves cells, and both school-day counts. All six day-list rows match the CSV word for word.
- The day 196 readiness sort, day 197 baseline and retrieval, health handoffs, model withdrawal, private day 200 family card, day 201 check, day 202 response and 64-session path. Checked the named progression neighbors and both grade 5 course-level check windows.
- The day 201 goal requires a three-station warm-up and cool-down, a reasoned drink and snack choice, a water break and station reset. The frame's unit 20 row places the same tasks. The new items implement each part. For 30 children, six visits of four minutes use 24 minutes. Setup, instant activity and warm-up, cool-down, cleanup and closure use 1 + 4 + 3 + 2 + 1 = 11 more. Knowledge marking takes 15 minutes after class.
- Checked the dry-land room layout, personal water access, allergies, food and body language, partner spacing, injury and disability options, heat, privacy and the paper path. The optional band DEFAULTS.md was absent. External food and safety guides are identified for follow-up in field 10.
- Before fixes, unitplan.py reported writer markers on rendered s20.md lines 25, 26, 27, 28 and 31, then “... and 18 more TODO(writer) lines” at line 32. It also reported the missing Spanish note at line 113, FAIL s20.md (7), and a separate missing goal-map failure. The final run printed PASS for s20.md and no u20 section-file lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 now gives a modeled, practiced and independently checked circuit cue.
2. Fields 3 and 9 connect the incoming records, private family card and later checks.
3. Field 4 now gives a keyed sort, timed reteach and retrieval prompts.
4. Field 5 now has three check tasks, sample performances and explanations, and four mapped exits.
5. Fields 6 and 7 now connect private cue marks to timed observation and specific response tasks.
6. Fields 8 and 10 now give the room setup, equipment-free movement option, safety and access controls, and source status.

unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:20": {"docs/courses/physical-education-grades-3-to-5/s20.md": "c1397ac1e90220ed"}} -->
