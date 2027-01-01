STATUS: FAIL
Line: days chemistry 49-53

## Reader: clock (its own verdict: fail)

I read all five day files in order and accounted for the teacher, students, papers and transitions on each available route. The printed full-day totals are correct. Days 50 and 51 omit the opening transition from their exit budgets, and day 51 requires a ticket back that the supplied printing route does not produce. The section-level findings affecting days 49 and 53 are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d050.md:69; d051.md:64 | FIRM | timing | Both ten-minute exits allocate 480 seconds to answering and 120 to collecting and filing. That already uses 600 seconds. Students must first close their work, the teacher must conceal displays and the slips must reach students. Even with slips already under covers, the 30-second closing transition used on day 48 gives 30 + 480 + 120 = 630 seconds. Neither shortened day retains Partners to absorb it. | Preplace folded slips under the desk covers during preparation. Allocate 30 seconds to closing and uncovering, 480 to independent answers and 90 to collection, as on day 48. Have students file earlier work during the initial closing transition. Amend both corresponding section-plan exit lines. |
| d051.md:13–14,24,64,80 | FIRM | other | The exit requires an empty four-column, three-row grid on every slip back, including at home. There is no corresponding master in the section, no grid figure on `s04-X51` and no exit-back material row. `scripts/lesson.py:2726–2731,3324–3338` produces the paired ticket fronts with answer space. It supplies no reverse-side grid. The required 30 grid backs therefore have no prepared source. | Supply a paired blank reverse-side master aligned with the half slips. List it in the day materials, printing directions, dependencies and materials ledger. Include duplex printing and batch cutting in preparation, and supply the same blank grid at home. |
| d049.md:26,38 | SOFT | timing | The 45-second return includes retrieving and reading the day 48 cue. An individual distribution would allow only 45 ÷ 30 = 1.5 seconds per student before reading. Preparation already accounts for 480 + 60 + 180 + 180 = 900 seconds. The return is possible with prearranged papers, but their placement is unspecified. | Sort the numbered slips into table-order packets during day 48 marking and have tables distribute face down simultaneously. Give the retrieval and cue-reading portions explicit seconds. |
| d049.md:15–16,68 | SOFT | other | The day names a clean paper cutter and station paper for thirty. The materials ledger names station pens and grids, and six group grids, but does not explicitly provide the cutter or thirty disposable individual writing surfaces. The six group grids alone cannot carry independent waiting work for fifteen students at once. | Add the cutter and individual disposable station-paper supply to the existing protection and cleanup material note. Retain the six shared trial grids and separate clean notebooks. |
| d050.md:59–61 | SOFT | one-adult | The independent monitoring takes 150 + 300 + 150 = 600 seconds. Adding the 30-second limit finish leaves 30 seconds of the 660 seconds following setup for the final carbon confirmation, transitions and any chart delay. This works if the final confirmation is simultaneous. Another individual pass at even three seconds each would take 90 seconds. | Specify a single displayed carbon split for student self-check after writing. Keep the individual comparison, scaled-count and chart check in the existing visit. |
| d053.md:56,60 | SOFT | timing | The puzzle visits consume 30 × 20 = 600 seconds of the 600-second checking interval. The exit then uses 480 + 60 + 30 + 30 = 600 seconds. Filing the puzzle separately before reopening drafts would overrun the transition. The departure collection provides a workable alternative already printed later. | Tell students to retain the puzzle face down until departure and file it once with the drafts and reflection. Include walking and writing the cue within each 20-second visit. |

Counts: 2 FIRM, 4 SOFT. The shared exit finding is counted once, at day 50.

| Day | FIRM | SOFT |
|---|---:|---:|
| 49 | 0 | 2 |
| 50 | 1 | 1 |
| 51 | 1 | 0 |
| 52 | 0 | 0 |
| 53 | 0 | 1 |

Data fixes for the lead:

- `materials.csv`, row `protection and cleanup`, append to `note` the text “Day 49 requires thirty disposable individual station writing sheets, six shared Trial grids and one clean teacher-operated stack cutter.”
- Add `materials.csv` row `exit grid back,51,51,class file,room,Paired blank four-column three-row grid master with explanation space. Print behind the day 51 half slips and provide the same grid at home.,no` once the master exists.

