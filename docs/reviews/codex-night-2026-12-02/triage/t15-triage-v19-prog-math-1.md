STATUS: DONE
Source: _scratch\codex-night\reports\v19-prog-math-1.md
Counts: align 9, owner 2, stale 0, disagree 0.

### 1. data/progressions/math.csv:34, data/progressions/math.csv:43 m1-ten-as-unit, m1-measure-length-units | align | safety

Why: Unit 3 already requires adult-cut paper substitutes and supervised table use (docs/courses/math-grade-1/s03.md:151, data/plans/math-grade-1/days.csv:48). Unit 6 keeps small pieces out of mouths and long rows on tables away from walkways (docs/courses/math-grade-1/s06.md:143, data/plans/math-grade-1/days.csv:113).

Edit: data/progressions/math.csv:34 [skill_id=m1-ten-as-unit, notes] | `and unit 4 section A (Units of Ten).` | `and unit 4 section A (Units of Ten). Supervise loose cubes at the table, keep pieces out of mouths, and offer large adult-cut paper squares and a ten-strip.`

Edit: data/progressions/math.csv:43 [skill_id=m1-measure-length-units, notes] | `IM Grade 1 unit 6 section B (Measure by Iterating up to 120 Length Units).` | `IM Grade 1 unit 6 section B (Measure by Iterating up to 120 Length Units). Use large equal paper units or supervise cubes and tiles at the table. Keep pieces out of mouths and long rows clear of walkways.`

Ripple: data/progressions/parts/math-k2.csv:34, data/progressions/parts/math-k2.csv:43 (band draft).

### 2. docs/courses/math-grade-1/s06.md:76 m1-measure-length-units, m1-all-problem-types | align | downstream

Why: The printed widths give 253 ÷ 23 = 11 and 368 ÷ 23 = 16 (courses/math-grade-1/u06-5/transfer-short.md:13 and courses/math-grade-1/u06-5/transfer-long.md:13). The extension slip asks how many more, and the three item keys already score 11, 16 and 5 (courses/math-grade-1/u06-5/transfer-extend.md:11, data/plans/math-grade-1/items.csv:461 to 463).

Edit: docs/courses/math-grade-1/s06.md:76 | `give two unlabelled paper strips exactly six and fourteen supplied units long.` | `give two unlabeled paper strips exactly eleven and sixteen supplied units long.`

Edit: docs/courses/math-grade-1/s06.md:76 | `Keys: six and fourteen units; eight units added, 6 + 8 = 14.` | `Keys: short strip 11 units, long strip 16 units, extension 5 units, 11 + 5 = 16.`

Edit: docs/courses/math-grade-1/s06.md:76 | `calling fourteen the added part is J` | `calling sixteen the added part is J`

Edit: docs/courses/math-grade-1/s06.md:84 | `F needs two accurate measurements and a model and equation showing the eight-unit extension. Meets: "Six units and fourteen units, drawn touching; 14 - 6 = 8 or 6 + 8 = 14, eight more units." Does not: "Six and fourteen, then 14 + 6 = 20 (J)," or a row of six with a gap (C).` | `F needs two accurate measurements and a model and equation showing the five-unit extension. Meets: "Eleven units and sixteen units, drawn touching. 16 - 11 = 5 or 11 + 5 = 16, five more units." Does not: "Eleven and sixteen, then 16 + 11 = 27 (J)," or a row of eleven with a gap (C).`

Edit: docs/courses/math-grade-1/s06.md:143 | `two unlabelled strips (six and fourteen units long)` | `two unlabeled strips (eleven and sixteen units long)`

Edit: data/plans/math-grade-1/days.csv:129 [day=128, note] | `Prepare unnumbered fifteen- and sixteen-unit strips.` | `Prepare unnumbered eleven- and sixteen-unit strips.`

Ripple: docs/courses/math-grade-1/s06.md:84, docs/courses/math-grade-1/s06.md:143, data/plans/math-grade-1/days.csv:129, docs/courses/math-grade-1/s06.md:180 (refresh the generated day list from day 128, note). Dated records only: docs/reviews/claude-fix-math-grade-1-s06-2026-11-17.md:8, docs/reviews/claude-lens-assessment-math-grade-1-s06-2026-11-17.md:2, docs/reviews/claude-lens-sequence-math-grade-1-s06-2026-11-17.md:2, docs/reviews/codex-write-lens-assessment-math-grade-1-s06-2026-11-16.md:3, docs/reviews/lead-list-lens-pass-2026-11-17.md:883, docs/reviews/units-read-math-grade-1-2026-11-24.md:41.

