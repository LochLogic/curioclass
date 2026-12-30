STATUS: FAIL
Line: days math-grade-7 4-6

## Reader: clock (its own verdict: fail)

I read days 4 through 6 in order, the section plan and all four pieces, the unit plan, the relevant course rules and data rows, and the materials carried forward from day 3. I walked the full, shortened, home and no-printer paths for one adult. The three days need a timing fix before final read. The shortened schedule loses required minutes, the board checks leave students without work, and the paper substitutes are incomplete.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d004.md:35-37,55,79; d005.md:35-37,57,81; d006.md:35-37,57,81 | FIRM | timing | The 45-minute path in `scope-and-sequence.md:148` keeps three minutes of retrieval, 32 of main work, five of synthesis and five of exit. Dropping Partners leaves 5 + 15 + 20 + 5 = 45, with no separate synthesis or equipment return. The required three-minute retrieval cannot absorb the existing hand-back and scan either. Even two single-mark glances cost 30 × 2 × 3 = 180 seconds. The folder minute brings that to 240 seconds before students write or the teacher models a repair. `u01-2.md:71` also reserves the last minute before the exit for equipment. | Give all three pages an explicit 45-minute schedule. Use three minutes for retrieval and the first two minutes of main work for the rest of the opening repair and feedback. Keep 12 minutes Together, 18 On your own, five for synthesis including equipment return and ticket distribution, and five for the exit. Identify the repeated rows or demonstrations removed. Replace the two-second scans with staged checks of clearly displayed responses, with the other students continuing the retrieval or correction. |
| d004.md:41-45; d005.md:41-45; d006.md:43-47 | FIRM | one-adult | The board checks require everyone to hold up completed work without a task while the teacher reads it. A written column and arrow, product or labeled row needs at least five seconds. The last student waits through 29 × 5 = 145 seconds. Day 4 also overruns Together on the correction path. Four quiet minutes + two partner minutes + three checks of 30 × 5 seconds + three rechecks of 10 × 5 seconds = 960 seconds against 900, before reviewing arrows, correcting or comparing methods. The short path retains this work. | Call up ten papers at a time while the other two groups complete or verify their rows, mark the two factors or trace the notch and check units. Give each group a 50-second reading window. On day 4 shorten the first quiet attempt to two minutes, retain the two partner minutes on the full path, and budget 450 seconds for the three scans, 150 for targeted rechecks and 60 for review and comparison. On the short path move the exchange to synthesis and use one minute for the initial attempt and one for review, with the same scans and rechecks. |
| d004.md:18-19,59-63; d005.md:18-19,61-65; d006.md:18-19,61-65 | FIRM | timing | `u01-2.md:47,71` requires complete prompts on paper and preparation before the exit. Day 4 supplies board masters and asks students without a printer to copy the 40-word exit during its five minutes. At even ten words a minute, copying takes 240 seconds. Allow 30 seconds for collection and only 30 remain for the forward calculation, reciprocal and return check. Days 5 and 6 replace the diagrams without supplying the 30 paper exit prompts at all. The reusable handwritten sets in `materials.csv:19` stop at day 3. | Supply 30 complete practice sets and 30 separate reusable exit cards for each no-printer day, prepared before first use. Follow the six-batch method on `u01-1/d003.md:76-80`, with separately stated preparation time, blank numbered response paper already folded, and the cards issued only at the exit. On the printed day 4 path provide each student the complete practice prompts with the fraction strips on the reverse. |
| d005.md:49-53,81 | SOFT | timing | The last five independent minutes ask for one outline, nine shaded cells and an area label. A student who takes 30 seconds to outline, five seconds per cell and 15 seconds to label finishes in 90 seconds, leaving 210 seconds. The existing fifteen-block extension can fill this interval, but the page introduces it only for a longer lesson. | Tell early finishers in the five-minute part to trace the remaining blocks, then verify the total by counting blocks and multiplying. Keep one block as the required product. |
| d004.md:18-19,29; d005.md:18-19,29; d006.md:18-19,29 | SOFT | other | The practice pieces exist, but the materials inventory omits the returned exits, individual response scraps and teacher record. The day 3 copy grid travels back with the folded ticket, while `materials.csv:6` lists day 3 alone. The folder routine makes these available on the printed path. | Name the returned ticket on each materials line, retain the grid with the day 3 return and add the missing recurring materials to the ledger. |

**Counts:** 3 FIRM, 2 SOFT. Repeated findings counted once.

- Day 4 has 3 FIRM and 1 SOFT.
- Day 5 has 3 FIRM and 2 SOFT.
- Day 6 has 3 FIRM and 1 SOFT.

