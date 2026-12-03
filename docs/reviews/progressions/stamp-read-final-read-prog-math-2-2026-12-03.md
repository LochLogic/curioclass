STATUS: PASS
Line: prog math 2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 28 grade 2 rows in full, with the grade 1 rows they assume and the grade 3 and 4 rows they hand on to; the grade 2 Common Core list (2.OA, 2.NBT, 2.MD, 2.G); `progression.py check math` (no grade 2 failures); the latest Codex read v94 and the fixes merged since.

Verdict: Every grade 2 standard has one full owner; 2.OA.A.1, 2.NBT.B.5 and 2.NBT.B.7 are begun in contributing rows and closed by named owners. The year moves from tens to hundreds as a unit, from fluency within 20 to fluency within 100, and from length units to the number line as a measurement model, with arrays and equal addends laid down for grade 3 multiplication and halves, thirds and fourths for grade 3 fractions. Limits match the standards (four two-digit addends, time to five minutes, single-unit-scale graphs). Every assumes resolves and every hands_on is picked up.

Earlier findings: v94's three FIRM rows. One touches a row cell: m2-measure-with-tools uses loose 1 cm cubes and names cutting and long-tool controls, but not the small-parts control grade 1 gives the same cubes (SOFT, safety specification). The bar-graph scoring and the major-work minute ledger are unit and scope items, listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m2-measure-with-tools | SOFT | safety specification | loose centimeter cubes without a small-parts note | add: "Centimeter cubes are counted out on trays and counted back; supervise children who still mouth objects." | day 40 safety field |

For the lower layers:
- docs/courses/math-grade-2/s03.md:138, days.csv:41 | day 40 safety field: add the small-parts control.
- docs/courses/math-grade-2/s01.md:89 | day 18 G3 should score reading from the displayed bars, not the tally.
- docs/courses/math-grade-2/scope-and-sequence.md:51, s05.md:33 | the major-work minute ledger counts observation days its own rule excludes; recount (5,615 of 6,960 by the reader's figures) and fix days 74 and 75.

Counts: FIRM 0. SOFT 1. Lower-layer items 3.

<!-- read-hashes {"prog:math:2": {"data/progressions/math.csv#2": "6ec4a35251bb9db0"}} -->
