STATUS: PASS
Line: delta unit:music-grades-9-to-12:8
RIPPLE: none

What changed: the note on day 208 (line 166). A room with no device used to perform "the excerpt from the score card" of a work that is under copyright. Now the work is described from its linked page and the teacher or class performs a public domain or course-made exemplar. This follows the frame's Devices rule (frame.md 159 to 165). No goal, code, kind, day number or minute changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s08.md: 166 | SOFT | "from the card" does not say which card; other rows of the course say "score card", and the frame asks for a printed score card. | Old: "a public domain or course-made exemplar from the card". New: "a public domain or course-made exemplar from the score card". Same words in days.csv first. |
| docs/courses/music-grades-9-to-12/s08.md: goal map day 208 | SOFT | The exit labels sections of He Luting's The Cowherd's Flute; a no-device room needs a ternary exemplar to do the same skill, and none is named. | Add "(no-device rooms: in a ternary exemplar)" to the exit shape, and the exemplar to "Still to make". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none that blocks. The wording "from the card" comes from days.csv, so that soft fix starts there.
For the lower layers: none written yet (no section plan or day page for this course). When they are, each day above needs its exemplar named, with teacher preparation notes (frame.md 161 to 163).
Checked:
- Every row of this unit's day list matches data/plans/music-grades-9-to-12/days.csv word for word (compared by script).
- The parent diff: its rows for this unit carry the same note change.
- He Luting's piece is "described and linked" with its score status waiting on a browser check, so the new note is the safe one. Mozart, Chopin and Gonzaga (days 203 to 205, 207) are public domain and rightly keep the score-card wording.
- The day 236 sitting uses its own printed score card and is not touched; 3 + 5 + 35 + 2 = 45.
Fixed and re-checked: none, no page was edited. unitplan.py check: not run.

<!-- read-hashes {"unit:music-grades-9-to-12:8": {"docs/courses/music-grades-9-to-12/s08.md": "8970dc073cdfdade"}} -->
<!-- read-kind delta -->
