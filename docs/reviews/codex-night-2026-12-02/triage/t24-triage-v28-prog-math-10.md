STATUS: DONE
Source: _scratch\codex-night\reports\v28-prog-math-10.md
Counts: align 12, owner 1, stale 0, disagree 0.

### 1. data/progressions/math.csv:253, 275 geo-constructions, geo-inscribed-circumscribed | align | safety

Why: Unit 1 requires covered points during transport and offers folding. Unit 7 demonstrates tool handling and keeps points on the paper, and the day records already require passing a closed compass (docs/courses/geometry/s01.md:199, docs/courses/geometry/s07.md:126, data/plans/geometry/days.csv:35, 41).
Edit: data/progressions/math.csv:253 (geo-constructions, notes) | `Limits: constructions are justified, not just performed.` | `Limits: constructions are justified, not just performed. Teacher note: demonstrate compass use at the desk. Keep the point on the paper while drawing, cover it before carrying and pass the closed compass handle first. Offer folded bisectors and a paper construction route.`
Edit: data/progressions/math.csv:275 (geo-inscribed-circumscribed, notes) | `Uses the Geo.1 constructions and the perpendicular bisector theorem.` | `Uses the Geo.1 constructions and the perpendicular bisector theorem. Teacher note: demonstrate compass use at the desk. Keep the point on the paper while drawing, cover it before carrying and pass the closed compass handle first. Offer folded bisectors and a paper construction route.`
Ripple: data/progressions/parts/math-hs.csv:30, 52 (parallel construction notes).

### 2. data/progressions/math.csv:265, 267 geo-cross-sections-solids, geo-volume-formulas | align | safety

Why: Days 83 and 84 assign thread, clay or dough, and scissors (data/plans/geometry/days.csv:84, 85). The seated cutting, tabletop slicing, ingredient check and paper alternative come directly from docs/courses/geometry/s05.md:153.
Edit: data/progressions/math.csv:265 (geo-cross-sections-solids, notes) | `Numbers: none computed; shapes are named and sketched.` | `Numbers: none computed; shapes are named and sketched. Teacher note: offer precut paper layers. When cutting, use scissors seated. Use thread only across clay resting on a tabletop. Check dough ingredients before use, keep materials out of mouths and switch to paper if irritation occurs.`
Edit: data/progressions/math.csv:267 (geo-volume-formulas, notes) | `Modeling standard (G-GMD.A.3).` | `Modeling standard (G-GMD.A.3). Teacher note: offer precut paper layers. When cutting, use scissors seated. Use thread only across clay resting on a tabletop. Check dough ingredients before use, keep materials out of mouths and switch to paper if irritation occurs.`
Ripple: data/progressions/parts/math-hs.csv:42, 44 (parallel solids notes).

### 3. data/progressions/math.csv:262 geo-similar-triangle-proofs | align | safety

