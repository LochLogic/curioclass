STATUS: FAIL
Line: unit health-grades-6-to-8 8

I read s08.md in full with its rendered facts, the unit's grade 6 frame and scope entries, days 37 to 41, the three placed progression rows and their immediate handoffs. The five day rows were accurate. The teaching, assessment and family fields still contained 25 writer-placeholder lines, so the plan as found could not be taught or marked. Six local faults were repaired. Two contradictions in the layers above still prevent a pass. Unit-plan line numbers in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:75 | FIRM | Privacy and family notices | The day notes require a private self-check, a bilingual home task and two advance notices. The family field has no task or usable instructions for sending the notices. | Add the English and Spanish character task for day 37, direct the day 38 and 41 notices to the decision-maker, and keep personal sheets out of the class record. |
| s08.md:10 | FIRM | Skill and factual basis | The plan has no opening case, modeled steps, partner rehearsal, independent application, dated decision fact or verifiable source for it. | Teach the goal steps on the day 39 card, rehearse choosing who acts, withdraw the card before day 40, and ground the access fact in the 2018 physical activity guidelines, p. 97. |
| s08.md:35 | FIRM | Prerequisite evidence | Three grade 5 prompts and their repairs are missing. The PE handoff is also printed as if it needed a second health retrieval on day 37. | Supply habit practice on day 37, goal reflection on day 38 and tracking on day 39, with same-day repair. Put the PE retrieval in the outgoing handoff. |
| s08.md:47 | FIRM | End-of-unit assessment and exits | All three indicator rows are empty. There is no new case, facts-in-use or valuing item, scoring evidence or teaching-day goal map. | Write the two unseen cases, five items owned by 8.1, their look-fors and contrasting answers, and four independent exits with keys. |
| s08.md:59 | FIRM | Marking and response | Error A is empty. The teacher has no way to allocate a response within day 41, or decide what to rehearse with 30 students. | Define A to D, mark first slips while students finish, assign a fresh case from the class record, and budget class time and after-class marking separately. Name the paper supplies. |
| s08.md:5 | FIRM | Schedule and handoffs | The header says about one meeting per week, whereas the scope specifies three every two weeks. Field 3 leaves the prior and later uses blank. | Restore the unit name and meeting rhythm. Place the prior log and goal steps, PE and SEL handoffs, day 47 check and grade 7 returns. |
| frame.md:341 | FIRM | Day kinds | The unit row calls day 38 Application and day 39 Fluency. The ledger calls both Understanding, and the scope explicitly makes day 39 first teaching. A single day list cannot match both. | In the frame's unit 8 row, label relative days 2 and 3 Understanding. Retain the private application and pair rehearsal within those periods, consistent with the frame's first-teaching rule. |
| data/progressions/health.csv:130 | FIRM | Mathematics prerequisite | The placed row specifies work after grade 6 statistics. Health uses the log on school day 124. The frame places math statistics on school days 142 to 157. | With owner approval, replace the cross-subject cell with the wording already proposed in frame.md:483, allowing counts when math comes later. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: In frame.md:341 change “Day 2 (Application)” and “Day 3 (Fluency)” to “Day 2 (Understanding)” and “Day 3 (Understanding)”. In data/progressions/health.csv:130, change the cross_subject value for g6-pa-habits-supports-barriers to “math:6.SP.B.5 (summarize a behavior log; health reads counts only when math is later)”. The latter is the frame's existing owner call. Both changes remain outstanding.

For the layers below: none.

Checked:

- Day span, section 8.1 ownership, day kinds, skills, indicator ids, retrieval, the end assessment and day 47 sampling. All five stored day rows match the six printed days.csv columns word for word.
- The three grade 5 prerequisites and grade 7 receiving rows, the PE and SEL seams, the skill card on day 39, and unaided work on days 40 and 41.
- NHES.S7.8.1, NHES.S6.8.1 and NHES.S6.8.2 and the named HECAT personal health and activity outcomes. The access fact is supported by chapter 8 of the 2018 federal guidelines. All log counts belong to fictional cases.
- Private personal work, character alternatives, accessible movement, safe goals, switching cases, private help, disclosure steps and the English and Spanish task and advance-notice routes. The band's DEFAULTS.md is absent. The health lens is present.
- Four exits and five check items, including one facts-in-use item and a separate valuing item. Each has a teacher look-for and two answers. The assessment uses two reserved cases. Day 41 budgets 3 + 7 + 18 + 4 + 10 + 3 = 45 minutes. Thirty first slips at 30 seconds each use 15 of the 18 independent minutes. The remaining marking is budgeted at 60 minutes after class.
- Before repair, unitplan.py reported writer markers on rendered s08.md lines 27, 28, 29, 30 and 33, with 20 more summarized at line 34, a missing Spanish note at line 118, and a missing goal map. After repair it printed `PASS docs/courses/health-grades-6-to-8/s08.md`. No u08 section-file lines appeared.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 9 now separate private self-assessment from character evidence and provide the unit 8 home task and both advance-notice routes.
2. Fields 2 and 10 now supply the teaching sequence, objectives, behavior outcomes, access fact and dated source.
3. Field 4 now gives all three retrieval prompts, expected evidence and same-day repairs.
4. Field 5 now gives the two unseen cases, five scored items, four exits and goal map.
5. Fields 6 to 8 now give error groups, a timed response, marking arithmetic and a paper path.
6. The header and field 3 now give the correct meeting rhythm and named handoffs.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-6-to-8:8": {"docs/courses/health-grades-6-to-8/s08.md": "921a7c911a1aa015"}} -->
