STATUS: PASS
Line: prog math 5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 25 grade 5 rows in full, with the grade 3 and 4 rows they assume and the grade 6 and 7 rows they hand on to; the grade 5 Common Core list (5.OA, 5.NBT, 5.NF, 5.MD, 5.G); `progression.py check math` (no grade 5 failures); the latest Codex read v98 and the fixes merged since.

Verdict: Every grade 5 standard has one full owner, and the two partial marks (~5.NF.B.6, ~5.NF.A.2) have named owners. The year carries fractions to unlike denominators, fraction as division, multiplication as scaling and division with unit fractions; place value to thousandths and powers of ten; the standard multiplication algorithm; and volume from unit cubes to the formula and additive volume. The coordinate plane starts in the first quadrant for grade 6 to extend. The deliberate skip of fraction addition across grade 6 is named. Every assumes resolves and every hands_on is picked up.

Earlier findings: v98's two FIRM rows. m5-fraction-add-sub-problems keeps the reasonableness check but drops the standard's "estimate mentally" from the task sentence; "estimate" is already in its words, so this is SOFT wording. The day 72 coding item is a plan item.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m5-fraction-add-sub-problems | SOFT | standard wording | 5.NF.A.2's mental estimate is not in the task sentence | "use benchmark fractions and number sense to estimate the answer mentally first (2/5 + 1/2 is close to 1) and to judge whether an answer makes sense (...)" | unit 9 s09.md:57 already asks for both |

For the lower layers:
- data/plans/math-grade-5/days.csv:73, docs/courses/math-grade-5/s05.md:98, :191 | day 72's goal (a remainder as a fractional share, 58 1/6 liters) needs 5.NF.B.3 and m5-fraction-as-division attached, not only 5.NBT.B.6.

Counts: FIRM 0. SOFT 1. Lower-layer items 1.

<!-- read-hashes {"prog:math:5": {"data/progressions/math.csv#5": "5960816798fb53e3"}} -->
