STATUS: PASS
Line: section math-grade-3 7.3

Read in full: docs/courses/math-grade-3/u07-3.md, the nine pieces (opener, hands, matches, jumps, time-cues, schedule, ticket-125/126/127), s07.md, the days.csv rows 125-127, and the items, wrongs, errors and handbacks rows for the section. Every clock SVG was decoded: 60 ticks, hand angles (matches 1:32 and 9:24, the 7:22 long hand, jumps 2:42 and 3:06, time-cues 6:54 and 2:36, Ticket 125 at 4:56 with numeral 5 covered, Ticket 126 close at 8:11). The minute lines hold 24, 31 and 25 equal gaps, and the 16-minute arc ends at 5:00. Every figure and key was re-derived. The plan agrees with the unit plan and data. No FIRM found; plan check PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/u07-3.md section 3 (X127, J) against section 4 (J row) | SOFT | other | X127's J wrong is 12:25 p.m., reached by moving backward. The J row (copied from errors.csv) says "starting later ... beside starting earlier", the opposite direction. | Data fix, see below. Day 127 Tomorrow already words J correctly ("going back from the known start"). |
| docs/courses/math-grade-3/u07-3.md section 2 | SOFT | handoff | It omits that 7.2's volume feedback travels through to 128 (7.2 plan and 7.4 day 128 both say so; d127 Tomorrow carries it). | Optional: add "Carry 7.2's volume feedback to 128." |
| courses/math-grade-3/u07-3/time-cues.md (J row) | SOFT | other | Same J direction mismatch as above. The cue shows "Start later (J)" but the X127 slip errs by starting earlier. | Follows the errors.csv fix. |
| docs/courses/math-grade-3/u07-3.md section 6 | SOFT | other | Some day lines read as stitched fragments, e.g. day 125 Together: "rebuild The circle ... with a Paper clock". | Taste only; no change. |
| courses/math-grade-3/u07-3/matches.md | SOFT | other | Two faces and two labels is guessable by the short hand alone. This is practice, not an exit. | None. |
| schedule.md and d127 | SOFT | other | The page prints a "Work space" box, while d127 says to draw on the blank back of the plain sheet. | None. |

Counts: 0 FIRM, 6 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: data/plans/math-grade-3/errors.csv, row stretch 7, letter J: change `example` to "127 and 128, moving back from a known start to find a later time (J) beside moving forward." Change `if_many` to "Put the known time on a time tape, mark the unknown after or before it by the story, and jump that way." Evidence: wrongs.csv s07-X127 J = 12:25 p.m. (12:49 minus 24), which is the reverse of the current example. After that, the plan section 4 J row and time-cues.md J row should be re-copied.
For the layer above: none
For the layers below: none. Days 125-127 are read in the days report.
Checked / not checked:
- Checked: standards quotes, days, kinds, minutes against days.csv, exits against items and wrongs word for word, errors G, H, I and L against errors.csv, piece geometry, handbacks, rule 4 (no exit numbers reused), US spelling, no em dashes.
- Not checked: art quality (out of scope), docs/reviews, git.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (daycheck 0 FAIL, unitplan PASS)

<!-- read-hashes {"section:math-grade-3:7.3": {"courses/math-grade-3/u07-3/hands.md": "b6d8c096b77dd256", "courses/math-grade-3/u07-3/jumps.md": "14b33a3da58c62c2", "courses/math-grade-3/u07-3/matches.md": "496ce11a9854722b", "courses/math-grade-3/u07-3/opener.md": "04f5ca6f1f3ba942", "courses/math-grade-3/u07-3/schedule.md": "fec79bad5554740d", "courses/math-grade-3/u07-3/ticket-125.md": "8427c6b0ef4478ed", "courses/math-grade-3/u07-3/ticket-126.md": "4134727ec5d4a38f", "courses/math-grade-3/u07-3/ticket-127.md": "53c10fc423989288", "courses/math-grade-3/u07-3/time-cues.md": "e65c8b4e882facd5", "docs/courses/math-grade-3/u07-3.md": "db1b1a19bd7d897c"}} -->