### 3. data/progressions/math.csv:37 m1-ten-more-less | owner | downstream

Why: Unit 4 already owns 1.NBT.C.5 and explicitly leaves ten more from 90 to 99 to unit 6 (docs/courses/math-grade-1/s04.md:27,52). The current key accepts 106 alone as counting evidence, so requiring a reason changes what each child must show in a turn that budgets eight seconds for this cue (data/plans/math-grade-1/items.csv:441, courses/math-grade-1/u06-5/number-observation.md:10, data/standards/ccss-math-standards.txt:54).

Edit: data/progressions/math.csv:37 [skill_id=m1-ten-more-less, notes] | `Limit: two-digit numbers.` | `Start at any two-digit number. Ten less may be 0 to 9 and ten more may be 100 to 109. Unit 4 starts this work and unit 6 completes the crossing of 100.`

Edit: docs/courses/math-grade-1/frame.md:135 | `Unit 4's complete days 89 to 92 record is reused without rescoring, new unit 4 tasks or relisting its codes.` | `Reuse the days 89 to 92 record without rescoring. Unit 4 owns 1.NBT.C.5. Its record covers mental changes below 100. Unit 6 completes ten more from 90 to 99.`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:113 | `Each rotation has the same complete coverage:` | `Each rotation covers the same unit 4 cases. For 1.NBT.C.5 the evidence is partial until unit 6 samples ten more from 90 to 99. The unit 4 cases are`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:127 | `day 119 makes the new numerals and crossing 100 explicit.` | `day 119 makes the new numerals and crossing 100 explicit. Day 119 also models ten more from 90 to 99, and day 120 practices it. The number record on days 126 to 127 completes that part of 1.NBT.C.5 for unit 4.`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:133 | `15 children's count/read evidence` | `15 children's count/read evidence and each child’s brief ten-more explanation`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:161 | `Unit 4's full record comes from days 89 to 92, with no rescore, new unit 4 performance or relisting of its codes.` | `Reuse unit 4’s days 89 to 92 record with no rescore or new performance. Its 1.NBT.C.5 evidence is partial until the unit 6 number record.`

Edit: data/plans/math-grade-1/days.csv:94 [day=93, note] | `reuse full days 89 to 92 evidence.` | `reuse the days 89 to 92 evidence. The 1.NBT.C.5 record covers changes below 100 until unit 6 completes it.`

Edit: docs/courses/math-grade-1/s06.md:18 | `and 1.OA.A.1. Addition` | `and 1.OA.A.1. The number record also completes the crossing-of-100 case for 1.NBT.C.5, owned by unit 4. Addition`

Edit: docs/courses/math-grade-1/s06.md:54 | `Say ten more than 96; key 106.` | `In the same oral turn, record the separate 1.NBT.C.5 ten-more item for unit 4. Ask what is ten more than 96, then ask how the child knows. Key: 106. Adding one ten to nine tens gives ten tens, and the six ones stay.`

Edit: docs/courses/math-grade-1/s06.md:84 | `N separately records sequence, numeral reading, writing and collection matching.` | `N separately records sequence, numeral reading, writing and collection matching under 1.NBT.A.1. Score the mental answer and reason once under 1.NBT.C.5.`

Edit: data/plans/math-grade-1/items.csv:473 [item_id=s06-P119-more, code] | `1.NBT.A.1` | `1.NBT.C.5`

Edit: data/plans/math-grade-1/items.csv:473 [item_id=s06-P119-more, part] | `count` | `ten-more`

Edit: data/plans/math-grade-1/items.csv:475 [item_id=s06-P120-more, code] | `1.NBT.A.1` | `1.NBT.C.5`

Edit: data/plans/math-grade-1/items.csv:475 [item_id=s06-P120-more, part] | `count` | `ten-more`

Edit: data/plans/math-grade-1/items.csv:441 [item_id=s06-AN-more, code] | `1.NBT.A.1` | `1.NBT.C.5`

