STATUS: FAIL
Line: days computer-science-grade-3 13-21

I read all nine days in order, the complete section and unit plans, all 16 section pieces, the relevant course rules and the supporting ledger rows. The teaching sequence is coherent, and the assessment has identifiable preparation for all five standards. The days are not ready for the final read. Day 21 changes the planned device rotations and leaves a conflict between paired work and independent work on the short path. The mechanical checks found no failures in the assigned files where they could run.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d021.md:81-88,111-113 | FIRM | timing | The device schedules contradict `u03-1.md:111,342,369` and `s03.md:59`. In 40 minutes the section assigns both four- and five-device rooms five two-minute pair waves at minutes 17 to 27. The day instead uses 12 to 22 or 12 to 16 plus 17 to 23. In 30 minutes the unit assigns five private turns on one screen, but the day schedules two and moves three outside class. That is 2 × 5 = 10 minutes instead of 5 × 5 = 25, requiring another 15 supervised minutes. The short five-station schedule also substitutes four waves for five. With three or four devices the short version gives no replacement for the two-station pair rotation. Carrying forward the stated eight 90-second waves takes 12 minutes from minute 7 to 19, crossing the start of independent reconstruction at minute 18. | Reconcile the regular rotations with the section plan as specified below. On the short one-screen path restore five private turns from minutes 1 to 26, recovering missed opening, return or retry time inside the repair allocation as unit field 5 specifies. For three or four devices reserve two stations beside that screen and run eight one-minute pair waves from 7 to 15, with paper rehearsal outside each turn. For five stations restore five 90-second waves from 12 to 19½ and stagger reconstruction for the last wave so every child keeps three private reconstruction minutes and the five-minute retry. State the paper fallback for simultaneous retry needs. |
| d013.md:92-94 | SOFT | timing | The shortened-year instruction says to add ten minutes after the shuffle without explicitly selecting the shortened lesson. The regular schedule would become 40 + 10 = 50 minutes, or 46 after dropping Partners. The immediately preceding 30-minute schedule makes a workable reading possible. Its two private predictions also leave the shortened-year omission in `scope-and-sequence.md:177` unclear. | Give the folded day its own total. Use 5 Warm-up, 3 Teach, 5 Together, 10 alone, 3 for E13, 10 for the count change and E14, and 4 to close. Retain the original prediction and demonstrate the repaired run without a second prediction. Name the return of both records on day 15. |
| d014.md:37, items.csv:136 | SOFT | key | The second question asks which path was ruled out. The key leads with “Wait,” the path taken. Its following sentence explains the distinction, so this does not establish that a correct answer would be rejected. | Start the key and meeting sample with “Wait. I ruled out going in because the gate is shut.” |
| d016.md:63-65,88 | SOFT | one-adult | Comparing 15 saved edits at ten seconds each takes 150 seconds. The regular trial has 240 seconds, but only 120 follow the switch to testing. The short trial has 180 seconds total. The instructions depend on finished edits becoming available sufficiently early. | Begin checking completed edits as they appear. Explicitly use the two minutes of independent writing to finish the comparisons, leaving the four closing minutes intact. |
| d020.md:42-44 | SOFT | one-adult | One teacher is directed to read the build instruction at each turn and paper directions as each task begins. At minute zero the first 15 builders and the other 15 children start different tasks. At minute five the second build wave and first paper wave also start together. The directions can be read consecutively, but the page does not sequence them. | Read the common build directions and first paper directions to everyone during the existing three-minute directions period. Give brief reminders at switches and read subsequent paper directions to the relevant wave. Keep individual reading support in its separate sitting. |
| d021.md:48 | SOFT | content | “Restore Move” suggests the action is missing. The second cart on `repair.md:28` already has Move and repeats twice. The unit asks children to restore the missing passes. The supplied card and item key give enough information to recover the intended task. | Say “Keep Move inside the repeat. Change two passes to six and check the sixth move. If someone erased Move, restore it first.” |
| d021.md:131-159 | SOFT | handoff | The assigned retry panels are separated by cutting lines, but the generated student name line occurs only above the first panel. A detached P2, P4 or P5 has no dedicated owner field. The private folder can preserve ownership, but identification becomes fragile during collection and sorting. | Put a short assigned-code blank on each detachable panel and direct children to fill it before handing it in. Keep the separate purpose slip linked to the same private record. |

