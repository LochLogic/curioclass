STATUS: FAIL  
Line: days math-grade-6 147-150

I read days 147 through 150 in full and in order, including their teacher and student pages, home instructions, referenced pieces, question rows, keys, incoming promises and outgoing repairs. All four days enact the explicit engine and teach their exit goals. Day 147 has two blocking key defects. One gives the wrong shifted histogram boundaries. The other requires a particular total after students have been directed to change that total. Days 148 through 150 have no independent FIRM finding.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-6/items.csv:1856`, `courses/math-grade-6/u08-3/d147.md:44` | FIRM | key | `s08-P147-15` says to shift every saved bin edge and both slips up one centimeter. The saved E retry in `items.csv:1780` uses slips 30 and 36 and edges starting at 24 with width 6. The shifted edges are 25, 31, 37 and 43. The shifted slips are 31 and 37. The key instead requires 19 and 25, contradicting the actual saved work, `d146.md:56` and the section 8.2 opener at line 44. It can reject the correct answer. | In `s08-P147-15`, replace 19 and 25 with 31 and 37 throughout the answer, required steps and meeting sample. Change the nonmeeting sample and corresponding wrong-answer row to “Put 31 in both adjoining bins.” Keep the F and spacing branches unchanged. |
| `data/plans/math-grade-6/items.csv:1798,1852`, `courses/math-grade-6/u08-3/d147.md:56,136-142` | FIRM | key | `s08-P147-10` asks what stayed fixed during “your moves.” It follows `s08-P147-14`, which explicitly changes the target to 7, giving a total of 28, then asks students to vary the target again. The required key specifies 24 counters and four places. A student correctly describing the immediately preceding construction can give 28 and four places. The key requires the wrong total for that case. The plan at `u08-3.md:79` requires an explanation of what stayed fixed. | Anchor the question to the first construction. Use “On Sharing places, what stayed fixed as you leveled the four piles to 6 counters each?” Retain the existing 24-counter, four-place key. Direct students back to that drawing at the start of the four-minute synthesis. |
| `courses/math-grade-6/u08-3/d147.md:34`, also `d148.md:34`, `d149.md:34`, `d150.md:34` | SOFT | engine | Both warm-up questions share an automatically generated answers screen under `lesson.py:2938-2965`. The pages call for checking the display during the first scan, before the second calculation. The covered-check preparation makes a separate reveal possible, but the release order is implicit. | Add a shared direction in the opener to keep the algorithm answer covered through the first scan and reveal it only after everyone attempts the algorithm. |
| `courses/math-grade-6/u08-3/d147.md:54` | SOFT | handoff | The teacher first traces cards A and C, then checks two original centers near 30 and a gap from 25 to under 35. Those latter statements concern A and the new 8, 0, 0, 8 record in P147-6. Card C itself has heights 3, 0, 8, 5 and only one empty bin. The prompt is correct, but the change of record is easy to miss. | Say “Trace A and C. Set C aside. Compare A with the new 8, 0, 0, 8 record.” Keep the existing gap check. |
| `courses/math-grade-6/u08-3/d148.md:50-52` | SOFT | handoff | Day 147 Tomorrow explicitly identifies a changed total. The receiving paragraph covers unchanged totals during the transfer repair, but does not explicitly send that student to it. A usable repair slot exists. | Route a changed total or missing conservation explanation to P148-6 and have the student check 12 counters before and after the transfer. |
| `courses/math-grade-6/u08-3/d149.md:17,56`, `data/plans/math-grade-6/items.csv:1822` | SOFT | content | Students receive two paper strips and are asked to fit the third strip. The middle observation needs a zero-length distance, so two physical strips suffice. The directions leave the representation of that zero implicit. | Say “Mark zero at the middle dot. Use the two strips for the outside distances.” Keep all three entries in the average. |
| `courses/math-grade-6/u08-3/d150.md:54` | SOFT | content | The day develops error J through the four-dot stack at 18. The distinct two-dot contrast at 20, 20 versus 15, 25 promised in `u08-3.md:47` appears in the opener but has no explicit cue on the day. The underlying comparison and next-day repair remain present. | During the synthesis, point to the opener's J contrast and compare MADs of 0 and 5 centimeters before sending the strips forward. Replace the incidental 15-and-21 example if space is needed. |

Counts: 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 147 | 2 | 2 |
| 148 | 0 | 1 |
| 149 | 0 | 1 |
| 150 | 0 | 1 |

The shared warm-up finding is counted once on day 147.

Data fixes for the lead:

- `items.csv`, `s08-P147-15`, line 1856. Change the E answer in `answer`, `steps` and `samples` to “E puts 31 and 37 centimeters at the starts of bins two and three.” Change the wrong example in `samples` to “Put 31 in both adjoining bins.” Raise `version` from 1 to 2.
- `wrongs.csv`, `s08-P147-15`, line 1875. Change `shown` to “Put 31 in both adjoining bins.” Retain error E and its endpoint cue.
- `items.csv`, `s08-P147-10`, line 1798. Change `stem` to “On Sharing places, what stayed fixed as you leveled the four piles to 6 counters each?” Keep the answer and required evidence. Set `version` to 2 for the revised item.
- Raise the day 147 draft version with the item changes, following `LESSON-DAY.md:320-321`. Preserve the item IDs.

For the layer above: none.

Checked / not checked:

- **Mechanical checks.** `dayshape.py shape` gives the explicit engine for all four days, a 13-minute individual-work floor, 4 to 9 minutes for Warm-up and 13 to 18 for Teach and Together. Both verbose engine reports completed with zero exceptions. `frame.py check math-grade-6` returned zero failures.
- **Lesson check limitation.** The full filtered `lesson.py check` did not finish in the sandbox. I ran its read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` functions directly on the eight named files, plus the course plan check. Zero failures. The only day notes concern the unwritten receiving days 151 and 152. Printed side counts and actual slip fit remain unverified.
- **I1 and opening arithmetic.** Each day retrieves earlier reasoning and a standard algorithm at line 34. The allocation is 30 + 90 + 75 + 90 + 15 = 300 seconds. Each scan allows 30 × 3 = 90 seconds. Returns are prefiled, and the cue-reading time occurs during individual work. The first two minutes and subsequent three minutes match the course rule.
- **I2.** The Together checks occur at `d147:48`, `d148:46`, `d149:48` and `d150:46`. All use `Show: boards` and give a response to what the teacher sees. Day 147 uses 90 + 45 + 90 + 75 = 300 seconds. Days 148 and 150 each allow a 30 × 2 = 60-second scan, leaving four minutes for producing and discussing the marks. Day 149 prepares the marks in Teach, then uses 3 × 30 × 3 + 30 = 300 seconds.
- **I3 and one adult.** Each normal day gives 20 solo minutes. The first five include 30 seconds for cues, work to minute four and one minute to check. Returning students have ten additional construction minutes, four to explain and one for the older item. Ready students have the named construction and repeating cases while the teacher coaches. Nearly and not yet are counted together. Each day distinguishes more than a third from fewer misses.
- **Full and short schedules.** Ordinary days total 5 + 10 + 5 + 20 + 5 + 5 = 50. Omitting Partners gives 45. Combined day 147 totals 5 + 5 + 10 + 5 + 20 + 5 = 50, with construction repair replacing Partners. At 45, its 15-minute individual block divides into 5 + 6 + 3 + 1. The written synthesis and exit remain. Home totals are 37, 35, 35 and 35 minutes respectively.
- **I4 and marking.** All four exits use 15 seconds to switch, 240 seconds for individual answers and 45 seconds for collection. All close practice, scrap, folders and notebooks and cover charts, models and board. Marking is budgeted at 30 × 20 seconds = 10 minutes including cues and filing. Preparation is five copying minutes plus three for setup, with covered checks and tactile materials prepared concurrently. These are paper estimates, untested.
- **Reading load.** Using `lesson.words()`, the student-page counts are 322, 280, 318 and 270. The respective exit stems add 19, 20, 21 and 33 words. The largest ordinary totals remain below 400 with the selected starred prompt or reused card. The combined 147 route substitutes posted repair work for omitted partner work. Teacher prose counts are 747, 735, 743 and 744 against 750. Home prose counts are 97, 98, 106 and 115 against 170.
- **Hand-offs.** Checked the incoming 145 and 146 evidence against their pages, the section 8.2 opener and `handbacks.csv:173-174`. Checked the four subsequent returns and second attempts against `handbacks.csv:175-178`. The section 8.4 plan at lines 61 and 76-79 reserves the first E150 repair. The section 8.3 opener at line 34 sends the later E149 and E150 attempts forward. Days 151 and 152 are unwritten, so actual receipt cannot yet be verified.
- **Safety and access.** The work uses supplied counts, paper, pencils and folded strips. No personal disclosure, student cutting requirement, hazardous movement or unsupported equipment dependency was found. The pages provide raised marks, wider spacing, directed placement and exact dictation.

