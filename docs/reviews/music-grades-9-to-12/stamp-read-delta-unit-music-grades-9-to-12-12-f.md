STATUS: PASS
Line: delta unit:music-grades-9-to-12:12
RIPPLE: none

What changed: the note on days 327, 328, 331, 332, 338, 355 (lines 162, 163, 166, 167, 173, 190). A room with no device used to perform "the excerpt from the score card" of a work that is under copyright. Now the work is described from its linked page and the teacher or class performs a public domain or course-made exemplar. This follows the frame's Devices rule (frame.md 159 to 165). No goal, code, kind, day number or minute changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s12.md: 162, 163, 166, 167, 173, 190 | SOFT | "from the card" does not say which card; other rows of the course say "score card", and the frame asks for a printed score card. | Old: "a public domain or course-made exemplar from the card". New: "a public domain or course-made exemplar from the score card". Same words in days.csv first. |
| docs/courses/music-grades-9-to-12/s12.md: goal map days 328, 331, 332, 355 | SOFT | The exits mark a passage in the protected work; a no-device room can only mark one in the exemplar. The plan does not say so. | Add "(no-device rooms: in the exemplar)" to each exit shape. |
| docs/courses/music-grades-9-to-12/s12.md: section 10, still to make | SOFT | The list has "unseen score cards" but no exemplar for the no-device study days. | Add "no-device exemplar score cards for days 327, 328, 331, 332, 338 and 355". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none that blocks. The wording "from the card" comes from days.csv, so that soft fix starts there.
For the lower layers: none written yet (no section plan or day page for this course). When they are, each day above needs its exemplar named, with teacher preparation notes (frame.md 161 to 163).
Checked:
- Every row of this unit's day list matches data/plans/music-grades-9-to-12/days.csv word for word (compared by script).
- The parent diff: its rows for this unit carry the same note change.
- Saariaho, Chacon, Pärt and El-Dabh are all "described and linked, not copied" in section 2, so the new note fits all six rows.
- Chacon and El-Dabh: the exemplar is public domain or course-made, so nobody is asked to perform or imitate Diné, church or zaar practice.
- Section 8 already says "printed score cards plus linked descriptions" for the no-device path, which agrees.
- The day 361 sitting uses Curio Class originals and is not touched; 3 + 5 + 35 + 2 = 45.
Fixed and re-checked: none, no page was edited. unitplan.py check: not run.

<!-- read-hashes {"unit:music-grades-9-to-12:12": {"docs/courses/music-grades-9-to-12/s12.md": "6597883442dd9f3f"}} -->
<!-- read-kind delta -->