**Counts: 1 FIRM, 6 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 1 |
| 14 | 0 | 1 |
| 15 | 0 | 0 |
| 16 | 0 | 1 |
| 17 | 0 | 0 |
| 18 | 0 | 0 |
| 19 | 0 | 0 |
| 20 | 0 | 1 |
| 21 | 1 | 2 |
| **Total** | **1** | **6** |

**Data fixes for the lead:** In `data/plans/computer-science-grade-3/items.csv`, row `s03-P14-1`, change `answer` to “Wait. I ruled out going in because the gate is shut.” Replace the meeting half of `samples` with the same wording. Keep the existing wrong sample and item ID. Increment the item and day versions under the changed-item rule. No other CSV change identified.

**For the layer above:** Reconcile `u03-1.md:342` with `u03-1.md:332-333`. The prescribed regular pair rotation ends at minute 27, three minutes into the independent block beginning at minute 24. The last wave runs from 25 to 27 and therefore takes two of its participants’ four private reconstruction minutes. The preceding wave takes another pair group into minute 25. The day’s alternative regular schedule solves this collision. For five stations adopt five waves of three pairs from 12 to 22. For four stations adopt two waves of two pairs on the free devices from 12 to 16, then waves of four, four and three from 17 to 23. Both serve 15 pairs and preserve reconstruction from 24 to 28 and retry from 28 to 36. Explicitly permit the available stations to run pairs while the two remaining private turns finish. Retain the unit's short-period private-turn commitments.

**Checked / not checked:**

