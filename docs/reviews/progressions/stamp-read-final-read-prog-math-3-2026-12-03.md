STATUS: PASS
Line: prog math 3
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 24 grade 3 rows in full, with the grade 2 rows they assume and the grade 4 and 5 rows they hand on to; the grade 3 Common Core list (3.OA, 3.NBT, 3.NF, 3.MD, 3.G); `progression.py check math` (no grade 3 failures); the latest Codex read v115 and the fixes merged since.

Verdict: Every grade 3 standard has one full owner, with 3.OA.B.5 shared by the properties and distributive-area rows and closed by m3-properties. Multiplication and division are built from equal groups and arrays, area from tiling to the side-length model, and fractions from unit fractions of a length to the number line, with the standards' denominator limit (2, 3, 4, 6, 8). Major work (3.OA, 3.NF, area) holds the centre of the year. Every assumes resolves and every hands_on is picked up by grade 4 or 5.

Earlier findings: v115's five FIRM rows. One touches a row cell: m3-two-step-problems caps "products and quotients within 100", which lets a dividend run past 100 (SOFT, limit wording). The paper-cutting item cites rows whose "cut" is the mathematical partition, not a scissors step; the scissors control belongs in the unit days (below). The day 79 retrieval, the item 2 key and the day 9 and 15 minute claims are unit and plan items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m3-two-step-problems | SOFT | limit wording | "quotients within 100" allows a dividend over 100 | "products within 100 and divisions with a dividend within 100" | matches s05.md:24 |

For the lower layers:
- docs/courses/math-grade-3/s02.md:90, :91, :119, :134; s06.md day 92 | where children cut paper, give blunt scissors and adult-prepared shapes, or precut pieces and folds, as the units' own control says.
- docs/courses/math-grade-3/s04.md:57, :66 | item 2: eight is the number of groups in 8 × □ = 72 under the course's factor convention.
- docs/courses/math-grade-3/s05.md:44 | day 79 retrieval of m2-one-step-problems needs an additive story within 100, not a multiplication task.
- data/plans/math-grade-3/days.csv:10, :16 | days 9 and 15 claim 60 major minutes but include repair and grade 2 retrieval the scope excludes.

Counts: FIRM 0. SOFT 1. Lower-layer items 4.

<!-- read-hashes {"prog:math:3": {"data/progressions/math.csv#3": "b15b7d3e26e25d56"}} -->
