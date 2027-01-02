STATUS: FAIL
Line: section math-grade-6 6.5

## Reader: clock (its own verdict: fail)

I read the section plan and all seven pieces, then walked days 112 to 114 against the unit plan, course rules and relevant CSV rows for one adult and 30 students. The full and shorter schedules preserve the repair, independent work and exit blocks. One FIRM remains in the marking budget. The required transfer of unresolved errors takes additional time beyond the two batches allocated to E114.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/u06-5.md:49,116 | FIRM | timing | Line 49 requires written cues and recording within 20 minutes. Line 116 requires separate unresolved P, Q and R entries. `d114.md:11,90-92` spends the entire allowance on 30 × 30 seconds reading, 12 × 20 seconds writing cues and 60 seconds recording flags, totaling 1,200 seconds. It also requires copying each unresolved P step and Q row, point and cue from the private record onto the slip. With ten students carrying each earlier error, even five seconds per additional entry adds 20 × 5 = 100 seconds, bringing the total to at least 21 minutes 40 seconds. `d115.md:68-70` has already allocated its remaining 60 minutes to the comparison papers. | Keep both ten-minute batches for E114. Reserve an additional 20 seconds per carried P or Q entry, including the sketch and cue, and one minute for matching and refiling. For ten of each, allow 28 minutes total, split into two 14-minute batches with balanced stacks. Increase the allowance for additional carried entries. Update the opener, section plan and days 114 and 115 together. |
| courses/math-grade-6/u06-5/opener.md:12 | SOFT | timing | The opener allows two seconds per mark, or 60 seconds for 30 students. Section field 8 and every guided part allow 90 seconds. The longer allowance fits the classroom schedule. | Change the opener to three seconds per large response mark, 90 seconds for 30 students. |
| docs/courses/math-grade-6/u06-5.md:68,134 | SOFT | one-adult | Day 112 reserves five minutes for three substitutions into the supplied rule before a separate three-minute explanation. A quick student spending 30 seconds setting up, 20 seconds per row and 30 seconds checking finishes in 120 seconds, leaving 180 seconds. Field 9 supplies a usable extension, but the timed instructions never direct early finishers to it. | Assign the two-scale extension explicitly during this five-minute interval. Have early finishers plot the three rows on two scales and verify that the ordered pairs agree. Keep the separate explanation minutes. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: In `materials.csv:199`, amend the Unit 6 paper note to provide a separate blank cover sheet on day 113 and specify grid paper for the no-copy routes on days 113 and 114. Alternatively, use the existing folder as the cover and specify the grid-paper substitution in the same row.

For the layer above: none.

For the layers below:

- `d113.md:18-19,29,35,49` requires a blank sheet to stay over the lower plots through Together. The materials ledger provides one working sheet, which students also need for calculations and raised responses. Use the folder as the stationary cover or supply a second sheet.
- `d113.md:67` and `d114.md:65` require grid paper with blank exit axes on the reverse in the no-copy room. Name that substitution in the materials headers and explain how students receive the numbered exit prompt without printed copies.
- Carry the E114 marking correction into `d114.md:10-11,90-92` and `d115.md:10-11,68-70`. With balanced 14-minute batches, day 115 needs 74 minutes after class for the example load above.

Checked / not checked:

