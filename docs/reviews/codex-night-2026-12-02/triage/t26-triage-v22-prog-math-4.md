STATUS: DONE
Source: _scratch\codex-night\reports\v22-prog-math-4.md
Counts: align 9, owner 0, stale 0, disagree 0.

### 1. docs/courses/math-grade-4/s08.md:63 m4-area-perimeter-formulas, m4-multiply-multidigit | align | course boundary

Why: Item 5 scores a three-digit by two-digit product. data/progressions/math.csv:117,118 limits area products to four digits by one digit or two digits by two digits, and 86 by 24 preserves both the formula choice and the two diagnostic errors.

Edit: docs/courses/math-grade-4/s08.md:63 | 126 centimeters by 24 centimeters | 86 centimeters by 24 centimeters

Edit: docs/courses/math-grade-4/s08.md:63 | a = 126 times 24 = 3,024 square centimeters; p = 126 + 24 + 126 + 24 = 300 centimeters. | a = 86 times 24 = 2,064 square centimeters. p = 86 + 24 + 86 + 24 = 220 centimeters.

Edit: docs/courses/math-grade-4/s08.md:63 | 150 centimeters of ribbon (D), or 3,024 centimeters of ribbon (E). | 110 centimeters of ribbon (D), or 2,064 centimeters of ribbon (E).

Ripple: none.

### 2. docs/courses/math-grade-4/s03.md:93 m4-fraction-times-whole | align | wrong content

Why: A product of positive unit fractions is at most 1, while four lengths of 3/8 meter total 12/8 meters. The existing key gives 12 times 1/8, the whole-number multiple required by data/progressions/math.csv:106.

Edit: docs/courses/math-grade-4/s03.md:93 | Draw a tape, explain each factor and show the total as a product of unit fractions. | Draw a tape and explain each factor. Write the total as a whole-number multiple of one eighth of a meter.

Ripple: none.

### 3. data/progressions/math.csv:111 m4-read-compare-large | align | readiness conflict

Why: Grade 3 rounding directly uses both grade 2 rows (data/progressions/math.csv:84 and data/plans/math-grade-3/days.csv:51-55), which calls for retrieval under docs/pipeline/briefs/sequence-write.md:89-99. Day 57 already gives the full period to response, and day 58 gives ten activity minutes to place value and comparison (data/plans/math-grade-4/days.csv:58-59 and docs/courses/math-grade-4/s05.md:44).

Edit: data/progressions/math.csv:111 [skill_id=m4-read-compare-large, column=notes] | so the base for this row is grade 2 (weak handoff: test it). Re-entry (recall required): open with a short readiness check on m2-three-digit-place-value, m2-compare-three-digit; a student who misses it gets a brief reminder with the earlier model before the new work. | so the base for this row is grade 2. Grade 3 rounding uses both grade 2 rows. On day 58 retrieve word and expanded forms and a place-by-place comparison in ten minutes. Rebuild a missed place with the labeled chart.

Edit: docs/courses/math-grade-4/frame.md:17 | The four readiness slots are the last ten minutes of respond days 44, 57, 76 and 127, before the receiving unit opens; no first day holds a readiness check. | The two readiness slots are the last ten minutes of respond days 44 and 76, before the receiving unit opens. Days 57 and 127 are full response days.

Edit: docs/courses/math-grade-4/frame.md:51 | Four slots cover the earlier-grade rows not taught or assessed in grade 3: money on day 44 | The two readiness checks cover money on day 44

Edit: docs/courses/math-grade-4/frame.md:52 | for unit 4, three-digit place representations and comparison on day 57 for unit 5, unit size on day 76 for unit 6, | for unit 4 and unit size on day 76 for unit 6.

Edit: docs/courses/math-grade-4/frame.md:53 | and circle partitions on day 127 for unit 9. Each is at the end of a respond day immediately before its unit. | Each is at the end of a respond day immediately before its unit.

Edit: docs/courses/math-grade-4/frame.md:74 | Picked up from Math Grade 3 (and, on four weak handoffs, from Math Grade 2) | Earlier work from Math Grades 2 and 3

Edit: docs/courses/math-grade-4/frame.md:84 | Unit 5, m4-read-compare-large: readiness check and reteach | Unit 5, m4-read-compare-large: retrieve word and expanded forms and a place-by-place comparison on day 58