Edit: data/plans/math-grade-1/items.csv:441 [item_id=s06-AN-more, part] | `count` | `ten-more`

Edit: data/plans/math-grade-1/items.csv:441 [item_id=s06-AN-more, answer] | `106.` | `106. Adding one ten to nine tens gives ten tens, and the six ones stay.`

Edit: data/plans/math-grade-1/items.csv:441 [item_id=s06-AN-more, steps] | `Record the spoken result. No ten-strip is in view.` | `Ask how the child knows after hearing the answer. Record the answer and reason once. Keep the ten-strip out of view.`

Edit: data/plans/math-grade-1/items.csv:441 [item_id=s06-AN-more, samples] | `Shown: 106.` | `Shown: 106. One more ten, same six ones.`

Edit: data/plans/math-grade-1/days.csv:120 [day=119, skills] | `m1-count-to-120; m1-measure-length-units` | `m1-count-to-120; m1-measure-length-units; m1-ten-more-less`

Edit: data/plans/math-grade-1/days.csv:120 [day=119, codes] | `1.NBT.A.1; 1.MD.A.2` | `1.NBT.A.1; 1.MD.A.2; 1.NBT.C.5`

Edit: data/plans/math-grade-1/days.csv:121 [day=120, skills] | `m1-count-to-120; m1-measure-length-units` | `m1-count-to-120; m1-measure-length-units; m1-ten-more-less`

Edit: data/plans/math-grade-1/days.csv:121 [day=120, codes] | `1.NBT.A.1; 1.MD.A.2; 1.NBT.C.4` | `1.NBT.A.1; 1.MD.A.2; 1.NBT.C.4; 1.NBT.C.5`

Edit: data/plans/math-grade-1/days.csv:127 [day=126, skills] | `m1-count-to-120; m1-measure-length-units; m1-order-compare-length` | `m1-count-to-120; m1-measure-length-units; m1-order-compare-length; m1-ten-more-less`

Edit: data/plans/math-grade-1/days.csv:127 [day=126, codes] | `1.NBT.A.1; 1.MD.A.2; 1.MD.A.1` | `1.NBT.A.1; 1.MD.A.2; 1.MD.A.1; 1.NBT.C.5`

Edit: data/plans/math-grade-1/days.csv:128 [day=127, skills] | `m1-all-problem-types; m1-measure-length-units; m1-count-to-120` | `m1-all-problem-types; m1-measure-length-units; m1-count-to-120; m1-ten-more-less`

Edit: data/plans/math-grade-1/days.csv:128 [day=127, codes] | `1.OA.A.1; 1.MD.A.2; 1.NBT.A.1` | `1.OA.A.1; 1.MD.A.2; 1.NBT.A.1; 1.NBT.C.5`

Edit: data/plans/math-grade-1/days.csv:129 [day=128, skills] | `m1-order-compare-length; m1-measure-length-units; m1-count-to-120; m1-all-problem-types` | `m1-order-compare-length; m1-measure-length-units; m1-count-to-120; m1-all-problem-types; m1-ten-more-less`

Edit: data/plans/math-grade-1/days.csv:129 [day=128, codes] | `1.MD.A.1; 1.MD.A.2; 1.NBT.A.1; 1.OA.A.1` | `1.MD.A.1; 1.MD.A.2; 1.NBT.A.1; 1.OA.A.1; 1.NBT.C.5`

Edit: data/plans/math-grade-1/days.csv:129 [day=128, note] | `1.NBT.A.1 counting/reading/writing/collection;` | `1.NBT.A.1 counting/reading/writing/collection; 1.NBT.C.5 ten more across 100, from the retained number record;`

Edit: docs/courses/math-grade-1/u06-3.md:32 | `**N retained work, 1.NBT.A.1.**` | `**N retained work.** Count, read, write and match collections under 1.NBT.A.1. Record the mental ten-more answer and brief reason under 1.NBT.C.5.`

Edit: docs/courses/math-grade-1/u06-3.md:44 | `Key: 106. Wrong: 97 after adding one one for the ten (K).` | `After the answer, ask how the child knows. Key: 106. Adding one ten to nine tens gives ten tens, and the six ones stay. Wrong: 97 after adding one one for the ten (K).`

