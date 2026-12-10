STATUS: FAIL
Line: unit computer-science-grade-4 04

I read Unit 4 with its rendered plan facts, frame, scope and sequence, day rows, progression handoffs and named standards. The day list matched all five source rows exactly. The read found six FIRM findings. Five were fixable in the plan. The remaining conflict concerns the default schedule: all five teaching days use devices, while the subject standard calls for an unplugged Understanding day in every unit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:10, frame.md:105, scope-and-sequence.md:26, computer-science/STANDARD.md:208 | FIRM | Unplugged day | Day 19 teaches tracing on paper and checks it on the device. Days 20 to 23 also use devices. The required unplugged Understanding day is missing from the default calendar. | Schedule day 19 as a full paper trace and move its editor verification to day 20, as specified below. |
| s04.md:37 | FIRM | Short-period retrieval | Allocating one minute to a separate prior task leaves two for the required three-minute retrieval on days 20 to 22. | Make the carried practice part of the retrieval itself. Keep three minutes for the four-block event, the first wrong line and the removed block on their respective days. |
| s04.md:79 | FIRM | Debugging practice | The directions tell pairs to change L to B and change the repeat to two. The scope calls for bugs to be “each found, fixed and tested again”. Following the supplied edits skips finding them. | Give pairs the intended behavior and the uncorrected card. Put the diagnoses and edits in the covered teacher key. |
| s04.md:118 and 119 | FIRM | Response by error | The B retry has no two-arm choice to reveal a student who runs both arms. The C retry supplies the outputs that students who confuse clarity with correctness need to establish. | Give B a two-output choice with a single expected output. Give C two programs and an output requirement so students can test both before judging clarity. |
| s04.md:13 | FIRM | Practice from the frame | The private record identifies the contributor, but the frame also places ESR2 credit in a Unit 4 comment (frame.md:61). No instruction puts the credit there. | Include the author's assigned code in the comment that explains the part. |
| s04.md:86 | FIRM | Exit key | The day 22 passing sample is an account of a run. The exit requires an identifiable block and expected and actual feedback, yet the sample shows neither the block nor a distinct expectation. | Show K's question, filled choice and written comparison of the expected and observed feedback. Keep the independent contribution as the scoring criterion. |
| s04.md:55 | SOFT | Observing a repeat | Repeated “show” instructions can leave the same picture on screen. A reader needs to know how to distinguish two executions from three. | In the practice directions already being corrected, give every symbol test a fresh strip and one box per output. |
| s04.md:65 | SOFT | Network sample | Saying that the cable ends at the first table nearly supplies the reason for choosing wireless. The written justification still provides some evidence. | A future edit could give a room diagram with a fixed port, a wireless coverage area and the cart's route, and ask for a justified choice. |
| s04.md:128 | SOFT | Tool reference | Field 8 links to the shared instrument list. The course-level TOOL-ASKS.md named by the subject approach is absent. The plan still supplies the editor's jobs, verdict and paper path. | Link the course's tool-asks record from field 8 when available. |

Counts: 6 FIRM, 3 SOFT.

For the layer above: Change the Unit 4 row and device count in frame.md, the device list and Unit 4 paragraph in scope-and-sequence.md, and days.csv rows 19 and 20. On day 19, run the working and broken quiz on paper with a partner as the computer. Trace the counting loop and quiz score on paper and save the predictions. On day 20, verify both saved traces with the step-through before comparing programs. Carry g4-trace-values and E4-PRO-VD-06 into that verification. This gives the unit one unplugged Understanding day and keeps the progression's device check, the five teaching days and day 24's sitting.

For the layers below: none.

Checked:

- Compared days 19 to 23, section 4.1, three Understanding and two Application days, goals, codes, assessments and retrievals against the CSV. Checked day 27's retrieval, the grade 3 and grade 5 handoffs and the ELA fallback.
- Traced the counter (1, 2, 3), quiz totals (5, then 7 of 8 before repair, 8 after), and both day 24 paper debug forms. Checked individual contributions, feedback before scoring, look-fors, samples, response letters and paper equivalents.
- Checked timing for 30 students. Ten teams build concurrently. In the 30-minute day 22, retrieval, modeling, planning, three author turns, individual evidence and closing take 3 + 3 + 4 + 12 + 4 + 4 = 30 minutes. On day 24, 15 pairs take two five-minute debug turns. The sitting takes 5 + 5 + 10 + 3 × 2 = 26 minutes, leaving two minutes each to settle and collect in the short period.
- Checked the subject approach fields, student privacy, switched roles, cord handling and local storage. No physical board or live online service is used. The linked sources support the six lesson titles, their 2023 archive date and the stated terms exception. Per-file third-party rights remain unchecked as field 10 says. [Archived unit](https://www.raspberrypi.org/curriculum/archived/key-stage-2/programming-b-selection-in-quizzes) and [publisher's terms, section 4](https://teachcomputing.org/terms-conditions).
- The course checker printed `PASS docs/courses/computer-science-grade-4/s04.md` and no line naming a Unit 4 section file. Rechecked all five day-list rows after editing.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 4 gives each short-week retrieval its full three minutes. Field 5 identifies the repeated day 21 test in day 22's opening.
2. Field 5 separates the day 21 student cards from the repair key. The same directions specify how to record successive outputs.
3. Field 7 gives the B and C groups retries that expose their respective errors.
4. Field 2 adds credit by assigned code inside each member's comment.
5. Field 5 shows the authored block and the expected and observed feedback in the day 22 passing sample.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-4:4": {"docs/courses/computer-science-grade-4/s04.md": "2906c56844d36d6f"}} -->
