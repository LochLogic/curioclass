STATUS: PASS
Line: section science-grade-6 2.5

Read cold: docs/courses/science-grade-6/u02-5.md in full and every piece in courses/science-grade-6/u02-5/ (opener, amount, ball, case-40, case-41, case-42, contact, doses, listener, repair, samples, tray, wall, workshop), against s02.md (fields 2 to 8 and the day list), days.csv rows 40 to 44 (all columns), items.csv, errors.csv and handbacks.csv rows for these days, DEFAULTS.md, ENGINES.md and the dayshape shape for the course. As found, the plan ran its engines on four of five day blocks, but the day 43 block had no Groups, Partners or Together part (the dayshape check named it), its ten-minute talk exit packed ten one-minute turns into ten minutes with nothing left for logs or directions, and day 42's Launch carried `Show: jot` with no teacher move. All three are fixed in the plan, with the matching day and opener edits. Pieces are accurate: tray ticks, ball grid lengths (6 then 4 spaces), Bath samples and Metal runs numbers all agree with their keys. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-6/u02-5.md:126 (day 43) | FIRM | engine, mechanical | Day 43 has no Groups, Partners or Together part (investigation order); dayshape named it in both reports. | Split "5 min. Launch: evidence synthesis" into "2 min. Launch: evidence synthesis" (the worked link) and "3 min. Together: the source's change" with `Show: jot` and the move "if fewer than most write a fall, redo the link with the bath as source and have each rewrite before M2". The opening still adds to days.csv opens_min 5. |
| docs/courses/science-grade-6/u02-5.md:130 (day 43) | FIRM | timing, one-adult | Exit in 10 minutes: 5 one-minute talks + 5 one-minute challenges = 10:00, with log hand-out and spoken directions (at least 60 to 90 s) on top, so 11 to 11.5 minutes. | 90 seconds for logs and directions, five 1-minute talks (5:00), five 40-second challenges (3:20): 9:50. Same change on the day's quoted script and in opener.md:15. |
| docs/courses/science-grade-6/u02-5.md:107 (day 42) | FIRM | engine (I2) | `Show: jot` then "Check for fixed input" with nothing the teacher does with what children wrote. | Added: "Check every prediction for fixed input; if fewer than most predict a smaller rise, point back to the dose rows and have each rewrite before the reveal." |
| docs/courses/science-grade-6/u02-5.md:87 (day 41) | SOFT | engine (I1) | The warm-up named a task only for the A group. | Fixed: "Everyone answers which bath reading shows the receiver gaining energy. Trace the bath arrow with the A group." |
| docs/courses/science-grade-6/u02-5.md:91 (day 41) | SOFT | one-adult | The teacher can't move fifteen pairs' agreed edits onto the chart inside 5 minutes after 90 seconds of tracing. | Move the chart transfer to after class, or post one edit per pair. Not changed. |
| docs/courses/science-grade-6/u02-5.md:106 (day 42) | SOFT | engine (I1) | Most of the warm-up retrieval is told by the teacher; the written line (P42-1) reads a new strip (fixed factors), and is retrieval only of the control idea. | Optionally have each write which Amount card sample holds more total energy. Not changed. |
| docs/courses/science-grade-6/u02-5.md:33 | SOFT | other | The E41 prompt is quoted twice in a row. | Delete the second quoted sentence. Not changed. |
| docs/courses/science-grade-6/u02-5.md:68 (day 40) | SOFT | engine (I2) | The Launch move only covers "A passes through"; it gives no threshold for reteaching. | Optional "if fewer than most predict E, replay ticks 0 to 2". Not changed. |

Counts: 3 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: the day 43 engine slot, the day 43 exit timing and the day 42 I2 move were also in d042.md and d043.md, and are fixed there (see days report).
Checked / not checked:
- Checked: every plan Day block against its day file (parts, minutes, Show:, engine and run lines); field 3 items against items.csv; handbacks 39 to 44 landing in their named parts; error letters against errors.csv; piece numbers against keys (Tray sequence, Ball grid, Bath samples, Metal runs, Measured input strips, Contact records).
- Checked: the days 40 and 42 safety notes against s02 field 8 (glasses, splash goggles, a teacher-only bath at or below 40 °C, oil disposal, wash-point arithmetic 3 x 45 s).
- Not checked: other sections' pieces beyond those named in leans_on (Bath pair, Speed strips, Closed cup readings read only where used); the M2 and M3 scoring after class.
The read found 3 FIRM. Fixed and re-checked:
1. u02-5.md day 43: Launch split into Launch 2 + Together 3 with `Show: jot` and a move.
2. u02-5.md day 43 and opener.md:15: challenge turns cut to 40 seconds, 90 seconds named for logs and directions (9:50 of 10).
3. u02-5.md day 42 Launch: teacher move added to `Show: jot`.
Checks after fixes: clean (dayshape --verbose and --plans --verbose name no line in 2.5; lesson.py check has no FAIL in u02-5).

<!-- read-hashes {"section:science-grade-6:2.5": {"courses/science-grade-6/u02-5/amount.md": "f6c0699e22052543", "courses/science-grade-6/u02-5/ball.md": "7626ca01d4afa776", "courses/science-grade-6/u02-5/case-40.md": "68b5c510b174171d", "courses/science-grade-6/u02-5/case-41.md": "cbb5a270750a2c22", "courses/science-grade-6/u02-5/case-42.md": "efda0f9e60be6c25", "courses/science-grade-6/u02-5/contact.md": "fd2af51755e0328c", "courses/science-grade-6/u02-5/doses.md": "fac9559d4e0db7bf", "courses/science-grade-6/u02-5/listener.md": "1a137df14e54c89a", "courses/science-grade-6/u02-5/opener.md": "c43a8593a3ce1017", "courses/science-grade-6/u02-5/repair.md": "cdffc5cb9235ce40", "courses/science-grade-6/u02-5/samples.md": "a3688e8ea0af8d5a", "courses/science-grade-6/u02-5/tray.md": "423128c6e038e67f", "courses/science-grade-6/u02-5/wall.md": "20dc81b54386d894", "courses/science-grade-6/u02-5/workshop.md": "e77ea2cd88ab5ef9", "docs/courses/science-grade-6/u02-5.md": "42ffe63708e81c0e"}} -->
