STATUS: FAIL
Line: unit social-and-emotional-learning-grades-6-to-8 12

The cold read found a starter skeleton for grade 7's A shared plan. Its nine day rows matched the ledger, but a teacher had no prompts, assessment, keys or response plan. Six faults were fixed against the frame, scope, progression, SEL guidance and the facts rendered for s12.md. The full schedule now places the five written items on day 127 and response on day 128. The once-weekly schedule still requires the teacher to form response groups immediately after 30 students finish the written check.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:188 and frame.md:215 | FIRM | Short-path marking time | The 12-minute check runs directly into 8 minutes of response. Each of 30 students produces three unit answers, two earlier samples and five Application parts. Even with all papers available from the start, 720 seconds divided by 300 judgments is 2.4 seconds to read, judge and record each. The final answers arrive when reteaching must begin. | Permit the 17-minute opening/check and 13-minute response/close to take place on opposite sides of a teacher marking period on the same day. Budget 45 teacher minutes for this unit at 90 seconds per page. |
| s12.md:79 (as found) | FIRM | Project and disclosure safety | The day list mentioned supervision and reporting, but the operative teacher notes were blank. They gave no home disclosure route or procedure for consulting the two groups safely. | Arrange one supervised on-campus visit, ask about the proposal only, keep role-play cases invented and specify the school, counselor and home reporting routes. |
| s12.md:1 and s12.md:11 (as found) | FIRM | Skill ladder and handoffs | The title repeated “Unit 12.” The plan gave no model, partner turns or first unaided use for its eight skills. A teacher could not tell how an earlier card changes at grade 7 or how to bridge omitted unit 5. | Use the frame title, name the sections, model and rehearse their steps, withdraw cards on 120/123/126 and give the bridge and return days. |
| s12.md:36 (as found) | FIRM | Retrieval | All nine opening prompts and repairs were placeholders. The assigned grade 6 retrievals in three, three and two parts could not be given. | Supply one scenario per opening, its named row or rows, keyed responses and a model for the missed step, within five minutes. |
| s12.md:48 (as found) | FIRM | Assessment and daily evidence | There was no year-end page, watched task, key or exit map. Neither the daily evidence nor the course-level evidence could be taken. | Supply five unseen written items with owners, an individual ask-and-change turn for each partner, a nine-row goal map, and keyed exits with look-fors and contrasting responses. |
| s12.md:58 and s12.md:66 (as found) | FIRM | Marking and response | The only error was an empty letter. The plan allocated no minutes to the class consultation, observations, marking or targeted response. | Add step-specific errors and repairs, split 15 watched pairs across days 126/127, time marking separately and place the full-path response on 128. |
| s12.md:74 (as found) | FIRM | Family notice and leave-out | Neither language told families what the unit teaches, what to practice, or which grade 7 skills a school would omit. | Supply English and Spanish notes with the cue, dependent-step timeline activity and all eight leave-out IDs. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: In frame.md, “Course-level checks,” and scope-and-sequence.md, “Shorter path,” add the following exception: “For grade 7's once-weekly year-end check, use 17 student minutes for opening and assessment and 13 for response and close later that school day. Allow the teacher a marking period between the two blocks (about 45 minutes for 30 pages).” This keeps the assessed steps and 30 student minutes. The scheduling decision remains with the lead.
For the layers below: none.

Checked:

- Read s12.md in full and with plan_facts.py, the unit and check placements, relevant seams, card names, cross-subject links, the subject standard, approach, lens and common unit fields. No course DEFAULTS.md was present.
- Checked the eight grade 7 progression rows and their grade 6 and grade 8 links, and only the named standards codes. The cases are original. Field 10 distinguishes local sources, invented material and untried timings.
- Compared each day-list cell with days.csv. All nine rows match verbatim. The header's school days 135 to 155 are within grade 7. The CSV's 295 to 315 are cumulative across the band.
- Verified the section owners and evidence days. For RD3, day 126 requires “each student writes one view of the cause and the solution they would test,” and the scope requires this “before the class chooses.” The keyed individual slip precedes that choice. Only SA4 and RS5 reach back on the year-end page.
- Checked the timings for 30 students. Six pairs at 75 seconds take 7:30 on day 126. The other nine take 11:15 on day 127 while classmates write. Each student has at least 18:45 of the 20-minute work block for the written page. These are planning estimates.
- The initial unitplan.py check named s12.md at rendered lines 11, 36, 37, 38 and 39 for writer markers, line 42 for 23 additional markers, and line 127 for the missing Spanish note. It also reported the missing field 5 goal map. The final check printed `PASS docs/courses/social-and-emotional-learning-grades-6-to-8/s12.md` and no u12 section-file diagnostics.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Fields 7, 8 and 10 now give the supervised visit, supplies, privacy and disclosure procedures.
2. The header and fields 2 and 3 now name the unit and sections, model the skills, withdraw the cards and place the handoffs.
3. Field 4 now gives executable retrievals and repairs for days 118 through 126.
4. Field 5 now gives the year-end assessment, role slips, samples, access options and every teaching day's exit.
5. Fields 5 through 7 now allocate observations, marking and response and connect errors to repairs on day 128.
6. Field 9 now gives both family notes and all eight leave-out IDs.

unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL. The short-path marking interval needs a frame and scope decision.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:12": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s12.md": "cdae9a0fe9ff1d1e"}} -->
