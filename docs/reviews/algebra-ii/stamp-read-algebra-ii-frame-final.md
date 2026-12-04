STATUS: PASS
Line: frame algebra-ii (trusted final read)

I read docs/courses/algebra-ii/frame.md in full and checked it against frames.csv, course-list.csv and all 26 alg2- rows of data/progressions/math.csv (plus the alg1-, geo-, m7-, m8- and grade 12 rows they touch), the math lens, RUBRIC-MATH-HS.md and the public IM Algebra 2 pages. There is no hard fault. Frame.md:220 (Swept Away, alg2-periodic-modeling) is accurate: IM's own preparation page says "Use after Unit 6, Lesson 19", the prompt models ocean tides, and it addresses F-BF.B.3, F-IF.B.4, F-IF.C.7e and F-TF.B.5, so that line turns green.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/algebra-ii/frame.md:109, 111, 113, 191, 201, 203, 205 | SOFT | source wording | The text says the F-IF.C.9 comparisons happen "in base lesson 10/15/17" and that these lessons "carry" them, and the Source map marks them "keep (adapted as it stands)". The public IM student pages show that none of them has the comparison. Alg2.2 L10 "Multiplicity" is notice-and-wonder and sketching from factored form; Alg2.4 L15 uses an e^x graph, a retirement account and cicadas, with no table and no log equation; Alg2.6 L17 is "Three Functions", an info gap and "Match the Graph". The comparison is therefore a Curio Class addition on those adapted days. This does not contradict the rows, which place the revisit "inside" those lessons. | Say "On the adapted base lesson 10 (15, 17) day, Curio Class adds a comparison task: ..." at lines 109, 111 and 113. At lines 201, 203 and 205, add "(task added by Curio Class)" after "carries the F-IF.C.9 ... comparison". |
| docs/courses/algebra-ii/frame.md:25-71 | SOFT | seams completeness | alg2-rational-exponents assumes m8-integer-exponents, but the Seams table has no row for it (frame.py check notes this too). Lines 13 and 110 do give it readiness on day 45. | Add the row: "m8-integer-exponents (grade 8): integer exponent properties \| Unit 3, alg2-rational-exponents \| skip, readiness (day 45)". |
| docs/courses/algebra-ii/frame.md:25 | SOFT | wording | "Random sampling returns from grade 7 since grade 7 and is rebuilt." is garbled. | "Random sampling (m7-random-samples) returns after a gap since grade 7 and is rebuilt in unit 7." |
| docs/courses/algebra-ii/frame.md:33, 35, 39 | SOFT | paraphrase | The alg1-factoring text ("Factor x² + bx + c ... sum b and product c") is narrower than the row. The row also covers differences of squares and leading coefficients other than 1, and alg2-polynomial-identities builds on the difference of squares. | Use the row's opening: "Factor quadratic expressions to reveal the zeros of the function they define and solve equations by factoring". |
| docs/courses/algebra-ii/frame.md:110, 113 | SOFT | wording | "the base text's 'Working Backwards' extension" and "the base text's 'Beyond Circles' extension" name base lessons (Alg2.3 L15 and Alg2.6 L19) that are already taught in the unit, not extensions. | Name real extensions, for example "an 'Are you ready for more?' task from Alg2.3 L15" and "from Alg2.6 L19", or drop those names. |
| docs/courses/algebra-ii/frame.md:96 | SOFT | model placement | The scatter plot is first reactivated in unit 2 (Paths of the Planets). The progression puts the scatter-plot reactivation in alg2-combining-functions-models, which is unit 5. The frame's reactivation still comes before first use, so it is not a contradiction. | Add "(earlier than the row's unit 5 reactivation, for the unit 2 prompt)". |
| docs/courses/algebra-ii/frame.md:13 | SOFT | consistency with row | "Completing the square is taught on Geometry days 110 to 111". The alg2-quadratics-complex-solutions row says "taught and assessed in Geometry on days 111 and 125". | Match the row ("taught on Geometry day 111 and assessed on day 125"), or have the row widened. |
| docs/courses/algebra-ii/frame.md:92 | SOFT | model origin | function-table is said to be "last carried by geo-scaling-area-volume". In math.csv, geo-transformations-coordinates also carries it and comes after it. Which one is last depends on the Geometry order, which this read does not judge. | "last carried in Geometry (geo-scaling-area-volume, geo-transformations-coordinates)". |
| docs/courses/algebra-ii/frame.md:114 | SOFT | rationale | "uses unit 5's fitted functions (the normal curve)": the normal curve is not a unit 5 family. It is introduced in unit 7 (model_out of alg2-normal-distributions). | "uses unit 5's habit of fitting a model to data, now a normal curve". |

