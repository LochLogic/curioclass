STATUS: FAIL
Line: unit health-grades-3-to-5 14

I read unit 14 in full, including its rendered facts, against the frame, scope, day ledger, progression, standards and health planning guidance. The starter had the correct day list but no runnable teaching or assessment. Five findings could be fixed in the unit. Two remain outside it: the rendered standards place ownership in the wrong direction, and the general readiness rule conflicts with the grade 2 bridge specified for day 57.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:5,72 (as found) | FIRM | Sensitive-unit safeguards | The first page omitted the leave-out route and the family note was blank. The teacher had no disclosure instructions. | Added the first-page choice, units 10 and 12's continuing coverage, the unit 11 alternative, the private nurse or counselor route, disclosure steps and both versions of the day 53 note. |
| s14.md:15 (rendered after fixes), s14.md:46 (as found) | FIRM | Indicator ownership | The rendered lines for both indicators say they begin here and are owned later. Frame.md line 321 places ownership earlier, in units 10 and 12. The starter repeated the error in its item row. | Corrected the authored assessment and named both owners on the first page. The shared renderer still needs to label these as returning practice and give the actual owners. |
| s14.md:31 (as found), s14.md:50 (rendered after fixes) | FIRM | Readiness rule | The general rule requires a pre-unit test for a row last taught two grades back. The frame, scope and day 57 ledger require a retrieval bridge on the day itself. The rendered table still gives both directives. | Kept the five-minute opener. Record the removable-unit exception in the rule and use it when rendering the table, as detailed below. |
| s14.md:10,76 (as found) | FIRM | Teaching and sources | The hormone, timing and hygiene content, help-steps model, practice, withdrawal and sources were instructions to a writer. Students would have been checked before being taught. | Wrote the facts and objectives, model, scripted pair rehearsal, feedback, unaided attempt and exit. Linked each fact to its dated source. |
| s14.md:1,21,37 (as found) | FIRM | Handoffs and retrieval | The header did not identify Growing up, and the plan provided neither the respect prompt and repair nor the handoff needed if an earlier unit had been omitted. | Identified the unit and band school days, wrote the bridge and respect prompt, and traced the skills to day 86 without making unit 13 a prerequisite. |
| s14.md:46,48,50 (as found) | FIRM | Evidence | Day 58 had no item to administer. The day 57 exit, goal map, scoring examples and accommodations were blank. | Wrote the independent exit and five unseen check prompts for section 14.1, each with look-fors and contrasting answers. Included one item per fact, the private help request and a valuing reason. |
| s14.md:56,64,68 (as found) | FIRM | Marking and response | A teacher could neither assign a repair from the blank register nor return actionable feedback on day 60. The materials and time were unspecified. | Added errors A to E, the record, marking time, fresh repair tasks, a four-minute private response and paper supplies for a class of 30. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: In scope-and-sequence.md line 60, replace the claim that every assumed row was used the previous year with “Grade 4 unit 14 also retrieves grade 2's optional bodies-grow idea. Give its one-sentence bridge to everyone on day 57.” In UNIT-PLAN.md field 4 and its readiness rule, recognize this named sensitive-to-sensitive bridge as retrieval when rendering field 4. Keep the course days and progression links. For the shared renderer, change the practice-code label for this unit to “Practiced here. Owned and assessed in unit 10” for NHES.S4.5.3 and the same wording with unit 12 for NHES.S4.5.4. The frame and ledger already give the right placements.

For the layers below: none.

Checked:

- Section 14.1 spans days 57 and 58, weeks 27 and 28. Compared every day-list cell against the ledger, including school days 283 and 288, kinds, goals, codes and notes. Day 58 is the only unit assessment. Day 59 excludes this unit. Day 60 holds its private response.
- Checked g4-sh-body-changes and its three one-hop rows, both NHES codes and HECAT.SH.HBO1. Checked health STANDARD.md, APPROACH.md, the health lens and UNIT-PLAN.md. No band DEFAULTS.md is present.
- Checked the original scenarios, factual keys and timing against the American Academy of Pediatrics pages dated May 22, 2015 and September 11, 2025, and checked the grade-span content against the CDC HECAT 2021 Sexual Health module, SH-4. The links are in field 10.
- Day 57 uses 5 + 6 + 4 + 7 + 3 + 5 = 30 minutes with 15 pairs working simultaneously. Day 58 uses 5 + 2 + 18 + 3 + 2 = 30 minutes. Marking 30 sheets at 2 minutes each takes 60 minutes after class.
- First unitplan.py check: s14.md lines 25, 26, 27, 28 and 31 had writer prompts, followed by 16 more. Line 108 lacked the Spanish note, and exit-kind reported a missing goal map. The final check printed PASS for s14.md and no unit 14 section-file finding.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. First page and fields 2 and 9 now carry the removal, privacy, disclosure and bilingual family instructions.
2. Fields 2 and 10 teach and source the facts and carry the help-steps through an unaided attempt before the check.
3. The header and fields 3 and 4 locate the unit, supply the five-minute opener and name the later return.
4. Field 5 supplies the daily exit, goal map, five check items, keys and access routes.
5. Fields 6 to 8 connect errors to materials, private marking and one repair on day 60.

unitplan.py check: 0 failures on s14.md. Result after fixes: FAIL. The two conflicts in the generated view remain.
<!-- read-hashes {"unit:health-grades-3-to-5:14": {"docs/courses/health-grades-3-to-5/s14.md": "a7c4d55b468af2b2"}} -->
