STATUS: FAIL
Line: days math-grade-7 23-25

## Reader: clock (its own verdict: fail)

I walked every classroom block of days 23 through 25 with one adult and 30 students, including the shortened routes, missed-exit branches, paper handling and work for students outside the teacher's group. The headings add correctly, and the partner turns can run concurrently. Four additional timing faults remain in the day pages. The two faults originating in the section plan are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d024.md:79` | FIRM | one-adult | The teacher has 30 seconds to establish that every student has written a request before anyone unfolds the second panel. Even checking only the presence of writing takes 30 × 3 = 90 seconds. Keeping the preceding 90 seconds and the final 180 seconds gives 90 + 90 + 180 = 360 seconds against 300. This applies at 50, 45 and 40 minutes. | Close materials and have students name the outside of the folded slip during the preceding filing interval. Give the first 30 seconds of the exit to starting the request. Scan for writing during the remaining 90 seconds while students complete and check their requests. Hold the fold until all 30 have recorded something. Preserve the three-minute verdict interval and its collection. |
| `d023.md:36-38`, `d025.md:36-40` | FIRM | timing | The opening scans are undercounted on every classroom path. Day 23 requires a rule and reverse factor. Reading the written response at five seconds each gives 60 + 60 + 90 + 150 = 360 seconds against 300, before checking the deferred problem. Day 25 gives 60 seconds to scan 30 square counts. The minimum is 60 + 60 + 60 + 90 + 60 = 330 seconds against 300. | Day 23 use 60 seconds for opening and private cues, 45 for writing, 180 to check the two marks per student while students reverse-check and resume the deferred problem, and 15 to reveal the results. Day 25 use 60 for opening, 30 for the private cue, 60 for calculating, 90 for scanning and 60 for the two prepared contrasts. Use the section's corrected core slot for a common repair. |
| `d023.md:52-54` | FIRM | timing | The corrected multiplier must be scanned on all 30 papers in one minute. That alone costs 30 × 3 = 90 seconds. Even granting the first scan its stated 90 seconds, the block needs 120 + 90 + 120 + 90 + 30 = 450 seconds against 420. Checking both first outputs separately increases the deficit. | Give 120 seconds to the table, 180 to checking both outputs while students multiply back, 75 to comparing and regrouping, 30 to rechecking the ten misses and 15 to filing. Total 420. Have everyone display the correction, with the second individual scan confined to the misses. |
| `d025.md:48-52` | FIRM | timing | Together spends 240 + 90 + 90 + 240 + 90 + 120 = 870 seconds before its final 30 seconds. Ten corrected papers with two input labels cost 10 × 2 × 3 = 60 seconds, before covering the examples. The block therefore takes at least 930 seconds against 900. Both short paths keep this block. | Reduce the first correction interval from 90 to 45 seconds. Use the resulting final 75 seconds for 60 seconds of revised-label checks and 15 seconds to cover the examples. Students outside the recheck trace the two reverse paths. |
| `d023.md:18-22,36`, `materials.csv:27` | SOFT | other | The returned change record is on **Rule retry**, confirmed by `d022.md:73` and `rule-retry.md`. The sheet exists, but its materials row lists day 22 alone, and day 23's materials name only the returned slip. The teacher can return both together if they were filed in advance. | Add the filed Rule retry sheet to day 23's materials and dependencies. Extend its materials row through day 23. Return it inside the same numbered folder as the exit. |
| `d023.md:60-64` | SOFT | one-adult | The first doubling test receives eight minutes. The additional starting-input work is explicitly attached to the following five-minute task, which disappears at 40 minutes. A quick student who finishes both approaches early has no continuing direction on that route. | Move the instruction to test further starting inputs into the first doubling interval. Let students stop at the comparison signal. Keep the separate input-5 task only on the longer routes. |
| `d024.md:22,30`, `d025.md:22,30` | SOFT | other | The specified exit masters differ from the generated half slips. `scripts/lesson.py:1116,1122,3268-3337` gives each judged half-slip box 1 inch and generates answer lines. The pages request unruled boxes of 1.2 inches on day 24 and 1.4 and 1.2 inches on day 25. No separate matching masters are present in the section. The preparation budgets assume the requested layouts are already available. | Supply matching two-up masters generated from the existing exit rows, with the day 24 fold between prompts. Verify the boxes, fold and credit before retaining the current preparation estimates. |
| `d024.md:30` | SOFT | timing | The final three preparation minutes cover folding, arranging opposite cards, placing folded slips and inserting 30 returns. Even before folding, 30 cards + 30 fresh slips + 30 returns = 90 placements in 180 seconds, averaging two seconds each. Small-stack folding and preordered folders could make this possible, but there is almost no margin. | File the returns during the already budgeted marking process. Use the three setup minutes for stack folding and the 60 fresh card and slip placements. State that folders are already at desks. |
| `d025.md:98-102` | SOFT | timing | Twenty seconds per slip covers four separate decisions, four ticks, a cue and filing. Four quick looks consume 12 seconds and a short written cue at least five, leaving three seconds for the remaining recording and filing. This is particularly tight when checking area from a student's incorrect dimensions. | Budget 30 seconds per slip, or 15 minutes for 30, including recording, cue and filing. Update the day and section marking estimates together. |
| `d023.md:93`, `d024.md:100`, `d025.md:90` | SOFT | timing | Dropping Partners gives 45 minutes, but the shorter-path rule in `scope-and-sequence.md:148` assigns three minutes to retrieval, 32 to the main task, five to synthesis and five to the exit. The pages retain five opening minutes and leave synthesis implicit inside independent work. A workable redistribution is possible. | Identify the opening's last two minutes as the start of the main task, with students continuing their calculations during the scan. Name the final five pre-exit minutes as synthesis and specify the independent explanation and verification retained there. Preserve the exit and the repair branch. |

