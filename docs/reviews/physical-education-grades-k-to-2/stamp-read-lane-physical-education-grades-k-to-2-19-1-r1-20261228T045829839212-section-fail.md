STATUS: FAIL
Line: section physical-education-grades-k-to-2 19.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the work for one teacher and 30 children, including the shorter periods and both reduced-year schedules. The principal problems are the missing short-period schedule, two exit observation conflicts, insufficient time for folded practice, and the return on day 212. The section needs another writing round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u19-1.md:93-101, 103-250 | FIRM | timing | The shorter-period rule in scope-and-sequence.md:331-332 keeps every day and its closure watch in 20 to 25 minutes. Every section day totals 30 minutes. Removing the named three-minute extra leaves 27. Even allowing the warm-up to shrink to two minutes and cutting any longer cool-down to two, the nine schedules still take at least 26, 22, 24, 22, 24, 24, 24, 26 and 23 minutes respectively. All nine exceed 20. Days 204 and 211 exceed 25. This calculation already sacrifices part of several promised five-minute returns. | Supply a timed short-period version for each retained day. Preserve the observations, returns, safety changes and closure. Resolve the upper-layer conflict described below before specifying the 20-minute check and response schedules. |
| u19-1.md:240-241 | FIRM | one-adult | Six private clarifications cost 6 × 45 = 270 seconds. The five-minute opening has 30 seconds left to open folded reminders, ask the station question, see 30 individual card matches and redirect mismatches privately. The matches alone cost 30 × 3 = 90 seconds. Even borrowing the first 15 seconds of the model from d212.md:39 leaves a 45-second deficit before opening, redirection or modeling. | Make the opening eight minutes by absorbing the three-minute extra cue practice. Reserve 270 seconds for clarification, 45 for opening and choosing, 90 for checking, 60 for private redirection and 15 for grouping. Retain the full ten-minute coached circuit and eight-minute independent circuit. |
| u19-1.md:212, 263 | FIRM | timing | On the 64-session path and the year ten school days short, day 208's alternating practice must fold into 210 under s19.md:10 and scope-and-sequence.md:315. The single-lane schedule spends 6 × (5 × 12 + 20) = 480 seconds on tee turns and changes alone. The section's own alternating schedule on line 182 takes 6 × (5 × 17 + 25) = 660 seconds. The missing 180 seconds are the entire optional round. A mime and yesterday's application turn do not supply the required folded fluency practice. | On both reduced-year paths make the three extra minutes compulsory alternating practice. Print six 110-second visits with 85 seconds of work and 25 seconds for collection and change. Include the partner watch when 206 folds. Keep the closing watch intact. Give a separate allocation for a room where the cone must be moved between feeds. |
| u19-1.md:168 | FIRM | timing | The last minute must cover both players' separate placements in each of 15 pairs, the gesture showing agreement, and collection. Even one glance per placement costs 15 × 2 × 3 = 90 seconds. The preceding 60 + 2 × 90 = 240 seconds are already assigned. | Give the exit six minutes. Take 30 seconds from enactment in each of the two three-minute practice rounds. Reserve 90 seconds for viewing the 30 placements and their matching gestures, then 30 seconds for filing and collection. |
| u19-1.md:135 | FIRM | one-adult | Each reason has 45 seconds alone plus 75 seconds of scanning, exactly 120 seconds. All children explain quietly on one signal. The teacher cannot hear six simultaneous quiet explanations in different groups. Only the gestures are held. The two rounds and final two minutes also consume 2 × 120 + 120 = 360 seconds, leaving no separate time to introduce the new bay. | Give the exit seven minutes and take one minute from the last moving-pair round. Use 30 seconds to present the bay, then two 135-second rounds. In each give 45 seconds alone, scan held gestures for 60 seconds, then hear the six named children repeat or sign in sequence for five seconds each. Keep two minutes for walking, water and collection. |
| u19-1.md:228 | FIRM | timing | The 211 exit uses 60 seconds for storage, 120 for cooling down, 30 for the setting and 2 × 45 for answers. That is all 300 seconds. The second panel must remain hidden until the first response ends. Revealing it, asking its question and returning the completed pages therefore add time after the prescribed intervals. | Keep the five-minute exit. Have children settle with the folders during cool-down. Divide the final 120 seconds into 15 for the setting and first prompt, 45 for the first answer, 10 for revealing and reading the second prompt, 45 for the second answer and five for closing the folders face down. Collect the closed folders after dismissal. |
| u19-1.md:163 | SOFT | timing | The two-minute hoop retrieval asks the teacher to scan five steps from each of 30 children. That gives 120 ÷ 150 = 0.8 seconds per child per step before the story or any replay. A synchronized class response could work, but a single uninterrupted sequence gives little opportunity to notice an omitted middle step. | Give the story in 15 seconds. Call five successive holds of 18 seconds each and use the last 15 seconds to identify the step needing the first model. |
| u19-1.md:95, 182, 198 | SOFT | timing | The single-spot alternative requires parking, teacher entry, cone removal, teacher withdrawal, another clearance and eventual replacement. The ordinary 208 and 209 work intervals are already 5 × 17 = 85 and 5 × 20 = 100 seconds respectively. The optional extension adds only 180 ÷ 30 = 6 seconds per player. The plan supplies no demonstrated reset duration for that arrangement. | Give the single-spot room a separate sequence of five tee turns, a closed-lane change, then five drop turns. Specify its change time and preserve each child's feedback before the drop. Use the adjacent cleared spots where continuous alternation is required. |

