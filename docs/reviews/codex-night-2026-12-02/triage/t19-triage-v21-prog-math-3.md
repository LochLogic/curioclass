STATUS: DONE
Source: _scratch\codex-night\reports\v21-prog-math-3.md
Counts: align 6, owner 3, stale 0, disagree 0.

### 1. data/progressions/math.csv:93 m3-equivalent-fractions | align | wrong content

Why: With a = 1, b = 2 and n = 2, the printed right side evaluates left to right to 2, while the left side is 1/2. The grade 4 row at data/progressions/math.csv:102 and 4.NF.A.1 at data/standards/ccss-math-standards.txt:139 both group the numerator and denominator separately.

Edit: data/progressions/math.csv:93 (skill_id=m3-equivalent-fractions, notes) | `no general rule (a/b = n x a / n x b is grade 4).` | `no general rule. Grade 4 explains why a/b = (n × a)/(n × b) for a positive whole number n.`

Ripple: data/progressions/parts/math-35.csv:19 (band draft).

### 2. data/progressions/math.csv:96 m3-mass-volume | align | wrong model

Why: Day 122 supplies a balance with metric masses or a metric kitchen scale (data/plans/math-grade-3/days.csv:123). Level pans show equal mass, a metric scale gives a mass reading, and day 124 uses vertical graduations for liquid volume (docs/courses/math-grade-3/s07.md:162).

Edit: data/progressions/math.csv:96 (skill_id=m3-mass-volume, notes) | `Measure and estimate liquid volumes and masses in grams, kilograms and liters, reading scales on beakers and balances as vertical number lines, and solve one-step problems with all four operations about masses or volumes in the same units, using drawings such as a beaker with a scale.` | `Measure and estimate liquid volumes and masses in grams, kilograms and liters. Read the graduated marks on a liquid container as a vertical number line. On a two-pan balance, balance the object with known masses and total them. On a metric scale, read the displayed mass and its unit. Solve one-step problems with all four operations about masses or volumes in the same units, using drawings such as a beaker with a scale.`

Edit: docs/courses/math-grade-3/frame.md:121 | `unit 7 (minutes, scales as vertical number lines, line plots)` | `unit 7 (minutes, graduated liquid-volume scales as vertical number lines, line plots)`

Edit: docs/courses/math-grade-3/frame.md:137 | `reading scales as vertical number lines` | `reading liquid-container marks as a vertical number line and measuring mass by totaling known masses on a level two-pan balance or reading a metric scale`

Edit: docs/courses/math-grade-3/scope-and-sequence.md:105 | `The scale is understood as a number line, and diagrams and equations express quantities rather than merely supply an operation.` | `Read the graduated marks on a liquid container as a vertical number line. On a two-pan balance, balance the object with known masses and total them. On a metric scale, read the displayed mass and its unit. Use diagrams and equations to express the quantities.`

Edit: data/plans/math-grade-3/days.csv:123 (day=122, note) | `Read scales as vertical number lines; no conversions.` | `On a two-pan balance, balance the object with known masses and total them. On a metric scale, read the displayed mass and its unit. Keep measurements in the original unit.`

Edit: data/plans/math-grade-3/source-map.csv:104 (source=IM G3 U6 L6, why) | `Read scales as vertical number lines; no conversions.` | `On a two-pan balance, balance the object with known masses and total them. On a metric scale, read the displayed mass and its unit. Keep measurements in the original unit.`

Edit: docs/courses/math-grade-3/s07.md:160 (generated day list, refresh from days.csv) | `Read scales as vertical number lines; no conversions.` | `On a two-pan balance, balance the object with known masses and total them. On a metric scale, read the displayed mass and its unit. Keep measurements in the original unit.`

Ripple: docs/courses/math-grade-3/frame.md:121, docs/courses/math-grade-3/frame.md:137, docs/courses/math-grade-3/scope-and-sequence.md:105, data/plans/math-grade-3/days.csv:123, data/plans/math-grade-3/source-map.csv:104, docs/courses/math-grade-3/s07.md:160 (generated), data/progressions/parts/math-35.csv:22 (band draft), docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:5379 and docs/reviews/frame-english-language-development-grades-3-to-5-codex-2026-11-25.md.log:5055 (historical quotations).

### 3. docs/courses/math-grade-3/s01.md:29 m3-mult-fluency | align | assessment claim

Why: The day 152 protocol carries each unobserved fact into the grade 4 handoff as unverified (docs/courses/math-grade-3/scope-and-sequence.md:142, data/plans/math-grade-3/days.csv:153). The learning target remains recall of all products of two one-digit numbers (data/progressions/math.csv:81).

Edit: docs/courses/math-grade-3/s01.md:29 | `unit 4 completes strategy fluency, and year-end checks establish full fact fluency.` | `unit 4 completes strategy fluency. Day 152 updates recall, efficient-strategy and counting records for the facts observed. Unobserved products remain unverified.`

Edit: docs/courses/math-grade-3/s01.md:38 | `Unit 4 completes 3.OA.B.5, 3.OA.D.9 and strategy fluency. Year-end checks establish full fact fluency.` | `Unit 4 completes 3.OA.B.5, 3.OA.D.9 and strategy fluency. Day 152 updates recall, efficient-strategy and counting records for the facts observed. Unobserved products remain unverified.`

