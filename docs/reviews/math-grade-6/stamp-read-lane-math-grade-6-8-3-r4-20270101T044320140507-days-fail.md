STATUS: FAIL
Line: days math-grade-6 147-150

## Reader: clock (its own verdict: fail)

I read days 147 through 150 in full and in order, including the student pages, practice rows, paper exits, home alternatives, shorter and longer directions, and the materials and repairs each day uses. The 50-minute and 45-minute schedules both retain a further hard fault in the teacher's scanning time on days 148 and 150. I counted that repeated fault once. The section report already counts the shared Look back problem, day 149's reshow and day 150's marking budget.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d148.md:46; d150.md:46 | FIRM | one-adult | Day 148 requires two distance totals from each student in a one-minute scan. Day 150 explicitly allows two seconds per student for the mean and MAD. Each scan needs 30 × 2 × 3 = 180 seconds, against the prescribed 60. Even treating each pair as a single mark requires 30 × 3 = 90 seconds. Both shortened days retain this step. | On both days give 90 seconds to mark the plot and write the two answers. Scan one answer at a time in two 90-second passes while students trace and verify the corresponding spans. Use the final 30 seconds for the common correction or a brief private indication for up to ten students. Total 90 + 180 + 30 = 300 seconds. |
| d147.md:89; d148.md:87 | SOFT | timing | The optional five extra minutes name one short calculation on day 147 and one dot added at the balance point on day 148. Fast finishers can complete either well before 300 seconds. The normal Keep going work is available, but the extension does not explicitly send them back to it. | After checking the extension, direct students to repeat P147-14 or P148-14 with changed values until the next signal. |
| d149.md:17-18,28 | SOFT | timing | Three minutes of set-out gives 180 ÷ 30 = 6 seconds per desk for folders, slips, two folded strips and covering the front plot. There is little margin if the 60 strips still need folding or if covers must be positioned individually. | Prepare and fold the strips in batches during the copying run. Stack each pair inside the folder with a scrap cover already over the front plot. Use the three set-out minutes for placing the prepared bundles. |

Counts: 1 FIRM, 2 SOFT, counting repeated findings once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 147 | 0 | 1 |
| 148 | 1 | 1 |
| 149 | 0 | 1 |
| 150 | 1 | 0 |

The per-day counts show affected days. They exclude findings already counted in the section report.

Data fixes for the lead: none.

For the layer above: Apply the section report's Look back, day 149 reshow and day 150 marking changes. No change to the unit plan or course calendar is needed.

