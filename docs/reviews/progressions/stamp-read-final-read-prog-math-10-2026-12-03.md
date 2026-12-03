STATUS: PASS
Line: prog math 10
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 28 grade 10 (Geometry) rows in full, with the grade 7 to 9 rows they assume and the Algebra II and grade 12 rows they hand on to; the high school Geometry and probability codes they claim (G-CO, G-SRT, G-C, G-GPE, G-GMD, G-MG, S-CP); `progression.py check math` (0 failures); the latest Codex read v102 and the fixes merged since.

Verdict: Geometry places its codes once each, building from rigid-motion definitions to congruence criteria and proof, similarity and right-triangle trigonometry, circles, coordinate geometry, measurement and modeling, and conditional probability, in a sound order. No official high school code is left unowned across the math file. Every assumes resolves and every hands_on is picked up.

Earlier findings: v102's five FIRM rows. Two touch row cells and are SOFT below: the two rows that assign compass work do not carry or point to the point-handling direction the construction row has, and the probability re-entry sentence says two grades idle though Biology grade 9 used compound sample spaces. The other three (a circumcircle that runs off the sheet, "including vertical lines" for equal slopes, sin 38° printed as exactly 0.616) are unit items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | geo-rigid-motion-definitions, geo-triangle-congruence-criteria | SOFT | safety specification | compass work assigned with no point-handling note | add: "Compass handling as in the constructions row: points down on a mat, carried closed, used seated." | geometry s01.md:199, s02.md:194 |
| data/progressions/math.csv | geo-conditional-independence, geo-sample-spaces-events | SOFT | handoff history | "two grades without the skill"; Biology grade 9 scores a four-outcome compound sample space | "last used in Biology grade 9 (Punnett squares as sample spaces); tree diagrams still need a short re-entry" | geometry s08.md:48 |

For the lower layers:
- docs/courses/geometry/s07.md:66 | day 142 E3: the circumcircle of a 6, 8, 11 cm triangle needs about 7 cm beyond the long side; give more paper or a smaller triangle.
- docs/courses/geometry/s06.md:107 | day 115: "distinct nonvertical parallel lines have equal slopes; vertical lines are a separate case", as the key at :86 says.
- docs/courses/geometry/s04.md:70 | day 80 E2: sin 38° ≈ 0.616, not "=".

Counts: FIRM 0. SOFT 2. Lower-layer items 3.

<!-- read-hashes {"prog:math:10": {"data/progressions/math.csv#10": "d338ca11452333ef"}} -->