Counts: 4 FIRM, 6 SOFT, counting each recurring pattern once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 23 | 2 | 3 |
| 24 | 1 | 3 |
| 25 | 2 | 3 |

The opening-scan finding affects two days. The exit-master and shorter-path findings also recur.

Data fixes for the lead: In `materials.csv:27`, change `Rule retry`'s `used_days` from `22` to `22 23`. Keep `made_day=22`, `kept_in=folder` and `per=student`. Add the note that the filed change record returns with exit 22 in the day 23 opening. If adopting the marking recommendation, change `mark_min` to `15` in `d025.md:8` and `u02-3.md:129`.

For the layer above: Apply the two section-level timing corrections reported above. No additional unit-plan or progression change is needed.

Checked / not checked:

- Full classroom totals are 50 minutes each. Dropping Partners gives 45. The additional five-minute cuts give 40. All three home schedules total 40 minutes.
- Checked both few-miss and common-miss routes, simultaneous partner turns, solo work during coaching, collection by row, supervised unfinished slips and the day 26 split repair arrangement.
- Checked the paper sources and relevant materials rows. The generated slip layout was inspected in source code. Printed fit and actual classroom speeds were not measured.
- No unsafe physical activity was found. The heater work uses paper only.
- Mechanical checks and the other readers' assignments were excluded as directed. No external sources or memory-derived findings were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: pass)

