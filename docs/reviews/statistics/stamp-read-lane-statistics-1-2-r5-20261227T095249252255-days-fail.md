STATUS: FAIL  
Line: days statistics 5-9

I read all five day files in order, including the teacher, student, home, shorter-path and Tomorrow sections. I followed the linked practice and exit items, wrong-answer rows, materials, repairs and the adjacent day 4 and day 10 hand-offs. Each day has a working explicit engine, visible retrieval, a board check with a teacher response, sufficient scheduled independent practice and an individual exit. Three specific examples promised by the section's error register are missing from the days assigned to show them. The affected examples appear only in later repair work. The printed practice-answer problem is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d005.md:40-52`, `d006.md:40-50`, `d007.md:40-50` | FIRM | lost | `u01-2.md:75,77-78` explicitly assigns the empty-bin example 13 and 37 to day 5, the whole-list example 1 and 5 to day 6, and the pulled-mean example 3, 4, 5, 6, 92 to day 7. The assigned teaching pages omit them. The examples first occur respectively in the day 6 small group, day 7 opening and day 8 small group. `UNIT-PLAN.md:254-256` makes the day an example is shown part of the plan. This is one repeated loss of named teaching examples. | On day 5 model the missing twenties bin during the existing five-minute display demonstration. On day 6 contrast division by two and one during the existing squared-distance demonstration. On day 7 show the mean 22 and median 5 during the six-minute extreme-value demonstration. Keep the next-day repair slots. Give the subsequent independent retries fresh values so they require reconstruction. Add the corresponding example and retry rows to the evidence data. |
| `d005.md:46,48,52,104-114` | SOFT | engine | P5-6 is introduced before P5-4 and P5-5, although printed after them. The board check also asks for two identical interior placements, so it gives weak evidence about endpoint errors. | Tell students to turn to question 6 for the paired inspection, return to 4 and 5 for independent work, and revisit 6 for Partners. Add the boundary observation proposed in the section report. |
| `d006.md:19-20,30,50` | SOFT | handoff | The materials ledger specifies individual root strips. The print and preparation lines instead describe a retained room reference on the first day the strip is made. The displayed reference permits the lesson to run. | Specify whether 30 copies are issued on day 6 and retained through day 8, or supply an enlarged room reference and reconcile `materials.csv:20` accordingly. |
| `d006.md:46,50` | SOFT | engine | The response to many wrong divisors is explicit. The page leaves the immediate response to a few wrong divisors unstated. Those students could begin the station calculation with the erroneous convention. | After the scan, have the few students point to all four squared distances, rewrite the divisor and show it again before beginning the station calculations. |
| `d007.md:40-50` | SOFT | ladder | The teacher draws the initial hand box. Students explicitly mark its upper tip and flag, then sketch changing tips. The direction that each student draws a complete box before calculator work is implicit. The progression and `frame.md:78` require the hand model before technology. | At the beginning of P7-4, require every student to draw the complete first box, median, both whiskers and labeled scale by hand. Only then begin the calculator check. |
| `d008.md:40-42` | SOFT | engine | Row A has eight distinct entries, so the instruction to respond when students drop repeats does not diagnose the actual plausible mistake in P8-2. Its wrong-answer row identifies deleting 61 without restoring 16. | If the count falls to seven, have students match each original entry to one typed entry, replace rather than delete the transposition, and recount. Ask the few who miss to repeat that check individually. |
| `d009.md:40-48` | SOFT | content | The seasonal sheet supplies aligned dot plots and a folded summary table. The text refers to tracing box edges and using each seasonal box without explicitly telling the teacher to construct the boxes. Grid paper and the necessary data are available. | During the six-minute demonstration, draw the two boxes on parallel copies of the common axis, derive their edges from the ordered dots, and leave the unannotated plots available for independent work. |

**Counts: 1 FIRM, 6 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 5 | 1 | 1 |
| 6 | 0 | 2 |
| 7 | 0 | 1 |
| 8 | 0 | 1 |
| 9 | 0 | 1 |

The recurring missing-example finding is counted at its first occurrence on day 5. It requires corrections on days 5, 6 and 7.

**Data fixes for the lead:**

- Add `items.csv` worked-example rows for the three omitted demonstrations, preserving `errors.csv:5,7-8` and their teaching days. Link the demonstrations from the day pages.
- For the subsequent day 6 D repair, use 14 and 38 in tens bins. The heights are 1, 0, 1. Add the repair item to `items.csv` with error D.
- Change `s01-P7-1` to a complete list of 2 and 8. The mean is 5, the squared distances are 9 and 9, and the population deviation is 3. Update its answer, steps, samples and version. Retain the wrong divisor of one.
- Change `s01-P8-3` to replacing 93 with 13 in 4, 5, 6, 7, 93. The median stays 6 and the mean falls from 23 to 7. Update the stem, answer, steps, samples, version, matching day text and ledger case description. Retain the wrong claim that both centers move by 16.
- Retain the existing exit rows, their error letters and `handbacks.csv:10-17`. No exit-key change is needed.

**For the layer above:** Preserve the scheduled opening repairs and retrievals in the 45-minute exception described in the section report. The section's folded student result tables also need the correction recorded there.

**Checked / not checked:**

