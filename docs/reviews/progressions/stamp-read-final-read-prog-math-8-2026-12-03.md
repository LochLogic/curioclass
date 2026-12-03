STATUS: PASS
Line: prog math 8
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 24 grade 8 rows in full, with the grade 4 to 7 rows they assume and the Algebra I and Geometry rows they hand on to; the grade 8 Common Core list (8.NS, 8.EE, 8.F, 8.G, 8.SP); `progression.py check math` (0 failures; m8-integer-exponents' skip to Algebra II is a note, with the reason given); the latest Codex read v97 and the fixes merged since.

Verdict: Every grade 8 standard has one full owner, with the lettered parts of 8.G.A.1, 8.EE.C.7 and 8.EE.C.8 placed and the two partial function marks closed by m8-function-compare and m8-function-model. The order follows the base course: transformations and similarity, slope and linear equations, systems, functions, volume, scatter plots, exponents and scientific notation, roots and irrationals, the Pythagorean theorem. Limits hand the right things to high school (no named elimination, experiment rather than proof). Every assumes resolves and every hands_on is picked up.

Earlier findings: v97's six FIRM rows. All six are row wording. Each row names the standard and the unit plans already do the missing action, so none is a hard fault; they are SOFT below. The slope argument needs a horizontal-line case; 8.EE.C.7a's "give examples", 8.NS.A.1's rational-to-repeating direction and 8.EE.C.8c's mathematical problems are missing from the task sentences; m8-rigid-motions makes software compulsory and says no grade between has a reflection standard, though grade 6 reflects points across axes.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m8-slope-similar-triangles | SOFT | content precision | "any two points on a non-vertical line": a horizontal line gives no triangle | "... on a non-vertical line (a horizontal line has rise 0, so its slope is 0 with no triangle needed)" | frame.md:106 |
| data/progressions/math.csv | m8-linear-equations | SOFT | standard wording | 8.EE.C.7a asks students to give examples | add "Students construct one equation with one solution, one with infinitely many and one with none." | s05.md:86 already does |
| data/progressions/math.csv | m8-irrational-numbers | SOFT | standard wording | 8.NS.A.1 both directions; the row shows only repeating to fraction | add "Retrieve from grade 7 why a fraction's long division must repeat (m7-decimal-expansion)." | s08.md:66 already does |
| data/progressions/math.csv | m8-linear-systems | SOFT | standard wording | 8.EE.C.8c names real-world and mathematical problems | "form and solve systems from real-world and mathematical problems (the line through two given points meets another)" | s05.md:120 |
| data/progressions/math.csv | m8-rigid-motions | SOFT | tools and handoff history | software made compulsory; "no grade between has a ... reflection standard" misses 6.NS.C.6b | "tracing paper and grids, with geometry software where available"; "grade 6 reflects points across the axes (m6-four-quadrants); a line of symmetry is the line a figure reflects across" | scope-and-sequence.md:16 |

For the lower layers:
- docs/courses/math-grade-8/frame.md:106 | add the horizontal-line case to the slope description, as s03.md:62 does.

Counts: FIRM 0. SOFT 5. Lower-layer items 1.

<!-- read-hashes {"prog:math:8": {"data/progressions/math.csv#8": "de328e9037a652e6"}} -->