I read days 23, 24 and 25 in order, including teacher directions, student pages, home paths, extensions, checks and referenced materials. I independently solved all 35 item rows assigned to these days and checked the returning work and spoken questions. The three FIRM findings originating in the section plan are counted there once. I found no additional day-originating FIRM. The days require the section corrections before the combined package is ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u02-3/d023.md:38` | SOFT | key | The resumed `s02-P20-8` asks for one matching and one conflicting continuation at 16. The day directs the teacher to check “either 464 or a deliberate break.” A student who finishes the whole question owes both. | Say “Check 261 at 9, 377 at 13, and both 464 and a different output at 16. Have students explain why the matching rows cannot guarantee the next one.” |
| `courses/math-grade-7/u02-3/d023.md:62` | SOFT | content | `s02-P23-7` permits students to choose the starting input 3 for their repeat immediately after the class has compared 16, 25 and 32 for that case. The required trial starting at 5 remains fresh. | End the stem with “Repeat with a starting input you have not tested.” Include a second worked example in the key, such as 1 and 2 giving 10 and 13, seven short of 20. |
| `courses/math-grade-7/u02-3/d024.md:87-94` | SOFT | ladder | The classroom explicitly establishes the question of whether rise is proportional to elapsed time at line 49. The home exchange asks for missing facts and reasons without first stating that investigation question. A child can infer it from the later work, but the purpose of the requests is less clear. | Before the home exchange say “We want to find out whether the temperature rise is proportional to elapsed time. What information will we need?” |
| `courses/math-grade-7/u02-3/d025.md:50` | SOFT | key | `s02-P25-5` asks for “the unit rate.” The teacher checks specifically for 22 meters per minute. A correctly labeled reciprocal of 1/22 minute per meter also describes the journey. The wrong-answer row correctly identifies 1/22 **meter per minute** as wrong. | Ask “Show the traveler's rate in meters per minute in a ratio table.” Alternatively, explicitly accept either correctly labeled direction and have students convert to meters per minute for the comparison. |

Counts: 0 FIRM, 4 SOFT

- Day 23: 0 FIRM, 2 SOFT.
- Day 24: 0 FIRM, 1 SOFT.
- Day 25: 0 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv:241`, `s02-P23-7`: replace the final sentence with “Repeat with a starting input you have not tested.” Add the second example to the answer. Its additional computations can be `3*1+7|3*2+7|2*10|20-13`, with values `10|13|20|7`.
- `items.csv:258`, `s02-P25-5`: specify meters per minute in the final sentence if retaining the current directional check.
- Apply the section report's data fixes once. No exit-key changes are needed.

For the layer above: none beyond the findings already counted in the section report.

Checked / not checked:

