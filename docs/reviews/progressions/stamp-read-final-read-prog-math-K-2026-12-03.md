STATUS: PASS
Line: prog math K
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 20 Kindergarten rows in full, with the grade 1 rows they hand on to; the Kindergarten Common Core list (K.CC, K.OA, K.NBT, K.MD, K.G); `progression.py check math` (no Kindergarten failures); the latest Codex read v112 and the fixes merged since.

Verdict: Every Kindergarten standard has one full owner, with partial marks (~) closed by named completion rows (K.CC.A.3 and K.CC.B.5 in mk-count-to-20, K.OA.A.1 in mk-add-sub-expressions, K.G.A.1 and K.G.A.2 in mk-analyze-shapes). Limits match the standards and the Progressions (numerals 1 to 10 for comparing, within 10 for story problems, fluency within 5, symbols for greater and less left to grade 1). Common errors are named where they matter (endpoint alignment, the bigger-looking group). Every hands_on row in grade 1 names its Kindergarten piece in return.

Earlier findings: v112's ten FIRM rows. Two touch Kindergarten row cells and are SOFT below: the diagonal cut in mk-build-compose-shapes has no one assigned, and the row leaves out K.G.B.5's "model shapes in the world". The make-ten ladder item sits in the grade 1 row (m1-add-sub-within-20 asks for "all decompositions below 10" where the Kindergarten row and K.OA.A.3 ask for more than one way); it is listed for the grade 1 read. The other seven concern unit pages, item codes and the shorter-path load, and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | mk-build-compose-shapes | SOFT | safety specification | the diagonal cut is not assigned; the unit gives all cuts to the teacher | "(the teacher cuts a paper rectangle along a diagonal; children fit the two right triangles back together ...)" | none |
| data/progressions/math.csv | mk-build-compose-shapes | SOFT | standard wording | K.G.B.5 asks children to model shapes in the world | add: "Model things in the world (a tent, a roof, a box) by building and drawing them from shapes." | unit 3 coaster and tent task already does it |
| data/progressions/math.csv | m1-add-sub-within-20 (grade 1, for that read) | SOFT | ladder | "all decompositions below 10" asks more than the Kindergarten row sends | "several decompositions of each number below 10 (Kindergarten), with grade 1 choosing the split a sum needs" | grade 1 readiness check |

For the lower layers:
- docs/courses/math-kindergarten/s03.md:80, :118 | day 56 exit: the adult pours, the child directs, as the row says.
- docs/courses/math-kindergarten/s06.md:136 | unit 6 needs one task where one object joins a teen collection and the child says the new count without recounting.
- docs/courses/math-kindergarten/s05.md:53 | F1 should accept a drawing or an equation, as K.OA.A.3 does.
- docs/courses/math-kindergarten/s08.md:54 | the story key should accept a drawing and answer without an equation.
- docs/courses/math-kindergarten/s03.md:169 | day 48's side-length comparison is K.G.B.4, not K.G.A.2.
- data/plans/math-kindergarten/items.csv:1640, s08.md:21 | oral counting to 100 without objects is K.CC.A.1, not K.CC.B.5.
- docs/courses/math-kindergarten/scope-and-sequence.md:128 to :133 | the shorter path folds assessed work (day 39 conferences, day 49 observations, day 137 decade crossings) into minutes that cannot hold it.

Counts: FIRM 0. SOFT 3. Lower-layer items 7.

<!-- read-hashes {"prog:math:K": {"data/progressions/math.csv#K": "8ee4ddb6992d8cab"}} -->
