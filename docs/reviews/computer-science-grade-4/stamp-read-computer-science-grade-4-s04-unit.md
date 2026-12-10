STATUS: FAIL
Line: unit computer-science-grade-4 4

I read section 4.1's unit plan for days 19 to 23 with its generated facts, the course checks on days 24 and 25, the frame, scope, progression and named standards. The starting file had a correct day list and 23 writer-placeholder lines. Seven plan-level faults were fixed. One scheduling conflict remains: the frame requires devices on all five teaching days, while STANDARD.md calls for an unplugged teaching day in every unit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:10, frame.md:103, STANDARD.md:208 | FIRM | Unplugged day | Day 19 includes purposeful paper tracing but requires the editor for verification. Days 20 to 23 also use devices. A room choosing the all-paper alternative does not change the default schedule. | Make day 19 the scheduled unplugged counting-loop and score-trace lesson. Move the editor verification to day 20 as described below. Owner action remains. |
| s04.md:39 | FIRM | Assessment | The starter listed day 23's two codes with empty items. It supplied no way to score each member, judge repeated testing or administer the individual day 24 sitting. | Score the revised day 22 contribution on day 23 with three look-fors. Supply an unseen trace, comparison, two-author debug task and three short course samples on day 24, with keys and contrasting examples. |
| s04.md:6 | FIRM | Build and depth | The worked program, bug, supporting examples and withdrawal were placeholders. Students could not trace the given code or build from a tested shell. | Supply the five-question quiz, its broken extension, the counting loop, comparison pairs, incremental repairs and the six-slot team shell. Keep score operations supplied. |
| s04.md:69 | FIRM | Exit evidence and time | No goal map, tickets, samples or classroom schedule showed whether each day's goal could be demonstrated. | Give all five teaching days a goal, distinct practice and exit, and a keyed sample pair. Budget parallel turns in 40- and 30-minute periods. |
| s04.md:23 | FIRM | Retrieval and handoffs | The mechanical facts named the incoming rows. The plan gave no usable opening prompt and repair for them, or explanation of where the learning returned. | Supply the five three-minute retrievals and teacher moves. Identify the grade 3 handoffs, ELA bridge, day 27 return and grade 5 uses. |
| s04.md:95 | FIRM | Response | A blank error register and response allocation left the teacher without a way to act on the assessment. | Link each error letter to an observable miss, repair and fresh evidence. Set after-class marking time and day 25 response time separately. |
| s04.md:126 | FIRM | Equipment and inclusion | The tools field gave the teacher no runnable plan for the requested editor, few devices or one screen, or for attributing work when a student directs the blocks. | Specify the editor's jobs and availability, four room arrangements, private project codes, role changes, paper execution and device handling. |
| s04.md:140 | FIRM | Sources and family information | Fields 9 and 10 had no family note, base-material rights check, or account of the original and outstanding materials. | Add both family-note versions, verify the archived unit overview and publisher terms, identify original materials, and leave third-party lesson files explicitly unchecked. |
| s04.md:126 | SOFT | Tool reference | The course has no TOOL-ASKS.md file to link to from field 8. | Retain the instrument-list reference and add the course link when the destination exists. |

Counts: 8 FIRM, 1 SOFT.

For the layer above: In frame.md's Devices paragraph and unit 4 row, make session 1 the unplugged lesson. Have partners execute the five-question quiz, broken extension and counting loop with printed blocks, named boxes and trace-tables. Move the editor check of those predictions to the beginning of day 20 practice, after its retrieval. Change the scope's device-day list and unit 4 paragraph and the day 19 and 20 goals and notes in days.csv accordingly. The default device-teaching count becomes 9 of 22. Preserve all dates, codes and the day 24 sitting.
For the layers below: none

Checked:

- All five printed day rows match days.csv word for word. Section 4.1 owns the five teaching days. Day 23 carries the kept-work score, day 24 supplies the individual and sampled course items, and day 25 responds to both.
- Checked the five owned E4 codes, the three sampled codes, four incoming rows, four outgoing rows, the ELA lean, short-period retrievals and the limits on writing variable logic. The score keys are 5 for the original, 7 for the broken extension and 8 after repair. The unseen signal trace is 3, 5, 5, 7.
- Checked separate old and new test cases, both partners' debug forms, reader feedback before scoring, keys and two contrasting samples, account-free local work, inclusive roles and supplies. All five days have paper versions. Day 19 additionally has a paper learning activity in every room.
- Ten teams of three can plan and review simultaneously. Day 22 budgets three six-minute build/test turns (four minutes each in the short period). Day 24 uses 5 + 5 + 10 + 2 + 2 + 2 = 26 minutes. The 15 pairs switch inside the ten-minute debug block. Each 40- and 30-minute schedule sums to its period. Timings are untried with children.
- Verified the six public lesson titles and the license exception in the publisher's terms on December 10, 2026. Third-party lesson files were outside this read. [Archived unit](https://www.raspberrypi.org/curriculum/archived/key-stage-2/programming-b-selection-in-quizzes) · [Publisher's terms, section 4](https://teachcomputing.org/terms-conditions)
- Initial unitplan.py output for s04.md cited TODO(writer) at rendered lines 33, 34, 35, 36 and 39, then line 40 with 18 more, plus a missing field 5 goal map. Final line: `PASS docs/courses/computer-science-grade-4/s04.md`. No u04 section-file failures were printed.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 separates the day 23 product from the day 24 sitting and supplies the evidence for each code.
2. Field 2 gives the runnable anchor, trace, comparison, debugging sequence, limits and withdrawal.
3. Field 5 supplies the goal map, daily evidence and timed classroom arrangements.
4. Fields 3 and 4 identify the handoffs and give each retrieval a prompt, key and repair.
5. Fields 6 and 7 connect errors to day 25 retries and the grade 5 record.
6. Field 8 covers the tool, room arrangements, individual contributions and safe use.
7. Fields 9 and 10 supply the family notes, source and rights information, sensitivity notes and outstanding materials.

unitplan.py check: 0 failures on s04.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-4:4": {"docs/courses/computer-science-grade-4/s04.md": "cf15c8651dc74cb9"}} -->