Edit: docs/courses/math-grade-1/u06-5.md:11 | `Complete N on 126 and 127.` | `Complete N on 126 and 127. For its separate 1.NBT.C.5 item, ask how the child knows after hearing the answer. Record the reason once under unit 4’s ten-more part.`

Edit: courses/math-grade-1/u06-5/number-observation.md:19 | `What is ten more than 96?` | `What is ten more than 96? After the answer, ask how the child knows. Record the reason here.`

Edit: courses/math-grade-1/u06-5/key-an.md:46 | `106. Record the spoken result. No ten-strip is in view.` | `106. Adding one ten to nine tens gives ten tens, and the six ones stay. After the answer, ask how the child knows. Record the reason once. Keep the ten-strip out of view.`

Edit: data/plans/math-grade-1/ledger.csv:789 [where=u06-3, entry=N isolated numerals and one more ten, note] | `Ten more than 96 is 106.` | `For 1.NBT.C.5, record 106 and the child’s reason once.`

Edit: data/plans/math-grade-1/source-map.csv:129 [source=ours, unit=6, days=128, standards] | `1.MD.A.1; 1.MD.A.2; 1.NBT.A.1; 1.OA.A.1` | `1.MD.A.1; 1.MD.A.2; 1.NBT.A.1; 1.OA.A.1; 1.NBT.C.5`

Edit: data/plans/math-grade-1/source-map.csv:218 [source=ours, unit=6.5, days=128, standards] | `1.MD.A.1; 1.MD.A.2; 1.NBT.A.1; 1.OA.A.1` | `1.MD.A.1; 1.MD.A.2; 1.NBT.A.1; 1.OA.A.1; 1.NBT.C.5`

Ripple: data/progressions/parts/math-k2.csv:37 (band draft); docs/courses/math-grade-1/frame.md:135; docs/courses/math-grade-1/scope-and-sequence.md:113,127,133,161; docs/courses/math-grade-1/s04.md:27,52 (existing partial-range handoff); docs/courses/math-grade-1/s06.md:18,54,84,171,172,178,179,180 (refresh the generated day lists from days.csv); data/plans/math-grade-1/days.csv:94,120,121,127,128,129; data/plans/math-grade-1/items.csv:441,473,475; docs/courses/math-grade-1/u06-3.md:32,44,45; docs/courses/math-grade-1/u06-5.md:11,103,104,168,169; courses/math-grade-1/u06-5/number-observation.md:10,19; courses/math-grade-1/u06-5/key-an.md:44,46; data/plans/math-grade-1/ledger.csv:789; data/plans/math-grade-1/source-map.csv:129,218. The stem already reads “What is ten more than 96?” at data/plans/math-grade-1/items.csv:441. Dated records: docs/reviews/units-read-math-grade-1-2026-11-24.md:17,37 and docs/reviews/math-grade-1/section-refine-math-grade-1-u06-2026-11-27.md:30,56.

Options: Keep the current oral turn and ask for a short reason, or keep the oral turn for counting and collect each child’s independent mental-ten explanation separately in unit 6.

Recommend: Keep the existing oral turn, accept a short reason such as “one more ten, same six ones,” and leave the reasoning part open if it was not heard.

### 4. data/progressions/math.csv:43 m1-measure-length-units | align | content

Why: Six 2-inch units span 12 inches, while two 5-inch units span 10 inches. Unit 6 already uses one fixed rectangle for both measurements (docs/courses/math-grade-1/s06.md:194).

Edit: data/progressions/math.csv:43 [skill_id=m1-measure-length-units, notes] | `which can slow the idea down; a row of more units is not longer if the units are smaller` | `which can slow the idea down. When two rows span the same object exactly, the row of shorter units has more units. For different objects, counts alone tell which is longer only when the unit size is the same`

Edit: docs/courses/math-grade-1/frame.md:127 | `more units are not longer if the units are smaller; counting to 120` | `when two rows span the same object exactly, the row of shorter units has more units. For different objects, counts alone tell which is longer only when the unit size is the same. Counting to 120`

Ripple: docs/courses/math-grade-1/frame.md:127, data/progressions/parts/math-k2.csv:43 (band draft).

### 5. docs/courses/math-grade-1/s06.md:121 m1-count-to-120, m1-two-digit-place-value | owner | ladder