Counts: 0 FIRM, 9 SOFT.

For the layer above: one wording note, not a fault. Three rows say the F-IF.C.9 revisit sits "inside" an IM lesson: alg2-factors-zeros-graphs (Alg2.2 L10), alg2-exp-log-graphs (Alg2.4 L15) and alg2-trig-functions-graphs (Alg2.6 L17). None of those public IM lessons has the comparison, so the rows could say "added to" that lesson's day. This is an owner call on wording only; nothing in it is unreachable or false as a placement.

Checked:
- frames.csv: 7 units, 160 days, 50 to 50 minutes, 5 per week, 32 weeks. The frame matches: unit days 14+31+24+23+14+24+21 = 151, plus 9 check and respond days = 160 = 32 x 5.
- Unit days from base lessons: each unit is its base lessons + 3 (prompt, assessment, respond) + added days. 11+3 = 14, 26+3+2 = 31, 19+3+2 = 24, 18+3+2 = 23, 11+3 = 14, 19+3+2 = 24, 16+3+2 = 21. The base lessons total 120, and IM lesson counts per unit (11, 26, 19, 18, 11, 19, 16) match the source map csv.
- The day ledger is consistent: U1 days 1-14, U2 15-45, U3 46-69, Check 1 70-72, U4 73-95, U5 96-109, Check 2 110-112, U6 113-136, U7 137-157, Check 3 158-160. Readiness falls on days 14, 45, 72, 95 and 136; unit 6 is retrieval only. The cited days 13, 57, 68, 94, 107-108, 155-156 and 158 each fall in the right unit or check. The weeks in Cross-subject and in the check headings match these day ranges.
- The unit 2 split alternative adds up: 18 + 15 = 33 = 31 + 2.
- Each of the 26 alg2- rows (all grade 11; course-list prefix alg2-) is placed exactly once. No row of another grade is claimed. Owned-standards cells equal the rows' non-tilde codes (U2 13 codes, U4 10 codes). No alg2 row assumes another alg2 row, so the order is free.
- Every assumes pair appears in Seams except m8-integer-exponents (SOFT above). The elective successors table matches the rows' hands_on and the grade 12 assumes exactly.
- The (+) owner counts recomputed from ccss-math-standards.txt (codes plus lettered subcodes of (+) parents) are Precalculus 42, Statistics 10, Calculus 1 (G-GMD.A.2), Geometry 1 (S-CP.B.8) and Algebra II 1 (F-IF.C.7d), all as the frame states.
- Every cross-subject lean onto alg2 rows or their codes in eld, ela, science and social-studies progressions is listed, and the rows' own three cross_subject leans are listed.
- Model origins and first uses agree with math.csv, apart from the SOFT notes.
- The practice placements in line 14 match the C3 column.
- Focus arithmetic: 4,095 / 6,490 = 63.10 percent. This is below the 6,820-minute ceiling (137 counted days x 50, less the mid-unit assessment and response minutes), so it is feasible.
- IM sources checked online: the modeling prompt placements for prompts 1, 2, 3, 4, 5, 6, 7 and 8 (after 1.1, 1.11, 2.3, 3.2, 4.16, 5.9, 6.19 and 7.3) all match lines 214-221. Prompt 7 is tides, as line 113 says. Lesson titles "Adding Up" (1.11), "Comparing Transformations" (6.17) and "Using Technology to Work with Sequences" (1.4) match.
- frame.py check: "frame algebra-ii: 0 failure(s)"; notes "7 units, 160 days (151 in units, 9 for checks and respond days)" and "Seams does not name m8-integer-exponents".
- One fact is from memory, not checked online: IM's "class period of at least 45 minutes". The IM course-guide pages were unreachable.

Not checked: scope and sequence, days.csv, unit plans, days.

## Edits after this read (Claude, cloud)

SOFT 1 (line 191): the F-IF.C.9 revisits are now called a Curio Class task added to base lessons Alg2.2.10, 4.15 and 6.17, which do not include it. SOFT 3: the garbled line-25 sentence now reads "Random sampling, last used in grade 7, is rebuilt." No other change. Result stands: PASS.
<!-- read-hashes {"frame:algebra-ii": {"docs/courses/algebra-ii/frame.md": "dfe92f03b2975c33"}} -->
