STATUS: PASS
Line: unit algebra-ii 03 (trusted final read)

Read docs/courses/algebra-ii/s03.md in full, cold, against the frame's unit 3 row and seams, the scope and sequence unit 3 section and its window 68 reservation, days.csv days 45 to 72, the four unit 3 progression rows (one hop to alg1-inverse-functions and pc-inverse-functions), the math lens and the named codes. Sections (3.1 to 3.4), kinds (11/6/5/1/1), the opening rotation, tools, day 45 readiness, day 68 and day 69 all match. The focus count (810 of 1,100, 73.64 percent) matches. Every key was re-solved and is correct: the readiness items, all retrieval prompts, E1 (5 only; no solution; x=-1), E2b (1/4, z^(4/3), t^(1/2)), E3b (4+i, -2+3i, 5+5i), E4 (including 1 plus or minus (sqrt(10)/2)i) and E5. As found, the plan said that F-BF.B.4a stays owned by Algebra I. The frame, the scope, days.csv and math.csv all give F-BF.B.4 and F-BF.B.4a to alg2-rational-exponents, with Algebra I holding only a ~ contribution. The generated day list was also stale against days.csv on days 57 and 68. Both faults were fixed, so the plan now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/algebra-ii/s03.md:21 | FIRM | contradicts frame and rows | Said "F-BF.B.4a contribution: (owned by Algebra I; nonlinear examples completed here)". The frame owned-standards cell, the day 57 note and math.csv all make F-BF.B.4 and F-BF.B.4a owned here. | Now reads "F-BF.B.4 and F-BF.B.4a, owned here: (Algebra I supplied the linear case; the cubic and rational examples complete both here)". (done) |
| docs/courses/algebra-ii/s03.md:96 | FIRM | contradicts frame and rows | The day 68 F-BF.B.4a row said "Nonlinear contribution; ownership remains in Algebra I". | Now reads "(Owned here; Algebra I supplied the linear case.)". Line 26 now says the evidence is retained "for F-BF.B.4 and F-BF.B.4a". (done) |
| docs/courses/algebra-ii/s03.md:193, 204 | FIRM | generated table wrong against data | In the day list, day 57 lacked F-BF.B.4 and carried an old note ("F-BF.B.4a remains owned by Algebra I"). Day 68 lacked F-BF.B.4. | Both lines were refreshed from days.csv by running unit_skeleton.py --day-lists in a scratch copy and copying in only these two lines, because the in-repo run would also rewrite s07. (done) |
| docs/courses/algebra-ii/s03.md:99 | SOFT | self-consistency | The Sitting note says "no earlier product is scored", then says day 48's scale model "supplies independent application evidence ... retained alongside this assessment". | Drop the day 48 sentence, or call it formative only. |
| docs/courses/algebra-ii/s03.md:26 | SOFT | wording | "No distributed parent code closes here" sits awkwardly beside the frame's "completing F-BF.B.4" (parts b to d are Precalculus). | Say "F-BF.B.4 completes its Algebra II part here; parts b to d are Precalculus." |
| docs/courses/algebra-ii/s03.md:53 | SOFT | source to check | The gap table cites "base Algebra I, unit 4 lesson 16, finding and interpreting inverse functions". From memory that title belongs to lesson 17. | Check the lesson number against the stored base text. |
| docs/courses/algebra-ii/s03.md:54 | SOFT | skeleton | The empty "Earlier rows this unit assumes" lead-in again. | Fix in the generator. |
| docs/courses/algebra-ii/s03.md:165 | SOFT | frame detail | There is no people-and-places list. All contexts are toys invented for practice. | Add a one-line list. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Any section 3.2 plan or day 57/68 page that still calls F-BF.B.4a an Algebra I contribution should be changed to Algebra II ownership of F-BF.B.4 and F-BF.B.4a. The generated day lists in s07.md (days 147 and 151) are also stale against days.csv. That file is not this reader's unit, so it was left for its own reader.

Checked:
- Header, sections, kinds and percentages (50, 27.27, 22.73). Focus minutes re-summed (days 58 to 63 at 5 of 50; day 57 at 30).
- Day 45 readiness items 1 to 5 re-solved, 10 minutes, and matched to s02's day 45 row (x^2=121).
- Opening rotation days 46 to 67 checked against days.csv, including the day 46, 47, 57, 64, 65 and 66 named retrievals.
- Day 68: 5+20+25 minutes, sub-item minutes re-summed (E1 10+6+4, E4 9), all nine days.csv codes present, fresh cases different from day 57.
- Day 69: response, plus readiness deferred to day 72 as days.csv says.
- Tools against days.csv (graphing 47, 55, 65; scientific 48, 50, 51, 68; coordinate graph 67). No apparatus.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:21: the ownership note now reads F-BF.B.4 and F-BF.B.4a owned here.
2. s03.md:96 and :26: the day 68 row and Limits now agree with that ownership.
3. s03.md:193 and :204: the day list rows for days 57 and 68 were refreshed from days.csv.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:algebra-ii:3": {"docs/courses/algebra-ii/s03.md": "c031aa3ef500e24d"}} -->
