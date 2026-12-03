STATUS: PASS
Line: prog math 4
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 27 grade 4 rows in full, with the grade 2 and 3 rows they assume and the grade 5 to 8 rows they hand on to; the grade 4 Common Core list (4.OA, 4.NBT, 4.NF, 4.MD, 4.G); `progression.py check math` (no grade 4 failures); the latest Codex read v103 and the fixes merged since.

Verdict: Every grade 4 standard has one full owner, including the lettered parts of 4.NF.B.3, 4.NF.B.4 and 4.MD.C.5. Fractions grow from equivalence and comparison to adding like units and multiplying by a whole number, with tenths plus hundredths as the one unlike-denominator sum (the standards' footnote). Multi-digit work stays with place-value strategies and explained methods, leaving the standard multiplication algorithm to grade 5 as 5.NBT.B.5 does. Every assumes resolves and every hands_on is picked up.

Earlier findings: v103's six FIRM rows. Three touch row wording and are SOFT below: the factor-pair stopping rule has no stop for 1, "cannot be added" for fractions of different wholes overstates the Progressions point, and "conversions with decimals wait for grade 5" rules out the renaming of $2.35 as 235 cents that 4.MD.A.2 allows. The area-picture source in m4-multiply-multidigit is a matter of which rectangle the unit retrieves, not a row fault. The money and fifths retrieval items are unit items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m4-factors-multiples | SOFT | content precision | "until the pairs repeat" never stops for 1 | "checking 1, 2, 3 and so on until the next factor to test is larger than its partner (1 has the single pair 1 × 1)" | unit 1 already uses this test |
| data/progressions/math.csv | m4-fraction-add-sub | SOFT | content precision | "different wholes and so cannot be added" | "different wholes, so the fractions cannot be added as parts of one whole (half of a 4 m strip and half of a 6 m strip are 2 m and 3 m, not one whole)" | frame.md:139 |
| data/progressions/math.csv | m4-unit-conversion | SOFT | limit wording | "conversions with decimals wait for grade 5" conflicts with 4.MD.A.2's decimal problems | "smaller to larger conversions wait for grade 5; renaming a decimal amount in a smaller unit ($2.35 as 235 cents) is allowed" | frame.md:142 |

For the lower layers:
- docs/courses/math-grade-4/s03.md:51 | day 44's grade 2 money check uses $1.69, beyond the grade 2 row's whole dollars or cents.
- docs/courses/math-grade-4/s02.md:47, :84 | day 10's grade 3 retrieval uses fifths, tenths and twelfths, outside grade 3's denominators.
- docs/courses/math-grade-4/s07.md:44, s08.md:25 | the multiplication area picture comes from the grade 3 distributive rectangle; the frame and rows can say so.

Counts: FIRM 0. SOFT 3. Lower-layer items 3.

<!-- read-hashes {"prog:math:4": {"data/progressions/math.csv#4": "20a600967e3f3acc"}} -->