Why: The two safety cells already specify tabletop string and a supervised, marked area away from traffic, and the unit adds level ground and the ban on climbing or looking at the sun (data/plans/geometry/days.csv:51, 65 and docs/courses/geometry/s03.md:175). The shared writing brief says math leaves the field empty, but the schema accepts these existing controls (docs/pipeline/briefs/sequence-write.md:71 and scripts/sequence.py:83, 86, 88).
Edit: data/progressions/math.csv:262 (geo-similar-triangle-proofs, notes) | `G-SRT.B.5 is applied again in the trigonometry, coordinate and circle units.` | `G-SRT.B.5 is applied again in the trigonometry, coordinate and circle units. Teacher note: use supplied shadow data indoors. Optional outdoor measurements take place on supervised, level, marked ground away from traffic. Measure shadows from the ground. No climbing or looking at the sun.`
Edit: docs/courses/geometry/scope-and-sequence.md:172 | `Math safety cells remain empty as the schema requires.` | `Use each activity’s safety directions, including the day 50 string rule and day 64 outdoor measurement rule.`
Ripple: docs/courses/geometry/scope-and-sequence.md:172; data/progressions/parts/math-hs.csv:39; docs/pipeline/briefs/sequence-write.md:71. The empty-cell wording also appears in docs/courses/algebra-i/scope-and-sequence.md:135, docs/courses/algebra-ii/scope-and-sequence.md:151, docs/courses/math-grade-1/scope-and-sequence.md:50, docs/courses/math-grade-3/scope-and-sequence.md:7, docs/courses/math-grade-4/scope-and-sequence.md:7, docs/courses/math-grade-5/scope-and-sequence.md:160, docs/courses/math-grade-6/scope-and-sequence.md:135 and docs/courses/math-grade-8/scope-and-sequence.md:7. Historical wording: docs/reviews/sequence-geometry-fixes-2026-11-15.md:58, docs/reviews/math-tools-data-gaps-2026-11-14.md:44, docs/reviews/units-read-math-kindergarten-2026-11-24.md:77, docs/reviews/sequence-math-kindergarten-fixes-2026-11-15.md:38, docs/reviews/sequence-math-grade-5-fixes-2026-11-15.md:61, docs/reviews/sequence-math-grade-8-fixes-2026-11-15.md:48, docs/reviews/frame-precalculus-fixes-2026-11-16.md:41 and docs/reviews/sequence-calculus-gemini-2026-11-24.md:24.

### 4. data/progressions/math.csv:278 geo-two-way-probability | align | content

Why: For two independent fair coin tosses, the probability of first heads given second heads and its reverse are both 1/2. Unit 8 asks students to identify the event after “given,” so its general scoring rule should target an unchecked reversal (docs/courses/geometry/s08.md:30, 132).
Edit: data/progressions/math.csv:278 (geo-two-way-probability, notes) | `in everyday language (the chance of A given B is not the chance of B given A).` | `in everyday language. Condition on B for A given B and on A for B given A. The two probabilities can differ or coincide. Identify the group before comparing the numbers.`
Edit: docs/courses/geometry/s08.md:132 | `Treats reversed conditional probabilities as equal.` | `Assumes the reversed conditionals must be equal without checking their reference groups.`
Ripple: docs/courses/geometry/s08.md:132 (general rule), 77, 80 (item-specific uses of error F, where the values do differ); data/progressions/parts/math-hs.csv:55; docs/reviews/frame-social-and-emotional-learning-grades-9-to-12-codex-2026-11-25.md.log:6708 (quoted row).

### 5. data/progressions/math.csv:260 geo-dilations | align | content

Why: For center (0, 0) and k = 1, the image of y = 2 is y = 2. Geometry defines parallel lines as distinct, specifies positive scale factors and already qualifies its error example as a nonidentity dilation (docs/courses/geometry/s01.md:26 and docs/courses/geometry/s03.md:28, 146).
Edit: data/progressions/math.csv:260 (geo-dilations, notes) | `Verify experimentally the properties of a dilation with a given centre and scale factor: a line not through the centre goes to a parallel line, a line through the centre is unchanged, and every segment is scaled by the scale factor.` | `Verify experimentally the properties of a dilation with a given center and scale factor k. Use k > 0. A line through the center maps to itself. For k different from 1, a line away from the center maps to a distinct parallel line. For k = 1 every point is fixed. Segment lengths are multiplied by k.`
Edit: docs/courses/geometry/frame.md:102 | `Dilations verified by experiment: a line not through the center goes to a parallel line and a line through it is unchanged (G-SRT.A.1a); every segment is scaled by the scale factor (G-SRT.A.1b).` | `Verify dilations by experiment with k > 0. A line through the center maps to itself. For k different from 1, a line away from the center maps to a distinct parallel line. For k = 1 every point is fixed (G-SRT.A.1a). Segment lengths are multiplied by k (G-SRT.A.1b).`
Ripple: docs/courses/geometry/frame.md:102; data/progressions/parts/math-hs.csv:37; docs/spec-fixes/courses/math-10.md:318; docs/agents/catalog/rows/math-x-9.jsonl:1. The standard is quoted in data/standards/ccss-math-standards.txt:456, docs/agents/catalog/batches/math-x-9.md:9 and docs/courses/geometry/s03.md:79 (the example uses k = 5/4).