- **Day 23.** Checked all nine practice questions, the resumed day 20 problem, oral prompts and exit. `d023.md:42-46,54,58-62` teaches the reverse multiplier, product form, zero-input test and numerical counterexample required by `s02-X23`. The reserved 4.2 rules do not appear in the preceding work. Either unequal quotients or the nonzero starting output supports rejection.
- **Day 24.** Checked all ten practice questions, both information cards and both exit parts. `d024.md:42-61` teaches the measurement requests for `s02-X24a`. `d023.md:44-46` and `d024.md:65-71` support the model test in `s02-X24b`. The slip-release sequence at lines 30 and 79 protects the initial request. The tank's nonzero initial volume and unequal positive-time ratios each independently disprove the proposed equation. The heater record supports the predicted rise while leaving unmeasured times uncertain.
- **Day 25.** Checked all eleven practice questions and both exit parts. `d005.md:43,51,59`, `d006.md:43-49` and `d025.md:38-48` teach the dimension and area work in `s02-X25a`. `d017.md:37,47` and `d025.md:50-60` teach the distance rule and labeled rate in `s02-X25b`. The site dimensions, area and cart rule are correct. The scoring instructions allow equivalent models and carried dimensional errors.
- Checked earlier examples, notebook work, visible labels, card headings, reverse sides, footer generation, parent-only answers and the paper alternatives. None of the 35 item rows supplies a separate figure specification. The heater table and described teacher drawings were checked for mathematical content.
- Checked the same two outside lesson sources linked in the section report. No additional factual claim needed outside evidence. No safety issue arose in the questions or supplied cases.
- Mechanical checks, engine evaluation, minute calculations and hand-off review were left to the other readers as assigned. No rendered pages or prior reports were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 23, 24 and 25 in full and in order, including their teacher, student, home and alternate-room instructions. All five exit rows appear on the intended days, the heater cards agree with their question rows, and the ordinary next-day slip returns are named. Eight distinct discrepancies remain between the written promises and the materials or instructions a teacher or parent receives. Repeated findings are counted once at their first affected day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d023.md:52-54` | FIRM | content | `u02-3.md:89` promises a table for \(y=x/3\) at inputs 6 and 12, checking 2 and 4. `items.csv:238` and the teacher page instead use 15 and 30, checking 5 and 10. The two instructions produce different student work and different marks to scan. | Restore inputs 6 and 12 and outputs 2 and 4 in `s02-P23-4`, its answer and computation, and the teacher scan. Regroup six marks into three groups for the correction. Retain the multiplier \(1/3\). |
| `d023.md:18-21,36` | FIRM | handoff | The page promises to return `s02-P22-7` with `s02-X22`. `d022.md:73` and `rule-retry.md:32` place that change record on **Rule retry**. `materials.csv:27` lists only day 22, `handbacks.csv:30` routes only the exit, and day 23's materials omit the sheet. A teacher preparing from the ledger would return only the slip. | Include the filed Rule retry in day 23's materials and preparation, name its source in `leans_on`, and put it in the same folder as the exit. Add the change-record ID to the existing shared handback and extend the sheet's `used_days`. |
| `d023.md:76`, `d024.md:83`, `d025.md:74` | FIRM | lost | `u02-3.md:23` requires the complete exit on paper for each student. All three no-copy paths give blank answer sheets and display the questions. On day 24 the two prompts are uncovered on the board, so the student also lacks the promised individual folded question panels (`u02-3.md:34,116`). | Prepare complete reusable paper exit cards before class, one per student, with numbered answer sheets. Use separate concealed panels for day 24 and release the second after the first response. Name the cards, preparation time and supplies on each no-copy path. The preceding section's `d022.md:81` provides a workable preparation pattern. |
| `d023.md:93`, `d024.md:100`, `d025.md:90` | FIRM | lost | `scope-and-sequence.md:148` prescribes 3 minutes of retrieval, 32 of main work, 5 of synthesis and 5 of exit at 45 minutes. Each page simply drops Partners, leaving 5 + 35 + 0 + 5. The promised synthesis has no replacement, including the explanations of product forms, changed heater settings and representation choices. | Keep `drop_first: Partners`, replace its group routine with five minutes of individual written synthesis and revision using the corresponding partner question, and specify three opening minutes and 32 main minutes. Move unfinished scanning into the start of the main work and trim repeated practice. Preserve the returns, repairs, first models and exits. |
| `d024.md:87-94` | FIRM | lost | The home instructions tell the parent to hold the Start card and exchange cards, but never direct the parent to obtain or prepare **Heater readings**. The generated home print list contains only the student page and ticket (`scripts/lesson.py:2574-2577`). The student page at `d024.md:132-142` contains neither card's data. The parent cannot run the missing-information exchange from the listed set. | Change Swap to tell the parent to print one **Heater readings** sheet, cut it into Start and Later readings, hold Start and give the child Later readings. For no printing, copy the two panels separately before teaching. Keep the ten-minute exchange and folded exit. |
| `d024.md:104,132-134` | FIRM | lost | The teacher offers “I need ___ because ___.” The section promises that frame at `u02-3.md:157`, and `LESSON-DAY.md:207-208` requires a teacher-page support frame on the student page too. The Together panel omits it. The student-page generator uses the written sides (`scripts/lesson.py:2526-2536`), so the teacher's line does not supply the missing student text. | Print “I need ___ because ___.” directly under the request directions on student side 1. Retain the teacher's spoken support and the option to write. |
| `d025.md:36,56` | FIRM | handoff | `wrongs.csv:62,64` identifies error C on both tank questions. `errors.csv:13`, `s02.md:112` and `u02-3.md:54` require testing every positive-input quotient. Day 25 asks students to mark another time, then gives the group a starting-amount check. That can reject this model, but it never repairs the specific one-row inference. A student who still checks only one quotient has no second C task. | In the independent repair slot established in the section finding, give C students the two positive-time rows. Have them calculate \(12/3\) and \(20/6\), compare the results and revise the one-row claim. Check a fresh two-row comparison before release. Keep error A's starting-amount contrast distinct and give students with both needs a specified sequence. |
| `d024.md:22,30`, `d025.md:22,30` | FIRM | other | Both print instructions specify unruled boxes with individual minimum heights. The actual half-ticket generator supplies 1-inch tall boxes (`scripts/lesson.py:1122,3281,3334`) and adds ruled response lines (`:3324-3327`). I checked the generated ticket markup in memory. Day 24 has three ruled lines after the first box and two after the second. Day 25 has two after each. A teacher printing the supplied tickets will not obtain the stated masters. | Supply matching two-up masters for these days with the exact item text, name line, credits, and unruled boxes of 1.2 inches each on day 24 and 1.4 and 1.2 inches on day 25. Make the day 24 fold position explicit. Point the print and home directions to those masters and verify the physical print before release. |

**Counts**

| Day | FIRM | SOFT |
|---|---:|---:|
| 23 | 4 | 0 |
| 24 | 3 | 0 |
| 25 | 1 | 0 |
| **Total** | **8** | **0** |

The no-copy and 45-minute findings affect all three days. The printed-ticket finding affects days 24 and 25. Each is counted once.

**Data fixes for the lead**

- `items.csv:238`, `s02-P23-4` — set `stem` to “Invented for practice. Make an input and output table for y = x/3 at 6 and 12. Label the multiplier.” Set `answer` to “The outputs are 2 and 4. The multiplier is 1/3.” Set `compute` to `6/3|12/3|F(2;6)` and `value` to `2|4|1/3`. Retain the ID and advance the item and day versions.
- `materials.csv:27`, `Rule retry` — change `used_days` from `22` to `22 23`. Add the day 23 folder return to `note`.
- `handbacks.csv:30` — change `what` to `s02-X22 s02-P22-7`. Specify that both papers come back in the same numbered folder in minute one, with no second opening slot.
- `materials.csv:51`, `rule exit cards` — extend `used_days` to `17 18 19 20 22 23 24 25`. Specify the separate concealed tank panels and the complete two-part site/cart card. Add `rule exit cards` to the three corresponding `days.csv` supplies cells and day headers.
- Include the independent repair routes specified in the section report. Give `s02-X24b` a note distinguishing the C quotient comparison from the A starting-value correction.

**For the layer above**

The five-minute repair allocation, combined-calendar route and saved-pair handoff are detailed and counted in the section report. The day 25 major-minute discrepancy also needs reconciliation above the day layer.

**Checked / not checked**

- Checked all 30 current-day practice rows and five exit rows against the pages and relevant keys, including card questions, item references, reserved cases, component recording and exit wording.
- Checked day 22's reversal cue, change record and deferred day 20 task. Day 23 resumes the deferred task and restores the one-minute pair.
- Checked the folded tank release, the transfer of both tank responses, and the separate scale/cart repair arrangement. `u02-4.md:95-98`, `split.md:14-24` and `handbacks.csv:34-37` provide a receiving plan for the day 25 slip. Actual day 26 execution and any subsequent retry remain unverified because the page is unwritten.
- Checked ordinary, home, no-printer, one-screen, 40-minute, 45-minute and shorter-year instructions for retained materials and exit evidence.
- Both day-shape reports passed. The full lesson check encountered the temporary-directory restriction. The frame check and scoped nonprinting lesson check passed. Actual printed page fit was not checked.
- Independent timing feasibility, complete blind key solving and outside-source verification were outside this assigned read. No finding relies on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:23": {"courses/math-grade-7/u02-3/d023.md": "b705f269152a9fce"}, "day:math-grade-7:24": {"courses/math-grade-7/u02-3/d024.md": "052ba2c418bbcb54"}, "day:math-grade-7:25": {"courses/math-grade-7/u02-3/d025.md": "5363fd9d3ff3be89"}} -->
