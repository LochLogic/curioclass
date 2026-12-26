STATUS: FAIL  
Line: days math-grade-5 119-121

I read days 119 through 121 in full, in order, against the section plan, its seven pieces, the unit plan, course rules, relevant data rows and adjoining handoffs. All three days run the explicit engine, and their exit questions have adequate teaching and fresh cases. One FIRM remains. Day 120 narrows the condition for giving the whole class the planned repair. The three days need that correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d120.md:55,89 | FIRM | handoff | `s09.md:81` and `u09-1.md:44` require the whole class to receive the repair when more than a third miss. Day 119:69 puts both nearly and not yet into the group. Day 120 instead requires more than a third specifically to have added denominators. With 30 students, eight adding denominators and four submitting incomplete partitions make 12 misses, exceeding ten, but only eight trigger the stated condition. The required whole-class branch is lost. | Replace the condition with “If more than a third of the class missed day 119's exit, include everyone. For added denominators (error A), align the equal wholes and count the fifteenths before joining.” Apply the same condition on the short path. Keep the existing ten minutes. |
| d119.md:77-85 and d120.md:75-83 | SOFT | other | Both home exits require the reverse side of a particular blank sheet. The generated home print instructions name the student page and ticket only (`scripts/lesson.py:2557-2560`). The classroom materials and paper alternatives exist, but the parent has to discover them separately. | Add to day 119's Swap line “For the exit, print Unit 9 Equal strips or trace two equal blank strips.” Add to day 120's Swap line “For the exit, print Unit 9 Drawing grid or rule two fresh blank grids.” Let each exit instruction accept that substitute. |
| d120.md:25,39,55 | SOFT | one-adult | The teacher prepares the jar rectangles on the board. Students later label regions independently while the teacher works with the repair group. The page never explicitly tells them to make their own copy of the jar drawing. | During the six area-model minutes, have everyone sketch the three rectangles in a notebook and follow the shading there. Leave the board model visible during the independent labeling. |
| d121.md:49-51 | SOFT | engine | P121-2 accepts any two positive common multiples, but the retry depends on detecting rejection of 54. A student showing 18 and 36 has given two correct answers and has revealed nothing about whether 54 works. The board check still meets I2. | After scanning the two counts, display 54 and have everyone mark whether it works, showing the two factors. Use the existing grouping retry for a rejection. Keep this within Together. |

**Counts: 1 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 119 | 0 | 1 |
| 120 | 1 | 1 |
| 121 | 0 | 1 |

The shared home-sheet finding is counted once on day 119.

**Data fixes for the lead:** none.

**For the layer above:** none.

**Checked / not checked:**

- **Mechanical checks.** Both verbose `dayshape.py` reports completed. Neither named these days or section 9.1. The filtered `lesson.py check` completed with exit 1 repository-wide and zero failures on all three days and seven pieces in scope. The focused lesson check also returned zero failures. `frame.py check math-grade-5` returned zero failures. Browser rendering was disabled for the read-only check, so printed page counts and slip fit were not verified.
- **Engine.** Each day follows Warm-up, Teach, Together, On your own, Partners, Exit ticket. Retrieval is visible through day 119:31-35, day 120:31-33 and day 121:31-35, together with the practice rows' paper-response instructions. All three Together parts use `Show: boards`, require checking every response and provide a corrective move. The solo tasks, selected repair groups and individual exits are substantive. The section's part headings, minutes and look-backs agree.
- **Full-day timing.** Each day totals 8 + 10 + 6 + 23 + 8 + 5 = 60 minutes. Warm-ups divide into 3 + 5, 5 + 3 and 5 + 3 respectively. Teaching divides into 6 + 4, 6 + 4 and 4 + 6. Together allows simultaneous responses and a scan before retry. Independent work divides into 10 + 11 + 2. Fifteen pairs work simultaneously, using 1 + 2 × 1 + 5 = 8 minutes, including comparison and stowing. Each exit allows 1 + 3 + 1 = 5 minutes. Sorting costs 30 × 20 seconds = 600 seconds, or ten minutes after class.
- **Short days.** Each totals 5 + 10 + 3 + 15 + 7 + 5 = 45 minutes. Together allows 60 seconds ÷ 30 = two seconds per board for the initial scan, with separate response and retry minutes. Solo work retains 10 + 5 minutes. Partners retain 1 + 2 × 1 + 4 minutes. Day 120 receives day 119's five-minute carryover. Day 121 retains multiplication. Day 122:31 receives day 121's denominator practice. Home totals are 33, 34 and 32 minutes. These are feasibility calculations, not classroom trials.
- **X119.** Day 119:39-43 teaches equal wholes, repartitioning and the joining equation. Lines 51-59 practice renaming and preserving length. Checked the hook, retrieval, practice, student and home pages, equal strips, family note and private key. The blank strips supply no partitions or answer. The new sum gives 3/12 + 2/12 = 5/12.
- **X120(a).** Day 120:37-41 teaches extending a region beyond one whole and writing the corresponding equivalent sum. Day 119:39-43 supplies the equivalence principle. Checked the jar model, practice rows, student and home pages, returned work and blank grids. No supplied answer to this sum. Six eighths plus five eighths gives 11/8.
- **X120(b).** Day 120:41,49-57 teaches reversing a jump, renaming the amount removed and subtracting matching parts. The diagram and expression are supported. Neither the backward-arrow practice nor the blank grid supplies this difference. Eleven twelfths minus two twelfths gives 9/12, equivalent to 3/4.
- **X121.** Day 121:39-41 teaches why both denominators divide their product. Lines 49-57 teach testing shared counts and comparing equivalent sums. Checked the supplied rewrites, multiplication warm-up, student and home pages and private key. None supplies the requested calculation. Both denominators divide 96, and 36/96 + 40/96 = 76/96 = 19/24. The item row permits equivalent results and requests the missing demonstration when another denominator alone is used.
- **Handoffs.** Checked day 118:102, `handbacks.csv:135,139-141`, the three Tomorrow sections, day 122:31,53 and day 124:31-33. The private returns, ten-minute repair slots, denominator comparison and tens-row revisit are present. The day 120 threshold is the exception recorded above.
- **Sources.** Verified the public first-edition [lesson 8](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-8/lesson.html), [lesson 9](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-9/lesson.html) and [lesson 10](https://im.kendallhunt.com/k5/teachers/grade-5/unit-6/lesson-10/lesson.html). Their instructional purposes and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) credits support the stated adaptations. Login-gated materials were not accessed. The error register identifies its anticipated errors as from memory. No finding depends on an outside fact recalled from memory.
- **Safety and access.** Checked paper materials, diagram content, private records, invented measurements, public-pass options and accommodations. No unsafe handling or required personal disclosure found. Visual quality and a separate blind key read were outside this read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-5:119": {"courses/math-grade-5/u09-1/d119.md": "f05c28dafe4abba5"}, "day:math-grade-5:120": {"courses/math-grade-5/u09-1/d120.md": "0e30ea4ec9c1f1f6"}, "day:math-grade-5:121": {"courses/math-grade-5/u09-1/d121.md": "d68f289a1e0b6640"}} -->
