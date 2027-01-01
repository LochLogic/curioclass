STATUS: FAIL
Line: days math-grade-7 38-40

## Reader: clock (its own verdict: fail)

I read all three day files in order and walked their classroom, shortened and home versions. Day 38 leaves early finishers without enough work during the bottom-row scan. Day 39 retains an individual correction route that exceeds its shortened allowance. Day 40 has no additional day-specific FIRM beyond the shared repair problem counted in the section report. The nominal classroom totals are 50 and 45 minutes for each day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u03-2/d038.md:48` | FIRM | one-adult | During the 150-second scan, students mark and recount the same eight bottom-row cells they just counted in 30 seconds. A fast student allowing two seconds to mark each cell, one second to recount each and six seconds to compare totals uses 8 × 2 + 8 × 1 + 6 = 30 seconds. That leaves 120 seconds without another task while the teacher finishes the scan. Both schedules keep this block intact. | Keep the bottom-row display available for the teacher. Have students recount from the right, then mark the next three rows independently, record both counts for each and compare the rows for changes. Begin the later individual work by checking those marks against rectangular groups. Keep all four guided minutes. |
| `courses/math-grade-7/u03-2/d039.md:47,87` | FIRM | timing | The short square comparison retains 75 seconds to try, 90 to scan and 15 to correct. The full directions prescribe individual retracing for scattered misses. Ten misses fall within that branch. Even three seconds each to locate and indicate the mistaken side takes 30 seconds, before retracing or confirming the comparison. The shortened block consequently needs at least 75 + 90 + 30 = 195 seconds against 180. This is separate from the earlier scan overrun counted in the section report. | On the short path, show one corrected pair of perpendicular radii to everyone during the 15-second correction. Have students with mistakes retrace their own sides simultaneously while the others check the square's dimensions. Reserve individual retracing for the full version. |
| `courses/math-grade-7/u03-2/d038.md:42` | SOFT | timing | Students outside the earlier retry group have two minutes to divide 102 by 17. A student who finishes in 30 seconds has roughly 90 seconds remaining. This falls below the two-minute failure threshold but gives little useful work during the retry. | Have early finishers verify the inverse with six labeled groups and explain which measurement is in centimeters and which is in meters. |
| `courses/math-grade-7/u03-2/d038.md:18-22`, `d039.md:17-21`, `d040.md:17-21`, `data/plans/math-grade-7/materials.csv:60-76` | SOFT | other | Across all three days the materials headers supply numbered folders, notebooks, pencils and display scrap, but the applicable materials rows do not carry those everyday supplies through days 38 to 40. The numbered folders are particularly important because all 30 private returns depend on their being ready before the opening minute. The materials are available through the day directions, so this is a preparation-record gap. | Add a shared student materials row for all three days and a shared classroom row for the covered display and teacher keys. Keep the existing individual worksheet, exit, record, wedge and straightedge rows. |

Counts: 2 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 38 | 1 | 2 |
| 39 | 1 | 0 |
| 40 | 0 | 0 |

The shared materials finding is counted once on day 38. The two section-level FIRMs and the tracing SOFT are counted only in the section report.

Data fixes for the lead:

Add these rows to `data/plans/math-grade-7/materials.csv`, in its existing column order.

```csv
circle work folder,38,38 39 40,desk,student,"Numbered folder with pencil, notebook and display scrap. Keep returned slips private. Include grid paper and ruler on days 38 and 39. Optional calculator on days 39 and 40.",no
circle classroom supplies,38,38 39 40,teacher desk,room,"Board, covers and the day's teacher key. Keep the section 3.1 opener with the circle record through day 39 and the section 3.2 opener through day 42.",no
```

For the layer above: Correct the common repair scan and day 39 guided practice allocations as specified in the section report. No change to the unit plan or course calendar is needed.

Checked / not checked:

- Walked every timed classroom part, including opening returns, retrieval, guided scans, independent work, partner turns, clearing materials, issuing tickets and collecting them.
- Checked the 45-minute cuts, five-minute extensions and home totals of 35, 37 and 38 minutes respectively. The shorter-year calendar does not combine these three days.
- Checked small-group and whole-class repair branches, persistent-error retries, missing-slip arrangements and parallel work. The earlier retries have dedicated replacement slots.
- Checked preparation and marking arithmetic. The stated marking budgets are 30 × 24 seconds = 12 minutes on day 38 and 30 × 20 seconds = 10 minutes on each subsequent day. These are tight inclusive allowances for reading, cueing, recording and filing.
- Verified the named physical masters, the generated day 39 ticket source, 15 paired sector sets and 30 folded straightedges. Adult cutting and closed-scissor directions are present. No additional safety fault found.
- Mechanical checks and question-by-question reviews were outside this reader's narrowed assignment. No classroom trial, print build or external research was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved the 26 practice items and three exits in teaching order, including the alternate repairs, earlier retries, spoken questions, extensions and home versions. I compared the answers with the keys, wrong-answer records, drawings and preceding instruction. Three FIRM findings stand. The day 38 partner key misrepresents the available pieces, and day 40 has one under-specified repair and one answer supplied before the home question. The three exit tickets themselves have valid mathematical answers and sufficient prior teaching.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-7/items.csv:406`, `courses/math-grade-7/u03-2/d038.md:60`, `floor.md:20` | FIRM | key | **P38-7.** The prompt asks students to pair partial cells that almost fill a tile. The key treats all 15 partial cells as seven such pairs and half a tile. The actual partial coverage is \(16\pi-41\approx9.27\) square units. Seven pairs each falling just short of one tile, plus one remaining partial tile, would cover less than eight. Moreover, the teacher has just supplied the keyed 48.5 and its comparison with both bounds. This fails `lessons.txt` rules 4 and 41. | Have students mark at least one actual near-unit pair, estimate the remaining pieces from their sizes and compare the resulting estimate with both bounds. Replace the seven-pair key with the example below. Require visible pairing evidence so repeating the midpoint alone cannot earn credit. |
| `courses/math-grade-7/u03-2/d039.md:47,105,121`, `data/plans/math-grade-7/items.csv:412` | SOFT | key | **P39-6.** The teacher states that area per radius rises, and the student goal states the proportionality verdict before students interpret their graph. Those cues supply much of the verbal conclusion. The numerical rates and actual plot still require independent work. | Change the student goal to “I can use rates and a graph to test how circle area changes with radius.” At line 47 confirm the radius-square comparison and ask students to investigate the other quotient. Confirm its direction after P39-6. |
| `courses/math-grade-7/u03-2/d039.md:57,63`, `data/plans/math-grade-7/items.csv:414` | SOFT | key | **P39-8.** The preceding feedback gives the doubling and quadrupling explanation that forms most of the partner key. Applying it to finer grid measurements is still a fresh question, but the key could distinguish that application more clearly. | Require students to identify what refining the grid can change and what it cannot change. Accept any sound explanation distinguishing estimated coverage from the true scaling relationship. |
| `data/plans/math-grade-7/items.csv:417`, `courses/math-grade-7/u03-2/d040.md:55,122` | FIRM | key | **P40-3.** “Show how a square of side 5 units changes when both lengths double” permits a correct drawing of a 10-by-10 square with both lengths labeled. The key and repair scan expect coverage changing from 25 to 100 square units, a factor of four. The prompt never requests either area or the area factor. This breaks `lessons.txt` rule 41 and can deny credit to a correct response to the printed question. | Ask students to draw the enlarged square, label both areas with units and state the area multiplier. Retain the existing numerical answer and make the drawing explicit in the key. |
| `courses/math-grade-7/u03-2/d040.md:85`, `data/plans/math-grade-7/items.csv:421` | FIRM | key | **P40-7 at home.** The adult is told to explain that each chain takes half the rim and that the height approaches the radius before using P40-7. Those are precisely the two statements in its teacher-judged key. A child can repeat both without explaining the larger-circle case. This breaks `lessons.txt` rules 29 and 50. The classroom sequence at line 63 correctly asks first. | Replace the home Connect directions with “Ask [[s03-P40-7]] before explaining. Listen for what stays true when the circle gets larger. Then confirm that each chain takes half the rim and the height approaches the radius. Multiply those lengths for [[s03-P40-8]]. Estimate with 3.14 for π.” |

