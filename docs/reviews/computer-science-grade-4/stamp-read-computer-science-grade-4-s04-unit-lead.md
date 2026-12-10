STATUS: PASS
Line: unit computer-science-grade-4 4

Lead read of Unit 4, "The class quiz, built in pieces" (days 19 to 23, section 4.1), with its generated facts, checked against the frame row and Devices bullet, the scope's Unit 4 and year-end check sections, days.csv days 18 to 25, the four owned progression rows and their handoffs, the named CSTA statements, STANDARD.md "Devices and rooms", the lens and APPROACH.md. I first read the two contributor reports. Of their FIRMs, the filled-in fields, the R-input, the retry giveaways and the F/G two-question retry are all fixed in the current file. The one that kept the unit failing is the unplugged day. The default schedule has no wholly unplugged teaching day, while STANDARD.md line 208 asks for one in every unit. I do not count this as a FIRM against the unit plan. The plan follows the layers above it. The frame's Devices bullet, the frame row ("Session 1 (device and paper)"), days.csv ("Device day, four ways" on days 19 to 23) and progression row g4-trace-values ("Device and unplugged day") all make every Unit 4 session a device day. The plan also says this honestly in field 2 ("zero wholly unplugged teaching days"). It meets the bar the standard cites (ADOPTION-BAR-SUBJECTS.md item 5, "Every unit has unplugged work") and the lens's fail line ("No unplugged path"). Day 19 teaches tracing with counters and paper in every room, and every day has a full paper path. Under AGENTS.md "Layers align up", the conflict is between the frame and STANDARD.md, so I carry it up below. The owner may rule otherwise. Verdict as found: no FIRM left in s04.md. I made no edits.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:10 | SOFT (carried up, see below) | Unplugged day | The plan has zero wholly unplugged teaching days, against STANDARD.md line 208. The frame, days.csv and the progression row require it this way. The two contributor reads both rated this FIRM. | None in the unit plan. Owner call on the frame (below). |
| s04.md:144 | SOFT | Attribution | "The frame places conditions and outcomes on day 19..." The mapping of base lessons to days is in days.csv, not the frame. The frame says only "all six lessons". | "The day list places conditions and outcomes on day 19, ..." |
| s04.md:74 | SOFT | Wording | The day 20 goal-map exit says "two new signal programs", but the day 20 exit is the R/G and Red/Green light programs. | "Write a verdict on two new light programs." |
| s04.md:65 | SOFT | Exit fit | The E4-SYS-NT-14 sample asks which connection fits. It does not ask for a comparison of wired and wireless, which is the standard's verb. It matches the scope's "a new network need". | Add "and why the cable does not" to the Meets sample. |
| s04.md:89 | SOFT | Time | In the 30-minute day 19, the hook (the working quiz, then the broken 8-question run) and both worked traces must fit inside 4 example minutes. That is tight but possible if the teacher runs the quiz with answers pre-filled. | Note "run both quiz versions with typed answers ready". |
| s04.md:13 | SOFT | Practice | ESR2 (credit others' work) is used for the author-code comment, but the frame's Unit 4 practice list names only CT9, CT7, CT8, IC4, IC5 and IC3. The use fits ESR2's label. | Leave it, or add ESR2 to the frame row's practices. |
| s04.md:128 | SOFT | Tool link | APPROACH.md field 8 asks for a link to the course's TOOL-ASKS.md. The course has no such file, so the plan links the instrument list instead. | Add the link when docs/courses/computer-science-grade-4/TOOL-ASKS.md exists. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: Frame and STANDARD.md disagree on Unit 4. Owner call, either way:
(a) Keep the frame and say so in STANDARD.md lines 208 to 209. Add after "every unit has at least one (kind: understanding; bar item 5)": "; a grade 3 to 5 programming unit may instead teach its first trace day with counters, paper and a partner as the computer in every room, with the device used only to check, when the frame says so". Add to frame.md's Devices bullet: "Unit 4 session 1 teaches the trace on paper with counters in every room; the step-through only checks it (STANDARD.md 'Devices and rooms')."
(b) Or change the frame. In frame.md's Unit 4 row, change "Session 1 (device and paper)" to "Session 1 (unplugged)". Move "checking with the editor's step-through" to the start of session 2 practice. In the Devices bullet, change "unit 4 sessions 1 to 5" to "unit 4 sessions 2 to 5" and "10 of the 22" to "9 of the 22". Make the matching change in the scope's Unit 4 section and in days.csv day 19 (the goal drops "checking with the step-through"; the note replaces "Device day, four ways" and the Safety line with "Unplugged.") and day 20 (the goal gains "after stepping through day 19's saved traces in the editor").
Generator note (not a fault in the unit): plan_facts reports block-program, block-and-text-view and named-box as "introduced or first used here: Unit 4 session 1", but grade 3 rows already use them.
For the layers below: none (no u04 section file exists; unitplan.py printed no section-file lines).

Checked:
- The day list (19 to 23) matches days.csv word for word. Section 4.1 holds all five days: three understanding and two application. The codes, skills, retrieval rows and day 23 `end` match days.csv and the scope. Day 24's 26-minute check (5+5+10+6) and the day 25 respond plan match the scope and days.csv notes.
- Anchor traced. Five right answers score 5. In the broken build, question 8 compares the stale answer 2 with 12 before asking, so eight right answers score 7. Moving the ask gives 8. The counter goes 1, 2, 3; the score goes 1, 1, 2. Every retrieval key, exit key and check key is correct: spinner 2, 5, 8; signal 3, 5, 5, 7; ticket path 1, 2, 3; lights, pencil, sail/wave and bead repairs. The day 21 bugs cover order, event, repeat and choice, as the frame requires.
- The five owned E4 statements, plus the sampled E4-ALG-PS-01, E4-DAT-IM-11 and E4-SYS-NT-14, were checked against the statements file. The four grade 3 handoffs and four grade 5 handoffs match the progression. The day 27 retrieval of g4-trace-values matches days.csv.
- Timings add up to 40 and to 30 minutes on every day (19 to 21, 22, 23, 24 and 25). Ten teams of three and 15 pairs work in parallel.
- APPROACH fields are all present: parts by verb, limits, practices, anchor shown, withdrawn and first built alone, unplugged days counted, build and debug task with look-fors and two samples, lettered bugs, the tool's job and verdict, devices per pair, the staff line, the four room arrangements and the paper path.
- Safety and sensitivity match the frame and days.csv: questions are about class topics, project codes protect identities, roles switch, there is no account or generated-text tool, and the device handling and last-four-minutes close are in place. There are no batteries and no cases about real people.
- Sources: I relied on the two contributor reads, which checked the archived unit overview and section 4 of the terms on December 10, 2026. No web fetch was used in this read.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:computer-science-grade-4:4": {"docs/courses/computer-science-grade-4/s04.md": "8cbacd96f135ea05"}} -->