Checked / not checked:
- Checked every timed part on both classroom schedules, including the combined calendar, independent work during coaching, individual and common repairs, starred second attempts, optional extensions and collection.
- The ordinary days total 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Removing Partners gives 45. The combined day 147 substitutes construction repair for Partners and reduces independent work to 15 minutes on its short route.
- The five-minute exit allocation fits with prepared slips and row collection, using 15 + 240 + 45 = 300 seconds. The home routes total 37 minutes on day 147 and 35 minutes on each later day.
- Checked paper and no-copy alternatives, reusable materials, retained work and ordinary paper-handling safety. No additional material or safety fault established.
- Mechanical gates and independent content, key and general handoff judgments were left to the other readers as assigned. No classroom trial or rendered-page inspection was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 147 through 150 in order, independently solved all 66 item rows, and checked the corresponding classroom, home, repair and extension directions. I also checked the earlier materials used on the ordinary and combined calendars. The four exit calculations are correct, and I found no same-case answer exposed on an exit. Three additional FIRM faults affect practice or scoring. The two faults originating in the section plan are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/math-grade-6/items.csv:1796, courses/math-grade-6/u08-3/d147.md:136,160 | FIRM | key | P147-8 asks only to restore the missing pile. The sheet supplies a single missing-pile blank. The required scoring text includes the target total of 24 and known total of 19. A student can correctly supply 5 counters by matching shortages to excesses without calculating or recording 19. Lessons.txt rules 41 and 57 require the scoring conditions to follow the question. | Require the correct missing pile of 5 counters. Move the calculation using 24 and 19 to optional working. Keep P147-9's separate transfer sketch and division requirement. |
| courses/math-grade-6/u08-3/d148.md:82, data/plans/math-grade-6/items.csv:1809-1810 | FIRM | content | The home direction tells the child to supply the dot in P148-8. That question explicitly requires marking the shortage and excess **before** adding the dot. Following the parent instruction changes the correct totals from 6 and 2 to 6 and 6, contradicting the key. P148-9 is the question that restores the dot. | Replace the home direction with “Let your child mark the shortage and excess in [[s08-P148-8]] before adding any dot. Restore the dot in [[s08-P148-9]] and explain the transfers in [[s08-P148-10]]. Trace every transfer together afterward.” |
| data/plans/math-grade-6/items.csv:1674, courses/math-grade-6/u08-3/d149.md:66-68 | FIRM | key | X149 asks students to find and interpret MAD. Its required scoring text includes the four individual distances. “The lengths are 3 centimeters from the mean of 6 centimeters on average” correctly answers both printed demands without listing those distances. The key makes additional intermediate evidence mandatory. Lessons.txt rule 57 applies. | Add “Show the distance of each length from the mean” before the existing request to find and interpret MAD. Keep the key and the independent calculation intact. Update the printed section-plan stem at u08-3.md:29 too. |
| courses/math-grade-6/u08-3/d147.md:54, data/plans/math-grade-6/items.csv:1794 | SOFT | content | P147-6 asks again for A's approximate center. Students on the ordinary calendar keep their marked A from P146-9, where they already identified that center. The new distribution and changed gap still require genuine work. | Use A as the reference explicitly. Ask students to locate the new record's center and support their comparison with A using occupied bin pairs, then describe the changed gap. |
| courses/math-grade-6/u08-3/d147.md:140, data/plans/math-grade-6/items.csv:1852 | SOFT | content | P147-14 tells students to change the target each round without saying it must be feasible. For example, retaining 4, 8 and 5 with target 4 would require a negative missing pile. The key mentions feasible targets, but the student directions omit that condition. | Add “Choose a target that leaves a whole number of counters, zero or more, for the missing pile.” |
| courses/math-grade-6/u08-3/d148.md:91,140 | SOFT | content | The frame “The long arrow supplies ___” follows the four-pile explanation. On that plot the longest arrow runs from 16 to 21. It represents a shortage of five, while the supplying arrows have lengths four and two. The frame can lead students to reverse the transfer. | Replace both copies with “The piles above the balance point supply ___ to the piles below it.” |
| courses/math-grade-6/u08-3/d149.md:76-82 | SOFT | ladder | The home version tells the parent to align the two strips without explicitly constructing them from the two widths to their mean. The classroom model supplies that step at line 38. A parent could take strips of lengths 15 and 21 instead. | Before the home question add “Find the mean of the two widths. Make a strip from each width to that mean.” Ask about their combined length before checking it. |
| courses/math-grade-6/u08-3/d150.md:79-81 | SOFT | ladder | The home question P150-5 uses MAD. The preceding home directions name mean absolute deviation in full but never explicitly connect that name to its abbreviation. The classroom version makes the connection at line 38. | In the home Teach direction add “Write MAD for mean absolute deviation.” |

Counts: 3 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 147 | 1 | 2 |
| 148 | 1 | 1 |
| 149 | 1 | 1 |
| 150 | 0 | 1 |

Data fixes for the lead:
- `items.csv`, `s08-P147-8`, `steps` = `Needed for has it: Supply 5 counters in the missing pile. Accept equivalent correct work. | Extra, never required: Four shares of 6 need 24 counters. The known piles total 19.`
- `items.csv`, `s08-X149`, `stem` = `Invented for practice. Strip lengths measured by ruler are 1, 5, 9, 9 centimeters. The mean is 6 centimeters. Show the distance of each length from the mean. Find and interpret the mean absolute deviation.`
- If adopting the optional improvements, revise the stems of `s08-P147-6` and `s08-P147-14` as described above. Keep the numerical keys unchanged.
- Increment affected item and day versions. The day 148 home correction requires no change to P148-8 or P148-9.

For the layer above: none. The section's reconstruction and E150 scoring faults are recorded separately above.