Counts: 3 FIRM, 2 SOFT

- Day 38: 1 FIRM, 0 SOFT
- Day 39: 0 FIRM, 2 SOFT
- Day 40: 2 FIRM, 0 SOFT

Data fixes for the lead:

- `items.csv`, `s03-P38-7` — Replace `stem` with “Invented for practice. Mark two partial cells that together cover about one whole tile. Estimate the coverage of the remaining partial cells from the drawing. Give a second area estimate and compare it with both bounds.” Replace `answer` with “For example, count rows from the bottom and columns from the left. Row 6 column 6 and row 4 column 8 together cover about one tile. The remaining partial cells cover about eight more. That gives about 41 + 1 + 8 = 50 square units, between 41 and 56. Accept other supported pairings and estimates.” Set `compute` to `41+1+8`, `value` to `50` and `version` to `2`.
- `items.csv`, `s03-P40-3` — Replace `stem` with “Invented for practice. A square has side length 5 units. Draw the square after both lengths double. Label the original and new areas with units. By what factor does the area change?” Replace `answer` with “The new square measures 10 by 10 units. The area grows from 25 to 100 square units, a factor of four.” Set `compute` to `5*2|5**2|10**2|100/25`, `value` to `10|25|100|4` and `version` to `2`.
- Retain both item IDs and existing wrong-answer rows. Raise the corresponding day versions when implementing the changes.