**Data fixes for the lead**

In `data/plans/math-grade-7/materials.csv`:

- Change `copy grid` used_days from `3` to `3 4`. Note that the grid returns with the folded day 3 ticket.
- Change `handwritten practice` used_days from `1 2 3` to `1 2 3 4 5 6`. Extend its preparation note to cover the complete practice prompts and separate exit cards on days 4 through 6.
- Add rows in the existing column order for `exit tickets,3,3 4 5 6 7,folder,student,Return each numbered ticket privately at the following opening.,no`, `response scrap,4,4 5 6,folder,student,Provide paper for board responses and folded independent exit responses.,no` and `private record,1,1 2 3 4 5 6 7 8 9 10 11 12,teacher folder,room,Keep the unit record private.,no`.

**For the layer above:** The section plan's `drop_first: Partners` lines at `u01-2.md:85,108,131` need an accompanying instruction to retain the five-minute synthesis and equipment return on the 45-minute path. The scope and sequence specifies those minutes at line 148. Preserve the existing five-minute hand-back allocations by identifying the two opening minutes charged to main work on that path.

**Checked / not checked**

- Checked the 50-minute paths, 45-minute paths and home paths of 35, 37 and 40 minutes. No once-a-week path is specified.
- Checked the common and smaller repair branches, the first five minutes of independent work, 15 simultaneous pairs, preparation, storage, collection and the 30 × 20-second marking allowance.
- Checked the paper pieces, generated ticket sources, measuring tools, classroom tile count and prior-day materials. No independent safety fault found.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7`. Mechanical gates, question quality, keys and instructional hand-offs were assigned to the other readers.
- Timing estimates are desk calculations, untested in a classroom. No outside source or prior review was used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all three days in order, the section plan and its four pieces, the unit plan, the relevant course rules and data rows, and earlier questions and drawings that students could retain. I solved all 17 item rows and checked the additional spoken, partner and home questions. The numerical answers check out. Day 6 has two FIRM findings involving a copyable home answer and an unstated geometric assumption. The days need a fix before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u01-2/d006.md:75` | FIRM | content | The home question asks “What does each centimeter represent?” and expects six meters. The child already holds `hall-plan.md:12`, which says “Each centimeter represents 6 meters.” The entire expected answer can be copied verbatim. This breaks `AGENTS.md:114-116` and lessons.txt rule 1. The question requires no interpretation of the drawing. | Replace the Say line with “How do you know which way to use the scale for a notch edge?” Expect the child to explain that the given measurement is on paper, so each of its two centimeters contributes six meters in the hall. |
| `data/plans/math-grade-7/items.csv:9,68` | FIRM | content | `s01-X6` gives the dimensions of a public-garden drawing without stating that the garden is rectangular or supplying its outline. Its key requires 480 m². The preceding hall demonstrates precisely why two outside spans do not determine floor area. A garden spanning 32 by 15 m with a 2 by 2 m corner missing would cover 476 m². The section plan explicitly reserves a **complete decimal rectangle** at `u01-2.md:45,121`. The same omission occurs in `s01-P6-6`, where the key assumes the floor patch is rectangular. The student needs the shape to establish either area uniquely. | State that the garden and patch are rectangular in their respective stems. Keep every dimension, calculation and answer unchanged. |
| `data/plans/math-grade-7/items.csv:7` | SOFT | key | The first separately ticked look-for for `s01-X4` says only “Accept equivalent forms.” This is a marking allowance without an explicit statement of what the student must calculate. The answer and sample resolve the intended result, so I found no demonstrated rejection of a correct response. | Make the first look-for “Finds the copied length as 7/5 cm or an equivalent length.” Make the second “Uses the reverse factor 4/7 to check the copied length. Judge the check on the student's result without charging an earlier slip twice.” |
| `courses/math-grade-7/u01-2/d005.md:35-37` | SOFT | content | The opening gives the teacher the complete calculations for both retrieval questions before the instruction to scan students' work. It does not explicitly tell the teacher to wait for both attempts before explaining the answers. The student page has blanks and the generated display separates questions from answers, so an actual disclosure is unproven. | After naming the two items, add “Have everyone write both answers before you show either calculation.” Then give the rectangle and exponent reminders. |
| `courses/math-grade-7/u01-2/d005.md:51-53` | SOFT | content | The final independent direction names the nine cells whose number students are supposed to establish in the frame at line 127. This is teacher-facing prose, so I cannot establish that students hear the answer. It would be easy to disclose it while assigning the task. | Write “Have students outline one enlarged tile, shade the cells it covers and label its area. After they finish, check for three rows of three cells.” |