### 6. data/progressions/math.csv:266 geo-scaling-area-volume | align | downstream agreement

Why: Geometry day 99 contributes to both algebra standards without scoring them (data/plans/geometry/days.csv:100). Algebra II unit 2 already completes them under the two named rows (data/progressions/math.csv:283, 286 and docs/courses/algebra-ii/scope-and-sequence.md:62, 118).
Edit: data/progressions/math.csv:266 (geo-scaling-area-volume, notes) | `Completes F-IF.C.7b (piecewise and absolute value graphs were Algebra I).` | `Completes F-IF.C.7b (piecewise and absolute value graphs were Algebra I). Geometry contributes to A-CED.A.2 and A-SSE.A.1a on day 99. Algebra II completes both in unit 2: alg2-rational-functions owns A-CED.A.2 and alg2-polynomial-arithmetic owns A-SSE.A.1a.`
Edit: docs/courses/geometry/s05.md:28 | `**A-CED.A.2:** (unscored contribution; owned by Algebra I)` | `**A-CED.A.2:** (unscored contribution; owned by Algebra II, alg2-rational-functions)`
Edit: docs/courses/geometry/s05.md:29 | `**A-SSE.A.1a:** (unscored contribution; owned by Algebra I)` | `**A-SSE.A.1a:** (unscored contribution; owned by Algebra II, alg2-polynomial-arithmetic)`
Edit: docs/courses/geometry/s05.md:33 | `These are unscored contributions, not completion; Algebra I owns both.` | `Geometry contributes both on day 99 without scoring them. Algebra II completes both in unit 2.`
Ripple: docs/courses/geometry/s05.md:28, 29, 33; data/progressions/parts/math-hs.csv:43 (parallel contribution row). Historical copies of the incorrect owner labels: docs/reviews/consolidation/step4-E2/hand-list.csv:325, 771, docs/reviews/consolidation/step4-E2/census.csv:2080, 2081 and docs/reviews/consolidation/step4-E2/groups.md:139.

### 7. data/progressions/math.csv:266 geo-scaling-area-volume | align | standards boundary

Why: The day 99 graph record includes (−8, −2) on the cube-root graph, even though −8 cannot be a physical volume factor. The unit key and scope explicitly require the mathematical domains (docs/courses/geometry/s05.md:33, 84 and docs/courses/geometry/scope-and-sequence.md:83).
Edit: data/progressions/math.csv:266 (geo-scaling-area-volume, notes) | `Limits: similar figures and solids only.` | `Use positive factors for physical scaling of similar figures and solids. Then graph y = √x for x ≥ 0 and y = ∛x for every real x, including negative inputs. Identify which points the physical situation can represent.`
Ripple: data/progressions/parts/math-hs.csv:43.

### 8. data/progressions/math.csv:263, 276 geo-right-triangle-trig, geo-arcs-sectors-radians | align | ladder

Why: Unit 4 defines ratios for acute angles, and day 137 uses a radius-one circle to measure angles through one turn (docs/courses/geometry/s04.md:69, docs/courses/geometry/s07.md:23, 24 and data/plans/geometry/days.csv:138). The receiving Algebra II row extends sine and cosine to every real angle (data/progressions/math.csv:299).
Edit: data/progressions/math.csv:263 (geo-right-triangle-trig, notes) | `Limits: acute angles in right triangles; the unit circle and angles beyond 90 degrees are grade 11.` | `Unit 4 defines sine, cosine and tangent for acute angles in right triangles. Geometry unit 7 uses the unit circle to interpret radian measure through one turn. Algebra II extends sine and cosine to all real angles.`
Ripple: data/progressions/parts/math-hs.csv:40.

### 9. data/progressions/math.csv:277 geo-sample-spaces-events | align | readiness

