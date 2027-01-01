STATUS: FAIL
Line: section math-grade-6 8.4

## Reader: clock (its own verdict: fail)

I read the section plan, all five pieces, the four day pages, the unit plan and the relevant course rules and data. Three timing faults stand. The first independent card task leaves students without enough work, and day 154 promises two substantial teacher reviews without sufficient time for either. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-4.md:61,79` and `courses/math-grade-6/u08-4/d151.md:50-54` | FIRM | one-adult | The ready students have one five-card sort during the repair, followed by ten minutes for one six-card sort. A student taking 60 seconds to copy six numbers, 60 to order them, 60 to copy the ordered row, 60 to trace two removals and 60 to check has used 300 of the 600 seconds for P151-10. That leaves five minutes without named work, even before counting an early finish on P151-9. The midpoint task has its own subsequent four minutes. This breaks lessons 25 and 59 on both paths. | Keep the five-minute repair and the final five minutes. Add continuing work on scrap through minute 15. Have students construct different shuffled six-card rows with the same surviving pair, then construct rows with a different surviving pair but the same midpoint. Require the removal trace and a check for each row. Print the continuation on the student page and provide its check. |
| `docs/courses/math-grade-6/u08-4.md:139,147` and `courses/math-grade-6/u08-4/d154.md:54` | FIRM | one-adult | Field 7 requires reading the completed folder entry for count, method, attribute, units, measures, pattern and a reason. The day supplies six minutes for writing and scanning summaries. Even allowing one glance each for the four measurement fields and two measures, plus five seconds each for pattern and reasoning, the read costs 30 × (6 × 3 + 2 × 5) = 840 seconds. The writing block supplies 360 seconds, and even the entire protected comparison supplies only 600. No subsequent folder-reading time is allocated. | Have the teacher spot-check the measurement fields during the comparison. Keep the completed Band folder pages available for a separate 15-minute read after class, at 30 seconds each including handling. Return them privately. Name this time in field 6, the opener and the day's marking instructions. |
| `docs/courses/math-grade-6/u08-4.md:36,61,131` and `courses/math-grade-6/u08-4/opener.md:18` | FIRM | timing | The uniform 20-second marking allowance fails on E154. Its five plotted positions alone take 5 × 3 = 15 seconds to inspect. Allowing just five seconds for the caption and the day's six seconds for cueing, sorting and filing gives 30 × 26 = 780 seconds, or 13 minutes, before checking scale and the two separate caption requirements. The plan allows ten minutes. | Give E154 30 seconds per slip, 15 minutes total. Include the scale, five positions, measurement description and defense, turning the slip, cueing and filing. With the separate folder read above, set day 154 `mark_min` to 30 and explain the two batches in the plan, opener and day page. |

**Counts:** 3 FIRM, 0 SOFT.

**Data fixes for the lead:** Add a practice row `s08-P151-15` in `items.csv` for the continuing construction task, with the two construction conditions, a valid example and a check by removing matched ends. Add its corresponding `wrongs.csv` row for changing the midpoint while attempting to preserve it. Retain the existing day lengths and repair allocations.

**For the layer above:** none. The unit's day 154 allocation can accommodate the instruction and comparison with the revised teacher-review arrangements.

**For the layers below:** The repeated short scans in the warm-ups and guided checks require the day-level fixes below. Carry the three section findings through to the affected day pages.

**Checked / not checked:**

- Read `u08-4.md`, `opener.md`, `numbers.md`, `ends.md`, `halves.md` and `outlines.md` in full.
- Checked the unit and course timing rules, relevant CSV rows, saved materials, repair branches and the physical work required for 30 students.
- Confirmed the course shape with `python -B -X utf8 scripts/dayshape.py shape --course math-grade-6`.
- Left the mechanical reports, question review and broader hand-off review to the other assigned readers. No outside source was needed for this clock-and-hands read.
- Timing judgments use the brief's rates and explicit task estimates. No classroom trial or prior-review evidence was used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all five pieces, the unit plan, the relevant course records and the question guidance. I solved the four exits and checked the practice cases against the material students hold. Three FIRM findings originate in the section. The center-choice exit loses its stated purpose, and two independent tasks reuse answers from guided work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-4.md:28`, `items.csv:1677` | FIRM | key | E152 drops “for a typical strip” from `s08.md:195`. The printed question permits any justified center choice, but the key requires the median for Set 2. A student could correctly choose the mean of 5 cm to describe the equal share of the total, explain why 17 pulls it above the median of 2 cm, and still miss the required choice. | Restore the purpose in both copies. Write “Choose and justify a center for a typical strip in each set. Explain why the mean and median differ in Set 2.” Retain the existing numerical answers and acceptance of either supported choice for Set 1. |
| `u08-4.md:118–119`, `halves.md:12–20` | FIRM | content | P153-5 already produces the exact repaired halves required by P153-8. Students have just excluded 16 and shown 11, 13, 15 and 17, 19, 21. The reverse also tells them that a single card was counted twice, supplying the answer to the count question. This breaks lessons 29, 38 and 46. | Keep the guided case. Give the independent repair its own seven readings, such as 10, 12, 14, 16, 18, 20, 22. Print the faulty split with 16 in both halves, without announcing the duplication. Ask how many more entries appear than the seven observations and request corrected halves. Before P153-9 explicitly return to the original six saved cards and add 9 and 23. |
| `u08-4.md:138–139`, `outlines.md:12–14` | FIRM | content | The teacher draws the complete box and whiskers for 11, 13, 16, 19, 21. The independent top outline uses precisely those five landmarks. Students can reproduce both whiskers from the model. The different shifted box in P154-6 does not change the independent case. This breaks lesson 46. | Keep the model. Give the independent outline landmarks 10, 12, 15, 18, 22. On the existing 10–22 axis draw the box from 12 to 18 and the median at 15, leaving both whiskers blank. Key endpoints 10 and 22 and lengths 2 and 4 cm. Keep the lower band plot unchanged. |
| `opener.md:10` | SOFT | content | “Removing matched ends preserves rank” is imprecise. The middle observation changes its numerical rank in the shortened list. For example, 19 moves from second to first when the ends of 16, 19, 23 are removed. The median is preserved. | Write “Removing one observation from each end of an ordered list preserves its middle value or middle pair.” |
| `u08-4.md:47`, `items.csv:1869,1882` | SOFT | content | A student who did the day 151 spread repair already worked with 16 and 24, a center of 20 and distances of four. P152-7 asks for those same marks by folding. The physical operation changes, but the saved results offer little independent evidence. | Use a span from 16 to 26 for the folding retry. Its midpoint is 21, five steps from either end. Update the repair example and its copies together. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead:

