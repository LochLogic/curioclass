STATUS: FAIL
Line: days math-grade-6 151-154

## Reader: clock (its own verdict: fail)

I read all four days in order, the section plan and its five pieces, the unit plan, the relevant course rules, and the supporting materials, item and handback records. I walked the full and shorter schedules for one teacher and 30 students, including repairs and starred retries. The printed minutes add up, but some students run out of assigned work during scans and independent practice. Two marking estimates also fall short. These days need a fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d152.md:46, d154.md:41,47 | FIRM | one-adult | Two consecutive scans take 30 × 3 × 2 = 180 seconds. On 152, a student who verifies the five-term sum in 35 seconds and counts inward in 10 has 135 seconds without another task. On 154 Teach, checking the two three-card halves for 15 seconds each and subtracting in 10 leaves 140 seconds. Together has the same problem for a student who checks the five shifts in 40 seconds and the width in 10, leaving 130 seconds. Both schedules retain these scans. | Keep both scans. On 152 have students record the changed total by addition and by adjusting the old total, then verify the mean by multiplication and mark the matched outer pairs. On 154 Teach have them redraw both ordered rows, bracket both inner and full spans and compare the changes. In Together have them make a two-column record of the five old and new positions, check each difference and verify the box width. Put these directions on the student pages, with scrap for working. |
| d152.md:54,134-136 | FIRM | timing | A ready student has 900 seconds before the minute-15 check. Even allowing 120 seconds to restore the dots, 120 to plot the change, 150 to check the total both ways and finish the row, 120 to shift the five dots and 120 to verify both centers gives 630 seconds. The remaining 270 seconds have no assigned work. P152-8 is a single fixed shift. The five-minute repair runs in parallel and does not occupy ready students. | After P152-8, direct finishers to repeat the shift by two on successive rows of scrap, recording and independently checking both centers each time until minute 15. Give the check rule that both centers increase by two on every shift. Keep the existing synthesis and earlier-unit item. |
| d153.md:52,132-136 | FIRM | timing | The ready route gives 3 + 7 = 10 minutes for P153-8 and P153-9, leaving 300 seconds before the check. P153-7 asks for one fixed shift. A student taking 60 seconds to shift six values, 60 to redraw the halves and 60 to mark and check the bracket finishes with 120 seconds unassigned, even after using all ten main-task minutes. | Have finishers repeat the four-step shift on fresh rows of scrap until the signal. Require both corrected halves, both quartile labels and a width check each time. Check that the bracket moves four steps and retains its width. |
| d152.md:95 | FIRM | timing | The page requires both center justifications and the explanation of the difference in Set 2. When written separately, those are three written judgments at 5 seconds each, exceeding the stipulated 14 seconds. With the specified 6 seconds to cue, sort and file, 30 × (15 + 6) = 630 seconds, or 10 minutes 30 seconds. | Allow 15 seconds for reading and 7 for handling and feedback. Set `mark_min` to 11 and use the same estimate in the section plan and opener. |
| d154.md:96-98 | FIRM | timing | The caption requires two distinct written sentences. Reading them takes at least 2 × 5 = 10 seconds, while line 98 allows 6. Even retaining the page's 18 seconds for the plot and 6 for turning, cueing, sorting and filing gives 30 × (18 + 10 + 6) = 1,020 seconds, or 17 minutes for slips. The separate 15-minute folder read brings the minimum to 32 minutes. Two written corrections make the six handling seconds particularly tight. | Budget 18 seconds for the plot, 10 for the caption and 8 for turning, cueing and filing. Allow 18 minutes for slips and 15 for folder pages, 33 minutes total. Update `mark_min`, `mark_why`, Tomorrow, the opener and section plan together. |
| d152.md:34 | SOFT | timing | The first 30 seconds include opening the folder, reading the mixture, tripling two quantities, writing both, seeing the answer, verifying both quantities and raising a check mark. The full opening already uses 30 + 90 + 75 + 90 + 15 = 300 seconds. A fluent student can do it, but there is little allowance for handling the folder or correcting a quantity. | Use 45 seconds for the first attempt and verification, then 60 seconds for the division attempt. Retain both 90-second scans and the 15-second correction. |
| d154.md:29 | SOFT | timing | Three setup minutes give 180 ÷ 30 = 6 seconds per desk for the folder, practice, concealed slip, sorted cards and Band folder page. This is possible if the saved materials are already assembled in desk order. Replacing missing records or sorting loose cards during distribution would consume that margin. | Have students file the original six cards in order on day 153. During the copying run on 154, check for missing Band folder pages and prepare replacements before distributing the folders. |
| d154.md:67 | SOFT | timing | The four independent minutes must cover the five landmarks, a labeled plot, turning the slip and two sentences. A feasible division is 35 seconds to read and identify the task, 35 to find the landmarks, 75 to plot and 95 to turn and write. That uses all 240 seconds before collection. | Put the direction to use the squared reverse first on the slip itself. Have students write their names during the opening transition and keep the stated unfinished-slip provision. |

