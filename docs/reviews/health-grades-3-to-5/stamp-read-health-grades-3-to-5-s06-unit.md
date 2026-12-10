STATUS: FAIL
Line: unit health-grades-3-to-5 6

I read the full unit 6 plan with its generated facts, the frame and scope entries, both ledger days, the progression handoffs and the health planning requirements. The two day rows were accurate. As found, the starter had no usable assessment or bilingual family note and denied the day 25 retrieval. Seven hard faults were fixed in s06.md. The generated standards block still contradicts the frame about when the indicators are taught and owned.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:1, :64 (as found) | FIRM | Sensitive unit | The first page lacked the leave-out notice. The family field had no note a family could use before this optional unit. | Identify the body-safety unit, give the unit 4 substitution and write both day 23 notes with preview, decision and private opt-out routes. |
| s06.md:38 (as found) | FIRM | Assessment | A writer prompt occupied the only item row. There was no way to perform or judge the skill, apply each fact, judge a reason or use a day 25 exit. | Give section 6.1 one telling task, three facts-in-use items and one valuing item across two unseen cases. Supply look-fors, paired samples, an independent day 25 exit and its goal map. |
| s06.md:10 (as found) | FIRM | Skill instruction | No model, cases or written rehearsal taught the skill before the check. No card withdrawal or paper materials were specified. | Model the help-steps on Luz's online picture request, rehearse Kit's telling line, give feedback and withdraw the card before the final practice turn. Specify the print materials. |
| s06.md:12 (field 2, generated view lines 17 and 18 after fixes) | FIRM | Indicator ownership | The facts label NHES.S3.5.1 as begun here and owned later. Unit 3 already owns it. They also label NHES.S4.5.4 as begun here, although unit 4 already practices it. | Render S3.5.1 as practiced here and owned in unit 3. Render S4.5.4 as practiced here after unit 4, owned in grade 4 unit 12. The stored prose gives the owners. The generated block needs a shared fix. |
| s06.md:26 (as found) | FIRM | Retrieval | Field 4 said no retrieval although day 25 names g2-v-body-safety and reserves five minutes. | Restore the five-minute bridge from grade 2 unit 16, with a fictional prompt, two sample answers and a move for a missed step. |
| s06.md:21 (as found) | FIRM | Progression handoff | No handoff distinguished optional body-safety learning from the core skills the class could rely on. | Name units 3 and 4 as sources of the steps, the optional grade 2 bridge and its grade 4 return on days 55 and 56. |
| s06.md:48, :56 (as found) | FIRM | Marking and response | The blank error register and response allocation gave no way to select and return the missed step for the next lesson's exit. | Map errors A to E to private feedback, budget the practice and assessment for 30 children, and place one retry on an ordinary school case at the day 27 exit. |
| s06.md:68 (as found) | FIRM | Source support | No dated source tied the decision facts to grade 3 or supported the online example. The sensitivity field was empty. | Cite the HECAT 2021 grade-band pages, the 2023 child-protection pack and the 2021 online-safety guide. Name the specific issues and family-note date for the separate sensitivity read. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: Fix the shared standards renderer in scripts/unit_skeleton.py (field 2, “begun here” at lines 1769 to 1772). Look up prior use and ownership before describing a tilde code. Unit 6 should display “practiced here, owned in unit 3” for NHES.S3.5.1 and “practiced here after unit 4, owned in grade 4 unit 12” for NHES.S4.5.4. The frame, scope, days.csv and progression already supply the correct placements.

For the layers below: none.

Checked:

- Compared both day-list rows word for word against days.csv. Verified days 25 and 26, school days 123 and 128, section 6.1, kinds, goals, codes, end-check placement and the retrieval column.
- Checked the grade 2 to 3 to 4 progression, the core-unit sources of both cards, sensitive-unit removal, the day 23 note, the day 27 return and course-level check exclusions. No cross-subject dependency applies here.
- Solved all five check prompts and the day 25 exit against their keys. Checked access, sequential presentation, samples, the valuing reason, card withdrawal, disclosure steps and the separate private self-checks.
- Checked both HECAT outcomes and NHES code lines. Checked the dated source passages in field 10. No prevalence figure is claimed. The course has no DEFAULTS.md.
- Day 25 uses 5 + 8 + 7 + 3 + 4 + 3 = 30 minutes. Day 26 uses 6 + 2 + 16 + 3 + 3 = 30 minutes. Marking is 30 sheets at 90 seconds, or 45 minutes after class. The three-minute day 27 retry is counted once.
- Initial unitplan.py output for s06.md reported writer markers at merged lines 26 to 29 and 32 to 33 (14 more summarized), missing Spanish at line 100 and a missing goal map. Final output was `PASS docs/courses/health-grades-3-to-5/s06.md`. Neither run reported a unit 6 section-file failure.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. First page and field 9 now give the leave-out route and bilingual advance note.
2. Field 5 now contains the scored practice evidence, samples, access arrangements and the teaching-day exit.
3. Fields 2, 4 and 8 now teach and rehearse the telling line with printable cases before students work unaided.
4. Field 4 now contains the day 25 retrieval and the same-day reteach.
5. Field 3 now names the strong and conditional handoffs and their dates.
6. Fields 6 and 7 now give the error groups, time budget and day 27 response.
7. Field 10 now names dated sources, the sensitivity scope and the separate expert read still due.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The generated field 2 ownership statement remains incorrect.
<!-- read-hashes {"unit:health-grades-3-to-5:6": {"docs/courses/health-grades-3-to-5/s06.md": "62473dbba9d2a162"}} -->
