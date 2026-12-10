STATUS: PASS
Line: delta for frame and ss health-grades-k-to-2 (layer-above fix from the unit plan lead reads)

Why: the lead reads of units 6 and 12 (2026-12-10) found days.csv slips the unit plans copy and cannot fix.

## Changes (exact replacements)
- days.csv day 30 note: HECAT.PHW.HBO1, HBO3 -> HECAT.PHW.HBO1, HBO5. Day 30 teaches germs and the cough-and-wash card; data/standards/hecat-topics.txt gives HBO3 as protecting eyes and ears and HBO5 as stopping the spread of germs.
- days.csv day 31 note: HECAT.PHW.HBO4, HBO5 -> HECAT.PHW.HBO3, HBO4, HBO5. Day 31 teaches eyes, ears and skin and the pairs hold the cough-and-wash card.
- days.csv day 59 note: the dentist sentence was kept 'if the HECAT PHW read lists it', but the scope (line 137) already settled it as kept and the HECAT PreK-2 list does not name it; now 'one sentence that dentists give checkups too (scope settles it; HBO11 checkups).' HBO11 is seeing health workers for checkups and screenings.
- frame.md unit 12 row candidate cell: 'Candidate settled: dental checkups kept as one sentence inside the doctor-or-nurse day (day 59), 0 days', matching the scope.
- s06.md and s12.md Day list rows copied word for word from the new notes.

Not changed: the reader's suggested cough-and-wash row for the frame's Models carried table. That table lists the progression's step cards (model_in/model_out), and g1-phw-stop-germs names no model, so the row would disagree with the progression. unitplan.py check: 0 failures over all 17 units; days.csv parses.

RIPPLE: yes, units 6 and 12 (Day list copies), filed separately. No day moved; no other unit copies these notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

<!-- read-hashes {"frame:health-grades-k-to-2": {"docs/courses/health-grades-k-to-2/frame.md": "61307553a01a5c4e"}, "ss:health-grades-k-to-2": {"data/plans/health-grades-k-to-2/days.csv": "018e69c40f3f6f16", "docs/courses/health-grades-k-to-2/scope-and-sequence.md": "459c98eac7401898"}} -->
<!-- read-kind delta -->