- `items.csv`, `s08-X152`, replace the final two sentences of `stem` with the wording above.
- `items.csv`, `s08-P153-8`, replace `stem` with “The split represents seven readings. How many extra entries are printed? Write the correct halves.” Set `answer`, `steps` and the meeting sample to one extra entry, with halves 10, 12, 14 and 18, 20, 22 cm. In `wrongs.csv`, retain “Two extra places” as the incorrect count and specify comparison with seven observations.
- `items.csv`, `s08-P154-7`, update `answer`, `steps` and the meeting sample to the new scale, endpoints and lengths. Set `compute` to `12-10|22-18` and `value` to `2|4`. Update its `wrongs.csv` example to “Extend the box to 22.”
- If adopting the folding improvement, change `errors.csv` unit 8 letter L `if_many` to use 16 and 26. Update `s08-P152-7` in `items.csv` to midpoint 21 and distances 5, with `compute` `(16+26)/2` and `value` `21`. Change its incorrect sum to 42 in both sample and `wrongs.csv`.
- Retain item IDs and raise versions on changed items.

For the layer above: none.

For the layers below: Carry the new repair and outline through the classroom and home directions on days 153 and 154. The separate day findings follow below.

Checked / not checked:

- Checked all four exit cases against `s08.md:194–197`, the assessment cases, item keys, error rows, material records and earlier practice.
- Read the SVG code for Number panels, Moving ends, Half brackets, Box outlines and the saved Band folder page. The existing band plot correctly places the median at 18.5 cm and gives the left whisker zero length.
- Checked `source-map.csv:137–141` against [Median](https://im.kendallhunt.com/MS/teachers/1/8/13/preparation.html), [Comparing Mean and Median](https://im.kendallhunt.com/MS/teachers/1/8/14/preparation.html), [Quartiles and Interquartile Range](https://im.kendallhunt.com/MS/teachers/1/8/15/preparation.html), [Box Plots](https://im.kendallhunt.com/MS/teachers/1/8/16/preparation.html) and [Using Box Plots](https://im.kendallhunt.com/MS/teachers/1/8/17/preparation.html). The measurement cases are invented practice records. The error predictions are marked as coming from memory in the repository.
- Ran the course shape query. Mechanical checks, timing and handoffs were outside this reader’s assignment. No rendered builds or earlier reports were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, its opener and four practice sheets, the unit plan, the relevant course rules and ledger rows, and the sending and receiving pages. The section preserves the four exit data sets, the saved number cards and the day 143 comparison. Three commitments need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-4.md:28` | FIRM | lost | `s08.md:195` asks students to choose a center **for a typical strip** in each set. The section's printed E152 and `items.csv:1677` omit that purpose. The key still favors the median in Set 2 because it describes the cluster. A student choosing the mean to describe an equal share is answering a different, defensible interpretation of the printed question. | Restore the purpose in E152 and its item row. Replace “Give one justified center choice per row” with “Choose and justify a center for a typical strip in each set.” Preserve the second-row explanation. |
| `u08-4.md:97-100,138` | FIRM | lost | `s08.md:22` says the choice between pairs starts on day 152. The section compares centers alone on 152 and first connects the choice of spread to the distribution on 154. The day 150 MAD retry serves a different purpose. | Start the comparison on 152 using the existing changed dot plot. Explain why the isolated reading also affects average distance and why a description of the middle group would be useful. Introduce the middle-half measure formally on 153 and complete the pair choice on 154. Carry that introduction into day 152. |
| `courses/math-grade-6/u08-4/opener.md:18` | FIRM | handoff | The opener tells the teacher to keep exits hidden until practice is collected. `u08-4.md:63` directs students to turn over their work. Days 151 and 152 at line 58, day 153 at line 56 and day 154 at line 60 explicitly keep all practice with students. There is no practice collection on either calendar path. | Replace “until collection of practice” with “until students have filed or covered all practice and closed their folders.” Keep the exit collection separate. |
| `u08-4.md:162` | SOFT | other | The extension says to change one observation without changing the box. The corresponding longer task, `items.csv:1914`, adds a seventh observation at the median. It investigates the same idea through a different change in the record. | Describe the extension as adding a reading at the median and testing all five landmarks, matching the existing task. |

Counts: 3 FIRM, 1 SOFT

**Data fixes for the lead:** In `data/plans/math-grade-6/items.csv`, row `s08-X152`, replace the center-choice sentence in `stem` as specified above and advance its version. Keep the existing goal in `days.csv:153`, “Choose mean or median for symmetric or skewed data and justify the effect of an outlier.” The controlling assessment line is `s08.md:195`, “Choose and justify a center for a typical strip in each set.”

**For the layer above:** none.

**For the layers below:** Correct the unresolved repair hand-offs, the independent-work directions, the missing home and alternative-room materials, the day 153 extension instruction and the omitted day 154 contrasts described in the days report. Carry the corrected day 152 introduction into the teacher page.

**Checked / not checked:**

- Read all five section pieces, including the printed data and plotted landmarks.
- Traced the unit's assessment assignments, practice records, error letters, supplies, credits and opening questions through the section and relevant CSV rows.
- Both verbose day-shape reports produced no finding naming this section or its days. The frame check reported zero failures.
- The full lesson check stopped because the read-only sandbox had no usable temporary directory. The scoped `lesson_course.py math-grade-6 151 154` check with print rendering disabled reported zero failures, including all five pieces.
- Printed page fit, independent blind solving and detailed one-adult timing were outside this read. No outside source was required for these cross-page findings. None rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.4": {"courses/math-grade-6/u08-4/ends.md": "0d636651657e8ed7", "courses/math-grade-6/u08-4/halves.md": "f7ff0d19b91261e6", "courses/math-grade-6/u08-4/numbers.md": "ee4419216755b6ce", "courses/math-grade-6/u08-4/opener.md": "d55ebd4fd17854a0", "courses/math-grade-6/u08-4/outlines.md": "e70c21723d3bce52", "docs/courses/math-grade-6/u08-4.md": "0b64b2e54f5d7aef"}} -->