**Counts: 5 FIRM, 3 SOFT.** Repeated scan finding counted once, on its first day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 0 |
| 152 | 3 | 1 |
| 153 | 1 | 0 |
| 154 | 1 | 2 |

**Data fixes for the lead:** No changes to `days.csv`, `materials.csv` or `handbacks.csv`. In `items.csv`, extend the stems and corresponding answers and steps of `s08-P152-8` and `s08-P153-7` with the repeat-and-check directions above. Retain their existing first cases and increase their versions.

**For the layer above:** In `docs/courses/math-grade-6/u08-4.md:61,90-92,131-132`, allow 11 marking minutes on day 152 and 33 on day 154, including separate batches of 18 and 15 minutes on day 154. Update `courses/math-grade-6/u08-4/opener.md:18` to match. The marking arithmetic above exceeds the existing budgets. The instructional block lengths can stay unchanged.

**Checked / not checked:**

- Walked all four 50-minute and 45-minute paths. The shorter routes remove Partners and retain the handbacks, repairs, individual work and exit collection. No once-a-week route or compressed-calendar fold applies to these four days.
- Checked small-group and whole-class repair branches, simultaneous independent work, saved retries, preparation, collection, unfinished slips and after-class marking. Checked the home routes of 35, 35, 36 and 39 minutes and the five-minute extensions.
- Verified the listed practice pieces, saved paper materials, generated exit item rows, Band folder page and Statistics record against their source files and relevant CSV rows. No unsafe action found.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-6`. The mechanical reports and lesson checks were left to the other readers as assigned. Question validity and cross-page promises were outside this reader's remit.
- Timing estimates are desk simulations, untested with students. No outside source or memory-derived factual claim was needed for this timing read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all four days, the section plan and its five pieces, the unit plan, the relevant course rules and data rows, and the earlier materials students retain. I solved all 57 practice items and four exits, including the home routes and optional questions. The four exit calculations and the supplied drawings are mathematically correct. Five FIRM findings remain concerning repeated questions and keys that require more than the question asks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:1676` (`s08-X151`), `d151.md:93` | FIRM | key | The question asks for the median and what it represents. “7.5 centimeters, with two strips shorter and two longer” answers both. The required look-for additionally specifies that it is halfway between 6 and 9. A student need not name those two values to explain the middle correctly. This breaks `lessons.txt:82`, rule 57. | Require 7.5 centimeters and a correct interpretation of its position. Put naming 6 and 9 and explaining their midpoint under optional evidence. Keep the existing worked answer. |
| `d151.md:132-138`, `numbers.md:17`, `items.csv:1940` (`s08-P151-15`) | SOFT | content | “First keep the surviving pair” can refer to the explicitly labeled surviving pair 17 and 20 on the reverse. The intended pair is 15 and 17 from the six-card sort. The two interpretations produce different midpoints. | Begin “Make shuffled six-card rows. First keep the two middle cards you found in the last row of Number panels.” Retain the remaining directions. |
| `items.csv:1887` (`s08-P152-12`), `d152.md:60-62` | FIRM | key | The prompt asks students to challenge a claim. The required look-for demands both numerical centers. “The 8 pulls the mean below every reading in the cluster, while the median lies inside the cluster” is a valid counterargument without stating 18 and 20. Rule 57 forbids requiring those unasked calculations. | Change the stem to “From the original row move 18 to 8. Find both centers. Use their values to challenge the claim that the mean must still describe the cluster best.” Keep the numerical key. |
| `d153.md:34,116`, `items.csv:1889` (`s08-P153-1`) | FIRM | content | The opening repeats `s08-P145-11` at `items.csv:1772`. Finding a quarter of 92 and sharing 92 equally over four tags both require exactly 92 ÷ 4 = 23. Day 145 explicitly checks that answer and keeps practice in folders (`d145.md:56,60`). Day 153 opens those folders. This breaks `lessons.txt:61`, rule 61, for warm-up numbers already solved. | Use 108 marks across four tags, giving 27 per tag. Change the opening correction, item, wrong answer and section-plan practice line together. |
| `d153.md:38-44,79`, `items.csv:1893` (`s08-P153-5`) | SOFT | content | Inserting 16 leaves precisely the two halves students just marked. The home direction immediately tells the parent to lift the inserted card out. The new odd-count case is legitimate, but that direction removes the decision the question is intended to elicit. | Cover the previous split. Ask the child to place the new card and show both halves before demonstrating which card to lift. Ask why the middle observation is excluded. |
| `d154.md:39`, `items.csv:1904` (`s08-P154-3`) | FIRM | content | The independent retrieval and repair asks for the exact bracket and width already supplied on day 153 at lines 38-40, using the same six cards. Day 153 files that practice at line 58. The requested answer, 13 to 19 with width 6, is available in the prior work. Rule 61 applies to repairs too. The subsequent movement of the minimum does not change either keyed endpoint or the width. | Retain the original cards as the guided reference. For the individual repair, temporarily replace 13 with 12 and ask for the bracket and width. Expect 12 to 19 and 7 centimeters. Restore 13 before the existing minimum change and subsequent box model. |
| `items.csv:1911` (`s08-P154-10`), `d154.md:57,143` | FIRM | key | “Which display lets you recover each band length? Point to evidence” permits a correct explanation using one stack or another distinguishing observation. The required look-for names both repeated values and their counts. A student who points to the two dots at 16 and explains that each dot represents a band has supplied the requested evidence. Rule 57 does not permit requiring a second example without asking for it. | Require the dot plot, an explanation that individual observations remain visible, and one accurate example. Keep both stacks in the model answer as illustrations. |