Edit: docs/courses/math-grade-4/frame.md:141 | Readiness check on grade 2 reading, writing and comparing three-digit numbers. | On day 58 retrieve grade 2 reading, writing and comparing three-digit numbers in ten minutes with the place value chart.

Edit: data/plans/math-grade-4/source-map.csv:163 [source=ours, title=Course day 57, column=standards] | 4.OA.B.4; 4.NF.A.1; 4.NF.A.2; 4.NF.B.3a; 4.NF.B.3b; 4.NF.B.3c; 4.NF.B.3d; 4.NF.B.4a; 4.NF.B.4b; 4.NF.B.4c; 4.NF.C.5; 4.NF.C.6; 4.NF.C.7; 2.NBT.A.1; 2.NBT.A.3; 2.NBT.A.4 | 4.OA.B.4; 4.NF.A.1; 4.NF.A.2; 4.NF.B.3a; 4.NF.B.3b; 4.NF.B.3c; 4.NF.B.3d; 4.NF.B.4a; 4.NF.B.4b; 4.NF.B.4c; 4.NF.C.5; 4.NF.C.6; 4.NF.C.7

Edit: data/plans/math-grade-4/source-map.csv:163 [source=ours, title=Course day 57, column=why] | Last ten minutes: unit 5 readiness on reading, writing and comparing three-digit numbers, last owned in grade 2. Use the grade 2 place value chart for the next unit reminder. The rest of the day is course-level response, counted once. Reserve at least 45 minutes for response on major-work evidence; readiness or other supporting response fits the remaining 15 minutes. Readiness samples only 2.NBT.A.1, 3 and 4: a hundred as ten tens, round hundreds as units of hundreds, numeral/word/expanded forms through 1,000, and a three-digit comparison using place values and a symbol. Other listed codes describe response, not fresh sampling. | The whole day is course-level response, counted once. Reserve at least 45 minutes for response on major-work evidence. Other supporting response fits the remaining 15 minutes. Day 58 retrieves three-digit place value and comparison with the place value chart.

Ripple: docs/courses/math-grade-4/frame.md:17,51-54,74,84,141, data/plans/math-grade-4/source-map.csv:163. Earlier pilot: docs/courses/math-3-5-progression.md:90-91. Review records: docs/reviews/frame-math-grade-4-2026-11-14.md:139, docs/reviews/sequence-math-grade-4-2026-11-15.md:17,67,108, docs/reviews/sequence-math-grade-4-codex-2026-11-15.md:175,181, docs/reviews/sequence-math-grade-4-reconcile-2026-11-15.md:37,103,149, docs/reviews/sequence-math-grade-4-fixes-2026-11-15.md:32,59, docs/reviews/sequence-math-grade-5-2026-11-15.md:123, docs/reviews/DIGEST.md:716, docs/reviews/codex-write-math-grade-4-s05-2026-11-16.md:11.

### 4. data/progressions/math.csv:121 m4-angle-concepts | align | readiness conflict

Why: Grade 3 unit fractions directly assume equal shares, and grade 4 uses them again before angles (data/progressions/math.csv:91 and docs/courses/math-grade-4/scope-and-sequence.md:41). Day 127 has 60 minutes of response, and day 132 has ten minutes of circle and rectangle retrieval (data/plans/math-grade-4/days.csv:128,133 and docs/courses/math-grade-4/s09.md:46).

Edit: data/progressions/math.csv:121 [skill_id=m4-angle-concepts, column=notes] | Weak handoff: a fraction of a circle is grade 2 (2.G.A.3, m2-halves-thirds-fourths); grade 3 fractions use strips and number lines more than circles, so this row assumes the grade 2 row across grade 3 on purpose and the readiness check tests it. | Grade 2 introduces halves, thirds and fourths of a circle (2.G.A.3, m2-halves-thirds-fourths). Grade 3 unit fractions and this year's fraction work use equal shares.

Edit: data/progressions/math.csv:121 [skill_id=m4-angle-concepts, column=notes] | Re-entry (recall required): open with a short readiness check on m2-halves-thirds-fourths; a student who misses it gets a brief reminder with the earlier model before the new work. | On day 132 retrieve halves, thirds and fourths on paper circles and rectangles in ten minutes. For a miss, overlay equal shares and trace the turn from the center.