For the layer above: none

Checked / not checked:

- **Day 38.** Checked the corner subtraction and partitions, scale calculation, returned border work, assigned ratio and coordinate retries, both workshop cases, quarter-path repair, full and partial cells, estimates, partner comparison and home questions. X38 is taught at `d038.md:38,44–48,56,60`. The new L gives 26 square units. The separate patch lies between 18 and 28 square units, with 23 a reasonable midpoint. Neither answer appears on the ticket.
- **Day 39.** Checked the quotient retrieval, circumference retry, both disk-count choices, radius squares, repair alternatives, tables, graph, bounds, scaling, finer-grid explanation and home rounding example. The quadrant counts are 22/33, 54/71 and 98/121 for full/inclusive cells. The fourth repair row contains three full cells and one partial cell. X39 is taught at `d039.md:37,43–47,55–59` and `d034.md:45`. Its rates are approximately 5.35 and 10.68. The 18.1-square-unit discrepancy exceeds the maximum combined rounding allowance of 0.15.
- **Day 40.** Checked both warm-up outputs, the earlier tile retry, physical arrangements, both repairs, 32-sector prediction, independent labels, preservation argument, generalization, numerical application and home sequence. X40 is taught at `d040.md:41,45–49,57–65`. The drawing has five hatched arcs among ten equal arcs and a marked radius of 4.5 units. It supports the approaching factors \(C/2\) and \(4.5\) without printing their names.
- Checked the student-facing material, applicable earlier teaching, teacher and parent answer placement, relevant `items.csv`, `wrongs.csv`, source and ledger rows, and drawing code. Numerical conclusions were independently calculated. No finding rests on an unverified recollection.
- Mechanical gates, timing, handoffs and rendered-page appearance were outside this reader’s assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 38, 39 and 40 in full and traced the incoming and outgoing promises through days 36, 37, 41 and 42, the shared record, both neighboring section openers and the relevant CSV rows. All four immediate paper returns from exit 37 through exit 40 have matching opening and independent-work slots. The persistent-error handoffs into section 3.3 are incomplete on the receiving pages. The days also lose a promised extension, necessary home preparation directions and part of the sector demonstration.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d039.md:95; d040.md:98; u03-3/d041.md:40,48; u03-3/d042.md:44 | FIRM | handoff | `u03-2.md:65-69`, `opener.md:18-25` and `handbacks.csv:106,108` promise second tries for persistent X39-C and X40-A/E/F. Day 41 assigns the opening five Together minutes to the arc demonstration without the C exception. Its strip repair never tells the teacher to flag persistent A/E/F. Day 42 assigns the final five Together minutes to factor explanations without the promised retry exception. Neither receiving page names the section 3.2 opener or the assigned retry problems. The problems exist in `items.csv:467-470`, but the receiving instructions do not carry them. | Add the section 3.2 opener to both receiving pages’ `leans_on`. On day 41 replace the first two Together minutes for flagged students with `s03-R39-C`, then rejoin the chain sketch and product. Flag persistent A/E/F during the day 41 repair scan. On day 42 replace Together minutes 14 and 15 for flagged students with exactly one of `s03-R40-A`, `s03-R40-E` or `s03-R40-F`. Preserve 90 seconds alone and 30 seconds to check on both calendars. Keep each day’s five-minute repair for yesterday’s exit. |
| d038.md:84; d039.md:87 | FIRM | lost | `u03-2.md:184` promises an extension comparing the width of bounds before and after subdividing the grid. Day 38 subdivides a row but sends students to `s03-P38-7`, which compares a second estimate with the original bounds. Day 39 quarters tiles but sends students to `s03-P39-8`, which asks about graph alignment. Neither question asks students to calculate and compare the two widths. | Use day 38’s existing five extension minutes for a before-and-after bound comparison. Have students use the bottom row of Floor and grid, quarter its one partial cell, calculate both bound widths and explain the change. Add the corresponding optional prompt and key to the item data. |
| d038.md:70-80; d039.md:73-83 | FIRM | lost | The standalone home directions tell the parent to draw a grid or pivot a marked strip without giving the dimensions needed to reproduce the practice figures. `s03-P38-3` and `s03-P38-6` require Floor and grid. `s03-P39-2` requires Three disks. The generated home print instruction in `lesson.py:2574-2577` lists only the student page and an exit ticket. The question text names the missing sheets but does not supply their diagrams or sufficient construction information. A family following the print instruction and swaps cannot reproduce the intended counts. | In day 38’s Swap, explicitly request Floor and grid and the illustrated Two patches ticket. Give the paper alternative of a 13-by-9 workshop with a 6-by-6 corner removed and an eight-cell-radius quarter disk. In day 39’s Swap, request Three disks or specify circles of radii 6, 9 and 12 grid units centered on crossings. Keep the existing exit questions. |
| d040.md:41 | FIRM | lost | `u03-2.md:158` gives the teacher three minutes to model a sector and alternate neighboring tips. The day tells the teacher to name the sector and review perpendicular height while partners alternate tips. There is no teacher demonstration of the alternating placement before students build their strips. This also leaves students returning from the X38-C retry without the promised model. | In the existing three minutes, demonstrate one sector’s two radii and arc, then place two neighboring wedges with opposite tips and matching straight edges. Have partners reproduce that placement before the simultaneous strip build. Retain the two-minute X38-C exception. |
| d038.md:24,42,54; d039.md:23,43 | SOFT | handoff | The incoming G/I and A retries are recoverable from `u03-1/record.md:16` and `u03-1/opener.md:20-25`. Day 38 refers to assigned retries, and day 39 mentions supplying counts after retries. Neither header lists the previous opener that supplies the actual problems. Day 39 does not identify the A retry in its counting directions. The retained record prevents a complete loss of the handoff. | Add `courses/math-grade-7/u03-1/opener.md` to both `leans_on` lists. Name G/I in day 38’s last two scale minutes and A in day 39’s first two minutes of the second disk count. State that the returning student receives the missed quadrant counts. |
| d040.md:55 | SOFT | handoff | Day 39’s Tomorrow distinguishes a square-unit miss from scaling and rounding misses. Day 40 provides a tile cue and scans the revised unit, but its stated reveal gives only fourfold coverage or 0.10. A student assigned C lacks an explicit square-unit correction in that reveal. | Include “25 square units becomes 100 square units” in the check for `s03-P40-3`. Retain the scaling and rounding checks and the existing persistent-C flag. |