**Counts: 5 FIRM, 2 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 1 | 1 |
| 152 | 1 | 0 |
| 153 | 1 | 1 |
| 154 | 2 | 0 |

**Data fixes for the lead**

All item IDs remain unchanged. Increase the affected item and day versions.

- `items.csv`, `s08-X151`, `steps` — “Needed for has it: 7.5 centimeters and a correct interpretation that two lengths lie on either side. Accept equivalent interpretations and methods. Count a carried error once. Use the student's own values for later work. | Extra, never required: The median is halfway between 6 and 9.”
- `items.csv`, `s08-P152-12`, `stem` — Use the replacement question in the findings table.
- `items.csv`, `s08-P153-1` — Replace 92 with 108 in `stem`, set `compute` to `108/4`, `value` to `27`, and use “27 marks per tag” in `answer`, `steps` and the meeting sample. Change the nonmeeting sample to “104 marks.”
- `wrongs.csv`, `s08-P153-1`, `shown` — “104 marks.” Keep the existing explanation about subtracting four.
- `items.csv`, `s08-P154-3` — Change `stem` to “On the six original cards, replace 13 with 12. Bracket the middle half and find its width.” Set `answer` to “12 to 19 centimeters, width 7 centimeters.” Set `compute` to `19-12` and `value` to `7`. Update `steps` and the meeting sample accordingly. The existing full-range wrong answer remains correct as a distractor.
- `items.csv`, `s08-P154-4`, `stem` — Begin “Restore 13. Move the smallest reading down one.” Retain the remaining question and key.
- `items.csv`, `s08-P154-10`, `steps` — “Needed for has it: The dot plot preserves each observation. Point to one accurate example showing individual readings or their frequency. Accept equivalent correct evidence. | Extra, never required: Both 16 and 19 centimeters occur twice.”
- The optional clarification to `s08-P151-15` affects only its stem.

**For the layer above**

- `u08-4.md:156` specifies the repeated 92 ÷ 4 opening. Change it to 108 marks across four tags, giving 27 each. The earlier calculation is documented in `u08-2.md:103` and `items.csv:1772`.
- `u08-4.md:138` specifies the same six-card retrieval and the unchanged-width repair. Preserve the guided reference and the minimum change, adding the temporary 13-to-12 substitution for the independent attempt. The day 153 worked answer is documented at `u08-4.md:117`.
- No change to the unit goals or exit mathematics is needed.

**Checked / not checked**