- Checked all six classroom parts on each day. Full path totals 50 minutes. Dropping Partners gives 43 minutes, and extending the independent explanation gives 45.
- Checked the ordinary opening at 10 + 15 + 5 + 90 + 70 + 5 + 90 + 15 = 300 seconds. The guided check totals 60 + 10 + 90 + 50 + 30 + 30 + 30 = 300 seconds, including ten individual rechecks.
- Checked widespread and smaller-group repairs, concurrent independent tasks, 15 simultaneous partner pairs, exit collection, unfinished work, preparation, marking and paper availability.
- Checked the 40-minute home paths. No once-a-week route applies. No safety fault found.
- Ran the course shape command. Mechanical reports and question and hand-off judgments were outside this assigned read.
- Timing estimates are desk estimates, untested in class. No outside source or memory-derived factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all seven non-day pieces, the three day pages for question context, the unit plan and the relevant course and assessment records. I solved all 29 practice items and three exits, including the home versions and alternative routes. Two independent tasks reuse answers just established in class, and one scoring requirement exceeds its prompt. The three exits are mathematically sound and use fresh cases. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/u06-5.md:90-91 | FIRM | content | **1. s06-P113-9.** Together establishes that four seconds gives 20 meters. The next independent question asks students to add the next two seconds after the modeled points at two and three seconds. Its key explicitly requires (4,20), just confirmed aloud at d113.md:49. Changing the scales leaves that answer available. This breaks lessons.txt rule 46. | Use a fresh cart traveling four meters per second. Supply (1,4) and (2,8) as the points to redraw on new scales. Ask for the next two points, (3,12) and (4,16). Update the plan, d113.md:53 and the item and wrong-answer rows together. |
| docs/courses/math-grade-6/u06-5.md:112-114 | FIRM | content | **2. s06-P114-10.** The independent task repeats both upper records. Students already hold (4,16), (5,20) and (6,24), restore (3,12) with the teacher, and hear the upper graph traced to (0,11). Together supplies another output of 14. The independent key requires those same values and specifically checks the already established start of 11. This breaks lessons.txt rule 46 even though some intervening rows are new. | Give two fresh records on folder paper. One starts at (6,54) and follows y = 9x. The other starts at (6,16) and follows y = x + 10. Step backward to zero and verify both starts. Retain the separate tables. Update d114.md:51 and the associated data. |
| data/plans/math-grade-6/items.csv:1223 | FIRM | key | **3. s06-P112-10.** The student must “Check the multiplier using two rows.” The required scoring language specifies “any two new rows.” A student who plots all four new pairs correctly and verifies 12 ÷ 4 = 3 and 24 ÷ 8 = 3 has answered the printed question but misses that additional requirement. This breaks lessons.txt rules 41 and 57. | Change the last sentence of the stem to “Check the multiplier using two of your four new rows.” Keep the existing key and the two-row verification demand. Make the same restriction explicit in the plan at line 68. |
| data/plans/math-grade-6/items.csv:1194 | SOFT | key | **4. s06-P113-1.** The required answer includes the intermediate unit rate of five meters per second. The question asks only for the distance, and the classroom response code accepts 55 meters. The key leaves room for inconsistent marking. | Require “55 meters.” Move the five-meter-per-second calculation into the optional explanation. |
| data/plans/math-grade-6/items.csv:972 | SOFT | key | **5. s06-X112.** The question explicitly requests variables and units as table headings. The meeting sample supplies the variable definitions separately and describes the rows as “(minutes, pages).” It leaves the requested heading format implicit, although d112.md:92 directs the teacher to check it. | Show the sample headings as “Input t (minutes)” and “Output p (pages)” above the three rows. Accept other consistently defined letters. Update the plan's sample at line 25 too. |
| courses/math-grade-6/u06-5/rate.md:23 | SOFT | other | **6. s06-P112-6.** The sheet directs students to fill both missing entries immediately after labeling the columns and writing the rule. Those entries are the numeric questions reserved for Together. The teacher page stages the work, but the sheet itself does not. No correct values are preprinted. | Split the instruction into “Label the input and output. Write the rule.” and “Together, fill the two blanks when asked.” |

**Counts: 3 FIRM, 3 SOFT.**

**Data fixes for the lead:**

- `items.csv`, `s06-P112-10`, change the final stem sentence as specified in finding 3.
- `items.csv`, `s06-P113-9`, replace the stem with “Invented for practice. A second cart travels 4 meters per second from zero. Redraw its points (1,4) and (2,8) on folder paper using new scales. Label both axes. Add the next two seconds and trace all four points to both axes.” Set `compute` to `4*3|4*4` and `value` to `12|16`. Update `answer`, `steps` and `samples` for (1,4), (2,8), (3,12), (4,16), allowing consistent new scales.
- `wrongs.csv`, `s06-P113-9`, use “The point for 4 seconds goes at 4 meters.” Retain the interval-counting diagnosis.
- `items.csv`, `s06-P114-10`, replace the stem with “One record follows y = 9x and ends at (6,54). Another follows y = x + 10 and ends at (6,16). Make separate tables. Step back one input at a time from 6 to 0. Check each start by substituting zero.” Set `compute` to `9*6|9*0|6+10|0+10` and `value` to `54|0|16|10`. Key the descending outputs as 54, 45, 36, 27, 18, 9, 0 and 16, 15, 14, 13, 12, 11, 10. Update `answer`, `steps` and `samples`.
- `wrongs.csv`, `s06-P114-10`, replace “The upper plot starts at zero” with “The second record starts at zero.” Retain error R.
- `items.csv`, `s06-P113-1`, set `steps` to `Needed for has it: 55 meters. | Extra, never required: The unit rate is 5 meters per second.`
- `items.csv`, `s06-X112`, make the variable-and-unit headings explicit in `answer`, `steps` and the meeting sample.

**For the layer above:** none.

**For the layers below:** Carry findings 1 and 2 into `d113.md:53` and `d114.md:51`, including the teacher's confirmation values. The other proposed item changes flow through the existing item references. No separate day fault is counted twice.

