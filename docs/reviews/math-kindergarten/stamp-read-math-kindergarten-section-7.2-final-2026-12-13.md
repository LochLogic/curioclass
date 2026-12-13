STATUS: PASS
Line: section math-kindergarten 7.2

Read cold, in full: the section plan docs/courses/math-kindergarten/u07-2.md and its ten pieces (opener.md, teacher-key.md, practice-123/124/125.md, exit-123/124/125.md, exit-box-124/125.md), judged against s07.md (in full), the days.csv rows 123 to 125, their items.csv, wrongs.csv, materials.csv, errors.csv and handbacks.csv rows, DEFAULTS.md, LESSON-DAY.md, the math lens and the AGENTS.md read rules. The plan agrees with the unit plan and data on days, kinds, goals, codes, minutes (5/10/9/12/16/8, 5/10/6/12/16/11, 5/10/7/12/16/10), exits, F3 cells 69 to 152, the E122a roster (4 to 9, 10 to 15, 16 to 21) and the exit roster (13 to 30). Every number, picture and key on the pieces is right: the exit-123 build is three squares and four triangles; the exit-box-125 strip has seven filled places (1, 2, 4, 5, 7, 9, 10), so three are empty; practice-124 shows six squares with one crossed; practice-125 shows eight and two under a false 8 + 1 = 10 to correct. No child page prints a key. Two FIRMs were found and fixed; the read passes as fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u07-2/exit-123.md:73 | FIRM | other | The three equations the child must link to print at font-size 23 in a 640 x 315 picture capped at 2.25 in tall: 23 x 2.25/315 = 0.164 in, about 12 point. DEFAULTS.md sets 18 point, and five-year-olds must draw a line to the numeral 3 and the numeral 4. | Done: the equation boxes are now 230 x 50 at x 400, y 140/198/256, with text at font-size 35 (35 x 2.25/315 = 0.25 in, about 18 point). The order, the equations and the build are unchanged. |
| docs/courses/math-kindergarten/u07-2.md:23 | FIRM | content | E123 lists the "shuffled" cards as 7 = 3 + 4, 7 = 2 + 5, 7 = 1 + 6. That puts the matching equation first, which contradicts items.csv s07-X123 steps, the exit slip and teacher-key (2 + 5, 3 + 4, 1 + 6). A teacher who reads them in the plan's order puts the answer first. | Done: "Read shuffled cards 7 = 2 + 5, 7 = 3 + 4 and 7 = 1 + 6, top to bottom, neutrally." |
| data items.csv s07-K123-whole (rendered at d123 Rehearsal) | SOFT | key | The not-yet-seen wrong answer is "Counts just the arriving triangles as the whole", but the day 123 puzzle is a static build with nothing arriving. | Data fix below. |
| docs/courses/math-kindergarten/u07-2.md:33; days.csv 125 | SOFT | other | E125c (s07-P125-exitbox) is the only K.OA.A.4 evidence on day 125, but days.csv `exit`/`shows` and the unit plan's U3/U6 do not name it. Day 124's removal Exit box is named there. | Data fix and layer-above note below. |
| courses/math-kindergarten/u07-2/opener.md:29 | SOFT | other | exit-box-125 prints on Side 2 of the practice sheet children use all day. Only "Cover Side 2" keeps it unseen before its turn, while day 124 uses a separate card. | Optional: print exit-box-125 as a separate card like day 124. Not changed. |

Counts: 2 FIRM, 3 SOFT.
Items whose printed task or key changed: s07-X123 (type size of its printed equations only; wording, order, build and key unchanged).
Data fixes for the lead:
- wrongs.csv and items.csv `samples` for s07-K123-whole: replace "Counts just the arriving triangles as the whole." with "Counts just the two triangles as the whole." (SOFT).
- days.csv day 125: `exit` "s07-X125a s07-X125b" -> "s07-X125a s07-X125b s07-P125-exitbox". `shows` add "; find the partner of ten = s07-P125-exitbox", mirroring day 124's s07-P124-exitbox-removal (SOFT).
For the layer above: s07.md U3 has a row for s07-P124-exitbox-removal but none for s07-P125-exitbox. Add the row "125 | s07-P125-exitbox | K.OA.A.4 | Fill the empty part to make ten. | 3 new marks, since 7 + 3 = 10. | Adds two and calls nine ten." and add it to U6 day 125's Exit cell. Evidence: items.csv s07-P125-exitbox and plan E125c. Without it, K.OA.A.4, a day 125 code, has no listed exit in the unit plan.
For the layers below: d123 never reviews the u01-4 Counted-uncounted boundary that plan field 5 names (fixed in d123). Day 124's exit (5 + 2) uses the same numbers as game move G124-4 (5 - 2). Details are in days-7.2.md.
Checked / not checked:
- Checked: plan fields 1 to 11 against s07.md and days.csv; every piece's picture counted; each key on teacher-key; reserved-case separation; error letters H, I, J, N against the unit register; handbacks.csv routes; materials names.
- Checked: F3, E122a and exit rosters for coverage of 30 children.
- Not checked: other sections' pieces beyond the u07-1 day 122 lines and the u07-3 d126 Return lines my days hand to; I did not blind-solve all check items (left to the key read).
The read found 2 FIRM. Fixed and re-checked:
1. exit-123.md: the equation text was enlarged to about 18 point; the picture's layout was verified to stay inside the viewBox and clear of the build.
2. u07-2.md E123: the card order now matches items.csv and the slip.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-kindergarten:7.2": {"courses/math-kindergarten/u07-2/exit-123.md": "75545c513e98a7f3", "courses/math-kindergarten/u07-2/exit-124.md": "0eba590eec49bf1d", "courses/math-kindergarten/u07-2/exit-125.md": "b450112718954fd4", "courses/math-kindergarten/u07-2/exit-box-124.md": "0af0c5e0c90fecb3", "courses/math-kindergarten/u07-2/exit-box-125.md": "387087eeb69c4d1d", "courses/math-kindergarten/u07-2/opener.md": "605e714017ffc4e9", "courses/math-kindergarten/u07-2/practice-123.md": "55c6638634609c55", "courses/math-kindergarten/u07-2/practice-124.md": "9fcd9c1fcb20f97d", "courses/math-kindergarten/u07-2/practice-125.md": "cd6a31498332544d", "courses/math-kindergarten/u07-2/teacher-key.md": "1c992882dd55080a", "docs/courses/math-kindergarten/u07-2.md": "d2a608d2d7a257d3"}} -->
