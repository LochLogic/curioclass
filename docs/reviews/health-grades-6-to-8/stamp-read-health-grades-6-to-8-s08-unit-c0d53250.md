STATUS: FAIL
Line: unit health-grades-6-to-8 8

I read s08.md with its rendered facts, the frame, scope and sequence, all five unit ledger rows, the three owned progression rows and their immediate handoffs. The initial read found four faults in the unit and two conflicts in the layers above. The unit now teaches the full log-reading goal, tests the choice of goal form on a fresh case, elicits the goal steps independently on the application day and lets the teacher record partial evidence accurately. The two upstream conflicts still prevent a pass.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:341, days.csv:39 and 40, s08.md:3 | FIRM | Day kinds | The frame calls course days 38 and 39 Application and Fluency. The ledger calls both Understanding. The scope expressly identifies day 39 as first teaching. The unit cannot reproduce both sets of kinds. | In the frame's unit 8 row, label its second and third days Understanding, consistent with the frame's first-teaching rule at line 77. Retain the private application and paired rehearsal within those days. |
| data/progressions/health.csv:130, frame.md:397, s08.md:22 | FIRM | Math prerequisite | The rendered progression fact places the log after grade 6 statistics. Health reads the log on school day 124. Math unit 8 starts on school day 142. | Adopt the wording already proposed at frame.md:481 to 483 for the progression row. Keep counts, tallying and the most common outcome in the health plan. |
| s08.md:50 and 85 | FIRM | Scoring and response | Item 3 assigned C to a blanket preference for groups, although C means treating another person's presence as a reason to choose a group. The first-slip record required a letter or a tick even for a partly correct answer such as “with help” with no explanation. Neither entry describes that answer. | Give a C example based on other crew members being present. Record the performance level, use a letter only when the response shows that error, and cue a retry of a missing part on the new case. |
| s08.md:8 | FIRM | Day 37 teaching | The ledger calls for time, access, friends, weather and cost in the log. The practice log gave students no entry from which to infer a time or cost barrier. Cost appeared on the exit. | Give Kit two distinct indoor alternatives on the rainy days. One starts too late and the other charges a fee Kit cannot pay. Have pairs compare the entries after tallying the outcomes. |
| s08.md:16 and 69 | FIRM | Reused answer | The teaching plan classified handwashing before snack as independent, then the exit credited the same decision for handwashing before a picnic. A student could repeat the worked answer without deciding who had to act. | Reserve a different decision for the exit. Jae wants company on the walk to school and the two walkers usually leave at different times. Score the form against their roles. |
| s08.md:14, 61 and 70 | FIRM | Application evidence | The day 40 exit accepted a goal, form and access reason as complete. The health approach requires independent use of the steps on the application exit. The original meets answer gave neither a backup nor a check. | Have students write one plan for the new class. The look-for and example include who can act, an accessible backup and a way to check whether the break happened. |
| s08.md:50 | SOFT | Prompt wording | Item 3 implied a reason with “given who can do what,” while the key required one. | Ask the student to use the crew's roles to explain the choice. Applied with the scoring fix. |
| s08.md:68 | SOFT | Exit cue | Jules explicitly wishes for a pause from the tablet, so the day 38 exit nearly supplies its goal area. | Leave the observation about tired eyes after long drawing sessions and omit the stated wish. |
| s08.md:52 | SOFT | Valuing evidence | Val's earlier goal-form answer can supply the same room request and reason on item 5. | Give the valuing item a different access decision, such as choosing a site for an outdoor event, and continue to score the reason alone. |

Counts: 6 FIRM, 3 SOFT.

For the layer above: In docs/courses/health-grades-6-to-8/frame.md:341, change the unit 8 day 2 and day 3 kind labels to Understanding. In data/progressions/health.csv:130, change the cross_subject cell for g6-pa-habits-supports-barriers to “math:6.SP.B.5 (summarize a behavior log; health reads counts only when math is later)”, as proposed in the frame. The progression change requires the owner's decision.

For the layers below: none.

Checked:

- Section 8.1 owns days 37 to 41 and all five assessment items. Compared each printed day, school day, kind, goal, code list and note with days.csv. All five rows match word for word. Retrieved rows fall on days 37, 38 and 39. Day 41 is the end check. Day 47 samples all three unit indicators again.
- Traced the grade 5 to 7 progression links and the PE, SEL and math handoffs. Checked the three NHES actions and six named HECAT outcomes against their local entries. The goal card returns on day 39 and comes away for days 40 and 41. Reviewed the knowing, valuing and doing objectives, practice, feedback, exits, look-fors, sample answers and error responses.
- Checked the fictional option, private self-checks, movement access, safe goal limits, disclosure response, bilingual home task and advance notices. The unit 9 note goes on day 38 and the unit 10 note on day 41, with their respective leave-out routes.
- Checked the access fact against the CDC's 2025 guidance after the linked 2018 PDF did not open. The sensitivity toolkit supports the body-respect reference on printed p. 3. The unit identifies its separate dated expert read as still due. [CDC access guidance](https://www.cdc.gov/physical-activity/php/strategies/access-to-places.html) and [Educator and School Staff Toolkit](https://www.nationaleatingdisorders.org/wp-content/uploads/2026/06/EducatorToolkit2026.pdf)
- The day 41 allocations total 45 minutes (3 + 7 + 18 + 4 + 10 + 3) and 40 minutes (2 + 6 + 16 + 4 + 9 + 3). Thirty first slips at 30 seconds each take 15 minutes inside the 18- or 16-minute independent block. The other four responses take 30 × 2 = 60 minutes after class.
- Before and after the fixes the checker printed `PASS docs/courses/health-grades-6-to-8/s08.md`. It printed no unit 8 section-file lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 and field 7 now distinguish a partial answer from error C and route each to an appropriate retry.
2. Field 2 now teaches time and cost from separate entries before the day 37 exit.
3. Field 5 gives day 39 a fresh decision about coordinating with another walker.
4. Fields 2 and 5 make the day 40 choice of form explicit and require a complete independent plan on the exit.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:health-grades-6-to-8:8": {"docs/courses/health-grades-6-to-8/s08.md": "c0d532503c89954f"}} -->