Edit: docs/courses/math-grade-3/s02.md:23 | `Unit 4 completes division, strategy fluency and 3.MD.C.7c; year-end checks establish product recall.` | `Unit 4 completes division, strategy fluency and 3.MD.C.7c. Day 152 updates recall, efficient-strategy and counting records for the facts observed. Unobserved products remain unverified.`

Edit: docs/courses/math-grade-3/s03.md:25 | `Unit 4 completes division strategies and both table types; year-end checks establish full fact fluency.` | `Unit 4 completes division strategies and both table types. Day 152 updates recall, efficient-strategy and counting records for the facts observed. Unobserved products remain unverified.`

Ripple: docs/courses/math-grade-3/s01.md:38, docs/courses/math-grade-3/s02.md:23, docs/courses/math-grade-3/s03.md:25, docs/reviews/consolidation/step4-E2/census.csv:2499 and docs/reviews/consolidation/step4-E2/hand-list.csv:816 (historical quotations).

### 4. data/progressions/math.csv:93 m3-equivalent-fractions | align | standard boundary

Why: Standard 3.NF.A.3c gives 3 = 3/1 (data/standards/ccss-math-standards.txt:110). Unit 6 already states the denominator-1 exception, teaches n = n/1 on day 101 and scores 5 = 5/1 on day 113 (docs/courses/math-grade-3/s06.md:25, 178 and 61).

Edit: data/progressions/math.csv:93 (skill_id=m3-equivalent-fractions, notes) | `Limits: special cases only, denominators 2, 3, 4, 6 and 8;` | `Limits: Use denominators 2, 3, 4, 6 and 8 for partitioning and comparison. For 3.NF.A.3c also write whole numbers as n/1. Grade 3 covers special cases only and introduces`

Edit: docs/courses/math-grade-3/frame.md:136 | `Denominators 2, 3, 4, 6 and 8 only` | `Denominators are 2, 3, 4, 6 and 8, with denominator 1 for whole-number notation.`

Edit: docs/courses/math-grade-3/scope-and-sequence.md:95 | `Denominators are 2, 3, 4, 6 and 8 throughout.` | `Denominators are 2, 3, 4, 6 and 8, with denominator 1 for whole-number notation.`

Edit: data/plans/math-grade-3/days.csv:93 (day=92, note) | `Denominators throughout: 2, 3, 4, 6 and 8 only.` | `Denominators are 2, 3, 4, 6 and 8, with denominator 1 for whole-number notation.`

Edit: data/plans/math-grade-3/source-map.csv:81 (source=IM G3 U5 L1, why) | `Denominators throughout: 2, 3, 4, 6 and 8 only.` | `Denominators are 2, 3, 4, 6 and 8, with denominator 1 for whole-number notation.`

Edit: docs/courses/math-grade-3/s06.md:169 (generated day list, refresh from days.csv) | `Denominators throughout: 2, 3, 4, 6 and 8 only.` | `Denominators are 2, 3, 4, 6 and 8, with denominator 1 for whole-number notation.`

Edit: docs/courses/math-3-5-progression.md:38 | `Limit: denominators 2, 3, 4, 6, 8.` | `Limit: denominators 2, 3, 4, 6 and 8, with denominator 1 for whole-number notation.`

Edit: docs/courses/math-3-5-progression.md:203 | `Denominators 2, 3, 4, 6, 8 (Std. p. 24, footnote 5).` | `Denominators 2, 3, 4, 6 and 8 (Std. p. 24, footnote 5), with denominator 1 for whole-number notation (3.NF.A.3c).`

Edit: docs/courses/math-4/s03.md:42 | `3.NF.A.3a to d, with denominators 2, 3, 4, 6, 8.` | `3.NF.A.3a to d, with denominators 2, 3, 4, 6 and 8, plus denominator 1 for whole-number notation.`

Ripple: docs/courses/math-grade-3/frame.md:136, docs/courses/math-grade-3/scope-and-sequence.md:95, data/plans/math-grade-3/days.csv:93, data/plans/math-grade-3/source-map.csv:81, docs/courses/math-grade-3/s06.md:169 (generated), docs/courses/math-3-5-progression.md:38, docs/courses/math-3-5-progression.md:203, docs/courses/math-4/s03.md:42, data/progressions/parts/math-35.csv:19 (band draft), docs/reviews/frame-math-grade-3-2026-11-14.md:101, docs/reviews/progression-math-2026-11-13.md:200, docs/reviews/progression-math-reconcile-2026-11-13.md:45, docs/reviews/frame-computer-science-grade-3-codex-2026-11-25.md.log:5378, docs/reviews/frame-english-language-development-grades-3-to-5-codex-2026-11-25.md.log:5054 and docs/reviews/frame-music-grades-3-to-5-codex-2026-11-25.md.log:4613 (historical records).

### 5. data/progressions/math.csv:99 m3-perimeter | align | wrong content