Counts: 4 FIRM, 2 SOFT

- Day 38: 2 FIRM, 1 SOFT.
- Day 39: 1 FIRM, 0 SOFT.
- Day 40: 1 FIRM, 1 SOFT.

Recurring findings are counted once at their first affected day. The first finding covers both outgoing handoffs and requires corrections on days 41 and 42.

Data fixes for the lead:
- `items.csv:406`, `s03-P38-7`. Retain the ordinary partner question. Add an optional extension asking students to compare the bottom row’s bound widths before and after quartering its partial cell. Add the key that the original bounds are 7 and 8 square units, the refined bounds are 7.5 and 8 square units, and the width decreases from 1 to 0.5 square unit. Append the corresponding computations and values and increment the item version.
- Keep `handbacks.csv:103-108` and `items.csv:466-470` unchanged. Their existing assignments support the necessary receiving-page corrections.

For the layer above: none

Checked / not checked:
- Checked all three day files against their full `days.csv` rows, section blocks, drop-first instructions, student prompts, source credits, materials and exit masters.
- Confirmed that the ordinary 50-minute and shorter 45-minute part allocations retain the exit and immediate five-minute repair. Checked the home paths of 35, 37 and 38 minutes.
- Traced X37-A, X38-C, X39-C and X40-A/E/F separately, including incoming G/I retries and the subsequent independent-work repairs.
- Confirmed that the home and classroom versions reference the same exit IDs. The illustrated masters for days 38 and 40 contain the recorded prompts.
- `dayshape.py shape` and both verbose reports completed successfully. No scoped engine fault was reported.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The fallback frame check passed. In-memory day and piece checks returned no failures. The day checks produced only informational notes about kit number 21.
- No rendered print inspection, independent blind solve or complete one-adult timing audit was performed. Those checks are outside this reader’s assigned scope. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:38": {"courses/math-grade-7/u03-2/d038.md": "de8798b8fc6656f6"}, "day:math-grade-7:39": {"courses/math-grade-7/u03-2/d039.md": "39575d9b52085814"}, "day:math-grade-7:40": {"courses/math-grade-7/u03-2/d040.md": "ab633eef393d44fd"}} -->
