STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2
RIPPLE: yes. Days 34, 109, 110, 111 and 122 changed in days.csv; the unit 3, 10 and 11 plans and pages should be seen to match. Those I opened do.

The scale is renamed in the check notes, the codes on days 34, 109 and 122 are filled in, and the unit 10 check notes say how conduct and feeling are recorded. Every added code is taught before and watched that day. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| data/plans/physical-education-grades-k-to-2/days.csv (days 21 and 31) | SOFT | The assess column is blank, while days 10 and 109, the same kind of closure watch, say observe. Pages d021.md and d031.md already say `assessment: observe`. | Old: assess empty. New: `observe` on days 21 and 31. |
| data/plans/physical-education-grades-k-to-2/days.csv (day 109) | SOFT | The note and codes now include two recorded conduct marks, but the goal names only the toss. | Old: "closure watch of the toss." New: "closure watch of the toss, an encouraging word and a kind act after a miss." |
| docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md:173 | SOFT | The unit 10 paragraph names the checks but not that conduct is recorded a day earlier. | Old: "Checks 110 and 111; respond 112." New: "Conduct is recorded on day 109 and carried. Checks 110 and 111; respond 112." |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none

For the lower layers: courses/physical-education-grades-k-to-2/u10-1/d109.md has no `assessment: observe` line.

Checked:
- Day 34, S3.2.7: the goal names an equipment rule and s03-X34d practices it.
- Day 109, S3.2.2 and S3.2.5: taught on days 103 and 106, asked by s10-E6 and s10-E7.
- Days 110 and 111, S3.2.1: asked by s10-E5 and s10-E5r. S3.2.2 and S3.2.5 are carried from day 109, and the notes say so.
- Day 122, S4.2.9: the goal names a calm step and s11-X122c practices it.
- No standard is claimed on these days that is not taught or watched. Space and never-at-faces wording is still in all the unit 10 notes, and the covered-balloon and latex wording is still in the unit 3 and unit 11 text.

Fixed and re-checked: none

<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "f6e1eea4a98fff21", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
<!-- read-kind delta -->