**Counts: 2 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 4 | 0 | 1 |
| 5 | 0 | 2 |
| 6 | 2 | 0 |

**Data fixes for the lead:**

In `data/plans/math-grade-7/items.csv`, preserve the existing IDs.

- `s01-X6`, `stem` → “Invented for practice. A rectangular public garden measures 3.2 by 1.5 centimeters on a drawing. Each centimeter represents 10 meters. Find the actual length, width and area of the garden. Show your calculations and write the unit for each answer.” Raise `version` from 2 to 3.
- `s01-P6-6`, `stem` → “Invented for practice. A rectangular floor patch measures 8 m by 6 m. Label its coverage.” Raise its initial version to 2.
- `s01-X4`, `steps` → “Finds the copied length as 7/5 cm or an equivalent length. | Uses the reverse factor 4/7 to check the copied length. Judge the check on the student's result without charging an earlier slip twice.” This is the SOFT clarification. Raise its initial version to 2 if adopted.
- Raise the corresponding day versions when changing items, following `LESSON-DAY.md:320-321`. No changes to numerical keys, computed values or wrong-answer rows are needed.

**For the layer above:** The day 6 goal in `days.csv:7` is “Use a stated scale to recover lengths and areas of a public space.” The section plan at `u01-2.md:45` specifies a “new decimal rectangle.” Carry that condition into the printed E6 wording at `u01-2.md:41` and `s01.md:166` when synchronizing the corrected stem. Preserve the unit plan's requirement to show how both scale factors affect area. No change to the goal or mathematical demand is needed.

**Checked / not checked:**