Counts: 6 FIRM, 2 SOFT.

Data fixes for the lead:

- `handbacks.csv`, rows `210,212` and `211,212`. For the proposed eight-minute opening, retain one minute for the combined reminder and change the second allocation from four minutes to seven. State that six clarifications precede opening and that checking and private redirection have reserved time.
- `days.csv`, day 212. Change `opens_min` from `15` to `18` and change `opens` to `Return private reminders for eight minutes, then model changes and coach the first circuit for ten minutes.`
- Keep the existing item IDs, outcomes, assessment order and error letters.

For the layer above:

- `scope-and-sequence.md:331-332` and `s19.md:65-66` need a compatible short-period allocation. The unit check alone requires 18 minutes of rotation, three minutes of equipment work, two minutes of cooling down and two minutes of closure. That is 25 minutes before any opening activity. Even the reduced two-minute opening makes 27. The response day requires 18 minutes of practice plus five minutes of return before cooling down or closure. The lead should specify an authorized split across meetings or a longer minimum period for these protected observations. The section cannot silently omit children, assessment tasks or equipment changes.
- `s19.md:10` already requires the folded practice. Retain that requirement and explicitly allocate the full 11-minute alternating circuit on the reduced-year paths.

For the layers below:

- Carry the section timing fixes into days 205, 207, 210, 211 and 212.
- Correct day 212's picture withdrawal sequence and day 204's materials record as detailed in the days report.
- Give every affected day a workable shorter-period schedule after the lead settles the protected check and response minutes.

Checked / not checked:

