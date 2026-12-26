STATUS: PASS
Line: delta unit:music-grades-9-to-12:2
RIPPLE: none

What changed: the note on days 17, 18, 41 (lines 163, 164, 187). A room with no device used to perform "the excerpt from the score card" of a work that is under copyright. Now the work is described from its linked page and the teacher or class performs a public domain or course-made exemplar. This follows the frame's Devices rule (frame.md 159 to 165). No goal, code, kind, day number or minute changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s02.md: 163, 164, 187 | SOFT | "from the card" does not say which card; other rows of the course say "score card", and the frame asks for a printed score card. | Old: "a public domain or course-made exemplar from the card". New: "a public domain or course-made exemplar from the score card". Same words in days.csv first. |
| docs/courses/music-grades-9-to-12/s02.md: 93, 94, 115 (goal map days 17, 18, 41) | SOFT | The exits ask for a passage in Haru no Umi, Leyendas and Scenes from Traditional Life. A room with no device hears an exemplar, not the work, so its exit has to be about the exemplar. The plan does not say so. The old note had the same gap and also asked for a performance of a protected score. | Add to each exit shape: "(no-device rooms: in the exemplar)". |
| docs/courses/music-grades-9-to-12/s02.md: section 10, Still to make | SOFT | The list has "PD score cards" but does not name an exemplar for days 17, 18 and 41. | Add "no-device exemplar score cards for days 17, 18 and 41". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none that blocks. The wording "from the card" comes from days.csv, so that soft fix starts there.
For the lower layers: none written yet (no section plan or day page for this course). When they are, each day above needs its exemplar named, with teacher preparation notes (frame.md 161 to 163).
Checked:
- Every row of this unit's day list matches data/plans/music-grades-9-to-12/days.csv word for word (compared by script).
- The parent diff: its rows for this unit carry the same note change.
- Miyagi, Frank and Euba are all "described and linked, not copied" in section 2, so the new note fits them; Mussorgsky, public domain, is not on a changed row.
- The day 47 sitting uses two public domain pieces (Schumann, Grieg) with score cards and is not touched; its minutes are 3 + 5 + 35 + 2 = 45.
Fixed and re-checked: none, no page was edited. unitplan.py check: not run.

<!-- read-hashes {"unit:music-grades-9-to-12:2": {"docs/courses/music-grades-9-to-12/s02.md": "6c6bdba81c0b59db"}} -->
<!-- read-kind delta -->
