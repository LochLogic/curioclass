STATUS: PASS
Line: section math-grade-3 8.2

I read the section plan docs/courses/math-grade-3/u08-2.md in full, all 14 pieces in courses/math-grade-3/u08-2/ (opener, strip, runs, scale, paths, repair, audit, tapes, patch, partners, tickets 139 to 143), s08.md, the days.csv rows 139 to 143, and the items, wrongs and handbacks rows the section owns. I checked the unit plan, DEFAULTS and ENGINES rules, and the pieces' geometry from their SVG coordinates. Verdict as found: the plan agrees with the unit plan and data (days, kinds, goals, codes, minutes, exits, keys, wrong answers, handbacks, tools, safety, items 4 and 5 owned). Every key and figure re-derives. The tickets are drawn to scale (the X139 notch is 10 by 7 cm with a 4 by 2 centered cut, the X141 trapezoid has 10, 20 and 13 sides, the X142 quadrilateral's fourth side is 17). I found no FIRM in the plan or pieces. One SOFT wording mismatch is fixed. Mechanical checks: daycheck 0 FAIL, unitplan.py PASS, no dayshape triage lines for 8.2.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/u08-2.md:64 | SOFT | other | The day 139 Together said "builds one run on a dotted outline". The only dotted outline is the 6 by 4 path of independent item P139-8, and the runs 2, 8, 2, 8 belong to the ticked 8 by 2 outline. A teacher could run the independent item in Together. | Fixed: "on the ticked 8 by 2 outline". |
| courses/math-grade-3/u08-2/partners.md | SOFT | other | The sheet prints "Last run, 10 units." and "Last run, 2 units." under each order. This is safe only because Before class (d143) cuts them into folded flaps. | None needed. The teacher_note already says to separate each order from its last run. |
| courses/math-grade-3/u08-2/ticket-140.md | SOFT | other | Two side-by-side dot patches at 3.5 mm spacing (22 by 12 dots each) are small for a grade 3 pencil. The 21-interval width in the plan forces this on a 160 mm slip. | None made. Option: stack the patches at about 5 mm spacing if the half slip is tall enough. |
| courses/math-grade-3/u08-2/partners.md, tapes.md | SOFT | other | Neither piece prints "Invented for practice." Both are used inside student pages that do print it. | None needed. |

Counts: 0 FIRM, 4 SOFT (1 fixed).
Items whose printed task or key changed: none
Data fixes for the lead: data/plans/math-grade-3/items.csv, row s08-X143, samples column: append " | 14 units adds two adjacent sides (F)." (plan section 3, wrongs.csv row "14 units,6+8,F" and handbacks 143 to 144 "EF" all carry F; the samples column lists only E.)
For the layer above: none. s08.md agrees with every 8.2 day, item and handback.
For the layers below: no day faults beyond those in the days report. The one FIRM there (day 140 print count) is fixed.
Checked / not checked:
- Checked: plan against s08 and days.csv (kinds, goals, codes, minutes, exits, keys, wrong answers, errors A to J, handbacks, tools, safety, items 4 and 5).
- Checked: every P and X key by computation (all 32 compute and value pairs true), and every printed SVG against the key (grids, tick counts, tape segment ratios, ticket scales).
- Checked: grade 2 3.3 textile, grade 2 8.2 arrays, grade 3 2.1 to 2.3, 3.4 and 7.4 references exist.
- Checked: unit plan reservation of item cases. No modeled example reuses a 147 item case.
- Not checked: art quality of images (excluded). Printed physical size on real paper.
The read found 0 FIRM. Fixed and re-checked: none needed; one SOFT fixed (plan line 64).
Checks after fixes: clean (daycheck 0 FAIL; unitplan.py PASS docs/courses/math-grade-3/u08-2.md; dayshape triage shows no 8.2 line).

<!-- read-hashes {"section:math-grade-3:8.2": {"courses/math-grade-3/u08-2/audit.md": "f52a1d4e3fe2e9a7", "courses/math-grade-3/u08-2/opener.md": "c5faaf35ef337763", "courses/math-grade-3/u08-2/partners.md": "910622d34effa281", "courses/math-grade-3/u08-2/patch.md": "33fa047d0c03e5b0", "courses/math-grade-3/u08-2/paths.md": "ff070764954e4b3f", "courses/math-grade-3/u08-2/repair.md": "3d245abc8d6de816", "courses/math-grade-3/u08-2/runs.md": "812e50449885af73", "courses/math-grade-3/u08-2/scale.md": "ef6c031f3b7febda", "courses/math-grade-3/u08-2/strip.md": "0d081389c51b93c0", "courses/math-grade-3/u08-2/tapes.md": "4621cd444f9c6a76", "courses/math-grade-3/u08-2/ticket-139.md": "648d0b1e6b999c45", "courses/math-grade-3/u08-2/ticket-140.md": "6cb03fb53d514f6b", "courses/math-grade-3/u08-2/ticket-141.md": "acabc576894368d2", "courses/math-grade-3/u08-2/ticket-142.md": "0303d90f324ab485", "courses/math-grade-3/u08-2/ticket-143.md": "fedf0517af71d8f7", "docs/courses/math-grade-3/u08-2.md": "ffc6b6deb6359026"}} -->
