STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:22
RIPPLE: none

The diff rewords the carried line, notes that health unit 13 is only planned and gives only the watcher rule (so PE teaches all three water rules on day 229), changes the item 3 and 4 samples and splits item 4 into two prompts, re-times day 236 as individual 45-second look-back accounts, re-times days 238 and 239 (skill visits plus two six-minute knowledge blocks answered by covered drawings or signs), shortens day 240 and switches the scale in field 7 and the days.csv rows. The scale switch is correct. The timings add up, the health claim is supported (health s13 item 7, Lee at the pool), and drawings are an answer mode DEFAULTS.md allows. Nothing fails.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s22.md:95 | SOFT | Very clipped ("Ask 2a.", "Review links after class."); hard for a teacher to follow. | Not changed. |
| s22.md:95 | SOFT | Only two 45-second closure clarifications for 15 drawn answer sets may leave ambiguous drawings unresolved until day 240. | Not changed. |
| s22.md:57 | SOFT | The new item 3 sample (pins) leans on a kindergarten station; any familiar task works. | Not changed. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Days 238 and 239: 3 + 2 + 21 + 2 + 2 = 30; skill 3 x (60 + 100 + 20) = 540 s; knowledge 2 x 6 min = 720 s; total 1260 s = 21 min. In each six-minute block, 60 s floor waves + 6 x (45 + 5) = 360 s.
- Day 236: 3 + 2 + 23 + 2 = 30; 6 x 230 s = 23 min; 5 x 45 + 5 = 230 s; warm-up scan 6 x 20 = 120 s.
- Day 240: 3 + 4 + 18 + 2 + 3 = 30.
- Health K to 2 s13 day 66 item 7 is the Lee watcher rule; days.csv day 229 lists the three rules PE now teaches.
- Pins: K unit 3 roll-to-the-pins station (s03 day 28).
- Scale matches DEFAULTS.md line 11 and the days.csv day 238 to 240 notes.
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s22.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:22": {"docs/courses/physical-education-grades-k-to-2/s22.md": "3ad2123cef2de5a1"}} -->
<!-- read-kind delta -->
