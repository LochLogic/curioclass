STATUS: PASS
Line: delta ss theater-grades-9-to-12 (frame ripple, fix pass)

The frame's content-notes bullet now names every studied work APPROACH "Sensitive ground" covers, each with the day it is first met, "sent on the first day named, even where the scene is never read or staged". The scope and days.csv now carry the same note on each day the frame names, with the frame's own reason. Days 68, 224 and 417 already carried it. Day 328 records that the note for Macbeth and Les Atrides went out on day 327, the first day named. No day, kind, assessment or count changed. sequence.py check: 0 failures. gate.py: 0 failing lines; the course has no stored baseline because the frame was already uncommitted before this pass, so the gate reports "no baseline" (exit 2), with nothing failing.

| Where | What changed |
|---|---|
| days.csv day 102 | note: content note to students and families (The Rez Sisters: a described rape and a death), sent this day |
| days.csv day 220 | note: content note (The Pot of Gold: its plot turns on a rape before the play begins), sent this day |
| days.csv day 327 | note: content note (Macbeth and Les Atrides: killings), sent this day, covers day 328 |
| days.csv day 328 | note: the content note for Macbeth and Les Atrides went out on day 327 |
| days.csv day 362 | note: content note (The Rover: a threatened assault), sent this day, the scene never staged |
| days.csv day 434 | note: content note (Fuenteovejuna: the abuse of village women and a killing), sent this day, neither staged |
| days.csv day 519 | note: content note (A View from the Bridge: a killing), sent this day |
| scope-and-sequence.md:107 | unit 4 Sensitivity: The Rez Sisters content note, day 102 |
| scope-and-sequence.md:161 | unit 8 Sensitivity: The Pot of Gold content note beside Sweat's, day 220 |
| scope-and-sequence.md:215 | unit 12 Sensitivity: Macbeth and Les Atrides content note, day 327 |
| scope-and-sequence.md:227 | unit 13 Sensitivity: The Rover content note, day 362 |
| scope-and-sequence.md:251 | unit 15 Sensitivity: Fuenteovejuna content note, day 434 |
| scope-and-sequence.md:286 | unit 17: new Sensitivity bullet, A View from the Bridge content note, day 519 |

RIPPLE: none

<!-- read-kind delta -->
<!-- read-hashes {"ss:theater-grades-9-to-12": {"data/plans/theater-grades-9-to-12/days.csv": "72cc9ca6f69369a4", "docs/courses/theater-grades-9-to-12/scope-and-sequence.md": "2d6f396c93470cc0"}} -->
