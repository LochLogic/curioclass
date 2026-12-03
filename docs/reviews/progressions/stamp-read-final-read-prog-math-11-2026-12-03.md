STATUS: PASS
Line: prog math 11
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 26 grade 11 (Algebra II) rows in full, with the Algebra I and Geometry rows they assume and the grade 12 rows they hand on to; the high school codes they claim (N-RN, N-CN, A-SSE, A-APR, A-CED, A-REI, F-IF, F-BF, F-LE, F-TF, S-ID, S-IC); `progression.py check math` (0 failures); the latest Codex read v116 and the fixes merged since.

Verdict: Algebra II places each claimed code once and closes the parts Algebra I began (F-BF.A.1, S-ID.B.6a, A-REI.B.4b, F-BF.B.4 and 4a, F-LE.A.2). Its seven units run sequences and series, polynomials, rational functions, exponents and complex numbers, exponentials and logarithms, transformations and modeling, trigonometry, and inference, in a sound order. Every assumes resolves and every hands_on is picked up by grade 12. Inverse-function ownership in the rows is consistent (begun in Algebra I, owned here, used in grade 12).

Earlier findings: v116's ten FIRM rows. Four touch row text and are SOFT below: "integer bases" for the exponent laws, where the laws need positive bases; the fixed-volume box, which needs its shape fixed; the open-box sheet with no cutting control; and "technology or tables" where S-ID.A.4 names spreadsheets too. The rest are course items: the frame and unit 3 put F-BF.B.4a in Algebra I against the rows; units 5 and 7 use invented data where two rows ask for real data (the course must fit the row, or the owner changes the row); and the keys on days 68 and others fail on allowed inputs.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | alg2-rational-exponents | SOFT | content precision | "integer bases": the laws fail for negative bases (((-8)^2)^(1/2) = 8, not -8) | "Numbers: positive bases for the general laws; odd roots of negatives as single values only" | s03.md:26 already restricts |
| data/progressions/math.csv | alg2-rational-functions | SOFT | content precision | "the side of a box with a fixed volume" does not fix the surface area | "the side of a square-based box with a fixed volume that minimises surface area" | s02.md:136, :223 |
| data/progressions/math.csv | alg2-polynomial-arithmetic | SOFT | safety specification | open box cut from a sheet, no cutting note | add "Teacher note: use a drawn or precut net; if students cut, supervise scissors use." | s02.md:188 |
| data/progressions/math.csv | alg2-normal-distributions | SOFT | standard wording | "technology or tables" lets a class skip spreadsheets, which S-ID.A.4 names | "with a calculator or spreadsheet and with a table" | s07.md:100 |

For the lower layers:
- docs/courses/algebra-ii/frame.md:110, s03.md:21, :26, :96, :192 | F-BF.B.4a is owned here per the rows; the frame and unit 3 should say so.
- docs/courses/algebra-ii/s05.md:21, :78, :157; s07.md:100, :185 | alg2-combining-functions-models and alg2-normal-distributions ask for real data; the units use invented data throughout. Use at least one real data set in each, or raise it with the owner under "For the layer above".
- docs/courses/algebra-ii/s06.md:114 | E6 key: the range is [2 - |a|, 2 + |a|]; a = 0 has no period.
- docs/courses/algebra-ii/s01.md:66, :75, items.csv:25 | item 3 asks for any rule fitting 9, 18, 36; score any rule that fits, and fix the stage 3 count (60).
- docs/courses/algebra-ii/s02.md:136, :223 | day 32: fix the box shape before asking for one rational graph.
- docs/courses/algebra-ii/s03.md:92 | day 68 E3a: √(-16), not √(-20), for the integer-part introduction.
- docs/courses/algebra-ii/scope-and-sequence.md:94, :121 | F-BF.B.3 and F-IF.C.7 need the technology experience the rows name; paper and tables are a fallback, not a replacement.

Counts: FIRM 0. SOFT 4. Lower-layer items 7.

<!-- read-hashes {"prog:math:11": {"data/progressions/math.csv#11": "f8a5ae1554aadf72"}} -->