Why: The day 118 repair makes a child map 103 to three places, an explicit learner task that grade 2 owns (data/progressions/math.csv:54). Grade 1 already owns counting, reading and writing through 120 and interpreting two-digit place value through 99 (data/progressions/math.csv:33,35, docs/courses/math-grade-1/s08.md:21).

Edit: docs/courses/math-grade-1/s06.md:121 | `Match ten tens and three ones to the three numeral places.` | `Count ten groups of ten, then count on 101, 102, 103. Match the collection to 103 and write that numeral.`

Edit: data/plans/math-grade-1/errors.csv:46 [stretch=6, letter=F, shows] | `Match ten tens and three ones to the three numeral places.` | `Count ten groups of ten, then count on 101, 102, 103. Match the collection to 103 and write that numeral.`

Edit: data/plans/math-grade-1/errors.csv:46 [stretch=6, letter=F, if_many] | `Match the grouped stock and singles to their places in the numeral.` | `Count ten groups of ten, count on by ones and match the total to its written numeral.`

Edit: courses/math-grade-1/u06-3/opener.md:14 | `Build the groups and write the matching numeral in its places.` | `Count ten groups of ten, count on by ones and write the numeral for the whole collection.`

Edit: docs/courses/math-grade-1/u06-3.md:60 | `Show the hundred, zero additional tens and five ones as 105.` | `Count ten groups of ten, count on five more to 105 and write 105.`

Edit: docs/courses/math-grade-1/u06-3.md:106 | `then connect each place to the grouped stock.` | `then match the whole collection to 104 and write that numeral.`

Edit: docs/courses/math-grade-1/u06-5.md:54 | `Mark the hundred, zero additional tens and seven ones.` | `Mark ten groups of ten, count on seven more to 107 and write 107.`

Edit: docs/courses/math-grade-1/frame.md:129 | `; counting large collections, all the ways to make a number, number riddles to 120 (review of units 4 and 6)` | `. Count, read and write through 120. Use two-digit numbers through 99 for tens-and-ones riddles (review of units 4 and 6)`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:153 | `It remains within 120 and supplies a reasoned clue rather than harder arithmetic.` | `Count, read and write through 120. Use two-digit numbers through 99 for tens-and-ones riddles. Ask the child to explain the clue.`

Ripple: data/plans/math-grade-1/errors.csv:46 (shows and if_many), docs/courses/math-grade-1/u06-3.md:60,106, docs/courses/math-grade-1/u06-5.md:54, courses/math-grade-1/u06-3/opener.md:14, docs/courses/math-grade-1/frame.md:129, docs/courses/math-grade-1/scope-and-sequence.md:153. Related wording: docs/courses/math-grade-1/u06-3.md:11 (teacher explanation), data/plans/math-grade-1/ledger.csv:779,800,1070 (model name), docs/courses/math-grade-1/frame.md:125 (candidate three-digit extension dropped at docs/courses/math-grade-1/scope-and-sequence.md:115). Dated record: docs/reviews/math-grade-1/section-crefine-math-grade-1-u08-2026-11-27.md:21.

Options: Use counting and numeral matching for the repair, or keep a teacher-led three-place demonstration as an explicit grade 1 extension while reserving independent three-digit place value for grade 2.

Recommend: Use counting and numeral matching and keep tens-and-ones riddles through 99, as the current unit 8 plan requires.

### 6. data/progressions/math.csv:42 m1-order-compare-length | align | downstream

Why: Unit 6 already replaces body measurements and shoe removal with classroom objects (docs/courses/math-grade-1/s06.md:151,230). The day 112 safety cell explicitly says “No body measurement” (data/plans/math-grade-1/days.csv:113).

Edit: data/progressions/math.csv:42 [skill_id=m1-order-compare-length, notes] | `with a third object (a string as long as a forearm), with transitive reasoning: if A is longer than B and B than C, A is longer than C` | `with a third object. Mark a paper strip to match the length of a book, then carry that same mark to a second book and align the starting ends. Use transitive reasoning: if A is longer than B and B than C, A is longer than C`

Edit: docs/courses/math-grade-1/frame.md:127 | `Measuring shoes (6.11): offer classroom objects to any child who prefers not to take a shoe off. No measuring of children's bodies against each other` | `Measure classroom objects. Shoes stay on.`

