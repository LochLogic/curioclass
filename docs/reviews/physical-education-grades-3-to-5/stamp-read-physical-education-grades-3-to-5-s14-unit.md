STATUS: FAIL
Line: unit physical-education-grades-3-to-5 14

The cold read covered the full Unit 14 plan with its rendered facts, the frame, scope and sequence, eight day rows, progression handoffs, four named indicators and the required PE and unit-plan guidance. As found, the day list matched the ledger word for word, but 24 writer placeholders left the teacher without a runnable plan. The repairs complete the unit-level work. The read remains FAIL because the frame and ledger assign the same retrieval to different days. Table locations refer to the files as read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:296, scope-and-sequence.md:282, days.csv:136 and 138 | FIRM | Retrieval placement | The frame says the unit opens by retrieving units 7 and 4. The scope and ledger assign unit 13 to the opening on day 135 and units 7 and 4 to day 137. Moving or duplicating that retrieval in the plan would break the ledger alignment. | Change the frame sentence as quoted under “For the layer above.” |
| s14.md:70, 74 and 78 | FIRM | Safe access | The day notes prohibit floor skills without mats but the plan gives no actual substitute for the roll or hands-down shift. The room, injury, partner, safety-source and family instructions are blank. | Use an upright turn and standing side transfer, record the adaptation, name the supervised mat conditions and restricted-movement roles, and give the safe home option in both languages. |
| s14.md:10 | FIRM | Skill progression | No demonstration, watched first try, cue withdrawal or progression to an independent routine is specified. | Model the routine on day 135, mark the first solo try, carry picture cues into practice, teach partner feedback and withdraw the cards before the changed routine on day 139. |
| s14.md:21 and 35 | FIRM | Prerequisites | Handoffs and both retrieval responses are blank. A teacher cannot identify a missing link or reteach it before use. | Name the incoming and returning skills and give both retrieval prompts, the evidence to notice and an immediate retry. Keep the two ledger dates. |
| s14.md:45 | FIRM | End-of-unit assessment | All four code rows lack items, scoring evidence and examples. The day 141 mark cannot be compared with the baseline. | Supply separate prompts for movement, cue recall, choice, strength, practice, place and conduct. Give each a look-for, meeting and missing examples, an error letter and section 14.1 ownership. |
| s14.md:52 | FIRM | Daily evidence | No goal-map row or exit exists for any of the six teaching days. | Supply a single production task for each day, a distinct practice case and observable examples for each exit. |
| s14.md:58 and 66 | FIRM | Marking and response | The empty register and response allocation give no way to watch 30 children, interpret their marks or select the day 142 task. | Budget six observed groups of five on day 141, separate after-class marking from response, map the errors to practice and include a one-child route. |
| s14.md:1 | SOFT | Identification | “Unit 14: Unit 14” omits the frame's title, and the header leaves the calendar basis implicit. | Use “Sequences and strengths” and label school days 110 to 124 within grade 4 and 270 to 284 across the band. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: In frame.md:296 replace “Opens with a retrieval task on unit 7's week-long try outside class and unit 4's favorite activity.” with “Opens with unit 13's chains and shifts. The strengths lesson on day 137 opens with unit 7's week-long try outside class and unit 4's favorite activity.” This preserves the frame's first-use rule and both ledger entries.

For the layers below: none.

Checked:

- Compared all six displayed cells on each of the eight day rows with days.csv. Checked section, kinds, skills, codes, baseline, retrieval, end check, response and the unscored carry into the grade 4 year-end check. No course-specific DEFAULTS.md was present.
- Followed both owned progression rows through their prerequisites and returns. Checked the four indicator paraphrases, shared goal steps, short path and cue withdrawal.
- Checked first teaching against assessment, all seven teacher-judged prompts and six exits, accommodations, private records and all error responses. No external game or cultural origin claim is involved.
- Checked mat access, partner spacing, no-mat replacements, medical restrictions, wet weather and heat. The unit is on dry land. The external gymnastics guide is named for the later safety read.
- Checked day 141 for 30 children: 4 minutes for equipment, 4 for the opener and warm-up, 6 × 4 minutes for the teacher station, 2 for cool-down and 1 for closure = 35. Knowledge and conduct fit the same visit. Day 142 has its own 35 minutes.
- As found, unitplan.py reported writer placeholders, a missing Spanish family note and a missing goal map on s14.md. After repairs it printed `PASS docs/courses/physical-education-grades-3-to-5/s14.md`. Neither run named a u14 section file.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 to 10 now give mat and standing options, partner and injury controls, sources and the bilingual family note.
2. Field 2 now takes the learner from a watched baseline through a changed routine to independent performance.
3. Fields 3 and 4 now give the handoffs, retrieval tasks and responses to a miss.
4. Field 5 now specifies the day 141 tasks, examples and common cue guide for the baseline and check.
5. Field 5 now maps all six teaching goals to distinct practice and exit evidence.
6. Fields 6 and 7 now connect marks to timed observation and day 142 practice. The first FIRM in the table remains with the frame owner.

unitplan.py check: 0 failures on s14.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:14": {"docs/courses/physical-education-grades-3-to-5/s14.md": "7eaa42a2ace6b9ba"}} -->
