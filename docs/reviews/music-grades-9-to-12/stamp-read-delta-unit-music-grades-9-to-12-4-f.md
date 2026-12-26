STATUS: PASS
Line: delta unit:music-grades-9-to-12:4
RIPPLE: none

What changed: the note on days 81, 82, 83, 85, 86, 112 (lines 170, 171, 172, 174, 175, 201). A room with no device used to perform "the excerpt from the score card" of a work that is under copyright. Now the work is described from its linked page and the teacher or class performs a public domain or course-made exemplar. This follows the frame's Devices rule (frame.md 159 to 165). No goal, code, kind, day number or minute changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s04.md: 170, 171, 172, 174, 175, 201 | SOFT | "from the card" does not say which card; other rows of the course say "score card", and the frame asks for a printed score card. | Old: "a public domain or course-made exemplar from the card". New: "a public domain or course-made exemplar from the score card". Same words in days.csv first. |
| docs/courses/music-grades-9-to-12/s04.md: 201 (day 112) and its goal map row | SOFT | The day compares two performances of one studied work. With no device the note gives one performance of an exemplar; the frame asks for "any contrasting versions the comparison needs". It can run, since the class can perform the exemplar two ways, but the note does not say it. | Old: "performs a public domain or course-made exemplar from the card". New, day 112 only: "performs a public domain or course-made exemplar two ways from the score card". |
| docs/courses/music-grades-9-to-12/s04.md: goal map days 82, 83, 85, 86 | SOFT | The exits name a technique in the protected work; a no-device room can only hear one in the exemplar. | Add "(no-device rooms: in the exemplar)" to each exit shape. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none that blocks. The wording "from the card" comes from days.csv, so that soft fix starts there.
For the lower layers: none written yet (no section plan or day page for this course). When they are, each day above needs its exemplar named, with teacher preparation notes (frame.md 161 to 163).
Checked:
- Every row of this unit's day list matches data/plans/music-grades-9-to-12/days.csv word for word (compared by script).
- The parent diff: its rows for this unit carry the same note change.
- Bonds, Ballard, Shaw and Takemitsu are all "described and linked, not copied" in section 2, so the new note fits all six rows.
- Ballard: the exemplar is public domain or course-made, so the note does not ask anyone to perform or imitate Quapaw or Cherokee music. Bonds: the spiritual words stay unsung.
- The day 81 content note agrees in the day row, the hook, section 2 and the family note, and with the parent days.csv change.
- The day 115 sitting uses Curio Class originals and is not touched; 3 + 5 + 35 + 2 = 45.
Fixed and re-checked: none, no page was edited. unitplan.py check: not run.

<!-- read-hashes {"unit:music-grades-9-to-12:4": {"docs/courses/music-grades-9-to-12/s04.md": "afd5b69ff5b7d7f6"}} -->
<!-- read-kind delta -->
