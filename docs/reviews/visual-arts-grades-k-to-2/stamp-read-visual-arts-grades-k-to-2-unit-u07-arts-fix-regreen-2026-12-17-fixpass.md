STATUS: PASS
Line: delta unit:visual-arts-grades-k-to-2:7
RIPPLE: none

The only change is the day 103 row in the day list, now copied from days.csv: the goal names "a black-on-black plate" and the note says "a Martinez black-on-black vessel (a jar or a plate)". The last final read failed on jar versus plate. Every layer now agrees on that point:
- The frame (unit 7) says "a black-on-black vessel (a jar or a plate)" in both the works and the safety column.
- Scope says "the Martinez vessel, a jar or a plate (103)" and "the Martinez vessel (day 103)".
- days.csv day 103 names the plate in its goal.
- s07 uses the plate throughout: hook, closing claim, Works (*Plate with Four-Part Geometric Pattern*, AIC 104930, geometric only, no Avanyu), readiness check, unseen-work exclusions, family note in English and Spanish, and sources.

No "jar" remains in s07 except the quoted days.csv note, which allows a plate. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s07.md:20 | SOFT | The AIC page (artic.edu/artworks/104930) returned 403 to an automated fetch, so plate facts (ca. 1933, no Avanyu) could not be re-checked from here. They are unchanged since the last passing read; per the standing rule this is a browser check for the lead. | none |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- grep for "jar" across frame.md, scope-and-sequence.md, days.csv and s07.md: only the "vessel (a jar or a plate)" wording remains; no layer names a jar alone.
- The day 103 row in s07 matches days.csv word for word.
- Sensitivity steps (museum page plus a San Ildefonso Pueblo or Pueblo-run source first; no copying of Pueblo designs) agree across the frame, days.csv and s07.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:7": {"docs/courses/visual-arts-grades-k-to-2/s07.md": "6acdd26898a48f3c"}} -->
<!-- read-kind delta -->