Ripple: data/progressions/parts/math-k2.csv:42 (band draft), docs/courses/math-grade-1/frame.md:127. Archived quotation: docs/reviews/frame-computer-science-grade-1-codex-2026-11-25.md.log:5860.

### 7. data/progressions/math.csv:39 m1-add-within-100 | align | content

Why: Adding a whole number of tens adds zero ones, so ten ones cannot need exchanging in that case. The five current unit 5 items already cover both cases for the other addend types (docs/courses/math-grade-1/s05.md:53 to 57).

Edit: data/progressions/math.csv:39 [skill_id=m1-add-within-100, notes] | `Owns 1.NBT.C.4: add within 100, including a two-digit and a one-digit number and a two-digit number and a multiple of 10, when a new ten must be composed (46 + 7, then two-digit pairs such as 46 + 37) with blocks, drawings, properties and the relation to subtraction; relate the strategy to a written method and explain it.` | `Owns 1.NBT.C.4: Add within 100. Adding a multiple of ten leaves the ones unchanged (43 + 20). For two-digit plus one-digit and two-digit plus two-digit, show cases with and without composing ten ones into a new ten (43 + 5, 46 + 7, 23 + 34, 46 + 37). Use blocks or drawings, relate the strategy to a written method and explain why it works. Strategies can use place value, properties or the relationship to subtraction.`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:121 | `two-digit plus one-digit, two-digit plus tens, and two-digit pairs, with and without a new ten, like units, models, written methods and reasoning.` | `adding whole tens leaves the ones unchanged. For two-digit plus one-digit and two-digit pairs, show cases with and without composing a new ten. Connect like units and models to written methods and reasoning.`

Edit: data/plans/math-grade-1/days.csv:111 [day=110, note] | `two-digit plus one-digit, plus multiples of 10, and two-digit pairs; with/without a new ten; models tied to explained written strategies, combining like units.` | `adding whole tens leaves the ones unchanged. For two-digit plus one-digit and two-digit pairs, show cases with and without a new ten. Tie models to explained written strategies for combining like units.`

Edit: data/plans/math-grade-1/days.csv:148 [day=147, note] | `all addition forms with/without a new ten tied to explained writing` | `adding whole tens with unchanged ones and adding a one-digit number or a two-digit partner with or without composing a new ten, tied to explained writing`

Ripple: data/progressions/parts/math-k2.csv:39 (band draft), docs/courses/math-grade-1/scope-and-sequence.md:121, data/plans/math-grade-1/days.csv:111,148, docs/courses/math-grade-1/s05.md:145 (refresh the generated day list from day 110, note).

### 8. data/progressions/math.csv:32 m1-unknown-in-equation | align | content

Why: In 5 = ? - 3 the whole is 8. It stands immediately before the minus sign, a position unit 2 already tests in 6 = __ - 3 (docs/courses/math-grade-1/s02.md:53).

Edit: data/progressions/math.csv:32 [skill_id=m1-unknown-in-equation, notes] | `(alone on one side of an addition equation, first in a subtraction equation)` | `(alone on one side in a three-number addition equation, and immediately before the minus sign in a three-number subtraction equation, whichever side of the equal sign contains the subtraction)`

Ripple: data/progressions/parts/math-k2.csv:32 (band draft).

### 9. data/progressions/math.csv:40 m1-subtract-tens | align | content

Why: The whole-tens restriction belongs to 1.NBT.C.6. The same unit already asks for ten less than 48, 83 and 66 under 1.NBT.C.5 (docs/courses/math-grade-1/s04.md:52, data/standards/ccss-math-standards.txt:54,55).

Edit: data/progressions/math.csv:40 [skill_id=m1-subtract-tens, notes] | `Limit: only multiples of 10; other two-digit subtraction is deferred to grade 2 so that subtracting with and without decomposing come close together and students avoid "subtract the smaller digit from the larger"` | `For 1.NBT.C.6, both operands are multiples of ten from 10 to 90 and the difference is zero or positive. Grade 1 also subtracts within 20 and mentally finds ten less than any two-digit number under separate standards. General two-digit subtraction comes in grade 2 so that subtracting with and without decomposing come close together and students avoid "subtract the smaller digit from the larger"`