For the layer above: Change `u04-3.md:140,161` to the 30-second closing, eight-minute answer and 90-second collection sequence. Preserve the full ten-minute exit and the existing shortened-day cuts.

Checked / not checked:

- **Day 49.** Full schedule 5 + 5 + 3 + 14 + 10 + 8 + 5 = 50 minutes. The planned paper route reaches 45 by dropping Launch and transferring its control check. Checked the stopped-trial continuation, three individual repeats with the advance warm-up, J retry, washing rotations and 38-minute home route.
- **Day 50.** Full schedule 5 + 9 + 8 + 13 + 5 + 10 = 50 minutes. Checked the 45-minute route, folded day 51 work, A retry, chart visits and 40-minute home route.
- **Day 51.** Full schedule 5 + 7 + 9 + 14 + 5 + 10 = 50 minutes. Checked four 135-second board rounds, simultaneous A/D/K retry choices, corrected-board visits, 45-minute route and 36-minute home route.
- **Day 52.** The 5 + 40 + 5 sitting fits with paired sheets staged in advance. Checked the separate full sitting, home assessment and 30 × 4 × 30 seconds = 60 minutes of written feedback.
- **Day 53.** Full schedule 5 + 15 + 5 + 15 + 10 = 50 minutes. Checked the 45-minute route, 40-minute home route, primary and separate J repairs, other error-letter routes, conference, puzzle visits and persistent K retry. Final marking totals 30 × (90 + 20 + 10) seconds = 60 minutes.
- No separate once-a-week schedule is specified. Checked the course's shorter-calendar alternative. No classroom trial, rendered print inspection or local equipment verification was performed. Timing estimates are untested.
- Mechanical checks were left to the other readers as directed. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 49 through 53 in full and independently solved all 35 item rows, including alternate retries, the four assessment questions, every feedback letter, the puzzle branches and the home questions. I checked the preceding instruction and materials for answer exposure. One day-level FIRM stands on day 50. The independent exits and the four assessment questions have defensible answers and prior instruction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-3/d050.md:53,59,94,116` | FIRM | key | Immediately before `s04-P50-4`, the teacher reviews the complete conversion sequence in Words and supports and saves the board. `model.md:21` asks students to show how mass leads to atom count. `items.csv:445` requires precisely that sequence, without a new substance, quantity or calculation for this component. A student can repeat the teacher's entire answer to that part. This breaks `lessons.txt` rules 1 and 29. The separate three-set carbon calculation remains genuine independent work. | Move the complete conversion review at line 94 until after everyone writes. At line 53 ask students to recall the conversion independently and keep the conversion sequence off the board. Retain the uncertainty discussion. Earlier instruction at `d045.md:49-51` and `d046.md:39-41` supplies the method. |
| `courses/chemistry/u04-3/d050.md:39,82` | SOFT | key | `s04-P50-2` asks for the spread compared with the step. Students already recorded that exact comparison on day 49 at `grid.md:39`. The graph is new work, but the spread judgment can be copied from yesterday's record. The home directions also identify the two-step spread. | Keep the graph task and ask students to identify which plotted trials establish the range and explain how a flagged extreme would affect their judgment. Give the numerical check only after they respond. |
| `courses/chemistry/u04-3/d053.md:41,46,56` | SOFT | key | A student assigned K can repeat the general prediction just rehearsed in the evidence repair for `s04-P53-4`. The prompt requires no specific feature of the fictional separation. The subsequent CO reaction and discrepancy in `s04-P53-7` provide a genuine new application, so the complete independent route still tests reasoning. | Ask the student to ground the prediction in the X and Y inventory and identify one condition that would prevent a vessel-only reading from testing the prediction. Preserve the existing four reverse-check steps. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 49 | 0 | 0 |
| 50 | 1 | 1 |
| 51 | 0 | 0 |
| 52 | 0 | 0 |
| 53 | 0 | 1 |

The separate day 53 feedback-sheet FIRM is counted once in the section report.

**Data fixes for the lead**

- `items.csv`, `s04-P50-2`. For the suggested improvement, append “Identify the trials defining the range. How could a flagged extreme change your conclusion?” Update `answer`, `steps` and `samples` to accept trial 4 and any of trials 1, 3 or 5 for Six starts, with reassessment using the remaining usable readings. Accept corresponding measured results.
- `items.csv`, `s04-P53-4`. For the suggested improvement, append “Use the X and Y inventory and name one condition that limits what a vessel reading can establish.” Require the conserved inventory and a relevant boundary or measurement limitation in `steps`. Update the positive answer and sample accordingly.
- The day 50 FIRM can be corrected through teacher sequencing without changing the item.

**For the layer above:** none.

**Checked / not checked**

- Day 49. Checked the quarter-scale and sixfold ammonia calculations, control choice, sealed prediction, six differences, reverse conversion, retry and independent balance trends. Earlier instruction is at `d019.md:45,51`, `d043.md:39-53`, `d047.md:42-46` and `d048.md:40-52`.
- Day 50. Checked the graph, carbon paths, apparent mass, inference limits, retry, independent explanation and two-balance exit. The vented account correctly gives 83.7 g + 0.9 g = 84.6 g. Teaching appears at `d043.md:39-59`, `d049.md:50,68` and `d050.md:41-53`.
- Day 51. Checked every masked entry, all three retries, reconstruction, reverse explanation and decomposition exit. The independent ammonia row correctly gives 112 g + 24 g = 136 g. The exit correctly distinguishes the 2:1:1 mole ratio from the gram amounts. Teaching appears at `d044.md:40,56`, `d047.md:42-50` and `d048.md:40-52`.
- Day 52. Checked T1 through T4 against both sheets and all twenty scoring criteria. T1 draws on `d043.md:41-53` and `d044.md:40`. T2 draws on `d045.md:49-51` and `d046.md:39-41`. T3 draws on `d047.md:42-50` and `d048.md:40-52`. T4 draws on `d043.md:51-59` and `d050.md:41-53`. The report supplies the observed oxide mass, but the forward prediction still requires an equation-linked calculation. The reverse sample remains independent.
- Day 53. Checked all eleven repair letters and four puzzle routes, including the reverse tests, revision and reflection. The separation correctly yields 0.600 mol starting material, approximately 3.61 × 10²³ molecules, 12 g X₂ and 3.6 g Y₂. The second reaction preserves two C and four O atoms per side.
- Checked sheet headings, printed givens, neighboring questions, retained records, teacher reveals, home directions and figure fields. No item has a separate figure asset. The drawings are student-produced.
- Verified the chemistry against the linked sources in the section report and the [HS-PS1-7 evidence statement](https://www.nextgenscience.org/sites/default/files/evidence_statement/black_white/HS-PS1-7%20Evidence%20Statements%20June%202015%20asterisks.pdf). No substantive chemistry finding rests solely on memory.
- Mechanical checks, timing, hand-offs and rendered output were outside this reader's assignment. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 49–53 in order, day 48's outgoing instructions, the retained sheets and the relevant CSV rows. The regular E48, E49 and E50 routes, the assessment sitting and the four-component revision sequence are present. Four day-level promises need repair before the final read. The additional E51 retry fault originates in the section plan and is counted there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-3/d053.md:68-76` | FIRM | handoff | The home adult is told to compare with worked checks and inspect the assigned puzzle link. The home block names only `s04-X53` by ID. `scripts/lesson.py:2556-2560,2601-2607` therefore supplies only that answer in the parent view. The actual worked checks are in `items.csv:450,471` and the puzzle answers in rows 389–392. `feedback.md` and `puzzle.md` supply tasks only. A parent following the home page cannot find the promised checks there. | Name the private day 53 answer key explicitly in Swap and direct the adult to the assigned Feedback strips letter, the matching puzzle answer and its reverse check. Keep that key covered until attempts finish. Alternatively expose those practice IDs through the student and home references so the parent view generates their answers. |
| `courses/chemistry/u04-3/d052.md:24,34,70` | FIRM | handoff | `d050.md:98`, `u04-3.md:215` and `handbacks.csv:112` promise the private E50 return before day 52 when day 51 is folded away. The receiving page mentions only day 51 tickets and assumes their return with the drafts. It never carries the E50 return or the condition for omitting E51. This loses the receiving side of the handoff required by `LESSON-DAY.md:145-149`. | In Before class, return E50 privately outside the sitting when day 51 was omitted and close the folders before the reading begins. State that a class needing E50 repair retains day 51. In Tomorrow, return E51 only when that day ran. Apply the same condition at home. |
| `courses/chemistry/u04-3/d049.md:26,58` | FIRM | lost | `u04-3.md:107` promises that everyone can check the mass equality, **12 mol NH₃ and 12 N and 36 H marks per side** during the final reveal. The day prepares and reveals only the sum. `grid.md:34-37` requires all those calculations and the division check, but supplies no completed comparison. The home version at line 93 retains the missing counts. | Prepare one covered comparison showing `168 g + 36 g = 204 g`, `204 g ÷ 17 g/mol = 12 mol NH₃`, and `12 N, 36 H on each side`. Reveal the full comparison in the existing interval. Name the same check on the planned paper route and after a stopped trial. |
| `courses/chemistry/u04-3/d050.md:47,59,65` | FIRM | lost | `u04-3.md:203` explicitly assigns “Which drawing accounts for the gas after opening?” The day asks students to draw a carbon path and show gas crossing a boundary, then compare true mass with displayed mass. It never asks them to identify which drawing accounts for the escaped gas. None of `s04-P50-1` through `s04-P50-7` carries that question. The omission also affects the shorter day, which drops Partners. | Ask the planned question during the second Together round, alongside `s04-P50-3`. Have students point to the open view and identify the gas beyond the original boundary. Add that selection to the practice stem and key, or give it a separate practice row. Keep it before the optional Partners block. |
| `courses/chemistry/u04-3/d049.md:68` | SOFT | other | The question “What else could change this reading?” survives from `s04.md:199` and `u04-3.md:203`, but `items.csv:441` asks only for the comparison and repeat condition. Its answer allows other possible causes. The instructional move survives, while the question itself is missing from the generated question record required by `LESSON-DAY.md:54-56`. | Append the planned question to `s04-P49-5` and add an acceptable measurement effect to its answer and look-fors. |
| `courses/chemistry/u04-3/d051.md:14,64,80` | SOFT | other | The exit promises an empty four-column, three-row grid on the reverse. The standard ticket generator supplies the front drawing box and writing lines, with no reverse grid in `scripts/lesson.py:2301-2307,2728-2731`. The print line does specify the grid, so a teacher can prepare it manually. The home adult receives no equivalent preparation instruction. | Supply a blank reverse master or explicitly direct the teacher and parent to draw the four-column, three-row grid on the back before giving out the ticket. Keep the drawing space on the front. |

