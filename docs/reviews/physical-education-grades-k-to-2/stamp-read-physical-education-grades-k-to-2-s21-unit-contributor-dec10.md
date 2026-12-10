STATUS: FAIL
Line: unit physical-education-grades-k-to-2 21

I read the full unit 21 plan and its rendered facts against the PE guidance, frame, scope and sequence, day rows, progression handoffs and named standards. As found, a child could pass the day 220 exit without showing two required movements. The rendered plan also reverses the dance indicator's ownership and says the frame names no carried model. The exit is fixed. Both generated statements still contradict their sources, so the unit remains FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s21.md:50, 60 | FIRM | Day 220 exit and scoring | The exit allowed any “new path, level and scarf action of your choice,” and the guide accepted matching words. A child could accurately describe standing tall, walking straight and lifting the scarf. Day 220 requires “a low-level move in place, a curvy traveling path, and a scarf moved along a path or at a level.” The frame's unit 21 row also specifies “move at a low level, travel a curvy path.” | Keep the child's choice of actions within those limits. Model a joined sentence, ask for a fresh performance and watch for each action and its matching description. Fixed at lines 13, 50 and 60. |
| s21.md:10 (rendered line 13) | FIRM | Indicator ownership | The generated field says the full expectation for ~SHAPE.S1.2.15 is owned later. The progression's g1-dance-moves owns it in grade 1. The frame places that ownership in unit 13 and its later use in unit 21. | In the generated field, label this occurrence “used in a new setting, owned in grade 1, unit 13.” |
| s21.md:20 (rendered line 19) | FIRM | Carried model | The generated field says the frame names no model. The frame's cue-words row at line 217 covers every later motor unit. Both grade 2 progression rows for this unit carry cue-words in and out. | Render cue-words as the carried model for unit 21. |
| s21.md:79 (rendered line 60) | SOFT | Timing label | The generated time note says “three minutes” without identifying whose turn that covers. The authored rotation already fits. | Label the allowance “two to three minutes per group of five.” |

Counts: 3 FIRM, 1 SOFT.

For the layer above: In the shared facts renderer, use the indicator's owner grade and the frame's course-wide cue-words row for unit 21. Keep “per group of five” with the time allowance. In frame.md:250, replace the check summary's “one movement and one scarf movement” with “one traveling move, one in-place move and one scarf movement,” as specified by the same row's outcome, the scope and day 224.

For the layers below: none.

Checked:

- All seven day-list rows match days.csv word for word. Section 21.1 owns both items. The calendar, kind counts, shorter path, day 219 response to unit 20, retrievals on 219 and 220, and unscored carry to days 226 and 227 agree.
- Checked g2-dance-sequence and g2-show-ideas, their named predecessors and successors, the grade 1 dance-ideas retrieval, the dance-course seam and the three named SHAPE codes. The first try is watched, the same cue returns at assessment, and the card goes away on 222 before the partner teaching and individual check.
- Checked the five exits, both check items, samples, error letters, private conduct evidence and day 225 response. In the day 224 rotation, five turns at 28 seconds take 140 seconds, leaving 40 seconds of each visit. Six visits take 18 minutes. Setup, warm-up and closure take the other 12.
- Checked the PE unit fields, access, floor and scarf clearance, noncontact partners, heat and water breaks, medical and rest roles, privacy, paper-scarf option and bilingual family note. Water skills begin in unit 22.
- The Kinderpolka teaching sheet documents the partner steps, stamps and claps. A separate play-party source documents Paw Paw Patch in two lines. The Redlands record's Midwest attribution remains a browser check. The unit reserves confirmation that each version is open to teach for the sensitivity read. [Kinderpolka teaching sheet](https://socalfolkdance.org/dances/K/Kinderpolka_A_German.pdf) and [American Dance Circle, p. 16](https://www.lloydshaw.org/uploads/3/4/2/3/3423313/198010i.pdf#page=19).
- The course checker printed `PASS docs/courses/physical-education-grades-k-to-2/s21.md` before and after the edit. It printed no unit 21 section-file lines.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Day 220 practice, exit and scoring examples now require a low in-place move, curved travel and a scarf path or level, described together in one sentence. Re-rendering confirmed the two field 2 errors remain in generated text.

unitplan.py check: 0 failures on s21.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:21": {"docs/courses/physical-education-grades-k-to-2/s21.md": "68cf3cde289d281e"}} -->
