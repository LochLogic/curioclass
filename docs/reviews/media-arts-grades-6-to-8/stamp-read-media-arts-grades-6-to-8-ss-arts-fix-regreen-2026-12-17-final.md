STATUS: PASS
Line: delta ss:media-arts-grades-6-to-8
RIPPLE: none

Scope changes: unit 2 now names two sections (2.1 days 15 to 22, methods, timing and the plan with its mockup; 2.2 days 23 to 32, roles, production, showing and assessment) and days.csv moves days 23 to 32 to section 2.2 with day numbers, kinds, codes and school days unchanged; unit 3's day-41 candidate now asks for a work suitable for grade 6, checked for its rating. days.csv goal and note text changed on days 4, 5, 15, 20, 35, 65, 113, 143 and 163 to carry the frame's fact fixes. The split falls at a natural break (planning finished on day 22, roles begin on day 23), all ten end-of-unit items in unit 2 sit in 2.2, and every unit plan's day list (all 12 units checked) still copies days.csv word for word. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| scope-and-sequence.md:128 | SOFT | The new section sentence is one long line while the rest of the paragraph wraps at about 120 characters. | Rewrap if touched. |
| scope-and-sequence.md:168 | SOFT | Same: the added clause runs past the wrap width. | Rewrap if touched. |
| days.csv day 15 | SOFT | "(about 1936; sources give 1935)" inside a longer parenthesis-heavy goal; fine but dense. | none needed |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- days.csv unit 2: days 15 to 22 section 2.1 (U, U, A, U, F, U, U, A), days 23 to 32 section 2.2 (U, F, A, A, A, A, A, A, C, R); counts 6 U, 2 F, 8 A, 1 C, 1 R = 18, as frame and s02.md state; assessed days 26, 27, 28, 31 all in 2.2.
- Every unit plan Day list (s01 to s12) matches its days.csv rows cell for cell (day, school day, kind, goal, codes, note): 0 mismatches.
- Fact checks for days 5, 15, 35 as in the frame report (Wikipedia plot and reel doubt; Vertov's four cities; Torino listing 1935, biography 1936).
- E.T. (1982) rated PG, suitable for grade 6 as the unit 3 plan records.
Fixed and re-checked: none. sequence.py check: 0 failures; plan.py check: 0 failures; unitplan.py check: PASS.

<!-- read-hashes {"ss:media-arts-grades-6-to-8": {"data/plans/media-arts-grades-6-to-8/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "b2016b1e4ddc33c5", "docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md": "1370d9d3dcb3f428"}} -->
<!-- read-kind delta -->
