STATUS: FAIL
Line: unit health-grades-k-to-2 4

I read Helpers and choices in full, both as stored and with its generated facts, against the kindergarten frame, scope and sequence, days 19 to 24 and the health progression. As found, the six day rows matched, but the starter gave a teacher no rehearsal, usable assessment, response plan or family note. Seven faults were repairable in the plan. Two errors persist in the facts a reader sees alongside it. They misidentify the time available for the assessment and the owner of the I-statement. References marked “starter” use the stored file's original line numbers. “Rendered” refers to the final plan with facts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:68 (rendered) | FIRM | Assessment time | The generated instruction gives the check items five minutes. Day 24's note assigns the last five minutes to response. The repaired plan needs 19 minutes of read-aloud and individual response before tally and reteaching. | In the shared facts generator, distinguish assessment time from response time. For day 24 print “30 minutes total, including the last five for response.” |
| s04.md:21,72 (rendered) | FIRM | Ownership | The generated facts include k-meh-feeling-words among Unit 4's owned skills and flag NHES.S4.2.1 as owned without an assessment day here. Frame rows 3 and 4 and day 20's retrieval cell assign the row and its assessment to Unit 3. | Parse the health frame's Year column when reading Skills and Owned standards. Show the five Unit 4 skills, list the I-statement under earlier rows used again, and remove NHES.S4.2.1 from the Unit 4 assessment-gap list. |
| s04.md:10 (starter) | FIRM | Skill ladder | Fields 2 and 3 stop at instructions to the writer. They give no modeled steps, supported rehearsal, withdrawal or handoff that could prepare children for the independent check. | Supply the garden model, day 20 partner ask, day 21 choice model, day 23 unaided practice, and the returns under both Unit 5 paths. |
| s04.md:32,48 (starter) | FIRM | Retrieval and exits | Day 20 has no prompt or response to a miss. There is no exit task for any teaching day. | Write the five-minute I-statement retrieval and retry. Give each day 19 to 23 a new exit with an observable answer and a different practice task. |
| s04.md:41 (starter) | FIRM | Assessment | The assessment table names two codes but contains no items or keys. A teacher cannot collect the evidence specified for day 24. | Add independent pictured helper/sign and choice items, the gear, medicine, smoke and norm applications, and a reason-scored valuing task. Supply samples, look-fors, access options and section 4.1 ownership. |
| s04.md:54,62 (starter) | FIRM | Marking and response | There is no key for likely errors, record rule or feasible way to pick the step for the final five minutes. | Give each error a letter and repair. Tally the helper and choice responses from 30 detachable strips in four minutes. Score the remaining work after class and return to the remaining groups on day 28. |
| s04.md:66 (starter) | FIRM | Safe practice and materials | The copied notes set restrictions, but the materials field gives no way for 30 students to practice the buckle with the one helmet and doll or to complete an accessible private check. | Rotate children through the doll station during pair picture work. Specify the all-paper materials, picture-only hazards, alternative response modes and the limit of a paper-only demonstration. |
| s04.md:70 (starter) | FIRM | Family access | The required home task is missing in both languages. The family-note field gives no outline, opt-out route or supervised alternative for the upcoming sensitive unit. | Add the day 19 English and Spanish home task with a school-adult option. Specify the separate day 23 advance mailing for Unit 5, its timing on a twice-weekly calendar, and the leave-out and disclosure procedures. |
| s04.md:74 (starter) | FIRM | Health evidence | The dated source field is empty. The copied day 23 note defers the national norm's source year, so the reader cannot identify the population or year underlying the message for children. | Cite the 2022 US adult survey summarized by CDC in 2024. Source the injury, medicine and exposure facts, document the HECAT span read and preserve the two outstanding browser checks. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: The lead can resolve both outstanding findings in the shared facts generator. In scripts/unit_skeleton.py, recognize the health frame's “# / Year / Unit and compelling question” layout in unit_table() and use the frame's named ownership columns. In the field 5 time block, associate minutes with the activity named in the assessment-day note. Preserve the frame, progression and day 24 row as written.

For the layers below: none.

Checked:

- Compared the six day-list rows word for word with days.csv. Checked section, kinds, school days, codes, skills, assessment and retrieval flags, and the day 20 and 23 self-checks. The course has no separate readiness check here.
- Read the relevant frame and scope rows, the Unit 3 handoff, the Unit 5 leave-out and shorter paths, the SEL calendar, days 27 and 28, and the one-hop progression handoffs. Checked the named NHES and HECAT codes against the supplied standards files.
- Applied the health standard, lens, approach and unit fields. Checked the independent exits and fair items against their practice, keys, access options, safety controls, two trust signs and the limit of decision step 1. This course has no DEFAULTS.md.
- Checked the federal PreK to 2 module entries and the dated sources cited in field 10. The prior 403s for federal car-seat and Poison Help pages retain “browser check.” The unit's expert and safety reads are separate.
- Checked day 22's 30 buckle turns at 20 seconds each and day 24's budget of 2 + 8 + 11 + 4 + 5 = 30 minutes. Day 24's five response minutes are counted once.
- Initial unitplan.py lines for s04.md (rendered numbering): 29, 30, 31, 32 and 35 each said “TODO(writer) left.” Line 36 reported 17 more. Line 109 reported the missing Spanish note. The checker printed “FAIL docs/courses/health-grades-k-to-2/s04.md (7)” and separately “FAIL exit-kind” for the missing Goal map. After fixes it printed “PASS docs/courses/health-grades-k-to-2/s04.md”. Neither run named a Unit 4 section file.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 3 now teach, rehearse and withdraw the pictured steps and identify when they return.
2. Field 4 supplies the retrieval and retry. Field 5 gives all five teaching days a goal-matched exit.
3. Field 5 now supplies the day 24 items, keys, sample answers and accommodations.
4. Fields 6 and 7 map likely errors to repairs and allocate marking and response time.
5. Field 8 now specifies materials, a doll-only buckle rotation and the paper path.
6. Field 9 now supplies both languages, an accessible home task and the advance notice for Unit 5.
7. Field 10 now dates and sources the decision facts and leaves the outstanding browser checks visible.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL. The generated facts still contradict the ledger and frame.
<!-- read-hashes {"unit:health-grades-k-to-2:4": {"docs/courses/health-grades-k-to-2/s04.md": "0649b3c46a74afe0"}} -->
