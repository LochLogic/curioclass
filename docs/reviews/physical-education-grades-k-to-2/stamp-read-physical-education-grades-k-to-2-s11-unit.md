STATUS: FAIL
Line: unit physical-education-grades-k-to-2 11

Unit 11 was a starter plan. Its ten day rows matched days.csv, but a teacher could neither run the checks nor act on their results from the plan as found. I read s11.md with its rendered facts against the frame, scope and sequence, day rows, progression and named standards. Seven hard faults were repaired in the unit plan. Two factual contradictions persist in the rendered read copy, so the unit is not ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:18 (as-found rendered view) | FIRM | Standard ownership | Field 2 places ownership of ~SHAPE.S3.2.5 after Unit 11. The frame's Unit 10 and g1-kind-teammates already own it, and day 121 explicitly calls it review. | In the shared fact rendering, label the indicator as review of Unit 10. The repaired Field 2 already identifies the owner. |
| s11.md:109 (as-found rendered view) | FIRM | Equipment | Field 8 reports “none named” under supplies from day notes and goals. Day 113 names playground balls, cloth-covered balloons, a shared bouncing ball and a soft-ball substitute. | Render those supplies from the notes. Reserve “none” for tool IDs. Field 8 now states what to put out. |
| s11.md:10 | FIRM | Skill sequence and handoffs | A repeated unit number stands in for the title. The hook, first watched tries, card withdrawal and handoffs are writer instructions. | Restore the frame title. Demonstrate and watch on 113, 115 and 116, apply in the day 119 circuit, withdraw the cards before day 120's watch, and name the previous and returning settings in fields 2 and 3. |
| s11.md:35 | FIRM | Retrieval | None of the three retrieval rows gives a prompt or action for a missed prerequisite. | Supply the bounce-and-catch, body-noticing and SEL card, and prior paddle-contact prompts on 113, 115 and 116 with an immediate model and retry. |
| s11.md:46 | FIRM | Assessment | The standards have empty item cells. There is no way to judge performance, recover the carried evidence or compare a child's bounce with baseline. | Write the live bounce and knowledge prompts, the three day 120 observations and the conduct evidence from practice, with look-fors, contrasting samples and error letters. |
| s11.md:52 | FIRM | Teaching-day evidence | The eight-day goal map is an instruction. No exit asks a child to show the day's learning in a new case. | Map days 113 to 120 to production exits, practice settings and observable responses. Separate the three carried tasks on day 120. |
| s11.md:58 | FIRM | Marking and response | The register and response allocation are empty. There is no cue-based way to group 30 children or run the separate check and respond days. | Key errors A to G to observable actions. Budget the six rotations on days 120 and 121, then use the marks for fresh tasks on 122. |
| s11.md:70 | FIRM | Safe participation and access | The day list carries balloon precautions, but the unit gives no usable small-room, wet-weather, warm-weather or restricted-movement procedure. Field 10 also leaves the sensitivity source unspecified. | Supply the space and allergy checks, equipment substitutions, water and shade, nurse/family-directed alternatives and deferred motor observation. Identify the emotion and access sources in field 10. |
| s11.md:74 | FIRM | Required family note | The field contains no home activity in either required language. | Give the family a short, clear-space ball activity and an optional reset in English and Spanish. |
| s11.md:73 (as-found rendered view, field 5) | SOFT | Timing label | The generated three-minute instruction omits “per group.” The day 121 note supplies the unit of time. | Label the generated limit “up to three minutes per group.” Field 7 now gives the full rotation arithmetic. |

Counts: 9 FIRM, 1 SOFT.

For the layer above: none. The frame, scope, progression and day rows agree on the two outstanding facts. Both corrections belong in the shared fact rendering.
For the layers below: none.

Checked:

- Read the shared unit fields, PE approach, standard and lens. The course has no DEFAULTS.md. Checked the four named indicator entries and the progression handoffs for all three owned skills.
- Compared all six displayed cells on each of the ten day rows with days.csv, word for word. Checked section 11.1, grade 1 timing, the three retrievals, skills, codes, the end check on 121, response on 122 and both grade 1 course-check windows.
- Checked teaching before scoring, cue withdrawal, same-cue growth, separate conduct and knowledge evidence, look-fors, examples, access and the 64-session path. Day 120 fits six groups × 2 minutes within 30. Day 121 fits six groups × 3 minutes, including five individual 30-second turns and 30 seconds for marks and changeover in each visit.
- Initial unitplan.py output named s11.md at rendered lines 28 to 31 and 34 for writer markers, line 35 for the remaining markers, and line 114 for the missing Spanish note. It also reported the missing goal map. The final check printed `PASS docs/courses/physical-education-grades-k-to-2/s11.md`. Neither run named a Unit 11 section file.
- Re-rendered the edited plan. Its field 2 line 16 still assigns future ownership and field 8 line 125 still says no supplies are named. plan_facts.py renders these fields from data on every read. Editing s11.md cannot replace them.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Restored the unit title and wrote the skill sequence, earlier handoffs and later checks in fields 1 to 3.
2. Completed all three retrievals and their repairs in field 4.
3. Supplied the live and carried items with teacher samples, scoring cues and accommodations in field 5.
4. Completed the eight teaching-day exits in the field 5 goal map.
5. Linked the errors, rotation minutes and day 122 response tasks in fields 6 and 7.
6. Added safe room and equipment choices, access and source notes in fields 8 and 10.
7. Wrote the English and Spanish home activity in field 9.

unitplan.py check: 0 failures on s11.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "b72658b00e734c2c"}} -->
