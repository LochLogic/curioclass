STATUS: PASS
Line: unit physical-education-grades-3-to-5 3

Read the grade 3 unit plan with the generated facts, the frame, the scope and sequence, the day ledger, the prerequisite and downstream progression rows, the standards and the physical education guidance. The revised plan supports the in-place landing, balance and roll outcomes. It places written roll feedback before the day 30 revision and observation, then scores that evidence on day 31.

| File and line | FIRM or SOFT | Kind | What was wrong | Exact fix |
|---|---|---|---|---|
| s03.md:48 | FIRM | Assessment alignment | The direction to change bases could be satisfied by moving from one foot to two feet, without balancing on a different type of body part. | Ask for another supporting body part in the low partner balance and require it in the teacher's look-fors. |
| s03.md:43 | FIRM | Assessment timing | Giving each child roll feedback and a separate revision in the same moving block was underspecified on the 25-minute combined path, which leaves six minutes for roll practice after landings. | Reserve eight minutes on day 29 for a written cue for each child. Use the day 30 practice attempt for revision, save separate observations from its closure, and score them on day 31. |

Counts: 2 FIRM found and fixed, 0 FIRM remaining, 0 SOFT.

For the layer above: The frame and ledger agree on the placement of the unit. The generated facts view is misleading in two places. The frame's Models carried table includes unit 3 under cue-words, while the generated view says the frame names no model. The frame's unit 1 and 3 rows and the day 31 ledger note place SHAPE.S3.5.4 in review, while the generated view calls it begun here and owned later. Have the facts renderer carry cue-words and distinguish reviewed codes from codes begun before their owner unit. The written plan follows the frame and ledger.

For the layers below: None.

Checked:

- Confirmed the scope and sequence was green and unit 3 open. Checked the day list against the generated table and verified UTF-8 with LF.
- Traced day 23 retrieval to grade 2 unit 15 and checked the course-level returns on days 44 and 64 and grade 4 handoffs on days 126 and 135. Read unit 2's plan and day 22 ledger for the prior routine. A built day 22 page was unavailable.
- Checked each prompt, cue, sample and response. The day 31 observation arithmetic allows three pairs at 55 seconds plus 15 seconds per group, across five groups. Day 30 allows five groups of six at 12 seconds each, plus two minutes of transition and access time.
- Checked mat inspection, clearances, permission for the incline, noncontact partner work, restricted-movement alternatives and heat controls against the cited guidance. The error examples are from memory. No plan fact remains marked browser check. Classroom timing, local space and equipment are untested.
- `python -X utf8 scripts/check_safety.py` printed “safety scan: all tools clean.” The runner owns the course gate.

Not checked: section plans, day pages, item files.

The read found 2 FIRM. Both were fixed and rechecked as shown above.
`unitplan.py check`: 0 failures on s03.md. The course command also reported the in-progress s04.md starter. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:3": {"docs/courses/physical-education-grades-3-to-5/s03.md": "6edeb08e29173464"}} -->