- **Mechanical checks.** Both requested `dayshape.py report` commands produced no fault for section 3.1 or days 13 to 21. Their day 23 finding belongs to section 4.1.
- The requested filtered `lesson.py check` stopped because the read-only sandbox provided no usable temporary directory for printing. `frame.py check computer-science-grade-3` returned zero failures. The repository's `lesson_course.py computer-science-grade-3 13 21` with printing disabled returned zero failures across nine days and their pieces.
- **Engines.** The regular schedules total 40 minutes each. The seven teaching days provide 10, 9, 8, 10, 10, 10 and 10 independent minutes respectively. I found visible retrieval, a checked response before release, named repair work and individual evidence. Day 20 correctly uses the Check exceptions. Day 21 has the required independent work in its main schedule, subject to the rotation finding.
- **One adult.** Checked the teaching and shortened schedules, paper paths, marking and rotations. Day 14's 15 × 15 seconds fit its specified 225-second inspection window. Day 15's 15 × 20 seconds fit five minutes. Ordinary marking is 30 × 15 seconds plus 10 × 15 seconds, or ten minutes. Day 20 provides 30 × 3 = 90 minutes. The delayed-build marking allowance is separate.
- **Reading load.** Used `lesson.py` word counting on student frames, item stems, slips and relevant pieces. Day 19 reaches 348 words even counting its printed prompts before the stated read-aloud exclusion. Day 18's full motion sheet would inflate the total, but the assigned repair uses only its 52-word roof portion. Day 21 assigns individual panels and group strips. No established independent-reading excess. Actual student-authored programs and their length were unavailable.
- **Handoffs.** Checked day 12 returns, errors A through K, separate G and H repair slots, the day 19 private cue and later repair, supporting evidence from days 15 and 16, and the day 22 return commitment. The receiving day 22 page is unwritten. Its plan and `handbacks.csv:51` carry the return.
- **Safety and access.** Checked device handling, local coded work, private returns, consent for exchanging programs, public passing, paper alternatives and separate supported sittings. Found no required personal disclosure or unsafe physical activity.
- **Sources.** Verified the sequence against the [archived Year 4 Repetition in games overview](https://www.raspberrypi.org/curriculum/archived/key-stage-2/programming-b-repetition-in-games), the stated licensing qualification against [Teach Computing resource terms](https://teachcomputing.org/terms-conditions), and the five programming standards against the [2026 CSTA PK–12 Computer Science Standards](https://csteachers.org/wp-content/uploads/2026/07/2026-CSTA-PK%E2%80%9312-Computer-Science-Standards.pdf). The archived downloads and third-party assets remain unchecked. The unit identifies errors B through H and J as memory-derived examples. I used no prior reader reports or remembered judgments.
- **Limits.** No rendered print inspection, classroom trial or working-editor test. The editor remains specification only. I inspected source text and generated student and slip markup in memory. No files were changed.

**Exit and check evidence**

| Item | Where taught | Where checked for a supplied answer |
|---|---|---|
| X13 | d013:43-53,59 | Cone, Shuffle, predictions and teacher talk. The badge and its absent stripe are fresh. |
| X14 | d014:41-51 | Paths, the returned cone sheet, teacher contrasts and sealed mat. The stopping and facing requirement is reserved. The practiced shorter count is a possible strategy, with a new run still required. |
| X15 | d015:37-53 | Loose blocks, personal strip, coded student cards and credit model. No finished translation of the assigned student program is supplied. |
| X16 | d016:41-55,63 | Bubble model, borrowed listing, feedback form and draft strip. The received suggestion supplies the request. The child still needs the actual revision and trial. |
| X17 | d017:41-55 | Motion, roof demonstration, brush work and displayed commands. The cave's lost direction requires an explanation. |
| X18 | d018:41-57 | Values, Points, cup demonstration and practice tables. The display rule is taught, and the stars trace is fresh. |
| X19 | d019:41-57,61 | Faults, Trace, tile correction and weather stem. The packing targets are stated. Finding the first mismatch, changing the question and following the proposed repair remain necessary. |
| E1 | d013:43-59, d014:41-51, d015:41-61 | Four-card selection, blank blocks, workspace instructions and credit fields. The eligible student algorithm is the input. No completed translation is supplied. Actual selected sets cannot be verified in advance. |
| E2 | d016:41-65 | Greeter listing and received comment in `programs.md:13-21`. The request identifies the desired behavior, leaving the revised sequence and proposed test to the child. |
| E3 | d017:41-55, d018:43 | Lantern Score goal and marked listing in `programs.md:23-33`. The student must connect the display to the final total and explain the consequence of removing it. |
| E4 | d018:41-57, d019:41-55 | Lantern Score listing, blank table, adjoining purpose prompt and near-name question. No completed values or comparison answer supplied. |
| E5, ferry | d019:41-61 | Ferry listing, targets and trace margin in `programs.md:35-48`. The key follows the child's proposed condition for both retests. No repaired condition is supplied. |
| E5, bell | d014:49, d019:37,57 | Bell listing and required count in `programs.md:50-59`. The fourth ring as the first extra action must be identified. This panel is omitted in the short sitting. |
| P1 | d015:41-61, d021:45-59 | Assigned jar practice and fresh student cards. Group practice does not supply the new translation. |
| P2 | d016:41-65, d021:50 | Bubble request and the child's fresh suggestion. The saved edit and actual retest remain independent. |
| P3 | d017:41-55, d021:49 | Trail practice and separate pump slip. The pump's starting state is given. The missing action and consequence still require explanation. |
| P4 | d018:41-57, d021:49 | Pins comparison and gems panel. The early display, update and distinct-name explanation require a new trace. |
| P5, crates | d019:41-61, d021:48 | Cart practice and crate listing. The proposed condition and resulting branch run are required. |
| P5, stamps | d014:49, d019:37,57, d021:48 | Cart count repair and stamp listing. The first extra stamp and corrected repeat must be identified. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-3:13": {"courses/computer-science-grade-3/u03-1/d013.md": "aca7e85b575dbf07"}, "day:computer-science-grade-3:14": {"courses/computer-science-grade-3/u03-1/d014.md": "1e5b0ebe0ee2100f"}, "day:computer-science-grade-3:15": {"courses/computer-science-grade-3/u03-1/d015.md": "788670c5053dfd95"}, "day:computer-science-grade-3:16": {"courses/computer-science-grade-3/u03-1/d016.md": "4c591a4ee138abfb"}, "day:computer-science-grade-3:17": {"courses/computer-science-grade-3/u03-1/d017.md": "61aff4e126176de3"}, "day:computer-science-grade-3:18": {"courses/computer-science-grade-3/u03-1/d018.md": "9bf89e6a91c58859"}, "day:computer-science-grade-3:19": {"courses/computer-science-grade-3/u03-1/d019.md": "6d5ec70115178ce8"}, "day:computer-science-grade-3:20": {"courses/computer-science-grade-3/u03-1/d020.md": "3341e3e72f03f000"}, "day:computer-science-grade-3:21": {"courses/computer-science-grade-3/u03-1/d021.md": "3074af727297dac5"}} -->