Why: On the rectangle at docs/courses/math-grade-3/s08.md:63, doubling the sum of the two opposite 7-centimeter sides gives 28 centimeters. The answer key uses 7 + 4 + 7 + 4 = 22 centimeters.

Edit: data/progressions/math.csv:99 (skill_id=m3-perimeter, notes) | `double the sum of two sides` | `add one length and one width, then double their sum because opposite sides are equal`

Ripple: data/progressions/parts/math-35.csv:25 (band draft).

### 6. data/progressions/math.csv:96 m3-mass-volume | align | grade placement

Why: Grade 4 owns multiplicative comparison, and grade 5 owns measuring solid volume in cubic units (data/standards/ccss-math-standards.txt:128, 129 and 196). The receiving grade 5 row already names cubic centimeters (data/progressions/math.csv:127).

Edit: data/progressions/math.csv:96 (skill_id=m3-mass-volume, notes) | `Limits: one-step problems; no compound units (cubic centimeters) and no multiplicative comparison (times as much) problems, which wait for grade 4.` | `Use one-step problems with quantities in the same unit. Grade 3 excludes compound units. Multiplicative comparison begins in grade 4. Measuring solid volume in cubic units begins in grade 5.`

Ripple: data/progressions/parts/math-35.csv:22 (band draft).

### 7. data/progressions/math.csv:80 m3-properties | owner | course boundary

Why: Unit 4 assesses the properties with one-digit starting factors, while unit 5 scores a 4 × 13 rectangle and 52 ÷ 4 under the same code (docs/courses/math-grade-3/s04.md:58, docs/courses/math-grade-3/s05.md:60). The choice is whether the named property skill includes larger starting factors or treats those tasks as later applications.

Edit: data/progressions/math.csv:80 (skill_id=m3-properties, notes) | `Limits: single-digit factors, products within 100.` | `Build the properties with one-digit facts. Apply them to whole-number products and exact division with product or dividend at most 100, including decomposing a larger factor or dividend.`

Ripple: data/progressions/parts/math-35.csv:6 (band draft).

Options: Include larger starting factors in the property skill within 100, or keep one-digit starting factors for its scored examples and use the larger rectangle as an application after unit 4.

Recommend: Include larger factors within 100 because docs/courses/math-grade-3/frame.md:135 already calls for breaking apart teen numbers and numbers past 20 with the unit 4 properties.

### 8. docs/courses/math-grade-3/s07.md:33 m3-mass-volume, m3-mult-fluency | owner | course boundary

Why: Unit 7 specifies one-digit facts, but its scored item requires 72 ÷ 6 = 12 (docs/courses/math-grade-3/s07.md:69). The grade permits larger-factor strategies (data/progressions/math.csv:81), and either 72 ÷ 6 or 48 ÷ 6 can assess an equal share measured in grams under 3.MD.A.2.

Edit: docs/courses/math-grade-3/s07.md:33 | `Calculations stay within taught whole-number ranges; multiplication and division use one-digit facts.` | `Calculations stay within taught whole-number ranges. Use known one-digit products and related strategies for exact measurement problems with product or dividend within 100.`

Ripple: data/progressions/parts/math-35.csv:7 (band draft repeats the one-digit limit for products and related quotients).

Options: Allow a strategy for a larger factor and keep the 72-gram item, or retain the unit's one-digit limit and split 48 grams among six bags, with an 8-gram answer.

Recommend: Keep 72 grams and the 12-gram key because students already solve equal-share measurement problems with larger factors in unit 5 (docs/courses/math-grade-3/s05.md:71).

### 9. data/progressions/math.csv:77 m3-equal-groups | owner | course boundary

Why: Day 15 tags both equal groups and fact practice when students work with groups of 2, 5 and 10 (data/plans/math-grade-3/days.csv:16, docs/courses/math-grade-3/s01.md:184). The unit's scored interpretation uses 7 × 4 (docs/courses/math-grade-3/s01.md:84), so the course can either include 10 in the equal-groups skill or reserve it for the fact-practice part of day 15.

Edit: data/progressions/math.csv:77 (skill_id=m3-equal-groups, notes) | `Limits: whole numbers, single-digit factors (products within 100).` | `Begin with one-digit factors and include groups of 10 in unit 1. Keep products within 100. The year-end memory requirement covers products of two one-digit numbers.`

Ripple: data/progressions/parts/math-35.csv:3 (band draft).

Options: Include groups of 10 in equal-group interpretation, or keep both factors one digit for interpretation and label groups of 10 on day 15 as a fluency extension.

Recommend: Include groups of 10 because unit 1 already has students practice understood products with 10 as a factor (docs/courses/math-grade-3/s01.md:36).

Owner list:

- Finding 7. Allow children to show the break-apart strategy on 4 × 13 and 52 ÷ 4, or reserve its scored examples for one-digit factors. Recommend allowing the larger factor.
- Finding 8. Keep the 72-gram sharing problem and allow children to work out 72 ÷ 6, or use 48 grams so they can answer from a one-digit fact. Recommend keeping 72 grams.
- Finding 9. Let children explain products as groups of 10 in unit 1, or use tens only for fact practice. Recommend including groups of 10 in the explanation work.
