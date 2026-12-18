STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:21
RIPPLE: none

The diff changes the day 223 example, shortens the day 225 response, switches the scale in the day 219 and 224 table rows, and rewrites the day 224 marking time so that each five takes two consecutive visits (305 s), which needs two assessors or a second supervised block. The scale switch and the response line are fine (5 + 20 + 5 = 30). The marking time could not run: with one adult, 6 x 305 s is 30.5 minutes against an 18-minute assessment block, the text sends the gap to a second assessor and the lead, and it breaks the days.csv day 224 note ("two to three minutes a group"). Fixed with a single three-minute visit per five.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s21.md:79 | FIRM | Day 224 assessment needs two assessors or a second block (305 s a five); one adult cannot run it in 18 minutes, and it contradicts days.csv day 224's two to three minutes a group. | One 30-second turn per child (dance 10 s, cue recall 3, moving sentence 15, mark 2); 5 x 30 + 30 = 180 s; closure for any unfinished sentence. |
| s21.md:63 | SOFT | "describing each as it happens after changing the height of the curl" reads awkwardly. | Not changed. |
| s21.md:79 | SOFT | "Complete interrupted watches under supervision before coaching" is vague. | Not changed. |

Counts: 1 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 224: 3 + 4 + 18 + 5 = 30; six visits x 180 s = 18 min; new turn 10 + 3 + 15 + 2 = 30 s.
- Item 2 sample sentence is about 12 words, about 6 to 8 s spoken while moving, fits 15 s.
- Day 225: 5 + 20 + 5 = 30.
- Scale matches DEFAULTS.md line 11; "not yet seen" tactic matches frame.md row 20.
Fixed and re-checked:
1. s21.md:79 day 224 marking time re-timed to one three-minute visit per five, one adult.
unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s21.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:21": {"docs/courses/physical-education-grades-k-to-2/s21.md": "73e22076543db10b"}} -->
<!-- read-kind delta -->