- `dayshape.py shape --course statistics` specifies the explicit engine, a minimum of 13 independent minutes, and the Together board check. Both requested verbose reports returned zero off-engine days or plans. The earlier-unit interleaving message is informational in this first unit.
- `lesson.py check` stopped with `FileNotFoundError` because no temporary directory was writable. The filtered output contained no section FAIL before stopping. `frame.py check statistics` passed. Running `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` directly in memory produced no failures. The day 5 question order and kit number 21 generated notes. Browser print fitting and the completed repository-wide check remain unverified.
- Teacher prose counts were 724, 731, 731, 589 and 636 words, respectively. Each is below 750. The home blocks were 155, 142, 138, 110 and 156 words and each totals 35 minutes.
- Using `lesson.words()` conservatively, including the original practice labels, the student pages, exits and related student pieces total approximately 229, 300, 302 and 279 words on days 5 through 8. Day 9 would total 497 if students reread every retained sheet and the entire feedback master. Its page does not require that reading. The practice page, exit, seasonal sheet, varnish plots and entire state card total 334 before deducting the explicitly read-aloud setting and exclusions. The teacher should identify the retained excerpts as noted above.
- No classroom trial was conducted. The following timing checks use the written allocation and simultaneous work, with individual marking after class.

| Day | Full lesson arithmetic, minutes | Short lesson | Engine and one-adult check |
|---|---|---|---|
| 5 | 8 + 6 + 10 + 16 + 5 + 5 = 50 | 45 | Five-minute retrieval, three-minute repair and two-minute retry. Together uses 5 + 1 + 4. The board minute permits a simultaneous mark and rapid scan, with little margin for a repeat. Fifteen pairs switch after two minutes. Error C gets five minutes while others trace the park distribution. |
| 6 | 8 + 6 + 10 + 16 + 5 + 5 = 50 | 45 | The same 5 + 3 + 2 retrieval sequence. Independent work uses 5 + 8 + 3. Error D receives the first five minutes. The exit uses 2 + 2 + 1. The paper calculations are feasible with supplied totals and exact roots. |
| 7 | 6 + 6 + 9 + 15 + 5 + 9 = 50 | 45 | Opening uses 1 + 5 for the return and divisor work. Together uses 3 + 6. Thirty board scans at two seconds each leave two of the first three minutes for marking and correction. The five-minute divisor group runs alongside independent plots. |
| 8 | 6 + 14 + 16 + 5 + 9 = 50 | 45 | The review occupies 6 + 14 + 5 = 25 minutes. Independent work uses 5 + 8 + 3. E and G have different repair slots. The exit allows four calculator minutes, four further working minutes and one for collection. |
| 9 | 6 + 15 + 15 + 5 + 9 = 50 | 45 | Opening uses 5 + 1. Together uses 6 + 5 + 4. Independent work uses 3 + 7 + 5. F receives five minutes within the seasonal work while others check fences. E has the opening. |

- On every day the shorter route removes five Partner minutes and retains the independent block and exit. The Partners routine is simultaneous across 15 pairs, with 1 + 1 + 3 = 5 minutes. Preparation is 4 + 3 + 2 = 9 minutes. Marking 30 slips at 20 seconds each is 600 seconds, or ten minutes. Collection is allocated the final minute. These are plausible written allocations, with the tightest margin on day 5's board check and day 6's exit.
- Checked the exit questions individually against the teaching and the available answers.

| Exit | Where taught | Answer search and result |
|---|---|---|
| `s01-X5` | `d005.md:36-46,52,84` teaches stacked marks, keyed leaves, interval boundaries, shape, middle and range. | Checked the tile tasks, park displays, home model and `strip.md:14-32`. The new lengths yield counts 4, 0, 0, 1, median 82 and range 18. The blank grid contains no answer. |
| `s01-X6` | `d006.md:36-50,82` teaches the mean, ordered halves, IQR, population divisor, square root, frequency input and spread meanings. | Checked the spool tasks, four-length example, station sheet, root strip and `pins.md:12-33`. The short deviation is √5 and the long deviation is √5.5. The supplied totals and cumulative counts are inputs. Neither pin summary is printed. |
| `s01-X7` | `d007.md:40-50` teaches modified whiskers, flags, resistance and summary choice. | Checked the original ten readings, moving maximum, equality question and home model. The new fences are 31 and 39. The upper tip is 36 and 70 is flagged. No worked case supplies that answer. |
| `s01-X8` | `d006.md:40-50`, `d007.md:40-46` and `d008.md:40-46` teach the calculation, box construction, audit and output selection. | Checked both audit rows, the extra record, saved model and root reference. The stamp data give mean 49.125, population deviation 14.5897, fences 44 and 64, tips 51 and 58 and a flag at 11. The practice tables do not give away this exit. |
| `s01-X9` | `d005.md:44,52,84`, `d007.md:40-46` and `d009.md:40-52` teach shape, typical value, middle spread, common scales and flags. | Checked the seasonal displays, state card, feedback master, home directions and both varnish SVGs. The plotted observations match the intended lists. Medians are 44 and 48 minutes, both IQRs are two minutes, and only 68 is flagged. No printed comparison supplies the answer. |

- Verified day 4's C return into day 5, D into day 6, F into day 7, E and G into day 8, E and F into day 9, and G into `u01-3/d010.md:36`. The repairs have named receiving slots. The use of private folders, seated equipment distribution, dry hands, clear cords, aggregate commute records and the prohibition on personal travel disclosure are consistent.
- Source verification and its limits are recorded in the section report. No day finding rests on an unverified memory claim.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:statistics:5": {"courses/statistics/u01-2/d005.md": "b126448cc14c223d"}, "day:statistics:6": {"courses/statistics/u01-2/d006.md": "734992e6744dc394"}, "day:statistics:7": {"courses/statistics/u01-2/d007.md": "1530dac32ee5a61c"}, "day:statistics:8": {"courses/statistics/u01-2/d008.md": "f364d2fd69380180"}, "day:statistics:9": {"courses/statistics/u01-2/d009.md": "eb83825304281392"}} -->
