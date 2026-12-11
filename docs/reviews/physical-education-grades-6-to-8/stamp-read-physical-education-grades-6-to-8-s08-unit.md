STATUS: PASS
Line: unit physical-education-grades-6-to-8 8

As found, s08.md was a starter with 25 writer placeholders. Its 12 day rows matched the ledger, but a teacher could not run or score the unit from the plan. I read the complete plan with its rendered facts, the applicable frame and scope, the unit's ledger and progression rows, the three named standards, and the PE and unit-planning guidance. All eight hard faults were repairable in s08.md. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:77 | FIRM | Safe space and access | The day notes name one-way lanes, but the plan never tells a teacher how to place a catcher safely, collect throws, or handle a room too short for a long throw. Supplies and safety sources are placeholders. | Stop base throws for the catch turn, collect on the all-clear, use a dry surface and a clear landing buffer, and defer live evidence when only shadow practice fits. Supply the equipment, access alternatives and sources in fields 5, 8 and 10. |
| s08.md:10 | FIRM | Skill sequence | The placeholder title and hook omit the frame's question. Nothing specifies a watched first try, changing conditions, game rules or a day to withdraw cues. | Restore the frame title and question, demonstrate and watch the first throw on day 97, vary distance, teach feedback and plan talks before play, and withdraw the card at the end of day 103. |
| s08.md:35 | FIRM | Retrieval and handoff | The inherited skills are named, but neither retrieval prompts nor decisions after a miss exist. The handoffs in field 3 are blank. | Use a shadow throw, phase talk and invitation to choose a distance on day 98. Check giving with a catch on day 102, or day 105 on the 64-session path. Name the reteach and the later uses. |
| s08.md:46 | FIRM | Skill evidence | Day 106 has a standard and an owner but no student task or scoring guide that can be compared with day 98. | Observe one throw to each of three destinations. Use the same hip-before-shoulder criterion on both days and record step direction and landing separately. Carry evidence of the game throw from day 105. |
| s08.md:53 | FIRM | Knowledge and conduct evidence | All three day 107 items are blank. No exchange can be marked, team plan discussed, or power cue recalled from the plan as written. | Observe both roles on day 105 and close that mark once on day 107. On day 107 hear each student discuss a fresh pictured round and collect an independent answer about the power cue. Add individual look-fors and contrasting samples. |
| s08.md:59 | FIRM | Teaching-day evidence | The goal map has no rows. None of the nine teaching days has a usable exit. | Give days 97 to 105 a single performance or coaching ask in a changed setting, with a look-for, contrasting responses and a distinct practice task. |
| s08.md:65 | FIRM | Marking and response | The error register is empty and day 108 has no response tasks. No time is allocated to observe, mark or reteach. | Link five errors to practice in a new target game, budget the assessment rotations, and put 22 minutes of response on day 108. Include the one-child path. |
| s08.md:81 | FIRM | Required family note | Field 9 contains neither language of the note required by the PE approach. | Supply the unit goal and one short, safe home activity in English and Spanish. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- All six printed columns for all 12 days match days.csv verbatim. Section 8.1 owns the whole span. The header uses grade 7 school days 2 to 19, and the ledger uses band school days 162 to 179.
- Checked skills, codes, retrieval, shorter paths, grade 7 mid-year sampling, grade 8 handoffs and the parallel SEL unit against the layers above. No course DEFAULTS.md was present.
- Checked the baseline and withdrawal days, grade outcomes, feedback given and received, fresh check cases, adapted evidence, movement space, weather, privacy and partner roles.
- Day 106 fits 45 minutes. Six groups of five take 24 minutes. In each four-minute turn, five students at 30 seconds each leave 90 seconds to collect and switch. Day 107 budgets five minutes for the half sheet and separate after-class marking.
- Initial unitplan.py diagnostics on s08.md reported writer placeholders at rendered lines 27, 28, 29, 30, 33 and 34 onward, missing Spanish at rendered line 124, and a missing goal map. The last run printed PASS for s08.md and no u08 section-file diagnostics.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 5, 8 and 10 now specify safe throwing and catch turns, adapted assessment, materials and sources.
2. The title and field 2 now give the watched skill sequence through independent game play.
3. Fields 3 and 4 now identify the handoffs, retrieval prompts, shorter paths and retries.
4. Field 5 now pairs the three-throw baseline and check with the same observable cue.
5. Field 5 now contains the peer exchange, pictured team plan and power question with scoring examples.
6. Field 5 now maps the exits for all nine teaching days.
7. Fields 6 and 7 now connect each recorded error to a response and budget the marking and practice.
8. Field 9 now includes the English and Spanish family note.

unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:8": {"docs/courses/physical-education-grades-6-to-8/s08.md": "7c3ed4404d7c5011"}} -->