Why: Day 143 checks drawing the two-stage tree, and day 144 uses that result and retrieves the prediction comparison (docs/courses/geometry/s08.md:48, 52, 63 and data/plans/geometry/days.csv:144, 145). Grade 9 Biology awarded points for comparing expected and observed counts and explaining sampling variation (docs/courses/biology/s06.md:85, 87, 89).
Edit: data/progressions/math.csv:277 (geo-sample-spaces-events, notes) | `Re-entry (revisited): rebuild m7-probability-models, m7-compound-events briefly before using it, opening with a readiness check; fluent recall after 2 grades without the skill is not assumed.` | `Day 143 checks m7-compound-events, including making a two-stage tree. Day 144 rebuilds it from that result and retrieves predicted versus observed frequency from m7-probability-models, the component assessed in grade 9 Biology on day 93.`
Edit: docs/courses/geometry/frame.md:24 | `Grade 7 construction, section, circle and probability rows also get readiness before first use.` | `Grade 7 construction, cross-section and circle rows also get readiness before first use. Day 143 checks m7-compound-events with a two-stage tree. Day 144 uses the result for the rebuild and retrieves predicted versus observed frequency from m7-probability-models after its grade 9 Biology use.`
Edit: docs/courses/geometry/frame.md:60 | `m7-probability-models (grade 7): IM 7.8, lessons 4 to 8 | Unit 8, geo-sample-spaces-events | skip, revisited` | `m7-probability-models (grade 7): IM 7.8, lessons 4 to 8 | Unit 8, geo-sample-spaces-events | retrieve predicted versus observed frequency on day 144 after grade 9 Biology day 93. Day 143 checks m7-compound-events only.`
Edit: docs/courses/geometry/frame.md:107 | `Readiness day: m7-compound-events and m7-probability-models rebuilt briefly (revisited after three years); the tree diagram reactivated.` | `Day 143 checks m7-compound-events, including making a two-stage tree. Day 144 rebuilds it from that result and retrieves predicted versus observed frequency from m7-probability-models, the component assessed in grade 9 Biology on day 93.`
Edit: docs/courses/geometry/scope-and-sequence.md:99 | `Day 143 responds, then checks unit 8's older probability rows and tree representation.` | `Day 143 responds, then checks m7-compound-events, including making a two-stage tree.`
Ripple: docs/courses/geometry/frame.md:24, 60, 107; docs/courses/geometry/scope-and-sequence.md:99. Historical accounts of the two-row check: docs/reviews/sequence-geometry-codex-2026-11-15.md:144, docs/reviews/codex-write-lens-sequence-geometry-s07-2026-11-16.md:1 and docs/reviews/codex-write-fix-geometry-s08-2026-11-16.md:13.

### 10. data/progressions/math.csv:268 geo-modeling-objects-density | align | downstream agreement

Why: Day 97 specifies objects and places and rules out a body-size model. Day 98 distinguishes material density from people per area using fictional places (data/plans/geometry/days.csv:98, 99 and docs/courses/geometry/s05.md:188, 189).
Edit: data/progressions/math.csv:268 (geo-modeling-objects-density, notes) | `a person as a set of solids` | `a storage tank as a cylinder with two hemispherical ends`
Edit: data/progressions/math.csv:268 (geo-modeling-objects-density, notes) | `Limits: simplified models stated as such.` | `Limits: simplified models stated as such. Use objects and supplied measurements, materials for mass per volume, and fictional places for population per area.`
Ripple: data/progressions/parts/math-hs.csv:45.

### 11. data/progressions/math.csv:254 geo-rigid-motion-definitions | align | downstream agreement

Why: Day 10 teaches point rules, and day 25 awards credit for drawing images and explaining which measurements the rules preserve (docs/courses/geometry/s01.md:32, 91, 94). Unit 6 then builds rules for coordinate proofs (docs/courses/geometry/s06.md:19).
Edit: data/progressions/math.csv:254 (geo-rigid-motion-definitions, notes) | `Numbers: angle measures of rotations in degrees (90, 180, multiples of 60 and 72), coordinates only as a check.` | `Numbers: angle measures of rotations in degrees (90, 180, multiples of 60 and 72). Use given point rules to draw images and compare invariants, alongside tracing and construction. Unit 6 develops and writes coordinate rules for algebraic proofs.`
Ripple: data/progressions/parts/math-hs.csv:31.