**Checked / not checked:**

- Checked all practice and exit stems, answer requirements, wrong answers, earlier teaching, classroom and home presentation order, visible materials and repair examples. Checked earlier unit questions for repeated cases.
- Verified E112 against day 112's ratio-table and variable teaching, E113 against the cart equation and coordinate work, and E114 against the preceding comparison of starting outputs and changes. No same-question answer was exposed on those exits.
- Read all SVG drawing code. The contrast, cart and record points agree with their scales. Grid 113 has 32 vertical intervals and Grid 114 has 20. Both accommodate the required points without supplying their answers.
- Checked source rows 112A, 113A and 114A against [lesson 16](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [lesson 17](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [lesson 18](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html). The linear substitution for lesson 18 is explicitly authorized by `source-map.csv:104`. The science observation is conditional on an actual retained record. Its numerical value cannot be verified without that record.
- The error predictions are marked from memory in the course records. No finding depends on a memory-derived outside fact.
- Mechanical checks, timing and handoffs were left to the other readers as assigned. No rendered print inspection was performed. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the complete section plan and all seven pieces against the unit plan, course rules, relevant ledger rows and receiving days. The section preserves the three exit goals, the science-record fallback, the reserved assessment and the V, P, Q and R repair routes. One section-level clarification would help teachers. Two handoff faults belong to the day pages and do not fail the section under the upward-alignment rule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-6/u06-5/opener.md:10-14 | SOFT | handoff | The opener gives general repair directions but omits the plain-language error register expected by `LESSON-DAY.md:32-33`. The individual repairs are available elsewhere, including the incoming exponent error. | Add four short entries naming V on day 112, P on day 113, Q on day 114 and R on day 117. Identify Worked contrasts for the first three and Repair sheet R for the last. |

Counts: 0 FIRM, 1 SOFT.

Data fixes for the lead: none. `materials.csv:218,234` distinguishes the original blank Grid 114 from the retained slip-and-grid set used on day 117.

For the layer above: none.

For the layers below:

- **FIRM, handoff.** `courses/math-grade-6/u06-5/d114.md:92` promises eight comparison revision minutes. `docs/courses/math-grade-6/u06-6.md:165` and `courses/math-grade-6/u06-6/d117.md:56-58` provide seven revision minutes total, comprising three flagged minutes, two comparison minutes and two short-paper minutes. The remaining thirteen minutes belong to independent repair work. Replace “within the eight comparison revision minutes” with “in the first three of the seven revision minutes.” Keep the separate R, P and Q assignments and the one-minute return in `handbacks.csv:128`.
- **FIRM, handoff.** `d114.md:78` tells the parent to retain both exit pieces until day 117, but the home instructions never prepare the annotated slip that `u06-6/d117.md:76-79` requires the parent to read and use in order. The classroom route supplies those annotations at `d112.md:92`, `d113.md:92` and `d114.md:90-92`. Add home directions to retain unresolved input and coordinate errors after the day 113 and 114 opening checks. After E114, have the adult mark any lost start and copy the unresolved cues onto the slip in R, P, Q order. Keep both pieces away through the assessments.

Checked / not checked:

- Read the section plan, all seven pieces, the complete unit plan, applicable course rules and relevant CSV rows.
- Traced the incoming E111 return, all three section exits, the day 115 assessment reservation, day 117 feedback and day 119 retries. Checked the full, shorter, home and alternative-room paths.
- Confirmed all three exit stems match `items.csv` exactly. Checked practice references, sheet identities, grid data, material counts and return records.
- Both verbose day-shape reports found zero engine failures. `frame.py check math-grade-6` found zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct nonprinting day and piece checks found zero failures and two informational notes about kit number 21. Printed fit remains unverified.
- Independent timing and question-quality judgments were left to the other readers as assigned. No outside research was required for this handoff read. The error predictions are identified as memory-based in the unit plan and error ledger.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.5": {"courses/math-grade-6/u06-5/cart.md": "c0e8490c92de0087", "courses/math-grade-6/u06-5/contrasts.md": "61323c6b68406501", "courses/math-grade-6/u06-5/grid-113.md": "1c31b7404c4d3836", "courses/math-grade-6/u06-5/grid-114.md": "8d6d96c10112242e", "courses/math-grade-6/u06-5/opener.md": "28f39e928179c41c", "courses/math-grade-6/u06-5/rate.md": "da690169f7774bce", "courses/math-grade-6/u06-5/records.md": "c8fd8e2f169cd1c7", "docs/courses/math-grade-6/u06-5.md": "674645e4290eb4e5"}} -->
