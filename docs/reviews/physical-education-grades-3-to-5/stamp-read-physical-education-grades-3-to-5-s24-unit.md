STATUS: PASS
Line: unit physical-education-grades-3-to-5 24

As found, the plan was a starter with 22 writer placeholders. The eight-day schedule and copied day list agreed with the frame, scope and ledger. A teacher could see what was due on days 239 and 240 but had neither the tasks nor a way to observe, mark and respond to them. The cold read of the plan with its rendered facts, parent layers and PE requirements found six FIRM faults. Locations below refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s24.md:69 | FIRM | Safety and access | The day notes set mat restrictions, but the plan gives no actual replacement for either floor task and no way to manage swings while the teacher watches another group. The materials, family and source fields are empty. | Replace the roll with a standing turn and the hands-down shift with a standing weight shift. Record the adaptation. Open only a directly supervised swing or mat station. Specify safe indoor and bare-room practice, medical roles, privacy, bilingual family guidance and the safety and sensitivity sources to check. |
| s24.md:10 | FIRM | Skill sequence | Under a placeholder title, field 2 gives no first watched try, comparable baseline, cue withdrawal or teaching of the conduct later sampled. | Use the scope title. Model the cue and reflection on day 233, watch two attempts per child, rehearse feedback and encouragement through changing settings, and remove cards before day 238 practice. |
| s24.md:46 | FIRM | End-of-unit assessment | The two code rows contain no items. The teacher cannot obtain the scheduled skill, personal reflection, next action or conduct evidence. | Give section 24.1 separate prompts with observable criteria and contrasting samples. Compare the same cue against the child's own mark and collect both private sentences during the six-group check. |
| s24.md:51 | FIRM | Daily evidence | None of the six teaching days has an exit. There is no way to find out whether a child can select, review or reflect on an experience before the check. | Write one goal-aligned exit for each day 233 to 238, with a fresh case, a different practice task and examples the teacher can distinguish. |
| s24.md:37 | FIRM | Retrieval and handoff | Day 233 has no prompt or response to a miss. The starter flags a readiness discrepancy without resolving it, and its handoffs are unwritten. | Retrieve unit 17's goal and unit 6's reset inside day 233. Explain the later PE and SEL uses of the calm card. Name the grade 4 prerequisite and the day 240 private record handoff to grade 6. |
| s24.md:57 | FIRM | Marking and response | No error is defined and no day 240 activity responds to the day 239 evidence. | Link the five observable misses to separate practice moves, give live and after-class marking time, and fit retries, the final review game and the record handoff into day 240. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:

- Frame, scope, all eight ledger rows, progression ownership and one-hop handoffs, both named standards, PE STANDARD, lens, APPROACH and UNIT-PLAN fields. No band DEFAULTS.md is present.
- All eight day-list lines match the CSV word for word. Section 24.1 owns days 233 to 240. The grade 5 year-end check precedes this unit. The frame, scope and day 233 ledger agree on retrieval. The facts table's last-taught flag does not require a parent edit.
- Day 237 fits 30 private sheet conferences into 16 minutes (30 × 28 seconds plus 2 minutes for switches) and keeps the full 10-minute anonymous picture wall. Day 239 fits 35 minutes (4 for equipment, 4 to enter and warm up, 24 for six visits, 3 to cool down and close). Each visit has five 40-second watches and 40 seconds to switch.
- Checked cue removal, private and adapted responses, station supervision, equipment and surface limits, indoor access, source status, and the English and Spanish family note.
- Initial unitplan.py output for s24.md reported writer placeholders at rendered lines 26, 27, 28, 29 and 32, with 17 more grouped at line 33. It reported the missing Spanish note at line 110, FAIL s24.md (7), and a separate FAIL exit-kind for the missing goal map. The final run printed PASS docs/courses/physical-education-grades-3-to-5/s24.md and exited 0. Neither run named a u24 section file.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 to 10 give the station controls, specific substitutions, family note and source follow-up.
2. Fields 1 and 2 name Looking back on PE and establish the watched baseline, practice sequence and cue withdrawal.
3. Field 5 gives the day 239 items, criteria, samples, access options and observation schedule.
4. Field 5 maps all six teaching days to an exit.
5. Fields 3 and 4 supply the retrieval prompts, responses to a miss and record handoff.
6. Fields 6 and 7 connect the five error letters to marking, practice and a fresh observation.

unitplan.py check: 0 failures on s24.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:24": {"docs/courses/physical-education-grades-3-to-5/s24.md": "89a4fd183cbff571"}} -->