Checked / not checked:
- **Day 147.** Checked 16 items, including the changed construction and histogram routes. Equal sharing and the observation count are taught at d147.md:40-48. The exit uses a fresh four-pile set. Twenty counters shared among four places give five each.
- **Day 148.** Checked 16 items. Transfers and matched distance totals are taught at d148.md:38-46. The exit's nine counters give three per place, with two shortages of one balancing an excess of two.
- **Day 149.** Checked 17 items. Unsigned distances, averaging and the zero-distance observation are taught at d149.md:38-48. The exit distances are 5, 1, 3 and 3 centimeters. Their average is 3 centimeters.
- **Day 150.** Checked 17 items. The separated observation and comparison of spreads are taught at d150.md:38-46,54. Both exit means are 6 centimeters. The MADs are 1 and 3 centimeters. The 12-centimeter observation contributes 6 of B's 12 distance units.
- Checked both sides of the student sheets, supplied SVG drawings, saved histogram and grouping materials, titles, goals, spoken models, answer frames, home questions, optional challenges, wrong-answer rows and exit-cover directions. The parent answer tables are explicitly reserved for the adult.
- Checked the earlier teaching of ratio scaling, unit rates, percent, fraction groups, decimal algorithms, division, dot plots and histogram conventions. No outside factual claims beyond the mathematical content verified in the section report were needed. No finding rests on memory.
- Mechanical checks, timing and handoff review were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 147 through 150 in order, including teacher, student, home, other-room and shorter-calendar directions. All 66 item references resolve, the four exit stems match the section plan exactly, and every lettered exit error has a named repair and subsequent attempt. Two handoffs require correction before the days are ready for Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u08-3/d147.md:44` | FIRM | handoff | On the combined calendar, `u08-3.md:63` and `u08-2/opener.md:57` preserve the starred Twin plots retry in the final two Teach minutes. The day directs the teacher to check it against the section 8.2 opener. That opener gives the construction and gap checks at lines 44-45 but never gives the Twin plots answer. The actual check is on the omitted day at `d146.md:40` and in `items.csv:1846`. The promised checking minute has no answer at its named destination. | Keep the existing one-minute attempt and one-minute check. Give the combined route its own check directly on day 147 or in the section 8.3 opener, naming the right tail reaching 27 centimeters and the span from 18 through 27 centimeters. Retain the section 8.2 opener reference for ordinary construction stars. |
| `d147.md:89`, `d148.md:87`, `d149.md:89`, `d150.md:87` | FIRM | handoff | `u08-3.md:61` reserves the unused exit minutes at a supervised table **before the next class**, with feedback withheld. All four pages instead say to supervise missed exits after reteaching, without the promised deadline or location. The next class opens with returned evidence and proceeds to corrective teaching. A teacher following the day page can therefore reach the correction before the unfinished evidence is secured. | Replace the shared direction with “Before the next class, supervise unfinished tickets at a separate table. Allow unused minutes, or five for an absence. Withhold feedback until completion.” Preserve the next day's scheduled repair. |
| `d148.md:74-82`, `d149.md:76-84` | SOFT | handoff | The home directions refer to plots, fields and a card without naming **Balance arrows** or **Distance cards**. Both are present on the corresponding student sheets, so the work remains available. The missing titles make it harder to identify the required sheet and the card to save. | Name Balance arrows on day 148 and the front of Distance cards on day 149. Name Distance cards again in the instruction to save it for day 150. |

Counts: 2 FIRM, 1 SOFT, counting recurring patterns once.

| Day | FIRM affecting day | SOFT affecting day |
|---|---:|---:|
| 147 | 2 | 0 |
| 148 | 1 | 1 |
| 149 | 1 | 1 |
| 150 | 1 | 0 |

Data fixes for the lead: none

For the layer above: none beyond the section report's label clarification.

Checked / not checked:

- Matched all four days' headers, part order, minutes, `Show: boards`, `drop_first`, older items, practice cases, named supports and exits against the section plan and `days.csv:148-151`.
- Confirmed the printed plots match their corresponding piece diagrams. Checked the saved counters, strips, reverse card, private slips and starred work against `materials.csv`.
- Traced E146's Q repair to 147 and its second attempt to 148. Checked the separate construction and gap slots on the combined calendar.
- Traced E147's divisor repairs to 148 and 149, E148's H and G repairs to 149 and 150, E149's I and H repairs to 150 and 151, and E150's J repair to 151 and 152.
- Confirmed all four home versions carry the original exit. The ordinary and combined shorter paths retain the scheduled exit and first repair.
- Both day-shape reports and the structural frame check passed. The full lesson check encountered the sandbox temporary-directory failure. The scoped check reported zero failures, with informational notes about unwritten receiving days 151 and 152. Printed pagination was not verified.
- No unsafe handoff was found. Independent timing and question-quality judgments remain with the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:147": {"courses/math-grade-6/u08-3/d147.md": "2f16904cc6b0b4e2"}, "day:math-grade-6:148": {"courses/math-grade-6/u08-3/d148.md": "869597be17408ccc"}, "day:math-grade-6:149": {"courses/math-grade-6/u08-3/d149.md": "ca17ff5a4fa17c96"}, "day:math-grade-6:150": {"courses/math-grade-6/u08-3/d150.md": "d6cf39517662a5eb"}} -->
