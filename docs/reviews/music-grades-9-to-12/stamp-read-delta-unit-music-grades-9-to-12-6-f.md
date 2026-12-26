STATUS: PASS
Line: delta unit:music-grades-9-to-12:6
RIPPLE: none

What changed: the note on day 165 (line 109). A room with no device used to perform "the excerpt from the score card" of a work that is under copyright. Now the work is described from its linked page and the teacher or class performs a public domain or course-made exemplar. This follows the frame's Devices rule (frame.md 159 to 165). No goal, code, kind, day number or minute changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s06.md: 109 | SOFT | "from the card" does not say which card; other rows of the course say "score card", and the frame asks for a printed score card. | Old: "a public domain or course-made exemplar from the card". New: "a public domain or course-made exemplar from the score card". Same words in days.csv first. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none that blocks. The wording "from the card" comes from days.csv, so that soft fix starts there.
For the lower layers: none written yet (no section plan or day page for this course). When they are, each day above needs its exemplar named, with teacher preparation notes (frame.md 161 to 163).
Checked:
- Every row of this unit's day list matches data/plans/music-grades-9-to-12/days.csv word for word (compared by script).
- The parent diff: its rows for this unit carry the same note change.
- The day 165 prompt already says "or Curio Class vocal-texture exemplar in no-device rooms"; the new note now agrees with it.
- Shaw's Partita is described and linked in section 2. Mussorgsky (day 161) is public domain and rightly keeps the score-card wording.
- Day 166 scores no work on Partita, so no assessed item depends on the changed line.
Fixed and re-checked: none, no page was edited. unitplan.py check: not run.

<!-- read-hashes {"unit:music-grades-9-to-12:6": {"docs/courses/music-grades-9-to-12/s06.md": "1df21c0750e85d54"}} -->
<!-- read-kind delta -->