- Checked all nine 30-minute schedules, the named three-minute cuts, the 20 to 25 minute rule, the 64-session path and the year ten school days short. I found no separate once-a-week schedule in the named course documents.
- Checked six groups of five, 15 pairs, the pair-and-trio arrangements, individual observation turns, equipment changes, private papers, repair branches, marking time and the one-child home alternatives.
- Checked the cited [Nova Scotia physical education safety guidelines, pp. 211 to 212](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf) and [University of Alberta softball guidance](https://myspheres.ca/en/curricular-activities/softball/) for supervision, separation, grip and retaining the bat through the finish. I found no independent safety FIRM in those controls. The local self-drop and substitute-equipment routines still await the planned safety read.
- Confirmed the course shape with `dayshape.py shape`. Mechanical reports, question design and general hand-off review were left to the assigned readers.
- The timing judgments use the printed allocations and the brief's observation allowances. They are desk calculations, with no classroom trial or memory-derived timing evidence.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 13 pieces, the unit plan, the relevant course requirements and ledger rows, and the questions on days 204 through 212. Four question faults remain. The day 205 exit supplies its fairness answer and permits a valid response that its key rejects. Day 207 leaves an answer visible during independent practice and repeats the same decision for both partners.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u19-1.md:26-32, d205.md:84,104, items.csv:747-748 | FIRM | key | **s19-X205b.** The setting explicitly says the other player gets a turn. The key accepts getting a chance to hit. A child can repeat the supplied consequence without explaining the effect of the limit. This breaks lessons.txt rule 1 on answers given away. Both classroom and home versions supply it. | Replace the setting throughout with “These tees are close together. Each player has a bat. Only one player may swing at a time. After one swing, that player must step out and wait.” Keep the two questions separate. |
| u19-1.md:30, items.csv:748, wrongs.csv:1062 | FIRM | key | **s19-X205b.** “How does that help the player who waits?” allows a safety reason. “I won't get hit by the other bat” correctly answers that question. The key accepts only access or a shorter wait and explicitly rejects “No bumps.” Unit field 5 requires a separate fairness reason. This breaks lessons.txt rule 41. | Ask “Why is that fair to the player who waits?” Keep the existing access and shorter-wait answers. Keep safety alone as incomplete for this revised question. |
| u19-1.md:166,254, d207.md:52-72, u17-1/talk.md:10 | FIRM | key | **s19-P207-2.** The independent question returns to the same puppet problem used in Teach and asks who helps when disagreement continues. The displayed strip explicitly identifies an adult when words fail. The plan removes the strip after this question. Naming or indicating an adult is the entire keyed response at items.csv:770. Lessons.txt rules 29 and 46 apply. | Cover the strip before independent work. Give a fresh problem for the question, such as “Two players have talked about who gets the last practice spot. They still can't agree.” Then ask the existing question. Keep the trusted-adult criterion. |
| u19-1.md:38,168, d207.md:82-88, items.csv:750 | FIRM | key | **s19-X207.** The second partner hears and participates in settling precisely the decision they must then settle themselves. Both rounds give the deciding child the previous start and the partner the same stated preference. Separate marks preserve separate records but leave the second child able to repeat the first agreement and placement relative to the partner. Lessons.txt rule 39 requires different cases for partners answering in turn on a judged task. | Keep round one. In round two tell the new decision maker “Your partner started last time.” Have the partner say “I'd like to watch one try before I hit.” Ask the same decision question. Require a response to that preference, agreement and matching placement. Accept other equitable agreements in either round. |

Counts: 4 FIRM, 0 SOFT

Data fixes for the lead:

- `items.csv`, `s19-X205a`, replace the quoted setting in `steps` with the revised two-tee setting above.
- `items.csv`, `s19-X205b`, change `stem` to “Why is that fair to the player who waits?” Retain the current answer, samples and error B.
- `items.csv`, `s19-P207-2`, replace the puppet setup in `steps` with the fresh practice-spot disagreement above. Specify that the team-talk strip is away.
- `items.csv`, `s19-X207`, replace the repeated second-round instruction in `steps` with the second case above. Add a meeting sample for that case, “You want to watch first. Is it okay if I start?” with agreement and a matching placement.
- Retain item IDs and increment the changed item and day versions.

For the layer above: none. Unit 19 allows a new two-tee explanation and a fresh fair-start decision. The fixes preserve both requirements.

For the layers below: Carry the four findings above into days 205 and 207, including the home setting on 205. The days report identifies two additional questions missing information students need.

Checked / not checked:

- Checked all 32 section item rows, their corresponding wrong-answer rows, the material and source records, and the drawing code for the section and referenced earlier pictures.
- Checked the striking and fair-play claims against progression rows `g2-long-strike` and `g2-rules-fair`, and source rows 19A through 19H. The [national PE indicators](https://shapeamerica.org/standards/pe/new-pe-standards/) support the stated skill, explanation and guided-choice outcomes.
- Checked the cited [Nova Scotia safety guidelines, pp. 211-212](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf) and [Alberta striking guidance](https://myspheres.ca/en/curricular-activities/softball/) for the relevant spacing, supervision, grip and bat-release claims. Source 19F correctly identifies local adaptations still awaiting safety review.
- Error predictions A through F are identified as from memory in the curriculum. No external factual finding here rests on memory.
- Mechanical checks, timing and handoffs were outside this reader's assigned scope. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 13 pieces, the unit plan, the applicable course rules and the supporting ledger rows. The ordinary sequence carries the striking tasks, class rules and assessment forward. Four FIRM findings remain concerning the return schedule, repair materials, shorter periods and the section opener.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u19-1.md:240, handbacks.csv:339-340 | FIRM | handoff | The ledger reserves one minute for day 210 and four for day 211. Yet six private clarifications at 45 seconds each consume 270 seconds of day 211's 240 seconds. Only 30 seconds remain in the five-minute opening for the combined return and station choice. The plan also leaves additional unclear drawings open without a named further clarification slot. | Reserve the first four minutes for five clarifications of 45 seconds and 15 seconds to settle. Assign further clarifications to the supervised pre-feedback visit described on day 211, with 45 seconds per child. Reserve the fifth minute for opening the combined reminder and choosing the station. Match the ledger and both pages. |
| u19-1.md:243-250, d212.md:53,65 | FIRM | handoff | Both five-minute repair tasks promise a minute with their picture contrast. The day removes the pictures before the independent circuit. The first circuit supplies only 5 × 70 = 350 seconds away from the lane. One full task takes 300 seconds, leaving 50 seconds, less than the second picture minute even before switching. | Schedule both picture contrasts first for 120 seconds. Use 180 seconds for the first task's action and retry plus 50 seconds for switching in circuit one. In circuit two finish its remaining 60 seconds and give the other task its 240 seconds of action and retry. Hide the pictures before the independent gate attempt. |
| u19-1.md:107-118,124-244 | FIRM | lost | The shorter-period route in scope-and-sequence.md:331-332 promises every day at 20 to 25 minutes with closure retained. Each section block offers only a three-minute optional part. Removing it leaves 27 minutes. Several openings contain protected five-minute handbacks, so reducing those openings to two minutes loses a promised repair. | Give each day a shorter-period allocation that retains its exit, return and required observation. Identify the protected minutes explicitly. Refer the incompatible assessment and response allocations to the lead as detailed below. |
| opener.md:18-26 | FIRM | lost | LESSON-DAY.md:32-34 requires the section opener to supply the error register in plain words. The opener explains the swing and card sequence but never supplies the six errors and their distinct responses from u19-1.md:76-83. A teacher using the opener and day pages loses that reference. | Add a short teacher table covering A steep path, B missing reason, C keeping turns, D object without action, E level miss and F leaving with the bat. Give each its observable contrast and first response. |
| u19-1.md:212,263 | SOFT | handoff | On the 64-session path the next retained fluency day is 210. Its single-lane route relies on the live drop from 209 and rehearses a drop with empty hands. The instruction to fold in 208's alternation is less explicit than the two-lane route. | State exactly which live tee and drop attempts on 209 supply the combination and which repetitions and partner observations on 210 complete each omitted fluency day's practice. |
| u19-1.md:99,212 | SOFT | handoff | The general routine calls for quiet feedback to the last six and partner checks for the rest. The specific day 210 instructions describe partner feedback but leave the six individual practice reminders implicit. | Name the six private practice reminders in the first circuit, keeping all assessment feedback until 212. |

Counts: 4 FIRM, 2 SOFT.

Data fixes for the lead: In `handbacks.csv:340`, retain `211,212`, the existing item ids, `Groups: warm-up and return` and `4`. Replace the note with “Allow five private clarifications of 45 seconds in the first four minutes. Complete further clarifications in the supervised pre-feedback visit, 45 seconds per child. Route to new practice after the combined return.” Retain the one-minute allocation in row 339.

For the layer above: Resolve `scope-and-sequence.md:331-332` against `s19.md:65-66`. Day 211 requires 18 minutes of observations, two minutes of closure, two of cool-down and three of equipment handling. Those alone total 25 minutes before any opening activity. Day 212 requires 18 minutes of new practice plus the five-minute return and four-minute closure, totaling 27 minutes. Specify protected full-length sessions or an authorized split across periods for these days. Also reconcile `frame.md:75-76`, which puts the knowledge prompt in the same group visit, with `s19.md:65`, which explicitly places both paper responses at closure. The section follows the latter.

For the layers below: Restore the missing daily contrasts, student sentence frames, home materials and distinct follow-up for day 212 movement and parking errors. Apply the section-level schedule fixes to their corresponding day pages.

Checked / not checked:

- Checked all nine section blocks against their day headings, minutes, goals, `Show:` lines and `drop_first` entries. Checked the 13 pieces, 32 item rows, 21 wrong-answer rows, six registered errors, nine handbacks and applicable materials, ledger, source and standards rows.
- Both `dayshape.py` reports returned no findings for this section. `frame.py check` returned zero failures.
- The full lesson check encountered an unavailable temporary directory for print measurement. The scoped check with browser printing disabled returned zero failures for all nine days and 13 pieces. Printed page fit remains unverified.
- This was the assigned cross-page read. Independent safety-source verification, blind key solving and general classroom timing belong to the other reads. The error predictions are identified as from memory in the supplied plans. No finding above rests on an outside source or personal recollection.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-k-to-2:19.1": {"courses/physical-education-grades-k-to-2/u19-1/bay.md": "67e0d9a2ec4d9340", "courses/physical-education-grades-k-to-2/u19-1/contrast.md": "a0a2d81c98b23bac", "courses/physical-education-grades-k-to-2/u19-1/cue.md": "b2539cf2edf5caad", "courses/physical-education-grades-k-to-2/u19-1/exchange.md": "8bc4ed7540d791b4", "courses/physical-education-grades-k-to-2/u19-1/family.md": "d431073a196a852b", "courses/physical-education-grades-k-to-2/u19-1/guest.md": "99b84e1e1bd7c5fd", "courses/physical-education-grades-k-to-2/u19-1/opener.md": "4514340cad6b66b1", "courses/physical-education-grades-k-to-2/u19-1/puppet.md": "d1aea548771fa1b1", "courses/physical-education-grades-k-to-2/u19-1/record.md": "b854826c490f0226", "courses/physical-education-grades-k-to-2/u19-1/signs.md": "43c2a2f140e50166", "courses/physical-education-grades-k-to-2/u19-1/steps.md": "035de855ef8437dd", "courses/physical-education-grades-k-to-2/u19-1/swing.md": "2db0f30125ddd232", "courses/physical-education-grades-k-to-2/u19-1/token.md": "6762904fde06a370", "docs/courses/physical-education-grades-k-to-2/u19-1.md": "12f41b108bde178a"}} -->
