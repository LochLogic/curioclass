STATUS: PASS
Line: delta unit:music-grades-9-to-12:11
RIPPLE: none

What changed: the note on days 321, 325 (lines 99, 103). A room with no device used to perform "the excerpt from the score card" of a work that is under copyright. Now the work is described from its linked page and the teacher or class performs a public domain or course-made exemplar. This follows the frame's Devices rule (frame.md 159 to 165). No goal, code, kind, day number or minute changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s11.md: 99, 103 | SOFT | "from the card" does not say which card; other rows of the course say "score card", and the frame asks for a printed score card. | Old: "a public domain or course-made exemplar from the card". New: "a public domain or course-made exemplar from the score card". Same words in days.csv first. |
| docs/courses/music-grades-9-to-12/s11.md: 47 | SOFT | "Curio Class original three-section orchestral reduction score card" could be read as a reduction of Landscapes, which the frame rules out for a protected work. Line 51 and section 8 say only "Curio Class original three-section score card". | Old: "Curio Class original three-section orchestral reduction score card". New: "Curio Class original three-section score card". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none that blocks. The wording "from the card" comes from days.csv, so that soft fix starts there.
For the lower layers: none written yet (no section plan or day page for this course). When they are, each day above needs its exemplar named, with teacher preparation notes (frame.md 161 to 163).
Checked:
- Every row of this unit's day list matches data/plans/music-grades-9-to-12/days.csv word for word (compared by script).
- The parent diff: its rows for this unit carry the same note change.
- Sonic Meditations and Landscapes are both described and linked, not copied, in section 2; Alla Turca is public domain and is on no changed row.
- Day 326 already gives no-device rooms a Curio Class original for the Landscapes part, which agrees with the new day 325 note.
- Day 326 minutes: 3 + 5 + 34 + 3 = 45.
Fixed and re-checked: none, no page was edited. unitplan.py check: not run.

<!-- read-hashes {"unit:music-grades-9-to-12:11": {"docs/courses/music-grades-9-to-12/s11.md": "88eb8f5aec9a20c9"}} -->
<!-- read-kind delta -->