Edit: docs/courses/math-grade-4/frame.md:93 | Unit 9, m4-angle-concepts: readiness check on a fraction of a circle | Unit 9, m4-angle-concepts: retrieve halves, thirds and fourths of circles and rectangles on day 132

Edit: docs/courses/math-grade-4/frame.md:145 | Readiness check on a fraction of a circle (grade 2). | On day 132 retrieve equal shares of circles and rectangles for ten minutes, then trace the turn from the center of a circle.

Edit: data/plans/math-grade-4/source-map.csv:175 [source=ours, title=Course day 127, column=standards] | 4.NBT.B.6; 4.OA.A.3; 4.MD.A.3; 2.G.A.3 | 4.NBT.B.6; 4.OA.A.3; 4.MD.A.3

Edit: data/plans/math-grade-4/source-map.csv:175 [source=ours, title=Course day 127, column=why] | Unit 9 readiness: halves, thirds and fourths of a circle, last verified ownership grade 2. Last ten minutes after response; use results to plan the next unit. Circle is the weak representation; include partitioning circles and rectangles, naming halves/thirds/fourths and the whole, and equal shares of identical wholes with different shapes. | Preserve all 60 minutes for response. Day 132 retrieves halves, thirds and fourths on circles and rectangles during the angle lesson.

Ripple: docs/courses/math-grade-4/frame.md:17,51-54,74,93,145 (the shared count and schedule edits appear in finding 3), data/plans/math-grade-4/source-map.csv:175. Earlier pilot: docs/courses/math-3-5-progression.md:167-168. Review records: docs/reviews/frame-math-grade-4-2026-11-14.md:139, docs/reviews/sequence-math-grade-4-2026-11-15.md:17,67,108, docs/reviews/sequence-math-grade-4-codex-2026-11-15.md:179,181, docs/reviews/sequence-math-grade-4-reconcile-2026-11-15.md:37,103,149, docs/reviews/sequence-math-grade-4-fixes-2026-11-15.md:32,59, docs/reviews/sequence-math-grade-5-2026-11-15.md:123, docs/reviews/DIGEST.md:716, docs/reviews/math-3-5-progression-2026-11-11.md:53, docs/reviews/frame-visual-arts-grades-3-to-5-codex-2026-11-25.md.log:5843, docs/reviews/codex-write-lens-sequence-math-grade-4-s08-2026-11-16.md:3.

### 5. docs/courses/math-grade-4/scope-and-sequence.md:103 m4-measurement-problems | align | course boundary

Why: The decimals rule governs quantities given in decimal notation. data/progressions/math.csv:116 permits grade 4 fractions, and docs/courses/math-grade-4/s06.md:79-80 already assesses a sum in sixths of an hour and a product in eighths of a foot.

Edit: docs/courses/math-grade-4/scope-and-sequence.md:103 | Calculation is in whole-number cents, other smaller whole-number units or fractions over 10 and 100. | For a quantity given as a decimal, calculate in whole-number smaller units or in tenths and hundredths as fractions. For a quantity given as a simple fraction, use the grade 4 fraction operations and denominators.

Edit: docs/courses/math-grade-4/frame.md:142 | A decimal may be read, written, compared and renamed, but every calculation is done in whole numbers of the smaller unit ($3.75 as 375 cents) or with fractions over 10 and 100; a task that needs computing in decimal notation is grade 5 (Progressions MD PDF 89). | A decimal may be read, written, compared and renamed. For a quantity given as a decimal, calculate in whole-number smaller units or in tenths and hundredths as fractions. For a quantity given as a simple fraction, use the grade 4 fraction operations and denominators. For example, rename $3.75 as 375 cents. A task that needs computing in decimal notation is grade 5 (Progressions MD PDF 89).

Ripple: docs/courses/math-grade-4/frame.md:142. Earlier wording of the decimals rule: docs/courses/math-4-spine.md:146,154, docs/courses/math-3-5-progression.md:79-82,160, docs/agents/decisions/DESK-ANSWERS.md:400-401. Review records: docs/reviews/frame-math-grade-4-reconcile-2026-11-14.md:42, docs/reviews/math-3-5-progression-2026-11-11.md:240-241.

### 6. docs/courses/math-grade-4/s02.md:90 m4-equivalent-fractions | align | course boundary

Why: The exit supplies 24 as a denominator, while the exception in data/progressions/math.csv:102 and docs/courses/math-grade-4/s02.md:25 covers denominators students generate. The report's proposed 7/6 and 14/12 already appear together on days 12 and 23 (docs/courses/math-grade-4/s02.md:86,97), so 17/6 and 34/12 preserve the critique with a fresh pair.

