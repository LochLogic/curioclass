STATUS: PASS
Line: prog math 1
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/math.csv, the 26 grade 1 rows in full, with the Kindergarten rows they assume and the grade 2 rows they hand on to; the grade 1 Common Core list (1.OA, 1.NBT, 1.MD, 1.G); `progression.py check math` (no grade 1 failures); the latest Codex read v111 and the fixes merged since.

Verdict: Every grade 1 standard has one full owner, with 1.OA.A.1, 1.OA.C.6 and 1.NBT.C.4 built across contributing rows and closed by named owners. Strategy levels follow the Progressions (counting on, make ten, decompose to a ten, related facts), the equal sign is taught as "the same as", place value moves from ten ones to a unit called a ten, and limits match (within 20 for facts, within 100 for adding, multiples of 10 from 10 to 90 for subtracting tens, hours and half hours). Every assumes resolves to a Kindergarten row that sends it, and every grade 2 receiver names the grade 1 row.

Earlier findings: v111's five FIRM rows. One touches row cells: five base-ten rows use loose blocks without the small-parts control that m1-ten-as-unit carries (SOFT, safety specification). The others are scope and unit items, listed below. The Kindergarten read flagged m1-add-sub-within-20's "all decompositions below 10" as more than Kindergarten sends; that is SOFT here.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/math.csv | m1-two-digit-place-value, m1-ten-more-less, m1-add-no-new-ten, m1-add-within-100, m1-subtract-tens | SOFT | safety specification | loose base-ten units with no small-parts note | add to each: "Teacher: large base-ten pieces on trays, counted back after use; drawings when pieces are not supervised." | unit 4 s04.md:130 already says this |
| data/progressions/math.csv | m1-add-sub-within-20 | SOFT | ladder | "all decompositions below 10" asks more than mk-decompose-to-10 sends (more than one pair per total) | "several decompositions of each number below 10, with grade 1 choosing the split a sum needs" | readiness check |

For the lower layers:
- docs/courses/math-grade-1/scope-and-sequence.md:50 | "math's safety cells stay empty" conflicts with the rows' small-parts and walkway notes; days 47 and 115 already fill them.
- docs/courses/math-grade-1/scope-and-sequence.md:44 | day 57 does not yet show a property used to subtract; credit 1.OA.B.3 in full where 16 - 6 regrouping is scored.
- docs/courses/math-grade-1/scope-and-sequence.md:131, s06.md:71 to :76 | day 126's compare variants need the skill and 1.OA.A.1 in their fields.
- docs/courses/math-grade-1/s04.md:203 | day 91: show the squares briefly, then cover, before the estimate.

Counts: FIRM 0. SOFT 2. Lower-layer items 4.

<!-- read-hashes {"prog:math:1": {"data/progressions/math.csv#1": "00c8ffac9e167d65"}} -->