Edit: docs/courses/math-grade-1/frame.md:125 | `Subtracting only multiples of 10 is the grade's limit: other two-digit subtraction waits for grade 2` | `For 1.NBT.C.6, both operands are multiples of ten from 10 to 90 and the difference is zero or positive. Grade 1 also subtracts within 20 and mentally finds ten less than any two-digit number under separate standards. General two-digit subtraction comes in grade 2.`

Edit: docs/courses/math-grade-1/s04.md:21 | `Subtraction removes whole tens from whole tens, including zero differences. No other two-digit subtraction, three-digit extension, number line or standard algorithm.` | `For 1.NBT.C.6, both operands are multiples of ten from 10 to 90 and the difference is zero or positive. Grade 1 also subtracts within 20 and mentally finds ten less than any two-digit number under separate standards. General two-digit subtraction comes in grade 2. This unit uses no three-digit extension, number line or standard algorithm.`

Edit: docs/courses/math-grade-1/scope-and-sequence.md:111 | `Subtraction remains multiples of ten from multiples of ten, including zero differences, with an explanation tied to a written method.` | `For 1.NBT.C.6, subtract multiples of ten from 10 to 90 from multiples of ten in the same range. Explain positive and zero differences with a written method. Grade 1 also subtracts within 20 and mentally finds ten less than any two-digit number. General two-digit subtraction comes in grade 2.`

Ripple: data/progressions/parts/math-k2.csv:40 (band draft), docs/courses/math-grade-1/frame.md:125, docs/courses/math-grade-1/s04.md:21, docs/courses/math-grade-1/scope-and-sequence.md:111. Dated records: docs/reviews/frame-math-grade-1-2026-11-14.md:90, docs/reviews/sequence-math-grade-2-codex-2026-11-15.md:50.

### 10. data/progressions/math.csv:28 m1-compare-problems | align | content

Why: “Julie has 3 more apples than Lucy” tells the difference before the child can find it. Unit 2 already supplies both group sizes and asks how many more or fewer, leaving other comparison types for unit 6 (docs/courses/math-grade-1/s02.md:21,54).

Edit: data/progressions/math.csv:28 [skill_id=m1-compare-problems, notes] | `Compare problems within 20 ("Julie has 3 more apples than Lucy"): the difference is not present in the situation and must be built in a drawing, by matching and finding the extra. The language is the hard part: students hear who has more but not how many more, and some read "less" as "more"; say the two parts as two sentences first (Progressions, PDF 27 (printed 21)). Matching drawings with labelled rows.` | `Compare problems within 20. Julie has 8 paper apples. Lucy has 5. How many more does Julie have? Match the two rows. The 3 unmatched apples show the difference. Ask how many fewer Lucy has using the same drawing. Problems that give the difference and ask for either group return in m1-all-problem-types. Use labeled rows and say the two quantities as separate sentences first (Progressions, PDF 27 (printed 21)).`

Ripple: data/progressions/parts/math-k2.csv:28 (band draft).

### 11. data/progressions/math.csv:25 m1-properties-strategies | align | standards

Why: 1.OA.B.3 requires using properties to add and subtract (data/standards/ccss-math-standards.txt:41), and unit 3 already connects regrouped addition to a subtraction result (docs/courses/math-grade-1/s03.md:64,81). The replacement starts with the unknown addend so the example works without supplying the difference in advance.

Edit: data/progressions/math.csv:25 [skill_id=m1-properties-strategies, notes] | `(2 + 6 + 4 = 2 + 10) as strategies.` | `(2 + 6 + 4 = 2 + 10) as strategies. To find 13 - 8, ask what makes 13 with 8. Add 2 to reach 10, then 3 to reach 13. Regroup: (8 + 2) + 3 = 8 + (2 + 3). The missing addend is 5, so 13 - 8 = 5.`

Ripple: data/progressions/parts/math-k2.csv:25 (band draft).

Owner list:

- Finding 3. For ten more than 96, should the teacher hear the reason in the existing number check or collect it separately? Use the existing turn and record the reason once.
- Finding 5. When a child writes 1003 for 103, should grade 1 count and write the number or introduce the three digit places? Use counting and writing, and keep tens-and-ones riddles within 99.