Edit: docs/courses/math-grade-4/s02.md:90 | A claim says 17/12 = 34/24 because cutting doubles the number of pieces but leaves each piece the same size. Critique and repair the explanation with a model. | A student says 17/6 = 34/12 because cutting doubles the number of pieces but leaves each piece the same size. Use a model to correct the explanation.

Edit: docs/courses/math-grade-4/s02.md:90 | Equality is true, but each new piece has half the area or length. No shaded area or endpoint changes. | The equality is true. Each sixth becomes two twelfths. Each new piece is half as large, and the amount stays the same.

Ripple: none.

### 7. docs/courses/math-grade-4/s08.md:24 m4-area-perimeter-formulas | align | course boundary

Why: The whole-number answer limit belongs to multistep whole-number stories (data/progressions/math.csv:120). Rectangle perimeters allow like-denominator fractions (data/progressions/math.csv:117 and docs/courses/math-grade-4/s08.md:67), so sides of 2 1/8 and 1 2/8 units may give a perimeter of 6 6/8 units.

Edit: docs/courses/math-grade-4/s08.md:24 | Answers remain whole numbers. | Use whole-number answers for the multistep whole-number stories. For division record the whole-number quotient and remainder. Rectangle perimeters may be whole numbers or like-denominator fractions.

Edit: docs/courses/math-grade-4/scope-and-sequence.md:125 | Problems have whole-number answers and at most three steps. | Multistep whole-number stories have whole-number answers and at most three steps.

Ripple: docs/courses/math-grade-4/scope-and-sequence.md:125.

### 8. docs/courses/math-grade-4/frame.md:144 m4-multistep-problems, m4-divide-multidigit | align | course boundary

Why: Dividing 250 students by 36 seats gives a single division with a two-digit divisor. docs/courses/math-grade-4/s08.md:24 limits divisors to one digit, and data/progressions/math.csv:120 already supplies a two-step example that requires rounding up for the seven remaining students.

Edit: docs/courses/math-grade-4/frame.md:144 | Multistep problems with the four operations and whole-number answers, a remainder interpreted (250 students, buses of 36: 7 buses), written with a letter for the unknown and checked by rounding, no more than three steps (4.OA.A.3, begun in unit 6). | Students solve multistep problems with the four operations and whole-number answers, interpret remainders, write equations with a letter for the unknown and check by rounding. Use no more than three steps (4.OA.A.3, begun in unit 6). Two groups of 23 and 24 students travel in vans with eight student seats each. There are 47 students. Since 47 = 8 × 5 + 7, reserve six vans.

Ripple: data/progressions/parts/math-35.csv:46 (earlier progression part), docs/reviews/frame-english-language-development-grades-3-to-5-codex-2026-11-25.md.log:5061 (review transcript).

### 9. data/progressions/math.csv:100 m4-factors-multiples | align | standard attribution

Why: 6.NS.B.4 names greatest common factors, least common multiples and factoring a sum with the distributive property (data/standards/ccss-math-standards.txt:215 and data/progressions/math.csv:164). Separating prime factorization from that citation preserves both grades' existing requirements, as docs/courses/math-3-5-progression.md:23 already does.

Edit: data/progressions/math.csv:100 [skill_id=m4-factors-multiples, column=notes] | No greatest common factor, least common multiple or prime factorization (grade 6, 6.NS.B.4). | Grade 6 develops greatest common factors and least common multiples under 6.NS.B.4. Grade 4 does not require prime factorization.

Edit: docs/courses/math-grade-4/frame.md:137 | No greatest common factor, least common multiple or prime factorization (grade 6) | Grade 6 develops greatest common factors and least common multiples under 6.NS.B.4. Grade 4 does not require prime factorization.

Ripple: docs/courses/math-grade-4/frame.md:137. The same grade 6 parenthesis appears in the pilot: docs/courses/math-4/s01.md:22-23, docs/courses/math-4/u01-2.md:120, courses/math-4/u01-2/opener.md:41-42. Review records: docs/reviews/frame-english-language-development-grades-3-to-5-codex-2026-11-25.md.log:5058, docs/reviews/progression-math-reconcile-2026-11-13.md:50.

Owner list: none.