- Checked all 14 practice rows, three exits, the home questions, additional verbal prompts, student frames and partner explanations against earlier instruction, visible answers and keys.
- **Day 4, `s01-X4`.** Reciprocal factors are taught at `d002.md:42-44,60-62` and practiced at `d004.md:41-51`. The copied length is 7/5 cm, and multiplying by 4/7 recovers 4/5 cm. Checked the earlier tables, returned distance tests, fraction strips, board prompts and student page. No worked example supplies this round trip.
- **Day 5, `s01-X5`.** The tile-to-product relationship and reverse area reasoning are taught at `d005.md:41-53`. Halving the dimensions gives a 2 by 3 array covering 6 square units. Checked the earlier family prompt, warm-up, doubling and tripling examples, grid, labels and student table. The reduction is fresh. The key accepts rotation.
- **Day 6, `s01-X6`.** The length conversion and area calculation are taught at `d006.md:41-53`, building on day 5. The intended rectangular solution is 32 m by 15 m, covering 480 m². Checked both sides of the hall sheet, the scale statement, the notch, the divider, the patch, the sentence frame and the returned exit. No earlier example gives the garden calculation.
- Read the SVG code. The fraction strips have equal wholes, the tile grid has 30 by 28 square cells, and the hall outline has the stated 6 by 4 cm spans and 2 by 2 cm missing corner. Its calibration bar measures 10 cm in the specified drawing coordinates. The divider position is unmarked.
- Verified source rows `4A`, `5A` and `6A` against [The Size of the Scale Factor](https://im.kendallhunt.com/MS/teachers/2/1/5/preparation.html), [Scaling and Area](https://im.kendallhunt.com/MS/teachers/2/1/6/preparation.html) and [Scale Drawings](https://im.kendallhunt.com/MS/teachers/2/1/7/preparation.html). The mathematical claims are supported. The numerical settings are invented practice cases. The error register identifies the stretch and unit-label examples D, E and H as from memory.
- Ran the read-only `dayshape.py shape` command for context. Mechanical gates, timing and handoffs were left to the other readers as assigned. No rendered output or classroom trial was checked. No unsafe question or activity was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all three days, the section plan and its four pieces, the unit plan, the relevant course rules and ledger rows, and the receiving and sending passages on days 3 and 7. The regular exit returns agree with `handbacks.csv`. The days are not ready for final read. The most consequential gaps concern the evidence required on day 6, the routing of repairs and retries, and the work lost on alternate paths.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d006.md:61,77`; `items.csv:9`; `u01-2.md:41` | FIRM | lost | `s01.md:166` requires students to explain the scale's effect on area. The section plan and X6 replace that request with calculations and units. A student can supply the three calculations without explaining why area takes two factors. The key's explanation does not put the requirement back into the question. | Restore the explanation in X6 on both paths. Ask students to explain why the scale enters the area calculation twice. Accept an explanation in words or a labeled calculation showing the two factors. Bring the section plan and key into agreement. |
| `d004.md:37,49,87`; `d005.md:37,49,89`; `d006.md:37,51,89`; `d007.md:37–51` | FIRM | handoff | `lessons.txt:26,66,81` requires a named second place for a student who misses the repair. The first five minutes alone are assigned to yesterday's group or a second need, with no stated decision after a failed repair, independent retry or check of that retry. For example, a student still reversing the factor after day 5's group has no named next attempt. The same gap applies to the incoming A/B/D repairs and outgoing C/H and C/E/H repairs. | Keep one common repair and individual written cues. Reserve a named minute within each receiving day's independent block for one fresh, cued retry per affected student. Specify the case for each letter, what work it replaces, how the student receives it and how the teacher checks it. Carry the same arrangement into day 7. |
| `d004.md:37`; `d005.md:37`; `d006.md:37` | FIRM | handoff | `d003.md:104`, `s01.md:109` and `u01-2.md:51` trigger the common repair when more than a third miss the exit. The receiving pages instead require more than a third to miss **one feature**. With 30 students, six A misses and five D misses total 11, enough for the promised repair, but neither feature triggers the printed instruction. | Count nearly and not yet together. When that total exceeds a third, model the most common repair during retrieval. Give the other students their own correction cues and use the designated small-group slot for the next need. Apply the same correction at `d007.md:39`. |
| `d004.md:87`; `d005.md:35,49` | FIRM | handoff | Day 4 promises a product-of-one check for F. Day 5 points to the starting area before halving and later directs length arrows. Neither step checks that the forward and reverse factors multiply to one. | In day 5's F repair, have students label a known length pair, write both directional factors and multiply them to verify the return. Use the two corresponding length rows of the enlargement, keeping the triangle retrieval separate. |
| `d004.md:19,63`; `d005.md:63–65`; `d006.md:63–65` | FIRM | lost | `u01-2.md:47` promises every student the complete prompt on paper. The regular day 4 path supplies a board master for notebooks. The printer-free day 4 path asks students to copy the ticket at the exit. Days 5 and 6 describe reproducing the model without copies but never supply the practice prompts or individual exit cards on that path. `materials.csv:19` limits the existing handwritten sets to days 1–3. | Give day 4 each student's complete practice page, using the reverse for the strips if needed. Extend the reusable handwritten practice and separate exit-card arrangement through day 6. Name the supplies, quantities, preparation and private response paper on each page. Issue the prepared ticket at the exit. |
| `d006.md:69–77,119`; `hall-plan.md:12–18` | FIRM | lost | The home block asks the child to trace the notch, locate the divider and find floor area. It supplies a ruled grid and thin scrap but never names the School hall sheet or gives the dimensions needed to reconstruct it. The generated home print list names only the student page and ticket (`lesson.py:2572–2577`). The student page assumes the plan is on the back. | Tell the parent to print School hall on the back at actual size and verify the bar, or draw a 6 by 4 cm rectangle with a 2 by 2 cm upper-right corner removed. State the scale and identify the long wall and its left endpoint. Keep X6 last and independent. |
| `d004.md:55,79`; `d005.md:57,81`; `d006.md:57,81` | FIRM | lost | `scope-and-sequence.md:148` preserves five minutes of synthesis and five minutes of exit evidence on the 45-minute calendar. Dropping Partners alone changes each day to 5 + 15 + 20 + 0 + 5 = 45. The synthesis disappears, including the factor comparison on day 4, the row/product comparison on day 5 and the unit contrast on day 6. The equipment return promised at `u01-2.md:71` also becomes merely stacking work. | Drop the partner exchange first, then give a timed replacement synthesis that retains those three respective comparisons and the equipment return. Specify which repeated work is removed elsewhere. Preserve the repair and exit. Resolve the opening-minute conflict described below before publishing the alternate schedule. |
| `d004.md:41–55,73`; `d005.md:41–57,75` | FIRM | lost | `u01-2.md:144` promises two classroom questions about when the return enlarges a copy and where the second factor hides in the rows. Both appear only in the home scripts in recognizable question form. The classroom directions compare sizes and locate factors without asking the planned questions. `LESSON-DAY.md:129–132` requires the planned questions and expected responses on the teacher page. | Add the two planned **Ask.** lines to the respective classroom discussions. Expect a return from a reduction on day 4 and increases in both rows and tiles per row on day 5. Retain these questions in the shorter synthesis and record them with the corresponding practice rows. |
| `d006.md:35–37`; `items.csv:21–22` | FIRM | handoff | `s01.md:58` and `u01-2.md:154` promise paired multiplication or outlined rows after a miss on the ratio and rectangle retrieval. Day 6 gives the answers, then supplies interventions only for the preceding exit's C and H. There is no receiving instruction for a student who misses the new ratio retrieval. | After the independent attempt, have students show the paired jumps from 4 to 8 and 9 to 18 after a ratio miss, or outline the four rows of nine after an area miss. Keep yesterday's ticket repair distinct. |
| `d006.md:53,57`; `hard-to-see.csv:7`; `errors.csv:9` | FIRM | lost | `u01-2.md:61,134,139` promises a marked row of meters along each edge, a shaded square meter for H, and each partner explaining both a length and a region. The page gives the numerical square product, then assigns one partner the edge and the other the region. Neither the promised unit-square construction nor both explanations from each partner appears. | In the floor check, mark the six one-meter intervals along both edges of a represented square and shade one square meter. During the patch comparison, have each partner point to both an edge and the covered region and name their respective units before explaining the subtraction. |
| `d004.md:67–75`; `d005.md:69–77` | SOFT | other | The home blocks total 35 and 37 minutes. Both fit `DEFAULTS.md:8`, but neither explicitly gives the 40-minute adaptation described in `s01.md:230` and `u01-2.md:164`. Day 5 also leaves the planned adult row exchange implicit. | Name the optional five and three minutes respectively for the adult and child to exchange and check rows. Keep the existing shorter versions available and retain the individual exits. |

**Counts:** 10 FIRM, 1 SOFT. Repeated findings are counted once overall. The following day counts include each affected day, with the lost F check assigned to its receiving day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 4 | 5 | 1 |
| 5 | 6 | 1 |
| 6 | 7 | 0 |

**Data fixes for the lead:**

- `items.csv:9`, `s01-X6`, retain the ID and raise version 2 to 3. Replace the stem with “Invented for practice. A public-garden drawing is 3.2 by 1.5 centimeters. Each centimeter represents 10 meters. (a) Find the actual length and width. (b) Find the actual area and explain why the scale enters the area calculation twice. Show your calculations and write the unit for each answer.” Add the two-dimensional explanation to `steps` and retain the existing numerical results and carried-error treatment.
- `materials.csv:19`, `handwritten practice`, extend `used_days` to `1 2 3 4 5 6` and specify the practice sets, separate exit cards and private response sheets for days 4–6.
- `items.csv:66,50`, `s01-P4-4` and `s01-P5-3`, include the planned discussion prompts and expected explanations with their existing cases. Add keyed practice rows for any new retry cases introduced in the fix round.
- `handbacks.csv:4–7` already routes X3–X6 correctly to the next five-minute Warm-up. Retain those returns. Record any separately routed retry in its actual receiving part without stacking multiple retries.

**For the layer above:**

- `u01-2.md:41–45` must restore the explanation required by `s01.md:166`. The unit goal remains intact.
- `scope-and-sequence.md:148` specifies three minutes of retrieval for the shortened calendar, while `DEFAULTS.md:6` gives the explicit engine a four-minute minimum and `u01-2.md:51,71` and `handbacks.csv:4–7` reserve a five-minute opening with repair. Specify how the remaining two minutes of the opening count within the 32-minute main task, or authorize an explicit five-minute opening and 30-minute main task on repair days. Preserve the five-minute synthesis and exit.
- `u01-2.md:91` places the day 4 partner exchange before the boards check. Move the check of every student's starting column and the teacher's response ahead of that exchange to agree with `ENGINES.md:53`. The day currently follows the section's order.

**Checked / not checked:**

- Read the three complete day files in order, all four section pieces, the section and unit plans, relevant frame and scope passages, defaults, engine and lesson rules, and matching CSV rows.
- Traced the day 3 distance tests and tracings, X3–X6 returns, error letters, the day 7 map handoff, material use, practice IDs, home exits, shorter paths and reserved assessment cases.
- Both verbose day-shape reports passed. The course shape reports a 13-minute independent-work floor.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-7` passed with zero failures.
- Direct read-only lesson checks on the three days and four pieces found zero failures. Three informational notes concern the section plan's kit number 21, present in all three day headers.
- Rendered print fit was not checked. Independent timing and blind question-solving reviews belong to the other readers. No outside source verification was requested for this handoff assignment. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:4": {"courses/math-grade-7/u01-2/d004.md": "694d1ec166c73d08"}, "day:math-grade-7:5": {"courses/math-grade-7/u01-2/d005.md": "38decd828aa24f52"}, "day:math-grade-7:6": {"courses/math-grade-7/u01-2/d006.md": "2060c0fd5baaf459"}} -->