- Checked every practice, repair, extension, partner, exit and home question against the available student information, earlier teaching, keys and retained materials. Checked both sides of the practice sheets and read the SVG drawing code.
- Verified the four exits independently. Day 151 gives 7.5 centimeters. Day 152 gives means 5.2 and 5 and medians 5 and 2. Day 153 gives median 6, quartiles 3 and 10, and IQR 7. Day 154 gives five-number summary 1, 3, 5, 7, 9, mean 5, MAD 2 and IQR 4, all in centimeters.
- Verified the measurement and distribution teaching against `source-map.csv:137-141` and the linked base lessons on [median](https://im.kendallhunt.com/MS/teachers/1/8/13/preparation.html), [comparing mean and median](https://im.kendallhunt.com/MS/teachers/1/8/14/preparation.html), [quartiles and IQR](https://im.kendallhunt.com/MS/teachers/1/8/15/preparation.html), [box plots](https://im.kendallhunt.com/MS/teachers/1/8/16/preparation.html) and [using box plots](https://im.kendallhunt.com/MS/teachers/1/8/17/preparation.html). The practice measurements are invented. The error predictions are marked as coming from memory in the course records. No finding relies on an unverified outside fact.
- No unsafe question or disclosure requirement found.
- Mechanical gates, timing, engine compliance and handoffs were outside this reader's narrowed assignment. Rendered print appearance was not checked.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read all four days, the section plan and its five pieces, the unit plan, the relevant course rules and CSV rows, and the neighboring pages that send or receive work. Two promises remain unfulfilled on day 154. The marked Band folder page has no explicit return on the receiving page, and the planned extension changes an existing observation while the actual extension adds one. The other named repairs, retries, exits and paper transfers have receiving slots.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d154.md:96-98`, `u08-5/d157.md:18,29,39,75`, `materials.csv:334` | FIRM | handoff | Day 154 promises both marked papers back in minute 1 of day 157 Groups. `opener.md:18`, `handbacks.csv:182` and `materials.csv:365` agree. Day 157 lists and returns only the slip alongside the two assessment records. Its home return also omits the Band page. The Band page's own `used_days` ends at 154. | Add the Band folder page to day 157 materials and preparation. In the existing first return minute, have students locate E154 and the marked Band page beneath it, with feedback visible, and read the slip cues. Name both formative papers in the home return. Keep both unscored and unrevised. Update the material row below. |
| `u08-4.md:163`, `d154.md:88,149`, `items.csv:1914` | FIRM | lost | The section promises an extension that changes one observation without changing the box. `s08-P154-13` adds a seventh observation at the median instead. No extension changes an existing observation and checks the resulting box. | Use the first minute of the five-minute extension to move the saved 20-centimeter band to 21. Trace the unchanged box from 16 to 19 and median 18.5, and the longer right whisker. Restore 20 and use the remaining four minutes for the existing median-insertion item. |
| `d151.md:93`, `d152.md:52`, `items.csv:1882` | SOFT | handoff | A student who finds the correct midpoint but misses its meaning receives the fold cue. The receiving task checks a crease and two distances, leaving the interpretation in terms of observations implicit. The student does have a repair slot. | During the existing minute-five check, have that student point to the two observations below and two above the median on E151. |

**Counts:** 2 FIRM, 1 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 0 | 0 |
| 153 | 0 | 0 |
| 154 | 2 | 0 |

**Data fixes for the lead:** In `data/plans/math-grade-6/materials.csv:334`, change `Band folder page` → `used_days` from `143 154` to `143 154 157`. Append “File beneath Statistics slip 154 with feedback visible. Return both privately in day 157 Groups.” Keep `scored` as `no`. The existing `handbacks.csv:182` allocation stands.

**For the layer above:** None. The existing section plan and handback allocation support both fixes.

**Checked / not checked:**

- Checked all 61 item references against their rows, the four exact exit stems, planned parts, goals, supports, earlier-unit practice, credits, paper counts, home versions and shorter paths.
- Traced incoming H, I and J work, the K, L, N and M repairs and second tries, and the O and P routes through day 157. Checked the day 143 Band record and the assessment-window hold.
- Both verbose day-shape reports returned no findings for these days or their section plan.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-6` reported zero failures. The scoped `lesson_course.py math-grade-6 151 154` rerun with print rendering disabled reported zero failures across the four days and five pieces.
- Printed page fit was not verified. Independent timing and question-quality judgments belong to the other readers. No outside sources were required for this handoff read. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:151": {"courses/math-grade-6/u08-4/d151.md": "b7315cbdc41e39a3"}, "day:math-grade-6:152": {"courses/math-grade-6/u08-4/d152.md": "2495bd70247ca594"}, "day:math-grade-6:153": {"courses/math-grade-6/u08-4/d153.md": "a67dce705517bfec"}, "day:math-grade-6:154": {"courses/math-grade-6/u08-4/d154.md": "0e4b1bf27b028298"}} -->
