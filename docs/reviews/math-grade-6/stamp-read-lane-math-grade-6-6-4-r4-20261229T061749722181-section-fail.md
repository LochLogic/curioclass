STATUS: FAIL
Line: section math-grade-6 6.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all three pieces, the unit plan, the applicable course rules and the relevant data rows. The five-minute guided check on day 110 exceeds its budget for one teacher and 30 students. The other timed parts of the section plan can fit, although the ordinary opening has very little flexibility. One FIRM stands.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u06-4.md:121` | FIRM | timing | The teacher must read a written row containing a letter, one face area and the total. Four seconds per row is below the brief's five-second minimum for a written answer. Even allowing just three seconds to recheck one corrected mark, the sum is 90 + 30 × 5 + 50 + 10 × 3 + 10 = 330 seconds against 300. The same overrun survives both shorter paths. | Keep the three entries together. Give 60 seconds to write, 150 to read all 30 rows, 50 for feedback and correction, 30 to recheck only the corrected mark on up to ten papers, and 10 to switch. Prepare the blank row during Teach. Make the same change in `d110.md:45`. |
| `docs/courses/math-grade-6/u06-4.md:157`; `courses/math-grade-6/u06-4/opener.md:12` | SOFT | timing | The ordinary opening uses 15 + 15 + 90 + 75 + 90 + 15 = 300 seconds. There is no separate allowance for uncovering choices, writing and raising the letters or switching questions. This can work with prepared displays and a practiced routine, but the first calculation is especially tight. | Explicitly include revealing the choices and raising the letter inside each solving interval. Put both prompts on the board before class with separate covers over their choices. Leave the two 90-second scans intact. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: none. The proposed changes preserve the recorded part lengths.

For the layer above: `docs/courses/math-grade-6/s06.md:265` prescribes 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:255-258` allow 30 to 40 minutes for a teaching day at home. Replace the unit's home allocation with five opening, ten model, five guided, fifteen independent and five exit minutes, with explanation to the adult inside those parts. This matches the four existing home routes.

For the layers below: Carry the guided-check correction into day 110. The days report identifies additional independent-work gaps and timing risks.

Checked / not checked:
- Checked the 50-, 45- and 43-minute classroom routes, five-minute repair alternatives, simultaneous partner turns, preparation, collection and marking.
- Checked `opener.md`, `dots.md`, `contrasts.md`, the unit record and the corresponding materials and handback rows.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-6`. The course has a 50-minute block and a 13-minute independent-work floor. No once-a-week route is specified.
- No unsafe handling found. Timing estimates are desk calculations, untested in a classroom.
- Mechanical reports, question validity and handoff completeness were left to the other readers as assigned. No outside source or memory claim was needed for this timing read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the complete section and unit plans, the opener, Worked contrasts, Dot collections, and the relevant curriculum and source records. All four exit questions agree with the section plan and have mathematically correct answers. The practice cases leave the exit questions available for independent assessment. The section passes the question-focused contributor read. The practice-key findings belong to the days below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| | | | No section-level findings. | |

Counts: 0 FIRM, 0 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Days 108 through 110 have practice questions whose required answers exceed their prompts. Day 111 has a scoring clarification. See the days report.

Checked / not checked:

- Checked all four exit stems against `items.csv:968-971`, the unit plan at `s06.md:205-208`, and the reserved cases in `ledger.csv:1184-1187`.
- Checked the drawing code in `dots.md:14,20`. The upper collections contain 1, 2 and 4 dots. The lower collections contain 8 and 32 dots with an empty middle box. Neither drawing labels its missing answer.
- Checked the mathematics against the linked preparation pages for [lesson 12](https://im.kendallhunt.com/MS/teachers/1/6/12/preparation.html), [lesson 13](https://im.kendallhunt.com/MS/teachers/1/6/13/preparation.html), [lesson 14](https://im.kendallhunt.com/MS/teachers/1/6/14/preparation.html) and [lesson 15](https://im.kendallhunt.com/MS/teachers/1/6/15/preparation.html). The invented numerical cases were checked independently. The predicted misconceptions are identified as from memory in the unit's error register.
- Mechanical checks, timing and handoffs were assigned to the other readers. No rendered pages were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read `u06-4.md`, all three section pieces, the complete unit plan, the relevant course rules and ledger rows, and days 108 through 111 in order. The section preserves the four exit questions, their error letters, the assessment reservations and the scheduled returns. One instructional promise from the unit plan is missing. The section needs a correction before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-4.md:53,74` | FIRM | lost | `s06.md:240` explicitly requires day 108 to connect square side length to area. The section substitutes a count of 36 dots for area. Neither the section nor `d108.md:41` identifies the square units, so a teacher following these directions can complete the entire model without making the promised connection. | In the existing Teach block, draw the six-by-six array with one dot inside each unit square. Label the side 6 units and the area `6 × 6 = 6^2 = 36 square units`. Then use the six layers for the cube. Carry the same explanation into `d108.md:41` and its home model. |
| `opener.md:10` | SOFT | handoff | “Save sums of powers for day 112” is broader than the reservation in `u06-4.md:36–37`. E111 itself requires the sum on day 111. The ticket and day page preserve the intended sequence. | Write “Keep sums of powers out of practice until E111 is collected. Show the worked sum contrast on day 112.” |
| `materials.csv:213` | SOFT | other | The Dot collections note directs the teacher to give only an assigned repair letter. `dots.md:12–24` has no lettered alternatives. `d108.md:16–17` correctly describes one master from which students make their own copies. | Replace the note with “Display one master in stages. Each student makes the drawings and completes the missing product on folder paper.” Keep `per=student` and `used_days=108`. |

**Counts:** 1 FIRM, 2 SOFT.

**Data fixes for the lead:** `materials.csv:213`, material `Dot collections`, change only `note` to the wording above.

**For the layer above:** `s06.md:265` requires 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257–260` permit 30 to 40 minutes on teaching days. Replace the unit's teaching-day home allocation with five opening, ten model, five guided, fifteen independent including explanation, and five exit minutes. Retain the separate assessment budgets. The four home pages already total 40 minutes. I have not failed them for following the course limit.

**For the layers below:** Carry the square-area correction into day 108. Restore the home instructions identified in the days report.

**Checked / not checked:**

- Checked all four day blocks against `days.csv:109–112`, the unit's goal map, retrieval, model withdrawal, reserved assessment items S6 and S9, and the section's planned questions, frames and contrasts.
- All four exit stems, answers and practice restrictions match `items.csv:968–971` exactly. The practice and exit references resolve.
- Both verbose day-shape reports returned zero engine deviations, including the plan report covering 131 teaching days.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-6` returned zero failures. Direct nonprinting lesson checks found no failures in the three pieces.
- Checked source-credit correspondence against the local source rows. No external factual verification was requested for this assigned read. No finding rests on memory.
- Independent timing and question-quality reviews are outside this assignment. Printed page fit was not verified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-6:6.4": {"courses/math-grade-6/u06-4/contrasts.md": "79551c5044601a83", "courses/math-grade-6/u06-4/dots.md": "0becd6386a79004a", "courses/math-grade-6/u06-4/opener.md": "39084349d0ff69d5", "docs/courses/math-grade-6/u06-4.md": "47a23db41759341d"}} -->