### 12. data/progressions/math.csv:280 geo-conditional-independence | align | standards boundary

Why: S-CP.B.8 specifies a uniform model, while the independence and conditional-quotient standards also apply to unequal probabilities (data/standards/ccss-math-standards.txt:506, 507, 510, 512). The unit already weights the color paths and uses equally likely labeled pairs for the multiplication-rule task (docs/courses/geometry/s08.md:32, 80, 82).
Edit: data/progressions/math.csv:280 (geo-conditional-independence, notes) | `Limits: uniform probability models; permutations, combinations and expected value are (+) and excluded.` | `Use finite models for conditional probability and independence. Use probability weights for unequal outcomes and require a positive probability for the condition. Use equally likely labeled outcomes for the S-CP.B.8 multiplication-rule task. Permutations, combinations and expected value are (+) and excluded.`
Ripple: data/progressions/parts/math-hs.csv:57.

### 13. data/progressions/math.csv:274, 275 geo-circle-angle-relationships, geo-inscribed-circumscribed | owner | downstream agreement

Why: The scope drops the construction, but the frame and unit allow it as an extension (docs/courses/geometry/scope-and-sequence.md:101, docs/courses/geometry/frame.md:106, 165 and docs/courses/geometry/s07.md:23). Precalculus already owns G-C.A.4 and teaches the construction on day 134, so the choice concerns optional Geometry instruction (data/progressions/math.csv:328 and data/plans/precalculus/days.csv:135).
Edit: data/progressions/math.csv:274 (geo-circle-angle-relationships, notes) | `Limits: constructing a tangent from a point outside the circle is (+) and excluded.` | `Geometry proves the radius-tangent relationship at the point of contact. Precalculus teaches the construction of tangents from an external point in pc-conics.`
Edit: data/progressions/math.csv:275 (geo-inscribed-circumscribed, notes) | `Limits: triangles and cyclic quadrilaterals; the tangent construction from an outside point is (+) and excluded.` | `Limits: triangles and cyclic quadrilaterals. Geometry proves the radius-tangent relationship at the point of contact. Precalculus teaches the construction of tangents from an external point in pc-conics.`
Edit: docs/courses/geometry/s07.md:23 | `External-point tangent construction remains optional.` | `Geometry proves the radius-tangent relationship at the point of contact. Precalculus teaches the construction of tangents from an external point in pc-conics.`
Edit: docs/courses/geometry/frame.md:106 | `Extensions: the base text's "Viewing Distances" extended; the (+) tangent-line construction shown as an extension only.` | `Extension: the base text's "Viewing Distances" extended. Geometry proves the radius-tangent relationship at the point of contact. Precalculus teaches the construction of tangents from an external point in pc-conics.`
Edit: docs/courses/geometry/frame.md:165 | `Lesson 3 (tangent lines) teaches the G-C.A.2 tangent fact; the (+) tangent construction stays an extension.` | `Lesson 3 teaches G-C.A.2. Geometry proves the radius-tangent relationship at the point of contact. Precalculus teaches the construction of tangents from an external point in pc-conics.`
Ripple: docs/courses/geometry/frame.md:106, 165; docs/courses/geometry/s07.md:23; data/progressions/parts/math-hs.csv:51, 52. The day 129 wording says only that the construction is outside required content (docs/courses/geometry/s07.md:146 and data/plans/geometry/days.csv:130). Related tool records also call for the grade 10 construction: docs/spec-fixes/courses/math-10.md:40, 42, 44 and docs/agents/catalog/rows/math-x-9.jsonl:3.
Options: Teach the construction for the first time in Precalculus, or keep an optional Geometry preview with full teaching and assessment in Precalculus.
Recommend: Defer the construction to Precalculus because the settled Geometry scope keeps the radius-tangent proof and Precalculus already schedules the construction.

Owner list:

13. Should Geometry offer an optional lesson on drawing a tangent from a point outside a circle? I recommend saving the construction for Precalculus and keeping the proof about the radius and tangent in Geometry.