Counts: 4 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 49 | 1 | 1 |
| 50 | 1 | 0 |
| 51 | 0 | 1 |
| 52 | 1 | 0 |
| 53 | 1 | 0 |

Data fixes for the lead:
- `items.csv:441`, `s04-P49-5`. Append “What else could change this reading?” Accept a relevant measurement effect, including a shifting balance or changed air displacement.
- `items.csv:444`, `s04-P50-3`. Add the planned choice between closed and open drawings and the corresponding answer identifying escaped gas outside the original boundary.
- The day 53 retry and final folder return changes are listed in the section report.

For the layer above: none

Checked / not checked:
- Matched all five day headers, timed parts, `Show:` entries, `drop_first` choices, listed practice and check IDs, assessment givens, sheet names and relevant materials dates.
- Traced E48's return and J retry, E49's A retry, E50's A/D/K routes, E51's delayed return, the draft feedback and revision sequence, and E53's immediate K retry.
- Checked the regular, short, folded-calendar, stopped-trial, alternative-room and home instructions. Day 54 is unwritten. Its receiving instructions could not be verified. The future check goals agree with `days.csv:55-56`.
- The verbose day-shape check reported zero findings across 45 written chemistry teaching days. The plan findings were outside section 4.3.
- The filtered full lesson check stopped for lack of a writable temporary directory. The chemistry frame check passed. Direct nonprinting day and piece checks produced notes only. Printed fit was not verified.
- Independent timing and question-quality judgments were left to the other readers. No outside source was needed for these cross-page findings. None rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:49": {"courses/chemistry/u04-3/d049.md": "fcd474098d987172"}, "day:chemistry:50": {"courses/chemistry/u04-3/d050.md": "a85c58c7591563d3"}, "day:chemistry:51": {"courses/chemistry/u04-3/d051.md": "f12383c2f07d3d54"}, "day:chemistry:52": {"courses/chemistry/u04-3/d052.md": "e529833497682d85"}, "day:chemistry:53": {"courses/chemistry/u04-3/d053.md": "c186ca7ff1a898f4"}} -->