**Exit-by-exit teaching and answer search**

| Exit | Where the required learning occurs | Where I looked for the answer and what I found |
|---|---|---|
| E147, `items.csv:1672` | `d147.md:40-48,56` teaches equal sharing, conserved total, original places and division. | Checked the warm-up, 3, 3, 6 model, five-pile divisor check, Sharing places, alternate transfer, histogram repairs and student frame. None supplies the answer for 2, 4, 6, 8. The exit gives 20 ÷ 4 = 5 counters. |
| E148, `items.csv:1673` | `d147.md:42,48` establishes equal shares. `d148.md:38-46,54` establishes matching total distances and corresponding transfers. | Checked both plots on Balance arrows, the 14-and-22 model, repeated-pile repairs, partner examples and student frame. No demonstration uses the exit's 2, 2, 5. The mean is 3, with shortages of 1 and 1 balancing excess 2. |
| E149, `items.csv:1674` | `d149.md:38-48,56` teaches unsigned distance, averaging, zero contributions and interpretation in centimeters. | Checked the modeled pair, the three-distance show, Distance cards, changed triples, sharing explanation, repair records and sentence frame. None yields the answer for 1, 5, 9, 9. The distances total 12 and average 3 centimeters. |
| E150, `items.csv:1675` | `d149.md:38-40,56` establishes MAD. `d150.md:38-46,54` teaches the separated observation's contribution, comparison of spread, conserved mean and the consistency claim. | Checked the reverse plot, stack, outward moves, repair cases, partner check, extension and frame. The worked high dot also contributes half the distance total, but the exit uses different data and makes that exact fraction optional. Neither exit list is supplied in practice. Both means are 6 centimeters, with MADs 1 and 3. The separated 12 increases B's variability. |

All four daily exit questions have a taught route and fresh data. I found no copyable answer to the same exit question. The two FIRMs concern practice and repair keys.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:147": {"courses/math-grade-6/u08-3/d147.md": "0392745985d7cf0d"}, "day:math-grade-6:148": {"courses/math-grade-6/u08-3/d148.md": "c008a8d8c91c3349"}, "day:math-grade-6:149": {"courses/math-grade-6/u08-3/d149.md": "6693bad2a7dc1b93"}, "day:math-grade-6:150": {"courses/math-grade-6/u08-3/d150.md": "235732a91117cd2d"}} -->
