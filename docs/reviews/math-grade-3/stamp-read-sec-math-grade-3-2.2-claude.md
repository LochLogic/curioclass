STATUS: PASS
Line: section math-grade-3 2.2

Read cold: docs/courses/math-grade-3/u02-2.md in full and the 15 pieces in courses/math-grade-3/u02-2/ (opener, tile-order, row-strips, stencil, unit-faces, scenery, scenery-units, floor-strips, printing-plate, side-table, pocket-divider, desk-patches, short-scale, story-cards, frame-practice). I checked them against s02.md, the days.csv rows for days 27 to 32, the items, wrongs and materials rows, DEFAULTS.md and ENGINES.md. The plan agrees with the data on days, kinds, codes, minutes, exits and wrong answers. Part minutes add to 60 on each day. Every exit key recomputes: 3 × 23 = 69; 8 + 2 + 7 = 17; five meter squares; 4 × 22 = 88; 14 × 7 = 98; 31 × 3 = 93. The piece geometry matches its numbers (stencil bands 8, 2 and 7 cm; scenery 3 over 2 at 25 mm per meter and 7.62 mm per foot; plate 22 by 4; divider 14 by 7 cm; patches 6, 13, 12 by 8 and 11 by 6 cm; row grids 3×4, 4×19, 4×15 and 5×12). No piece prints a key. One plan wording was unclear and is fixed. The faults I found were in the day pages (see the days report). Verdict: no FIRM left in the plan or pieces.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/u02-2.md:101 | SOFT (fixed) | other | "Trace the interval and cover the face again if the labels match" does not say which match triggers the reteach. | Changed to "if both labels name the same unit" (error A shape). Day 28 matches. |
| courses/math-grade-3/u02-2/tile-order.md (svg) | SOFT | content | The right side is labeled "3" with no unit, while the top reads "23 units". The plan says length labels. | Not changed. Optional: label it "3 units". |
| courses/math-grade-3/u02-2/row-strips.md (grid 1) | SOFT | engine | The retrieval array prints its row brackets, so "bracket any missed row" repairs something already drawn. | Not changed. Optional: print grid 1 without brackets. |
| courses/math-grade-3/u02-2/unit-faces.md (teacher_note) | SOFT | other | The note says "five-cell strips from spare inch rows", but the printed inch rows hold six cells. | Not changed. The adult trims a row to five cells (days 28 before class). |
| courses/math-grade-3/u02-2/printing-plate.md | SOFT | other | The plate is a reduced drawing but is not marked "Reduced drawing" as scenery.md is. | Not changed. Optional: add the line. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s02-X27 stem: add what the tiles are for, e.g. "Someone ordered 68 unit tiles to cover this rectangle." The present stem does not say the 68 tiles are meant to cover Tile order. Key and wrongs unchanged. (Printed stem, so the lead's call.)
- items.csv s02-P27-1: code is 3.OA.A.1, which is not a day 27 code (3.MD.C.7a; 3.MD.C.7b; 3.OA.C.7). Suggest 3.OA.C.7 or record as grade 2 retrieval.
- items.csv s02-P28-2, s02-P31-2, s02-P31-3: skills m3-area-concepts and m3-area-multiply for ruler retrieval. days.csv rows 28 and 31 list m2-measure-with-tools as the retrieved skill; suggest skill m2-measure-with-tools.
For the layer above:
- s02.md section 5, Owner column, items 3 and 4 (and 1, 2, 5): every row reads "section 2.3". The 2.2 plan (u02-2.md:21) claims items 3 and 4 as owned (3.MD.C.6 on days 28 and 29; 3.MD.C.7a on days 27 and 31), and UNIT-PLAN.md field 3 has each section list the item numbers it owns. Change the Owner of item 3 and item 4 to "section 2.2" (items 1 and 2 to "section 2.1"; item 5 shared with 2.2 on day 32 for 3.MD.C.7b). I left the 2.2 plan as is.
- s02.md goal map, day 29: exit kind "recognize" and shape "Pick the best square unit for a new surface", but s02-X29 asks the child to choose and then show a labeled exact cover (produce). Suggest kind "produce".
For the layers below: day faults are in the days report (days 29, 30 and 32: warm-up minutes; day 30: On your own work for children outside the group). All three are fixed in place.
Checked / not checked:
- Checked: plan against s02, days.csv, items, wrongs, materials and handbacks; every exit key by recomputing; every piece against the numbers it must carry; error table against the day Tomorrow lines; grade 2 day references (day 41, 137, 138; sections 3.1 and 3.2) against grade 2 days.csv; section minutes; all three mechanical checks.
- Not checked: art quality; the other sections' pieces (u02-1, u02-3); the unit plan's other sections.
The read found 0 FIRM. Fixed and re-checked: none in plan or pieces (one SOFT wording fix at u02-2.md:101).
Checks after fixes: clean (daycheck 0 FAIL; unitplan PASS docs/courses/math-grade-3/u02-2.md; dayshape no lines for these days)

<!-- read-hashes {"section:math-grade-3:2.2": {"courses/math-grade-3/u02-2/desk-patches.md": "2c39020adc482c94", "courses/math-grade-3/u02-2/floor-strips.md": "30bedd49e6b20f1d", "courses/math-grade-3/u02-2/frame-practice.md": "b2e3a0acc6e8bc74", "courses/math-grade-3/u02-2/opener.md": "b291b5eb064051c5", "courses/math-grade-3/u02-2/pocket-divider.md": "7fec7859a6b16487", "courses/math-grade-3/u02-2/printing-plate.md": "e20c52ff5e676073", "courses/math-grade-3/u02-2/row-strips.md": "e3fc017fc4765442", "courses/math-grade-3/u02-2/scenery-units.md": "895e13ca7e4fb024", "courses/math-grade-3/u02-2/scenery.md": "4c02a7b7bc988881", "courses/math-grade-3/u02-2/short-scale.md": "4d8845b0394c3058", "courses/math-grade-3/u02-2/side-table.md": "5b49d3db80a3f95b", "courses/math-grade-3/u02-2/stencil.md": "1b5cbc39740176f1", "courses/math-grade-3/u02-2/story-cards.md": "6443528439cab2d5", "courses/math-grade-3/u02-2/tile-order.md": "c0dc467e7146ecaf", "courses/math-grade-3/u02-2/unit-faces.md": "bcf8cab9c54d5ad6", "docs/courses/math-grade-3/u02-2.md": "c44f4941c24be540"}} -->
